"""YouTube thumbnail: dad's body (scared, with Aibek's yellow cap) ⇄ little Aibek in dad's tie (serious)."""
import sys, os, math
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *   # noqa
from scenes import SUITC
OUTD = '/home/user/Qyallab-videos-/out/'
c = Canvas((40, 120, 200))
# two halves: warm left, cool right
rays(c, 0.1, (30, 95, 180), (45, 120, 205), cx=1450, cy=560)
right = c.img.crop((int(960 * SS), 0, int(1920 * SS), int(1080 * SS)))
rays(c, 0.1, (255, 160, 30), (255, 195, 70), cx=480, cy=560)
c.img.paste(right, (int(960 * SS), 0)); c.d = ImageDraw.Draw(c.img)
# the father's body: suit + Aibek's yellow cap, scared
c.aibek(470, 1500, 1.45, 0.0, face="scared", arms="up", cap=True, shirt=SUITC, tie=True, pants=(40, 45, 60),
        ornament=False, hair=(40, 32, 28), mustache=(55, 40, 32), shadow=False)
# little Aibek with the father's tie, serious
c.aibek(1460, 1480, 1.3, 0.0, face="angry", arms="down", tie=True, shadow=False)
# lightning in the middle
bolt = [(1010, 120), (900, 520), (990, 520), (880, 980), (1060, 430), (970, 430), (1080, 120)]
c.poly(bolt, (255, 255, 255), 10, outline=(30, 30, 40))
# swap arrows ⇄
for y, d in ((640, 1), (760, -1)):
    x0, x1 = (780, 1160) if d > 0 else (1160, 780)
    c.line([(x0, y), (x1, y)], (30, 30, 40), 40); c.line([(x0, y), (x1, y)], (255, 230, 40), 24)
    c.poly([(x1 + d * 40, y), (x1 - d * 40, y - 55), (x1 - d * 40, y + 55)], (255, 230, 40), 8, outline=(30, 30, 40))
c.text(960, 100, "ДЕНЕМІЗ АУЫСТЫ!", 150, fill=(255, 230, 40), stroke=22, sfill=(30, 30, 40), path=FB)
im = c.final()
im.save(OUTD + 'aken-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'aken-preview.png')
print('ok')
