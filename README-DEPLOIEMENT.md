# Worker de nuit ORDRES.md → Pi Harness — déploiement (v1.1)

**Date** : 30/11/2026 (v1.1 : trace ETAT-VPS.md) · **Objectif** : tous les jours
à 01h00, l'agent du VPS traite les ordres stockés par Bot-vps dans ORDRES.md,
vérifie qu'ils ne sont pas déjà faits, les nettoie de la file une fois
terminés, laisse sa trace dans ETAT-VPS.md et envoie le rapport consolidé
sur Telegram (Bot-vps).

## Répartition actée des deux bots

- **Bot-pi-agent** (écouteur Telegram direct, tel quel) : petites actions
  légères et rapides à la demande + préparation des déploiements.
- **Bot-vps** : rapports complets existants (audits GitHub, watchdog…) +
  stockage des ordres (texte libre → empilement dans ORDRES.md, `/ordres`,
  `/ok`) + canal du rapport de nuit.

## Ce que fait le worker (chaîne complète)

```mermaid
flowchart LR
    A[Emmanuel empile des ordres\nvia Bot-vps → ORDRES.md] --> B[01h00 : timer systemd]
    B --> C[nightly_orders.py\nverrou + file vide ? sortie à 0 coût]
    C --> D[Pour chaque ordre :\nharness.py --ask\n+ consignes idempotence]
    D --> E{Résultat}
    E -- FAIT / DÉJÀ FAIT --> F[✅ nettoyé de la file\n+ archivé avec bilan]
    E -- MANUEL --> G[✋ nettoyé, signalé\n« à faire manuellement »]
    E -- ÉCHEC --> H[❌ reste en file,\nretenté la nuit suivante]
    H -- 3 échecs --> I[⛔ abandonné, retiré,\n« à traiter manuellement »]
    F --> J[Rapport consolidé\nsur Bot-vps]
    G --> J
    H --> J
    I --> J
    J --> K[Trace compacte dans\nETAT-VPS.md]
```

**Idempotence à deux niveaux** (exigence du 30/11) :

1. *Script* : un ordre réussi est retiré de ORDRES.md et archivé dans
   `ORDRES-ARCHIVE.md` avec date + bilan → jamais retraité. Un ordre en échec
   reste en file et est retenté les nuits suivantes (max 3, compteur dans
   `~/.pi-nightly-orders/state.json`), puis abandonné avec trace.
2. *Agent* : chaque ordre part avec la consigne « vérifie par toi-même que
   cet ordre n'a pas déjà été exécuté ; si oui réponds DÉJÀ FAIT avec la
   preuve, sans rien modifier ».

**Trace ETAT-VPS.md** (v1.1, comportement conservé à moyen terme) : chaque
session du worker avec au moins un ordre traité ajoute un bloc compact
dans `~/ETAT-VPS.md` : horodatage + une ligne par ordre `[statut] ordre —
bilan`. Format volontairement court car ce fichier est surveillé (alerte
8 Ko, rotation 10 Ko par le timer existant). Désactivable avec
`NIGHTLY_ETAT_FILE=` (vide) dans l'env.

**Gardes du worker** :

- consigne anti-invention : sorties brutes mot pour mot, ÉCHEC explicite,
  jamais de résultat inventé (leçon uptime-kuma du 20/11) ;
- aucune commande à confirmation interactive (rm/mv/systemctl restart/
  docker restart) : la nuit personne ne peut confirmer → l'agent répond
  « À FAIRE MANUELLEMENT » ;
- jamais de redémarrage n8n/PostgreSQL ;
- plafond 8 ordres/nuit (le reste attend la nuit suivante), 15 min max par
  ordre, attente de 15 min si un ordre interactif Bot-pi-agent est en cours ;
- file vide = sortie immédiate silencieuse, **0 appel API, 0 coût, 0 trace**.

## Contenu de l'archive

| Fichier | Destination sur le VPS |
|---|---|
| `nightly_orders.py` | `/home/ubuntu/automation/scripts/` (upload via fichiers.rennesdev.fr) |
| `nightly-orders.service` | écrit par l'agent dans `~/nightly-units/`, copié en sudo vers `/etc/systemd/system/` |
| `nightly-orders.timer` | idem |
| `README-DEPLOIEMENT.md` | ce fichier |
| `test/` | tests hors-ligne (run_tests.sh, stub_harness.py) |

## Procédure — flux « ordre Telegram + PuTTY » (choix du 30/11)

Ce qui est dans les compétences de l'agent se fait par **ordre Telegram**
(passé à Bot-pi-agent) ; ce qui demande sudo se fait en **PuTTY**. Le code
est livré par fichier (jamais dans un message).

### Étape A — uploader le script (sans SSH)

Via fichiers.rennesdev.fr : poser `nightly_orders.py` dans
`/home/ubuntu/automation/scripts/`.

### Étape B — ordre Telegram n° 1 : préparation par l'agent

Texte de l'ordre (voir aussi la conversation Vibe du 30/11) :

> ORDRE : préparer le déploiement du worker de nuit (traitement automatique
> de ORDRES.md à 01h00). Tu ne fais QUE la préparation dans tes
> compétences : pas de sudo, pas de restart, aucune modification de .env.
> Si un prérequis manque, fais un STOP propre et dis lequel, n'improvise
> rien. PRÉREQUIS : je viens de déposer
> /home/ubuntu/automation/scripts/nightly_orders.py via
> fichiers.rennesdev.fr.
> ÉTAPE 1 : affiche brutes les 15 premières lignes de ce script et confirme
> que sa docstring contient « Worker de nuit ».
> ÉTAPE 2 : find /home/ubuntu -maxdepth 3 -name "ORDRES*.md" puis affiche
> mot pour mot le contenu du ORDRES.md trouvé. Si aucun : STOP.
> ÉTAPE 3 : systemctl status vps-tgbot (le chemin ExecStart donne le
> script), puis affiche brutes ses 30 premières lignes. Dis si les ordres
> arrivent bien dans le ORDRES.md trouvé à l'étape 2.
> ÉTAPE 4 : crée par write_file /home/ubuntu/nightly-units/nightly-orders.service
> et /home/ubuntu/nightly-units/nightly-orders.timer avec les contenus
> exacts que je te donne dans ce message (voir ci-dessous).
> ÉTAPE 5 : vérifie bruts les deux fichiers créés, puis dans ton rapport :
> toutes les sorties brutes mot pour mot (erreur exacte si une commande
> est refusée, n'invente jamais), et la liste exacte des commandes PuTTY
> qui me restent. Finis par « BILAN : » en une phrase.
>
> nightly-orders.service :
> [Unit]
> Description=Worker de nuit : traite la file ORDRES.md via Pi Harness
> After=network-online.target
> Wants=network-online.target
> [Service]
> Type=oneshot
> User=ubuntu
> WorkingDirectory=/home/ubuntu
> EnvironmentFile=-/home/ubuntu/.pi-nightly-orders.env
> ExecStart=/usr/bin/python3 /home/ubuntu/automation/scripts/nightly_orders.py
> TimeoutStartSec=3h
>
> nightly-orders.timer :
> [Unit]
> Description=Worker de nuit - lancement a 01h00 (Europe/Paris)
> [Timer]
> OnCalendar=*-*-* 01:00:00 Europe/Paris
> Persistent=true
> RandomizedDelaySec=300
> Unit=nightly-orders.service
> [Install]
> WantedBy=timers.target

### Étape C — PuTTY (sudo, ~2 min)

```bash
chmod 700 ~/automation/scripts/nightly_orders.py
python3 -m py_compile ~/automation/scripts/nightly_orders.py
python3 ~/automation/scripts/nightly_orders.py --dry-run
sudo cp ~/nightly-units/nightly-orders.service ~/nightly-units/nightly-orders.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now nightly-orders.timer
systemctl list-timers | grep nightly
```

### Étape D — rapport de nuit (optionnel mais recommandé)

Via fichiers.rennesdev.fr, créer `~/.pi-nightly-orders.env` (chmod 600) :

```
TG_NIGHTLY_BOT_TOKEN=LE_TOKEN_DU_BOT_VPS_ICI
TG_NIGHTLY_CHAT_IDS=8634051625
```

Token du bot Bot-vps (jamais dans un chat, jamais commité). Sans ce fichier,
le worker tourne quand même : le rapport part seulement dans le log
(`-` devant EnvironmentFile = fichier optionnel).

### Étape E — test immédiat (sans attendre 01h00)

Empiler 1-2 ordres bénins via Bot-vps (« uptime ? », « mémoire et disque »),
puis :

```bash
sudo systemctl start nightly-orders.service
journalctl -u nightly-orders -n 30 --no-pager
cat ~/ORDRES.md ~/ORDRES-ARCHIVE.md
tail -15 ~/ETAT-VPS.md
```

Attendu : ordres traités, ORDRES.md nettoyé, archive + trace ETAT-VPS.md
créées, rapport sur Bot-vps (si étape D faite).

### Étape F — ordre Telegram n° 2 : validation par l'agent

> ORDRE : validation du worker de nuit. Affiche mot pour mot : 1) tail -30
> de /home/ubuntu/automation/logs/nightly-orders-last.txt ; 2) cat
> ~/ORDRES-ARCHIVE.md ; 3) tail -30 de ~/ETAT-VPS.md ; 4) systemctl status
> nightly-orders.timer. Vérifie que la dernière trace « Worker de nuit »
> dans ETAT-VPS.md correspond à l'archive. Rapporte tout brut, finis par
> « BILAN : ».

## Rollback

```bash
sudo systemctl disable --now nightly-orders.timer
sudo rm /etc/systemd/system/nightly-orders.{service,timer}
rm /home/ubuntu/automation/scripts/nightly_orders.py
rm -rf ~/.pi-nightly-orders ~/nightly-units
```

## Points d'attention

- **Modèle** : le harness est repassé sur l'API Mistral (crédit rétabli,
  30/11/2026). Chaque ordre de nuit = 1 conversation API : file vide = 0
  appel. Surveiller les premières nuits, ordres simples et vérifiables.
- **02h00 : backup.sh tourne déjà** (cron `0 2 * * *`) : le worker à 01h00
  doit finir avant, d'où le plafond 8 ordres × 15 min max.
- ⚠️ Rappel du bug récurrent du VPS : vérifier les noms exacts des fichiers
  d'unité (tiret) et l'absence de wrapper tiret/underscore inversé.
- Le rapport du worker arrive sur Bot-vps, pas sur Bot-pi-agent (choix du
  30/11 : Bot-vps = rapports complets + stockage des ordres).
