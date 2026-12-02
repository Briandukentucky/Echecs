#!/usr/bin/env bash
# Installe tout ce qu'il faut au moteur v2 dans l'environnement cloud (Linux), SANS téléchargement :
# le cloud de la production bloque la plupart des sites, donc tout est rangé dans outils/binaires/ du dépôt.
#   - Piper (synthèse vocale) + les 2 voix choisies par Brian, vérifiées par empreinte SHA-256
#     (ce sont exactement les mêmes fichiers que sur son ordinateur) ;
#   - Vosk (contrôle de l'articulation) + son petit modèle français ;
#   - vérifie ffmpeg, Pillow, numpy et la police DejaVu (sinon les textes seraient minuscules).
# Usage : bash outils/installer_voix.sh
#   (installe dans /tmp/outils_echecs, dossier que generateur/voix.py utilise par défaut sous Linux)
set -e
ICI="$(cd "$(dirname "$0")" && pwd)"
BIN="$ICI/binaires"
OUTILS_ECHECS="${OUTILS_ECHECS:-/tmp/outils_echecs}"
mkdir -p "$OUTILS_ECHECS/piper/voix" "$OUTILS_ECHECS/vosk"

# --- prérequis déjà présents dans l'environnement cloud
command -v ffmpeg >/dev/null || { echo "ERREUR : ffmpeg absent"; exit 1; }
[ -f /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf ] || { echo "ERREUR : police DejaVuSans-Bold absente"; exit 1; }
python3 -c "import PIL, numpy" || { echo "ERREUR : Pillow ou numpy absent"; exit 1; }

# --- Vosk (paquets Python fournis dans le dépôt, aucun accès à pypi.org)
python3 -c "import vosk" 2>/dev/null || \
  python3 -m pip install -q --no-index --find-links "$BIN/wheels" vosk 2>/dev/null || \
  python3 -m pip install -q --no-index --find-links "$BIN/wheels" --break-system-packages vosk

# --- python-chess 1.11.2 (légalité des coups), même méthode hors ligne
python3 -c "import chess" 2>/dev/null || \
  python3 -m pip install -q --no-index --find-links "$BIN/wheels" chess 2>/dev/null || \
  python3 -m pip install -q --no-index --find-links "$BIN/wheels" --break-system-packages chess
python3 -c "import chess" || { echo "ERREUR : python-chess absent"; exit 1; }

# --- Piper (binaire Linux)
if [ ! -x "$OUTILS_ECHECS/piper/piper" ]; then
  tar -xzf "$BIN/piper_linux_x86_64.tar.gz" -C "$OUTILS_ECHECS"      # crée piper/piper et piper/espeak-ng-data
fi

# --- voix (révision v1.0.0, empreintes identiques aux fichiers validés par Brian)
cp -n "$BIN"/voix/* "$OUTILS_ECHECS/piper/voix/"
cd "$OUTILS_ECHECS/piper/voix"
sha256sum -c --quiet <<'EOF'
641d1ab097da2b81128c076810edb052b385decc8be3381814802a64a73baf99  fr_FR-siwis-medium.onnx
9abb3800c199148897a9ed64e100d224f3de83579f100044174ad19418f1786f  fr_FR-upmc-medium.onnx
EOF
cd - >/dev/null

# --- modèle Vosk
if [ ! -d "$OUTILS_ECHECS/vosk/vosk-model-small-fr-0.22" ]; then
  python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" \
    "$BIN/vosk-model-small-fr-0.22.zip" "$OUTILS_ECHECS/vosk"
fi

# --- essai rapide : Piper parle et Vosk se charge
echo '{"text": "Bonjour Minouche."}' | "$OUTILS_ECHECS/piper/piper" --model "$OUTILS_ECHECS/piper/voix/fr_FR-siwis-medium.onnx" \
  --json-input --output_file /tmp/essai_piper.wav >/dev/null 2>&1 || { echo "ERREUR : Piper ne fonctionne pas"; exit 1; }
python3 -c "from vosk import Model, SetLogLevel; SetLogLevel(-1); Model('$OUTILS_ECHECS/vosk/vosk-model-small-fr-0.22')" \
  || { echo "ERREUR : Vosk ne se charge pas"; exit 1; }
echo "Outils du moteur v2 prêts dans $OUTILS_ECHECS"
