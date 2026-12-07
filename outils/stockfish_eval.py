#!/usr/bin/env python3
# Évalue une position avec Stockfish.
# Usage : python3 stockfish_eval.py "<FEN>" [profondeur=22] [multipv=3]
#   ou   : python3 stockfish_eval.py --moves "e2e4 e7e5 ..." [profondeur] [multipv]  (depuis la position initiale)
#   option : --coups "e1e8 d1d8" en premier argument : n'analyse QUE ces coups (utile pour un coup tentant
#            mais faux, absent des meilleurs coups : Stockfish donne alors son évaluation et sa réfutation).
# Sortie : pour chaque ligne, l'évaluation du point de vue des Blancs (+ = avantage Blancs ; mate N) et la suite en UCI.
import subprocess, sys
SF = "/tmp/stockfish/src/stockfish"
args = sys.argv[1:]
coups = ""
if args and args[0] == "--coups":
    coups = " searchmoves " + args[1]; args = args[2:]
if args[0] == "--moves": pos = "position startpos moves " + args[1]; rest = args[2:]
else: pos = "position fen " + args[0]; rest = args[1:]
depth = int(rest[0]) if rest else 22; mpv = int(rest[1]) if len(rest) > 1 else 3
p = subprocess.Popen([SF], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
p.stdin.write(f"uci\nsetoption name Threads value 2\nsetoption name Hash value 256\nsetoption name MultiPV value {mpv}\nisready\n{pos}\nd\ngo depth {depth}{coups}\n"); p.stdin.flush()
lines = {}; stm = "w"
for line in p.stdout:
    if line.startswith("Fen:"): stm = line.split()[2]
    if line.startswith("info") and " multipv " in line and " pv " in line:
        t = line.split(); k = int(t[t.index("multipv")+1])
        st = t[t.index("score")+1]; v = int(t[t.index("score")+2])
        if stm == "b": v = -v
        lines[k] = ((f"{v/100:+.2f}" if st == "cp" else f"mat en {abs(v)} pour les {'Blancs' if v>0 else 'Noirs'}"), " ".join(t[t.index("pv")+1:][:10]))
    if line.startswith("bestmove"): break
p.stdin.write("quit\n"); p.stdin.flush()
for k in sorted(lines): print(f"{k}. {lines[k][0]:>28}   {lines[k][1]}")
