#!/bin/bash
# Compile Stockfish 19 (dernière version, 05/09/2026) depuis GitHub (code + réseau NNUE), sans téléchargement hors GitHub.
# Résultat : /tmp/stockfish/src/stockfish   (≈ 2 minutes)
# Pour changer de version : modifier VERSION et RESEAUX (nom dans src/evaluate.h, EvalFileDefaultName).
set -e
VERSION=sf_19
RESEAUX="nn-1a298aa575a0.nnue"
cd /tmp
[ -x /tmp/stockfish/src/stockfish ] && { echo "déjà installé : /tmp/stockfish/src/stockfish"; exit 0; }
rm -rf Stockfish networks stockfish
git clone -q --depth 1 --branch "$VERSION" https://github.com/official-stockfish/Stockfish.git
mv Stockfish stockfish
# Réseau NNUE : stocké en Git LFS dans official-stockfish/networks, que le proxy du cloud ne sert pas.
# On le télécharge directement (media.githubusercontent.com, testé dans le cloud le 02/12/2026).
# Contrôle : le nom du réseau est le début de son empreinte SHA-256.
for r in $RESEAUX; do
  curl -sSfL --retry 3 -o "stockfish/src/$r" "https://media.githubusercontent.com/media/official-stockfish/networks/master/$r"
  attendu="${r#nn-}"; attendu="${attendu%.nnue}"
  [ "$(sha256sum "stockfish/src/$r" | cut -c1-12)" = "$attendu" ] || { echo "ERREUR : réseau $r corrompu ou incomplet"; exit 1; }
done
ARCH=x86-64; grep -q avx2 /proc/cpuinfo && ARCH=x86-64-avx2
(cd stockfish/src && make -j"$(nproc)" build ARCH=$ARCH > /tmp/sfbuild.log 2>&1)
echo "installé : /tmp/stockfish/src/stockfish ($VERSION)"
