#!/bin/bash
# Compile Stockfish 17.1 depuis GitHub (code + réseaux NNUE), sans téléchargement hors GitHub.
# Résultat : /tmp/sf171/src/stockfish   (≈ 2 minutes)
set -e
cd /tmp
[ -x /tmp/sf171/src/stockfish ] && { echo "déjà installé : /tmp/sf171/src/stockfish"; exit 0; }
rm -rf Stockfish networks sf171
git clone -q --depth 1 --branch sf_17.1 https://github.com/official-stockfish/Stockfish.git
git clone -q --depth 1 --filter=blob:none --sparse https://github.com/official-stockfish/networks.git
(cd networks && git sparse-checkout set --no-cone nn-1c0000000000.nnue nn-37f18f62d772.nnue)
mv Stockfish sf171 && cp networks/nn-1c0000000000.nnue networks/nn-37f18f62d772.nnue sf171/src/
ARCH=x86-64; grep -q avx2 /proc/cpuinfo && ARCH=x86-64-avx2
(cd sf171/src && make -j"$(nproc)" build ARCH=$ARCH > /tmp/sfbuild.log 2>&1)
echo "installé : /tmp/sf171/src/stockfish"
