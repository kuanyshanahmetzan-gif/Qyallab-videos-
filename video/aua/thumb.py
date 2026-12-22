"""YouTube thumbnail: scared Aibek, a phone that bills every breath (3 ₸ left), «АУА АҚЫЛЫ!»."""
import sys, os
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *   # noqa
from scenes import phone_app, torsyk, GOLD
OUTD = '/home/user/Qyallab-videos-/out/'
c = Canvas((180, 30, 40))
rays(c, 0.1, (170, 25, 40), (205, 45, 55), cx=560, cy=620)
c.aibek(560, 1480, 1.35, 0.0, face="scared", arms="up", shadow=False)
torsyk(c, 300, 1050, 0.75)
phone_app(c, 1430, 640, 1.25, [("БАЛАНС", 46, (120, 120, 130)), (" ", 50, OUT), ("3 ₸", 170, (220, 40, 40)), ("Есінеу: −30 ₸", 40, OUT)])
c.text(960, 105, "АУА АҚЫЛЫ!", 160, fill=GOLD, stroke=24, sfill=(30, 30, 40), path=FB)
im = c.final()
im.save(OUTD + 'aua-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'aua-preview.png')
print('ok')
