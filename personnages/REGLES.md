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
- **Expression « il explique »** : yeux grands ouverts, bouche ouverte quand il parle, patte blanche levée à droite reliée au corps par un bras roux, baguette en bois au bout doré qui accompagne ses mots par de petits mouvements. Le bras a été ajouté par Claude en appliquant la règle n°1 (la patte flottait dans l'original). *(01/12/2026, en attente de validation)*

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
## Flèches et arborescences de coups

**Validées** sur `apercus/fleches_test.mp4` *(01/12/2026, "c'est formidable")*. **Ce style s'applique à toutes les vidéos, toutes catégories confondues**, pas seulement aux ouvertures. Code : `generateur/moteur.py` (section flèches), exemple : `generateur/test_fleches.py`.
- **Style** : flèche épaisse avec contour noir (comme les personnages), départ arrondi, pointe large.
- **Cavalier** : flèche en L, qui choisit automatiquement le côté qui ne croise pas les autres flèches.
- **Animation** : la flèche se trace du départ vers l'arrivée en 0,35 s, après les coups animés. Plusieurs flèches d'une scène arrivent l'une après l'autre (0,3 s d'écart).
- **Couleurs** : rouge = menace ou erreur, vert = bon coup, bleu = option ou idée, orange = attention.
- **Options d'une même position (arborescence)** : flèches bleues numérotées « 1 », « 2 », « 3 », numéro dans une pastille posée sur la case d'arrivée.
- **Exploration d'une branche** : on joue l'option étudiée, les autres options restent visibles **en pâle** avec leur numéro, pour qu'on garde la carte des possibilités en tête.
- **Son** : petit souffle doux à chaque flèche tracée (les flèches pâles restent muettes), puis « ding » (vert) ou « menace » (rouge) une fois à la fin. Validé.

## Miniature

**Validée** sur `apercus/miniature_berger.png` et `apercus/miniature_serie.png` *(01/12/2026, "très bien")*. Code : `generateur/miniature.py`.
- De haut en bas : étiquette de catégorie, **titre en très gros** (blanc, contour noir, 1 ou 2 lignes), **accroche en jaune** (ex. « Mat en 4 coups ! »), **position clé** de la vidéo avec ses flèches, puis les deux personnages avec une expression adaptée au sujet.
- Série : pastille jaune « 1/3 » en haut à droite.
- **Tout l'essentiel dans la zone centrale 3:4** (y de 240 à 1680), car la grille du profil TikTok rogne le haut et le bas. Les pieds des personnages peuvent en sortir, pas leurs visages.
- **Livraison** : la miniature est la toute première image de la vidéo (1/30 s, invisible pour le spectateur, couverture par défaut sur TikTok). Le son est décalé d'une image pour rester synchronisé. Une copie est enregistrée à côté de la vidéo (`<video>_miniature.png`) pour un envoi à Metricool plus tard, possible seulement avec un compte TikTok Business et une chaîne YouTube vérifiée.

## Fond

- **Dégradé net, une teinte par catégorie**, avec des bulles floues qui montent lentement (code : `fond.py`). **Validé.** *(01/12/2026)*
  - OUVERTURE : bleu ciel vers pêche (teinte historique)
  - PRINCIPE : vert menthe vers vert pâle
  - PARTIE CÉLÈBRE : violet vers rose pâle
  - COUP DE GÉNIE : corail vers rose pâle (l'or a été écarté : pas assez de contraste avec le roux de Maître Moustache)
- **Jamais de marron ni de beige** dans le fond : l'échiquier doit ressortir.
- **Mouvement du fond lent et discret** : il ne doit jamais distraire de l'échiquier.
- **Minouche à 82 % de la taille de Maître Moustache.**

## Audio

- **Tout le son est généré par le code** (aucun son téléchargé, aucun droit d'auteur). Code : `generateur/audio.py` et `generateur/musique.py`.
- **Musique : une ambiance par catégorie**, avec une variation tirée au hasard pour chaque vidéo (même titre = même musique). **Les 4 ambiances sont validées** *(01/12/2026, "excellent")* :
  - OUVERTURE : marimba et pizzicato, joyeux
  - PRINCIPE : lo-fi calme (batterie douce, piano électrique, basse)
  - PARTIE CÉLÈBRE : cordes solennelles et pizzicato
  - COUP DE GÉNIE : suspense (pizzicato grave, tic-tac), puis montée vers un final triomphal aux deux tiers de la vidéo
- **Plus de piano systématique** : Brian veut de la variété. *(01/12/2026)*
- **Bruitages** : clac de bois (coup), toc sourd (prise), ding (flèche verte), deux notes graves (flèche rouge), pop (nouvelle bulle), petit son qui monte (Minouche surprise), carillon (écran de fin).
- **Volume** : toutes les ambiances ont le même volume moyen. Quand les voix arriveront, la musique doit baisser pendant les dialogues.

## Voix

- **Voix gratuites Piper.** **Crédit obligatoire dans la description de CHAQUE vidéo**, sans exception : « Voix : synthèse Piper. Minouche : SIWIS (CC BY 4.0). Maître Moustache : UPMC « pierre » (CC BY-SA 4.0). » Le texte est dans `voix.CREDIT_VOIX`, et `moteur.description()` l'ajoute automatiquement. *(consigne de Brian, 01/12/2026)*
- **Minouche** : voix « siwis », réglage « prononcé » (+5 demi-tons). **Choisie par Brian.** *(01/12/2026)*
- **Maître Moustache** : voix « upmc », locuteur « pierre », vitesse 1,05, -1 demi-ton. **Choisie par Brian.** Articulation mesurée 0,67, contre 0,30 pour l'ancienne voix mls n°52, écartée car incompréhensible en fin de dialogue. *(01/12/2026)*
- **Les personnages doivent articuler correctement** : chaque réplique est réécoutée par une reconnaissance vocale (Vosk) et comparée au texte. Sous 75 % de correspondance, elle est refaite plus lentement, puis signalée si ça ne suffit pas. *(consigne de Brian, 01/12/2026)*
- **La notation d'échecs est lue en français parlé** : « 3.Dh5 » est dit « trois, dame ache cinq ». La bulle garde la notation normale.
- **Voix intégrées aux vidéos : validé** sur `apercus/berger_v2_voix.mp4` *(01/12/2026, "c'est top")* :
  - la durée de chaque scène suit la réplique (début 0,3 s après la bulle, 0,5 s de silence après, au moins 1 s pour voir les coups) ;
  - la bouche suit le volume réel de la voix ;
  - la musique descend à 35 % de son volume pendant les dialogues, avec des transitions douces de 0,25 s.
- **Contrôle d'articulation** : « effe » = « f », « 4 » = « quatre » pour la comparaison (évitait de fausses alertes qui ralentissaient les voix). Les répliques encore signalées sur la vidéo test ont été écoutées par Brian et jugées bonnes : le petit modèle Vosk se trompe souvent sur les phrases courtes de Minouche et les suites de coups. *(01/12/2026)*

## Durée et découpage des sujets

- **Avec les voix, les vidéos sont plus longues** (le berger passe d'environ 50 s à 76 s). On ne rogne pas la voix : **ce sont les scripts qui s'adaptent**, avec des répliques plus courtes. *(décision de Brian, 01/12/2026)*
- **Un sujet trop riche est découpé en plusieurs vidéos (série en plusieurs parties)**, par exemple les différentes branches d'une ouverture. *(décision de Brian, 01/12/2026)*
- **Durée cible : 45 à 60 s par vidéo**, voix comprises. Au-delà, raccourcir les répliques ou découper le sujet. *(01/12/2026)*
- **Variantes d'une ouverture** : voir « Catégorie OUVERTURE » (une variante par semaine, nom de la variante dans le titre, sans numéro). La règle ci-dessous ne vaut que pour les autres séries.
- **Séries** : le numéro est dans le titre, par exemple « Partie italienne (1/3) ». À la fin de chaque partie sauf la dernière, Minouche annonce la suite. Les parties sont publiées **des jours qui se suivent**, dans l'ordre. *(01/12/2026)*

## Textes

- **Une réplique trop longue est coupée en deux bulles** plutôt que d'être réduite sur 3 lignes en petit. *(observé sur « Retiens : au début… », 01/12/2026)*

## Catégorie OUVERTURE : expliquer les idées

**Validée** sur `apercus/sicilienne_idees_test.mp4` *(07/12/2026, « parfait »)*. Exemple : `generateur/test_ouverture_idees.py`.
- **Priorité aux idées, pas à la liste des coups** : l'idée principale de l'ouverture (centre, structure de pions), le **plan de chaque camp**, **de quel côté de l'échiquier** chacun attaque et les **coups recherchés**. *(demande de Brian, 07/12/2026)*
- **Les coups de base se jouent à l'écran sans être lus à voix haute** (« Voici la suite la plus jouée. ») : lire 7 coups prenait 12 s.
- **Mise en scène** : cases dorées sur la zone d'attaque, flèches bleues numérotées pour les coups recherchés, un coup typique joué sur l'échiquier, morale qui résume le plan en une phrase.
- Au plus une phrase d'histoire ou d'anecdote.
- **Séries de variantes** : une ouverture riche (ex. la sicilienne) est couverte en plusieurs vidéos, **une variante par semaine**, pas des jours qui se suivent. **Pas de numéro** (« 1/3 ») : le titre donne le nom de l'ouverture et de la variante, ex. « La sicilienne : la Najdorf ». *(décision de Brian, 07/12/2026)*

## Catégorie DÉFI

**Validée** sur `apercus/defi_test.mp4` *(07/12/2026, « c'est pas mal »)*. Code : `generateur/moteur.py` (scène `DEFI`), exemple : `generateur/test_defi.py`.
- **Fond** : bleu nuit vers indigo. **Musique** : jeu télévisé (groove joyeux, tension pendant le compte à rebours, accord de réussite à la révélation). *(choix de Brian)*
- **Compte à rebours 3-2-1** de 3 s, dans la zone de la bulle : l'échiquier reste visible. Anneau jaune qui se vide, bip à chaque chiffre, bip aigu final.
- **Déroulé** : Minouche lance le défi (« Trouveras-tu le coup ? ») → scène `DEFI` → révélation par Maître Moustache (flèche verte) → explication → « Tu l'avais trouvé ? Dis-le en commentaire ! » → écran de fin.
- **Fréquence** : 1 Défi par semaine pour commencer, on mesure avant d'en mettre plus. *(choix de Brian)*
- **De vrais challenges directement** : mats en 2 ou 3, combinaisons, sacrifices, pièges où le coup évident perd. Pas de montée de niveau progressive. *(décision de Brian, 07/12/2026)*
- **L'accroche « défi » reste possible** dans les autres catégories, en plus de la vidéo DÉFI. *(décision de Brian, 07/12/2026)*
- **Explications développées** : expliquer pourquoi la solution marche **et pourquoi les coups tentants mais faux échouent**, en montrant leur réfutation. Analyse faite avec Stockfish en multipv (plusieurs coups candidats). *(demande de Brian, 07/12/2026)*

## En attente de validation
- Minouche : pas encore redessinée
