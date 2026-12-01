# Miniature (image de couverture) des vidéos echec.et.kat.
#
# miniature(titre, categorie, position, sortie, ...) -> chemin de l'image PNG 1080 x 1920
#
# Règles de mise en page :
#   - tout l'essentiel tient dans la zone centrale 3:4 (y de 240 à 1680) : la grille du profil TikTok
#     rogne le haut et le bas de l'image ;
#   - titre en très gros, lisible même en petite vignette ;
#   - la position clé de la vidéo sur l'échiquier, avec ses flèches ;
#   - les deux personnages, expressifs ;
#   - numéro de partie (« 1/3 ») si la vidéo fait partie d'une série.
import os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moteur as MO          # noqa: E402
from moteur import M, N, F, W, H, OL, ROSE, police, echiquier, CADRE   # noqa: E402

JAUNE = (250, 230, 90)


def _texte_contour(d, xy, texte, f, fill, contour=10):
    d.text(xy, texte, font=f, fill=fill, anchor="mm", stroke_width=contour, stroke_fill=OL)


def _titre_en_lignes(d, titre, largeur):
    """Titre sur 1 ou 2 lignes, en plus gros possible."""
    for taille in range(150, 60, -4):
        f = police(taille)
        if d.textlength(titre, font=f) <= largeur:
            return f, [titre], taille
        mots = titre.split()
        for i in range(1, len(mots)):
            l1, l2 = " ".join(mots[:i]), " ".join(mots[i:])
            if max(d.textlength(l1, font=f), d.textlength(l2, font=f)) <= largeur:
                return f, [l1, l2], taille
    return police(60), [titre], 60


def miniature(titre, categorie, position, sortie, fleches=(), rouges=(), dorees=(),
              accroche=None, partie=None, expr_min="surprise", expr_mou="explique"):
    assert categorie in MO.CATEGORIES, f"catégorie inconnue : {categorie}"
    img = F.fond(categorie, 0.0).convert("RGB")
    d = ImageDraw.Draw(img)

    # catégorie
    fl = police(42)
    lw = d.textlength(categorie, font=fl) + 60
    d.rounded_rectangle((540 - lw / 2, 262, 540 + lw / 2, 326), radius=30, fill=ROSE, outline=OL, width=5)
    d.text((540, 294), categorie, font=fl, fill=(255, 255, 255), anchor="mm")

    # titre
    f, lignes, taille = _titre_en_lignes(d, titre, 960)
    lh = taille * 1.08
    y = 350 + lh / 2
    for l in lignes:
        _texte_contour(d, (540, y), l, f, (255, 255, 255), contour=max(8, taille // 12))
        y += lh
    haut_echiquier = int(y - lh / 2 + 30)

    # accroche, juste sous le titre
    if accroche:
        fa = police(84)
        while d.textlength(accroche, font=fa) > 980 and fa.size > 50:
            fa = police(fa.size - 4)
        _texte_contour(d, (540, haut_echiquier + 40), accroche, fa, JAUNE, contour=9)
        haut_echiquier += 100

    # numéro de partie
    if partie:
        cx, cy, r = 965, 294, 70
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=JAUNE, outline=OL, width=6)
        d.text((cx, cy), partie, font=police(52), fill=OL, anchor="mm")

    # échiquier avec la position clé, réduit
    tmp = Image.new("RGB", (W, H))
    echiquier(tmp, position, hl=list(dorees), red=list(rouges), arrows=list(fleches))
    cote = 580
    plateau = tmp.crop(CADRE).resize((cote, cote), Image.LANCZOS)
    img.paste(plateau, ((W - cote) // 2, haut_echiquier))

    # personnages sous l'échiquier : les visages restent dans la zone 3:4, les pieds peuvent en sortir
    pm = N.render(expr_min, t=0.4, taille=400)
    po = M.render(expr_mou, t=0.4, taille=500, bouche=0.6 if expr_mou == "explique" else 0.0)
    pied = 1870
    img.paste(pm, (30, pied - pm.height), pm)
    img.paste(po, (W - po.width - 10, pied - po.height), po)

    os.makedirs(os.path.dirname(os.path.abspath(sortie)), exist_ok=True)
    img.save(sortie)
    return sortie


if __name__ == "__main__":
    import modele_v2 as V
    from moteur import RED
    ici = os.path.dirname(os.path.abspath(__file__))
    ap = os.path.join(os.path.dirname(ici), "personnages", "apercus")
    print(miniature(V.TITRE, V.CATEGORIE, V.mat, os.path.join(ap, "miniature_berger.png"),
                    fleches=[("c4", "f7", RED)], rouges=["e8"], accroche="Mat en 4 coups !"))
    print(miniature("Partie italienne", "OUVERTURE", V.after2, os.path.join(ap, "miniature_serie.png"),
                    accroche="Le piège à connaître", partie="1/3", expr_min="question", expr_mou="content"))
