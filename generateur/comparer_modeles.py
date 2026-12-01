# Compare l'articulation de plusieurs modèles de voix Piper sur les phrases difficiles.
# Usage : python comparer_modeles.py <dossier_temporaire>
import json, os, subprocess, sys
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
BASE = "https://huggingface.co/rhasspy/piper-voices/resolve"
MODELES = [  # (nom affiché, fichier, chemin, révision, speaker)
    ("siwis (Minouche, référence)", "fr_FR-siwis-medium", "siwis/medium", "v1.0.0", None),
    ("upmc pierre", "fr_FR-upmc-medium", "upmc/medium", "v1.0.0", 1),
    ("upmc jessica", "fr_FR-upmc-medium", "upmc/medium", "v1.0.0", 0),
    ("gilles", "fr_FR-gilles-low", "gilles/low", "v1.0.0", None),
    ("tom", "fr_FR-tom-medium", "tom/medium", "main", None),
    ("mls n°38 (meilleure mls)", "fr_FR-mls-medium", "mls/medium", "main", 38),
]
for nom, fic, chemin, rev, sp in MODELES:
    onnx = os.path.join(voix.VOIX, fic + ".onnx")
    if not os.path.exists(onnx):
        for ext in (".onnx", ".onnx.json"):
            subprocess.run(["curl.exe", "-sL", "-o", onnx.replace(".onnx", ext),
                            f"{BASE}/{rev}/fr/fr_FR/{chemin}/{fic}{ext}"], check=True)
    scores = []
    for k, ph in enumerate(PHRASES):
        wav = os.path.join(TMP, f"{fic}_{sp}_{k}.wav")
        j = {"text": a_prononcer(ph), "output_file": wav}
        if sp is not None:
            j["speaker_id"] = sp
        r = subprocess.run([voix.PIPER, "--model", onnx, "--json-input", "--sentence_silence", "0.25"],
                           input=json.dumps(j).encode("utf-8"), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode != 0 or not os.path.exists(wav):
            scores = None
            break
        scores.append(voix.verifier(wav, ph)[0])
    if scores is None:
        print(f"{nom:30s} : incompatible avec cette version de Piper")
    else:
        print(f"{nom:30s} : articulation moyenne {np.mean(scores):.2f} (pire phrase {min(scores):.2f})")
