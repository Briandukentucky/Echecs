# Vidéo du 26/12/2026 : « Trouve le mat en 2 » (DÉFI), moteur v2. Thème : mat de Boden (deux fous croisés, sacrifice de dame).
# Exercice construit (pas une partie réelle) : FEN 2kr3r/pp1n1ppp/2n1b3/8/5B1q/5Q2/PPP1BPPP/R5K1 w.
# Stockfish 19 (prof. 26, multipv 5) : 1.Dxc6+ !! mat en 2 (1...bxc6 seul coup légal, 2.Fa6#) ; 2e coup 1.g3 -6,85 ;
# les autres -8,8 ou pire (les Noirs ont beaucoup plus de matériel). Coups tentants : 1.Fg5 ? (attaque dame et tour)
# Dxg5 -10,31 ; 1.Fa6 ? -8,78 (meilleure défense 1...Cdb8, -8,66).
# Source : Wikipédia en (Boden's Mate) : mat par deux fous sur des diagonales croisées, souvent après un sacrifice de dame en c6.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Trouve le mat en 2"
CATEGORIE = "DÉFI"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = {"g1": "wK", "f3": "wQ", "a1": "wR", "e2": "wB", "f4": "wB",
      "a2": "wP", "b2": "wP", "c2": "wP", "f2": "wP", "g2": "wP", "h2": "wP",
      "c8": "bK", "d8": "bR", "h8": "bR", "d7": "bN", "c6": "bN", "e6": "bB", "h4": "bQ",
      "a7": "bP", "b7": "bP", "f7": "bP", "g7": "bP", "h7": "bP"}
O1, O2 = ("f4", "g5", BLEU_F, "1"), ("e2", "a6", BLEU_F, "2")
SAC = play(P0, ("f3", "c6"))
P1 = play(SAC, ("b7", "c6"))
MAT = play(P1, ("e2", "a6"))
F1 = [("f4", "g5"), ("h4", "g5")]

SC = [
    ("MQ", "Les Blancs jouent, avec moins de pièces. Trouveras-tu le mat en 2 ?", 5.0, P0, [], [], [], []),
    ("DEFI", None, 3.0, P0, [], [], [], []),
    ("MT", "1.Dxc6+ !! La dame se sacrifie sur c6.", 3.5, P0, [("f3", "c6")], [], [], [("c6", "c8", GREEN)]),
    ("MN", "Le fou f4 garde la case b8 : le pion doit prendre.", 5.0, SAC, [("b7", "c6")], ["b8"], [],
     [("f4", "b8", ORANGE)]),
    ("MT", "2.Fa6 mat ! Les deux fous se croisent : c'est le mat de Boden.", 5.0, P1, [("e2", "a6")], [], ["c8"],
     [("a6", "c8", GREEN), ("f4", "c7", GREEN)]),
    ("MS", "Et 1.Fg5 ? Il attaque la dame et la tour !", 3.5, P0, [], [], [], [O1, O2]),
    ("MN", "Mais la dame noire prend le fou. Plus d'attaque !", 3.5, P0, F1, [], ["g5"], [("e2", "a6", pale(BLEU_F), "2")]),
    ("MT", "Et 1.Fa6 tout de suite ? Le cavalier recule en b8 et défend.", 5.0, P0, [], [], [],
     [("f4", "g5", pale(BLEU_F), "1"), ("e2", "a6", BLEU_F, "2"), ("d7", "b8", RED)]),
    ("MMH", "Retiens : un roi en c8 et deux fous qui visent ses cases, pense au mat de Boden !", 5.0, MAT, [], [], [], []),
    ("MH", "Tu l'avais trouvé ? Dis-le en commentaire !", 3.5, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[], rouges=["c8"], accroche="Moins de pièces, et pourtant…",
                 expr_min="question", expr_mou="neutre")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
