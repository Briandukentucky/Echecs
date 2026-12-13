# Vidéo du 19/12/2026 : « Trouve le mat en 2 » (DÉFI), moteur v2. Thème : mat à l'étouffée (sacrifice de dame).
# Exercice construit (pas une partie réelle) : FEN r4r1k/pp4pp/7N/8/2Q5/8/PP2qPPP/6K1 w.
# Stockfish 19 (prof. 26, multipv 5) : 1.Dg8+ !! mat en 2 (Txg8 forcé, Cf7#) ; 2e coup 1.Dxe2 +1,69 (pas de mat) ;
# 1.Cf7+ ? Txf7 -0,07 ; coups passifs (1.h3, 1.Cg4) : mat pour les Noirs.
# Source : Wikipédia en (Smothered mate) : mat donné par un cavalier, roi entouré de ses propres pièces.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, ORANGE, pale  # noqa: E402,F401

TITRE = "Trouve le mat en 2"
CATEGORIE = "DÉFI"

def suite(pos, coups):
    for m in coups:
        pos = play(pos, m)
    return pos

P0 = {"g1": "wK", "c4": "wQ", "h6": "wN", "a2": "wP", "b2": "wP", "f2": "wP", "g2": "wP", "h2": "wP",
      "h8": "bK", "a8": "bR", "f8": "bR", "e2": "bQ", "a7": "bP", "b7": "bP", "g7": "bP", "h7": "bP"}
O1, O2 = ("h6", "f7", BLEU_F, "1"), ("c4", "e2", BLEU_F, "2")
F1 = [("h6", "f7"), ("f8", "f7")]
SOL = [("c4", "g8"), ("f8", "g8")]
P2 = suite(P0, SOL)
MAT = play(P2, ("h6", "f7"))

SC = [
    ("MQ", "Les Blancs jouent. La dame noire attaque ma dame ! Trouveras-tu le mat en 2 ?", 5.0, P0, [], [], [], [("e2", "c4", RED)]),
    ("DEFI", None, 3.0, P0, [], [], [], []),
    ("MT", "1.Dg8+ !! La dame se sacrifie sur g8.", 4.0, P0, [("c4", "g8")], [], [], [("c4", "g8", GREEN)]),
    ("MN", "Le roi ne peut pas la prendre : le cavalier garde g8. La tour doit prendre.", 5.0, play(P0, ("c4", "g8")), [("f8", "g8")], ["g8"], [], []),
    ("MT", "2.Cf7 mat ! Le roi est étouffé par ses propres pièces.", 4.5, P2, [("h6", "f7")], [], ["h8"], [("f7", "h8", GREEN)]),
    ("MS", "Pourquoi pas tout de suite 1.Cf7+ ? C'est échec !", 3.5, P0, [], [], [], [O1, O2]),
    ("MN", "Après 1.Cf7+, la tour prend le cavalier. Plus d'attaque !", 4.0, P0, F1, [], ["f7"], [("c4", "e2", pale(BLEU_F), "2")]),
    ("MT", "Et 1.Dxe2 gagne la dame, mais ce n'est pas mat !", 5.5, P0, [], [], [],
     [("h6", "f7", pale(BLEU_F), "1"), ("c4", "e2", BLEU_F, "2")]),
    ("MMH", "Retiens : roi dans le coin, cavalier tout près : pense au mat à l'étouffée !", 5.0, MAT, [], [], [], []),
    ("MH", "Tu l'avais trouvé ? Dis-le en commentaire !", 3.5, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[], rouges=["h8"], accroche="Les Blancs jouent et matent",
                 expr_min="question", expr_mou="neutre")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
