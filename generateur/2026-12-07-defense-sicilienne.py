# Vidéo du 07/12/2026 : « La défense sicilienne » (OUVERTURE), moteur v2.
# Ligne vérifiée (python-chess + Stockfish 19) : 1.e4 c5 2.Cf3 d6 3.d4 cxd4 4.Cxd4 Cf6 5.Cc3 a6 (Najdorf).
# Usage : python3 <ce fichier> <dossier_images> <video.mp4> <ffmpeg>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "La défense sicilienne"
CATEGORIE = "OUVERTURE"

P0 = initial()
E4 = play(P0, ("e2", "e4"))
C5 = play(E4, ("c7", "c5"))
L3 = [("g1", "f3"), ("d7", "d6"), ("d2", "d4")]
D4 = C5
for m in L3:
    D4 = play(D4, m)
L4 = [("c5", "d4"), ("f3", "d4")]
X4 = D4
for m in L4:
    X4 = play(X4, m)
L5 = [("g8", "f6"), ("b1", "c3"), ("a7", "a6")]
NAJ = X4
for m in L5:
    NAJ = play(NAJ, m)

# (code, texte, durée, position de départ, coups animés, cases dorées, cases rouges, flèches)
SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment répondre à 1.e4 sans jouer 1...e5 ?", 5.0, P0, [("e2", "e4")], [], [], []),
    ("MT", "Avec la défense sicilienne : 1...c5 !", 4.0, E4, [("c7", "c5")], ["c5"], [], []),
    ("MS", "Un pion sur le côté ? Mais le centre, c'est ici !", 4.0, C5, [], ["d4", "d5", "e4", "e5"], [], []),
    ("MT", "Regarde : le pion c5 surveille déjà d4.", 4.0, C5, [], ["d4"], [], [("c5", "d4", BLEU_F)]),
    ("MN", "2.Cf3 d6 3.d4 : le centre s'ouvre.", 4.5, C5, L3, [], [], []),
    ("MT", "3...cxd4 4.Cxd4 : un pion de côté contre un pion du centre !", 5.0, D4, L4, [], [], []),
    ("MH", "J'ai deux pions centraux, et toi un seul !", 4.0, X4, [], ["d6", "e7"], ["e4"], []),
    ("MN", "Après 4...Cf6 5.Cc3 a6, c'est la variante Najdorf.", 5.0, X4, L5, [], [], []),
    ("MMH", "Une arme de Fischer et de Kasparov !", 3.5, NAJ, [], [], [], []),
    ("MT", "Retiens : la sicilienne déséquilibre la partie, pour jouer le gain avec les noirs !", 6.0, NAJ, [], [], [], []),
    ("CTA", None, 3.5, NAJ, [], [], [], []),
]

MINIATURE = dict(position=C5, fleches=[("c5", "d4", BLEU_F)], dorees=["d4"], accroche="Une arme contre 1.e4 !",
                 expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
