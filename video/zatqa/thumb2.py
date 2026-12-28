"""Two more YouTube previews (1280x720): A = half Aibek, half toy bear; B = Aibek and everything he can become."""
import os; os.environ['QLAB_SS'] = '2'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import *   # noqa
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

# A ---------------------------------------------------------------
L = Canvas((0, 0, 0)); rays(L, 4, (34, 70, 190), (52, 98, 224), 960, 480); glow(L, 960, 480, 800, (120, 210, 255), .6)
halo(L, lambda c: aibek(c, 960, 520 + 690 * 2.55, 2.55, 0, face='surprised', shadow=False))
R = Canvas((0, 0, 0)); rays(R, 4, (226, 74, 30), (248, 112, 40), 960, 480); glow(R, 960, 480, 800, (255, 230, 120), .6)
halo(R, lambda c: bear(c, 960, 520 + 206 * 2.75, 2.75, False, face='scared', speak=False, shadow=False))
m = Image.new('L', L.img.size, 0); zz = [(975, -10), (935, 170), (985, 370), (945, 560), (965, 700), (930, 860), (975, 1090)]
ImageDraw.Draw(m).polygon([(x * SS, y * SS) for x, y in zz + [(1930, 1090), (1930, -10)]], fill=255); L.img.paste(R.img, (0, 0), m); L.d = ImageDraw.Draw(L.img)
g = Image.new('L', L.img.size, 0); ImageDraw.Draw(g).line([(x * SS, y * SS) for x, y in zz], fill=255, width=int(30 * SS), joint='curve'); L.img.paste((255, 250, 190), (0, 0), g.filter(ImageFilter.GaussianBlur(20)))
L.d = ImageDraw.Draw(L.img); L.line(zz, WHITE, 13)
big_text(L, 315, 340, "АЙБЕК", 138, 1, fill=WHITE, stroke=20); big_text(L, 315, 530, "ПЕ?", 210, 1, fill=(255, 226, 40), stroke=22)
big_text(L, 1590, 330, "АЮ", 230, 1, fill=WHITE, stroke=22); big_text(L, 1590, 550, "МА?", 210, 1, fill=(255, 226, 40), stroke=22)
save(L, 'zatqa-preview-A.png')

# B ---------------------------------------------------------------
c = Canvas((0, 0, 0)); rays(c, 6, (92, 30, 160), (120, 46, 196), 960, 620); glow(c, 960, 600, 900, (255, 130, 220), .55)
K = dict(speak=False)
for f in (lambda q: ballme(q, 280, 430, 150, 0, face='laugh', **K), lambda q: bear(q, 330, 1040, 1.25, face='wow', shadow=False, **K),
          lambda q: coinme(q, 1640, 440, 1.3, face='wow', **K), lambda q: pillow(q, 1625, 850, 1.05, 'laugh', -8, **K)): halo(c, f, w=12)
halo(c, lambda q: aibek(q, 960, 620 + 690 * 1.75, 1.75, 0, face='surprised', arms='shrug', shadow=False))
big_text(c, 960, 135, "НЕГЕ АЙНАЛАР ЕДІҢ?", 136, 1, fill=(255, 226, 40), stroke=20)
save(c, 'zatqa-preview-B.png')
