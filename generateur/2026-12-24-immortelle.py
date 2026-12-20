# Vidéo du 24/12/2026 : « L'Immortelle : Anderssen 1851 » (PARTIE CÉLÈBRE), moteur v2.
# Anderssen - Kieseritzky, Londres 1851, partie amicale (jouée pendant le tournoi de Londres).
# 1.e4 e5 2.f4 exf4 3.Fc4 Dh4+ 4.Rf1 b5 5.Fxb5 Cf6 6.Cf3 Dh6 7.d3 Ch5 8.Ch4 Dg5 9.Cf5 c6 10.g4 Cf6 11.Tg1 cxb5
# 12.h4 Dg6 13.h5 Dg5 14.Df3 Cg8 15.Fxf4 Df6 16.Cc3 Fc5 17.Cd5 Dxb2 18.Fd6 Fxg1 19.e5 Dxa1+ 20.Re2 Ca6
# 21.Cxg7+ Rd8 22.Df6+ Cxf6 23.Fe7#.
# Sources : Wikipédia en (Immortal Game) : coups, partie amicale, Kieseritzky aurait abandonné avant le mat (fin
# habituellement publiée) ; Hübner : 18.Fd6 n'était pas le meilleur, Steinitz proposait 18...Dxa1+ ;
# ChessBase (50 games you should know ; 175 years ago) : mêmes coups, Londres 1851.
# Stockfish 19 : 18.Fd6 0,00 (18...Dxa1+ tenait) ; après 18...Fxg1 ?, +4,53 ; 19.e5 +4,44 ; après 20.Re2 +4,73 ;
# après 20...Ca6, mat en 3 (21.Cxg7+ Rd8 22.Df6+ Cxf6 23.Fe7#).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "L'Immortelle : Anderssen, 1851"
CATEGORIE = "PARTIE CÉLÈBRE"

def depuis_fen(fen):
    pos, rangs = {}, fen.split()[0].split("/")
    for i, r in enumerate(rangs):
        c = 0
        for ch in r:
            if ch.isdigit():
                c += int(ch)
            else:
                pos["abcdefgh"[c] + str(8 - i)] = ("w" if ch.isupper() else "b") + ch.upper()
                c += 1
    return pos

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

# Position après 17...Dxb2 (vérifiée avec python-chess)
P17 = depuis_fen("rnb1k1nr/p2p1ppp/8/1pbN1N1P/4PBP1/3P1Q2/PqP5/R4KR1 w kq - 0 18")
P18 = play(P17, ("f4", "d6"))
P18b = play(P18, ("c5", "g1"))
P19 = play(P18b, ("e4", "e5"))
P19b = play(P19, ("b2", "a1"))
R20 = [("f1", "e2"), ("b8", "a6")]
P20 = suite(P19b, R20)
F21 = [("f5", "g7"), ("e8", "d8"), ("f3", "f6")]
P22 = suite(P20, F21)
FIN = [("g8", "f6"), ("d6", "e7")]
MAT = suite(P22, FIN)

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment gagner en donnant presque toutes ses pièces ?", 5.0, P17, [], [], [], []),
    ("MT", "Londres, 1851. Anderssen a les Blancs.", 5.5, P17, [], [], [], [("b2", "a1", RED)]),
    ("MT", "18.Fd6 : Anderssen laisse ses deux tours en prise !", 4.0, P17, [("f4", "d6")], [], ["a1", "g1"], []),
    ("MS", "18...Fxg1 : je prends une tour !", 3.0, P18, [("c5", "g1")], [], [], []),
    ("MN", "Erreur des Noirs ! 19.e5 coupe la dame de la case g7.", 4.0, P18b, [("e4", "e5")], ["g7"], [], []),
    ("MS", "Et je prends l'autre tour, avec échec !", 3.5, P19, [("b2", "a1")], [], [], []),
    ("MT", "20.Re2. Regarde : le roi noir est encerclé !", 5.0, P19b, R20, [], ["e8"], []),
    ("MN", "Le cavalier prend g7, puis la dame se sacrifie en f6 !", 4.5, P20, F21, [], [], []),
    ("MT", "Et 23.Fe7, échec et mat !", 3.5, P22, FIN, [], ["d8"], []),
    ("MN", "En réalité, Kieseritzky aurait abandonné avant ce mat.", 5.0, MAT, [], [], ["d8"], []),
    ("MMH", "Retiens : des pièces actives valent plus que des tours qui dorment !", 4.5, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=MAT, fleches=[], rouges=["d8"], accroche="Il donne tout… et mate !",
                 expr_min="surprise", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
