import sys
prompt = sys.argv[sys.argv.index("--ask") + 1]
if "ORDRE-ECHEC" in prompt:
    print("ÉCHEC : commande refusée par la whitelist")
elif "ORDRE-DEJA" in prompt:
    print("DÉJÀ FAIT : preuve uptime 12 jours, service déjà relancé hier.")
elif "ORDRE-MANUEL" in prompt:
    print("À FAIRE MANUELLEMENT : nécessite systemctl restart, confirmation impossible la nuit.")
else:
    print("exit=0\nuptime 12 jours\nBILAN : vérification faite, tout est en ordre.")
