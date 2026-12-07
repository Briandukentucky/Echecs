# Bande son des vidéos echec.et.kat : bruitages + musique + voix, entièrement générés par le code
# (aucun son téléchargé, aucun droit d'auteur). La musique baisse pendant les dialogues.
#
# bande_son(evenements, duree, chemin_wav) écrit un WAV stéréo 44,1 kHz.
# evenements : liste de (temps_en_secondes, type) avec type parmi :
#   "coup", "prise", "ding", "menace", "pop", "surprise", "fin", "trait", "decompte", "top"
import math, wave
import numpy as np

SR = 44100


def _t(d):
    return np.arange(int(SR * d)) / SR


def _env(n, attaque=0.004, decay=8.0):
    t = np.arange(n) / SR
    a = np.minimum(1.0, t / attaque)
    return a * np.exp(-decay * t)


# ------------------------------------------------------------------ bruitages

def son_coup():
    """Pièce de bois posée sur l'échiquier : clic bref + petite résonance."""
    rng = np.random.default_rng(1)
    t = _t(0.09)
    bruit = rng.normal(0, 1, len(t)) * np.exp(-90 * t)
    ton = 0.6 * np.sin(2 * np.pi * 950 * t) * np.exp(-55 * t) + 0.3 * np.sin(2 * np.pi * 1900 * t) * np.exp(-70 * t)
    return 0.35 * (0.5 * bruit + ton)


def son_prise():
    """Prise : choc plus sourd et plus long."""
    rng = np.random.default_rng(2)
    t = _t(0.16)
    bruit = rng.normal(0, 1, len(t)) * np.exp(-60 * t)
    ton = np.sin(2 * np.pi * 420 * t) * np.exp(-28 * t) + 0.4 * np.sin(2 * np.pi * 840 * t) * np.exp(-40 * t)
    return 0.4 * (0.4 * bruit + ton)


def _cloche(f, d=0.9, vol=0.25):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-3 * t) + 0.2 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-6 * t)
    return vol * s * _env(len(t), 0.003, 4.0)


def son_ding():
    """Bonne idée (flèche verte) : ding clair."""
    return _cloche(1318.5, 0.9, 0.22)


def son_menace():
    """Menace (flèche rouge) : deux notes graves descendantes."""
    a = _cloche(330, 0.35, 0.22)
    b = _cloche(262, 0.6, 0.22)
    out = np.zeros(len(a) // 2 + len(b))
    out[:len(a)] += a
    out[len(a) // 2:] += b
    return out


def son_pop():
    """Apparition d'une bulle : pop discret."""
    t = _t(0.07)
    f = 700 - 3500 * t
    return 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-45 * t)


def son_surprise():
    """Minouche surprise : petit glissando qui monte."""
    t = _t(0.28)
    f = 500 + 1400 * (t / t[-1]) ** 2
    return 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, (t[-1] - t) / 0.06) * np.minimum(1, t / 0.01)


def son_fin():
    """Écran de fin : carillon joyeux do-mi-sol-do."""
    notes = [523.25, 659.25, 783.99, 1046.5]
    out = np.zeros(int(SR * 1.6))
    for i, f in enumerate(notes):
        c = _cloche(f, 1.0, 0.16)
        k = int(i * 0.12 * SR)
        out[k:k + len(c)] += c[:len(out) - k]
    return out


def son_trait():
    """Flèche qui se trace : petit souffle doux qui glisse vers l'aigu."""
    rng = np.random.default_rng(3)
    t = _t(0.3)
    bruit = rng.normal(0, 1, len(t))
    # filtre passe-bande glissant, fait simplement : bruit modulé par une sinusoïde qui monte
    f = 600 + 1800 * (t / t[-1])
    s = bruit * np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.minimum(1, t / 0.05) * np.minimum(1, (t[-1] - t) / 0.12)
    return 0.05 * s * env


def _bip(f, d):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    return 0.16 * s * np.minimum(1, t / 0.005) * np.minimum(1, (t[-1] - t) / 0.03)


def son_decompte():
    """Compte à rebours du DÉFI : bip court de jeu télévisé (3, 2, 1)."""
    return _bip(880, 0.16)


def son_top():
    """Fin du compte à rebours : bip plus aigu et plus long (« top ! »)."""
    return _bip(1760, 0.35)


SONS = {"coup": son_coup, "prise": son_prise, "ding": son_ding, "menace": son_menace,
        "pop": son_pop, "surprise": son_surprise, "fin": son_fin, "trait": son_trait,
        "decompte": son_decompte, "top": son_top}


# ------------------------------------------------------------------ piano doux

def _note_piano(f, d, vol):
    t = _t(d)
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-(1.2 + 0.8 * k) * t) for k, a in ((1, 1.0), (2, 0.45), (3, 0.2), (4, 0.08)))
    return vol * s * np.minimum(1, t / 0.006) * np.minimum(1, (d - t) / 0.08)


def piano(duree, vol=0.06):
    """Accords arpégés doux (do - la mineur - fa - sol), en boucle sur toute la durée."""
    accords = [[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]]
    out = np.zeros(int(SR * (duree + 3)))
    pas = 0.5                                  # une note toutes les 0,5 s
    i, t = 0, 0.0
    while t < duree:
        acc = accords[(i // 8) % 4]
        motif = [0, 1, 2, 1, 0, 1, 2, 1]
        f = acc[motif[i % 8]] * (2 if i % 8 in (2, 6) else 1)
        n = _note_piano(f, 1.8, vol)
        k = int(t * SR)
        out[k:k + len(n)] += n
        if i % 8 == 0:                         # basse au début de chaque accord
            b = _note_piano(acc[0] / 2, 3.5, vol * 0.9)
            out[k:k + len(b)] += b[:len(out) - k]
        i += 1
        t += pas
    out = out[:int(SR * duree)]
    fondu = int(SR * 1.5)
    out[-fondu:] *= np.linspace(1, 0, fondu)   # fondu de sortie
    return out


# ------------------------------------------------------------------ mixage

ATTENUATION = 0.35     # pendant les dialogues, la musique descend à 35 % de son volume (environ -9 dB)
VOL_VOIX = 0.9


def _lire_wav(chemin):
    """WAV 16 bits -> signal mono 44,1 kHz entre -1 et 1."""
    with wave.open(chemin) as w:
        nc, sr = w.getnchannels(), w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    if nc > 1:
        x = x.reshape(-1, nc).mean(axis=1)
    assert sr == SR, f"fréquence inattendue {sr} pour {chemin}"
    return x


def courbe_musique(voix, n):
    """Volume de la musique (1 = normal) : baisse en douceur autour de chaque réplique."""
    masque = np.zeros(n)
    for t, _, d in voix:
        masque[max(0, int((t - 0.15) * SR)):max(0, int((t + d + 0.2) * SR))] = 1.0
    k = int(0.25 * SR)                         # transitions de 0,25 s, pas de coupure brutale
    c = np.concatenate([[0], np.cumsum(np.pad(masque, (k // 2, k - k // 2), mode="edge"))])
    lisse = (c[k:] - c[:-k])[:n] / k
    return 1 - (1 - ATTENUATION) * lisse


def bande_son(evenements, duree, chemin_wav, musique=True, categorie="OUVERTURE", graine=0, voix=(), reperes=None):
    """voix : liste de (début en secondes, chemin du WAV, durée).
    reperes : moments clés transmis à la musique (ex. compte à rebours du DÉFI)."""
    mix = np.zeros(int(SR * duree) + SR)
    if musique:
        import musique as MU
        p = MU.musique(categorie, duree, graine, reperes)[:len(mix)]
        if voix:
            p = p * courbe_musique(voix, len(p))
        mix[:len(p)] += p
    for t, chemin, _ in voix:
        s = VOL_VOIX * _lire_wav(chemin)
        k = int(t * SR)
        if k < len(mix):
            mix[k:k + len(s)] += s[:len(mix) - k]
    for t, typ in evenements:
        s = SONS[typ]()
        k = int(t * SR)
        if k < len(mix):
            mix[k:k + len(s)] += s[:len(mix) - k]
    mix = mix[:int(SR * duree)]
    pic = np.max(np.abs(mix)) or 1
    if pic > 0.95:
        mix *= 0.95 / pic                      # pas de saturation
    stereo = np.repeat((mix * 32767).astype(np.int16)[:, None], 2, axis=1)
    with wave.open(chemin_wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(stereo.tobytes())
    return chemin_wav
