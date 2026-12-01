# Maître Moustache, dessiné en calques (version 2).
# Fidèle à la charte : chat roux tigré, chapeau melon noir à ruban rouge,
# grande moustache blanche, nœud papillon rouge, yeux verts, queue à droite.
#
# render() accepte des réglages d'animation :
#   expression : "neutre" | "content"
#   clignement : 0 (yeux normaux) -> 1 (yeux fermés)
#   bouche     : 0 (fermée) -> 1 (grande ouverte, quand il parle)
#   souffle    : -1 -> 1 (respiration : la tête monte et descend légèrement)
#   queue      : -1 -> 1 (balancement de la queue)
import math
from PIL import Image, ImageDraw

W, H, SS = 750, 840, 4          # taille de travail, suréchantillonnage x4 pour des bords lisses
OL = (22, 20, 22)               # contour
OR = (226, 132, 58)             # pelage roux
ORD = (176, 90, 34)             # rayures
WH = (250, 250, 250)
PK = (242, 168, 182)            # intérieur des oreilles, nez
HAT = (42, 38, 40)
RED = (204, 32, 48)
GRN = (96, 182, 92)
LW = 7                          # épaisseur du contour
CX = 345                        # axe de symétrie


def s(v):
    return v * SS


def pts(seq):
    return [(x * SS, y * SS) for x, y in seq]


def mir(seq):
    return [(2 * CX - x, y) for x, y in seq]


def cubic(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                    a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def taper(p, w0, w1, wm=0.0):
    """Polygone autour d'une ligne centrale, épaisseur w0 -> w1 (+ wm au milieu)."""
    left, right = [], []
    n = len(p) - 1
    for i, (x, y) in enumerate(p):
        t = i / n
        a, b = p[max(i - 1, 0)], p[min(i + 1, n)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = (w0 * (1 - t) + w1 * t + wm * math.sin(math.pi * t)) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]


def ell(d, cx, cy, rx, ry, fill, ol=OL, w=LW):
    d.ellipse([s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)],
              fill=fill, outline=ol if ol else None, width=s(w) if ol else 0)


def poly(d, p, fill, ol=OL, w=LW):
    d.polygon(pts(p), fill=fill, outline=ol if ol else None, width=s(w) if ol else 0)


def line(d, p, col, w):
    # trait épais aux jointures arrondies : segments + un disque à chaque point (bien plus rapide que joint="curve")
    d.line(pts(p), fill=col, width=int(s(w)))
    r = w / 2
    for x, y in p:
        d.ellipse([s(x - r), s(y - r), s(x + r), s(y + r)], fill=col)


# ---------------------------------------------------------------- calques

def calque_queue(d, queue, t=None):
    """queue : balancement simple (-1..1). t : temps en secondes -> ondulation de vrai chat."""
    if t is None:
        sway = 22 * queue
        c = cubic((470, 742), (640, 730), (676 + sway, 640), (614 + sway * 1.4, 520), 48)
    else:
        # onde qui part de la base et s'amplifie vers le bout, avec un décalage de phase
        base = cubic((470, 742), (640, 730), (676, 640), (614, 520), 48)
        c = []
        n = len(base) - 1
        for i, (x, y) in enumerate(base):
            u = i / n
            amp = 30 * u ** 1.6
            ph = 2 * math.pi * (t * 0.55) - u * 2.4
            c.append((x + amp * math.sin(ph), y + 0.35 * amp * math.cos(ph)))
    line(d, c, OL, 34 + 2 * LW)          # contour
    line(d, c, OR, 34)                   # pelage


def calque_corps(d):
    ell(d, CX, 672, 172, 128, OR)
    d.rounded_rectangle([s(275), s(598), s(415), s(778)], radius=s(55), fill=WH)
    for x0 in (232, 2 * CX - 232):
        wave = [(x0 + 9 * math.sin(i / 6), 590 + i * 4.2) for i in range(33)]
        line(d, wave, ORD, 9)
    ell(d, 278, 768, 58, 32, WH)
    ell(d, 412, 768, 58, 32, WH)


def calque_noeud(d, dy):
    poly(d, [(CX, 601 + dy), (284, 574 + dy), (284, 630 + dy)], RED, w=5)
    poly(d, mir([(CX, 601 + dy), (284, 574 + dy), (284, 630 + dy)]), RED, w=5)
    ell(d, CX, 601 + dy, 16, 16, RED, w=5)


def oeil(img, cx, cy, expression, clignement):
    d = ImageDraw.Draw(img)
    rx, ry = 42, 34
    if expression == "content":
        # yeux plissés de bonheur (arcs vers le haut)
        d.arc([s(cx - 34), s(cy - 16), s(cx + 34), s(cy + 30)], 200, 340, fill=OL, width=s(9))
        return
    # paupière : 0.42 = regard mi-clos de maître, 0 = grand ouvert (il explique), 1 = fermé
    base = 0.0 if expression == "explique" else 0.42
    lid = base + (1 - base) * clignement
    if lid >= 0.97:
        line(d, [(cx - rx + 4, cy + 6), (cx + rx - 4, cy + 6)], OL, 8)
        return
    # petite image limitée à l'œil (rapide), collée ensuite à travers un masque en ellipse
    m = 4
    lx, ly = rx + m, ry + m
    eye = Image.new("RGB", (int(s(2 * lx)), int(s(2 * ly))), OR)
    e = ImageDraw.Draw(eye)
    ylid_l = ly - ry + 2 * ry * lid
    e.rectangle([0, s(ylid_l), s(2 * lx), s(2 * ly)], fill=GRN)
    e.ellipse([s(lx - 8), s(ly - 26), s(lx + 8), s(ly + 26)], fill=OL)          # pupille fendue
    e.ellipse([s(lx + 12), s(ly - 4), s(lx + 22), s(ly + 6)], fill=WH)          # reflet
    e.rectangle([0, 0, s(2 * lx), s(ylid_l)], fill=OR)                           # paupière
    mask = Image.new("L", eye.size, 0)
    ImageDraw.Draw(mask).ellipse([s(lx - rx), s(ly - ry), s(lx + rx), s(ly + ry)], fill=255)
    img.paste(eye, (int(s(cx - lx)), int(s(cy - ly))), mask)
    ylid = cy - ry + 2 * ry * lid
    d.ellipse([s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)], outline=OL, width=s(6))
    if lid > 0.05:
        half = rx * math.sqrt(max(0.0, 1 - ((ylid - cy) / ry) ** 2))
        line(d, [(cx - half - 6, ylid), (cx + half + 6, ylid)], OL, 8)


def calque_tete(img, expression, clignement, bouche, dy):
    d = ImageDraw.Draw(img)
    # oreilles
    for f in (lambda p: p, mir):
        # base des oreilles à l'intérieur du crâne : la tête, dessinée ensuite, la recouvre
        poly(d, f([(162, 345 + dy), (146, 150 + dy), (272, 282 + dy)]), OR)
        poly(d, f([(184, 318 + dy), (163, 205 + dy), (232, 292 + dy)]), PK, None)
    # tête
    ell(d, CX, 418 + dy, 213, 163, OR)
    for x in (305, 343, 381):
        d.rounded_rectangle([s(x - 5), s(312 + dy), s(x + 5), s(336 + dy)], radius=s(4), fill=ORD)
    for f in (lambda p: p, mir):
        line(d, f([(142, 380 + dy), (186, 388 + dy)]), ORD, 8)
        line(d, f([(146, 402 + dy), (178, 406 + dy)]), ORD, 8)
    # yeux
    oeil(img, 265, 372 + dy, expression, clignement)
    oeil(img, 2 * CX - 265, 372 + dy, expression, clignement)
    d = ImageDraw.Draw(img)
    # museau et menton
    ell(d, CX, 516 + dy, 82, 44, WH)
    ell(d, CX, 448 + dy, 56, 28, WH)
    # bouche (sous la moustache)
    if bouche > 0.05:
        ell(d, CX, 520 + dy, 20, 5 + 17 * bouche, (128, 32, 44), w=5)
        ell(d, CX, 528 + dy + 8 * bouche, 11, 4 * bouche, (236, 120, 140), None)
    elif expression == "content":
        d.arc([s(CX - 26), s(500 + dy), s(CX + 26), s(532 + dy)], 20, 160, fill=OL, width=s(5))
    else:
        line(d, [(CX - 13, 518 + dy), (CX + 13, 518 + dy)], OL, 5)
    # moustache (deux moitiés effilées qui se recourbent)
    half = cubic((CX, 452 + dy), (292, 506 + dy), (182, 494 + dy), (174, 432 + dy), 60)
    half += cubic((174, 432 + dy), (170, 404 + dy), (196, 396 + dy), (208, 410 + dy), 30)[1:]
    # trait effilé dessiné en disques : d'abord le contour noir, puis le blanc
    n = len(half) - 1
    widths = [(40 * (1 - i / n) + 16 * (i / n) + 10 * math.sin(math.pi * i / n)) / 2 for i in range(n + 1)]
    for col, extra in ((OL, LW), (WH, 0)):
        for f in (lambda p: p, mir):
            for (x, y), r in zip(f(half), widths):
                ell(d, x, y, r + extra, r + extra, col, None)
    ell(d, CX, 462 + dy, 30, 20, WH, None)
    # nez
    poly(d, [(CX - 20, 435 + dy), (CX + 20, 435 + dy), (CX, 455 + dy)], PK, w=3)
    # moustaches de chat
    for f in (lambda p: p, mir):
        line(d, f([(172, 455 + dy), (56, 449 + dy)]), OL, 3)
        line(d, f([(172, 488 + dy), (56, 513 + dy)]), OL, 3)
    # chapeau melon, posé sur le crâne : le bord mord sur le haut de la tête
    ell(d, CX, 284 + dy, 138, 22, ORD, None)                     # ombre du chapeau sur la tête
    ell(d, CX, 270 + dy, 150, 30, HAT)                           # bord
    d.chord([s(252), s(122 + dy), s(438), s(406 + dy)], 180, 360, fill=HAT, outline=OL, width=s(LW))
    d.rectangle([s(255), s(236 + dy), s(435), s(262 + dy)], fill=RED, outline=OL, width=s(4))
    d.arc([s(276), s(144 + dy), s(366), s(234 + dy)], 210, 255, fill=(150, 146, 152), width=s(7))


def calque_baguette(d, t, parle):
    """Patte blanche levée à droite, baguette en bois au bout doré.
    Quand il parle, la baguette accompagne ses mots par de petits mouvements."""
    px, py = 548, 560
    ang = math.radians(-62)
    if t is not None:
        ang += math.radians(5 if parle else 1.5) * math.sin(2 * math.pi * (1.1 if parle else 0.3) * t)
    L = 290
    tx, ty = px + L * math.cos(ang), py + L * math.sin(ang)
    line(d, [(px, py), (tx, ty)], OL, 14 + 2 * 5)
    line(d, [(px, py), (tx, ty)], (156, 98, 46), 14)
    ell(d, tx, ty, 9, 9, YE_TIP, w=4)
    ell(d, px, py, 38, 38, WH)


YE_TIP = (246, 206, 40)


def render(expression="neutre", clignement=0.0, bouche=0.0, souffle=0.0, queue=0.0, taille=None, t=None):
    """expression : "neutre" | "content" | "explique" (yeux grands ouverts + baguette)."""
    img = Image.new("RGBA", (s(W), s(H)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    dy = -4 * souffle
    calque_queue(d, queue, t)
    if expression == "explique":
        # bras levé : dessiné avant le corps pour que sa base soit cachée (règle n°1, pas de partie détachée)
        line(d, [(462, 648), (548, 560)], OL, 46 + 2 * LW)
        line(d, [(462, 648), (548, 560)], OR, 46)
    calque_corps(d)
    calque_noeud(d, dy * 0.5)
    calque_tete(img, expression, clignement, bouche, dy)
    if expression == "explique":
        calque_baguette(ImageDraw.Draw(img), t, bouche > 0.05)
    cible = (int(W * taille / H), taille) if taille else (W, H)
    return img.resize(cible, Image.BOX)                # une seule réduction (filtre BOX : rapide et adapté au suréchantillonnage)


if __name__ == "__main__":
    import os, sys
    here = os.path.dirname(os.path.abspath(__file__))
    ap = os.path.join(here, "apercus")
    os.makedirs(ap, exist_ok=True)
    bg = (236, 224, 204)
    # 1. comparaison ancien / nouveau
    old = Image.open(os.path.join(here, "..", "charte", "tpl_24.5.png")).convert("RGB")
    old = old.crop((650, 1390, 900, 1670)).resize((W, H), Image.LANCZOS)
    new = Image.new("RGB", (W, H), bg)
    new.paste(render("neutre"), (0, 0), render("neutre"))
    cmp_ = Image.new("RGB", (2 * W + 40, H), (255, 255, 255))
    cmp_.paste(old, (0, 0)); cmp_.paste(new, (W + 40, 0))
    cmp_.save(os.path.join(ap, "moustache_comparaison.png"))
    # 1 bis. comparaison de l'expression « il explique, avec sa baguette »
    old = Image.open(os.path.join(here, "..", "charte", "tpl_9.5.png")).convert("RGB")
    old = old.crop((650, 1390, 900, 1670)).resize((W, H), Image.LANCZOS)
    im = render("explique", bouche=0.7, t=0.0)
    new = Image.new("RGB", (W, H), bg)
    new.paste(im, (0, 0), im)
    cmp_ = Image.new("RGB", (2 * W + 40, H), (255, 255, 255))
    cmp_.paste(old, (0, 0)); cmp_.paste(new, (W + 40, 0))
    cmp_.save(os.path.join(ap, "moustache_explique.png"))
    # 2. planche des états d'animation
    etats = [("neutre", {}), ("clignement", {"clignement": 1}), ("parle", {"bouche": 1}),
             ("content", {"expression": "content"}), ("souffle+queue", {"souffle": 1, "queue": 1})]
    sw = W // 2
    board = Image.new("RGB", (sw * len(etats), H // 2), bg)
    for i, (_, kw) in enumerate(etats):
        im = render(**kw).resize((sw, H // 2), Image.LANCZOS)
        board.paste(im, (i * sw, 0), im)
    board.save(os.path.join(ap, "moustache_etats.png"))
    print("ok")
