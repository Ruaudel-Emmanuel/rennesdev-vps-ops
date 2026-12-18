#!/usr/bin/env python3
"""sites_check.py — contrôle mensuel des 4 sites rennesdev.fr (1er du mois, 09h20).

Vérifie pour chaque site (rennesdev.fr, dev., depannage., photo.) :
  - HTTP 200 sur la page d'accueil
  - prix affichés attendus (40 €/60 € depannage, Cadrage 250 € hub, 250/900/1 200 € dev)
  - formulaire Tally WO26DL présent (data-tally-open="WO26DL")
  - og:image déclaré et vivant (HTTP 200)
  - toutes les images <img> servies (HTTP 200) et < 400 Ko
  - galerie photo >= 6 images

Rapport [OK]/[ÉCHEC] + BILAN. Envoi Telegram si /etc/vps-watchdog-telegram.env
est lisible (TG_BOT_TOKEN + TG_CHAT_ID), sinon stdout (journal systemd).
Exit 0 si OK, 1 si ÉCHEC.
"""
import os
import re
import sys
import urllib.request
import urllib.error
import urllib.parse

SITES = {
    "https://rennesdev.fr": {
        "prix": ["40 €", "Cadrage à 250 €"],
        "galerie_min": 0,
    },
    "https://dev.rennesdev.fr": {
        "prix": ["250 €", "900 €", "1 200 €"],
        "galerie_min": 0,
    },
    "https://depannage.rennesdev.fr": {
        "prix": ["40 €", "60 €"],
        "galerie_min": 0,
    },
    "https://photo.rennesdev.fr": {
        "prix": [],
        "galerie_min": 6,
    },
}
TALLY_FORM = 'data-tally-open="WO26DL"'
IMG_MAX_OCTETS = 400 * 1024  # 400 Ko
TIMEOUT = 20
UA = {"User-Agent": "sites-check/1.0 (rennesdev.fr)"}


def fetch(url, max_bytes=None):
    """GET url. Retourne (status, content_bytes). Lève en cas d'erreur réseau."""
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        status = r.status
        if max_bytes is not None:
            data = r.read(max_bytes + 1)
        else:
            data = r.read()
    return status, data


def head_size(url):
    """Taille via HEAD (Content-Length), ou None si indisponible."""
    req = urllib.request.Request(url, headers=UA, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            cl = r.headers.get("Content-Length")
            return int(cl) if cl else None
    except Exception:
        return None


def resolve(base, src):
    if src.startswith("http://") or src.startswith("https://"):
        url = src
    elif src.startswith("//"):
        url = "https:" + src
    elif src.startswith("/"):
        url = base.rstrip("/") + src
    else:
        url = base.rstrip("/") + "/" + src
    # encode les espaces / caractères non-ASCII du path (garde scheme, domaine, / et ? intacts)
    p = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(p.path, safe="/")
    query = urllib.parse.quote(p.query, safe="=&")
    return urllib.parse.urlunsplit((p.scheme, p.netloc, path, query, p.fragment))


def check_site(base, spec, results):
    nom = base.replace("https://", "")
    # 1. HTTP 200 page d'accueil
    try:
        status, html_b = fetch(base)
        ok = status == 200
        results.append((ok, f"{nom} : HTTP {status} (attendu 200)"))
        if not ok:
            return  # rien d'autre de testable
        html = html_b.decode("utf-8", errors="replace")
    except Exception as e:
        results.append((False, f"{nom} : page injoignable ({e})"))
        return

    # 2. prix attendus
    for prix in spec["prix"]:
        ok = prix in html
        results.append((ok, f"{nom} : prix « {prix} » {'présent' if ok else 'ABSENT'}"))

    # 3. formulaire Tally WO26DL
    ok = TALLY_FORM in html
    results.append((ok, f"{nom} : formulaire WO26DL {'présent' if ok else 'ABSENT'}"))

    # 4. og:image vivant
    m = re.search(r'og:image"\s+content="([^"]+)"', html)
    if m:
        og = resolve(base, m.group(1))
        try:
            s, _ = fetch(og, max_bytes=IMG_MAX_OCTETS)
            ok = s == 200
            results.append((ok, f"{nom} : og:image {og} → HTTP {s}"))
        except Exception as e:
            results.append((False, f"{nom} : og:image {og} injoignable ({e})"))
    else:
        results.append((False, f"{nom} : aucune balise og:image"))

    # 5. images servies et < 400 Ko
    srcs = re.findall(r'<img[^>]*\ssrc="([^"]+)"', html)
    for src in srcs:
        url = resolve(base, src)
        try:
            taille = head_size(url)
            if taille is None:
                _, data = fetch(url, max_bytes=IMG_MAX_OCTETS + 1)
                taille = len(data)
            ok = taille < IMG_MAX_OCTETS
            results.append((ok, f"{nom} : image {src} → {taille} o (< 409600 attendu)"))
        except Exception as e:
            results.append((False, f"{nom} : image {src} injoignable ({e})"))

    # 6. galerie >= N photos
    if spec["galerie_min"]:
        n = len(srcs)
        ok = n >= spec["galerie_min"]
        results.append((ok, f"{nom} : galerie {n} images (≥ {spec['galerie_min']} attendu)"))


def send_telegram(text):
    """Envoi Telegram si config présente. Retourne True si envoyé."""
    conf = "/etc/vps-watchdog-telegram.env"
    if not os.path.isfile(conf):
        return False
    env = {}
    with open(conf) as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip()
    token = env.get("TG_BOT_TOKEN")
    chat = env.get("TG_CHAT_ID")
    if not token or not chat:
        return False
    # cap 4000 car. (limite API 4096, marge UTF-16)
    t = text.encode("utf-16-le")[:8000].decode("utf-16-le", "ignore")
    body = f"chat_id={chat}&text={urllib.request.quote(t)}".encode()
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200
    except Exception:
        return False


def main():
    results = []
    for base, spec in SITES.items():
        check_site(base, spec, results)

    total = len(results)
    ok_count = sum(1 for ok, _ in results if ok)
    bilan = "OK" if ok_count == total else "ÉCHEC"

    lines = [f"[{bilan}] sites_check — {ok_count}/{total} contrôles OK", ""]
    for ok, msg in results:
        lines.append(("✅ " if ok else "❌ ") + msg)
    lines.append("")
    lines.append(f"BILAN : {bilan} ({ok_count}/{total})")
    rapport = "\n".join(lines)

    print(rapport)
    sent = send_telegram(rapport)
    if sent:
        print("Rapport envoyé sur Telegram.")
    else:
        print("Pas de config Telegram trouvée → rapport reste dans le journal systemd.")
    sys.exit(0 if bilan == "OK" else 1)


if __name__ == "__main__":
    main()
