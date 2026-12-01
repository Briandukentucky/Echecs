# Minouche, dessinée en calques (version 2).
# Fidèle à la charte : chaton persan crème, pelage duveteux, fleur rose sur la tête,
# grands yeux orange, joues roses. Toujours placée à gauche.
#
# render() accepte :
#   expression : "neutre" | "question" | "surprise" | "ravie"
#   clignement : 0 -> 1 (yeux fermés)
#   bouche     : 0 -> 1 (ouverture quand elle parle)
#   souffle    : -1 -> 1 (respiration)
#   t          : temps en secondes (petits mouvements d'oreille et de fleur)
#   extras     : True pour afficher « ? », « ! » ou les étoiles selon l'expression
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 750, 840                 # même format que Maître Moustache
K = 6                           # dessin en coordonnées 500 x 560, suréchantillonné (x1,5 x4)
OL = (22, 20, 22)
CR = (250, 237, 214)            # crème
PK = (244, 176, 192)            # intérieur des oreilles
BL = (248, 184, 198)            # joues
FL = (238, 92, 160)             # fleur
YE = (250, 214, 40)
IR = (224, 128, 36)             # iris orange
IRD = (176, 86, 20)
WH = (255, 255, 255)
MO = (150, 30, 48)              # intérieur de la bouche
TG = (240, 120, 140)            # langue
LW = 5
CX = 210


def s(v):
    return v * K


def sw(v):
    return int(round(v * K))


def pts(seq):
    return [(x * K, y * K) for x, y in seq]


def mir(seq):
    return [(2 * CX - x, y) for x, y in seq]


def ell(d, cx, cy, rx, ry, fill, ol=OL, w=LW):
    d.ellipse([s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)],
              fill=fill, outline=ol if ol else None, width=sw(w) if ol else 0)


def poly(d, p, fill, ol=OL, w=LW):
    d.polygon(pts(p), fill=fill, outline=ol if ol else None, width=sw(w) if ol else 0)


def line(d, p, col, w):
    d.line(pts(p), fill=col, width=sw(w))
    r = w / 2
    for x, y in p:
        d.ellipse([s(x - r), s(y - r), s(x + r), s(y + r)], fill=col)


def arc(d, cx, cy, rx, ry, a0, a1, w=LW, col=OL):
    d.arc([s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)], a0, a1, fill=col, width=sw(w))


def duvet(cx, cy, rx, ry, n=18, amp=9, rot=0.0):
    """Contour duveteux : une suite de petites bosses rondes."""
    out = []
    steps = n * 14
    for i in range(steps):
        a = 2 * math.pi * i / steps + rot
        bump = amp * abs(math.sin(n * (a - rot) / 2))
        out.append((cx + (rx + bump) * math.cos(a), cy + (ry + bump) * math.sin(a)))
    return out


def boule_duvet(d, cx, cy, rx, ry, n, r):
    """Forme duveteuse propre : une couronne de disques (contour noir puis crème) + le centre."""
    centres = [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
    for x, y in centres:
        ell(d, x, y, r + LW, r + LW, OL, None)
    for x, y in centres:
        ell(d, x, y, r, r, CR, None)
    ell(d, cx, cy, rx, ry, CR, None)


def etoile(d, cx, cy, r, col, ol=OL, w=3):
    p = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        p.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    poly(d, p, col, ol, w)


# ---------------------------------------------------------------- calques

def cubic(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, e = (1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
    return out


def calque_queue(d, t):
    """Petite queue touffue de persan, côté gauche, qui ondule comme celle de Maître Moustache."""
    base = cubic((150, 468), (70, 500), (34, 446), (58, 380))
    pts_ = []
    n = len(base) - 1
    for i, (x, y) in enumerate(base):
        u = i / n
        if t is not None:
            amp = 16 * u ** 1.6
            ph = 2 * math.pi * (t * 0.6) - u * 2.4
            x, y = x + amp * math.sin(ph), y + 0.35 * amp * math.cos(ph)
        r = 15 + 11 * math.sin(math.pi * min(1.0, u * 1.15))     # plus touffue vers le bout
        r *= 1 + 0.22 * abs(math.sin(i * 1.3))                     # bosses de duvet
        pts_.append((x, y, r))
    for x, y, r in pts_:
        ell(d, x, y, r + LW, r + LW, OL, None)
    for x, y, r in pts_:
        ell(d, x, y, r, r, CR, None)
    # petites mèches pour l'effet touffu
    for x, y, r in pts_[n // 2::4]:
        arc(d, x - r * 0.2, y, r * 0.5, r * 0.4, 200, 300, w=2.5)


def calque_corps(d):
    boule_duvet(d, 212, 430, 112, 78, 16, 20)
    ell(d, 162, 488, 44, 26, CR)
    ell(d, 262, 488, 44, 26, CR)


def calque_oreilles(d, dy, t):
    tw = 0.0
    if t is not None:
        # petit frémissement de l'oreille gauche toutes les 4 s environ
        u = (t % 4.0) - 3.0
        if 0 <= u < 0.25:
            tw = math.sin(u / 0.25 * math.pi) * 8
    left = [(98, 150 + dy), (68 - tw, 44 + dy + tw * 0.4), (172, 96 + dy)]
    inner = [(104, 128 + dy), (80 - tw * 0.8, 70 + dy + tw * 0.3), (142, 100 + dy)]
    poly(d, left, CR)
    poly(d, inner, PK, None)
    poly(d, mir([(98, 150 + dy), (68, 44 + dy), (172, 96 + dy)]), CR)
    poly(d, mir([(104, 128 + dy), (80, 70 + dy), (142, 100 + dy)]), PK, None)


def calque_fleur(d, dy, t):
    bob = 0.0 if t is None else 1.5 * math.sin(2 * math.pi * t / 1.6)
    fx, fy = 300, 98 + dy + bob
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        ell(d, fx + 19 * math.cos(a), fy + 19 * math.sin(a), 17, 17, FL, w=4)
    for i in range(5):     # remplissage pour effacer les contours intérieurs des pétales
        a = -math.pi / 2 + i * 2 * math.pi / 5
        ell(d, fx + 19 * math.cos(a), fy + 19 * math.sin(a), 12, 12, FL, None)
    ell(d, fx, fy, 10, 10, YE, w=4)


def oeil(d, cx, cy, expression, clignement):
    if clignement >= 0.6:
        arc(d, cx, cy - 4, 34, 22, 20, 160, w=6)          # œil fermé, courbe douce
        return
    if expression == "surprise":
        ell(d, cx, cy, 46, 46, WH, w=5)
        ell(d, cx, cy, 11, 11, OL, None)
        return
    ell(d, cx, cy, 42, 42, IR, w=5)
    ell(d, cx, cy, 34, 34, None, IRD, 3)
    ell(d, cx, cy, 24, 24, OL, None)
    if expression == "ravie":
        etoile(d, cx - 4, cy - 6, 15, WH, None)
        ell(d, cx + 12, cy + 12, 4, 4, WH, None)
    else:
        ell(d, cx - 9, cy - 10, 9, 9, WH, None)
        ell(d, cx + 10, cy + 11, 4, 4, WH, None)


def calque_visage(d, expression, clignement, bouche, dy):
    # sourcils
    if expression == "question":
        line(d, [(128, 186 + dy), (172, 186 + dy)], OL, 6)
        arc(d, 268, 196 + dy, 26, 18, 200, 340, w=5)
    elif expression in ("surprise", "ravie"):
        arc(d, 150, 192 + dy, 26, 16, 200, 340, w=5)
        arc(d, 270, 192 + dy, 26, 16, 200, 340, w=5)
    # yeux
    oeil(d, 152, 240 + dy, expression, clignement)
    oeil(d, 268, 240 + dy, expression, clignement)
    # joues
    ell(d, 112, 300 + dy, 26, 12, BL, None)
    ell(d, 308, 300 + dy, 26, 12, BL, None)
    # moustaches de chat
    for f in (lambda p: p, mir):
        line(d, f([(150, 290 + dy), (60, 278 + dy)]), OL, 2.5)
        line(d, f([(150, 304 + dy), (64, 316 + dy)]), OL, 2.5)
    # nez
    poly(d, [(201, 278 + dy), (219, 278 + dy), (210, 288 + dy)], (240, 150, 170), w=2.5)
    # bouche
    by = 300 + dy
    if bouche > 0.05:
        ell(d, 210, by + 12, 18, 6 + 16 * bouche, MO, w=4)
        ell(d, 210, by + 16 + 11 * bouche, 10, 4 * bouche, TG, None)
    elif expression == "surprise":
        ell(d, 210, by + 14, 14, 20, MO, w=4)
    elif expression in ("question", "ravie"):
        w_ = 32 if expression == "ravie" else 25
        d.chord([s(210 - w_), s(by - 12), s(210 + w_), s(by + 34)], 0, 180, fill=MO, outline=OL, width=sw(4))
        ell(d, 210, by + 18, w_ * 0.45, 6, TG, None)
    else:
        arc(d, 199, by - 2, 11, 10, 20, 160, w=4)        # petite bouche en « w »
        arc(d, 221, by - 2, 11, 10, 20, 160, w=4)


def calque_extras(img, expression, t):
    d = ImageDraw.Draw(img)
    bob = 0.0 if t is None else 4 * math.sin(2 * math.pi * t / 1.2)
    if expression in ("question", "surprise"):
        ch, col = ("?", FL) if expression == "question" else ("!", YE)
        f = None
        for chemin in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"):
            try:
                f = ImageFont.truetype(chemin, sw(100)); break
            except OSError:
                pass
        d.text((s(404), s(128 + bob)), ch, font=f, fill=col, stroke_width=sw(5), stroke_fill=OL, anchor="mm")
    elif expression == "ravie":
        etoile(d, 30, 126 + bob, 26, YE)
        etoile(d, 406, 222 - bob, 24, YE)
        etoile(d, 40, 336 + bob, 18, YE)


def render(expression="neutre", clignement=0.0, bouche=0.0, souffle=0.0, t=None, extras=True, taille=None):
    img = Image.new("RGBA", (sw(500), sw(560)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    dy = -3 * souffle
    calque_queue(d, t)
    calque_corps(d)
    calque_oreilles(d, dy, t)
    boule_duvet(d, 210, 235 + dy, 146, 144, 24, 20)              # tête duveteuse
    calque_fleur(d, dy, t)
    calque_visage(d, expression, clignement, bouche, dy)
    if extras:
        calque_extras(img, expression, t)
    cible = (int(W * taille / H), taille) if taille else (W, H)
    return img.resize(cible, Image.BOX)


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    ap = os.path.join(here, "apercus")
    os.makedirs(ap, exist_ok=True)
    bg = (236, 224, 204)
    ch = os.path.join(here, "..", "charte")
    pairs = [("tpl_9.5.png", "neutre"), ("tpl_3.5.png", "question"),
             ("tpl_33.5.png", "surprise"), ("tpl_63.5.png", "ravie")]
    cw, chh = 500, 560
    sheet = Image.new("RGB", (cw * 4, chh * 2 + 20), (255, 255, 255))
    for i, (f, e) in enumerate(pairs):
        old = Image.open(os.path.join(ch, f)).convert("RGB").crop((140, 1400, 390, 1680)).resize((cw, chh), Image.LANCZOS)
        sheet.paste(old, (i * cw, 0))
        new = Image.new("RGB", (cw, chh), bg)
        im = render(e).resize((cw, chh), Image.LANCZOS)
        new.paste(im, (0, 0), im)
        sheet.paste(new, (i * cw, chh + 20))
    sheet.save(os.path.join(ap, "minouche_comparaison.png"))
    print("ok")
