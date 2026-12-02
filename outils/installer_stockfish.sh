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
git clone -q --depth 1 --filter=blob:none --sparse https://github.com/official-stockfish/networks.git
(cd networks && git sparse-checkout set --no-cone $RESEAUX)
mv Stockfish stockfish
for r in $RESEAUX; do cp "networks/$r" stockfish/src/; done
ARCH=x86-64; grep -q avx2 /proc/cpuinfo && ARCH=x86-64-avx2
(cd stockfish/src && make -j"$(nproc)" build ARCH=$ARCH > /tmp/sfbuild.log 2>&1)
echo "installé : /tmp/stockfish/src/stockfish ($VERSION)"
