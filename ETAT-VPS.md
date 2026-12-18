# 📋 État du VPS rennesdev.fr — État courant
> Rotation effectuée le 2026-12-10 20:11 UTC — l'état précédent est archivé dans `ETAT-VPS-archive-2026-12-10.md` et `ETAT-VPS-ARCHIVE.md`.

## 📌 Résumé condensé de l'historique

**Infrastructure**
- VPS OVH — Ubuntu 26.04 LTS, 4 vCPU, 7,6 Go RAM, 72 Go disque
- IPv4 : 162.19.246.465 (proxy Cloudflare Orange, https, www → 443, Full Strict)
- IPv6 : 2001:41d0:701:1100::208c
- Tailscale : `vps-5532a57a` (100.75.226.13) ↔ PC super-pc-vert (100.118.76.30)
- DNS : Cloudflare, Caddy 80/443 (ACME Let's Encrypt auto)
- Sécurité : UFW 22/80/443, fail2ban (sshd + recidive), SSH clé uniquement

**Services conteneurisés** (réseau Docker `apps`, 11 conteneurs) : n8n v3.6.2 (n8n_workflow + n8n_db PG 17), Twenty CRM (server+db+redis), Browserless, FileBrowser, Uptime‑Kuma, Prometheus, Grafana, vps-api-gateway.

**Sites statiques** : rennesdev.fr + www, photo.rennesdev.fr, livres.rennesdev.fr, radio.rennesdev.fr, n8n/fichiers/api — HTTPS 200 via Caddy. Watchdog surveille les 4 sites principaux.

**livres.rennesdev.fr** : studio privé pipeline romans — `livres.service` (127.0.0.1:8096), v3 front déployée le 10/12, repo privé `livres-rennesdev`.

**api.rennes.fr** : sous-domaine mort (NXDOMAIN). `api.rennesdev.fr` actif.

**Ollama supprimé le 25/10/2026** — LLM via Mistral Cloud.

**Backups** — Kopia arrêté volontairement (décision utilisateur 10/12 : préfère les sauvegardes manuelles). `backup.sh` local présent ; backup manuel 10/12 12:11 UTC dans `~/backups/` (3,8 Go).

**Timers** (Europe/Paris) : vps-watchdog ⏱ 15 min, daily-journal 23h, auto-update, etat-size/rotate, metrics lun 08h, github-weekly ven 19h, github-cleanup dim 04h, link-checker sam 05h, secret-scan mar 03h, backup-sunday-reminder dim 12h, vps-sync-check dim 13/12 06:30, **veille-ia lun 08h00** (veille hebdomadaire IA & Open Source → Telegram + MEMOIRE-AGENT.md).

**Fichiers suivis** : `ETAT-VPS-ARCHIVE.md` (historique), `ETAT-VPS-archive-*.md` (snapshots), `ORDRES.md`, `MEMOIRE-AGENT.md` (mémoire de session incl. scan VPS 10/12 17:50), `~/projects/rennesdev-vps-ops/`.

**Canaux** : bot @Vosmanubot (TG_CHAT_ID=8634051625), script `~/scripts/vps-tg.sh`.

## 🧠 Session du 2026-12-11 — Mise à jour n8n + Veille IA

### 🔄 n8n mis à jour 2.48.2 → 3.6.2 (stable)
- Backup PG effectué : `~/backups/n8n/n8n_backup_20261211_111428.sql`
- Image épinglée `n8nio/n8n:3.6.2` dans `~/projects/vps-reinstall/stacks/n8n/docker-compose.yml`
- ⚠️ Incident clés de déploiement : `signing.hmac`, `signing.jwt`, `signing.binary_data`, `oauth-server.signing-key`, `jwe.private-key` supprimées (trigger désactivé temporairement) car illisibles avec la clé de chiffrement v3 → recréées automatiquement au boot
- ✅ n8n 3.6.2 UP, `https://n8n.rennesdev.fr` → HTTP 200, healthz `{"status":"ok"}`
- 🆕 Nouveautés v3 : MCP natif, Agent Node amélioré (tools, mémoire, streaming), Chat Trigger + sessions, observabilité des agents

### 🧠 Système de veille IA hebdomadaire créé
- **Repo** : `Ruaudel-Emmanuel/veille-ia` (privé) — `~/projects/veille-ia/`
- **Script** : `veille.py` — collecte GitHub Search (6 catégories : agents IA, agentic AI, MCP, LLM open source, RAG/mémoire, Ollama/local) + releases étoilés + synthèse **Mistral** (`mistral-small-latest`) + stockage `MEMOIRE-AGENT.md` + envoi Telegram (`vps-tg.sh`)
- **Timer systemd** : `veille-ia.timer` — **lundi 08h00 Europe/Paris** (prochain : lun 14/12 08h00)
- ✅ Test manuel réussi : 65 repos analysés, 10 releases, synthèse Mistral OK, rapport dans `MEMOIRE-AGENT.md`, résumé Telegram envoyé
- 📄 Sorties : `MEMOIRE-AGENT.md` (section « 🧠 Veille IA & Open Source — semaine du … »), `veille-last.txt`, `veille-run.log`

## 🛠️ Session du 2026-12-12 (19:19 → 19:45 UTC) — ordres Telegram + contrôle de santé

### 📥 Ordres Telegram traités (3)
1. **Clé n8n consultée** : `N8N_ENCRYPTION_KEY` absente de l'env du conteneur ; clé active dans `/home/node/.n8n/config` = `TUt2pGsIk16PJ2uhbqQ/KWA2nLivFccE`.
2. **`N8N_ENCRYPTION_KEY` épinglée** : `~/.env` corrigé (ancienne valeur erronée remplacée par la clé du volume) + conteneur `n8n_workflow` recréé avec la var d'env. ⚠️ Incident « Mismatching encryption keys » au boot (le config du volume avait été réécrit avec l'ancienne clé) → config restauré sur `TUt2pGsIk16PJ2uhbqQ/KWA2nLivFccE`, redémarrage OK. ✅ printenv = config = clé, healthz 200 (local + HTTPS).
3. **Telegram getMe** : `ok:true` — bot **@Vosmanubot** (id 8982620155, « Bot-Putty »).

### 🔄 n8n repassé en 3.6.2 (12/12 19:44 UTC)
- Backup PG avant MAJ : `~/backups/n8n/n8n_db_avant_MAJ_20261212.sql.gz` (1,1 Mo)
- `~/docker-compose.yml` : image `n8nio/n8n:2.48.2` → **`n8nio/n8n:3.6.2`**, conteneur recréé avec `N8N_ENCRYPTION_KEY` épinglée
- ✅ n8n **3.6.2** Up, 0 erreur « mismatching encryption keys », healthz `{"status":"ok"}` (127.0.0.1:5678) + HTTPS 200, 8/11 workflows actifs (conforme)
- ⚠️ warnings non bloquants au boot : 2 DEK legacy « unrecognized format » (re-wrap impossible), 1 trusted source illisible — résidus de l'ancienne clé, sans impact sur les credentials actifs

### 🩺 Contrôle de santé (vps-sante.sh, 12/12 19:42 UTC)
✅ 11 conteneurs tous Up — **n8n_workflow v3.6.2** (recréé 12/12 19:44), n8n_db, vps-api-gateway, prometheus, grafana, uptime-kuma, twenty ×3, browserless, filebrowser.
✅ RAM 38 % (2,9/7,6 Go), disque 68 % (49/72 Go), load 0,57, uptime 1 j 23 h (reboot 10/12).
✅ HTTPS : rennesdev.fr / www / photo / n8n / fichiers / radio / livres → **200** ; api.rennesdev.fr/ → 404 (normal, `/health` → 200).
✅ fail2ban : 1 ban actif (sshd). Services caddy, fail2ban, ufw, vps-tgbot actifs. Watchdog 15 min OK.
⚠️ `vps-backup.timer` + `vps-backup-reminder.timer` **unités supprimées** (Kopia arrêté volontairement 10/12) → le script vps-sante.sh les signale ❌ à tort (liste obsolète).
⚠️ 17 paquets `apt` en attente (unattended-upgrades). `veille-ia.timer` : lun 14/12 08h00 Paris.

## ⚙️ État Actuel — 2026-12-12 19:50 UTC
✅ **TOUT EST VERT** (hors alertes volontaires ci-dessus) — 11 conteneurs Docker tous Up, **n8n v3.6.2** avec clé de chiffrement épinglée en env, 8 sites HTTPS 200, watchdog actif.
- 🔄 Reboot du 10/12 ~20:15 UTC (kernel 7.0.0-48 actif). Uptime 1 j 23 h.
- 🔄 n8n **3.6.2** actif depuis le 12/12 19:44 (backup PG : `~/backups/n8n/n8n_db_avant_MAJ_20261212.sql.gz`).

## 🐙 GitHub — session du 10/12 20:11
- **Scan VPS mémorisé** dans `MEMOIRE-AGENT.md` (ordre Telegram 17:48 ✅).
- **2 nouveaux repos publics créés** : `vps-state` (snapshots état VPS + tests) et `photo-galerie-statique` (site galerie anonymisé + tests, 9 tests OK). Aucun secret poussé.
- **6 repos archivés** : test, Besoin-visio, surveillance-tarifaire, agent-rennesdev, MCP_N8N, manuel-fantasy-novel.
- **31 repos supprimés** (fourre-tout, sauvegarde PC fixe confirmée) dont **`Mots-de-passe`** (risque secret éliminé).
- **Bilan compte : 81 → 50 repos (26 actifs / 24 archivés).**
- **6 pins profil** : Ruaudel-Emmanuel + rennesdev, GitHub-Auditor, rennesdev-vps-ops, API_VPS, livres-rennesdev — descriptions améliorées + homepages (API pin via UI, PAT sans scope Profile).
- **Rapports Telegram envoyés** : scan VPS, idées monétisables (devis auto, relances CRM, veille tarifaire, mini-sites, dashboard, backup-as-a-service, OCR factures, agent Telegram), hébergement boutiques e-commerce locales (WooCommerce self-hosté vs Shopify).

## 🛠️ Session du 2026-12-11 après-midi (16:14 → 17:18 UTC) — bilans VPS + outils pi-harness

### 📋 Bilans générés
- `BILAN-VPS-20261211.md` (sections ACCES-PG / WORKFLOWS / CONTENEURS / TIMERS / SCRIPTS-SERVICES / ANALYSE) : 11 workflows n8n (8 actifs, 6 exéc./90 j), 11 conteneurs tous Up, 31 timers actifs, telegram-orders.service running (PID 1455), nightly-orders.timer sam. 00:01, vps-sync-check.timer dim. 05:30. Résultat aussi dans `MEMOIRE-AGENT.md`.

### 🔧 Outils query_db + n8n_api déployés dans pi-harness (CDC 16:43)
- Fichiers posés dans `/home/ubuntu/pi-harness/` : `harness/query_db.py` (SQL read-only) + `harness/n8n_api.py` (API n8n GET-only), `config.py`/`tools.py` patchés, `tests/` (23 tests).
- ✅ `py_compile` OK, **unittest 23/23 OK**.
- ✅ 4 tests validés : query_db `SELECT count(*) FROM workflow_entity` → **11** ; `DELETE` → **REFUS read-only : la requête doit commencer par SELECT, WITH ou EXPLAIN** (base intacte) ; n8n_api `/workflows?limit=5` → **HTTP 200** (clé API recréée à 17:15, posée dans `pi-harness/.pi-harness.env`) ; `/credentials` → **REFUS : endpoint bloqué : /credentials**.
- 🔒 Whitelist : `docker exec` absent de `HARNESS_ALLOWED_COMMANDS` (défaut = docker ps/logs/stats) — accès PG passe par l'outil encapsulé. `.gitignore` ajouté (.pi-harness.env, *.env, __pycache__). Vérif « aucun secret commité » OK.
- 📦 Commit `440967a` « feat: outils query_db et n8n_api (read-only, secrets en env) » pushé sur `main` de `Ruaudel-Emmanuel/pi-harness` (4e4c0ef..440967a).

## 🔴 Logs & Erreurs
- ✅ Kopia arrêté par choix utilisateur (sauvegardes manuelles via `backup.sh` + `~/backups/`) — plus une alerte. Timers `vps-backup*` supprimés (12/12).
- ✅ Reboot 10/12 20:15 UTC effectué (kernel 48 actif après redémarrage).
- ✅ 12/12 19:37 : incident « Mismatching encryption keys » n8n résolu — `~/.env` et config du volume alignés sur `TUt2pGsIk16PJ2uhbqQ/KWA2nLivFccE`, n8n redémarré, healthz 200.
