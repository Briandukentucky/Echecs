# CLAUDE.md : projet échecs « echec.et.kat »

Ce fichier est chargé quand une session Claude Code est ouverte dans ce dossier.
(Le profil global de Brian, la langue française et le style de réponse se chargent déjà partout.)

> **Tâche cloud « Vidéos échecs hebdo » (dimanche)** : si tu es cette tâche, suis ton propre prompt de production. Les règles « travail local » ci-dessous concernent les sessions de développement sur l'ordinateur de Brian.

---

## Le projet

Vidéos courtes d'échecs (TikTok @echec.et.kat et YouTube Shorts) avec deux personnages : **Minouche**, chaton curieux qui pose les questions, et **Maître Moustache**, vieux chat qui explique.
- **Production** : tâche cloud chaque dimanche à 17h40, 6 vidéos par semaine, publication via Metricool du lundi au samedi à 18h00.
- **Dépôt GitHub** : `Briandukentucky/Echecs` (branche main). Ce dossier en est la copie de travail locale.
- **Documentation complète** : fiche Claude Docs https://claude.ai/artifact/RDH4fDZF4CB12M1W3jTCxa

## Règles de travail (non négociables)

1. **Tout se fait en local.** Rien n'est envoyé sur GitHub (`git push`) sans l'accord explicite de Brian : GitHub alimente directement la production du dimanche.
2. **Ne jamais modifier la tâche du dimanche** (prompt, horaire) sans l'accord de Brian.
3. **Respecter `personnages/REGLES.md`.** C'est la référence validée par Brian pour les personnages, fonds, audio, voix et textes. Chaque nouvelle validation ou remarque de Brian y devient une règle datée.
4. **Crédit des voix obligatoire** dans la description de chaque vidéo : passer par `moteur.description()` (texte dans `voix.CREDIT_VOIX`).
5. **Articulation** : chaque réplique doit passer la vérification Vosk (seuil 0,75), sinon être refaite plus lentement ou signalée à Brian.
6. **Montrer avant d'imposer** : tout changement visible ou audible est d'abord présenté à Brian (aperçu dans `personnages/apercus/`), jusqu'à ce que l'auto-évaluation soit en place.
7. **Sauvegardes** avec /commit, après validation de Brian. Jamais de commande destructive.

## Organisation des fichiers

| Dossier / fichier | Contenu |
|---|---|
| `charte/` | Charte et modèles utilisés par la production actuelle |
| `generateur/` | Générateur Python. Nouveau moteur : `moteur.py` (images), `audio.py` (bruitages), `musique.py` (ambiances), `voix.py` (Piper + Vosk), `diction.py` (notation lue en français) |
| `personnages/` | Dessin des personnages (`moustache.py`, `minouche.py`, `fond.py`), `REGLES.md`, aperçus de test dans `apercus/` |
| `verifications/` | Comptes rendus de vérification des vidéos |
| `outils/` | Stockfish et outils de vérification |
| `journal-sujets.txt` | Sujets déjà traités (éviter les doublons) |

## Outils installés sur l'ordinateur

- **Python** avec Pillow et numpy
- **ffmpeg** : `%LOCALAPPDATA%\Microsoft\WinGet\Links\ffmpeg.exe` (variable `FFMPEG`)
- **Piper** (voix) et **Vosk** (reconnaissance vocale) dans `C:\Users\Brian\OneDrive\Documents\Projets\outils` (variable `OUTILS_ECHECS`)
- Voix : Minouche `fr_FR-siwis-medium` (révision v1.0.0 obligatoire), Maître Moustache `fr_FR-upmc-medium`, locuteur « pierre »

## Où on en est

Refonte graphique et audio en cours. Fait : personnages redessinés et animés, fonds par catégorie, moteur v2, musique et bruitages, voix intégrées (bouche synchronisée, musique atténuée), miniature automatique, flèches animées et arborescences de coups (options numérotées, branches en pâle).
Règles de format : 45 à 60 s par vidéo, sujets riches découpés en séries « (1/3) » publiées des jours qui se suivent (voir REGLES.md).
**Production du dimanche basculée sur le moteur v2 le 01/12/2026** (accord de Brian), première production le 06/12. **Seule consigne en vigueur : `production/consigne_dimanche.txt`** (la tâche cloud la lit à chaque lancement depuis le 02/12/2026). Archives, à ne PAS appliquer : `production/consigne_dimanche_v2.txt` et `production/consigne_dimanche_v1_ancien_moteur.txt` (pour revenir en arrière). Vérifications : python-chess 1.11.2 (dans `outils/binaires/wheels`) et Stockfish 19 (`outils/installer_stockfish.sh`), Stockfish seul pour l'analyse des positions (décision de Brian du 02/12/2026). Le cloud bloque les téléchargements (pypi.org, etc.) : Piper, les voix et Vosk sont rangés dans `outils/binaires/` et installés par `outils/installer_voix.sh`, testé avec succès dans le cloud.
**Auto-évaluation active depuis le 02/12/2026** (consigne lue par la tâche cloud dans `production/consigne_dimanche.txt` : modifier ce fichier modifie la production, donc uniquement avec l'accord de Brian) : contrôle qualité automatique (`outils/controle_qualite.py`), analyse des statistiques TikTok (Metricool) et de la concurrence YouTube (GitHub Actions, `production/concurrence.md`), journal `production/apprentissages.md`. Phase de RODAGE : Claude propose, Brian décide (section « Décisions de Brian » du journal, à remplir quand Brian répond en session locale).

Quand une décision importante est prise ici, proposer à Brian de lancer /update pour que son contexte Jarvis reste à jour.
