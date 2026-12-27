# Vidéo du 31/12/2026 : « Rubinstein : deux tours offertes » (COUP DE GÉNIE), moteur v2.
# Rotlewi - Rubinstein, Lodz, 26/12/1907. Après 22.g3 : 22...Txc3 !! 23.gxh4 Td2 !! 24.Dxd2 Fxe4+ 25.Dg2 Th3 !!,
# menace ...Txh2#, les Blancs abandonnent (0-1).
# Sources : Wikipédia en (Rotlewi versus Rubinstein : coups, date, 22...Txc3 supprime le cavalier qui défend e4,
# 23...Td2 détourne la dame, abandon après 25...Th3) ; chess.com (Rubinstein's Immortal : mêmes coups, Lodz 1907) ;
# chessgames.com (partie n° 1479811, résultat de recherche).
# Stockfish 19 (prof. 24) après 22.g3 : 22...Txc3 meilleur (-8,69) ; 22...De7 -6,02 (reculer la dame restait bon :
# on ne le présente pas comme une erreur) ; après 25...Th3 : mat en 3 pour les Noirs.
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

TITRE = "Rubinstein : deux tours offertes"
CATEGORIE = "COUP DE GÉNIE"

P22 = depuis_fen("2rr2k1/1b3ppp/pb2p3/1p2P3/1P2BPnq/P1N3P1/1B2Q2P/R4R1K")
P23 = play(P22, ("c8", "c3"))
P23b = play(P23, ("g3", "h4"))
P24 = play(P23b, ("d8", "d2"))
P24b = suite(P24, [("e2", "d2"), ("b7", "e4")])
FIN = suite(P24b, [("d2", "g2"), ("c3", "h3")])

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment gagner en laissant prendre sa dame ?", 5.0, P22, [], [], [], []),
    ("MT", "En 1907, Rubinstein a les Noirs. Le pion g3 attaque sa dame.", 4.5, P22, [], [], ["h4"], [("g3", "h4", RED)]),
    ("MS", "Il doit reculer sa dame, non ?", 3.0, P22, [], [], [], []),
    ("MT", "Il trouve encore mieux : 22...Txc3 !! La tour prend le cavalier qui défend e4.", 5.5, P22, [("c8", "c3")], ["e4"], [], []),
    ("MT", "Après 23.gxh4, encore une tour offerte : 23...Td2 !! Elle détourne la dame.", 5.5, P23, [("g3", "h4"), ("d8", "d2")], [], [],
     [("d2", "e2", RED)]),
    ("MN", "24.Dxd2, et 24...Fxe4 échec ! Le fou rejoint l'attaque.", 4.5, P24, [("e2", "d2"), ("b7", "e4")], [], [], [("e4", "h1", RED)]),
    ("MT", "25.Dg2, puis 25...Th3 ! Le mat en h2 ne se pare plus.", 5.0, P24b, [("d2", "g2"), ("c3", "h3")], [], ["h2"],
     [("h3", "h2", RED)]),
    ("MS", "Alors les Blancs abandonnent !", 3.0, FIN, [], [], [], []),
    ("MMH", "Retiens : un sacrifice qui enlève un défenseur peut valoir plus qu'une dame.", 5.0, FIN, [], [], [], []),
    ("CTA", None, 3.5, FIN, [], [], [], []),
]

MINIATURE = dict(position=P22, fleches=[("g3", "h4", RED)], rouges=["h4"],
                 accroche="Sa dame est attaquée…", expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
