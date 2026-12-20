# Vidéo du 25/12/2026 : « Le coup de Shirov : 47...Fh3 !! » (COUP DE GÉNIE), moteur v2.
# Topalov - Shirov, Linares 1998, position avant 47...Fh3 : 8/8/4kpp1/3p1b2/p6P/2B5/6P1/6K1 b.
# Sources : talkchess.com (« Shirov's Bh3 ») : FEN de la position ; ChessBase (Understanding before Moving 198) : diagramme
# (mêmes pièces : roi, fou et 4 pions noirs contre roi, fou et 2 pions blancs, fous de couleurs opposées, 2 pions de plus),
# coup classé 2e de la liste de Tim Krabbé ; chess.com (Brilliant Endgames, Shirov Style) : 47...Fh3, le fou sur la
# diagonale b1-h7 gêne le roi noir, victoire de Shirov.
# Stockfish 19 (prof. 30) : 47...Fh3 -6,52, seul coup gagnant (les autres -0,58/-0,59) ; après 48.gxh3, seul 48...Rf5
# gagne (-6,37, puis Re4, d4, Rd3), les autres 0,00 ; si les Blancs ne prennent pas (48.Rf2), -6,69 (Rf5, Fxg2).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Le coup de Shirov : 47...Fh3 !!"
CATEGORIE = "COUP DE GÉNIE"

P0 = {"g1": "wK", "c3": "wB", "h4": "wP", "g2": "wP",
      "e6": "bK", "f5": "bB", "f6": "bP", "g6": "bP", "d5": "bP", "a4": "bP"}
P1 = play(P0, ("f5", "h3"))
PRIS = [("g2", "h3"), ("e6", "f5")]
P2 = P1
for m in PRIS:
    P2 = play(P2, m)

SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment gagner en offrant son fou pour rien ?", 5.0, P0, [], [], [], []),
    ("MT", "Linares, 1998. Shirov, avec les Noirs, a deux pions de plus.", 5.0, P0, [], ["d5", "a4"], [], []),
    ("MN", "Mais les fous sont de couleurs opposées : ces finales finissent souvent nulles.", 4.5, P0, [], [], [], []),
    ("MS", "Mon roi veut passer par f5… mais mon propre fou bloque la case !", 4.0, P0, [], ["f5"], [], [("e6", "f5", ORANGE)]),
    ("MT", "47...Fh3 !! Le fou se sacrifie pour libérer la route du roi.", 4.5, P0, [("f5", "h3")], ["f5"], [], [("g2", "h3", ORANGE)]),
    ("MN", "Si le pion prend, le roi noir fonce : f5, puis e4.", 4.0, P1, PRIS, [], [], [("f5", "e4", BLEU_F)]),
    ("MT", "Les pions d et a avancent avec l'aide du roi. Le fou blanc ne peut pas tout arrêter !", 5.5, P2, [], [], [],
     [("d5", "d1", BLEU_F, "1"), ("a4", "a1", BLEU_F, "2")]),
    ("MS", "Et si les Blancs ne prennent pas le fou ?", 3.0, P1, [], [], [], []),
    ("MN", "Le roi va quand même en f5, et le fou prend g2. Les Noirs gagnent aussi !", 4.5, P1, [], [], [], [("h3", "g2", BLEU_F)]),
    ("MMH", "Retiens : si ta pièce bloque ton roi, un sacrifice peut ouvrir la route !", 5.0, P2, [], [], [], []),
    ("CTA", None, 3.5, P2, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[], dorees=["f5"], accroche="Le fou qui gênait son roi",
                 expr_min="question", expr_mou="explique")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
