# Contrôle qualité automatique d'une vidéo du moteur v2, d'après personnages/REGLES.md.
#
# Usage : python3 outils/controle_qualite.py generateur/<video>.py <video.mp4> [legende.txt]
#
# Points BLOQUANTS (la vidéo ne doit pas être publiée tant qu'ils échouent) :
#   - durée entre 45 et 60 s ;
#   - miniature en toute première image ;
#   - son présent ;
#   - fichier de moins de 50 Mo ;
#   - aucune bulle de plus de 3 lignes (sinon couper la réplique en deux bulles) ;
#   - crédit des voix présent dans la légende (si la légende est fournie).
# Point À ÉCOUTER (non bloquant, le contrôle Vosk se trompe souvent) :
#   - répliques sous le seuil d'articulation.
# Code de sortie : 0 si tout ce qui est bloquant est bon, 1 sinon.
import importlib.util, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "generateur"))
import moteur as MO                      # noqa: E402
from voix import CREDIT_VOIX             # noqa: E402

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")


def _ffprobe_duree(mp4):
    ffprobe = FFMPEG.replace("ffmpeg", "ffprobe") if "ffmpeg" in os.path.basename(FFMPEG) else "ffprobe"
    try:
        r = subprocess.run([ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                           capture_output=True, text=True, check=True)
        return float(r.stdout.strip())
    except Exception:                    # ffprobe absent : on lit la durée dans la sortie de ffmpeg
        r = subprocess.run([FFMPEG, "-i", mp4], capture_output=True, text=True)
        h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr).groups()
        return int(h) * 3600 + int(m) * 60 + float(s)


def _volume_moyen(mp4):
    r = subprocess.run([FFMPEG, "-i", mp4, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
    return float(m.group(1)) if m else None


def _premiere_image(mp4):
    tmp = os.path.join(tempfile.gettempdir(), "cq_premiere_image.png")
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", mp4, "-frames:v", "1", tmp], check=True)
    return Image.open(tmp).convert("RGB")


def _ecart(a, b):
    a = np.asarray(a.resize((270, 480)), dtype=float)
    b = np.asarray(b.convert("RGB").resize((270, 480)), dtype=float)
    return float(np.abs(a - b).mean())


def _lignes_bulle(texte):
    """Reproduit le calcul de moteur.bulle() : nombre de lignes et taille de police retenues."""
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    x0, y0, x1, y1 = MO.BULLE
    taille = 60
    while True:
        f = MO.police(taille)
        lignes = MO._lignes(d, texte, f, x1 - x0 - 60)
        lh = taille * 1.12
        if (lh * len(lignes) <= (y1 - y0) - 50 and len(lignes) <= 3) or taille <= 36:
            return len(lignes), taille
        taille -= 2


def _charger(script):
    spec = importlib.util.spec_from_file_location("video_a_controler", script)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def controler(script, mp4, legende=None):
    res = []                              # (statut, message) ; statut : OK, ÉCHEC, À ÉCOUTER

    def note(ok, msg, bloquant=True):
        res.append(("OK" if ok else ("ÉCHEC" if bloquant else "À ÉCOUTER"), msg))

    mod = _charger(script)
    duree = _ffprobe_duree(mp4)
    note(MO.DUREE_MIN <= duree <= MO.DUREE_MAX, f"durée {duree:.1f} s (cible {MO.DUREE_MIN} à {MO.DUREE_MAX} s)")

    taille = os.path.getsize(mp4) / 1e6
    note(taille < 50, f"taille {taille:.1f} Mo (maximum 50 Mo)")

    vol = _volume_moyen(mp4)
    note(vol is not None and vol > -40, f"son présent (volume moyen {vol} dB)")

    mini = os.path.splitext(mp4)[0] + "_miniature.png"
    if os.path.exists(mini):
        e = _ecart(_premiere_image(mp4), Image.open(mini))
        note(e < 12, f"miniature en première image (écart {e:.1f})")
    else:
        note(False, f"miniature introuvable : {mini}")

    for code, txt, *_ in mod.SC:
        if txt:
            n, t = _lignes_bulle(txt)
            if n > 3 or t <= 36:
                note(False, f"bulle trop longue ({n} lignes, police {t}) : « {txt} » -> la couper en deux bulles")
    if not any(s == "ÉCHEC" and m.startswith("bulle") for s, m in res):
        note(True, "toutes les bulles tiennent en 3 lignes")

    if legende:
        texte = open(legende, encoding="utf-8").read()
        note(CREDIT_VOIX in texte, "crédit des voix présent dans la légende")

    voix = MO.preparer_voix(mod.SC)      # repris du cache : rapide, déjà calculé pendant la fabrication
    for v, (code, txt, *_) in zip(voix, mod.SC):
        if v and not v["ok"]:
            note(False, f"articulation {v['score']:.2f} : « {txt} »", bloquant=False)
    return res


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__ or "Usage : python3 outils/controle_qualite.py generateur/<video>.py <video.mp4> [legende.txt]")
    res = controler(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print("\nCONTRÔLE QUALITÉ :", os.path.basename(sys.argv[2]))
    for statut, msg in res:
        print(f"  [{statut}] {msg}")
    bloque = any(s == "ÉCHEC" for s, _ in res)
    print("RÉSULTAT :", "À CORRIGER avant publication" if bloque else "publiable")
    sys.exit(1 if bloque else 0)
