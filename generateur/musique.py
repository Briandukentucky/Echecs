# Musique de fond générée par le code (aucun son téléchargé, aucun droit d'auteur).
# Une ambiance par catégorie, et des variations tirées au hasard pour chaque vidéo
# (tonalité, tempo, accords, mélodie). Le tirage dépend du titre : même titre = même musique.
#
#   OUVERTURE      : marimba et pizzicato, joyeux
#   PRINCIPE       : lo-fi calme (batterie douce, piano électrique, basse)
#   PARTIE CÉLÈBRE : cordes solennelles et pizzicato
#   COUP DE GÉNIE  : suspense (pizzicato grave, tic-tac), puis montée triomphale
#   DÉFI           : jeu télévisé (basse pulsée, batterie), tension pendant le compte à rebours,
#                    accord de réussite à la révélation
#
# musique(categorie, duree, graine) -> tableau numpy mono 44,1 kHz
import math, zlib
import numpy as np

SR = 44100


def graine(titre):
    return zlib.crc32(titre.encode("utf-8"))


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _t(d):
    return np.arange(int(SR * d)) / SR


def _attaque(t, a):
    return np.minimum(1.0, t / a)


def _relache(t, r):
    return np.clip((t[-1] - t) / r, 0, 1) if len(t) else t


def passe_bas(x, fc):
    """Filtre passe-bas doux (par transformée de Fourier)."""
    if len(x) < 8:
        return x
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / fc) ** 4), len(x))


# ------------------------------------------------------------------ instruments

def marimba(f, d=1.2):
    t = _t(d)
    s = (np.sin(2 * np.pi * f * t) * np.exp(-5 * t) + 0.35 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-22 * t)
         + 0.08 * np.sin(2 * np.pi * 9.2 * f * t) * np.exp(-45 * t))
    return s * _attaque(t, 0.002)


def pizz(f, d=0.6, decay=0.992, seed=0):
    """Corde pincée (algorithme de Karplus-Strong)."""
    N = max(2, int(SR / f))
    n = int(SR * d)
    y = np.zeros(n + N)
    rng = np.random.default_rng(seed)
    y[:N] = passe_bas(rng.uniform(-1, 1, N), 3000)
    k, step = N, N - 1
    while k < n + N - 1:
        e = min(k + step, n + N)
        y[k:e] = decay * 0.5 * (y[k - N:e - N] + y[k - N + 1:e - N + 1])
        k = e
    s = y[:n]
    return s / (np.max(np.abs(s)) or 1) * _relache(_t(d), 0.05)


def piano_elec(f, d=2.0):
    t = _t(d)
    trem = 1 + 0.15 * np.sin(2 * np.pi * 4.5 * t)
    s = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-2 * t)
         + 0.12 * np.sin(2 * np.pi * 7 * f * t) * np.exp(-18 * t))
    return s * np.exp(-1.2 * t) * trem * _attaque(t, 0.01) * _relache(t, 0.2)


def cordes(f, d=3.0):
    t = _t(d)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
    s = np.zeros(len(t))
    for det in (0.997, 1.0, 1.003):                       # trois violons légèrement désaccordés
        ph = 2 * np.pi * f * det * np.cumsum(vib) / SR
        for k in range(1, 9):
            s += np.sin(k * ph) / k
    s = passe_bas(s, 2200)
    return s / 6 * _attaque(t, 0.45) * _relache(t, 0.6)


def basse(f, d=0.9):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-6 * t)
    return s * np.exp(-2.5 * t) * _attaque(t, 0.005) * _relache(t, 0.05)


def cloche(f, d=1.5):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-4 * t)
    return s * np.exp(-3 * t) * _attaque(t, 0.002)


def grosse_caisse(d=0.35):
    t = _t(d)
    f = 45 + 80 * np.exp(-30 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-9 * t)


def caisse_claire(d=0.2, seed=3):
    t = _t(d)
    rng = np.random.default_rng(seed)
    b = passe_bas(rng.normal(0, 1, len(t)), 4500)
    return (0.6 * b + 0.4 * np.sin(2 * np.pi * 190 * t)) * np.exp(-22 * t)


def charleston(d=0.05, seed=4):
    t = _t(d)
    rng = np.random.default_rng(seed)
    b = rng.normal(0, 1, len(t))
    b = b - passe_bas(b, 7000)                              # on ne garde que les aigus
    return b * np.exp(-80 * t)


def tictac(d=0.04):
    t = _t(d)
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-150 * t)


def montee(d=2.0, seed=5):
    """Souffle qui monte (transition vers le final triomphal)."""
    t = _t(d)
    rng = np.random.default_rng(seed)
    b = rng.normal(0, 1, len(t))
    s = passe_bas(b, 1500) * (t / d) ** 2
    return s * _relache(t, 0.03)


# ------------------------------------------------------------------ harmonie

MAJ = [0, 2, 4, 5, 7, 9, 11]
MIN = [0, 2, 3, 5, 7, 8, 10]
A = {  # accords (demi-tons depuis la tonique)
    "I": [0, 4, 7], "ii": [2, 5, 9], "iii": [4, 7, 11], "IV": [5, 9, 12], "V": [7, 11, 14], "vi": [9, 12, 16],
    "I7": [0, 4, 7, 11], "ii7": [2, 5, 9, 12], "iii7": [4, 7, 11, 14], "IV7": [5, 9, 12, 16], "V7": [7, 11, 14, 17], "vi7": [9, 12, 16, 19],
    "i": [0, 3, 7], "iv": [5, 8, 12], "Vm": [7, 11, 14], "VI": [8, 12, 15], "III": [3, 7, 10], "VII": [10, 14, 17],
}
PROGRESSIONS = {
    "OUVERTURE": [["I", "V", "vi", "IV"], ["I", "IV", "V", "IV"], ["I", "vi", "IV", "V"], ["IV", "I", "V", "vi"]],
    "PRINCIPE": [["I7", "vi7", "ii7", "V7"], ["IV7", "iii7", "vi7", "ii7"], ["I7", "IV7", "iii7", "vi7"], ["ii7", "V7", "I7", "vi7"]],
    "PARTIE CÉLÈBRE": [["i", "VI", "III", "VII"], ["i", "iv", "VI", "Vm"], ["i", "VII", "VI", "Vm"], ["i", "iv", "VII", "III"]],
    "SUSPENSE": [["i", "i", "VI", "Vm"], ["i", "VI", "i", "Vm"], ["i", "iv", "i", "Vm"]],
    "TRIOMPHE": [["I", "IV", "V", "I"], ["IV", "V", "I", "I"]],
}


class Piste:
    def __init__(self, duree):
        self.buf = np.zeros(int(SR * (duree + 4)))

    def add(self, t, s, vol):
        k = int(t * SR)
        if k >= len(self.buf) or k < 0:
            return
        e = min(len(self.buf), k + len(s))
        self.buf[k:e] += vol * s[:e - k]


def _melodie(rng, gamme, racine, n, octave=12):
    """Petite marche aléatoire sur la gamme (pas de grands sauts)."""
    deg, notes = rng.integers(0, 7), []
    for _ in range(n):
        deg = int(np.clip(deg + rng.choice([-2, -1, -1, 0, 1, 1, 2]), 0, 9))
        notes.append(racine + octave + gamme[deg % 7] + 12 * (deg // 7))
    return notes


# ------------------------------------------------------------------ ambiances

def _ouverture(p, rng, duree, racine, debut=0.0, fin=None):
    tempo = rng.uniform(100, 116); b = 60 / tempo
    prog = PROGRESSIONS["OUVERTURE"][rng.integers(4)]
    motif = rng.permutation([0, 1, 2, 1, 2, 0, 1, 2])
    fin = fin or duree
    mesure, t = 0, debut
    while t < fin:
        acc = [racine + x for x in A[prog[mesure % 4]]]
        p.add(t, pizz(hz(acc[0] - 24), 0.8, seed=mesure), 0.35)
        p.add(t + 2 * b, pizz(hz(acc[0] - 17), 0.8, seed=mesure + 50), 0.28)
        for i in range(8):
            p.add(t + i * b / 2, marimba(hz(acc[motif[i]])), 0.16)
        if mesure % 2 == 1:
            for i, m in enumerate(_melodie(rng, MAJ, racine, 4)):
                if rng.random() < 0.7:
                    p.add(t + i * b, marimba(hz(m)), 0.2)
        for i in range(4):
            p.add(t + i * b + b / 2, charleston(), 0.05)
        mesure += 1; t += 4 * b
    return t


def _principe(p, rng, duree, racine):
    tempo = rng.uniform(72, 84); b = 60 / tempo
    prog = PROGRESSIONS["PRINCIPE"][rng.integers(4)]
    swing = b * 0.08
    mesure, t = 0, 0.0
    while t < duree:
        acc = [racine + x for x in A[prog[mesure % 4]]]
        for m in acc:
            p.add(t + rng.uniform(0, 0.03), piano_elec(hz(m), 4 * b), 0.09)
        p.add(t, basse(hz(acc[0] - 24), 1.5 * b), 0.35)
        p.add(t + 2.5 * b, basse(hz(acc[0] - 24 + (7 if rng.random() < 0.5 else 12)), b), 0.28)
        p.add(t, grosse_caisse(), 0.35); p.add(t + 2.5 * b, grosse_caisse(), 0.28)
        p.add(t + b, caisse_claire(), 0.14); p.add(t + 3 * b, caisse_claire(), 0.14)
        for i in range(8):
            p.add(t + i * b / 2 + (swing if i % 2 else 0), charleston(), 0.05)
        if mesure % 4 == 3:
            for i, m in enumerate(_melodie(rng, MAJ, racine, 3, 24)):
                p.add(t + (i + 1) * b, piano_elec(hz(m), b * 1.5), 0.06)
        mesure += 1; t += 4 * b


def _partie_celebre(p, rng, duree, racine):
    tempo = rng.uniform(66, 80); b = 60 / tempo
    prog = PROGRESSIONS["PARTIE CÉLÈBRE"][rng.integers(4)]
    mesure, t = 0, 0.0
    while t < duree:
        acc = [racine + x for x in A[prog[mesure % 4]]]
        for m in acc:
            p.add(t, cordes(hz(m - 12), 4 * b + 0.6), 0.10)
        p.add(t, cordes(hz(acc[0] - 24), 4 * b + 0.6), 0.10)
        for i in range(4):
            p.add(t + i * b, pizz(hz(acc[i % 3]), 0.7, seed=i + mesure), 0.18)
        p.add(t, grosse_caisse(0.6), 0.2)
        mesure += 1; t += 4 * b


def _coup_de_genie(p, rng, duree, racine):
    tempo = rng.uniform(96, 108); b = 60 / tempo
    sus = PROGRESSIONS["SUSPENSE"][rng.integers(3)]
    bascule = duree * 0.62                                 # moment où la tension se libère
    mesure, t = 0, 0.0
    while t + 4 * b <= bascule:
        acc = [racine + x for x in A[sus[mesure % 4]]]
        for i in range(8):
            m = acc[0] - 24 if i % 2 == 0 else acc[2] - 24
            p.add(t + i * b / 2, pizz(hz(m), 0.4, decay=0.985, seed=i), 0.25)
        for i in range(4):
            p.add(t + i * b, tictac(), 0.10)
        p.add(t, cordes(hz(acc[0] - 12), 4 * b + 0.5), 0.07)
        mesure += 1; t += 4 * b
    p.add(t - 2.0, montee(2.0), 0.18)
    # final triomphal en majeur, même tonique
    tri = PROGRESSIONS["TRIOMPHE"][rng.integers(2)]
    k = 0
    while t < duree:
        acc = [racine + x for x in A[tri[k % 4]]]
        p.add(t, cordes(hz(acc[0] - 12), 4 * b + 0.6), 0.09)
        for m in acc:
            p.add(t, cordes(hz(m), 4 * b + 0.6), 0.06)
        for i in range(8):
            p.add(t + i * b / 2, marimba(hz(acc[i % 3] + 12)), 0.14)
        p.add(t, cloche(hz(acc[0] + 24)), 0.08)
        p.add(t, pizz(hz(acc[0] - 24), 0.8, seed=k), 0.3)
        k += 1; t += 4 * b


def _groove_defi(p, rng, racine, prog, b, debut, fin, mesure0=0):
    """Groove de jeu télévisé : basse pulsée, batterie, accords piqués, petite mélodie en cloche.
    Rien n'est posé en dehors de [debut, fin[."""
    def add(t, s, vol):
        if debut <= t < fin:
            p.add(t, s, vol)
    mesure, t = mesure0, debut
    while t < fin:
        acc = [racine + x for x in A[prog[mesure % 4]]]
        for i in range(8):                                   # basse en croches, octave sur les temps faibles
            add(t + i * b / 2, basse(hz(acc[0] - 24 + (12 if i % 2 else 0)), b / 2), 0.30)
        for i in (0, 2):
            add(t + i * b, grosse_caisse(), 0.32)
        for i in (1, 3):
            add(t + i * b, caisse_claire(), 0.16)
        for i in range(8):
            add(t + i * b / 2, charleston(), 0.05)
        for i in (0.5, 1.5, 2.5, 3.5):                       # accords piqués à contretemps
            for m in acc:
                add(t + i * b, marimba(hz(m + 12), 0.4), 0.07)
        if mesure % 2 == 1:
            for i, m in enumerate(_melodie(rng, MAJ, racine, 4, 24)):
                if rng.random() < 0.75:
                    add(t + i * b, cloche(hz(m), 0.8), 0.06)
        mesure += 1; t += 4 * b
    return mesure


def _defi(p, rng, duree, racine, rebours=None):
    """DÉFI : groove joyeux, puis tension pendant le compte à rebours (basse qui pulse, tic-tac,
    accord suspendu, souffle qui monte), accord de réussite à la révélation, et le groove repart."""
    tempo = rng.uniform(112, 124); b = 60 / tempo
    prog = PROGRESSIONS["OUVERTURE"][rng.integers(4)]
    t0, t1 = rebours or (duree * 0.2, duree * 0.2 + 3.0)
    m = _groove_defi(p, rng, racine, prog, b, 0.0, t0)
    # tension : accord de dominante tenu, pulsation grave qui accélère, tic-tac
    acc_v = [racine + x for x in A["V"]]
    for x in acc_v:
        p.add(t0, cordes(hz(x - 12), t1 - t0 + 0.3), 0.08)
    t, pas = t0, 0.5
    while t < t1 - 0.05:
        p.add(t, basse(hz(acc_v[0] - 24), 0.3), 0.35)
        p.add(t, tictac(), 0.10)
        t += pas; pas = max(0.18, pas * 0.86)
    p.add(t1 - 1.5, montee(1.5), 0.16)
    # réussite : accord majeur éclatant + arpège rapide
    acc_i = [racine + x for x in A["I"]]
    p.add(t1, grosse_caisse(0.6), 0.45)
    for x in acc_i:
        p.add(t1, cordes(hz(x), 2.0), 0.10)
    for i, x in enumerate(acc_i + [acc_i[0] + 12]):
        p.add(t1 + i * 0.07, marimba(hz(x + 12)), 0.18)
    p.add(t1 + 0.28, cloche(hz(acc_i[0] + 24), 1.5), 0.12)
    _groove_defi(p, rng, racine, prog, b, t1 + 4 * b, duree, m)


def musique(categorie, duree, seed=0, reperes=None):
    """reperes : moments clés de la vidéo, ex. {"rebours": (début, fin)} pour la catégorie DÉFI."""
    rng = np.random.default_rng(seed)
    p = Piste(duree)
    reperes = reperes or {}
    if categorie == "DÉFI":
        racine = 60 + int(rng.integers(-3, 4)); _defi(p, rng, duree, racine, reperes.get("rebours"))
    elif categorie == "PRINCIPE":
        racine = 60 + int(rng.integers(-4, 3)); _principe(p, rng, duree, racine)
    elif categorie == "PARTIE CÉLÈBRE":
        racine = 57 + int(rng.integers(-3, 4)); _partie_celebre(p, rng, duree, racine)
    elif categorie == "COUP DE GÉNIE":
        racine = 57 + int(rng.integers(-3, 4)); _coup_de_genie(p, rng, duree, racine)
    else:
        racine = 60 + int(rng.integers(-3, 5)); _ouverture(p, rng, duree, racine)
    s = p.buf[:int(SR * duree)]
    rms = np.sqrt(np.mean(s ** 2)) or 1
    s = s * (0.05 / rms)                                   # même volume moyen pour toutes les ambiances
    fondu = int(SR * 1.5)
    s[-fondu:] *= np.linspace(1, 0, fondu)
    return s
