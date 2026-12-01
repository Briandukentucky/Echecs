#!/usr/bin/env bash
# Installe tout ce qu'il faut au moteur v2 dans l'environnement cloud (Linux) :
#   - Piper (synthèse vocale) + les 2 voix choisies par Brian, vérifiées par empreinte SHA-256
#     (ce sont exactement les mêmes fichiers que sur son ordinateur) ;
#   - Vosk (contrôle de l'articulation) + son petit modèle français ;
#   - Pillow, numpy, ffmpeg et la police DejaVu (sinon les textes seraient minuscules).
# Usage : bash outils/installer_voix.sh
#   (installe dans /tmp/outils_echecs, dossier que generateur/voix.py utilise par défaut sous Linux)
set -e
OUTILS_ECHECS="${OUTILS_ECHECS:-/tmp/outils_echecs}"
mkdir -p "$OUTILS_ECHECS/piper/voix" "$OUTILS_ECHECS/vosk"
cd "$OUTILS_ECHECS"

# --- paquets système (ffmpeg, police)
if ! command -v ffmpeg >/dev/null || [ ! -f /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf ]; then
  (sudo -n true 2>/dev/null && SUDO=sudo) || SUDO=""
  $SUDO apt-get update -qq && $SUDO apt-get install -y -qq ffmpeg fonts-dejavu-core >/dev/null
fi
python3 -m pip install -q pillow numpy vosk python-chess 2>/dev/null || python3 -m pip install -q --break-system-packages pillow numpy vosk python-chess

# --- Piper (binaire Linux)
if [ ! -x piper/piper ]; then
  curl -sSL -o piper.tar.gz https://github.com/rhasspy/piper/releases/download/2023.11.14-2/piper_linux_x86_64.tar.gz
  tar -xzf piper.tar.gz && rm piper.tar.gz        # crée piper/piper et piper/espeak-ng-data
fi

# --- voix (révision v1.0.0 OBLIGATOIRE, empreintes identiques aux fichiers validés par Brian)
HF=https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/fr/fr_FR
declare -A VOIX=(
  [fr_FR-siwis-medium]="siwis/medium 641d1ab097da2b81128c076810edb052b385decc8be3381814802a64a73baf99"
  [fr_FR-upmc-medium]="upmc/medium 9abb3800c199148897a9ed64e100d224f3de83579f100044174ad19418f1786f"
)
for nom in "${!VOIX[@]}"; do
  read -r chemin empreinte <<< "${VOIX[$nom]}"
  f="piper/voix/$nom.onnx"
  [ -f "$f" ] || curl -sSL -o "$f" "$HF/$chemin/$nom.onnx"
  [ -f "$f.json" ] || curl -sSL -o "$f.json" "$HF/$chemin/$nom.onnx.json"
  echo "$empreinte  $f" | sha256sum -c --quiet || { echo "ERREUR : la voix $nom ne correspond pas à celle validée par Brian"; exit 1; }
done

# --- modèle Vosk
if [ ! -d vosk/vosk-model-small-fr-0.22 ]; then
  curl -sSL -o vosk.zip https://alphacephei.com/vosk/models/vosk-model-small-fr-0.22.zip
  python3 -c "import zipfile; zipfile.ZipFile('vosk.zip').extractall('vosk')" && rm vosk.zip
fi

echo "Outils du moteur v2 prêts dans $OUTILS_ECHECS"
