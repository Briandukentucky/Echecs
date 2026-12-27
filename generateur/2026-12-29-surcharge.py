# Vidéo du 29/12/2026 : « La surcharge » (PRINCIPE), moteur v2. Exemple construit (pas une partie réelle).
# FEN 3r2k1/p4ppp/8/7q/3b4/8/PPBQ1PPP/4R1K1 w : la tour d8 défend le fou d4 ET la case e8 (Te8#).
# Stockfish 19 (prof. 22) : 1.Dxd4 ! +7,78, 2e coup 1.Fb3 +0,24. Après 1.Dxd4 Txd4?? 2.Te8# (python-chess : mat).
# Sources : chess.com fr (surcharge : pièce qui a trop de tâches défensives à assumer seule) ;
# coddy.tech fr (pièce surchargée : deux fonctions défensives à la fois) ; Wikipédia en (Chess tactic, overloading).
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

TITRE = "La surcharge"
CATEGORIE = "PRINCIPE"

P0 = depuis_fen("3r2k1/p4ppp/8/7q/3b4/8/PPBQ1PPP/4R1K1")
P1 = play(P0, ("d2", "d4"))
P2 = play(P1, ("d8", "d4"))
MAT = play(P2, ("e1", "e8"))

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment une pièce peut-elle avoir trop de travail ?", 5.0, P0, [], [], [], []),
    ("MT", "Regarde la tour noire en d8. D'abord, elle protège le fou d4.", 4.5, P0, [], ["d4"], [], [("d8", "d4", ORANGE)]),
    ("MT", "Ensuite, elle garde sa dernière rangée contre Te8 mat.", 4.5, P0, [], ["e8"], [],
     [("d8", "e8", ORANGE), ("e1", "e8", RED)]),
    ("MS", "Deux travaux pour une seule tour ?", 3.0, P0, [], [], [], []),
    ("MN", "Oui : elle est surchargée. Alors 1.Dxd4 ! La dame blanche prend le fou.", 5.0, P0, [("d2", "d4")], [], [], []),
    ("MS", "Facile, la tour reprend la dame !", 3.0, P1, [("d8", "d4")], [], [], []),
    ("MT", "Erreur ! 2.Te8, échec et mat. La tour noire est partie.", 4.5, P2, [("e1", "e8")], [], ["g8"], [("e8", "g8", RED)]),
    ("MN", "Et si la tour ne reprend pas, les Noirs ont perdu leur fou.", 4.5, P1, [], [], [], []),
    ("MMH", "Retiens : une pièce qui défend deux choses à la fois ne peut pas faire les deux en même temps.", 5.0, P1, [], [], [], []),
    ("CTA", None, 3.5, P1, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[("d8", "d4", ORANGE), ("d8", "e8", ORANGE)], dorees=["d4", "e8"],
                 accroche="Une tour, deux missions", expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
