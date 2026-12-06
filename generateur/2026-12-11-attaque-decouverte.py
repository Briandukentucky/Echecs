# Vidéo du 11/12/2026 : « L'attaque à la découverte » (PRINCIPE), moteur v2.
# Position construite : r3k3/pp3ppq/8/8/4N3/8/PPB2PPP/3R2K1 w (tour d1 ajoutée après la relecture : le cavalier d6 est protégé).
# Stockfish 19 : 1.Cd6+ meilleur coup, 1...Re7 2.Fxh7 (voir verifications/2026-12-06.md).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "L'attaque à la découverte"
CATEGORIE = "PRINCIPE"

D0 = {"g1": "wK", "d1": "wR", "c2": "wB", "e4": "wN", "a2": "wP", "b2": "wP", "f2": "wP", "g2": "wP", "h2": "wP",
      "e8": "bK", "a8": "bR", "h7": "bQ", "a7": "bP", "b7": "bP", "f7": "bP", "g7": "bP"}
D1 = play(D0, ("e4", "d6"))
D2 = play(D1, ("e8", "e7"))
D3 = play(D2, ("c2", "h7"))
D4 = D3

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment cacher une attaque derrière une pièce ?", 5.0, D0, [], [], [], []),
    ("MT", "C'est l'attaque à la découverte : une pièce bouge, et démasque une autre pièce.", 5.0, D0, [], [], [], []),
    ("MN", "Ici, le cavalier e4 se trouve entre le fou c2 et la dame noire.", 4.5, D0, [], ["e4"], [], [("c2", "e4", ORANGE)]),
    ("MS", "Mais ma dame attaque ton cavalier !", 3.0, D0, [], [], ["e4"], [("h7", "e4", RED)]),
    ("MT", "1.Cd6+ ! Le cavalier saute avec échec…", 4.0, D0, [("e4", "d6")], [], ["e8"], [("d6", "e8", RED)]),
    ("MT", "…et le fou attaque la dame !", 3.5, D1, [], [], ["e8", "h7"], [("d6", "e8", pale(RED)), ("c2", "h7", RED)]),
    ("MS", "Je dois d'abord sauver mon roi !", 3.0, D1, [], [], ["e8", "h7"], [("c2", "h7", RED)]),
    ("MN", "1...Re7 2.Fxh7 : la dame tombe, et la tour d1 protège le cavalier !", 5.0, D1, [("e8", "e7"), ("c2", "h7")], [], [], [("d1", "d6", GREEN)]),
    ("MT", "Le secret : la pièce qui bouge doit menacer quelque chose. Un échec, c'est encore mieux !", 5.5, D4, [], [], [], []),
    ("MMH", "Retiens : quand une pièce en cache une autre, demande-toi ce qu'elle démasquerait en bougeant !", 6.0, D4, [], [], [], []),
    ("CTA", None, 3.5, D4, [], [], [], []),
]

MINIATURE = dict(position=D1, fleches=[("d6", "e8", RED), ("c2", "h7", RED)], rouges=["e8", "h7"], accroche="Deux menaces d'un coup !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
