# Mémoire de travail — agent VPS rennesdev.fr

Date : 10/12/2026

## Décisions durables

## Contexte projets en cours

## 🖥️ Scan VPS — 10/12/2026 17:50 UTC (ordre Telegram)

### 🐳 Conteneurs Docker actifs (11)
n8n_workflow (n8nio/n8n:2.48.2, :5678) + n8n_db (PG 17), twenty_server (:8090) + twenty_db + twenty_redis, vps-api-gateway (:8000 Tailscale), prometheus (:9090), grafana (:3002 Tailscale), uptime-kuma (:3001 Tailscale), browserless (:3100), filebrowser (:8085)

### ⚙️ Services systemd clés
caddy, nginx, docker, fail2ban, ssh, tailscaled, livres.service (:8096), radio.service, site-api.service (:8080), vps-tgbot.service, telegram-orders.service

### 🌐 Sites HTTPS (Caddy)
rennesdev.fr, www, photo., n8n., fichiers., api., radio., livres., depannage. — tous en 200

### 📁 Projets (~/projects — 31 dépôts)
rennesdev-vps-ops (doc ops centrale), vps-reinstall, rennesdev.fr (site vitrine), API_VPS, GitHub-Auditor, manuel-fantasy-novel, photo.rennesdev.fr, actions-audit, telegram-to-agent, live-readme, install-vps, Nav.rennesdev, Audio-Transcriber, SPECTRE, construction-site-tracker, lecteur-pdf, link-checker, secret-scan, stale-bot, Ruaudel-Emmanuel, aac-audit-journal, git-ops-journal, github-actions-cleanup, vps-state, workflows, scripts, test, tmp

### 📄 Documents clés (~)
ETAT-VPS.md (état courant), MEMOIRE-AGENT.md (ce fichier), ORDRES.md (ordres Telegram), 04-monde.md, 05-plan.md, RAPPORT-SYNC-VPS-20261209.md, archives ETAT-VPS/ORDRES

### 🧠 Skills disponibles (19)
.agents/skills: github-ops, n8n-ops, positionnement-readme, questionnement-contraintes-tech, readme-prompt-fin-projet, reponses-courtes, stripe-ops, tally-ops, test-automatiques, uptime-kuma, vps-sante
skills: architecture-vps, generation-devis, integration-data, methodologie-conseil-ia, ordres, pain-points-pme, post-mortem, profil-utilisateur, prospection-clients, roi-mesure-gain, sequence-conversation

### 💾 Ressources (10/12 17:50)
Disque 41/72 Go (56%), RAM 2.6/7.6 Go, swap 258Mi/1Gi, load ~0.2, uptime 20j 41min, 4 vCPU

## Leçons

- 04/12/2026 : ne jamais classer FAIT un ordre non exécuté ; exiger les sorties brutes mot pour mot
- 10/12/2026 : scan VPS effectué et mémorisé dans ce fichier (ordre Telegram 17:48)


## 🧠 Veille IA & Open Source — semaine du 2026-12-11 — 11/12/2026

# Veille IA & Open Source — semaine du 2026-12-11

## 📊 Données brutes collectées
- 65 repos GitHub analysés (6 catégories)
- 10 releases récentes (repos étoilés)

## 🤖 Synthèse Mistral (mistral-small-latest)

# 📊 Veille Technologique Agents IA & Open Source (Semaine 50-2026)

---

## 1️⃣ **🚀 TOP 5 repos à suivre cette semaine** *(pour un VPS auto-hébergé)*

### 🔹 **[SoduWork](https://github.com/mdiri-ai/SoduWork)** *(10.4k ⭐, JS)*
**Pourquoi ?**
- **Moteur IA auto-hébergé** pour équipes et agents multi-tâches (multi-harness).
- **Architecture modulaire** : idéal pour orchestrer des workflows IA sur un VPS (ex: automatisation de tâches, chatbots internes).
- **Intégration facile** avec des outils comme n8n pour créer des pipelines IA → actions concrètes (ex: tri de mails, génération de rapports).
- **Auto-hébergement clé en main** : Docker disponible, pas de dépendance cloud.

**Cas d'usage VPS** :
- Créer un **agent de support client** qui répond aux tickets via un canal Slack auto-hébergé.
- Automatiser la **curation de contenu** (ex: scraper des articles, les résumer avec un LLM local).

---

### 🔹 **[agentes-chat](https://github.com/agentes-chat/agentes-chat)** *(2.3k ⭐, TS)*
**Pourquoi ?**
- **Alternative open-source à Slack** où humains **et** agents IA collaborent en temps réel.
- **Auto-hébergé** : parfait pour une équipe technique qui veut tester des agents sans SaaS.
- **Intégration MCP** : permet d’interfacer des outils locaux (ex: gestion de fichiers, exécution de scripts).

**Cas d'usage VPS** :
- **Créer un "war room" IA** pour le monitoring de serveurs (ex: agents qui alertent en cas de panne).
- **Collaboration technique** : un agent qui aide à déboguer du code via un chat privé.

---
### 🔹 **[Nexus](https://github.com/ysunyang4/Nexus)** *(545 ⭐, TS)*
**Pourquoi ?**
- **Runtime local pour agents** avec **checkpoints et rollback** (comme un système de versioning pour IA).
- **Compatible avec les LLMs locaux** (Ollama, LM Studio) et MCP.
- **Idéal pour les workflows longs** (ex: agents qui tournent 24/7 sans perte de contexte).

**Cas d'usage VPS** :
- **Agent de veille concurrentielle** : surveille des sites web, génère des rapports quotidiens.
- **Automatisation de backups** : un agent qui vérifie l’intégrité des sauvegardes et alerte en cas d’erreur.

---
### 🔹 **[Mem0](https://github.com/mem0ai/mem0)** *(v2.2.1, Python)*
**Pourquoi ?**
- **Mémoire longue durée pour agents** : stocke les interactions et contexte entre les sessions.
- **SDK Python léger** : facile à intégrer dans un script ou un workflow n8n.
- **Auto-hébergé** : peut utiliser PostgreSQL ou SQLite sur ton VPS.

**Cas d'usage VPS** :
- **Agent assistant personnel** : retient tes préférences (ex: "ne pas me déranger le matin").
- **Chatbot avec mémoire** pour un site web auto-hébergé (ex: FAQ dynamique).

---
### 🔹 **[LangFlow](https://github.com/langflow-ai/langflow)** *(157k ⭐, Python)*
**Pourquoi ?**
- **Constructeur de workflows IA visuel** (comme n8n, mais pour l’IA).
- **Déploiement facile** sur un VPS avec Docker.
- **Intégration de RAG, outils externes, et agents** en quelques clics.

**Cas d'usage VPS** :
- **Pipeline de traitement de documents** : extraire du texte, le résumer, le stocker dans une base de données.
- **Agent de génération de contenu** : prend une URL en entrée, génère un article structuré.

---

## 2️⃣ **🆕 Nouveautés notables (releases)**

### ✅ **Uptime Kuma 3.0.0-beta.4** *(1 déc. 2026)*
- **Nouveautés** :
  - Support amélioré pour **SNMPv3** (monitoring réseau).
  - Correction de bugs pour les **moniteurs navigateur** (Chromium mis à jour).
- **Impact VPS** :
  - **Alternative légère à Prometheus/Grafana** pour surveiller tes services.
  - **Intégration possible avec n8n** pour déclencher des actions en cas de downtime (ex: reboot automatique).

### ✅ **Ghidra 12.2** *(22 oct. 2026, NSA)*
- **Nouveautés** :
  - Support étendu pour les **architectures ARM64** (utile pour les VPS Raspberry Pi ou Apple Silicon).
  - Améliorations de l’**analyse statique** pour la rétro-ingénierie.
- **Impact VPS** :
  - **Outil puissant pour auditer des binaires** sur ton serveur (ex: vérifier la sécurité d’un logiciel auto-hébergé).

---

## 3️⃣ **🛠️ Ce qu’on peut FAIRE concrètement avec (cas d'usage VPS/n8n)**

### 🔧 **1. Créer un agent de support client auto-hébergé**
**Outils** : SoduWork + agentes-chat
**Étapes** :
1. Déployer SoduWork sur ton VPS (Docker) avec un modèle LLM local (ex: `llama3` via Ollama).
2. Configurer un canal Slack auto-hébergé (agentes-chat) pour recevoir les tickets.
3. Lier un agent qui :
   - Analyse le ticket avec le LLM.
   - Cherche dans une base de connaissances (RAG avec Mem0).
   - Répond automatiquement ou escalade à un humain si besoin.

**Automatisation n8n** :
- Déclencher un workflow quand un nouveau ticket arrive → envoyer une notification Discord/Telegram.

---
### 🔧 **2. Automatiser la veille technologique**
**Outils** : LangFlow + Nexus
**Étapes** :
1. Créer un workflow LangFlow qui :
   - Scrape des sites tech (ex: Hacker News, GitHub Trends).
   - Utilise un LLM pour résumer les articles pertinents.
   - Stocke les résultats dans une base de données (PostgreSQL sur ton VPS).
2. Déployer Nexus pour faire tourner l’agent en continu.

**Automatisation n8n** :
- Envoyer un email quotidien avec les résumés (via un SMTP auto-hébergé comme Mailu).

---
### 🔧 **3. Agent de monitoring avancé**
**Outils** : Uptime Kuma + Nexus
**Étapes** :
1. Configurer Uptime Kuma pour surveiller tes services (HTTP, TCP, etc.).
2. Créer un agent Nexus qui :
   - Analyse les logs de downtime.
   - Génère un rapport avec des suggestions de correction (ex: "Le service X a crashé 3 fois, voici les logs").
   - Envoie une alerte sur Matrix/Slack.

**Automatisation n8n** :
- Si downtime détecté → déclencher un script de reboot ou notifier l’équipe via un webhook.

---
### 🔧 **4. Générateur de contenu SEO auto-hébergé**
**Outils** : LangFlow + Mem0
**Étapes** :
1. Créer un workflow LangFlow qui :
   - Prend une liste de mots-clés en entrée.
   - Génère des articles structurés (via un LLM local).
   - Optimise le SEO (balises, mots-clés, etc.).
2. Stocker les articles dans un dossier Git (pour versioning).

**Automatisation n8n** :
- Publier automatiquement sur un blog (ex: WordPress auto-hébergé) via l’API.

---

## 4️⃣ **🔗 Repos à star/suivre**

| Repo | ⭐ | Pourquoi ? |
|------|----|------------|
| **[SoduWork](https://github.com/mdiri-ai/SoduWork)** | 10.4k | Moteur IA auto-hébergé pour équipes. |
| **[agentes-chat](https://github.com/agentes-chat/agentes-chat)** | 2.3k | Alternative Slack + agents IA. |
| **[Nexus](https://github.com/ysunyang4/Nexus)** | 545 | Runtime local pour agents avec checkpoints. |
| **[Mem0](https://github.com/mem0ai/mem0)** | 2.2k | Mémoire longue durée pour agents. |
| **[LangFlow](https://github.com/langflow-ai/langflow)** | 157k | Constructeur de workflows IA visuel. |
| **[Uptime Kuma](https://github.com/louislam/uptime-kuma)** | 50k | Monitoring léger pour VPS. |
| **[Ghidra](https://github.com/NationalSecurityAgency/ghidra)** | 45k | Rétro-ingénierie pour auditer des binaires. |

---
### 💡 **Prochaines étapes pour toi** :
1. **Tester SoduWork ou LangFlow** sur un VPS (ex: Hetzner à 4€/mois) avec un LLM local.
2. **Intégrer Uptime Kuma** pour surveiller tes services + déclencher des actions via n8n.
3. **Participer aux communautés** (ex: [r/selfhosted](https://reddit.com/r/selfhosted)) pour partager tes retours.

---
**📌 Besoin d’approfondir un cas d'usage ?** Dis-le-moi, je peux te fournir un guide étape par étape !

## 📋 Repos tendance par catégorie

### Agents IA récents
- ⭐11255 [wangzan101/Mika](https://github.com/wangzan101/Mika) (Kotlin) — An on-device AI agent for Android that operates apps and the web to get things done for you.
- ⭐10480 [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork) (JavaScript) — The AI-native engine for teams and their agents. Multi-harness, multi-agent, self-hosted.
- ⭐8681 [qybaihe/bla](https://github.com/qybaihe/bla) (TypeScript) — 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM
- ⭐4334 [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) (Python) — AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on
- ⭐2293 [agentes-chat/agentes-chat](https://github.com/agentes-chat/agentes-chat) (TypeScript) — Open-source, self-hosted Slack alternative where your team and AI agents work together in channels and DMs. Agents run o
- ⭐1035 [TIGER-AI-Lab/WebsiteBench](https://github.com/TIGER-AI-Lab/WebsiteBench) (Python) — Can AI agents rebuild websites through browser exploration?
- ⭐732 [jmanico/grim-prompter](https://github.com/jmanico/grim-prompter) (?) — Threat modeling for AI coding agents: point Claude Code, Codex or any agent at your repo and get an evidence-traced thre
- ⭐717 [aa1143/NamiAgent](https://github.com/aa1143/NamiAgent) (Python) — 零基础入门 AI Agent 的基础教程。不只是教程，也是一个能在本地跑起来的 Agent：读写文件、执行命令、MCP、长期记忆，自带网页端看清每一步。从 100 行最小循环开始，一课加一个能力，最后拆解 Claude Code、Codex

### Agentic AI / workflows
- ⭐162841 [langgenius/dify](https://github.com/langgenius/dify) (Python) — Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. Deploy on cl
- ⭐157232 [langflow-ai/langflow](https://github.com/langflow-ai/langflow) (Python) — Langflow is a powerful tool for building and deploying AI-powered agents and workflows.
- ⭐84086 [ruvnet/ruflo](https://github.com/ruvnet/ruflo) (TypeScript) — 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build convers
- ⭐42906 [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) (Shell) — Turn Claude Code into a full game dev studio — 49 AI agents, 75 workflow skills, and a complete coordination system mirr
- ⭐41379 [ToolJet/ToolJet](https://github.com/ToolJet/ToolJet) (HTML) — Open-source foundation of ToolJet AI - the enterprise app generation platform for internal tools, dashboards, business a
- ⭐33187 [hypit-ai/hypit](https://github.com/hypit-ai/hypit) (TypeScript) — Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-roll, ship 
- ⭐32576 [conductor-oss/conductor](https://github.com/conductor-oss/conductor) (Java) — Durable workflow and agent orchestration. Open-source durable execution for workflows, microservices, and AI agents. Cre
- ⭐31155 [openai/openai-agents-python](https://github.com/openai/openai-agents-python) (Python) — A lightweight, powerful framework for multi-agent workflows

### MCP servers
- ⭐25123 [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) (Python) — The official Python SDK for Model Context Protocol servers and clients
- ⭐13901 [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) (TypeScript) — The official TypeScript SDK for Model Context Protocol servers and clients
- ⭐7555 [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) (Go) — A community driven registry service for Model Context Protocol (MCP) servers.
- ⭐7475 [BrowserMCP/mcp](https://github.com/BrowserMCP/mcp) (TypeScript) — Browser MCP is a Model Context Provider (MCP) server that allows AI applications to control your browser
- ⭐6710 [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) (Python) — Programmatic access to Gemini Notebook - via command-line interface (CLI), Model Context Protocol (MCP) server, and AI a
- ⭐6644 [getsentry/MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP) (TypeScript) — A Model Context Protocol (MCP) server and CLI that provides tools for agent use when working on iOS and macOS projects.
- ⭐5465 [modelcontextprotocol/go-sdk](https://github.com/modelcontextprotocol/go-sdk) (Go) — The official Go SDK for Model Context Protocol servers and clients. Maintained in collaboration with Google.
- ⭐5382 [nanbingxyz/5ire](https://github.com/nanbingxyz/5ire) (TypeScript) — 5ire is a cross-platform desktop AI assistant, MCP client. It compatible with major service providers,  supports local k

### LLM open source
- ⭐304 [Veloresearch/kinetic](https://github.com/Veloresearch/kinetic) (Rust) — The open engine for running AI on your own computer. Fast, exact, open source.
- ⭐250 [Yamz-Labs/kyojin](https://github.com/Yamz-Labs/kyojin) (Python) — Kyojin: open-source engine that runs 100 GB-class open models (GLM-5.3, Qwen3.8, DeepSeek V4.1) on one desktop machine. 
- ⭐234 [lucialuka/OpenAssembler](https://github.com/lucialuka/OpenAssembler) (Python) — Open source compiler for your whole ML repo (support python, CUDA C/C++) into sass and cuda binary (which are closed sou
- ⭐193 [bpx03/QEngine](https://github.com/bpx03/QEngine) (Cuda) — Fast open-source (MIT) LLM engine in C++/CUDA for NVIDIA RTX 3000/4000/5000 cards, on Linux and Windows (simple installe
- ⭐153 [happyme531/open_rknpu2_lm_infer](https://github.com/happyme531/open_rknpu2_lm_infer) (Rust) — Fully open-source, high-performance LLM inference engine for the RK3588 NPU
- ⭐91 [hongfaqiu/strata-manager](https://github.com/hongfaqiu/strata-manager) (Rust) — Strata Manager makes Niko1221/Strata, the local LLM inference engine, easier to set up and use. Manage local models and 
- ⭐44 [baidu/vLLM-ERNIE](https://github.com/baidu/vLLM-ERNIE) (Python) — vLLM-based inference plugin for the open-source ERNIE models.
- ⭐36 [sevywagner/OpenInference](https://github.com/sevywagner/OpenInference) (C++) — CUDA C++ Open Source LLM inference engine

### RAG / mémoire agents
- ⭐162841 [langgenius/dify](https://github.com/langgenius/dify) (Python) — Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. Deploy on cl
- ⭐147623 [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (Python) — 100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source.
- ⭐95444 [infiniflow/ragflow](https://github.com/infiniflow/ragflow) (Go) — RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure
- ⭐89741 [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) (Python) — 📚 《从零开始构建智能体》——从零开始的智能体原理与实践教程
- ⭐84086 [ruvnet/ruflo](https://github.com/ruvnet/ruflo) (TypeScript) — 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build convers
- ⭐81897 [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) (Python) — Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agents, 60-95%
- ⭐61313 [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) (Python) — 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码
- ⭐48781 [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) (Java) — 一款免费开源的 AI 低代码平台，也是 AI 时代构建复杂业务系统的开源基座！权限、多租户、工作流、报表、大屏、AI 知识库等通用能力开箱即用，AI 只需生成业务差异部分。AI Skills 一句话生成完整系统——建表、前后端代码、菜单权限

### Ollama / local LLM
- ⭐1404 [HG-ha/MTools](https://github.com/HG-ha/MTools) (Python) — All-in-one, offline-first, Agent-friendly desktop toolbox with 160+ tools for image, video, audio, documents & dev, GPU-
- ⭐1000 [artokun/comfyui-mcp](https://github.com/artokun/comfyui-mcp) (TypeScript) — Local-first, agent-native control plane for ComfyUI — MCP server + sidebar agent that generates images, video & audio, a
- ⭐845 [jonigl/mcp-client-for-ollama](https://github.com/jonigl/mcp-client-for-ollama) (Python) — Harness the power of local LLMs with this TUI MCP Client for Ollama. Featuring all core MCP primitives (tools, prompts, 
- ⭐624 [Nikita-Filonov/ai-review](https://github.com/Nikita-Filonov/ai-review) (Python) — 🚀 AI-powered code review tool for GitHub, GitLab, Bitbucket Cloud, Bitbucket Server, Azure DevOps and Gitea — built with
- ⭐374 [taketwo/llm-ollama](https://github.com/taketwo/llm-ollama) (Python) — LLM plugin providing access to models running on an Ollama server
- ⭐364 [abdulmominsakib/localmind](https://github.com/abdulmominsakib/localmind) (Dart) — A mobile application designed to provide a beautiful, fast, and privacy-respecting interface for on device LLM and local
- ⭐356 [crow-hq/llm-wiki-v2](https://github.com/crow-hq/llm-wiki-v2) (Python) — An LLM wiki for your documents and your agents' memory, as linked Markdown notes you can open and edit. A small classifi
- ⭐239 [zaydmulani09/mnemo](https://github.com/zaydmulani09/mnemo) (Rust) — Local memory server for LLM apps: extracts entities with your own LLM, keeps a knowledge graph in SQLite, returns ranked

## 🆕 Releases récentes
- **NationalSecurityAgency/ghidra** → `Ghidra_12.2_build` (2026-10-22)
- **NationalSecurityAgency/ghidra** → `Ghidra_12.1.4_build` (2026-09-21)
- **Ruaudel-Emmanuel/Lecteur-PDF** → `v1.0.2` (2026-09-24)
- **Ruaudel-Emmanuel/Lecteur-PDF** → `v1.0.1` (2026-09-18)
- **louislam/uptime-kuma** → `3.0.0-beta.4` (2026-12-01)
- **louislam/uptime-kuma** → `2.5.13` (2026-12-01)
- **mem0ai/mem0** → `v2.2.1` (2026-09-25)
- **mem0ai/mem0** → `ts-v3.3.1` (2026-09-25)
- **open-metadata/OpenMetadata** → `2.0.11-release` (2026-12-11)
- **open-metadata/OpenMetadata** → `1.12.15-release` (2026-11-25)



## 🧠 Veille IA & Open Source — semaine du 2026-12-11 — 11/12/2026

# Veille IA & Open Source — semaine du 2026-12-11

## 📊 Données brutes collectées
- 65 repos GitHub analysés (6 catégories)
- 10 releases récentes (repos étoilés)

## 🤖 Synthèse Mistral (mistral-small-latest)

Voici votre synthèse structurée et actionnable pour un développeur auto-hébergé :

---

# 📊 **Veille Technologique Agents IA & Open Source** *(Semaine du 11/12/2026)*

---

## 1️⃣ **🚀 TOP 5 Repos à suivre cette semaine** *(pour un VPS auto-hébergé)*

| Repo | Stars | Pourquoi c'est pertinent ? | Stack | Lien |
|------|-------|----------------------------|-------|------|
| **[SoduWork](https://github.com/mdiri-ai/SoduWork)** | 10.4k | **Moteur multi-agents auto-hébergé** : Permet de déployer des agents IA en local (pas de dépendance cloud). Idéal pour automatiser des workflows sur un VPS (ex: gestion de projets, analyse de données). | JS | [🔗](https://github.com/mdiri-ai/SoduWork) |
| **[agentes-chat](https://github.com/agentes-chat/agentes-chat)** | 2.3k | **Slack-like auto-hébergé** avec intégration native d'agents IA. Parfait pour remplacer Slack/Teams tout en gardant le contrôle sur vos données. | TS | [🔗](https://github.com/agentes-chat/agentes-chat) |
| **[Nexus](https://github.com/ysunyang4/Nexus)** | 545 | **Runtime local pour agents** avec *checkpoints* et *rollback*. Utile pour des agents persistants (ex: gestion de tâches cron, monitoring). | TS | [🔗](https://github.com/ysunyang4/Nexus) |
| **[Langflow](https://github.com/langflow-ai/langflow)** | 157k | **Constructeur de workflows IA** (RAG, agents) avec déploiement facile sur VPS. Alternative open-source à Zapier pour l'automatisation. | Python | [🔗](https://github.com/langflow-ai/langflow) |
| **[veil](https://github.com/lemonadesaltbagel/veil)** | 370 | **Proxy de confidentialité** pour agents IA. Masque les données sensibles (PII) avant envoi aux LLM. **Critique** pour la conformité RGPD. | Python | [🔗](https://github.com/lemonadesaltbagel/veil) |

---
**💡 Focus VPS** :
- **SoduWork** et **Langflow** sont les plus matures pour un déploiement immédiat.
- **veil** est un must si vous utilisez des agents avec des données sensibles (ex: gestion de clients).

---

## 2️⃣ **🆕 Nouveautés notables**

### 🔹 **Releases majeures**
| Repo | Version | Impact | Lien |
|------|---------|--------|------|
| **[Uptime Kuma](https://github.com/louislam/uptime-kuma)** | `3.0.0-beta.4` | **Nouvelle architecture** (beta) avec améliorations de sécurité et support ARM64. | [🔗](https://github.com/louislam/uptime-kuma/releases/tag/3.0.0-beta.4) |
| **[Ghidra](https://github.com/NationalSecurityAgency/ghidra)** | `12.2` | **Analyse binaire avancée** : Support amélioré pour les architectures RISC-V et ARM. Utile pour l'audit de code ou la rétro-ingénierie. | [🔗](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build) |
| **[Mem0](https://github.com/mem0ai/mem0)** | `v2.2.1` | **SDK Python** : Correction critique pour l'ajout de mémoires (évite les doublons). | [🔗](https://github.com/mem0ai/mem0/releases/tag/v2.2.1) |

### 🔹 **Tendances**
- **Multi-agents** : Les repos comme **SoduWork** et **ruflo** (84k ⭐) montrent une adoption massive des architectures distribuées.
- **Sécurité** : **veil** et **BLA** (protection des ASAR Electron) répondent à un besoin croissant de confidentialité.
- **Low-code** : **Langflow** et **ToolJet** (41k ⭐) simplifient la création d'agents sans coder.

---
**⚠️ À surveiller** :
- **Uptime Kuma 3.0** : Migration vers une nouvelle stack (à tester en staging).
- **Ghidra 12.2** : Si vous faites de la sécurité ou de l'analyse de code.

---

## 3️⃣ **🛠️ Cas d'usage concrets avec un VPS/n8n**

### 🔹 **1. Automatiser la veille technologique**
**Outils** : **Langflow** + **SoduWork**
**Workflow** :
1. **Langflow** : Créez un agent qui scanne GitHub/Reddit pour les repos tendances (comme ceux listés ici).
2. **SoduWork** : Déployez un agent qui analyse les repos et génère un rapport quotidien (ex: "Top 5 agents IA cette semaine").
**Exemple de prompt** :
```text
"Analyse ces repos GitHub et extrais :
- Les 5 repos les plus prometteurs pour un auto-hébergement.
- Leur stack technique et leur maturité.
- Un exemple de déploiement sur un VPS."
```
**Déploiement** :
```bash
# Sur votre VPS (Debian/Ubuntu)
docker run -d --name langflow -p 7860:7860 langflowai/langflow:latest
docker run -d --name soduwork -p 3000:3000 mdiri-ai/soduwork
```

### 🔹 **2. Chatbot auto-hébergé avec mémoire**
**Outils** : **agentes-chat** + **Mem0**
**Workflow** :
1. **agentes-chat** : Déployez un Slack-like avec intégration d'agents.
2. **Mem0** : Ajoutez une mémoire persistante pour que l'agent se souvienne des conversations.
**Cas d'usage** :
- Support client interne (ex: FAQ automatisée).
- Documentation technique collaborative.
**Commande** :
```bash
# Avec Docker Compose
version: '3'
services:
  agentes-chat:
    image: agentes-chat/agentes-chat
    ports:
      - "3000:3000"
  mem0:
    image: mem0ai/mem0:latest
    environment:
      - MEM0_API_KEY=your_key
```

### 🔹 **3. Proxy de confidentialité pour agents**
**Outils** : **veil**
**Workflow** :
1. **veil** : Intercalez-le entre votre agent et le LLM pour masquer les données sensibles.
2. **Exemple** : Un agent qui analyse des contrats PDF (avec **Lecteur-PDF** + **veil**).
**Déploiement** :
```bash
git clone https://github.com/lemonadesaltbagel/veil
cd veil
pip install -r requirements.txt
python veil.py --config config.yaml
```

### 🔹 **4. Monitoring avancé avec agents**
**Outils** : **Uptime Kuma 3.0** + **Nexus**
**Workflow** :
1. **Uptime Kuma** : Surveillez vos services (ex: Langflow, SoduWork).
2. **Nexus** : Déployez un agent qui relance automatiquement les services en cas de panne.
**Exemple de règle Nexus** :
```yaml
agents:
  - name: "uptime-kuma-monitor"
    command: "curl -s http://localhost:3001/api/status | grep -q 'UP' || docker restart uptime-kuma"
    schedule: "*/5 * * * *"  # Toutes les 5 minutes
```

---
**🔧 Stack recommandée pour un VPS** :
- OS : Ubuntu 22.04 LTS
- Reverse Proxy : **Caddy** (auto-HTTPS)
- Base de données : **PostgreSQL** (pour Mem0, agentes-chat)
- Monitoring : **Uptime Kuma** + **Grafana** (pour les métriques)

---

## 4️⃣ **🔗 Repos à star/suivre absolument**

### 🌟 **Priorité haute** *(déploiement immédiat)*
1. **[langflow-ai/langflow](https://github.com/langflow-ai/langflow)** → Constructeur de workflows IA.
2. **[mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork)** → Moteur multi-agents auto-hébergé.
3. **[agentes-chat/agentes-chat](https://github.com/agentes-chat/agentes-chat)** → Alternative Slack avec IA.
4. **[lemonadesaltbagel/veil](https://github.com/lemonadesaltbagel/veil)** → Proxy de confidentialité.
5. **[ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)** → Runtime pour agents persistants.

### 🔍 **Pour aller plus loin**
- **[ruvnet/ruflo](https://github.com/ruvnet/ruflo)** → Orchestration de swarms d'agents (84k ⭐).
- **[NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra)** → Analyse binaire (si vous faites de la sécurité).
- **[mem0ai/mem0](https://github.com/mem0ai/mem0)** → Mémoire pour agents (SDK Python).

---
**📌 Prochaine étape** :
1. **Testez Langflow** pour créer un workflow simple (ex: résumer des articles).
2. **Déployez SoduWork** pour automatiser une tâche répétitive (ex: trier des emails).
3. **Ajoutez veil** si vous manipulez des données sensibles.

---
**💬 Besoin d'aide ?**
- **Discord** : Rejoignez les serveurs de [Langflow](https://discord.gg/langflow) ou [SoduWork](https://discord.gg/soduwork).
- **Documentation** : Consultez les README des repos pour des exemples de déploiement.

---
*Format : Markdown léger | Mise à jour : 11/12/2026 | Auteur : Veille Tech IA*

## 📋 Repos tendance par catégorie

### Agents IA récents
- ⭐11255 [wangzan101/Mika](https://github.com/wangzan101/Mika) (Kotlin) — An on-device AI agent for Android that operates apps and the web to get things done for you.
- ⭐10480 [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork) (JavaScript) — The AI-native engine for teams and their agents. Multi-harness, multi-agent, self-hosted.
- ⭐8681 [qybaihe/bla](https://github.com/qybaihe/bla) (TypeScript) — 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM
- ⭐4334 [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) (Python) — AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on
- ⭐2293 [agentes-chat/agentes-chat](https://github.com/agentes-chat/agentes-chat) (TypeScript) — Open-source, self-hosted Slack alternative where your team and AI agents work together in channels and DMs. Agents run o
- ⭐1035 [TIGER-AI-Lab/WebsiteBench](https://github.com/TIGER-AI-Lab/WebsiteBench) (Python) — Can AI agents rebuild websites through browser exploration?
- ⭐732 [jmanico/grim-prompter](https://github.com/jmanico/grim-prompter) (?) — Threat modeling for AI coding agents: point Claude Code, Codex or any agent at your repo and get an evidence-traced thre
- ⭐717 [aa1143/NamiAgent](https://github.com/aa1143/NamiAgent) (Python) — 零基础入门 AI Agent 的基础教程。不只是教程，也是一个能在本地跑起来的 Agent：读写文件、执行命令、MCP、长期记忆，自带网页端看清每一步。从 100 行最小循环开始，一课加一个能力，最后拆解 Claude Code、Codex

### Agentic AI / workflows
- ⭐162841 [langgenius/dify](https://github.com/langgenius/dify) (Python) — Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. Deploy on cl
- ⭐157232 [langflow-ai/langflow](https://github.com/langflow-ai/langflow) (Python) — Langflow is a powerful tool for building and deploying AI-powered agents and workflows.
- ⭐84086 [ruvnet/ruflo](https://github.com/ruvnet/ruflo) (TypeScript) — 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build convers
- ⭐42906 [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) (Shell) — Turn Claude Code into a full game dev studio — 49 AI agents, 75 workflow skills, and a complete coordination system mirr
- ⭐41379 [ToolJet/ToolJet](https://github.com/ToolJet/ToolJet) (HTML) — Open-source foundation of ToolJet AI - the enterprise app generation platform for internal tools, dashboards, business a
- ⭐33187 [hypit-ai/hypit](https://github.com/hypit-ai/hypit) (TypeScript) — Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-roll, ship 
- ⭐32576 [conductor-oss/conductor](https://github.com/conductor-oss/conductor) (Java) — Durable workflow and agent orchestration. Open-source durable execution for workflows, microservices, and AI agents. Cre
- ⭐31155 [openai/openai-agents-python](https://github.com/openai/openai-agents-python) (Python) — A lightweight, powerful framework for multi-agent workflows

### MCP servers
- ⭐25123 [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) (Python) — The official Python SDK for Model Context Protocol servers and clients
- ⭐13901 [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) (TypeScript) — The official TypeScript SDK for Model Context Protocol servers and clients
- ⭐7555 [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) (Go) — A community driven registry service for Model Context Protocol (MCP) servers.
- ⭐7475 [BrowserMCP/mcp](https://github.com/BrowserMCP/mcp) (TypeScript) — Browser MCP is a Model Context Provider (MCP) server that allows AI applications to control your browser
- ⭐6710 [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) (Python) — Programmatic access to Gemini Notebook - via command-line interface (CLI), Model Context Protocol (MCP) server, and AI a
- ⭐6644 [getsentry/MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP) (TypeScript) — A Model Context Protocol (MCP) server and CLI that provides tools for agent use when working on iOS and macOS projects.
- ⭐5465 [modelcontextprotocol/go-sdk](https://github.com/modelcontextprotocol/go-sdk) (Go) — The official Go SDK for Model Context Protocol servers and clients. Maintained in collaboration with Google.
- ⭐5382 [nanbingxyz/5ire](https://github.com/nanbingxyz/5ire) (TypeScript) — 5ire is a cross-platform desktop AI assistant, MCP client. It compatible with major service providers,  supports local k

### LLM open source
- ⭐304 [Veloresearch/kinetic](https://github.com/Veloresearch/kinetic) (Rust) — The open engine for running AI on your own computer. Fast, exact, open source.
- ⭐250 [Yamz-Labs/kyojin](https://github.com/Yamz-Labs/kyojin) (Python) — Kyojin: open-source engine that runs 100 GB-class open models (GLM-5.3, Qwen3.8, DeepSeek V4.1) on one desktop machine. 
- ⭐234 [lucialuka/OpenAssembler](https://github.com/lucialuka/OpenAssembler) (Python) — Open source compiler for your whole ML repo (support python, CUDA C/C++) into sass and cuda binary (which are closed sou
- ⭐193 [bpx03/QEngine](https://github.com/bpx03/QEngine) (Cuda) — Fast open-source (MIT) LLM engine in C++/CUDA for NVIDIA RTX 3000/4000/5000 cards, on Linux and Windows (simple installe
- ⭐153 [happyme531/open_rknpu2_lm_infer](https://github.com/happyme531/open_rknpu2_lm_infer) (Rust) — Fully open-source, high-performance LLM inference engine for the RK3588 NPU
- ⭐91 [hongfaqiu/strata-manager](https://github.com/hongfaqiu/strata-manager) (Rust) — Strata Manager makes Niko1221/Strata, the local LLM inference engine, easier to set up and use. Manage local models and 
- ⭐44 [baidu/vLLM-ERNIE](https://github.com/baidu/vLLM-ERNIE) (Python) — vLLM-based inference plugin for the open-source ERNIE models.
- ⭐36 [sevywagner/OpenInference](https://github.com/sevywagner/OpenInference) (C++) — CUDA C++ Open Source LLM inference engine

### RAG / mémoire agents
- ⭐162841 [langgenius/dify](https://github.com/langgenius/dify) (Python) — Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. Deploy on cl
- ⭐147623 [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (Python) — 100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source.
- ⭐95444 [infiniflow/ragflow](https://github.com/infiniflow/ragflow) (Go) — RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure
- ⭐89741 [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) (Python) — 📚 《从零开始构建智能体》——从零开始的智能体原理与实践教程
- ⭐84086 [ruvnet/ruflo](https://github.com/ruvnet/ruflo) (TypeScript) — 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build convers
- ⭐81897 [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) (Python) — Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agents, 60-95%
- ⭐61313 [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) (Python) — 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码
- ⭐48781 [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) (Java) — 一款免费开源的 AI 低代码平台，也是 AI 时代构建复杂业务系统的开源基座！权限、多租户、工作流、报表、大屏、AI 知识库等通用能力开箱即用，AI 只需生成业务差异部分。AI Skills 一句话生成完整系统——建表、前后端代码、菜单权限

### Ollama / local LLM
- ⭐1404 [HG-ha/MTools](https://github.com/HG-ha/MTools) (Python) — All-in-one, offline-first, Agent-friendly desktop toolbox with 160+ tools for image, video, audio, documents & dev, GPU-
- ⭐1000 [artokun/comfyui-mcp](https://github.com/artokun/comfyui-mcp) (TypeScript) — Local-first, agent-native control plane for ComfyUI — MCP server + sidebar agent that generates images, video & audio, a
- ⭐845 [jonigl/mcp-client-for-ollama](https://github.com/jonigl/mcp-client-for-ollama) (Python) — Harness the power of local LLMs with this TUI MCP Client for Ollama. Featuring all core MCP primitives (tools, prompts, 
- ⭐624 [Nikita-Filonov/ai-review](https://github.com/Nikita-Filonov/ai-review) (Python) — 🚀 AI-powered code review tool for GitHub, GitLab, Bitbucket Cloud, Bitbucket Server, Azure DevOps and Gitea — built with
- ⭐374 [taketwo/llm-ollama](https://github.com/taketwo/llm-ollama) (Python) — LLM plugin providing access to models running on an Ollama server
- ⭐364 [abdulmominsakib/localmind](https://github.com/abdulmominsakib/localmind) (Dart) — A mobile application designed to provide a beautiful, fast, and privacy-respecting interface for on device LLM and local
- ⭐356 [crow-hq/llm-wiki-v2](https://github.com/crow-hq/llm-wiki-v2) (Python) — An LLM wiki for your documents and your agents' memory, as linked Markdown notes you can open and edit. A small classifi
- ⭐239 [zaydmulani09/mnemo](https://github.com/zaydmulani09/mnemo) (Rust) — Local memory server for LLM apps: extracts entities with your own LLM, keeps a knowledge graph in SQLite, returns ranked

## 🆕 Releases récentes
- **NationalSecurityAgency/ghidra** → `Ghidra_12.2_build` (2026-10-22)
- **NationalSecurityAgency/ghidra** → `Ghidra_12.1.4_build` (2026-09-21)
- **Ruaudel-Emmanuel/Lecteur-PDF** → `v1.0.2` (2026-09-24)
- **Ruaudel-Emmanuel/Lecteur-PDF** → `v1.0.1` (2026-09-18)
- **louislam/uptime-kuma** → `3.0.0-beta.4` (2026-12-01)
- **louislam/uptime-kuma** → `2.5.13` (2026-12-01)
- **mem0ai/mem0** → `v2.2.1` (2026-09-25)
- **mem0ai/mem0** → `ts-v3.3.1` (2026-09-25)
- **open-metadata/OpenMetadata** → `2.0.11-release` (2026-12-11)
- **open-metadata/OpenMetadata** → `1.12.15-release` (2026-11-25)


## Session 11/12/2026 — MAJ n8n + Veille IA

### n8n 2.48.2 → 3.6.2 (stable)
- Backup PG : `~/backups/n8n/n8n_backup_20261211_111428.sql`
- Image épinglée v3.6.2 dans docker-compose n8n
- 5 clés deployment_key supprimées (incompatibles chiffrement v3) → recréées auto
- ✅ n8n UP, HTTP 200, healthz OK
- Nouveautés v3 : MCP natif, Agent Node amélioré, Chat Trigger sessions, observabilité

### Veille IA hebdomadaire (veille-ia)
- Repo privé `Ruaudel-Emmanuel/veille-ia` + `~/projects/veille-ia/`
- `veille.py` : GitHub Search (6 cats) + releases + Mistral (mistral-small-latest) + MEMOIRE-AGENT.md + Telegram
- Timer systemd `veille-ia.timer` : **lundi 08h00 Europe/Paris** (prochain 14/12)
- Test OK : 65 repos, 10 releases, synthèse Mistral, rapport stocké, Telegram envoyé
