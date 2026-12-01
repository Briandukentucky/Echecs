# Extrait test des nouvelles flèches : options numérotées, puis exploration des branches.
# Usage : python test_fleches.py <dossier_images> <video.mp4> <chemin_ffmpeg>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, play, RED, GREEN, BLEU_F, pale  # noqa: E402
import modele_v2 as B  # noqa: E402

pos = B.after3                                   # après 1.e4 e5 2.Fc4 Cc6 3.Dh5
O1, O2, O3 = ("g8", "f6", BLEU_F, "1"), ("g7", "g6", BLEU_F, "2"), ("d8", "e7", BLEU_F, "3")

SC = [
    ("MT", "Après 3.Dh5, les noirs ont trois idées.", 3.0, pos, [], [], ["f7"], [O1, O2, O3]),
    ("MS", "Idée 1 : 3...Cf6 ?", 2.5, pos, [("g8", "f6")], [], [], [("g7", "g6", pale(BLEU_F), "2"), ("d8", "e7", pale(BLEU_F), "3")]),
    ("MT", "Erreur ! 4.Dxf7 mat.", 3.0, play(pos, ("g8", "f6")), [], [], ["e8"],
     [("h5", "f7", RED), ("c4", "f7", RED)]),
    ("MN", "Idée 2 : 3...g6 ! Le pion chasse la dame.", 3.0, pos, [("g7", "g6")], [], [],
     [("g6", "h5", GREEN), ("g8", "f6", pale(BLEU_F), "1"), ("d8", "e7", pale(BLEU_F), "3")]),
]

if __name__ == "__main__":
    produire("Le coup du berger", "OUVERTURE", SC, sys.argv[1], sys.argv[2], sys.argv[3])
