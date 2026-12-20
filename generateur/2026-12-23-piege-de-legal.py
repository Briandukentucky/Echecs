# Vidéo du 23/12/2026 : « Le piège de Légal » (OUVERTURE, piège de la semaine), moteur v2.
# 1.e4 e5 2.Cf3 Cc6 3.Fc4 d6 4.Cc3 Fg4 5.h3 Fh5? 6.Cxe5 ! Fxd1?? 7.Fxf7+ Re7 8.Cd5#.
# Sources : Wikipédia en (Légal Trap) : suite principale, partie de Légal contre Saint Brie à Paris, datée 1750
# (date probablement fausse, sans doute 1787) : plus de 200 ans dans les deux cas ; 6...Cxe5 7.Dxh5 : un pion de plus.
# chess.com (blog vitualis, Quick Wins #100) et chessfox.com (Légal's Mate) : même mécanisme.
# Stockfish 19 : après 5.h3, meilleur 5...Fe6 (+0,45) ; 5...Fh5 ? +2,35 ; 6.Cxe5 meilleur ; après 6.Cxe5,
# 6...Cxe5 7.Dxh5 +2,44 ; 6...dxe5 7.Dxh5 +2,58 ; 6...Fxd1 ?? mat en 2 (7.Fxf7+ Re7 forcé, 8.Cd5#).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Le piège de Légal"
CATEGORIE = "OUVERTURE"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = initial()
BASE = [("e2", "e4"), ("e7", "e5"), ("g1", "f3"), ("b8", "c6"), ("f1", "c4"), ("d7", "d6"), ("b1", "c3"), ("c8", "g4")]
P4 = suite(P0, BASE)
H3 = [("h2", "h3"), ("g4", "h5")]
P5 = suite(P4, H3)
P6 = play(P5, ("f3", "e5"))
PRISE = [("h5", "d1"), ("c4", "f7"), ("e8", "e7")]
P7 = suite(P6, PRISE)
MAT = play(P7, ("c3", "d5"))
BON = [("c6", "e5"), ("d1", "h5")]
P7b = suite(P6, BON)

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment gagner en laissant prendre sa dame ?", 5.0, P0, [], [], [], []),
    ("MT", "Avec le piège de Légal : il a plus de 200 ans ! Voici le début.", 5.0, P0, BASE, [], [], []),
    ("MT", "Le fou cloue le cavalier sur la dame. 5.h3 Fh5 ? C'est l'erreur.", 4.5, P4, H3, [], [], [("h5", "d1", ORANGE)]),
    ("MS", "6.Cxe5 ! Mais le cavalier laisse la dame en prise !", 4.0, P5, [("f3", "e5")], [], ["d1"], [("h5", "d1", RED)]),
    ("MN", "Si le fou prend la dame : 7.Fxf7+, et le roi doit aller en e7.", 4.5, P6, PRISE, [], [], []),
    ("MT", "8.Cd5, échec et mat ! Un fou et deux cavaliers suffisent.", 4.5, P7, [("c3", "d5")], [], ["e7"], [("d5", "e7", GREEN)]),
    ("MS", "Et si les Noirs ne prennent pas la dame ?", 3.0, P6, [], [], [], []),
    ("MN", "Après 6...Cxe5, la dame prend le fou h5. Les Blancs gagnent au moins un pion.", 5.0, P6, BON, [], [], []),
    ("MMH", "Retiens : avant de prendre une dame, regarde la suite !", 5.5, P7b, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=MAT, fleches=[("d5", "e7", GREEN)], rouges=["e7"], accroche="La dame offerte… et mat !",
                 expr_min="surprise", expr_mou="content")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
