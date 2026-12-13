# Vidéo du 16/12/2026 : « La sicilienne : le Dragon » (OUVERTURE, variante de la semaine), moteur v2.
# 1.e4 c5 2.Cf3 d6 3.d4 cxd4 4.Cxd4 Cf6 5.Cc3 g6 6.Fe3 Fg7 7.f3 O-O 8.Dd2 Cc6 9.Fc4 Fd7 10.O-O-O Tc8 11.Fb3 Ce5 12.h4 h5.
# Sources : Wikipédia en (Dragon Variation ; Yugoslav Attack), Wikipédia fr (Défense sicilienne), ChessBase (brief history).
# Stockfish 19 : après 10.O-O-O, 10...Tc8 meilleur (+0,55), 10...Ce5 +0,78 ; après 11...Ce5, 12.h4 +0,35 (meilleur 12.Rb1 +0,89) ;
# après 12.h4, 12...h5 meilleur (+0,41, « key move » selon Wikipédia) ; après 12...h5, 13.Fh6 +0,21 (meilleur 13.Fg5 +0,27).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "La sicilienne : le Dragon"
CATEGORIE = "OUVERTURE"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = initial()
BASE = [("e2", "e4"), ("c7", "c5"), ("g1", "f3"), ("d7", "d6"), ("d2", "d4"), ("c5", "d4"), ("f3", "d4"), ("g8", "f6"), ("b1", "c3")]
OUV = suite(P0, BASE)
G6 = play(OUV, ("g7", "g6"))
FG7 = [("c1", "e3"), ("f8", "g7")]
DRA = suite(G6, FG7)
YOU = [("f2", "f3"), ("e8", "g8"), ("h8", "f8"), ("d1", "d2"), ("b8", "c6"), ("f1", "c4"), ("c8", "d7"), ("e1", "c1"), ("a1", "d1")]
Y10 = suite(DRA, YOU)
NOIRS = [("a8", "c8"), ("c4", "b3"), ("c6", "e5")]
Y11 = suite(Y10, NOIRS)
H5 = [("h2", "h4"), ("h7", "h5")]
Y12 = suite(Y11, H5)

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, pourquoi cette sicilienne s'appelle le Dragon ?", 5.0, P0, BASE, [], [], []),
    ("MT", "5...g6 ! Ces pions noirs rappelleraient la constellation du Dragon.", 5.0, OUV, [("g7", "g6")], ["d6", "e7", "f7", "g6", "h7"], [], []),
    ("MT", "Le fou g7 vise le centre et l'aile dame.", 4.0, G6, FG7, [], [], [("g7", "c3", BLEU_F)]),
    ("MN", "Contre lui, l'attaque yougoslave : les rois roquent de côtés opposés.", 5.0, DRA, YOU, ["c1", "g8"], [], []),
    ("MT", "Plan des Noirs : Tc8 sur la colonne c, et le cavalier vers e5, puis c4.", 5.5, Y10, [], ["c4"], [],
     [("a8", "c8", BLEU_F, "1"), ("c6", "e5", BLEU_F, "2")]),
    ("MN", "Plan des Blancs : ouvrir la colonne h avec le pion h.", 4.5, Y10, NOIRS, ["h7"], [], [("h2", "h4", BLEU_F, "1")]),
    ("MT", "12.h4 h5 ! C'est le coup clé : il freine le pion blanc.", 4.5, Y11, H5, ["h5"], [], []),
    ("MN", "Autre idée : Fh6, pour échanger le fou g7.", 4.0, Y12, [], ["g7"], [], [("e3", "h6", BLEU_F, "2")]),
    ("MS", "Chacun fonce sur le roi adverse ? C'est une course !", 3.5, Y12, [], [], [], []),
    ("MMH", "Retiens : le fou g7 est le trésor du Dragon !", 4.0, Y12, [], ["g7"], [], []),
    ("CTA", None, 3.5, Y12, [], [], [], []),
]

MINIATURE = dict(position=Y10, fleches=[("g7", "c3", BLEU_F), ("h2", "h4", BLEU_F)], dorees=["g7"],
                 accroche="Le fou qui crache du feu", expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
