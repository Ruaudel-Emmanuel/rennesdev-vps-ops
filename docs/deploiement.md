# Guide de déploiement sur un nouveau VPS

> Cible : Ubuntu 24.04 LTS, Docker installé, domaine pointé vers le VPS.

## 1. Prérequis

```bash
sudo apt update && sudo apt install -y docker.io docker-compose-plugin git curl fail2ban ufw
sudo ufw allow 22/80/443/tcp && sudo ufw enable
# SSH par clé uniquement : /etc/ssh/sshd_config -> PasswordAuthentication no
```

## 2. Cloner le dépôt

```bash
git clone https://github.com/<owner>/rennesdev-vps-ops.git /home/ubuntu/projects/rennesdev-vps-ops
cd /home/ubuntu/projects/rennesdev-vps-ops
chmod 750 scripts/*.sh && chmod 640 scripts/*.py
```

## 3. Secrets (root-only, jamais commités)

```bash
sudo install -m 600 /dev/null /etc/vps-watchdog-telegram.env
sudo tee -a /etc/vps-watchdog-telegram.env <<'EOF'
TG_BOT_TOKEN="000000000:AA..."
TG_CHAT_ID="000000000"
EOF
sudo install -m 600 /dev/null /etc/vps-github.env
echo 'GITHUB_PAT="ghp_..."' | sudo tee /etc/vps-github.env > /dev/null
```

## 4. Déployer les scripts et les unités systemd

```bash
sudo cp scripts/vps-*.sh scripts/git-cred-helper.sh /usr/local/bin/
sudo cp scripts/vps-tgbot.py /usr/local/bin/
sudo chmod 750 /usr/local/bin/vps-*.sh /usr/local/bin/git-cred-helper.sh
sudo chmod 640 /usr/local/bin/vps-tgbot.py

sudo cp systemd/*.service systemd/*.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now vps-tgbot.service vps-watchdog.timer vps-metrics-report.timer vps-daily-journal.timer
```

## 5. Vérifications

```bash
systemctl list-timers | grep vps          # tous les timers actifs
sudo journalctl -u vps-watchdog.service -n 20   # dernier passage du watchdog
sudo systemctl start vps-watchdog.service        # test manuel du watchdog
vps-tg.sh "test déploiement"                      # test Telegram (via sudo bash si besoin)
```

## 6. Test de panne du watchdog (sans alerte réelle)

Copier le script en local, abaisser les seuils, bouchonner Telegram et vps-issue :

```bash
sed -e 's|/etc/vps-watchdog-telegram.env|/tmp/fake-tg.env|' \
    -e 's|/var/lib/vps-watchdog|/tmp/wd-state|' \
    -e 's|-ge 95|-ge 1|' scripts/vps-watchdog.sh > /tmp/wd-test.sh
chmod +x /tmp/wd-test.sh && /tmp/wd-test.sh   # doit détecter une "anomalie" et loguer l'envoi
```

Le passage « tout est normal » (seuils d'origine) doit afficher ✅ et clôturer
automatiquement les issues « Watchdog VPS : » ouvertes.
