#!/usr/bin/env python3
"""Rotation mensuelle de la galerie photo.rennesdev.fr (stdlib pur).

Principe : la galerie affiche toujours N (=6) vignettes, prises dans le
vivier Photos/ (fichiers déjà compressés < 400 Ko uniquement). À chaque
exécution, la sélection avance dans l'ordre alphabétique du vivier
(compteur persisté) et remplace les src des images de la galerie dans
index.html (backup .bak-YYYYMMDD systématique avant écriture).

Usage : rotate_gallery.py [--dry-run] [--site DIR] [--n 6]
ÉCHEC propre sans modification si le vivier compressé est insuffisant.
"""
import datetime
import json
import os
import re
import sys
import urllib.parse

SITE_DEF = "/home/ubuntu/projects/photo.rennesdev.fr"
GALERIE_N = 6
MAX_OCTETS = 400 * 1024  # seules les images déjà compressées peuvent entrer
ETAT = os.path.expanduser("~/.gardien/rotation-photo.json")


def galerie_srcs(html):
    return re.findall(r'<img[^>]+src="Photos/([^"]+)"', html)


def main():
    dry = "--dry-run" in sys.argv
    site = SITE_DEF
    if "--site" in sys.argv:
        site = sys.argv[sys.argv.index("--site") + 1]
    n = GALERIE_N
    if "--n" in sys.argv:
        n = int(sys.argv[sys.argv.index("--n") + 1])

    index = os.path.join(site, "index.html")
    if not os.path.isfile(index):
        print(f"ÉCHEC : {index} introuvable")
        return 1
    html = open(index, encoding="utf-8").read()
    affichees = galerie_srcs(html)
    if len(affichees) < n:
        print(f"ÉCHEC : {len(affichees)} images affichées, {n} attendues, rien touché")
        return 1

    photos = os.path.join(site, "Photos")
    vivier = [f for f in sorted(os.listdir(photos))
              if f.lower().endswith((".jpg", ".jpeg", ".png"))
              and os.path.getsize(os.path.join(photos, f)) <= MAX_OCTETS
              and f not in affichees]
    if len(vivier) < n:
        print(f"ÉCHEC : vivier compressé insuffisant ({len(vivier)} < {n}), "
              f"rien touché — compresser d'abord les nouvelles photos (< 400 Ko)")
        return 1

    os.makedirs(os.path.dirname(ETAT), exist_ok=True)
    etat = {"compteur": 0}
    if os.path.isfile(ETAT):
        try:
            etat = json.load(open(ETAT))
        except Exception:
            pass
    c = int(etat.get("compteur", 0)) % len(vivier)
    nouvelles = [vivier[(c + i) % len(vivier)] for i in range(n)]

    print("Rotation galerie photo.rennesdev.fr")
    print("Sortantes : " + ", ".join(affichees))
    print("Entrantes : " + ", ".join(nouvelles))
    if dry:
        print("DRY-RUN : aucune écriture")
        return 0

    backup = index + ".bak-" + datetime.date.today().strftime("%Y%m%d")
    if not os.path.exists(backup):
        with open(backup, "w", encoding="utf-8") as f:
            f.write(html)
    remplace = html
    for ancienne, nouvelle in zip(affichees, nouvelles):
        remplace = remplace.replace(f'src="Photos/{ancienne}"', f'src="Photos/{nouvelle}"', 1)
    if galerie_srcs(remplace) != nouvelles:
        print("ÉCHEC : remplacement incomplet, rien écrit — vérifier le format des balises img")
        return 1
    # v1.1 : og:image suit la 1re image de la galerie (aperçu LinkedIn cohérent)
    og_url = "https://photo.rennesdev.fr/Photos/" + urllib.parse.quote(nouvelles[0])
    remplace, n_og = re.subn(
        r'property="og:image" content="[^"]+"',
        f'property="og:image" content="{og_url}"',
        remplace, count=1)
    print(f"og:image {'mise a jour' if n_og else 'absente (non bloquant)'} -> {og_url}")
    with open(index, "w", encoding="utf-8") as f:
        f.write(remplace)
    with open(ETAT, "w") as f:
        json.dump({"compteur": (c + n) % len(vivier)}, f)
    print(f"BILAN : galerie tournée ({n} images), og:image à jour, backup {os.path.basename(backup)}, compteur {c + n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
