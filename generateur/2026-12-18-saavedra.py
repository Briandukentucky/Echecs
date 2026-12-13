# Vidéo du 18/12/2026 : « Le coup de génie de Saavedra » (COUP DE GÉNIE), moteur v2.
# Position de Saavedra (forme moderne, Lasker 1902) : FEN 8/8/1KP5/3r4/8/8/8/k7 w. 1.c7 Td6+ 2.Rb5 Td5+ 3.Rb4 Td4+ 4.Rb3 Td3+
# 5.Rc2 Td4 6.c8=T !! Ta4 7.Rb3 (menace Tc1# et attaque la tour). 6.c8=D ? Tc4+ 7.Dxc4 pat.
# Stockfish 19 (prof. 30) : départ +6,19 (1.c7 seul gagnant) ; après 5...Td4, 6.c8=T mat en 7. Pat confirmé par python-chess.
# Sources : Wikipédia en (Saavedra position) : Barbier, Glasgow Weekly Citizen, 1895 ; Saavedra trouve 6.c8=T.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Le coup de génie de Saavedra"
CATEGORIE = "COUP DE GÉNIE"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = {"b6": "wK", "c6": "wP", "d5": "bR", "a1": "bK"}
C7 = [("c6", "c7"), ("d5", "d6")]
P1 = suite(P0, C7)
MARCHE = [("b6", "b5"), ("d6", "d5"), ("b5", "b4"), ("d5", "d4"), ("b4", "b3"), ("d4", "d3"), ("b3", "c2"), ("d3", "d4")]
P5 = suite(P1, MARCHE)
DAME = dict(P5); del DAME["c7"]; DAME["c8"] = "wQ"
PAT = suite(DAME, [("d4", "c4"), ("c8", "c4")])
TOUR = dict(P5); del TOUR["c7"]; TOUR["c8"] = "wR"
FIN = suite(TOUR, [("d4", "a4"), ("c2", "b3")])

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment une tour peut-elle valoir mieux qu'une dame ?", 5.0, P0, [], [], [], []),
    ("MT", "Une étude célèbre de 1895 : les Blancs jouent et gagnent.", 4.5, P0, [], ["c8"], [], [("c6", "c8", ORANGE)]),
    ("MN", "Le pion avance ! La tour noire donne échec.", 3.5, P0, C7, [], ["b6"], []),
    ("MN", "Le roi blanc avance, échec après échec, jusqu'à se mettre à l'abri.", 5.0, P1, MARCHE, [], [], []),
    ("MS", "Plus d'échec ! Je fais une dame !", 3.5, P5, [("c7", "c8")], [], [], []),
    ("MT", "Piège ! Tc4+ : si la dame prend, le roi noir ne peut plus bouger. Pat, c'est nulle !", 6.0, DAME,
     [("d4", "c4"), ("c8", "c4")], [], ["a1"], []),
    ("MT", "Saavedra choisit une tour !! Avec elle, plus de pat possible.", 5.0, TOUR, [], ["c8"], [], []),
    ("MN", "Si Ta4, le roi va en b3 : il attaque la tour, et Tc1 menace mat !", 5.0, TOUR, [("d4", "a4"), ("c2", "b3")], [], ["a4"],
     [("b3", "a4", RED), ("c8", "c1", RED)]),
    ("MH", "Les Noirs sont perdus !", 3.5, FIN, [], [], [], []),
    ("MMH", "Retiens : avant de faire une dame, vérifie que tu ne donnes pas pat !", 5.0, FIN, [], [], [], []),
    ("CTA", None, 3.5, FIN, [], [], [], []),
]

MINIATURE = dict(position=P5, fleches=[("c7", "c8", BLEU_F)], dorees=["c8"], accroche="Dame ou tour ?",
                 expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
