# Charte de la série « Maître Moustache & Minouche » (echec.et.kat) : moteur v2

**La référence complète et à jour est `personnages/REGLES.md`** (règles validées par Brian, une par une).
Ce fichier en donne le résumé. En cas de doute, REGLES.md fait foi.

## Fabriquer une vidéo

- Copier `generateur/modele_v2.py` (un fichier par vidéo dans `generateur/`) et changer seulement : `TITRE`, `CATEGORIE`, la liste des scènes `SC` et les réglages `MINIATURE`.
- Lancer : `python3 generateur/<video>.py <dossier_images> <video.mp4> <ffmpeg>`.
- Le moteur (`generateur/moteur.py`) fait tout le reste : fond, titre, échiquier, flèches animées, personnages animés, voix, bouche synchronisée, musique de la catégorie, bruitages, miniature en première image.
- **Ne jamais redessiner les personnages, ni modifier le moteur, les voix ou la musique** pour une vidéo : ces éléments sont validés par Brian.
- Pour la description de publication, passer par `moteur.description(texte)` : elle ajoute le crédit des voix, obligatoire.

## Scènes

`(code, texte, durée, position, coups animés, cases dorées, cases rouges, flèches)`
- codes : `MQ` Minouche pose une question, `MS` Minouche surprise, `MH` Minouche ravie, `MT` Maître Moustache explique (baguette), `MN` Maître Moustache neutre, `MMH` Maître Moustache content, `CTA` écran de fin, `DEFI` compte à rebours 3-2-1 (3 s fixes, texte `None`, catégorie DÉFI, exemple `generateur/test_defi.py`).
- La durée indiquée ne sert que sans voix : avec les voix, chaque scène dure le temps de la réplique.
- Flèches : `(départ, arrivée, couleur)` ou `(départ, arrivée, couleur, "1")`. Couleurs : `RED` menace ou erreur, `GREEN` bon coup, `BLEU_F` option ou idée, `ORANGE` attention, `pale(couleur)` option déjà vue. Exemple d'arborescence : `generateur/test_fleches.py`.

## Format

- **45 à 60 secondes** par vidéo, voix comprises. Trop long : raccourcir les répliques ou découper le sujet en série.
- **Ouvertures** : expliquer les idées (plan et côté d'attaque de chaque camp, coups recherchés), coups de base joués sans être lus. Variantes d'une ouverture riche : une par semaine, nom de la variante dans le titre, sans numéro (ex. « La sicilienne : la Najdorf »). Exemple : `generateur/test_ouverture_idees.py`.
- **Autres séries** : numéro dans le titre, ex. « Partie italienne (1/3) », pastille « 1/3 » sur la miniature (`partie="1/3"`). Minouche annonce la suite à la fin de chaque partie sauf la dernière. Parties publiées des jours qui se suivent, dans l'ordre.
- Une réplique trop longue est coupée en deux bulles (3 lignes maximum).
- Chaque vidéo commence par Minouche : « Maître Moustache, Maître Moustache, comment… » suivi de la question du jour.
- MP4 H.264 + AAC, 1080x1920, 30 fps.

## Personnages (ne jamais changer leur apparence)

- **Maître Moustache** : chat roux tigré, chapeau melon noir à ruban rouge, grande moustache blanche, nœud papillon rouge, yeux verts, baguette quand il explique. À droite. Étiquette de nom bleue (31, 95, 191). Voix Piper « upmc », locuteur « pierre ».
- **Minouche** : chaton persan crème, fleur rose, yeux orange, à 82 % de la taille de Maître Moustache. À gauche. Étiquette de nom rose (252, 92, 160). Voix Piper « siwis », réglage « prononcé ».

## Anciens fichiers

`generateur/berger.py`, `moustache_roux.py`, `etiquette_bleue.py` et les images `tpl_*.png` appartiennent à l'ancien système. Ils ne servent plus pour les nouvelles vidéos. Les images `r_a.png`, `r_b.png` et `tpl_0.5.png` restent utilisées par le moteur v2 pour l'échiquier et les pièces : ne pas les supprimer.
