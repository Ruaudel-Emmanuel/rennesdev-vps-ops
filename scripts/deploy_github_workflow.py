#!/usr/bin/env python3
"""
Déploiement multi-repos du workflow collaboratif GitHub
(Issues templates + PR template + CI + labels + protection branche).

Usage:
    python3 deploy_github_workflow.py [--dry-run] [--repo NOM] [--max N]

Le PAT est lu depuis /etc/vps-github.env (variable GH_PAT), jamais affiché.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.request
import urllib.error

OWNER = "Ruaudel-Emmanuel"
API = "https://api.github.com"
ENV_FILE = "/etc/vps-github.env"

LABELS = [
    {"name": "bug", "color": "d73a4a", "description": "Quelque chose ne fonctionne pas"},
    {"name": "enhancement", "color": "a2eeef", "description": "Nouvelle fonctionnalité ou demande"},
    {"name": "documentation", "color": "0075ca", "description": "Améliorations ou ajouts de documentation"},
    {"name": "refactor", "color": "fbca04", "description": "Refactoring de code"},
    {"name": "chore", "color": "ededed", "description": "Tâche de maintenance"},
]

ISSUE_TEMPLATE_BUG = """---
name: 🐛 Bug
about: Signaler un comportement incorrect
labels: bug
title: "[bug] "
---

## Contexte
<!-- Qu'essayais-tu de faire ? -->

## Étapes pour reproduire
1.
2.

## Comportement attendu

## Comportement observé

## Environnement
- Branche / version :
- OS / navigateur :
"""

ISSUE_TEMPLATE_FEATURE = """---
name: ✨ Fonctionnalité
about: Proposer une amélioration
labels: enhancement
title: "[feat] "
---

## Contexte / problème
<!-- Quel besoin ou friction cette idée résout-elle ? -->

## Solution envisagée

## Critères d'acceptation
- [ ]
- [ ]
"""

ISSUE_TEMPLATE_CONFIG = """blank_issues_enabled: false
contact_links: []
"""

PR_TEMPLATE = """## Description des changements
<!-- Quoi et pourquoi, en 2-3 phrases. -->

## Lien vers l'issue
Closes #

## Type de changement
- [ ] bug
- [ ] feat
- [ ] refactor
- [ ] docs
- [ ] chore

## Comment tester
<!-- Étapes ou commande pour vérifier. -->

## Checklist avant merge
- [ ] CI verte
- [ ] Self-review faite (onglet Files changed)
- [ ] Commit conforme à Conventional Commits
- [ ] Pas de secret dans le diff
"""

CI_NODE = """name: CI
on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: 22
          cache: npm
      - run: npm ci
      - run: npm run lint --if-present
      - run: npm test --if-present
      - run: npm run build --if-present
"""

CI_PYTHON = """name: CI
on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt
        if: hashFiles('requirements.txt') != ''
      - run: pip install pytest ruff
      - run: ruff check .
        if: hashFiles('ruff.toml', 'pyproject.toml', 'setup.cfg', '.ruff.toml') != ''
      - run: python -m pytest
        if: hashFiles('**/test_*.py') != ''
"""


def load_pat():
    """Lit GH_PAT depuis /etc/vps-github.env sans l'afficher."""
    result = subprocess.run(
        ["sudo", "grep", "^GH_PAT=", ENV_FILE],
        capture_output=True, text=True, check=True,
    )
    line = result.stdout.strip()
    if not line.startswith("GH_PAT="):
        raise SystemExit("GH_PAT non trouvé dans " + ENV_FILE)
    pat = line.split("=", 1)[1].strip().strip('"').strip("'")
    if len(pat) < 20:
        raise SystemExit("GH_PAT trop court, fichier corrompu ?")
    return pat


def api_request(method, path, pat, data=None, timeout=30):
    """Appel API GitHub avec gestion d'erreur. Retourne (status, body)."""
    url = API + path
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("Authorization", "Bearer " + pat)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if body:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode()
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        raw = e.read().decode()
        try:
            return e.code, json.loads(raw)
        except json.JSONDecodeError:
            return e.code, {"message": raw[:500]}
    except Exception as e:
        return 0, {"error": str(e)}


def detect_stack(pat, repo):
    """Détecte la stack d'un dépôt. Retourne (stack, details)."""
    def exists(path):
        status, _ = api_request("GET", f"/repos/{OWNER}/{repo}/contents/{path}", pat)
        return status == 200

    if exists("package.json"):
        return "node", {"ci": CI_NODE}
    if exists("requirements.txt") or exists("pyproject.toml"):
        return "python", {"ci": CI_PYTHON}
    return "minimal", {"ci": None}


def get_default_branch(pat, repo):
    status, body = api_request("GET", f"/repos/{OWNER}/{repo}", pat)
    if status != 200:
        return "main"
    return body.get("default_branch", "main")


def create_branch(pat, repo, branch, base):
    """Crée une branche depuis base. Retourne True si OK (ou existe déjà)."""
    status, ref = api_request("GET", f"/repos/{OWNER}/{repo}/git/ref/heads/{base}", pat)
    if status != 200:
        return False, f"branche base {base} introuvable ({status})"
    sha = ref["object"]["sha"]
    status, body = api_request("POST", f"/repos/{OWNER}/{repo}/git/refs", pat, {
        "ref": f"refs/heads/{branch}",
        "sha": sha,
    })
    if status == 201:
        return True, "créée"
    if status == 422 and "already exists" in str(body):
        return True, "existe déjà"
    return False, f"échec création branche: {status} {body}"


def put_file(pat, repo, path, content, branch, message):
    """Crée ou met à jour un fichier via l'API Contents."""
    encoded = base64.b64encode(content.encode()).decode()
    # Vérifier si le fichier existe déjà pour récupérer son sha
    status, existing = api_request(
        "GET",
        f"/repos/{OWNER}/{repo}/contents/{path}?ref={branch}",
        pat,
    )
    data = {"message": message, "content": encoded, "branch": branch}
    if status == 200 and isinstance(existing, dict) and "sha" in existing:
        data["sha"] = existing["sha"]
    status, body = api_request(
        "PUT", f"/repos/{OWNER}/{repo}/contents/{path}", pat, data
    )
    return status in (200, 201), body


def create_labels(pat, repo, dry_run):
    """Crée les labels manquants. Retourne liste de résultats."""
    results = []
    status, existing = api_request(
        "GET", f"/repos/{OWNER}/{repo}/labels?per_page=100", pat
    )
    existing_names = {l["name"] for l in existing} if status == 200 else set()
    for label in LABELS:
        if label["name"] in existing_names:
            results.append(f"label {label['name']}: existe déjà")
            continue
        if dry_run:
            results.append(f"label {label['name']}: à créer (dry-run)")
            continue
        status, body = api_request(
            "POST", f"/repos/{OWNER}/{repo}/labels", pat, label
        )
        if status == 201:
            results.append(f"label {label['name']}: créé")
        elif status == 422:
            results.append(f"label {label['name']}: existe déjà (422)")
        else:
            results.append(f"label {label['name']}: ÉCHEC {status} {body}")
    return results


def protect_branch(pat, repo, branch, dry_run):
    """Active la protection de branche. Retourne message."""
    if dry_run:
        return "protection: à activer (dry-run)"
    payload = {
        "required_status_checks": {
            "strict": True,
            "contexts": ["verify"],
        },
        "enforce_admins": False,
        "required_pull_request_reviews": {
            "required_approving_review_count": 1,
        },
        "restrictions": None,
        "allow_force_pushes": False,
        "allow_deletions": False,
    }
    status, body = api_request(
        "PUT", f"/repos/{OWNER}/{repo}/branches/{branch}/protection", pat, payload
    )
    if status == 200:
        return "protection: ACTIVÉE"
    return f"protection: échec {status} {str(body)[:200]}"


def open_pr(pat, repo, branch, base, dry_run):
    """Ouvre une PR. Retourne (ok, message)."""
    if dry_run:
        return True, "PR à ouvrir (dry-run)"
    status, body = api_request("POST", f"/repos/{OWNER}/{repo}/pulls", pat, {
        "title": "chore: met en place le workflow collaboratif GitHub (templates, CI, protection)",
        "head": branch,
        "base": base,
        "body": "## Changements\n- Templates d'Issues (.github/ISSUE_TEMPLATE/)\n- Template de PR\n- Workflow CI adapté à la stack\n- Labels standard\n\nGénéré automatiquement par deploy_github_workflow.py",
    })
    if status == 201:
        return True, f"PR #{body['number']} ouverte: {body['html_url']}"
    if status == 422:
        # PR existe peut-être déjà
        status2, prs = api_request(
            "GET",
            f"/repos/{OWNER}/{repo}/pulls?head={OWNER}:{branch}&state=open",
            pat,
        )
        if status2 == 200 and prs:
            return True, f"PR #{prs[0]['number']} déjà ouverte: {prs[0]['html_url']}"
        return False, f"PR échec 422: {str(body)[:200]}"
    return False, f"PR échec {status}: {str(body)[:200]}"


def process_repo(pat, repo, dry_run, force):
    """Traite un dépôt complet. Retourne dict de résultats."""
    result = {"repo": repo, "actions": [], "errors": []}
    base = get_default_branch(pat, repo)
    result["default_branch"] = base

    # 1. Détection stack
    stack, details = detect_stack(pat, repo)
    result["stack"] = stack
    result["actions"].append(f"stack détectée: {stack}")

    # 2. Labels
    for line in create_labels(pat, repo, dry_run):
        result["actions"].append(line)

    # 3. Fichiers .github via branche + commits
    branch = "chore/setup-github-workflow"
    if not dry_run or force:
        ok, msg = create_branch(pat, repo, branch, base)
        result["actions"].append(f"branche {branch}: {msg}")
        if not ok:
            result["errors"].append(f"branche: {msg}")
            # On continue quand même pour labels/protection

    files = {
        ".github/ISSUE_TEMPLATE/bug_report.md": ISSUE_TEMPLATE_BUG,
        ".github/ISSUE_TEMPLATE/feature_request.md": ISSUE_TEMPLATE_FEATURE,
        ".github/ISSUE_TEMPLATE/config.yml": ISSUE_TEMPLATE_CONFIG,
        ".github/pull_request_template.md": PR_TEMPLATE,
    }
    if details.get("ci"):
        files[".github/workflows/ci.yml"] = details["ci"]
    else:
        result["actions"].append("pas de CI (stack minimal)")

    if not dry_run:
        for path, content in files.items():
            ok, body = put_file(
                pat, repo, path, content, branch,
                f"chore: ajoute {path}",
            )
            if ok:
                result["actions"].append(f"fichier {path}: OK")
            else:
                # Le fichier existe peut-être déjà avec même contenu → 422
                result["actions"].append(f"fichier {path}: {body if not ok else 'OK'}")
                if "sha" in str(body) or "does not match" in str(body):
                    result["actions"].append(f"  → existe déjà, ignoré")
                else:
                    result["errors"].append(f"fichier {path}: {str(body)[:150]}")

        # 4. PR
        ok, msg = open_pr(pat, repo, branch, base, dry_run)
        result["actions"].append(msg)
        if not ok:
            result["errors"].append(msg)

    # 5. Protection de branche
    prot_msg = protect_branch(pat, repo, base, dry_run)
    result["actions"].append(prot_msg)
    if "échec" in prot_msg:
        result["errors"].append(prot_msg)

    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--repo", help="Un seul dépôt")
    parser.add_argument("--max", type=int, default=0, help="Limiter à N dépôts")
    parser.add_argument("--force", action="store_true", help="Forcer même en dry-run pour les branches")
    args = parser.parse_args()

    pat = load_pat()

    # Lister les repos actifs
    if args.repo:
        repos = [args.repo]
    else:
        status, data = api_request(
            "GET", "/user/repos?per_page=100&sort=pushed", pat
        )
        if status != 200:
            print(f"ERREUR listing repos: {status} {data}", file=sys.stderr)
            sys.exit(1)
        repos = [r["name"] for r in data if not r.get("archived")]
        if args.max:
            repos = repos[: args.max]

    print(f"=== {len(repos)} dépôts à traiter ===")
    all_results = []
    for i, repo in enumerate(repos, 1):
        print(f"\n[{i}/{len(repos)}] {repo} ...", flush=True)
        try:
            res = process_repo(pat, repo, args.dry_run, args.force)
            all_results.append(res)
            for a in res["actions"]:
                print(f"  ✓ {a}")
            for e in res["errors"]:
                print(f"  ✗ {e}")
        except Exception as e:
            print(f"  ✗ ERREUR FATALE: {e}")
            all_results.append({"repo": repo, "actions": [], "errors": [str(e)]})
        time.sleep(0.3)  # rate limiting

    # Rapport JSON
    report = {
        "date": time.strftime("%Y-%m-%d %H:%M:%S %z"),
        "dry_run": args.dry_run,
        "total": len(all_results),
        "errors_count": sum(len(r["errors"]) for r in all_results),
        "results": all_results,
    }
    out = os.path.expanduser(
        "~/projects/rennesdev-vps-ops/reports/deploy-github-workflow-last.json"
    )
    with open(out, "w") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"\n=== Rapport écrit: {out} ===")
    print(f"Total: {report['total']} dépôts, {report['errors_count']} erreurs")


if __name__ == "__main__":
    main()
