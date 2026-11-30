#!/usr/bin/env python3
"""Worker de nuit : traite la file ORDRES.md via Pi Harness (01h00).

Flux : ORDRES.md (rempli par Bot-vps, texte libre empilé ligne à ligne)
-> pour chaque ordre en attente : harness.py --ask + consignes de
sécurité/idempotence -> mise à jour de ORDRES.md (archive ou compteur
d'échecs) -> rapport consolidé envoyé sur Telegram (Bot-vps).

Silencieux et à 0 coût API si la file est vide.

Deux niveaux d'idempotence (exigence du 30/11/2026) :
1. script : un ordre traité avec succès est archivé, jamais relancé ;
   un ordre en échec est retenté les nuits suivantes (max 3), puis
   marqué ABANDONNÉ et sorti de la file ;
2. agent : chaque ordre est envoyé avec la consigne « vérifie que
   l'ordre n'a pas déjà été exécuté, si oui réponds DÉJÀ FAIT avec la
   preuve, sans rien modifier ».

Usage :
  nightly_orders.py            run normal (systemd)
  nightly_orders.py --dry-run  liste les ordres détectés, n'exécute rien
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

# --- chemins (tout surchargeable par env, pour les tests) -----------
HOME = Path.home()
ORDRES = Path(os.environ.get("NIGHTLY_ORDRES_FILE", str(HOME / "ORDRES.md")))
ARCHIVE = Path(os.environ.get("NIGHTLY_ARCHIVE_FILE", str(HOME / "ORDRES-ARCHIVE.md")))
HARNESS = Path(os.environ.get("NIGHTLY_HARNESS", str(HOME / "pi-harness" / "harness.py")))
STATE_DIR = Path(os.environ.get("NIGHTLY_STATE_DIR", str(HOME / ".pi-nightly-orders")))
LOG_DIR = Path(os.environ.get("NIGHTLY_LOG_DIR", str(HOME / "automation" / "logs")))
LOCK_FILE = STATE_DIR / "lock"
STATE_FILE = STATE_DIR / "state.json"

MAX_ORDERS = int(os.environ.get("NIGHTLY_MAX_ORDERS", "8"))
PER_ORDER_TIMEOUT = int(os.environ.get("NIGHTLY_ORDER_TIMEOUT", "900"))
MAX_ATTEMPTS = int(os.environ.get("NIGHTLY_MAX_ATTEMPTS", "3"))
WAIT_FREE_HARNESS = int(os.environ.get("NIGHTLY_WAIT_FREE", "900"))

TG_TOKEN = os.environ.get("TG_NIGHTLY_BOT_TOKEN", "")
TG_CHAT_IDS = [
    c.strip() for c in os.environ.get("TG_NIGHTLY_CHAT_IDS", "").split(",") if c.strip()
]

DRY_RUN = "--dry-run" in sys.argv

# --- consignes ajoutées à chaque ordre (le modèle actuel, petit, a
# besoin de règles explicites ; cf. leçons uptime-kuma du 20/11) -------
INSTRUCTIONS = """

--- Consignes d'exécution (obligatoires) ---
1. Avant d'agir, vérifie par toi-même que cet ordre n'a pas déjà été
exécuté (état réel du système : commandes, fichiers, logs). S'il est
déjà fait, réponds « DÉJÀ FAIT » suivi de la preuve, et ne modifie rien.
2. Rapporte les sorties des commandes brutes, mot pour mot. Si une
commande échoue, écris « ÉCHEC » avec l'erreur exacte. N'invente jamais
un résultat : pas de sortie = pas de preuve = ÉCHEC.
3. N'utilise aucune commande qui demande une confirmation interactive
(rm, mv, systemctl restart, docker restart) : personne ne peut
confirmer la nuit. Si l'ordre en exige une, réponds « À FAIRE
MANUELLEMENT » et explique la marche à suivre.
4. Ne redémarre jamais n8n ni PostgreSQL.
5. Termine par une ligne « BILAN : » qui résume l'action en une phrase."""


def log(msg: str) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line)
    with open(LOG_DIR / "nightly-orders-last.txt", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def acquire_lock() -> bool:
    """Un seul worker à la fois (flock non bloquant)."""
    import fcntl

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    fh = open(LOCK_FILE, "w")
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


def harness_busy() -> bool:
    """Vrai si un harness.py tourne déjà (ordre interactif Bot-pi-agent).
    Cible un argument exact « harness.py » ou « …/harness.py » : un simple
    « harness.py » noyé dans une autre chaîne (éditeur, grep, log) ne compte
    pas."""
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit() or proc.name == str(os.getpid()):
            continue
        try:
            args = (proc / "cmdline").read_bytes().decode("utf-8", "replace").split("\0")
        except OSError:
            continue
        for a in args:
            if a == "harness.py" or a.endswith("/harness.py"):
                return True
    return False


def parse_orders(text: str) -> list[str]:
    """Extrait les ordres en attente, tolérant au format (le fichier est
    écrit par le script Bot-vps : lignes de texte libre, puces ou pas)."""
    orders = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", ">", "<!--", "---", "===")):
            continue
        line = re.sub(r"^[-*•]\s+", "", line)       # puces
        line = re.sub(r"^\d+[.)]\s+", "", line)     # numérotation
        if not line:
            continue
        low = line.lower()
        if line.startswith(("[x]", "~~")) or low.startswith(("[x]", "~~")):
            continue  # déjà traité
        if len(line) > 1500:
            line = line[:1500]
        orders.append(line)
    return orders


def load_state() -> dict:
    if STATE_FILE.is_file():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def save_state(state: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(
        json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8"
    )


def run_harness(order: str) -> tuple[int, str]:
    """Exécute un ordre via harness.py --ask. argv figé, jamais de shell."""
    prompt = order + INSTRUCTIONS
    argv = [sys.executable, str(HARNESS), "--ask", prompt]
    try:
        proc = subprocess.run(
            argv, cwd=str(HOME), capture_output=True, text=True,
            timeout=PER_ORDER_TIMEOUT,
        )
        out = (proc.stdout or "").strip()
        err = (proc.stderr or "").strip()
        return proc.returncode, (out + ("\n[stderr] " + err if err else ""))[-4000:]
    except subprocess.TimeoutExpired:
        return 124, f"ÉCHEC timeout : l'ordre a dépassé {PER_ORDER_TIMEOUT} s."
    except Exception as e:  # noqa: BLE001
        return 1, f"ÉCHEC technique ({type(e).__name__}) : {e}"


def classify(returncode: int, output: str) -> str:
    if returncode != 0:
        return "ÉCHEC"
    if "DÉJÀ FAIT" in output:
        return "DÉJÀ FAIT"
    if "À FAIRE MANUELLEMENT" in output:
        return "MANUEL"
    if "ÉCHEC" in output:
        return "ÉCHEC"
    return "FAIT"


def bilan_of(output: str) -> str:
    for line in output.splitlines():
        if line.strip().upper().startswith("BILAN"):
            return line.strip()[:500]
    return output.strip().replace("\n", " ⏎ ")[:300] or "(sortie vide)"


def remove_line(text: str, order: str) -> str:
    """Retire l'ordre (toute variante de formatage) du fichier."""
    lines = text.splitlines()
    kept = []
    target = order.strip()
    for raw in lines:
        candidate = re.sub(r"^[-*•]\s+", "", raw.strip())
        candidate = re.sub(r"^\d+[.)]\s+", "", candidate)
        if candidate != target:
            kept.append(raw)
    return "\n".join(kept).rstrip() + "\n" if kept else ""


def send_telegram(report: str) -> None:
    """Rapport consolidé sur Bot-vps. Sans token : sorti en log (tests)."""
    if not TG_TOKEN or not TG_CHAT_IDS:
        log("TG_NIGHTLY_BOT_TOKEN absent : rapport non envoyé, log local uniquement.")
        return
    for i in range(0, len(report), 3900):
        chunk = report[i : i + 3900]
        for chat_id in TG_CHAT_IDS:
            data = urllib.parse.urlencode(
                {"chat_id": chat_id, "text": chunk}
            ).encode()
            req = urllib.request.Request(
                f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", data=data
            )
            try:
                urllib.request.urlopen(req, timeout=30)
            except Exception as e:  # noqa: BLE001
                log(f"Échec envoi Telegram ({type(e).__name__}) : {e}")


def main() -> int:
    if not acquire_lock():
        log("Un worker tourne déjà, arrêt.")
        return 0

    if not ORDRES.is_file():
        log(f"{ORDRES} introuvable : rien à faire.")
        return 0

    orders = parse_orders(ORDRES.read_text(encoding="utf-8"))
    if not orders:
        log("File vide : rien à faire.")
        return 0

    if DRY_RUN:
        print(f"DRY-RUN : {len(orders)} ordre(s) détecté(s) :")
        for i, o in enumerate(orders, 1):
            print(f"  {i}. {o[:200]}")
        print("Aucune exécution (mode --dry-run).")
        return 0

    # Ne pas concurrencer un ordre interactif Bot-pi-agent en cours.
    deadline = time.time() + WAIT_FREE_HARNESS
    while harness_busy() and time.time() < deadline:
        log("harness.py occupé (ordre interactif), attente 60 s…")
        time.sleep(60)
    if harness_busy():
        send_telegram("🌙 Worker de nuit annulé : un ordre interactif occupe "
                      "encore l'agent. File ORDRES.md intacte, réessayée demain.")
        log("harness.py toujours occupé, abandon du run.")
        return 0

    log(f"{len(orders)} ordre(s) en attente, traitement (max {MAX_ORDERS}).")
    state = load_state()
    report = [f"🌙 Worker de nuit du {datetime.now().strftime('%d/%m/%Y %H:%M')} — "
              f"{min(len(orders), MAX_ORDERS)} ordre(s) traité(s) :"]
    text = ORDRES.read_text(encoding="utf-8")
    treated = 0

    for order in orders[:MAX_ORDERS]:
        key = hashlib.sha1(order.encode("utf-8")).hexdigest()
        attempts = state.get(key, {}).get("attempts", 0) + 1
        log(f"Ordre {treated + 1}/{min(len(orders), MAX_ORDERS)} : {order[:120]}…")

        returncode, output = run_harness(order)
        status = classify(returncode, output)
        bilan = bilan_of(output)

        if status in ("FAIT", "DÉJÀ FAIT", "MANUEL"):
            text = remove_line(text, order)
            state.pop(key, None)
            icon = {"FAIT": "✅", "DÉJÀ FAIT": "☑️", "MANUEL": "✋"}[status]
            report.append(f"{icon} {status} — {order[:150]}\n   {bilan}")
        elif status == "ÉCHEC":
            state[key] = {"attempts": attempts, "last": datetime.now().isoformat()}
            if attempts >= MAX_ATTEMPTS:
                text = remove_line(text, order)
                state.pop(key, None)
                report.append(
                    f"⛔ ABANDONNÉ (3 échecs) — {order[:150]}\n   {bilan}\n"
                    f"   → ordre retiré de la file, à traiter manuellement."
                )
            else:
                report.append(
                    f"❌ ÉCHEC (tentative {attempts}/{MAX_ATTEMPTS}, sera retenté) — "
                    f"{order[:150]}\n   {bilan}"
                )
                log(f"échec, tentative {attempts}/{MAX_ATTEMPTS}, ordre laissé en file.")
        treated += 1

        save_state(state)
        ORDRES.write_text(text, encoding="utf-8")

        # Trace durable dans l'archive (ORDRES.md reste propre pour Bot-vps).
        if status in ("FAIT", "DÉJÀ FAIT", "MANUEL") or (
            status == "ÉCHEC" and attempts >= MAX_ATTEMPTS
        ):
            stamp = datetime.now().strftime("%d/%m/%Y %H:%M")
            entry = f"- [{status}] {stamp} — {order}\n    bilan : {bilan}\n"
            with open(ARCHIVE, "a", encoding="utf-8") as f:
                f.write(entry)

    if orders[MAX_ORDERS:]:
        report.append(
            f"⏳ {len(orders[MAX_ORDERS:])} ordre(s) restant(s) en file pour la nuit "
            f"prochaine (plafond {MAX_ORDERS}/nuit)."
        )

    report.append("— fin du rapport du worker de nuit")
    send_telegram("\n".join(report))
    log("Run terminé.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
