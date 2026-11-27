# Générateur de la vidéo « Le coup du berger » (remplacement du 30/11/2026).
# Réutilise le décor, les personnages et l'échiquier de la vidéo de la série
# (frames de référence extraites des vidéos du dépôt) et dessine le reste.
import sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "charte")  # charte graphique
OUT = sys.argv[2] if len(sys.argv) > 2 else "frames"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
X0, Y0, SQ = 156, 300, 96
LIGHT, DARK = (240, 217, 181), (181, 136, 99)
FILES = "abcdefgh"

def sqxy(s):
    f = FILES.index(s[0]); r = int(s[1])
    return X0 + f*SQ, Y0 + (8-r)*SQ

def T(name): return Image.open(os.path.join(SRC, name)).convert("RGB")

# --- échiquier vide (composé de deux frames de l'étude de Réti) ---
ra, rb = T("r_a.png"), T("r_b.png")
empty = ra.crop((X0, Y0, X0+8*SQ, Y0+8*SQ))
for s in ["a6", "c6", "h5", "h8"]:
    x, y = sqxy(s); empty.paste(rb.crop((x, y, x+SQ, y+SQ)), (x-X0, y-Y0))

# --- pièces (position initiale de la vidéo italienne) ---
start = T("tpl_0.5.png")
def sprite(s, clear_label=False):
    x, y = sqxy(s); tile = start.crop((x, y, x+SQ, y+SQ))
    f = FILES.index(s[0]); r = int(s[1])
    bg = LIGHT if (f+r) % 2 == 0 else DARK
    out = Image.new("RGBA", (SQ, SQ))
    px = tile.load(); po = out.load()
    for j in range(SQ):
        for i in range(SQ):
            c = px[i, j]; d = math.sqrt(sum((a-b)**2 for a, b in zip(c, bg)))
            a = max(0, min(255, int((d-14)*255/40)))
            if clear_label and i >= 76 and j >= 70: a = 0
            if s[0] == "a" and i < 22 and j < 24: a = 0
            po[i, j] = c + (a,)
    return out
SPR = {"bR": sprite("h8"), "bN": sprite("g8"), "bB": sprite("f8"), "bQ": sprite("d8"),
       "bK": sprite("e8"), "bP": sprite("b7"), "wP": sprite("b2"),
       "wR": sprite("h1", True), "wN": sprite("g1", True), "wB": sprite("f1", True),
       "wQ": sprite("d1", True), "wK": sprite("e1", True)}

def initial():
    b = {}
    for i, p in enumerate("RNBQKBNR"):
        b[FILES[i]+"1"] = "w"+p; b[FILES[i]+"8"] = "b"+p
        b[FILES[i]+"2"] = "wP"; b[FILES[i]+"7"] = "bP"
    return b

def ctr(s):
    x, y = sqxy(s); return x+SQ/2, y+SQ/2

def arrow(d, a, b, col):
    (x1, y1), (x2, y2) = ctr(a), ctr(b)
    ang = math.atan2(y2-y1, x2-x1); L = math.hypot(x2-x1, y2-y1)
    hl, hw, w = 40, 26, 11
    ex, ey = x1 + math.cos(ang)*(L-hl), y1 + math.sin(ang)*(L-hl)
    px, py = -math.sin(ang), math.cos(ang)
    d.polygon([(x1+px*w, y1+py*w), (ex+px*w, ey+py*w), (ex-px*w, ey-py*w), (x1-px*w, y1-py*w)], fill=col)
    d.polygon([(ex+px*hw, ey+py*hw), (x2, y2), (ex-px*hw, ey-py*hw)], fill=col)

def draw_board(base, b, hl=(), red=(), arrows=(), moving=None):
    bd = empty.copy().convert("RGBA")
    ov = Image.new("RGBA", bd.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for s in hl:
        x, y = sqxy(s); od.rectangle((x-X0, y-Y0, x-X0+SQ-1, y-Y0+SQ-1), fill=(150, 105, 0, 166))
    for s in red:
        x, y = sqxy(s); od.rectangle((x-X0, y-Y0, x-X0+SQ-1, y-Y0+SQ-1), fill=(220, 40, 40, 150))
    bd = Image.alpha_composite(bd, ov)
    for s, p in b.items():
        x, y = sqxy(s); bd.alpha_composite(SPR[p], (x-X0, y-Y0))
    if moving:
        p, (mx, my) = moving; bd.alpha_composite(SPR[p], (int(mx-X0), int(my-Y0)))
    ar = Image.new("RGBA", bd.size, (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
    for a, c, col in arrows:
        shift = lambda pt: pt
        arrow(ad, a, c, col)
    # flèches dessinées en coordonnées absolues : décaler
    ar2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ad2 = ImageDraw.Draw(ar2)
    for a, c, col in arrows: arrow(ad2, a, c, col)
    bd = Image.alpha_composite(bd, ar2.crop((X0, Y0, X0+8*SQ, Y0+8*SQ)))
    base.paste(bd.convert("RGB"), (X0, Y0))

def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur+" "+w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

# Texte des dialogues : toujours en noir. Étiquettes : Minouche rose, Maître Moustache bleu (déjà dans les images de charte/).
def bubble(img, text, color=(17, 17, 17)):
    d = ImageDraw.Draw(img); box = (66, 1136, 934, 1346)
    d.rectangle(box, fill=(255, 255, 255))
    size = 60
    while True:
        font = ImageFont.truetype(FONT, size); lines = wrap(d, text, font, box[2]-box[0]-30)
        lh = size*1.05
        if lh*len(lines) <= box[3]-box[1]-20: break
        size -= 1
    asc, desc = font.getmetrics(); cx = (box[0]+box[2])/2
    y = (box[1]+box[3])/2 - (lh*(len(lines)-1)+asc+desc)/2
    for l in lines:
        d.text((cx-d.textlength(l, font=font)/2, y), l, font=font, fill=color); y += lh

def title(img, text):
    d = ImageDraw.Draw(img); d.rectangle((78, 176, 1002, 258), fill=(255, 255, 255))
    font = ImageFont.truetype(FONT, 62)
    d.text((540-d.textlength(text, font=font)/2, 186), text, font=font, fill=(17, 17, 17))

TPL = {"MQ": "tpl_3.5.png", "MT": "tpl_9.5.png", "MN": "tpl_24.5.png", "MS": "tpl_33.5.png",
       "MH": "tpl_63.5.png", "MMH": "tpl_66.5.png", "CTA": "tpl_70.5.png"}
TPLI = {k: T(v) for k, v in TPL.items()}

RED, GREEN = (225, 45, 45, 225), (58, 163, 60, 225)
# Scènes : (modèle, texte, durée, position de départ, coups animés, surbrillances finales, rouges, flèches)
P0 = initial()
def play(b, mv):
    b = dict(b); a, c = mv; b[c] = b.pop(a); return b
A1 = [("e2", "e4"), ("e7", "e5"), ("f1", "c4"), ("b8", "c6")]
after2 = P0
for m in A1: after2 = play(after2, m)
after3 = play(after2, ("d1", "h5"))
mat_pre = play(after3, ("g8", "f6"))
mat = play(mat_pre, ("h5", "f7"))
g6 = play(after3, ("g7", "g6"))
qf3 = play(g6, ("h5", "f3"))
final = play(qf3, ("g8", "f6"))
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
# Rythme : depuis le 27/11/2026, les nouvelles vidéos sont ~20 % plus rapides (RYTHME = 0.8).
# La vidéo du berger a été produite avec RYTHME = 1.0 ; mettre 0.8 pour les suivantes et ajouter du contenu.
RYTHME = float(os.environ.get("RYTHME", "0.8"))
os.makedirs(OUT, exist_ok=True)
n = 0; MV = 0.55*RYTHME
for tpl, txt, dur, pos, moves, hl, red, arrs in SC:
    base = TPLI[tpl].copy(); title(base, "Le coup du berger")
    if txt: bubble(base, txt)
    frames = int(round(dur*RYTHME*FPS)); b = dict(pos)
    seq = []
    t = 0.25
    for m in moves: seq.append((t, m)); t += MV
    done_t = t
    for k in range(frames):
        tt = k/FPS; cur = dict(pos); moving = None; lasthl = []
        for (t0, (a, c)) in seq:
            if tt >= t0+MV*0.85: cur = play(cur, (a, c)); lasthl = [a, c]
            elif tt >= t0:
                u = (tt-t0)/(MV*0.85); u = u*u*(3-2*u)
                p = cur.pop(a); (xa, ya), (xc, yc) = sqxy(a), sqxy(c)
                moving = (p, (xa+(xc-xa)*u, ya+(yc-ya)*u)); lasthl = [a]
                break
        fin = tt >= done_t
        img = base.copy()
        draw_board(img, cur, hl=(list(hl) if fin else []) + lasthl, red=red if fin else [],
                   arrows=arrs if fin else [], moving=moving)
        img.save(os.path.join(OUT, f"f{n:05d}.png")); n += 1
print("frames", n, "durée", n/FPS)
