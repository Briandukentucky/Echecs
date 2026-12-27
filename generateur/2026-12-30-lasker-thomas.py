# Vidéo du 30/12/2026 : « Lasker - Thomas : la chasse au roi » (PARTIE CÉLÈBRE), moteur v2.
# Edward Lasker - George Alan Thomas, City of London Chess Club, 1912 (partie amicale, rapide).
# Coups du 10e au 18e (identiques dans les sources ; l'ordre des premiers coups varie, on ne le montre pas) :
# 10.Dh5 De7 11.Dxh7+ !! Rxh7 12.Cxf6+ (échec double) Rh6 13.Ceg4+ Rg5 14.h4+ Rf4 15.g3+ Rf3 16.Fe2+ Rg2
# 17.Th2+ Rg1 18.Rd2# (échec à la découverte de la tour a1).
# Sources : chesshistory.com (Edward Winter, « Chaos in a Miniature » : 29/10/1912, City of London Chess Club,
# partie amicale à la pendule, 18.Rd2# et non le roque) ; gameknot.com (Lasker-Thomas, London 1912, même fin) ;
# chess.com (S. Copeland, City of London Chess Club).
# Stockfish 19 (prof. 22) après 10...De7 : 11.Dxh7+ mat forcé (Lasker n'a pas pris le chemin le plus court, d'après Winter) ; 2e coup 11.Cf6+ +0,56. python-chess : 12.Cxf6+ échec
# double (d3 et f6), 18.Rd2 mat.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401


def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos


def depuis_fen(fen):
    pos = {}
    for r, ligne in enumerate(fen.split()[0].split("/")):
        c = 0
        for ch in ligne:
            if ch.isdigit():
                c += int(ch)
            else:
                pos["abcdefgh"[c] + str(8 - r)] = ("w" if ch.isupper() else "b") + ch.upper()
                c += 1
    return pos

TITRE = "Lasker - Thomas : la chasse au roi"
CATEGORIE = "PARTIE CÉLÈBRE"

P10 = depuis_fen("rn3rk1/pbppq1pp/1p2pb2/4N2Q/3PN3/3B4/PPP2PPP/R3K2R")
SAC = [("h5", "h7"), ("g8", "h7")]
P11 = suite(P10, SAC)
DBL = [("e4", "f6"), ("h7", "h6")]
P12 = suite(P11, DBL)
CHASSE1 = [("e5", "g4"), ("h6", "g5"), ("h2", "h4"), ("g5", "f4"), ("g2", "g3"), ("f4", "f3")]
P15 = suite(P12, CHASSE1)
CHASSE2 = [("d3", "e2"), ("f3", "g2"), ("h1", "h2"), ("g2", "g1")]
P17 = suite(P15, CHASSE2)
MAT = play(P17, ("e1", "d2"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment un roi peut-il traverser tout l'échiquier ?", 5.0, P10, [], [], [], []),
    ("MT", "Londres, 1912. Lasker a les Blancs, et il sacrifie sa dame !", 5.0, P10, SAC[:1], [], [], [("h7", "g8", RED)]),
    ("MS", "Le roi noir prend la dame !", 3.0, play(P10, ("h5", "h7")), SAC[1:], [], [], []),
    ("MT", "12.Cxf6, échec double ! Le cavalier et le fou donnent échec.", 4.5, P11, DBL[:1], [], ["h7"],
     [("f6", "h7", RED), ("d3", "h7", RED)]),
    ("MN", "Le roi doit avancer. Et les échecs continuent !", 4.0, play(P11, DBL[0]), DBL[1:], [], [], []),
    ("MN", "Cavalier, pions : chaque échec pousse le roi plus bas.", 5.0, P12, CHASSE1, [], ["f3"], []),
    ("MS", "Le roi noir descend jusqu'au bout de l'échiquier !", 4.0, P15, CHASSE2, [], ["g1"], []),
    ("MT", "18.Rd2 échec et mat ! Le roi blanc s'écarte et la tour a1 donne le mat.", 5.5, P17, [("e1", "d2")], [], ["g1"],
     [("a1", "g1", RED)]),
    ("MMH", "Retiens : un roi sorti de son abri peut être chassé jusqu'au mat.", 4.5, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=P10, fleches=[("h5", "h7", RED)], rouges=["g8"],
                 accroche="Le roi traverse tout !", expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
