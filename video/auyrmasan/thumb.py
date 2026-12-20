"""YouTube thumbnail: Aibek calmly smiling with a needle in his arm + giant «АУЫРСЫНУ 0»."""
import sys, os, math
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *   # noqa
from scenes import syringe, cross
OUTD = '/home/user/Qyallab-videos-/out/'
c = Canvas((150, 20, 30))
rays(c, 0.2, (160, 25, 35), (195, 45, 45), cx=600, cy=400)
glow(c, 600, 420, 620, (255, 140, 60), 150)
c.aibek(600, 1560, 1.45, 0.0, face="cool", arms="hips", shadow=False)
syringe(c, 975, 925, 1.25, math.pi + 0.3)          # needle in his arm
c.text(1440, 250, "АУЫРСЫНУ", 130, fill=(255, 255, 255), stroke=16, path=FB)
c.text(1440, 700, "0", 640, fill=(255, 214, 40), stroke=34, path=FB)

im = c.final()
im.save(OUTD + 'auyrmasan-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'auyrmasan-preview.png')
print('ok')
