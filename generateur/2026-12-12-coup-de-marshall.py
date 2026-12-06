# Vidéo du 12/12/2026 : « Le coup de génie de Marshall » (COUP DE GÉNIE), moteur v2.
# Levitsky - Marshall, Breslau, 20/07/1912, 0-1. Position avant 23...Dg3 : 5rk1/pp4pp/4p3/2R3Q1/3n4/2q4r/P1P2PPP/5RK1 b.
# Stockfish 19 : 23...Dg3 !! meilleur coup (-7,50) ; 24.hxg3 Ce2# ; 24.fxg3 Ce2+ 25.Rh1 Txf1# ;
# 24.Dxg3 Ce2+ 25.Rh1 Cxg3+ 26.Rg1 Cxf1 : gagné pour les noirs (ligne principale de Wikipédia).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Le coup de génie de Marshall"
CATEGORIE = "COUP DE GÉNIE"

M0 = {"g1": "wK", "f1": "wR", "c5": "wR", "g5": "wQ", "a2": "wP", "c2": "wP", "f2": "wP", "g2": "wP", "h2": "wP",
      "g8": "bK", "f8": "bR", "h3": "bR", "c3": "bQ", "d4": "bN", "a7": "bP", "b7": "bP", "e6": "bP", "g7": "bP", "h7": "bP"}
DG3 = play(M0, ("c3", "g3"))
O1, O2, O3 = ("h2", "g3", BLEU_F, "1"), ("f2", "g3", BLEU_F, "2"), ("g5", "g3", BLEU_F, "3")
P1, P2, P3 = ("h2", "g3", pale(BLEU_F), "1"), ("f2", "g3", pale(BLEU_F), "2"), ("g5", "g3", pale(BLEU_F), "3")
V1 = [("h2", "g3"), ("d4", "e2")]
V2 = [("f2", "g3"), ("d4", "e2"), ("g1", "h1"), ("f8", "f1")]
V3 = [("g5", "g3"), ("d4", "e2"), ("g1", "h1"), ("e2", "g3")]
F3 = DG3
for m in V3:
    F3 = play(F3, m)

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment un coup peut-il valoir de l'or ?", 5.0, M0, [], [], [], []),
    ("MT", "Nous sommes en 1912. Marshall joue avec les noirs.", 4.0, M0, [], [], [], []),
    ("MN", "La dame noire est attaquée par la tour c5.", 3.5, M0, [], [], ["c3"], [("c5", "c3", RED)]),
    ("MT", "23...Dg3 !! La dame se pose là où on peut la prendre trois fois !", 5.0, M0, [("c3", "g3")], [], [], [O1, O2, O3]),
    ("MN", "Option 1 : le pion h prend, et Ce2 fait mat !", 3.5, DG3, V1, [], ["g1"], [P2, P3]),
    ("MN", "Option 2 : le pion f prend… Ce2+, puis Txf1 mat !", 4.5, DG3, V2, [], ["h1"], [P1, P3]),
    ("MN", "Option 3 : la dame prend, mais le cavalier la reprend !", 4.5, DG3, V3, [], [], [P1, P2]),
    ("MS", "Toutes les prises perdent !", 2.5, F3, [], [], [], []),
    ("MT", "Levitsky abandonne. Selon la légende, le public a jeté des pièces d'or sur l'échiquier !", 5.5, DG3, [], ["g3"], [], []),
    ("MMH", "Retiens : avant de sauver ta dame, cherche si elle peut frapper plus fort !", 5.0, DG3, [], ["g3"], [], []),
    ("CTA", None, 3.5, DG3, [], [], [], []),
]

MINIATURE = dict(position=DG3, fleches=[O1, O2, O3], dorees=["g3"], accroche="Le coup en or !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
