# Vidéo du 02/01/2027 : « Trouve le mat en 3 » (DÉFI), moteur v2. Thème : mat d'Anastasie (cavalier e7 + tour sur la
# colonne h, sacrifice de dame en h7). Exercice construit (pas une partie réelle).
# FEN r4rk1/1p3ppp/p7/3N3Q/8/4R3/1q3PPP/6K1 w.
# Stockfish 19 (prof. 26, multipv 5) : 1.Ce7+ mat en 3 (1...Rh8 seul coup, 2.Dxh7+ Rxh7 seul coup, 3.Th3#) ;
# 2e coup 1.g4 -6,23. Coups tentants : 1.Dxh7+ ? Rxh7 2.Th3+ Rg6 -10,52 ; 1.Th3 ? Da1+ mat en 2 pour les Noirs ;
# 1.Cf6+ ? Dxf6 -9,32.
# Sources : Wikipédia en (Checkmate pattern, Anastasia's mate : cavalier et tour, roi coincé contre le bord par une
# pièce de son camp, souvent après un sacrifice sur la colonne h) ; chess.com (Anastasia's Mate : le cavalier couvre
# g6 et g8, la tour attaque sur la colonne ouverte, souvent après un sacrifice de dame).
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

TITRE = "Trouve le mat en 3"
CATEGORIE = "DÉFI"

P0 = depuis_fen("r4rk1/1p3ppp/p7/3N3Q/8/4R3/1q3PPP/6K1")
P1 = suite(P0, [("d5", "e7"), ("g8", "h8")])
P2 = suite(P1, [("h5", "h7"), ("h8", "h7")])
MAT = play(P2, ("e3", "h3"))
O1, O2 = ("h5", "h7", BLEU_F, "1"), ("e3", "h3", BLEU_F, "2")

SC = [
    ("MQ", "Les Blancs jouent, avec moins de matériel. Trouveras-tu le mat en 3 ?", 5.0, P0, [], [], [], []),
    ("DEFI", None, 3.0, P0, [], [], [], []),
    ("MT", "1.Ce7 échec ! Le roi n'a qu'une case : h8.", 4.0, P0, [("d5", "e7"), ("g8", "h8")], [], [], [("e7", "g8", GREEN)]),
    ("MT", "2.Dxh7 échec !! La dame se sacrifie, et le roi doit la prendre.", 5.0, P1, [("h5", "h7"), ("h8", "h7")], [], [], []),
    ("MT", "3.Th3, échec et mat !", 3.0, P2, [("e3", "h3")], [], ["h7"], [("h3", "h7", GREEN)]),
    ("MN", "Le cavalier garde g6 et g8 : c'est le mat d'Anastasie.", 6.0, MAT, [], ["g6", "g8"], ["h7"],
     [("e7", "g6", GREEN), ("e7", "g8", GREEN)]),
    ("MS", "Et prendre en h7 tout de suite ? Ou jouer Th3 ?", 4.0, P0, [], [], [], [O1, O2]),
    ("MN", "1.Dxh7 ? Le roi prend, et il s'enfuit en g6.", 5.0, P0,
     [("h5", "h7"), ("g8", "h7"), ("e3", "h3"), ("h7", "g6")], [], [], [("e3", "h3", pale(BLEU_F), "2")]),
    ("MT", "Et 1.Th3 ? 1...Da1 échec ! Ce sont les Noirs qui matent.", 4.5, P0, [("e3", "h3"), ("b2", "a1")], [], ["g1"],
     [("h5", "h7", pale(BLEU_F), "1"), ("a1", "g1", RED)]),
    ("MH", "Tu l'avais trouvé ? Dis-le en commentaire !", 3.5, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[], rouges=["g8"], accroche="Ce roi semble à l'abri…",
                 expr_min="question", expr_mou="neutre")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
