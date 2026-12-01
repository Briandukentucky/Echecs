# Vidéo test (8 s) : Maître Moustache animé (respiration, clignement, parole, queue, sourire).
# Usage : python test_video.py <dossier_images_temporaire> <chemin_ffmpeg>
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import moustache as M

W, H, FPS, DUREE = 1080, 1920, 30, 8.0
TMP = sys.argv[1]
FFMPEG = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "apercus", "moustache_test.mp4")
FONT = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 64)

# Répliques : (début, fin, texte)
REPLIQUES = [(0.6, 3.6, "Bonjour ! Je suis Maître Moustache."),
             (4.2, 6.2, "Prêt pour ta leçon d'échecs ?")]
CLIGNEMENTS = [1.8, 4.0, 6.9]


def fond():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        u = y / (H - 1)
        c = tuple(int(a + (b - a) * u) for a, b in zip((122, 196, 250), (250, 214, 172)))
        d.line([(0, y), (W, y)], fill=c)
    return img


FOND = fond()


def bulle(img, texte):
    d = ImageDraw.Draw(img)
    box = (90, 360, 990, 640)
    d.rounded_rectangle(box, radius=40, fill=(255, 255, 255), outline=(22, 20, 22), width=7)
    d.polygon([(560, 634), (640, 634), (590, 740)], fill=(255, 255, 255))
    d.line([(560, 640), (590, 740), (640, 640)], fill=(22, 20, 22), width=7)
    # étiquette de nom
    d.rounded_rectangle((120, 320, 560, 392), radius=24, fill=(31, 95, 191), outline=(22, 20, 22), width=5)
    f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 44)
    d.text((340 - d.textlength("Maître Moustache", font=f) / 2, 330), "Maître Moustache", font=f, fill=(255, 255, 255))
    # espace insécable avant ? ! : ; pour ne jamais laisser la ponctuation seule sur une ligne
    for p in "?!:;":
        texte = texte.replace(" " + p, " " + p)
    mots, lignes, cur = texte.split(" "), [], ""
    for m in mots:
        t = (cur + " " + m).strip()
        if d.textlength(t, font=FONT) <= box[2] - box[0] - 60:
            cur = t
        else:
            lignes.append(cur); cur = m
    lignes.append(cur)
    y = (box[1] + box[3]) / 2 - len(lignes) * 72 / 2
    for l in lignes:
        d.text((540 - d.textlength(l, font=FONT) / 2, y), l, font=FONT, fill=(17, 17, 17)); y += 72


def etat(t):
    souffle = math.sin(2 * math.pi * t / 3.2)
    cl = 0.0
    for t0 in CLIGNEMENTS:
        u = abs(t - t0) / 0.09
        if u < 1:
            cl = max(cl, 1 - u)
    bouche, texte = 0.0, None
    for a, b, txt in REPLIQUES:
        if a <= t <= b:
            texte = txt
            # syllabes : ouverture irrégulière de la bouche
            bouche = max(0.0, 0.55 * math.sin(2 * math.pi * 4.2 * t) + 0.35 * math.sin(2 * math.pi * 6.7 * t + 1) + 0.25)
            bouche = min(1.0, bouche)
        elif b < t < b + 0.6:
            texte = txt   # la bulle reste un instant après la réplique
    expr = "content" if t >= 6.5 else "neutre"
    return dict(expression=expr, clignement=cl, bouche=bouche, souffle=souffle, t=t), texte


os.makedirs(TMP, exist_ok=True)
n = int(DUREE * FPS)
for k in range(n):
    t = k / FPS
    kw, texte = etat(t)
    perso = M.render(**kw).resize((int(M.W * 1.25), int(M.H * 1.25)), Image.LANCZOS)
    img = FOND.copy()
    img.paste(perso, ((W - perso.width) // 2 + 40, 760), perso)
    if texte:
        bulle(img, texte)
    img.save(os.path.join(TMP, f"f{k:04d}.png"))
    if k % 30 == 0:
        print(f"{k}/{n} images", flush=True)

subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(TMP, "f%04d.png"),
                "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", OUT], check=True)
print("vidéo :", OUT)
