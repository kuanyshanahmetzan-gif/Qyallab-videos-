"""YouTube thumbnail v2: huge needle in Aibek's arm, he smirks; red circle + arrow; «0%» pain."""
import sys, os, math
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *   # noqa
from scenes import syringe
OUTD = '/home/user/Qyallab-videos-/out/'
c = Canvas((255, 200, 40))
rays(c, 0.15, (255, 190, 30), (255, 215, 80), cx=560, cy=420)
glow(c, 560, 430, 560, (255, 255, 220), 170)
s = 1.6
fx, fy = 470, 1640
c.aibek(fx, fy, s, 0.0, face="cool", arms="point", shadow=False)
# needle in the upper arm (just under the turned sleeve)
tx, ty = fx + 205 * s, fy - 572 * s
ang = math.pi / 2 + 0.12
L = 170 * 1.7
syringe(c, tx - math.cos(ang) * L, ty - math.sin(ang) * L, 1.7, ang)
# red marker circle + arrow
c.d.ellipse([v * SS for v in (tx - 110, ty - 110, tx + 110, ty + 110)], outline=(230, 30, 30), width=int(14 * SS))
ax0, ay0, ax1, ay1 = 1150, 900, tx + 110, ty + 90
c.line([(ax0, ay0), (ax1, ay1)], (255, 255, 255), 40); c.line([(ax0, ay0), (ax1, ay1)], (230, 30, 30), 24)
a = math.atan2(ay1 - ay0, ax1 - ax0)
hd = [(ax1 + math.cos(a) * 30, ay1 + math.sin(a) * 30), (ax1 + math.cos(a + 2.5) * 80, ay1 + math.sin(a + 2.5) * 80),
      (ax1 + math.cos(a - 2.5) * 80, ay1 + math.sin(a - 2.5) * 80)]
c.poly(hd, (230, 30, 30), 8, outline=(255, 255, 255))
c.text(1470, 210, "АУЫРСЫНУ", 108, fill=(255, 255, 255), stroke=18, path=FB)
c.text(1500, 540, "0%", 420, fill=(235, 35, 35), stroke=30, sfill=(255, 255, 255), path=FB)
im = c.final()
im.save(OUTD + 'auyrmasan-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'auyrmasan-preview.png')
print('ok')
