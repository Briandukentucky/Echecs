# Vidéo du 14/12/2026 : « Réti - Tartakower : mat en 11 coups » (PARTIE CÉLÈBRE), moteur v2.
# Réti - Tartakower, Vienne, 1910, 1-0 (Caro-Kann). Coups : 1.e4 c6 2.d4 d5 3.Cc3 dxe4 4.Cxe4 Cf6 5.Dd3 e5
# 6.dxe5 Da5+ 7.Fd2 Dxe5 8.O-O-O Cxe4 9.Dd8+ Rxd8 10.Fg5+ Rc7 11.Fd8#. Sources : E. Winter (chesshistory.com),
# caissly, chessskill (concordants). Certaines versions s'arrêtent à 10.Fg5+ (abandon) : la vidéo montre le mat comme analyse.
# Stockfish 19 : après 8.O-O-O, meilleur 8...Fe7 (+1,74) ; après 8...Cxe4 ?, mat en 3 (9.Dd8+).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Réti - Tartakower : l'échec double"
CATEGORIE = "PARTIE CÉLÈBRE"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = initial()
L7 = [("e2", "e4"), ("c7", "c6"), ("d2", "d4"), ("d7", "d5"), ("b1", "c3"), ("d5", "e4"), ("c3", "e4"), ("g8", "f6"),
      ("d1", "d3"), ("e7", "e5"), ("d4", "e5"), ("d8", "a5"), ("c1", "d2"), ("a5", "e5")]
A7 = suite(P0, L7)
L7a, L7b = L7[:6], L7[6:]
A3 = suite(P0, L7a)
ROQ = [("e1", "c1"), ("a1", "d1")]
A8 = suite(A7, ROQ)
A8N = play(A8, ("f6", "e4"))
SAC = [("d3", "d8"), ("e8", "d8")]
A9 = suite(A8N, SAC)
A10 = play(A9, ("d2", "g5"))
O1, O2 = ("d8", "e8", BLEU_F, "1"), ("d8", "c7", BLEU_F, "2")
B1 = [("d8", "e8"), ("d1", "d8")]
B2 = [("d8", "c7"), ("g5", "d8")]
MAT = suite(A10, B2)

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment gagner une partie en seulement dix coups ?", 5.0, P0, L7a, [], [], []),
    ("MT", "Vienne, 1910 : Réti, avec les Blancs, contre Tartakower.", 5.0, A3, L7b, [], [], []),
    ("MT", "8.O-O-O ! Le grand roque amène la tour sur la colonne d.", 4.5, A7, ROQ, ["d1"], [], [("d1", "d8", ORANGE)]),
    ("MS", "8...Cxe4 ? Le cavalier noir croit gagner une pièce !", 4.0, A8, [("f6", "e4")], [], [], []),
    ("MT", "9.Dd8+ !! Le roi doit prendre la dame.", 5.5, A8N, SAC, [], ["d8"], []),
    ("MT", "10.Fg5+ : échec double, par le fou et la tour !", 5.0, A9, [("d2", "g5")], [], ["d8"],
     [("g5", "d8", RED), ("d1", "d8", RED)]),
    ("MN", "Si 10...Re8, 11.Td8 mat.", 4.0, A10, B1, [], ["e8"], [("d8", "c7", pale(BLEU_F), "2")]),
    ("MT", "Si 10...Rc7, 11.Fd8 mat !", 4.0, A10, B2, [], ["c7"], [("d8", "e8", pale(BLEU_F), "1")]),
    ("MS", "Quoi qu'il joue, c'est mat ! Tartakower abandonne.", 3.5, A10, [], [], ["d8"], [("d8", "e8", pale(BLEU_F), "1"), ("d8", "c7", pale(BLEU_F), "2")]),
    ("MMH", "Retiens : contre un échec double, seul le roi peut bouger !", 5.5, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=A9, fleches=[("d2", "g5", GREEN)], rouges=["d8"], accroche="La dame sacrifiée !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
