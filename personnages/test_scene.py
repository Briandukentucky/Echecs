# Vidéo test (~16 s) : Minouche et Maître Moustache animés, qui dialoguent devant l'échiquier.
# Reprend la mise en page de la série (titre, échiquier, bulle) avec les nouveaux personnages, plus grands.
# Usage : python test_scene.py <dossier_images_temporaire> <chemin_ffmpeg>
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import moustache as M
import minouche as N

M.SS = 2          # suréchantillonnage réduit : les personnages sont ensuite réduits, la qualité reste la même
N.K = 3

W, H, FPS = 1080, 1920, 30
TMP, FFMPEG = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(HERE, "..", "charte")
OUT = os.path.join(HERE, "apercus", "scene_test.mp4")


def police(taille):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, taille)


# ------------------------------------------------------------ mise en page
# Personnages : canevas de 750 x 840 réduit à HP pixels de haut.
HP = 560                         # avant : personnages d'environ 250 px de haut ; maintenant environ 470 px visibles
PIED = 1880                      # bas du canevas (les pattes arrivent vers y = 1840)
POS_MIN = (40, PIED - HP)        # Minouche à gauche
POS_MOU = (560, PIED - HP)       # Maître Moustache à droite, loin des icônes TikTok du bord droit
BULLE = (60, 1120, 1020, 1330)

# --- décor : haut de l'image de charte (titre + échiquier), bas recomposé en dégradé propre
tpl = Image.open(os.path.join(CH, "tpl_0.5.png")).convert("RGB")
DECOR = tpl.copy()
dd = ImageDraw.Draw(DECOR)
c0 = tpl.getpixel((14, 1084))
c1 = tpl.getpixel((540, 1915))
for y in range(1086, H):
    u = (y - 1086) / (H - 1086)
    dd.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * u) for a, b in zip(c0, c1)))

# --- échiquier (même méthode que generateur/berger.py)
X0, Y0, SQ = 156, 300, 96
LIGHT, DARK = (240, 217, 181), (181, 136, 99)
FILES = "abcdefgh"


def sqxy(sq):
    return X0 + FILES.index(sq[0]) * SQ, Y0 + (8 - int(sq[1])) * SQ


ra, rb = Image.open(os.path.join(CH, "r_a.png")).convert("RGB"), Image.open(os.path.join(CH, "r_b.png")).convert("RGB")
EMPTY = ra.crop((X0, Y0, X0 + 8 * SQ, Y0 + 8 * SQ))
for sq in ["a6", "c6", "h5", "h8"]:
    x, y = sqxy(sq)
    EMPTY.paste(rb.crop((x, y, x + SQ, y + SQ)), (x - X0, y - Y0))


def sprite(sq, clear_label=False):
    x, y = sqxy(sq)
    tile = tpl.crop((x, y, x + SQ, y + SQ))
    f, r = FILES.index(sq[0]), int(sq[1])
    bg = LIGHT if (f + r) % 2 == 0 else DARK
    out = Image.new("RGBA", (SQ, SQ))
    px, po = tile.load(), out.load()
    for j in range(SQ):
        for i in range(SQ):
            c = px[i, j]
            dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(c, bg)))
            a = max(0, min(255, int((dist - 14) * 255 / 40)))
            if clear_label and i >= 76 and j >= 70:
                a = 0
            if sq[0] == "a" and i < 22 and j < 24:
                a = 0
            po[i, j] = c + (a,)
    return out


SPR = {"bR": sprite("h8"), "bN": sprite("g8"), "bB": sprite("f8"), "bQ": sprite("d8"), "bK": sprite("e8"),
       "bP": sprite("b7"), "wP": sprite("b2"), "wR": sprite("h1", True), "wN": sprite("g1", True),
       "wB": sprite("f1", True), "wQ": sprite("d1", True), "wK": sprite("e1", True)}


def initial():
    b = {}
    for i, p in enumerate("RNBQKBNR"):
        b[FILES[i] + "1"], b[FILES[i] + "8"] = "w" + p, "b" + p
        b[FILES[i] + "2"], b[FILES[i] + "7"] = "wP", "bP"
    return b


def play(b, mv):
    b = dict(b); a, c = mv; b[c] = b.pop(a); return b


def draw_board(img, b, hl=(), moving=None):
    bd = EMPTY.copy().convert("RGBA")
    ov = Image.new("RGBA", bd.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for sq in hl:
        x, y = sqxy(sq); od.rectangle((x - X0, y - Y0, x - X0 + SQ - 1, y - Y0 + SQ - 1), fill=(150, 105, 0, 166))
    bd = Image.alpha_composite(bd, ov)
    for sq, p in b.items():
        x, y = sqxy(sq); bd.alpha_composite(SPR[p], (x - X0, y - Y0))
    if moving:
        p, (mx, my) = moving; bd.alpha_composite(SPR[p], (int(mx - X0), int(my - Y0)))
    img.paste(bd.convert("RGB"), (X0, Y0))


# ------------------------------------------------------------ bulle
F_TXT, F_NOM = police(60), police(44)


def bulle(img, qui, texte):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = BULLE
    d.rounded_rectangle(BULLE, radius=36, fill=(255, 255, 255), outline=(22, 20, 22), width=7)
    tip = (POS_MIN[0] + 200, y1 + 50) if qui == "min" else (POS_MOU[0] + 220, y1 + 50)
    bx = tip[0] - 20
    d.polygon([(bx - 34, y1 - 6), (bx + 34, y1 - 6), tip], fill=(255, 255, 255))
    d.line([(bx - 34, y1), tip, (bx + 34, y1)], fill=(22, 20, 22), width=7, joint="curve")
    nom, col = ("Minouche", (252, 92, 160)) if qui == "min" else ("Maître Moustache", (31, 95, 191))
    lw = d.textlength(nom, font=F_NOM) + 40
    d.rounded_rectangle((x0 + 24, y0 - 38, x0 + 24 + lw, y0 + 30), radius=22, fill=col, outline=(22, 20, 22), width=5)
    d.text((x0 + 44, y0 - 30), nom, font=F_NOM, fill=(255, 255, 255))
    for p in "?!:;":
        texte = texte.replace(" " + p, "\u00a0" + p)
    # taille du texte réduite automatiquement jusqu'à ce qu'il tienne dans la bulle
    taille = 60
    while True:
        f = police(taille)
        lignes, cur = [], ""
        for m in texte.split(" "):
            t = (cur + " " + m).strip()
            if d.textlength(t, font=f) <= x1 - x0 - 60:
                cur = t
            else:
                lignes.append(cur); cur = m
        lignes.append(cur)
        lh = taille * 1.12
        if lh * len(lignes) <= (y1 - y0) - 50 or taille <= 36:
            break
        taille -= 2
    y = (y0 + y1) / 2 - lh * len(lignes) / 2 + 4
    for l in lignes:
        d.text(((x0 + x1) / 2 - d.textlength(l, font=f) / 2, y), l, font=f, fill=(17, 17, 17)); y += lh


# ------------------------------------------------------------ scénario
# (qui parle, texte, durée, expression Minouche, expression Moustache, coups joués)
P0 = initial()
SC = [
    ("min", "Maître Moustache, Maître Moustache, comment on commence une partie ?", 3.6, "question", "neutre", []),
    ("mou", "Facile ! 1.e4 : le pion prend le centre.", 3.2, "neutre", "neutre", [("e2", "e4")]),
    ("min", "Oh ! Et le fou et la dame peuvent sortir !", 3.0, "surprise", "neutre", []),
    ("mou", "Exactement. Les Noirs répondent 1...e5.", 3.2, "neutre", "content", [("e7", "e5")]),
    ("min", "Trop bien, j'ai compris !", 2.6, "ravie", "content", []),
]
MV = 0.45


def bouche_parle(t):
    v = 0.55 * math.sin(2 * math.pi * 4.2 * t) + 0.35 * math.sin(2 * math.pi * 6.7 * t + 1) + 0.25
    return max(0.0, min(1.0, v))


def clin(t, decal):
    cl = 0.0
    for k in range(12):
        t0 = 1.3 + decal + k * 2.7
        u = abs(t - t0) / 0.09
        if u < 1:
            cl = max(cl, 1 - u)
    return cl


os.makedirs(TMP, exist_ok=True)
for f in os.listdir(TMP):
    os.remove(os.path.join(TMP, f))
n, T, pos = 0, 0.0, P0
for qui, texte, dur, e_min, e_mou, moves in SC:
    frames = int(round(dur * FPS))
    seq, t_ = [], 0.3
    for m in moves:
        seq.append((t_, m)); t_ += MV
    for k in range(frames):
        tl, tg = k / FPS, T + k / FPS
        cur, moving, hl = dict(pos), None, []
        for t0, (a, c) in seq:
            if tl >= t0 + MV:
                cur = play(cur, (a, c)); hl = [a, c]
            elif tl >= t0:
                u = (tl - t0) / MV; u = u * u * (3 - 2 * u)
                p = cur.pop(a); (xa, ya), (xc, yc) = sqxy(a), sqxy(c)
                moving = (p, (xa + (xc - xa) * u, ya + (yc - ya) * u)); hl = [a]
                break
        img = DECOR.copy()
        draw_board(img, cur, hl, moving)
        parle = tl < dur - 0.5
        b_min = bouche_parle(tg) if (qui == "min" and parle) else 0.0
        b_mou = bouche_parle(tg) if (qui == "mou" and parle) else 0.0
        pm = N.render(e_min, clignement=clin(tg, 0.0), bouche=b_min, souffle=math.sin(2 * math.pi * tg / 2.8), t=tg)
        po = M.render(e_mou, clignement=clin(tg, 1.1), bouche=b_mou, souffle=math.sin(2 * math.pi * tg / 3.2 + 1), t=tg)
        sz = (int(M.W * HP / M.H), HP)
        pm, po = pm.resize(sz, Image.LANCZOS), po.resize(sz, Image.LANCZOS)
        img.paste(pm, POS_MIN, pm)
        img.paste(po, POS_MOU, po)
        bulle(img, qui, texte)
        img.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
        if n % 60 == 0:
            print(f"{n} images", flush=True)
    T += dur
    if moves:
        for m in moves:
            pos = play(pos, m)

subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", OUT], check=True)
print("vidéo :", OUT, "-", n, "images")
