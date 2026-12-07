# Vidéo d'essai (07/12/2026) : nouvelle façon de traiter les OUVERTURES, centrée sur les idées
# (structure, plan de chaque camp, côté d'attaque, coups recherchés), en série par variantes.
# « La sicilienne : les idées ». Variantes suivantes, une par semaine : Najdorf, Dragon…
# Coups vérifiés avec python-chess : 1.e4 c5 2.Cf3 d6 3.d4 cxd4 4.Cxd4 Cf6 5.Cc3 e6 6.g4 (attaque Keres).
# NE PAS PUBLIER : essai à comparer avec 2026-12-07-defense-sicilienne.py.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "La sicilienne : les idées"   # aperçu fabriqué avec l'ancien titre « (1/3) », avant la décision sans numéro
CATEGORIE = "OUVERTURE"

P0 = initial()
E4 = play(P0, ("e2", "e4"))
C5 = play(E4, ("c7", "c5"))
L5 = [("g1", "f3"), ("d7", "d6"), ("d2", "d4"), ("c5", "d4"), ("f3", "d4"), ("g8", "f6"), ("b1", "c3")]
OUV = C5
for m in L5:
    OUV = play(OUV, m)
L6 = [("e7", "e6"), ("g2", "g4")]
KER = OUV
for m in L6:
    KER = play(KER, m)

# (code, texte, durée, position de départ, coups animés, cases dorées, cases rouges, flèches)
SC = [
    ("MQ", "Maître Moustache, Maître Moustache, à quoi sert vraiment la sicilienne ?", 5.0, P0, [("e2", "e4")], [], [], []),
    ("MT", "1...c5 ! Ce pion surveille d4 depuis le côté.", 4.0, E4, [("c7", "c5")], ["d4"], [], [("c5", "d4", BLEU_F)]),
    ("MN", "Voici la suite la plus jouée.", 5.0, C5, L5, [], [], []),
    ("MT", "L'idée : les Noirs ont échangé un pion de côté contre un pion du centre.", 5.0, OUV, [], ["d6", "e7"], [], []),
    ("MT", "Plan des Noirs : attaquer à l'aile dame, avec ...a6, ...b5 et la colonne c.", 5.5, OUV, [],
     ["a6", "b5"], [], [("a7", "a6", BLEU_F, "1"), ("b7", "b5", BLEU_F, "2"), ("c7", "c3", ORANGE)]),
    ("MN", "Plan des Blancs : ils ont plus d'espace, et attaquent à l'aile roi avec f4 ou g4.", 5.5, OUV, [],
     ["f4", "g4"], [], [("f2", "f4", BLEU_F, "1"), ("g2", "g4", BLEU_F, "2")]),
    ("MT", "Contre 5...e6, 6.g4 ! Ce pion chasse le cavalier f6, gardien du roi.", 5.5, OUV, L6,
     [], ["f6"], [("g4", "g5", ORANGE)]),
    ("MS", "Chacun attaque de son côté ? C'est une course !", 3.5, KER, [], [], [], []),
    ("MMH", "Retiens : les Blancs visent le roi, les Noirs l'aile dame !", 6.0, KER, [], [], [], []),
    ("MH", "La semaine prochaine, on découvre la variante Najdorf !", 3.5, KER, [], [], [], []),
    ("CTA", None, 3.5, KER, [], [], [], []),
]

MINIATURE = dict(position=OUV, fleches=[("b7", "b5", BLEU_F), ("g2", "g4", BLEU_F)], dorees=["b5", "g4"],
                 accroche="Qui attaque où ?", expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
