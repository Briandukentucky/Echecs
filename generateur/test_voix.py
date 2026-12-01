# Fait dire toutes les répliques d'une vidéo et contrôle leur articulation.
# Usage : python test_voix.py <dossier_sortie>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voix
import modele_v2 as V
from diction import a_prononcer

QUI = {"MQ": "min", "MS": "min", "MH": "min", "MT": "mou", "MN": "mou", "MMH": "mou"}
d = sys.argv[1]
os.makedirs(d, exist_ok=True)
for i, (code, txt, *_) in enumerate(V.SC):
    if not txt:
        continue
    r = voix.dire_et_verifier(QUI[code], txt, os.path.join(d, f"r{i:02d}.wav"))
    etat = "OK" if r["ok"] else "A REVOIR"
    print(f"{i:2d} {QUI[code]} score={r['score']:.2f} vitesse={r['vitesse']:.2f} duree={r['duree']:.1f}s {etat}")
    print("     attendu :", a_prononcer(txt))
    print("     compris :", r["compris"])
