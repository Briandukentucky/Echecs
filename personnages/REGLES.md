# Règles graphiques des personnages (validées par Brian)

Ces règles servent de référence à l'auto-évaluation : tout changement visuel doit les respecter.
Chaque règle vient d'une remarque ou d'une validation de Brian.

## Règles générales

1. **Pas de parties détachées.** Les éléments du corps (oreilles, queue, pattes) doivent paraître attachés au corps : aucun trait de contour visible à la jonction. *(01/12/2026, oreilles de Maître Moustache)*
2. **Les accessoires sont posés, pas flottants.** Un accessoire porté (chapeau, fleur) mord sur la forme qu'il recouvre et projette une petite ombre dessus. *(01/12/2026, chapeau de Maître Moustache)*
3. **Accessoires à taille raisonnable.** Un accessoire ne doit pas dominer la tête du personnage. *(01/12/2026, chapeau jugé trop grand)*

## Maître Moustache

- **Moustache** : épaisse, blanche, avec des boucles enroulées aux extrémités. **Validée, ne plus la modifier.** *(01/12/2026, "sublime")*
- **Chapeau melon** : petit, posé sur le crâne, bord qui recouvre le haut de la tête, ombre rousse foncée dessous. *(01/12/2026)*
- **Oreilles** : base cachée derrière le crâne, bordure rousse autour de l'intérieur rose. *(01/12/2026)*

- **Queue** : arrondie et souple (remplace le zigzag d'origine). **Validée.** *(01/12/2026)*

## Animations souhaitées

- **Queue vivante, comme un vrai chat** : ondulation de la base vers le bout (le bout bouge plus), adaptée à l'émotion : balancement lent au calme, queue dressée en crochet quand il est content, petits battements du bout quand il est agacé ou concentré. *(demande de Brian, 01/12/2026)*

## Animations validées

Validées sur la vidéo test `apercus/moustache_test.mp4` *(01/12/2026, "c'est très bien")* :

- **Respiration** : la tête monte et descend de 4 px, cycle de 3,2 s.
- **Queue** : ondulation de la base vers le bout, amplitude 30 px au bout, cycle d'environ 1,8 s.
- **Clignements** : environ toutes les 2 à 3 s, durée 0,18 s.
- **Parole** : bouche qui s'ouvre de façon irrégulière, comme des syllabes, pendant la réplique ; bouche fermée entre les répliques.
- **Expressions** : neutre (regard mi-clos) et content (yeux plissés, sourire).
- **Texte** : espace insécable avant ? ! : ; pour ne jamais laisser la ponctuation seule sur une ligne.

## Minouche

- **Redessin validé** : pelage duveteux en bosses rondes, grands yeux orange à double anneau, fleur rose, expressions neutre / question / surprise / ravie. *(01/12/2026)*
- **Queue** : petite, touffue, côté gauche (extérieur de l'écran), qui ondule. **Validée.** *(01/12/2026)*
- **Taille à l'écran** : elle paraissait immense à la même échelle que Maître Moustache dans `apercus/scene_test.mp4`. **La réduire dans les prochaines vidéos** : elle doit paraître plus petite que lui (c'est un chaton, lui est le maître). *(01/12/2026)*

## Mise en scène

- **Taille des personnages** : environ 2 fois plus grands que dans les anciennes vidéos (Maître Moustache ≈ 470 px de haut), Minouche plus petite que lui. Surveiller la zone du bas, recouverte par la légende TikTok.
- **Flèches sur l'échiquier (à développer)** : montrer les actions des pièces avec des flèches, et à terme les **arborescences de coups** (plusieurs suites possibles depuis une même position). *(demande de Brian, 01/12/2026)*

## Fond

- **Dégradé net, une teinte par catégorie**, avec des bulles floues qui montent lentement (code : `fond.py`). **Validé.** *(01/12/2026)*
  - OUVERTURE : bleu ciel vers pêche (teinte historique)
  - PRINCIPE : vert menthe vers vert pâle
  - PARTIE CÉLÈBRE : violet vers rose pâle
  - COUP DE GÉNIE : corail vers rose pâle (l'or a été écarté : pas assez de contraste avec le roux de Maître Moustache)
- **Jamais de marron ni de beige** dans le fond : l'échiquier doit ressortir.
- **Mouvement du fond lent et discret** : il ne doit jamais distraire de l'échiquier.
- **Minouche à 82 % de la taille de Maître Moustache.**

## En attente de validation
- Minouche : pas encore redessinée
