# Passe l'étiquette « Maître Moustache » (gris-bleu) en bleu, sur une image ou une vidéo.
# Usage : python3 etiquette_bleue.py --frame entree.png sortie.png   |   python3 etiquette_bleue.py entree.mp4 sortie.mp4
import sys, subprocess, numpy as np
W, H = 1080, 1920
X0, X1, Y0, Y1 = 78, 428, 1086, 1134
SLATE = np.array([90, 98, 116], float); BLUE = np.array([31, 95, 191], float)
def recolor(fr):
    reg = fr[Y0:Y1, X0:X1].astype(float)
    k = np.clip((reg[..., 2]-reg[..., 0])/26.0, 0, 1) * (reg.mean(2) < 200)
    k = k[..., None]
    reg = np.clip(reg + k*(BLUE-SLATE), 0, 255)
    fr[Y0:Y1, X0:X1] = reg.astype(np.uint8); return fr
if sys.argv[1] == "--frame":
    from PIL import Image
    a = np.array(Image.open(sys.argv[2]).convert("RGB")); Image.fromarray(recolor(a)).save(sys.argv[3]); sys.exit()
src, dst = sys.argv[1], sys.argv[2]
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
while True:
    buf = dec.stdout.read(W*H*3)
    if len(buf) < W*H*3: break
    enc.stdin.write(recolor(np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()).tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
