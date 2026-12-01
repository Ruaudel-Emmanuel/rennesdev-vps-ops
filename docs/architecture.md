# Architecture d'exploitation du VPS

Schéma de la supervision et des automatisations (anonymisé : domaine générique).

```mermaid
flowchart TB
    subgraph VPS["VPS (Ubuntu)"]
        subgraph Timers["systemd timers"]
            T1["watchdog.timer — 15 min"]
            T2["metrics-report.timer — 08h00"]
            T3["daily-journal.timer — 23h00"]
            T4["backup timers — hebdo/dimanche"]
            T5["tgbot.service — permanent"]
        end
        T1 --> W["scripts/vps-watchdog.sh\ndisque, RAM, Docker, HTTPS"]
        T2 --> M["scripts/vps-metrics-report.sh"]
        T3 --> J["scripts/vps-daily-journal.sh\n→ repo VPS-Rennesdev.fr (jours/)"]
        T4 --> B["scripts/vps-backup-*.sh\n→ Kopia chiffré vers PC (Tailscale)"]
        T5 --> BOT["scripts/vps-tgbot.py\n/backup /status /ordres /ok"]
        W -->|anomalie| TG["API Telegram\nalerte + issue GitHub (vps-issue.sh)"]
        W -->|tout vert| ISS["clôture auto des issues watchdog"]
        M --> TG
        B --> TG
        BOT <-->|long polling| TG
        J --> GH["repo VPS-Rennesdev.fr\ncommit auto 23h00"]
    end
    TG --> USER([Telegram — téléphone])
    GH --> AUD["GitHub-Auditor (n8n, 06h00)"]
```

## Points clés

- **Watchdog** (`vps-watchdog.sh`, toutes les 15 min) : disque ≥ 95 %, RAM ≥ 90 %,
  conteneurs Docker attendus, HTTPS public. Anti-spam : cooldown 6 h par anomalie.
  Chaque alerte fraîche ouvre une **issue GitHub** (`vps-issue.sh`) clôturée
  automatiquement au prochain passage vert.
- **Bot Telegram** (`vps-tgbot.py`, service permanent) : commandes de contrôle +
  ordres libres enregistrés dans `ORDRES.md`.
- **Sauvegardes** : Kopia (chiffré, versionné) vers le PC personnel via Tailscale.
- **Journal** : `jours/YYYY-MM-DD.md` poussé chaque soir sur le dépôt public
  `VPS-Rennesdev.fr`.
- **Audits GitHub** : timers dédiés (secret-scan, link-checker, github-cleanup,
  actions-audit) avec rapports Telegram.

## Sécurité

- Secrets uniquement dans `/etc/vps-*.env` (root, 600) — jamais dans git.
- Scripts déployés en `750` (`.sh`) / `640` (`.py`).
- UFW 22/80/443, fail2ban, SSH par clé, Tailscale pour l'accès privé.
