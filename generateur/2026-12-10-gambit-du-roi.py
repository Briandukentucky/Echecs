# Vidéo du 10/12/2026 : « Le gambit du roi » (OUVERTURE), moteur v2.
# 1.e4 e5 2.f4 exf4 3.Cf3 ; refus 2...Fc5. Stockfish 19 : après 2.f4, -0,55 (un peu risqué pour les blancs) ;
# après 2...exf4, 3.Cf3 parmi les meilleurs coups (-0,55, meilleur -0,52) ; 3.d4 ? Dh4+ (-0,84).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Le gambit du roi"
CATEGORIE = "OUVERTURE"

P0 = initial()
L2 = [("e2", "e4"), ("e7", "e5"), ("f2", "f4")]
G2 = P0
for m in L2:
    G2 = play(G2, m)
X2 = play(G2, ("e5", "f4"))
CF3 = play(X2, ("g1", "f3"))
FC5 = play(G2, ("f8", "c5"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment attaquer dès le deuxième coup ?", 5.0, P0, [], [], [], []),
    ("MT", "Avec le gambit du roi : 1.e4 e5 2.f4 !", 4.0, P0, L2, [], [], []),
    ("MS", "Mais tu donnes un pion !", 3.0, G2, [], [], ["f4"], [("e5", "f4", ORANGE)]),
    ("MT", "Oui, c'est un gambit : on offre un pion pour attirer le pion e5 hors du centre.", 5.5, G2, [], [], [], [("e5", "f4", ORANGE)]),
    ("MN", "Si 2...exf4, les blancs pourront jouer d4 et ouvrir la colonne f.", 5.0, G2, [("e5", "f4")], ["f2", "f3"], [], [("d2", "d4", BLEU_F)]),
    ("MT", "Attention : la dame noire menace 3...Dh4+ !", 4.0, X2, [], [], ["e1"], [("d8", "h4", ORANGE)]),
    ("MN", "Alors on joue 3.Cf3 : le cavalier surveille la case h4.", 4.5, X2, [("g1", "f3")], ["h4"], [], [("f3", "h4", GREEN)]),
    ("MT", "Les noirs peuvent aussi refuser : 2...Fc5 empêche le petit roque blanc.", 5.0, G2, [("f8", "c5")], [], ["g1"], [("c5", "g1", RED)]),
    ("MN", "Les ordinateurs le trouvent un peu risqué, mais il était très populaire au 19e siècle.", 5.5, FC5, [], [], [], []),
    ("MMH", "Retiens : après 2.f4, attaque vite, sinon le pion donné te manquera !", 6.5, CF3, [], [], [], []),
    ("CTA", None, 3.5, CF3, [], [], [], []),
]

MINIATURE = dict(position=G2, fleches=[("e5", "f4", ORANGE)], dorees=["f4"], accroche="Un pion pour attaquer !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
