# Voix des personnages (synthèse Piper, gratuite) + contrôle automatique de l'articulation (Vosk).
#
#   Minouche         : voix « siwis », montée de 5 demi-tons (réglage « prononcé », validé par Brian)
#   Maître Moustache : voix « upmc », locuteur « pierre » (choisie par Brian pour sa bonne articulation)
#
# dire(qui, texte, sortie_wav)  -> durée en secondes
# verifier(wav, texte)          -> (score de 0 à 1, ce que la reconnaissance vocale a compris)
import difflib, json, os, re, subprocess, wave
import numpy as np
from diction import a_prononcer

# Ordinateur de Brian (Windows) ou environnement cloud (Linux, installé par outils/installer_voix.sh)
OUTILS = os.environ.get("OUTILS_ECHECS", r"C:\Users\Brian\OneDrive\Documents\Projets\outils" if os.name == "nt"
                        else "/tmp/outils_echecs")
PIPER = os.path.join(OUTILS, "piper", "piper.exe" if os.name == "nt" else "piper")
VOIX = os.path.join(OUTILS, "piper", "voix")
VOSK = os.path.join(OUTILS, "vosk", "vosk-model-small-fr-0.22")
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")

PERSOS = {
    "min": dict(modele="fr_FR-siwis-medium.onnx", speaker=None, vitesse=0.95, demi_tons=5),
    "mou": dict(modele="fr_FR-upmc-medium.onnx", speaker=1, vitesse=1.05, demi_tons=-1),  # « pierre »
}

# Crédit OBLIGATOIRE (licences CC BY / CC BY-SA) : à mettre dans la description de CHAQUE vidéo.
CREDIT_VOIX = ("Voix : synthèse Piper. Minouche : SIWIS (CC BY 4.0). "
               "Maître Moustache : UPMC « pierre » (CC BY-SA 4.0).")
SEUIL = 0.75        # en dessous : articulation jugée insuffisante, la réplique est signalée
VERSION_CONTROLE = 2  # à augmenter quand le contrôle change : les voix en cache sont alors refaites


def dire(qui, texte, sortie, vitesse=None):
    p = PERSOS[qui]
    brut = sortie + ".brut.wav"
    j = {"text": a_prononcer(texte), "output_file": brut}
    if p["speaker"] is not None:
        j["speaker_id"] = p["speaker"]
    subprocess.run([PIPER, "--model", os.path.join(VOIX, p["modele"]), "--json-input",
                    "--length_scale", str(vitesse or p["vitesse"]), "--sentence_silence", "0.25"],
                   input=json.dumps(j).encode("utf-8"), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    r = 2 ** (p["demi_tons"] / 12)
    filtre = f"asetrate=22050*{r:.4f},aresample=44100,atempo={1 / r:.4f}," if p["demi_tons"] else ""
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", brut, "-af", filtre + "loudnorm=I=-16,aresample=44100",
                    "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", sortie], check=True)
    os.remove(brut)
    with wave.open(sortie) as w:
        return w.getnframes() / w.getframerate()


# ------------------------------------------------------------------ contrôle de l'articulation

_modele = None


# Pour comparer ce qui est dit et ce qui est compris, une même chose écrite de deux façons compte pareil :
# « effe » = « f », « 4 » = « quatre ». Sans ça, de bonnes répliques étaient jugées mal articulées
# et ralenties pour rien.
LETTRES = {"a": "a", "bé": "b", "cé": "c", "dé": "d", "effe": "f", "ef": "f", "gé": "g", "ache": "h", "hache": "h"}


def _mots(t):
    from diction import NOMBRES
    t = t.lower().replace("’", "'")
    t = re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9' -]", " ", t)
    t = t.replace("'", " ").replace("-", " ")
    mots = []
    for m in t.split():
        if m.isdigit():
            mots += NOMBRES.get(m, m).replace("-", " ").split()
        else:
            mots.append(LETTRES.get(m, m))
    return mots


def verifier(wav, texte):
    """La reconnaissance vocale réécoute la réplique ; on compare avec le texte prononcé attendu."""
    global _modele
    from vosk import Model, KaldiRecognizer, SetLogLevel
    SetLogLevel(-1)
    if _modele is None:
        _modele = Model(VOSK)
    tmp = wav + ".16k.wav"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", wav, "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", tmp], check=True)
    with wave.open(tmp) as w:
        rec = KaldiRecognizer(_modele, 16000)
        while True:
            data = w.readframes(4000)
            if not data:
                break
            rec.AcceptWaveform(data)
        compris = json.loads(rec.FinalResult()).get("text", "")
    os.remove(tmp)
    attendu = _mots(a_prononcer(texte))
    entendu = _mots(compris)
    score = difflib.SequenceMatcher(None, attendu, entendu).ratio()
    return score, compris


def dire_et_verifier(qui, texte, sortie):
    """Dit la réplique ; si l'articulation est insuffisante, réessaie plus lentement (2 essais de plus)."""
    base = PERSOS[qui]["vitesse"]
    meilleur = None
    for vit in (base, base * 1.12, base * 1.25):
        duree = dire(qui, texte, sortie, vit)
        score, compris = verifier(sortie, texte)
        if meilleur is None or score > meilleur[0]:
            meilleur = (score, compris, vit, duree)
            os.replace(sortie, sortie + ".best.wav")
        if score >= SEUIL:
            break
    os.replace(sortie + ".best.wav", sortie)
    score, compris, vit, duree = meilleur
    return dict(duree=duree, score=score, compris=compris, vitesse=vit, ok=score >= SEUIL)
