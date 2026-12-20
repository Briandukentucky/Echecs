# Vidéo du 22/12/2026 : « L'opposition des rois » (PRINCIPE), moteur v2.
# Position construite : Blancs Rd5, pion d4 ; Noirs Rd7 (8/3k4/8/3K4/3P4/8/8/8).
# Sources : Wikipédia en (Opposition (chess)) : rois sur la même colonne séparés d'une case, celui qui n'a pas le trait
# « a l'opposition » ; trait aux Noirs : les Blancs gagnent ; trait aux Blancs : nulle. Wikipédia en (Key square).
# Stockfish 19 (prof. 30) : trait aux Noirs, mat en 14 à 15 pour les Blancs quel que soit le coup (1...Rc7 2.Re6 mat en 14) ;
# trait aux Blancs, 0,00 pour tous les coups (1.Rc5 Rc7 0,00).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "L'opposition des rois"
CATEGORIE = "PRINCIPE"

P0 = {"d5": "wK", "d4": "wP", "d7": "bK"}
N1 = play(P0, ("d7", "c7"))
N2 = play(N1, ("d5", "e6"))
B1 = play(P0, ("d5", "c5"))
B2 = play(B1, ("d7", "c7"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment mon roi aide-t-il mon pion à aller à dame ?", 5.0, P0, [], [], [], []),
    ("MT", "Grâce à l'opposition ! Les rois sont face à face sur la même colonne, avec une case entre eux.", 5.0, P0, [], ["d6"], [], []),
    ("MN", "Aucun roi ne peut avancer sur cette case. Celui qui doit jouer doit céder le passage.", 5.0, P0, [], ["d6"], [], []),
    ("MT", "Ici, c'est aux Noirs de jouer. Les Blancs ont l'opposition !", 4.0, P0, [], [], [], []),
    ("MN", "Le roi noir s'écarte en c7…", 3.0, P0, [("d7", "c7")], [], [], []),
    ("MT", "… alors le roi blanc passe de l'autre côté : Re6 ! Il ouvre la route du pion.", 5.0, N1, [("d5", "e6")], ["d7"], [],
     [("d4", "d8", GREEN)]),
    ("MS", "Et si ce sont les Blancs qui doivent jouer ?", 3.5, P0, [], [], [], []),
    ("MN", "Alors le roi noir se remet toujours en face. Si Rc5, alors Rc7 !", 4.5, P0, [("d5", "c5"), ("d7", "c7")], ["c6"], [], []),
    ("MT", "Le roi blanc ne passe plus : c'est nulle.", 3.5, B2, [], [], [], []),
    ("MMH", "Retiens : en finale de pions, avoir l'opposition, c'est souvent gagner ou sauver la partie !", 5.0, B2, [], [], [], []),
    ("CTA", None, 3.5, B2, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[], dorees=["d6"], accroche="Celui qui joue doit céder",
                 expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
