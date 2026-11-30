#!/bin/bash
export NIGHTLY_ORDRES_FILE=/home/user/nightly-orders/test/ORDRES.md
export NIGHTLY_ARCHIVE_FILE=/home/user/nightly-orders/test/ORDRES-ARCHIVE.md
export NIGHTLY_HARNESS=/home/user/nightly-orders/test/stub_harness.py
export NIGHTLY_STATE_DIR=/home/user/nightly-orders/test/state
export NIGHTLY_LOG_DIR=/home/user/nightly-orders/test/logs
rm -f $NIGHTLY_STATE_DIR/state.json $NIGHTLY_ARCHIVE_FILE

echo "=== T1 : dry-run, fichier intact ==="
printf '# ORDRES\n- verifier etat n8n\n' > $NIGHTLY_ORDRES_FILE
python3 /home/user/nightly-orders/nightly_orders.py --dry-run
grep -q "verifier etat n8n" $NIGHTLY_ORDRES_FILE && echo "T1 OK"

echo "=== T2 : 4 ordres (fait / deja / echec / manuel) ==="
printf '# ORDRES du jour\nverifier etat n8n\n- ORDRE-DEJA relancer le service X\n* ORDRE-ECHEC corriger le bug Y\n1. ORDRE-MANUEL redemarrer n8n\n' > $NIGHTLY_ORDRES_FILE
python3 /home/user/nightly-orders/nightly_orders.py > /dev/null 2>&1
echo "--- ORDRES.md (pending uniquement attendu) ---"; cat $NIGHTLY_ORDRES_FILE
echo "--- ARCHIVE ---"; cat $NIGHTLY_ARCHIVE_FILE
grep -q "ORDRE-ECHEC corriger le bug Y" $NIGHTLY_ORDRES_FILE && echo "T2 OK : echec reste en file, archive propre"
grep -v "ORDRE-ECHEC" $NIGHTLY_ORDRES_FILE | grep -q "ORDRE-DEJA\|ORDRE-MANUEL\|verifier etat" && echo "T2 KO : ordres traites toujours en file" || echo "T2 OK : les 3 traites ont ete nettoyes"

echo "=== T3 : 2 tentatives supplementaires -> abandon ==="
python3 /home/user/nightly-orders/nightly_orders.py > /dev/null 2>&1
python3 /home/user/nightly-orders/nightly_orders.py > /dev/null 2>&1
grep -v "^#" $NIGHTLY_ORDRES_FILE | grep -q "ORDRE-ECHEC" && echo "T3 KO : toujours en file" || echo "T3 OK : retire de la file apres 3 echecs"
grep -q "ABANDONNÉ\|\[ÉCHEC\]" $NIGHTLY_ARCHIVE_FILE && echo "T3 OK : trace d'abandon dans l'archive"
wc -l < $NIGHTLY_ORDRES_FILE | grep -q "^[0-3]$" && echo "T3 OK : ORDRES.md quasi vide ($(wc -l < $NIGHTLY_ORDRES_FILE) lignes)"

echo "=== T4 : file vide (header seul) ==="
printf '# ORDRES\n' > $NIGHTLY_ORDRES_FILE
python3 /home/user/nightly-orders/nightly_orders.py 2>&1 | grep -q "File vide" && echo "T4 OK"

echo "=== T5 : fichier absent ==="
rm $NIGHTLY_ORDRES_FILE
python3 /home/user/nightly-orders/nightly_orders.py 2>&1 | grep -q "introuvable" && echo "T5 OK"

echo "=== T6 : plafond MAX_ORDERS ==="
export NIGHTLY_MAX_ORDERS=2
{ echo "# ORDRES"; for i in 1 2 3 4; do echo "verifier service $i"; done; } > $NIGHTLY_ORDRES_FILE
rm -f $NIGHTLY_STATE_DIR/state.json
python3 /home/user/nightly-orders/nightly_orders.py 2>&1 | grep -q "2 ordre(s) en attente" && echo "T6 OK : plafond respecte"
grep -c "verifier service" $NIGHTLY_ORDRES_FILE | grep -q "^2$" && echo "T6 OK : 2 restent pour demain"

echo "=== TOUS TESTS TERMINES ==="
