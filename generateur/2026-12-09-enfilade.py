# Vidéo du 09/12/2026 : « L'enfilade » (PRINCIPE), moteur v2.
# Position construite : 8/5p1p/2k4q/8/8/8/5PPP/R5K1 w (pion g7 retiré après la relecture : sinon finale nulle).
# Stockfish 19 : 1.Ta6+ Rd5 2.Txh6, les blancs gagnent (voir verifications/2026-12-06.md).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "L'enfilade"
CATEGORIE = "PRINCIPE"

E0 = {"g1": "wK", "a1": "wR", "f2": "wP", "g2": "wP", "h2": "wP",
      "c6": "bK", "h6": "bQ", "f7": "bP", "h7": "bP"}
E1 = play(E0, ("a1", "a6"))
E2 = play(E1, ("c6", "d5"))
E3 = play(E2, ("a6", "h6"))
E4 = E3

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment gagner une pièce cachée derrière le roi ?", 5.0, E0, [], [], [], []),
    ("MT", "Avec une enfilade : on attaque une grosse pièce, et on prend celle qui est derrière.", 5.5, E0, [], [], [], []),
    ("MN", "Ici, le roi noir et sa dame sont sur la même rangée.", 4.0, E0, [], ["c6", "h6"], [], []),
    ("MT", "La tour donne échec : 1.Ta6+ !", 4.0, E0, [("a1", "a6")], [], ["c6"], [("a6", "c6", RED)]),
    ("MS", "Le roi est obligé de bouger…", 3.0, E1, [], [], ["c6"], [("a6", "c6", RED)]),
    ("MT", "1...Rd5, et la tour prend la dame : 2.Txh6 !", 4.5, E1, [("c6", "d5"), ("a6", "h6")], [], [], []),
    ("MH", "La dame est tombée !", 3.0, E3, [], ["h6"], [], []),
    ("MN", "Et les noirs ne peuvent même pas reprendre : les blancs gagnent !", 4.5, E3, [], [], [], []),
    ("MT", "C'est un clouage à l'envers : la pièce de devant vaut plus que celle de derrière.", 5.0, E4, [], [], [], []),
    ("MMH", "Retiens : seuls le fou, la tour et la dame font des enfilades. Méfie-toi des pièces alignées !", 6.0, E4, [], [], [], []),
    ("CTA", None, 3.5, E4, [], [], [], []),
]

MINIATURE = dict(position=E1, fleches=[("a6", "h6", RED)], rouges=["c6"], dorees=["h6"], accroche="La dame tombe !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
