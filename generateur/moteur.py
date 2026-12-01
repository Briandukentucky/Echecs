# Moteur de rendu v2 des vidéos echec.et.kat.
#
# Nouveautés par rapport à berger.py :
#   - personnages redessinés et animés (personnages/moustache.py, personnages/minouche.py)
#   - fond en dégradé dont la teinte dépend de la catégorie (personnages/fond.py)
#   - titre, étiquette de catégorie, cadre de l'échiquier et écran de fin dessinés par le code
#     (l'étiquette affiche enfin la vraie catégorie, et plus toujours « OUVERTURE »)
#   - personnages environ 2 fois plus grands, Minouche à 82 % de Maître Moustache
#
# Les scènes s'écrivent EXACTEMENT comme dans berger.py :
#   (code, texte, durée, position de départ, coups animés, cases dorées, cases rouges, flèches)
#   codes : MQ  Minouche pose une question      MT  Maître Moustache explique (baguette)
#           MS  Minouche surprise               MN  Maître Moustache neutre
#           MH  Minouche ravie                  MMH Maître Moustache content
#           CTA écran de fin « Abonne-toi »
#
# Utilisation dans un fichier de vidéo : voir generateur/modele_v2.py
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, os.path.join(RACINE, "personnages"))
import moustache as M   # noqa: E402
import minouche as N    # noqa: E402
import fond as F        # noqa: E402

M.SS = 2                # suréchantillonnage suffisant : les personnages sont ensuite réduits
N.K = 3

W, H, FPS = 1080, 1920, 30
RYTHME = float(os.environ.get("RYTHME", "0.8"))
CH = os.path.join(RACINE, "charte")
OL = (22, 20, 22)
ROSE, BLEU = (252, 92, 160), (31, 95, 191)
RED, GREEN = (225, 45, 45, 225), (58, 163, 60, 225)
CATEGORIES = ("OUVERTURE", "PRINCIPE", "PARTIE CÉLÈBRE", "COUP DE GÉNIE")


def police(taille):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, int(taille))
    return ImageFont.load_default()


# ------------------------------------------------------------------ échiquier
X0, Y0, SQ = 156, 300, 96
LIGHT, DARK = (240, 217, 181), (181, 136, 99)
FILES = "abcdefgh"
CADRE = (134, 278, 946, 1090)
BOIS = (89, 54, 27)


def sqxy(s):
    return X0 + FILES.index(s[0]) * SQ, Y0 + (8 - int(s[1])) * SQ


def _T(nom):
    return Image.open(os.path.join(CH, nom)).convert("RGB")


_ra, _rb, _start = _T("r_a.png"), _T("r_b.png"), _T("tpl_0.5.png")
EMPTY = _ra.crop((X0, Y0, X0 + 8 * SQ, Y0 + 8 * SQ))
for _s in ["a6", "c6", "h5", "h8"]:
    _x, _y = sqxy(_s)
    EMPTY.paste(_rb.crop((_x, _y, _x + SQ, _y + SQ)), (_x - X0, _y - Y0))


def _sprite(s, clear_label=False):
    x, y = sqxy(s)
    tile = _start.crop((x, y, x + SQ, y + SQ))
    f, r = FILES.index(s[0]), int(s[1])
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
            if s[0] == "a" and i < 22 and j < 24:
                a = 0
            po[i, j] = c + (a,)
    return out


SPR = {"bR": _sprite("h8"), "bN": _sprite("g8"), "bB": _sprite("f8"), "bQ": _sprite("d8"),
       "bK": _sprite("e8"), "bP": _sprite("b7"), "wP": _sprite("b2"),
       "wR": _sprite("h1", True), "wN": _sprite("g1", True), "wB": _sprite("f1", True),
       "wQ": _sprite("d1", True), "wK": _sprite("e1", True)}


def initial():
    b = {}
    for i, p in enumerate("RNBQKBNR"):
        b[FILES[i] + "1"], b[FILES[i] + "8"] = "w" + p, "b" + p
        b[FILES[i] + "2"], b[FILES[i] + "7"] = "wP", "bP"
    return b


def play(b, mv):
    b = dict(b)
    a, c = mv
    b[c] = b.pop(a)
    return b


def _ctr(s):
    x, y = sqxy(s)
    return x + SQ / 2, y + SQ / 2


def _fleche(d, a, b, col):
    (x1, y1), (x2, y2) = _ctr(a), _ctr(b)
    ang = math.atan2(y2 - y1, x2 - x1)
    L = math.hypot(x2 - x1, y2 - y1)
    hl, hw, w = 40, 26, 11
    ex, ey = x1 + math.cos(ang) * (L - hl), y1 + math.sin(ang) * (L - hl)
    px, py = -math.sin(ang), math.cos(ang)
    d.polygon([(x1 + px * w, y1 + py * w), (ex + px * w, ey + py * w), (ex - px * w, ey - py * w), (x1 - px * w, y1 - py * w)], fill=col)
    d.polygon([(ex + px * hw, ey + py * hw), (x2, y2), (ex - px * hw, ey - py * hw)], fill=col)


def echiquier(img, b, hl=(), red=(), arrows=(), moving=None):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(CADRE, radius=16, fill=BOIS, outline=OL, width=6)
    bd = EMPTY.copy().convert("RGBA")
    ov = Image.new("RGBA", bd.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for s in hl:
        x, y = sqxy(s); od.rectangle((x - X0, y - Y0, x - X0 + SQ - 1, y - Y0 + SQ - 1), fill=(150, 105, 0, 166))
    for s in red:
        x, y = sqxy(s); od.rectangle((x - X0, y - Y0, x - X0 + SQ - 1, y - Y0 + SQ - 1), fill=(220, 40, 40, 150))
    bd = Image.alpha_composite(bd, ov)
    for s, p in b.items():
        x, y = sqxy(s); bd.alpha_composite(SPR[p], (x - X0, y - Y0))
    if moving:
        p, (mx, my) = moving; bd.alpha_composite(SPR[p], (int(mx - X0), int(my - Y0)))
    img.paste(bd.convert("RGB"), (X0, Y0))
    if arrows:
        ar = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ad = ImageDraw.Draw(ar)
        for a, c, col in arrows:
            _fleche(ad, a, c, col)
        img.paste(ar, (0, 0), ar)


# ------------------------------------------------------------------ titre, bulle, écran de fin

def calque_titre(titre, categorie):
    cal = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(cal)
    d.rounded_rectangle((60, 152, 1020, 270), radius=30, fill=(255, 255, 255), outline=OL, width=6)
    taille = 62
    while taille > 36 and d.textlength(titre, font=police(taille)) > 900:
        taille -= 2
    f = police(taille)
    d.text((540, 214), titre, font=f, fill=(17, 17, 17), anchor="mm")
    fl = police(34)
    lw = d.textlength(categorie, font=fl) + 48
    d.rounded_rectangle((540 - lw / 2, 126, 540 + lw / 2, 176), radius=24, fill=ROSE, outline=OL, width=4)
    d.text((540, 151), categorie, font=fl, fill=(255, 255, 255), anchor="mm")
    return cal


def _lignes(d, texte, f, largeur):
    for p in "?!:;":
        texte = texte.replace(" " + p, "\u00a0" + p)
    lignes, cur = [], ""
    for m in texte.split(" "):
        t = (cur + " " + m).strip()
        if d.textlength(t, font=f) <= largeur:
            cur = t
        else:
            lignes.append(cur); cur = m
    lignes.append(cur)
    return lignes


BULLE = (60, 1120, 1020, 1330)


def bulle(img, qui, texte, pointe_x):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = BULLE
    d.rounded_rectangle(BULLE, radius=36, fill=(255, 255, 255), outline=OL, width=7)
    tip = (pointe_x, y1 + 50)
    bx = pointe_x - 20
    d.polygon([(bx - 34, y1 - 6), (bx + 34, y1 - 6), tip], fill=(255, 255, 255))
    d.line([(bx - 34, y1), tip, (bx + 34, y1)], fill=OL, width=7, joint="curve")
    nom, col = ("Minouche", ROSE) if qui == "min" else ("Maître Moustache", BLEU)
    fn = police(44)
    lw = d.textlength(nom, font=fn) + 40
    d.rounded_rectangle((x0 + 24, y0 - 38, x0 + 24 + lw, y0 + 30), radius=22, fill=col, outline=OL, width=5)
    d.text((x0 + 44, y0 - 4), nom, font=fn, fill=(255, 255, 255), anchor="lm")
    taille = 60
    while True:
        f = police(taille)
        lignes = _lignes(d, texte, f, x1 - x0 - 60)
        lh = taille * 1.12
        if (lh * len(lignes) <= (y1 - y0) - 50 and len(lignes) <= 3) or taille <= 36:
            break
        taille -= 2
    y = (y0 + y1) / 2 - lh * len(lignes) / 2 + lh / 2
    for l in lignes:
        d.text(((x0 + x1) / 2, y), l, font=f, fill=(17, 17, 17), anchor="mm"); y += lh


def ecran_fin(img):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((82, 1100, 998, 1380), radius=40, fill=(255, 92, 160), outline=OL, width=7)
    f = police(62)
    for i, l in enumerate(["Abonne-toi pour la", "prochaine leçon\u00a0!"]):
        d.text((540, 1180 + i * 72), l, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=OL)
    d.text((540, 1328), "@echec.et.kat", font=police(48), fill=(250, 230, 90), anchor="mm", stroke_width=4, stroke_fill=OL)


# ------------------------------------------------------------------ personnages
HP = 560                              # hauteur du canevas de Maître Moustache
HM = int(HP * 0.82)                   # Minouche à 82 %
PIED = 1880
POS_MOU = (560, PIED - HP)
POS_MIN = (60, PIED - HM)
POINTE = {"min": POS_MIN[0] + int(0.44 * HM * 750 / 840), "mou": POS_MOU[0] + 236}

# code -> (qui parle, expression de Minouche, expression de Maître Moustache)
CODES = {
    "MQ": ("min", "question", "neutre"), "MS": ("min", "surprise", "neutre"), "MH": ("min", "ravie", "neutre"),
    "MT": ("mou", "neutre", "explique"), "MN": ("mou", "neutre", "neutre"), "MMH": ("mou", "neutre", "content"),
    "CTA": (None, "ravie", "content"),
}


def _bouche(t):
    v = 0.55 * math.sin(2 * math.pi * 4.2 * t) + 0.35 * math.sin(2 * math.pi * 6.7 * t + 1) + 0.25
    return max(0.0, min(1.0, v))


def _clin(t, decal):
    t0 = (t - decal) % 2.7
    u = abs(t0 - 1.3) / 0.09
    return max(0.0, 1 - u)


def personnages(img, code, t, parle):
    qui, e_min, e_mou = CODES[code]
    pm = N.render(e_min, clignement=_clin(t, 0.0), bouche=_bouche(t) if (qui == "min" and parle) else 0.0,
                  souffle=math.sin(2 * math.pi * t / 2.8), t=t, taille=HM)
    po = M.render(e_mou, clignement=_clin(t, 1.1), bouche=_bouche(t) if (qui == "mou" and parle) else 0.0,
                  souffle=math.sin(2 * math.pi * t / 3.2 + 1), t=t, taille=HP)
    img.paste(pm, POS_MIN, pm)
    img.paste(po, POS_MOU, po)


# ------------------------------------------------------------------ son

def evenements(scenes):
    """Moments des bruitages, calculés avec exactement le même minutage que produire()."""
    ev, T, MV = [], 0.0, 0.55 * RYTHME
    for code, txt, dur, pos, moves, hl, red, arrs in scenes:
        frames = int(round(dur * RYTHME * FPS))
        if code == "CTA":
            ev.append((T + 0.1, "fin"))
        elif txt:
            ev.append((T + 0.02, "pop"))
        if code == "MS":
            ev.append((T + 0.12, "surprise"))
        b, t_ = dict(pos), 0.25
        for a, c in moves:
            ev.append((T + t_ + MV * 0.85, "prise" if c in b else "coup"))
            b = play(b, (a, c)); t_ += MV
        if arrs:
            couleurs = [col for _, _, col in arrs]
            ev.append((T + t_, "menace" if RED in couleurs else "ding"))
        T += frames / FPS
    return ev, T


def assembler(scenes, out_dir, mp4, ffmpeg, categorie="OUVERTURE", titre="", musique=True):
    """Assemble les images de out_dir en MP4 avec la bande son (bruitages + musique de la catégorie)."""
    import audio, musique as MU
    ev, duree = evenements(scenes)
    wav = os.path.join(out_dir, "bande_son.wav")
    audio.bande_son(ev, duree, wav, musique, categorie, MU.graine(titre))
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out_dir, "f%05d.png"),
                    "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", mp4], check=True)
    print("vidéo :", mp4)


# ------------------------------------------------------------------ production

def description(texte):
    """Description de publication (TikTok, Instagram…) : ajoute TOUJOURS le crédit des voix,
    exigé par leurs licences. Toute publication doit passer par cette fonction."""
    from voix import CREDIT_VOIX
    texte = texte.rstrip()
    return texte if CREDIT_VOIX in texte else f"{texte}\n\n{CREDIT_VOIX}"


def produire(titre, categorie, scenes, out_dir, mp4=None, ffmpeg=None):
    """Écrit une image PNG par trame dans out_dir (comme berger.py).
    Si mp4 et ffmpeg sont donnés, assemble aussi la vidéo (sans son)."""
    assert categorie in CATEGORIES, f"catégorie inconnue : {categorie}"
    os.makedirs(out_dir, exist_ok=True)
    titre_cal = calque_titre(titre, categorie)
    n, T, MV = 0, 0.0, 0.55 * RYTHME
    for code, txt, dur, pos, moves, hl, red, arrs in scenes:
        frames = int(round(dur * RYTHME * FPS))
        seq, t_ = [], 0.25
        for m in moves:
            seq.append((t_, m)); t_ += MV
        done_t = t_
        qui = CODES[code][0]
        for k in range(frames):
            tl, tg = k / FPS, T + k / FPS
            cur, moving, lasthl = dict(pos), None, []
            for t0, (a, c) in seq:
                if tl >= t0 + MV * 0.85:
                    cur = play(cur, (a, c)); lasthl = [a, c]
                elif tl >= t0:
                    u = (tl - t0) / (MV * 0.85); u = u * u * (3 - 2 * u)
                    p = cur.pop(a); (xa, ya), (xc, yc) = sqxy(a), sqxy(c)
                    moving = (p, (xa + (xc - xa) * u, ya + (yc - ya) * u)); lasthl = [a]
                    break
            fin = tl >= done_t
            img = F.fond(categorie, tg)
            img.paste(titre_cal, (0, 0), titre_cal)
            echiquier(img, cur, hl=(list(hl) if fin else []) + lasthl, red=red if fin else [],
                      arrows=arrs if fin else [], moving=moving)
            parle = qui is not None and txt and tl < frames / FPS - 0.4
            personnages(img, code, tg, parle)
            if code == "CTA":
                ecran_fin(img)
            elif txt:
                bulle(img, qui, txt, POINTE[qui])
            img.save(os.path.join(out_dir, f"f{n:05d}.png"), compress_level=1)   # compression légère = plus rapide
            n += 1
            if n % 150 == 0:
                print(f"{n} images", flush=True)
        T += frames / FPS
    print("frames", n, "durée", round(n / FPS, 1))
    if mp4 and ffmpeg:
        assembler(scenes, out_dir, mp4, ffmpeg, categorie, titre)
    return n
