"""YouTube previews (1280x720): A = the button and a crowd of Aibeks, B = nine Aibeks and the one who pressed. -> out/artqa-preview-*.png"""
import os; os.environ['QLAB_SS'] = '2'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import *   # noqa
from marks import *   # noqa
from scenes_a import dark
from PIL import ImageFilter
O = '/home/user/Qyallab-videos-/out/'; Q.STATE['T'] = 1.0; Q.STATE['role'] = None
def glow(c, x, y, r, col, a=1.0): lights(c, [(x, y, r, col, a)])
def halo(base, draw, col=(255, 255, 255), w=16):
    """draw something with a white sticker edge and a soft shadow"""
    def mask(bg):
        c = Canvas(bg); draw(c); return c.img.convert('RGB')
    a, b = mask((255, 0, 255)), mask((0, 255, 0)); d = ImageChops.difference(a, b).convert('L').point(lambda v: 0 if v > 40 else 255)
    m = d.resize((960, 540)).filter(ImageFilter.MaxFilter(2 * (w // 4) + 1)).resize(d.size, Image.BICUBIC); sh = m.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .55))
    base.img.paste((20, 12, 40), (0, int(14 * SS)), sh); base.img.paste(col, (0, 0), m.point(lambda v: 255 if v > 128 else v)); base.d = ImageDraw.Draw(base.img); draw(base)
def save(c, n): c.img.resize((1280, 720), Image.LANCZOS).save(O + n)
YL = (255, 226, 40)

def A():
    c = Canvas((0, 0, 0)); rays(c, 4, (70, 24, 140), (100, 40, 184), 1330, 560)
    crowd100(c, 0, y0=560, y1=1130, s0=.42, s1=.8, rows=4, seed=2); dark(c, .34); glow(c, 1340, 640, 760, (255, 90, 70), .75)
    halo(c, lambda q: btn(q, 1370, 600, 1.42, 99))
    halo(c, lambda q: aibek(q, 520, 620 + 690 * 1.95, 1.95, 0, face='surprised', look=(1, 0), shadow=False))
    big_text(c, 1330, 135, "БАСПА!", 230, 1, fill=YL, stroke=26); save(c, 'artqa-preview-A.png')
def B():
    c = Canvas((0, 0, 0)); rays(c, 4, (206, 30, 44), (236, 62, 60), 960, 560); glow(c, 960, 560, 800, (255, 214, 110), .6)
    for x, w in ((165, 'uyal'), (1755, 'ashu'), (395, 'tatti'), (1525, 'ekilik')): halo(c, lambda q: ab(q, x, 610 + 690 * 1.12 + (0 if x in (165, 1755) else 60), 1.12, 0, w, say='x', shadow=False), w=10)
    halo(c, lambda q: aibek(q, 960, 590 + 690 * 1.8, 1.8, 0, face='surprised', arms='shrug', shadow=False))
    big_text(c, 960, 140, "ҚАЙСЫСЫ МЕН?", 190, 1, fill=YL, stroke=24); save(c, 'artqa-preview-B.png')
{'A': A, 'B': B}[sys.argv[1]]()
