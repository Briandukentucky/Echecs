# Vidéo du 08/12/2026 : « La partie du siècle » (PARTIE CÉLÈBRE), moteur v2.
# D. Byrne - R. Fischer, Rosenwald Memorial, New York, 17/10/1956, 0-1 au 41e coup.
# Moments clés vérifiés (python-chess + Stockfish 19) : 17...Fe6 !! seul coup gagnant (-3,48 contre +1,05),
# moulinet 18.Fxb6 Fxc4+ 19.Rg1 Ce2+ 20.Rf1 Cxd4+ 21.Rg1 Ce2+ 22.Rf1 Cc3+ 23.Rg1 axb6, mat final 41...Tc2#.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "La partie du siècle"
CATEGORIE = "PARTIE CÉLÈBRE"


def depuis_fen(fen):
    b, rangs = {}, fen.split()[0].split("/")
    for i, r in enumerate(rangs):
        col = 0
        for ch in r:
            if ch.isdigit():
                col += int(ch)
            else:
                b["abcdefgh"[col] + str(8 - i)] = ("w" if ch.isupper() else "b") + ch.upper()
                col += 1
    return b


K17 = depuis_fen("r3r1k1/pp3pbp/1qp3p1/2B5/2BP2b1/Q1n2N2/P4PPP/3R1K1R b - - 3 17")
FE6 = play(K17, ("g4", "e6"))
B18 = play(FE6, ("c5", "b6"))
X18 = play(B18, ("e6", "c4"))
MOULIN = [("f1", "g1"), ("c3", "e2"), ("g1", "f1"), ("e2", "d4"), ("f1", "g1"), ("d4", "e2"), ("g1", "f1"), ("e2", "c3"), ("f1", "g1")]
M23 = X18
for m in MOULIN:
    M23 = play(M23, m)
AXB6 = play(M23, ("a7", "b6"))
FIN = depuis_fen("1Q6/5pk1/2p3p1/1p2N2p/1b5P/1bn5/2r3P1/2K5 w - - 16 42")

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment un enfant de 13 ans peut-il battre un maître ?", 5.0, K17, [], [], [], []),
    ("MT", "New York, 1956 : Byrne contre Fischer, qui a 13 ans.", 4.5, K17, [], [], [], []),
    ("MN", "On l'appelle « la partie du siècle ». Au 17e coup, la dame noire est toujours attaquée.", 5.0, K17, [], [], ["b6"], [("c5", "b6", RED)]),
    ("MS", "Il faut la sauver, vite !", 3.0, K17, [], [], ["b6"], [("c5", "b6", RED)]),
    ("MT", "Fischer joue 17...Fe6 !! Il abandonne sa dame !", 4.5, K17, [("g4", "e6")], [], [], [("e6", "c4", BLEU_F)]),
    ("MN", "18.Fxb6 : Byrne prend la dame. 18...Fxc4+ : échec !", 5.0, FE6, [("c5", "b6"), ("e6", "c4")], [], ["f1"], []),
    ("MT", "Puis le cavalier et le fou font tourner le roi blanc : c'est le moulinet !", 5.5, X18, MOULIN, [], [], []),
    ("MN", "23...axb6 : Fischer a pris un fou, un pion, un autre fou… et bientôt une tour.", 6.0, M23, [("a7", "b6")], ["b6"], [], []),
    ("MT", "Fischer gagne au 41e coup, par un mat.", 4.0, FIN, [], [], ["c1"], []),
    ("MMH", "Retiens : parfois, donner sa dame rapporte bien plus !", 4.5, FIN, [], [], ["c1"], []),
    ("CTA", None, 3.5, FIN, [], [], [], []),
]

MINIATURE = dict(position=FE6, fleches=[("c5", "b6", RED), ("e6", "c4", BLEU_F)], rouges=["b6"], accroche="Il a 13 ans !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
