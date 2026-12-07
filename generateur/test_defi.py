# Vidéo d'essai de la catégorie DÉFI : « Le mat du couloir ».
# Position vérifiée avec python-chess (07/12/2026) : FEN 6k1/5ppp/8/8/8/8/3q1PPP/4R1K1 w,
# une seule solution, 1.Te8#.
# Usage : python test_defi.py <dossier_images> [video.mp4 chemin_ffmpeg]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN  # noqa: E402

TITRE = "Trouve le mat en 1 coup"
CATEGORIE = "DÉFI"

P0 = {"g1": "wK", "e1": "wR", "f2": "wP", "g2": "wP", "h2": "wP",
      "g8": "bK", "f7": "bP", "g7": "bP", "h7": "bP", "d2": "bQ"}
MAT = play(P0, ("e1", "e8"))

# (code, texte, durée, position de départ, coups animés, cases dorées, cases rouges, flèches)
SC = [
    ("MQ", "Aïe, la dame noire attaque ma tour ! Les Blancs jouent. Trouveras-tu le coup gagnant ?", 5.0, P0, [], [], [], [("d2", "e1", RED)]),
    ("DEFI", None, 3.0, P0, [], [], [], []),
    ("MT", "Tour en e8 ! Échec et mat.", 4.0, P0, [("e1", "e8")], ["e8"], ["g8"], [("e8", "g8", GREEN)]),
    ("MS", "Mat ?! Mais le roi est bien entouré de pions !", 4.0, MAT, [], [], ["g8"], []),
    ("MT", "Justement : ses propres pions lui bloquent la fuite. C'est le mat du couloir.", 5.0, MAT, [], [], ["f7", "g7", "h7"], []),
    ("MMH", "Retiens : donne une case de fuite à ton roi, par exemple avec h3.", 5.0, MAT, [], [], [], []),
    ("MH", "Tu l'avais trouvé ? Dis-le en commentaire !", 4.0, MAT, [], [], [], []),
    ("CTA", None, 3.5, MAT, [], [], [], []),
]

MINIATURE = dict(position=P0, fleches=[], rouges=["g8"], accroche="Mat en 1 coup. Trouve-le !")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
