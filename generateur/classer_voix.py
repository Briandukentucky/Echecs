# Classe les voix masculines « mls » selon leur articulation, mesurée par la reconnaissance vocale.
# Usage : python classer_voix.py <dossier_temporaire>
import json, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voix
from diction import a_prononcer

TMP = sys.argv[1]
os.makedirs(TMP, exist_ok=True)
PHRASES = [
    "Le coup du berger, c'est un mat très rapide qui vise la case f7. Regarde !",
    "Erreur ! 4.Dxf7 échec et mat. Le fou c4 protège la dame.",
    "4...Cf6 ! Le cavalier bloque la dame et se développe.",
    "La dame recule en f3… et vise encore f7.",
]
MODELE = os.path.join(voix.VOIX, "fr_FR-mls-medium.onnx")


def hauteur(path):
    with wave.open(path) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
    fr, hop, vals = int(0.04 * sr), int(0.01 * sr), []
    for k in range(0, len(x) - fr, hop):
        s = x[k:k + fr]
        if np.sqrt(np.mean(s ** 2)) < 600:
            continue
        s = s - s.mean(); ac = np.correlate(s, s, "full")[fr - 1:]
        lo, hi = int(sr / 320), int(sr / 60); lag = lo + np.argmax(ac[lo:hi])
        if ac[lag] > 0.45 * ac[0]:
            vals.append(sr / lag)
    return float(np.median(vals)) if len(vals) > 20 else 0.0


# 1. toutes les voix disent les 4 phrases (un seul lancement de Piper)
lignes = []
for sp in range(125):
    for k, ph in enumerate(PHRASES):
        lignes.append(json.dumps({"text": a_prononcer(ph), "speaker_id": sp, "output_file": os.path.join(TMP, f"v{sp:03d}_{k}.wav")}))
subprocess.run([voix.PIPER, "--model", MODELE, "--json-input", "--sentence_silence", "0.25"],
               input="\n".join(lignes).encode("utf-8"), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 2. on garde les voix graves (hommes) et on mesure l'articulation
res = []
for sp in range(125):
    h = hauteur(os.path.join(TMP, f"v{sp:03d}_0.wav"))
    if not (0 < h < 150):
        continue
    scores = [voix.verifier(os.path.join(TMP, f"v{sp:03d}_{k}.wav"), ph)[0] for k, ph in enumerate(PHRASES)]
    res.append((sp, h, float(np.mean(scores)), min(scores)))
res.sort(key=lambda r: -r[2])
print("voix | hauteur Hz | articulation moyenne | pire phrase")
for sp, h, moy, pire in res[:12]:
    print(f"{sp:3d} | {h:5.0f} | {moy:.2f} | {pire:.2f}")
r52 = [r for r in res if r[0] == 52]
if r52:
    print("pour comparaison, voix 52 :", f"{r52[0][2]:.2f}", "rang", res.index(r52[0]) + 1, "/", len(res))
