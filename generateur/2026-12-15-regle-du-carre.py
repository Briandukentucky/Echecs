# Vidéo du 15/12/2026 : « La règle du carré » (PRINCIPE), moteur v2.
# Exercice construit : FEN 8/8/8/5k2/P7/8/8/6K1. Stockfish 19 (prof. 30) : trait aux Noirs 0,00 (1...Re6/Re5 entrent
# dans le carré a4-a8-e8-e4) ; trait aux Blancs : 1.a5 mat en 14. Source : Wikipédia en (King and pawn versus king).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "La règle du carré"
CATEGORIE = "PRINCIPE"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = {"g1": "wK", "a4": "wP", "f5": "bK"}
CARRE = [f + r for f in "abcde" for r in "45678"]
PETIT = [f + r for f in "abcd" for r in "5678"]
NUL = [("f5", "e5"), ("a4", "a5"), ("e5", "d6"), ("a5", "a6"), ("d6", "c7"), ("a6", "a7"), ("c7", "b7")]
FIN_NUL = suite(P0, NUL)
A5 = play(P0, ("a4", "a5"))
GAIN = [("f5", "e6"), ("a5", "a6"), ("e6", "d7"), ("a6", "a7"), ("d7", "c7"), ("a7", "a8")]
FIN_GAIN = suite(A5, GAIN)
DAME = dict(FIN_GAIN); DAME["a8"] = "wQ"

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment savoir si mon roi rattrape un pion ?", 5.0, P0, [], [], [], []),
    ("MT", "Le pion blanc file vers a8. Le roi noir peut-il l'arrêter ?", 4.5, P0, [], [], ["a8"], [("a4", "a8", ORANGE)]),
    ("MT", "Dessine un carré : du pion jusqu'à la case de promotion, puis autant de cases sur le côté.", 6.0, P0, [], CARRE, [], []),
    ("MN", "Si le roi peut entrer dans le carré, il rattrape le pion.", 4.0, P0, [], CARRE, [], [("f5", "e5", BLEU_F)]),
    ("MT", "Trait aux Noirs : 1...Re5 : le roi entre dans le carré.", 5.5, P0, NUL, CARRE, [], []),
    ("MH", "Le roi arrive à temps : le pion est perdu, c'est nulle !", 3.5, FIN_NUL, [], [], ["a7"], []),
    ("MS", "Et si ce sont les Blancs qui jouent ?", 3.0, P0, [], CARRE, [], []),
    ("MT", "1.a5 ! Le carré rétrécit, et le roi reste dehors.", 4.5, P0, [("a4", "a5")], PETIT, ["f5"], []),
    ("MN", "Le roi court, mais trop tard : le pion devient dame !", 4.5, A5, GAIN, PETIT, [], []),
    ("MMH", "Retiens : dans une course roi contre pion, dessine le carré dans ta tête. Et compte qui a le trait !", 6.0, DAME, [], [], [], []),
    ("CTA", None, 3.5, DAME, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[("a4", "a8", ORANGE)], dorees=CARRE, accroche="Le roi arrive à temps ?",
                 expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
