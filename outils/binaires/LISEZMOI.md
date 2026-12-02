# Outils du moteur v2 pour la production cloud

L'environnement cloud de la tâche du dimanche bloque les sites de téléchargement (pypi.org, etc.).
Ces fichiers sont donc rangés ici et installés par `outils/installer_voix.sh`, sans accès Internet.

| Fichier | Origine | Licence |
|---|---|---|
| `piper_linux_x86_64.tar.gz` | Piper 2023.11.14-2, github.com/rhasspy/piper | MIT |
| `voix/fr_FR-siwis-medium.*` | rhasspy/piper-voices v1.0.0 | CC BY 4.0 (crédit obligatoire) |
| `voix/fr_FR-upmc-medium.*` | rhasspy/piper-voices v1.0.0 | CC BY-SA 4.0 (crédit obligatoire) |
| `vosk-model-small-fr-0.22.zip` | alphacephei.com/vosk/models | Apache 2.0 |
| `wheels/` | paquets Python de Vosk pour Linux, Python 3.13 | Apache 2.0, MIT, BSD, MPL |
| `wheels/chess-1.11.2-py3-none-any.whl` | python-chess 1.11.2 (dernière version), construit depuis pypi.org | GPL 3.0 |

Le crédit des voix est ajouté automatiquement à chaque description de vidéo (`moteur.description()`).
Ne pas remplacer les voix : leurs empreintes sont vérifiées à l'installation.
