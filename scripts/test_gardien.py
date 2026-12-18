#!/usr/bin/env python3
"""Tests hors-ligne de rotate_gallery.py (fixtures locales, zéro réseau)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "rotate_gallery.py")


def fixture(nb_affichees=6, nb_vivier=8, tailles_ok=True):
    d = tempfile.mkdtemp()
    site = os.path.join(d, "site")
    os.makedirs(os.path.join(site, "Photos"))
    imgs = [f'<img class="v" src="Photos/gal{i}.jpg" alt="g{i}">' for i in range(nb_affichees)]
    for i in range(nb_affichees):
        with open(os.path.join(site, "Photos", f"gal{i}.jpg"), "wb") as f:
            f.write(b"x" * 100_000)
    og = '<meta property="og:image" content="https://photo.rennesdev.fr/Photos/og-ancienne.jpg">'
    html = "<html><head>" + og + "</head><body>" + "\n".join(imgs) + "</body></html>"
    with open(os.path.join(site, "index.html"), "w") as f:
        f.write(html)
    for i in range(nb_vivier):
        p = os.path.join(site, "Photos", f"photo{i}.jpg")
        taille = 100_000 if tailles_ok else 900_000
        with open(p, "wb") as f:
            f.write(b"x" * taille)
    return d, site


def run(args, env_etat):
    env = dict(os.environ, HOME=env_etat)
    return subprocess.run([sys.executable, SCRIPT] + args, capture_output=True, text=True, env=env)


class TestRotation(unittest.TestCase):
    def test_rotation_nominal(self):
        d, site = fixture()
        env = tempfile.mkdtemp()
        r = run(["--site", site], env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        html = open(os.path.join(site, "index.html")).read()
        self.assertNotIn("gal0.jpg", html)  # anciennes sorties
        self.assertEqual(html.count('src="Photos/photo'), 6)  # 6 nouvelles entrées
        self.assertIn('content="https://photo.rennesdev.fr/Photos/photo0.jpg"', html)  # og:image suit la galerie
        baks = [f for f in os.listdir(site) if f.startswith("index.html.bak-")]
        self.assertEqual(len(baks), 1)
        # 2e run : compteur avance, entrées différentes
        r2 = run(["--site", site], env)
        self.assertEqual(r2.returncode, 0)
        html2 = open(os.path.join(site, "index.html")).read()
        self.assertNotEqual(html, html2)
        shutil.rmtree(d); shutil.rmtree(env)

    def test_vivier_insuffisant_echec_propre(self):
        d, site = fixture(nb_vivier=3)
        env = tempfile.mkdtemp()
        avant = open(os.path.join(site, "index.html")).read()
        r = run(["--site", site], env)
        self.assertEqual(r.returncode, 1)
        self.assertIn("ÉCHEC", r.stdout)
        self.assertEqual(open(os.path.join(site, "index.html")).read(), avant)
        shutil.rmtree(d); shutil.rmtree(env)

    def test_images_trop_lourdes_exclues(self):
        d, site = fixture(nb_vivier=8, tailles_ok=False)
        env = tempfile.mkdtemp()
        avant = open(os.path.join(site, "index.html")).read()
        r = run(["--site", site], env)
        self.assertEqual(r.returncode, 1)
        self.assertIn("insuffisant", r.stdout)
        shutil.rmtree(d); shutil.rmtree(env)

    def test_dry_run_sans_ecriture(self):
        d, site = fixture()
        env = tempfile.mkdtemp()
        avant = open(os.path.join(site, "index.html")).read()
        r = run(["--site", site, "--dry-run"], env)
        self.assertEqual(r.returncode, 0)
        self.assertIn("DRY-RUN", r.stdout)
        self.assertEqual(open(os.path.join(site, "index.html")).read(), avant)
        self.assertFalse(os.path.exists(os.path.join(site, "index.html.bak-20261218")) )
        shutil.rmtree(d); shutil.rmtree(env)


if __name__ == "__main__":
    unittest.main(verbosity=2)
