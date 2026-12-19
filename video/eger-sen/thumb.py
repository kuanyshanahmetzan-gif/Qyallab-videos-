"""YouTube thumbnail v4 (clean): Aibek with a glowing brain + big «IQ 300». No extra objects."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *   # noqa
import qlab as Q

OUTD = '/home/user/Qyallab-videos-/out/'
c = Canvas((20, 16, 60))
rays(c, 0.2, (24, 18, 72), (38, 28, 104), cx=600, cy=330)
glow(c, 600, 330, 640, (120, 90, 255), 170)


def bolt(p0, p1, w, seed):
    rng = random.Random(seed)
    path = [p0]
    for i in range(1, 6):
        t = i / 5
        j = 0 if i == 5 else rng.uniform(-26, 26)
        path.append((p0[0] + (p1[0] - p0[0]) * t + j, p0[1] + (p1[1] - p0[1]) * t + j * 0.4))
    c.line(path, (255, 210, 60), w * 1.8)
    c.line(path, (255, 255, 230), w * 0.7)


for k, end in enumerate([(300, 120), (300, 420), (900, 120), (900, 420)]):
    bolt((600, 250), end, 9, k)
glow(c, 600, 250, 240, (255, 170, 210), 210)
brain(c, 600, 250, 140, (255, 165, 190))

c.aibek(600, 1560, 1.45, 0.0, face="cool", arms="hips", shadow=False)
eye_glow(c, 600, 1560, 1.45, 0)

c.text(1420, 420, "IQ", 260, fill=(255, 255, 255), stroke=26, path=FB)
c.text(1420, 700, "300", 380, fill=(255, 214, 40), stroke=30, path=FB)

im = c.final()
im.save(OUTD + 'eger-sen-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'eger-sen-preview.png')
print('ok')
