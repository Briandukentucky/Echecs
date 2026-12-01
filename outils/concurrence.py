# Veille concurrence : lit le flux public (RSS) de chaque chaîne YouTube de production/concurrents.txt
# et affiche ses dernières vidéos (environ 15) avec les vues, comparées à la moyenne de la chaîne.
# Gratuit, sans compte ni clé : https://www.youtube.com/feeds/videos.xml?channel_id=<id>
#
# Usage : python3 outils/concurrence.py [nombre_de_jours (défaut 28)]
# Limites : environ 15 dernières vidéos par chaîne, vues seulement (ni likes ni commentaires) ;
# les vidéos de moins de 3 jours n'ont pas fini de circuler (marquées « récente »).
import datetime as dt, html, os, re, statistics, sys, urllib.request

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTE = os.path.join(RACINE, "production", "concurrents.txt")


def chaines():
    for ligne in open(LISTE, encoding="utf-8"):
        ligne = ligne.strip()
        if ligne and not ligne.startswith("#"):
            cid, nom, *raison = [p.strip() for p in ligne.split("|")]
            yield cid, nom


def flux(cid):
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        x = r.read().decode("utf-8")
    videos = []
    for e in re.findall(r"<entry>(.*?)</entry>", x, re.S):
        titre = html.unescape(re.search(r"<media:title>(.*?)</media:title>", e, re.S).group(1))
        date = dt.datetime.fromisoformat(re.search(r"<published>(.*?)</published>", e).group(1))
        vues = int((re.search(r'views="(\d+)"', e) or [0, 0])[1])
        lien = re.search(r'<link rel="alternate" href="(.*?)"', e).group(1)
        videos.append((date, vues, titre, lien))
    return videos


def main(jours=28):
    maintenant = dt.datetime.now(dt.timezone.utc)
    erreurs = 0
    for cid, nom in chaines():
        try:
            videos = [v for v in flux(cid) if (maintenant - v[0]).days <= jours]
        except Exception as e:                     # une chaîne en erreur n'arrête pas les autres
            print(f"\n## {nom} : flux inaccessible ({e})")
            erreurs += 1
            continue
        mures = [v[1] for v in videos if (maintenant - v[0]).days >= 3]
        moy = statistics.mean(mures) if mures else 0
        print(f"\n## {nom} : {len(videos)} vidéos sur {jours} jours, moyenne {moy:.0f} vues (vidéos de 3 jours et plus)")
        for date, vues, titre, lien in sorted(videos, key=lambda v: -v[1]):
            age = (maintenant - date).days
            indice = f"x{vues / moy:.1f}" if moy and age >= 3 else "récente"
            print(f"  {date:%d/%m} | {vues:>8} vues | {indice:>7} | {titre}")
    return erreurs


if __name__ == "__main__":
    sys.exit(1 if main(int(sys.argv[1]) if len(sys.argv) > 1 else 28) else 0)
