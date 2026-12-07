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
#           DEFI compte à rebours 3-2-1 (3 s fixes, pas de réplique) : le spectateur cherche le coup
#
# Catégorie DÉFI (07/12/2026) : Minouche lance le défi (MQ), scène DEFI, puis Maître Moustache révèle.
# Exemple : generateur/test_defi.py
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
CATEGORIES = ("OUVERTURE", "PRINCIPE", "PARTIE CÉLÈBRE", "COUP DE GÉNIE", "DÉFI")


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


# ------------------------------------------------------------------ flèches
# Une flèche s'écrit (départ, arrivée, couleur) ou (départ, arrivée, couleur, étiquette).
#   couleurs : RED (menace / erreur), GREEN (bon coup), BLEU_F (idée, option), ORANGE (attention)
#   pale(couleur) : flèche estompée (option déjà vue ou mise de côté)
#   étiquette : texte court dans une pastille au milieu de la flèche, ex. "1", "2", "3" pour les options
# Le cavalier a une flèche en L. Les flèches se tracent du départ vers l'arrivée, l'une après l'autre.
BLEU_F, ORANGE = (40, 120, 230, 225), (245, 150, 30, 230)
APPARITION_FLECHE = 0.35     # durée du tracé d'une flèche (s)
ECART_FLECHES = 0.3          # délai entre deux flèches d'une même scène (s)
_SSF = 2                     # suréchantillonnage des flèches (bords lisses)


def pale(col):
    return tuple(col[:3]) + (85,)


def _dist_segment(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    L2 = (bx - ax) ** 2 + (by - ay) ** 2
    u = 0 if L2 == 0 else max(0, min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / L2))
    return math.hypot(px - ax - u * (bx - ax), py - ay - u * (by - ay))


def _chemin(a, b, autres=()):
    """Points du trajet : droit, ou en L pour un saut de cavalier.
    Le L prend le côté qui gêne le moins les autres flèches (à égalité : grand côté d'abord)."""
    (x1, y1), (x2, y2) = _ctr(a), _ctr(b)
    df, dr = abs(FILES.index(b[0]) - FILES.index(a[0])), abs(int(b[1]) - int(a[1]))
    if {df, dr} != {1, 2}:
        return [(x1, y1), (x2, y2)]
    grand, petit = ((x1, y2), (x2, y1)) if dr == 2 else ((x2, y1), (x1, y2))

    def gene(coin):
        segs = [((x1, y1), coin), (coin, (x2, y2))]
        n = 0
        for c, d_ in autres:
            pa, pb = _ctr(c), _ctr(d_)
            for s0, s1 in segs:
                for k in range(5):                         # quelques points le long de l'autre flèche
                    q = (pa[0] + (pb[0] - pa[0]) * k / 4, pa[1] + (pb[1] - pa[1]) * k / 4)
                    if _dist_segment(q, s0, s1) < SQ * 0.35:
                        n += 1
        return n
    coin = petit if gene(petit) < gene(grand) else grand
    return [(x1, y1), coin, (x2, y2)]


def _couper(pts, lg):
    """Garde les lg premiers pixels du trajet."""
    out, reste = [pts[0]], lg
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya)
        if reste >= L:
            out.append((xb, yb)); reste -= L
        else:
            u = reste / L if L else 0
            out.append((xa + (xb - xa) * u, ya + (yb - ya) * u))
            break
    return out


def _longueur(pts):
    return sum(math.hypot(xb - xa, yb - ya) for (xa, ya), (xb, yb) in zip(pts, pts[1:]))


def _point_a(pts, lg):
    return _couper(pts, lg)[-1]


def _fleche(calque, a, b, col, etiquette=None, prog=1.0, autres=()):
    """Dessine une flèche avec contour sur un calque RGBA couvrant le cadre de l'échiquier (suréchantillonné).
    Avec une étiquette, la pastille numérotée est posée sur la case d'arrivée et la flèche pointe vers elle."""
    k, ox, oy = _SSF, CADRE[0], CADRE[1]
    pts = [((x - ox) * k, (y - oy) * k) for x, y in _chemin(a, b, autres)]
    w, o, hl, hw = 20 * k, 4 * k, 42 * k, 30 * k            # largeur, contour, longueur et demi-largeur de la pointe
    r = 30 * k                                               # rayon de la pastille
    arrivee = pts[-1]
    if etiquette:                                            # la flèche s'arrête au bord de la pastille
        pts = _couper(pts, _longueur(pts) - r - o)
    total = _longueur(pts)
    lg = max(1.0, total * prog)
    tracé = _couper(pts, lg)
    (xp, yp), (xq, yq) = _point_a(pts, max(0.0, lg - hl)), tracé[-1]
    ang = math.atan2(yq - yp, xq - xp)
    ux, uy, px, py = math.cos(ang), math.sin(ang), -math.sin(ang), math.cos(ang)
    corps = _couper(pts, max(1.0, lg - hl * 0.6))
    pointe = [(xp + px * hw, yp + py * hw), (xq, yq), (xp - px * hw, yp - py * hw)]
    pointe_c = [(xp + px * (hw + o * 1.6) - ux * o, yp + py * (hw + o * 1.6) - uy * o),
                (xq + ux * o * 2.2, yq + uy * o * 2.2),
                (xp - px * (hw + o * 1.6) - ux * o, yp - py * (hw + o * 1.6) - uy * o)]
    couche = Image.new("RGBA", calque.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(couche)
    x0, y0 = pts[0]
    plein = tuple(col[:3]) + (255,)
    # contour
    d.line(corps, fill=OL + (255,), width=w + 2 * o, joint="curve")
    d.ellipse((x0 - w / 2 - o, y0 - w / 2 - o, x0 + w / 2 + o, y0 + w / 2 + o), fill=OL + (255,))
    d.polygon(pointe_c, fill=OL + (255,))
    # intérieur
    d.line(corps, fill=plein, width=w, joint="curve")
    d.ellipse((x0 - w / 2, y0 - w / 2, x0 + w / 2, y0 + w / 2), fill=plein)
    d.polygon(pointe, fill=plein)
    if etiquette and prog >= 1.0:
        mx, my = arrivee
        d.ellipse((mx - r, my - r, mx + r, my + r), fill=(255, 255, 255, 255), outline=OL + (255,), width=o + k)
        d.text((mx, my), etiquette, font=police(34 * k), fill=plein, anchor="mm", stroke_width=k, stroke_fill=OL)
    alpha = len(col) > 3 and col[3] or 255
    if alpha < 255:
        couche.putalpha(couche.getchannel("A").point(lambda v: v * alpha // 255))
    calque.alpha_composite(couche)


def echiquier(img, b, hl=(), red=(), arrows=(), moving=None, progres=None):
    """progres : liste (une valeur de 0 à 1 par flèche) pour l'animation du tracé ; None = flèches complètes."""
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
        cw, ch = CADRE[2] - CADRE[0], CADRE[3] - CADRE[1]
        calque = Image.new("RGBA", (cw * _SSF, ch * _SSF), (0, 0, 0, 0))
        for i, fl in enumerate(arrows):
            p = 1.0 if progres is None else progres[i]
            if p > 0:
                autres = [(g[0], g[1]) for j, g in enumerate(arrows) if j != i]
                _fleche(calque, fl[0], fl[1], fl[2], fl[3] if len(fl) > 3 else None, min(1.0, p), autres)
        calque = calque.resize((cw, ch), Image.LANCZOS)
        img.paste(calque, (CADRE[0], CADRE[1]), calque)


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
    "DEFI": (None, "question", "neutre"),
}
DUREE_DECOMPTE = 3.0     # durée du compte à rebours du DÉFI (s), indépendante de RYTHME


def compte_a_rebours(img, tl):
    """Gros chiffre 3, 2, 1 dans un cercle, à la place de la bulle (l'échiquier reste visible).
    L'anneau jaune se vide en 3 s ; le chiffre « saute » à chaque seconde."""
    k = 2                                                   # suréchantillonnage (bords lisses)
    n = max(1, 3 - int(tl))
    frac = tl - int(tl)
    echelle = 1 + 0.3 * max(0.0, 1 - frac / 0.15)
    cx, cy, r = 540, 1225, 100
    taille = 2 * (r + 40)
    cal = Image.new("RGBA", (taille * k, taille * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(cal)
    c = taille * k / 2
    rr = r * k
    d.ellipse((c - rr, c - rr, c + rr, c + rr), fill=(255, 255, 255, 255), outline=OL + (255,), width=7 * k)
    reste = max(0.0, 1 - tl / DUREE_DECOMPTE)
    ra = rr + 22 * k
    d.arc((c - ra, c - ra, c + ra, c + ra), 0, 360, fill=OL + (255,), width=22 * k)
    if reste > 0:
        d.arc((c - ra, c - ra, c + ra, c + ra), -90, -90 + 360 * reste, fill=(250, 210, 40, 255), width=14 * k)
    d.text((c, c + 4 * k), str(n), font=police(150 * echelle * k), fill=ROSE, anchor="mm",
           stroke_width=6 * k, stroke_fill=OL)
    cal = cal.resize((taille, taille), Image.LANCZOS)
    img.paste(cal, (cx - taille // 2, cy - taille // 2), cal)


def _bouche(t):
    v = 0.55 * math.sin(2 * math.pi * 4.2 * t) + 0.35 * math.sin(2 * math.pi * 6.7 * t + 1) + 0.25
    return max(0.0, min(1.0, v))


def _clin(t, decal):
    t0 = (t - decal) % 2.7
    u = abs(t0 - 1.3) / 0.09
    return max(0.0, 1 - u)


def personnages(img, code, t, bouche):
    """bouche : ouverture de la bouche (0 à 1) du personnage qui parle."""
    qui, e_min, e_mou = CODES[code]
    pm = N.render(e_min, clignement=_clin(t, 0.0), bouche=bouche if qui == "min" else 0.0,
                  souffle=math.sin(2 * math.pi * t / 2.8), t=t, taille=HM)
    po = M.render(e_mou, clignement=_clin(t, 1.1), bouche=bouche if qui == "mou" else 0.0,
                  souffle=math.sin(2 * math.pi * t / 3.2 + 1), t=t, taille=HP)
    img.paste(pm, POS_MIN, pm)
    img.paste(po, POS_MOU, po)


# ------------------------------------------------------------------ voix

DEBUT_VOIX = 0.3        # la voix démarre 0,3 s après l'apparition de la bulle (après le « pop »)
MARGE_VOIX = 0.5        # petit silence après la réplique avant la scène suivante
TENUE_COUPS = 1.0       # temps minimum pour regarder la position après le dernier coup animé
CACHE_VOIX = os.path.join(RACINE, "cache", "voix")
DUREE_MIN, DUREE_MAX = 45, 60   # durée cible d'une vidéo avec les voix (décision de Brian, 01/12/2026)


def enveloppe(wav):
    """Ouverture de la bouche image par image (0 à 1), d'après le volume de la voix."""
    import wave
    import numpy as np
    with wave.open(wav) as w:
        sr, nc = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    if nc > 1:
        x = x.reshape(-1, nc).mean(axis=1)
    pas = sr // FPS
    n = int(math.ceil(len(x) / pas))
    x = np.pad(x, (0, n * pas - len(x)))
    rms = np.sqrt((x.reshape(n, pas) ** 2).mean(axis=1))
    sonore = rms[rms > 0.01]
    ref = np.percentile(sonore, 90) if len(sonore) else 1.0
    v = np.clip((rms / ref - 0.12) / 0.75, 0, 1)
    return np.convolve(v, [0.25, 0.5, 0.25], mode="same")     # lissage : la bouche ne « claque » pas


def preparer_voix(scenes):
    """Fabrique (ou reprend du cache) la voix de chaque réplique, avec contrôle de l'articulation.
    Renvoie une liste alignée sur scenes : None (pas de réplique) ou un dict
    (wav, duree, score, compris, ok, enveloppe)."""
    import hashlib, json
    import voix as V
    os.makedirs(CACHE_VOIX, exist_ok=True)
    res = []
    for code, txt, *_ in scenes:
        qui = CODES[code][0]
        if not (qui and txt):
            res.append(None)
            continue
        cle = json.dumps([qui, txt, V.PERSOS[qui], V.SEUIL, V.VERSION_CONTROLE], sort_keys=True, ensure_ascii=False)
        nom = hashlib.sha1(cle.encode("utf-8")).hexdigest()[:16]
        wav, info = os.path.join(CACHE_VOIX, nom + ".wav"), os.path.join(CACHE_VOIX, nom + ".json")
        if os.path.exists(wav) and os.path.exists(info):
            with open(info, encoding="utf-8") as f:
                r = json.load(f)
        else:
            r = V.dire_et_verifier(qui, txt, wav)
            with open(info, "w", encoding="utf-8") as f:
                json.dump(r, f, ensure_ascii=False)
        r.update(wav=wav, enveloppe=enveloppe(wav))
        etat = "ok" if r["ok"] else "À VÉRIFIER PAR BRIAN"
        print(f"  voix {qui:3} {r['duree']:4.1f} s  articulation {r['score']:.2f} {etat} : {txt}", flush=True)
        res.append(r)
    return res


def minutage(scenes, voix=None):
    """Nombre d'images de chaque scène. Avec les voix, la durée suit la réplique
    (et laisse le temps de voir les coups animés)."""
    MV, out = 0.55 * RYTHME, []
    for i, (code, txt, dur, pos, moves, *_r) in enumerate(scenes):
        v = voix[i] if voix else None
        if code == "DEFI":
            out.append(int(round(DUREE_DECOMPTE * FPS)))
        elif v:
            s = max(DEBUT_VOIX + v["duree"] + MARGE_VOIX, 0.25 + len(moves) * MV + TENUE_COUPS)
            out.append(int(math.ceil(s * FPS)))
        else:
            out.append(int(round(dur * RYTHME * FPS)))
    return out


# ------------------------------------------------------------------ son

def evenements(scenes, minu=None):
    """Moments des bruitages, calculés avec exactement le même minutage que produire()."""
    minu = minu or minutage(scenes)
    ev, T, MV = [], 0.0, 0.55 * RYTHME
    for (code, txt, dur, pos, moves, hl, red, arrs), frames in zip(scenes, minu):
        if code == "CTA":
            ev.append((T + 0.1, "fin"))
        elif code == "DEFI":
            for s in range(3):
                ev.append((T + 0.03 + s, "decompte"))
            ev.append((T + DUREE_DECOMPTE - 0.08, "top"))
        elif txt:
            ev.append((T + 0.02, "pop"))
        if code == "MS":
            ev.append((T + 0.12, "surprise"))
        b, t_ = dict(pos), 0.25
        for a, c in moves:
            ev.append((T + t_ + MV * 0.85, "prise" if c in b else "coup"))
            b = play(b, (a, c)); t_ += MV
        if arrs:
            nettes = [fl[2] for fl in arrs if len(fl[2]) < 4 or fl[2][3] > 100]   # les flèches pâles restent muettes
            for k, fl in enumerate(arrs):
                if fl[2] in nettes:
                    ev.append((T + t_ + k * ECART_FLECHES, "trait"))
            fin_fl = T + t_ + (len(arrs) - 1) * ECART_FLECHES + APPARITION_FLECHE
            if RED in nettes:
                ev.append((fin_fl, "menace"))
            elif GREEN in nettes:
                ev.append((fin_fl, "ding"))
        T += frames / FPS
    return ev, T


def assembler(scenes, out_dir, mp4, ffmpeg, categorie="OUVERTURE", titre="", musique=True, voix=None, minu=None,
              decalage=0.0):
    """Assemble les images de out_dir en MP4 avec la bande son
    (bruitages + musique de la catégorie + voix, la musique baisse pendant les dialogues).
    decalage : retard du son en secondes (1 image quand la miniature ouvre la vidéo)."""
    import audio, musique as MU
    minu = minu or minutage(scenes, voix)
    ev, duree = evenements(scenes, minu)
    pistes, T, reperes = [], 0.0, {}
    for i, frames in enumerate(minu):
        if voix and voix[i]:
            pistes.append((T + DEBUT_VOIX, voix[i]["wav"], voix[i]["duree"]))
        if scenes[i][0] == "DEFI" and "rebours" not in reperes:
            reperes["rebours"] = (T, T + frames / FPS)
        T += frames / FPS
    wav = os.path.join(out_dir, "bande_son.wav")
    audio.bande_son(ev, duree, wav, musique, categorie, MU.graine(titre), voix=pistes, reperes=reperes)
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out_dir, "f%05d.png"),
                    "-itsoffset", f"{decalage:.4f}", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", mp4], check=True)
    print("vidéo :", mp4)


# ------------------------------------------------------------------ production

def description(texte):
    """Description de publication (TikTok, Instagram…) : ajoute TOUJOURS le crédit des voix,
    exigé par leurs licences. Toute publication doit passer par cette fonction."""
    from voix import CREDIT_VOIX
    texte = texte.rstrip()
    return texte if CREDIT_VOIX in texte else f"{texte}\n\n{CREDIT_VOIX}"


def produire(titre, categorie, scenes, out_dir, mp4=None, ffmpeg=None, voix=True, miniature=None):
    """Écrit une image PNG par trame dans out_dir (comme berger.py).
    voix=True : les personnages parlent (Piper), la durée des scènes suit les répliques
    et la bouche suit la voix. Si mp4 et ffmpeg sont donnés, assemble aussi la vidéo avec le son.
    miniature : réglages de la miniature (voir miniature.py : position, fleches, rouges, accroche,
    partie...). Elle devient la toute première image de la vidéo (couverture par défaut sur TikTok)
    et est aussi enregistrée à côté de la vidéo (<video>_miniature.png).
    Renvoie (nombre d'images, liste des voix ou None)."""
    assert categorie in CATEGORIES, f"catégorie inconnue : {categorie}"
    os.makedirs(out_dir, exist_ok=True)
    V = preparer_voix(scenes) if voix else None
    if V and not all(v["ok"] for v in V if v):
        print("ATTENTION : au moins une réplique est mal articulée, à faire écouter à Brian.")
    minu = minutage(scenes, V)
    total = sum(minu) / FPS
    if total > DUREE_MAX:
        print(f"ATTENTION : vidéo de {total:.0f} s, la cible est {DUREE_MIN}-{DUREE_MAX} s. "
              "Raccourcir les répliques ou découper le sujet en série (REGLES.md).")
    titre_cal = calque_titre(titre, categorie)
    n, T, MV = 0, 0.0, 0.55 * RYTHME
    if miniature:
        import shutil
        from miniature import miniature as faire_miniature
        reglages = dict(miniature)
        position = reglages.pop("position")
        chemin = faire_miniature(titre, categorie, position, os.path.join(out_dir, "miniature.png"), **reglages)
        shutil.copy(chemin, os.path.join(out_dir, f"f{n:05d}.png"))
        if mp4:
            shutil.copy(chemin, os.path.splitext(mp4)[0] + "_miniature.png")
        n += 1
    for i, (code, txt, dur, pos, moves, hl, red, arrs) in enumerate(scenes):
        frames, v = minu[i], (V[i] if V else None)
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
                      arrows=arrs if fin else [], moving=moving,
                      progres=[(tl - done_t - k * ECART_FLECHES) / APPARITION_FLECHE for k in range(len(arrs))])
            if v:                                   # bouche calée sur le volume de la voix
                kv = int(round((tl - DEBUT_VOIX) * FPS))
                bouche = float(v["enveloppe"][kv]) if 0 <= kv < len(v["enveloppe"]) else 0.0
            else:                                   # sans voix : mouvement de bouche imité
                parle = qui is not None and txt and tl < frames / FPS - 0.4
                bouche = _bouche(tg) if parle else 0.0
            personnages(img, code, tg, bouche)
            if code == "CTA":
                ecran_fin(img)
            elif code == "DEFI":
                compte_a_rebours(img, tl)
            elif txt:
                bulle(img, qui, txt, POINTE[qui])
            img.save(os.path.join(out_dir, f"f{n:05d}.png"), compress_level=1)   # compression légère = plus rapide
            n += 1
            if n % 150 == 0:
                print(f"{n} images", flush=True)
        T += frames / FPS
    print("frames", n, "durée", round(n / FPS, 1))
    if mp4 and ffmpeg:
        assembler(scenes, out_dir, mp4, ffmpeg, categorie, titre, voix=V, minu=minu,
                  decalage=1 / FPS if miniature else 0.0)
    return n, V
