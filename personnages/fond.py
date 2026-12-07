# Fond des vidéos : dégradé net dont la teinte dépend de la catégorie,
# avec des bulles floues qui dérivent lentement vers le haut.
# fond(categorie, t) -> image RGB 1080 x 1920 au temps t (secondes).
import math, random
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920

# (couleur du haut, couleur du bas) : jamais de marron ni de beige, pour que l'échiquier ressorte
PALETTES = {
    "OUVERTURE":      ((116, 190, 250), (250, 214, 172)),   # bleu ciel -> pêche (teinte historique)
    "PRINCIPE":       ((92, 200, 160), (232, 244, 196)),    # vert menthe -> vert pâle
    "PARTIE CÉLÈBRE": ((156, 136, 236), (248, 206, 222)),   # violet -> rose pâle
    "COUP DE GÉNIE":  ((246, 118, 112), (255, 222, 212)),   # corail -> rose pâle (l'or manquait de contraste)
    "DÉFI":           ((26, 32, 86), (112, 98, 206)),       # bleu nuit -> indigo (ambiance énigme, choix de Brian 07/12/2026)
}

_cache = {}


def _degrade(cat):
    if cat not in _cache:
        top, bot = PALETTES[cat]
        img = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(img)
        for y in range(H):
            u = y / (H - 1)
            u = u * u * (3 - 2 * u)                  # transition douce
            d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * u) for a, b in zip(top, bot)))
        _cache[cat] = img
    return _cache[cat]


# bulles : position, rayon, vitesse et opacité fixes (même tirage à chaque vidéo)
_rng = random.Random(42)
BULLES = [dict(x=_rng.uniform(0, W), y=_rng.uniform(0, H), r=_rng.uniform(10, 46),
               v=_rng.uniform(8, 22), ph=_rng.uniform(0, 6.28), a=_rng.randint(40, 85)) for _ in range(26)]


def _sprite(b):
    """Bulle floue préparée une seule fois (rapide : pas de flou à chaque image)."""
    if "spr" not in b:
        r, m = int(b["r"]), 8
        spr = Image.new("RGBA", (2 * (r + m), 2 * (r + m)), (0, 0, 0, 0))
        ImageDraw.Draw(spr).ellipse([m, m, m + 2 * r, m + 2 * r], fill=(255, 255, 255, b["a"]))
        b["spr"] = spr.filter(ImageFilter.GaussianBlur(3))
    return b["spr"]


def fond(categorie="OUVERTURE", t=0.0):
    img = _degrade(categorie).copy()
    for b in BULLES:
        y = (b["y"] - b["v"] * t) % (H + 120) - 60            # montée lente, puis retour en bas
        x = b["x"] + 14 * math.sin(t * 0.35 + b["ph"])        # léger balancement
        spr = _sprite(b)
        img.paste(spr, (int(x - spr.width / 2), int(y - spr.height / 2)), spr)
    return img


if __name__ == "__main__":
    import os
    import minouche as N, moustache as M
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = Image.open(os.path.join(here, "..", "charte", "tpl_0.5.png")).convert("RGB")
    planche = Image.new("RGB", (len(PALETTES) * 550 - 20, 960), (255, 255, 255))
    pm = N.render("neutre", t=0.0)
    po = M.render("neutre", t=0.0)
    for i, cat in enumerate(PALETTES):
        img = fond(cat, 3.0)
        img.paste(tpl.crop((142, 284, 938, 1084)), (142, 284))       # échiquier
        img.paste(tpl.crop((70, 160, 1010, 262)), (70, 160))         # cadre du titre
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((60, 1120, 1020, 1330), radius=36, fill=(255, 255, 255), outline=(22, 20, 22), width=7)
        hm = int(560 * 0.82)                                         # Minouche plus petite que Moustache
        a = pm.resize((int(750 * hm / 840), hm), Image.LANCZOS)
        img.paste(a, (60, 1880 - hm), a)
        b = po.resize((500, 560), Image.LANCZOS)
        img.paste(b, (560, 1880 - 560), b)
        planche.paste(img.resize((540, 960), Image.LANCZOS), (i * 550, 0))
    os.makedirs(os.path.join(here, "apercus"), exist_ok=True)
    planche.save(os.path.join(here, "apercus", "fonds_categories.png"))
    print("ok")
