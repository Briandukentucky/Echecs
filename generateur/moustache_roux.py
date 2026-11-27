# Recolore Maître Moustache (pelage gris -> roux) dans une vidéo de la série.
# Usage : python3 moustache_roux.py entree.mp4 sortie.mp4   (ou --frame image.png sortie.png)
import sys, subprocess, numpy as np
W, H = 1080, 1920
X0, X1, Y0, Y1 = 630, 910, 1380, 1680   # zone du personnage
DARK = np.array([118, 48, 14], float); LIGHT = np.array([248, 162, 80], float)
def recolor(fr):
    reg = fr[Y0:Y1, X0:X1].astype(float)
    mx = reg.max(2); mn = reg.min(2); lum = reg.mean(2)
    m = ((mx-mn) < 48) & (lum > 38) & (lum < 200) & (reg[..., 2]-reg[..., 0] >= 6)
    t = np.clip((lum-38)/(200-38), 0, 1)[..., None]
    col = DARK + (LIGHT-DARK)*t
    reg[m] = col[m]
    fr[Y0:Y1, X0:X1] = reg.astype(np.uint8)
    return fr
if sys.argv[1] == "--frame":
    from PIL import Image
    a = np.array(Image.open(sys.argv[2]).convert("RGB")); Image.fromarray(recolor(a)).save(sys.argv[3]); sys.exit()
src, dst = sys.argv[1], sys.argv[2]
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
n = 0
while True:
    buf = dec.stdout.read(W*H*3)
    if len(buf) < W*H*3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
    enc.stdin.write(recolor(fr).tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait(); print("frames", n)
