# Charte graphique de la série « Maître Moustache & Minouche » (echec.et.kat)

Ces images de référence servent de base à toutes les vidéos. Ne pas changer l'apparence des personnages.

## Personnages
- **Maître Moustache** : chat **roux**, tigré de rayures orange foncé. Il a un chapeau melon noir à ruban rouge, une grande moustache blanche, un nœud papillon rouge, les yeux verts, et parfois une baguette. Il est toujours placé à droite.
- **Minouche** : chaton persan crème, au visage plat, avec une fleur rose sur la tête et les yeux orange. Elle est toujours placée à gauche.

Leurs expressions de référence se trouvent dans les fichiers `tpl_*.png` :

| Fichier | Personnage | Expression |
|---|---|---|
| `tpl_3.5.png` | Minouche | elle pose une question |
| `tpl_33.5.png` | Minouche | surprise |
| `tpl_63.5.png` | Minouche | ravie, avec des étoiles |
| `tpl_9.5.png` | Maître Moustache | il explique, avec sa baguette |
| `tpl_24.5.png` | Maître Moustache | neutre |
| `tpl_66.5.png` | Maître Moustache | content |
| `tpl_70.5.png` | — | écran final « Abonne-toi » |

## Mise en page (identique pour chaque vidéo)
- **En haut** : un cadre blanc qui contient le titre, en gras et centré. Une étiquette rose donne la catégorie : OUVERTURE, PRINCIPE, PARTIE CÉLÈBRE ou COUP DE GÉNIE.
- **Au centre** : l'échiquier, avec un cadre en bois, des cases beige et brun, et les coordonnées affichées.
  - Les coups sont animés.
  - Les cases de départ et d'arrivée sont dorées.
  - Les menaces sont en rouge, les bonnes idées en vert.
- **En bas** : une bulle de dialogue **blanche**, avec le texte en **noir**, et une pointe tournée vers le personnage qui parle.
- **Étiquettes de nom au-dessus des bulles**, dans la couleur du personnage :
  - Minouche : **rose** (252, 92, 160) ;
  - Maître Moustache : **bleu** (31, 95, 191).
- **Fin de vidéo** : un cadre rose « Abonne-toi pour la prochaine leçon ! @echec.et.kat ».
- **Musique** : piano doux.
- **Rythme** : environ 20 % plus rapide que les premières vidéos.
  - Une bulle reste affichée 3,5 à 4,5 secondes.
  - Le déplacement d'une pièce dure environ 0,45 seconde.
  - Le temps gagné sert à ajouter du contenu, en restant entre 55 et 75 secondes au total.
  - Dans `generateur/berger.py`, c'est la constante `RYTHME = 0.8`.

## Outils
- `generateur/berger.py` : modèle de générateur qui applique cette charte. On peut s'en servir de base pour une nouvelle vidéo.
- `generateur/moustache_roux.py` : remet Maître Moustache en roux sur une vidéo ou une image.
- `generateur/etiquette_bleue.py` : passe l'étiquette « Maître Moustache » en bleu sur une vidéo ou une image.
- `r_a.png` et `r_b.png` : images de référence qui servent à reconstituer l'échiquier vide.
