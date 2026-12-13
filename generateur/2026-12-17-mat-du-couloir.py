# Vidéo du 17/12/2026 : « Le mat du couloir » (PRINCIPE), moteur v2.
# Exercice construit : FEN 6k1/pb3ppp/1p6/8/8/7P/P4PP1/3R2K1 w : 1.Td8# (Stockfish : mat en 1).
# Avec ...h6 (FEN 6k1/pb3pp1/1p5p/8/8/7P/P4PP1/3R2K1 w) : 1.Td8+ Rh7, plus de mat (+5,86 : les Blancs restent mieux).
# Source : Wikipédia en (Back-rank checkmate) : mat par tour ou dame sur la dernière rangée, roi bloqué par ses pions ; la « luft ».
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Le mat du couloir"
CATEGORIE = "PRINCIPE"

P0 = {"g1": "wK", "d1": "wR", "a2": "wP", "f2": "wP", "g2": "wP", "h3": "wP",
      "g8": "bK", "b7": "bB", "a7": "bP", "b6": "bP", "f7": "bP", "g7": "bP", "h7": "bP"}
MAT = play(P0, ("d1", "d8"))
H6 = dict(P0); del H6["h7"]; H6["h6"] = "bP"
ECH = play(H6, ("d1", "d8"))
FUITE = play(ECH, ("g8", "h7"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment un roi bien abrité peut-il être maté ?", 5.0, P0, [], [], [], []),
    ("MT", "Regarde le roi noir : trois pions devant lui. Il se croit à l'abri.", 4.5, P0, [], ["f7", "g7", "h7"], [], []),
    ("MN", "Mais la tour blanche vise la dernière rangée.", 3.5, P0, [], [], [], [("d1", "d8", ORANGE)]),
    ("MT", "1.Td8, échec et mat !", 3.0, P0, [("d1", "d8")], [], ["g8"], [("d8", "g8", RED)]),
    ("MS", "Mat ?! Il est entouré de ses propres pions !", 3.5, MAT, [], [], ["f7", "g7", "h7"], []),
    ("MT", "Justement : ses pions lui bloquent la fuite. C'est le mat du couloir.", 4.5, MAT, [], [], ["g8"], []),
    ("MN", "Pour l'éviter, on avance un pion devant le roi, par exemple ...h6.", 4.5, P0, [], ["h6"], [], [("h7", "h6", BLEU_F)]),
    ("MT", "Maintenant, Td8+ n'est plus mat : le roi s'échappe en h7.", 4.5, H6, [("d1", "d8"), ("g8", "h7")], ["h7"], [], []),
    ("MH", "Ouf ! Le roi a une case pour s'échapper !", 3.5, FUITE, [], ["h7"], [], []),
    ("MMH", "Retiens : quand tu as le temps, donne une case de fuite à ton roi. Les Blancs l'ont fait avec h3 !", 6.0, FUITE, [], ["h3"], [], []),
    ("CTA", None, 3.5, FUITE, [], [], [], []),
]

MINIATURE = dict(position=MAT, fleches=[("d8", "g8", RED)], rouges=["g8"], accroche="Prisonnier de ses pions !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
