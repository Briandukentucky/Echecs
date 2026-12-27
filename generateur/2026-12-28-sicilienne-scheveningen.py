# Vidéo du 28/12/2026 : « La sicilienne : la Scheveningen » (OUVERTURE, variante de la semaine), moteur v2.
# 1.e4 c5 2.Cf3 d6 3.d4 cxd4 4.Cxd4 Cf6 5.Cc3 e6 6.g4 h6 7.h4 Cc6 8.Tg1 (puis ...d5).
# Sources : Wikipédia en (Sicilian Defence, Scheveningen Variation) : petit centre d6-e6 qui contrôle d5 et e5,
# ruptures ...d5 ou ...e5 ; attaque Keres 6.g4, la plus dangereuse, 7.h4 la plus forte, réponse habituelle 6...h6 ;
# nom du tournoi de Scheveningen 1923. chess.com (Scheveningen Variation) : petit centre, 6.g4 attaque Keres.
# Stockfish 19 (prof. 22) : après 5...e6 : 6.g4 +0,65, 6.f4 +0,45 ; après 6.g4 : 6...h6 meilleur (+0,74) ;
# après 7.h4 : 7...Cc6 +0,59 (meilleur +0,57) ; après 8.Tg1 : ...d5 coup principal.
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

TITRE = "La sicilienne : la Scheveningen"
CATEGORIE = "OUVERTURE"

P0 = initial()
BASE = [("e2", "e4"), ("c7", "c5"), ("g1", "f3"), ("d7", "d6"), ("d2", "d4"), ("c5", "d4"),
        ("f3", "d4"), ("g8", "f6"), ("b1", "c3")]
P4 = suite(P0, BASE)
P5 = play(P4, ("e7", "e6"))
G4 = play(P5, ("g2", "g4"))
H4 = suite(G4, [("h7", "h6"), ("h2", "h4")])
TG1 = suite(H4, [("b8", "c6"), ("h1", "g1")])

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment marche la sicilienne Scheveningen ?", 5.0, P0, [], [], [], []),
    ("MN", "Voici la suite de base.", 4.5, P0, BASE, [], [], []),
    ("MT", "Puis 5...e6 : deux pions en d6 et e6, un petit centre.", 5.0, P4, [("e7", "e6")], ["d6", "e6"], [], []),
    ("MT", "Ce petit centre est solide : il surveille les cases d5 et e5.", 4.5, P5, [], ["d5", "e5"], [],
     [("e6", "d5", BLEU_F), ("d6", "e5", BLEU_F)]),
    ("MT", "Plan des Blancs : foncer à l'aile roi avec les pions g et f.", 4.5, P5, [], ["g5", "f5"], [],
     [("g2", "g4", BLEU_F, "1"), ("f2", "f4", BLEU_F, "2")]),
    ("MN", "Le plus dangereux : 6.g4, l'attaque Keres. Le pion veut chasser le cavalier f6.", 5.5, P5, [("g2", "g4")], [], ["f6"],
     [("g4", "g5", ORANGE), ("f2", "f4", pale(BLEU_F), "2")]),
    ("MN", "Les Noirs freinent avec 6...h6, et les Blancs insistent avec 7.h4.", 5.0, G4, [("h7", "h6"), ("h2", "h4")], [], [], []),
    ("MT", "Plan des Noirs : répondre au centre. Le cavalier va en c6, puis le pion frappe en d5.", 6.0, H4,
     [("b8", "c6"), ("h1", "g1")], ["d5"], [], [("d6", "d5", BLEU_F, "1")]),
    ("MMH", "Retiens : les Blancs attaquent le roi, les Noirs répondent au centre.", 5.0, TG1, [], ["d5"], [], []),
    ("CTA", None, 3.5, TG1, [], [], [], []),
]

MINIATURE = dict(position=G4, fleches=[("g4", "g5", ORANGE)], dorees=["d6", "e6"], rouges=["f6"],
                 accroche="Deux petits pions très solides", expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
