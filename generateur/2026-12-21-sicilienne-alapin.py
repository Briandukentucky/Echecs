# Vidéo du 21/12/2026 : « La sicilienne : l'Alapin » (OUVERTURE, variante de la semaine), moteur v2.
# 1.e4 c5 2.c3 d5 3.exd5 Dxd5 4.d4 Cf6 5.Cf3 e6 6.Fe2 Cc6 7.O-O cxd4 8.cxd4 Fe7 9.Cc3.
# Sources : Wikipédia en (Sicilian Defence, Alapin Variation) : 2.c3 prépare d4, 2...d5 3.exd5 Dxd5 4.d4 Cf6 5.Cf3 ;
# chess.com (Sicilian-phobia part 4) : pion isolé d4 après ...cxd4 cxd4, plus de contrôle central pour les Blancs,
# les Noirs visent le pion isolé avec leurs pièces.
# Stockfish 19 : après 2.c3, +0,10 à +0,24 ; après 5...e6, 6.Fe2 +0,11 ; après 8...Fe7, 9.Cc3 meilleur (+0,16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "La sicilienne : l'Alapin"
CATEGORIE = "OUVERTURE"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = initial()
D1 = [("e2", "e4"), ("c7", "c5")]
P1 = suite(P0, D1)
C3 = play(P1, ("c2", "c3"))
D5 = play(C3, ("d7", "d5"))
BASE = [("e4", "d5"), ("d8", "d5"), ("d2", "d4"), ("g8", "f6"), ("g1", "f3"), ("e7", "e6"),
        ("f1", "e2"), ("b8", "c6"), ("e1", "g1"), ("h1", "f1")]
P7 = suite(D5, BASE)
ECH = [("c5", "d4"), ("c3", "d4")]
P8 = suite(P7, ECH)
P8b = play(P8, ("f8", "e7"))
P9 = play(P8b, ("b1", "c3"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment jouer contre la sicilienne sans trop de théorie ?", 5.0, P0, D1, [], [], []),
    ("MT", "Avec l'Alapin : 2.c3 prépare d4, pour avoir deux pions au centre.", 4.5, P1, [("c2", "c3")], ["d4", "e4"], [], [("d2", "d4", BLEU_F)]),
    ("MS", "Et moi, j'attaque tout de suite avec 2...d5 !", 3.5, C3, [("d7", "d5")], [], [], [("d5", "e4", ORANGE)]),
    ("MN", "Voici une suite classique.", 4.5, D5, BASE, [], [], []),
    ("MT", "La dame noire est tranquille en d5 : le pion c3 occupe la case du cavalier.", 5.0, P7, [], ["c3"], [], []),
    ("MN", "Souvent, les pions s'échangent en d4. Le pion d4 blanc est alors isolé.", 5.0, P7, ECH, ["d4"], [], []),
    ("MT", "Plan des Noirs : viser ce pion avec leurs pièces, le cavalier, la dame, puis les tours.", 5.0, P8, [("f8", "e7")], ["d4"], [],
     [("c6", "d4", BLEU_F, "1"), ("d5", "d4", BLEU_F, "2")]),
    ("MT", "Plan des Blancs : profiter de l'espace. Cc3 développe une pièce et chasse la dame !", 5.5, P8b, [("b1", "c3")], [], [],
     [("c3", "d5", GREEN)]),
    ("MMH", "Retiens : 2.c3 prépare d4, et les Noirs visent ce pion d4.", 5.5, P9, [], ["d4"], [], []),
    ("CTA", None, 3.5, P9, [], [], [], []),
]

MINIATURE = dict(position=C3, fleches=[("d2", "d4", BLEU_F)], dorees=["d4", "e4"],
                 accroche="Le petit coup qui change tout", expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
