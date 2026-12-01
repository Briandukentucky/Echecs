# Modèle de vidéo v2 : « Le coup du berger », refait avec le moteur v2.
# Pour une nouvelle vidéo : copier ce fichier, changer TITRE, CATEGORIE et la liste SC.
# Usage : python modele_v2.py <dossier_images> [video.mp4 chemin_ffmpeg]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import produire, initial, play, RED, GREEN  # noqa: E402

TITRE = "Le coup du berger"
CATEGORIE = "OUVERTURE"

P0 = initial()
A1 = [("e2", "e4"), ("e7", "e5"), ("f1", "c4"), ("b8", "c6")]
after2 = P0
for m in A1:
    after2 = play(after2, m)
after3 = play(after2, ("d1", "h5"))
mat_pre = play(after3, ("g8", "f6"))
mat = play(mat_pre, ("h5", "f7"))
g6 = play(after3, ("g7", "g6"))
qf3 = play(g6, ("h5", "f3"))
final = play(qf3, ("g8", "f6"))

# (code, texte, durée, position de départ, coups animés, cases dorées, cases rouges, flèches)
SC = [
    ("MQ", "Maître Moustache, Maître Moustache, comment éviter le coup du berger ?", 5.0, P0, [], [], [], []),
    ("MT", "Le coup du berger, c'est un mat très rapide qui vise la case f7. Regarde !", 5.0, P0, [], [], ["f7"], []),
    ("MN", "1.e4 e5 2.Fc4 Cc6", 4.5, P0, A1, [], [], []),
    ("MT", "3.Dh5 : la dame et le fou visent tous les deux f7.", 5.0, after2, [("d1", "h5")], [], ["f7"], [("h5", "f7", RED), ("c4", "f7", RED)]),
    ("MS", "J'attaque la dame avec 3...Cf6 !", 4.0, after3, [("g8", "f6")], [], [], [("f6", "h5", GREEN)]),
    ("MT", "Erreur ! 4.Dxf7 échec et mat. Le fou c4 protège la dame.", 5.5, mat_pre, [("h5", "f7")], [], ["e8"], [("c4", "f7", RED)]),
    ("MS", "Mat en 4 coups ?! Comment je l'évite ?", 4.0, mat, [], [], ["e8"], []),
    ("MN", "On recommence. Après 3.Dh5, joue 3...g6 : le pion bloque la dame et l'attaque !", 6.0, after3, [("g7", "g6")], [], [], [("g6", "h5", GREEN)]),
    ("MT", "La dame recule en f3… et vise encore f7.", 4.5, g6, [("h5", "f3")], [], ["f7"], [("f3", "f7", RED)]),
    ("MN", "4...Cf6 ! Le cavalier bloque la dame et se développe.", 5.0, qf3, [("g8", "f6")], ["f6"], [], []),
    ("MH", "Plus de mat ! Et mes pièces sortent !", 4.0, final, [], [], [], []),
    ("MMH", "Retiens : au début, f7 n'est défendu que par le roi. Surveille-le ! Et une dame sortie trop tôt se fait souvent chasser.", 6.0, final, [], [], [], []),
    ("CTA", None, 3.5, final, [], [], [], []),
]

# Miniature : position clé de la vidéo + accroche (ajouter partie="1/3" pour une série)
MINIATURE = dict(position=mat, fleches=[("c4", "f7", RED)], rouges=["e8"], accroche="Mat en 4 coups !")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "frames"
    mp4 = sys.argv[2] if len(sys.argv) > 2 else None
    ff = sys.argv[3] if len(sys.argv) > 3 else None
    produire(TITRE, CATEGORIE, SC, out, mp4, ff, miniature=MINIATURE)
