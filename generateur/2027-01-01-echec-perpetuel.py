# Vidéo du 01/01/2027 : « L'échec perpétuel » (PRINCIPE), moteur v2. Exemple construit (pas une partie réelle).
# FEN 3r1rk1/5p1p/8/8/8/q7/6PP/2Q4K w : les Noirs ont deux tours de plus et menacent ...Dxc1+.
# Stockfish 19 (prof. 24) : 1.Dg5+ 0,00 (Rh8 2.Df6+ Rg8 3.Dg5+ répétition) ; tous les autres coups : mat en 7 pour
# les Noirs. 1.Dxa3 ?? Td1# (python-chess : mat). Coups noirs forcés : après Dg5+ seul Rh8, après Df6+ seul Rg8.
# Sources : Wikipédia en (Perpetual check : série d'échecs sans fin, nulle par triple répétition ou règle des
# 50 coups, ou accord) ; coddy.tech fr (échec perpétuel : la dame donne échec sans fin, bouée de sauvetage).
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

TITRE = "L'échec perpétuel"
CATEGORIE = "PRINCIPE"

P0 = depuis_fen("3r1rk1/5p1p/8/8/8/q7/6PP/2Q4K")
XA3 = play(P0, ("c1", "a3"))
G5 = play(P0, ("c1", "g5"))
F6 = suite(G5, [("g8", "h8"), ("g5", "f6")])
RETOUR = suite(F6, [("h8", "g8")])
G5b = play(RETOUR, ("f6", "g5"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment sauver une partie perdue ?", 4.5, P0, [], [], [], []),
    ("MT", "Les Noirs ont deux tours de plus, et leur dame attaque la dame blanche.", 5.0, P0, [], [], ["c1"], [("a3", "c1", RED)]),
    ("MS", "Facile : je prends leur dame ! 1.Dxa3 ?", 3.5, P0, [("c1", "a3")], [], [], []),
    ("MT", "Hélas : 1...Td1, échec et mat ! Ton roi n'a aucune case.", 4.5, XA3, [("d8", "d1")], [], ["h1"], [("d1", "h1", RED)]),
    ("MN", "La bonne idée : l'échec perpétuel. 1.Dg5, échec !", 4.5, P0, [("c1", "g5")], [], ["g8"], [("g5", "g8", RED)]),
    ("MT", "Le roi va en h8. 2.Df6 échec, et il revient en g8.", 5.0, G5, [("g8", "h8"), ("g5", "f6"), ("h8", "g8")], [], [], []),
    ("MN", "3.Dg5 échec, et ainsi de suite : le roi ne peut jamais s'échapper.", 5.0, RETOUR, [("f6", "g5")], [], ["g8"], []),
    ("MH", "Et alors, qui gagne ?", 2.5, G5b, [], [], [], []),
    ("MMH", "Personne ! Quand la même position revient trois fois, on peut réclamer la nulle.", 5.0, G5b, [], [], [], []),
    ("MMH", "Retiens : quand tu es perdu, cherche une série d'échecs sans fin.", 4.5, G5b, [], [], [], []),
    ("CTA", None, 3.5, G5b, [], [], [], []),
]

MINIATURE = dict(position=G5, fleches=[("g5", "g8", RED)], rouges=["g8"],
                 accroche="Deux tours de moins… et pas perdu", expr_min="surprise", expr_mou="content")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
