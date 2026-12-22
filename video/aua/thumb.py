"""YouTube thumbnail, «richer cartoon» look: painted city at dusk with depth blur, Aibek with soft light/shadow
and rim light, a glowing phone that bills every breath (3 ₸ left), 3D title «АУА АҚЫЛЫ!»."""
import sys, os, math, random
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
from world import *   # noqa
from scenes import phone_app, torsyk
import qlab as Q
OUTD = '/home/user/Qyallab-videos-/out/'
W_, H_ = 1920, 1080
K = Q.SS
PX = (int(W_ * K), int(H_ * K))
rng = random.Random(7)


def grad(size, top, bot, horiz=False):
    g = Image.linear_gradient('L').resize(size if not horiz else (size[1], size[0]))
    if horiz: g = g.rotate(90, expand=True)
    return Image.composite(Image.new('RGB', size, bot), Image.new('RGB', size, top), g)


def layer():
    return Canvas((0, 0, 0, 0), mode="RGBA")


# ---------- 1. background: city street at a smoggy red-orange dusk ----------
bg = grad(PX, (60, 25, 70), (250, 120, 70))
sky = layer()
sky.ell(1450, 560, 210, 210, (255, 210, 120, 255))                    # low sun behind the phone
for k in range(9):                                                      # far skyline, hazy
    x = k * 230 - 40; h = 300 + (k * 137) % 230
    sky.rect(x, 760 - h, x + 200, 760, (130, 70, 110, 255))
far = sky.img.filter(ImageFilter.GaussianBlur(10 * K)); bg.paste(far, (0, 0), far)
mid = layer()
for k in range(7):                                                      # mid buildings with lit windows
    x = k * 300 - 60; h = 380 + (k * 97) % 260; col = [(95, 60, 95), (80, 55, 90), (110, 65, 90)][k % 3]
    mid.rect(x, 820 - h, x + 260, 820, col + (255,), 0)
    mid.rect(x, 820 - h, x + 260, 820 - h + 16, (230, 170, 60, 255))  # ornament band
    for j in range(int(h / 80) - 1):
        for i in range(3):
            lit = rng.random() < 0.55
            mid.rect(x + 30 + i * 78, 820 - h + 50 + j * 80, x + 80 + i * 78, 820 - h + 95 + j * 80,
                     ((255, 215, 130) if lit else (60, 40, 70)) + (255,), 0, r=4)
mid.rect(0, 820, W_, 870, (120, 90, 100, 255)); mid.rect(0, 870, W_, H_, (70, 50, 65, 255))   # pavement + road
midb = mid.img.filter(ImageFilter.GaussianBlur(5 * K)); bg.paste(midb, (0, 0), midb)
haze = grad(PX, (255, 140, 90), (120, 30, 50)); bg = Image.blend(bg, haze, 0.22)
# red alarm glow on the left (danger), warm glow on the right (phone)
glow = Image.new('L', PX, 0); gd = ImageDraw.Draw(glow)
gd.ellipse([int(v * K) for v in (-300, 100, 900, 1300)], fill=170)
glow = glow.filter(ImageFilter.GaussianBlur(120 * K))
bg = Image.composite(Image.new('RGB', PX, (230, 40, 50)), bg, glow)

# ---------- 2. bokeh "air" bubbles with price tags ----------
bok = layer()
for _ in range(26):
    x, y, r = rng.uniform(0, W_), rng.uniform(150, 1000), rng.uniform(10, 38)
    bok.ell(x, y, r, r, (255, 230, 200, int(rng.uniform(60, 130))))
bok = bok.img.filter(ImageFilter.GaussianBlur(4 * K)); bg.paste(bok, (0, 0), bok)
img = bg.convert('RGBA')


def shade(lay, rim=(255, 225, 170), amt=0.22):
    """soft volume on a flat RGBA layer, local to its own bounding box: darker toward the bottom-right,
    a soft shadow edge on the far side and a warm rim light on the lit edge; dark outlines stay untouched."""
    a = lay.split()[3]; w, h = lay.size
    x0, y0, x1, y1 = a.getbbox()
    g = Image.new('L', (w, h), 0)
    loc = Image.linear_gradient('L').resize((x1 - x0, y1 - y0))
    loc = ImageChops.lighter(loc, Image.linear_gradient('L').rotate(90).transpose(Image.FLIP_LEFT_RIGHT).resize((x1 - x0, y1 - y0)))
    g.paste(loc.point(lambda v: int(max(0, v - 90) * 1.6)), (x0, y0))
    rgb = lay.convert('RGB')
    keep = rgb.convert('L').point(lambda v: 255 if v > 70 else 0)          # not the outline
    dark = ImageEnhance.Brightness(rgb).enhance(1 - amt)
    rgb = Image.composite(dark, rgb, ImageChops.multiply(g, keep))
    off = int(12 * K)
    sh = ImageChops.subtract(a, ImageChops.offset(a, -off, -off)).filter(ImageFilter.GaussianBlur(8 * K))
    rgb = Image.composite(ImageEnhance.Brightness(rgb).enhance(0.8), rgb, ImageChops.multiply(sh, keep))
    rl = ImageChops.subtract(a, ImageChops.offset(a, off, off)).filter(ImageFilter.GaussianBlur(5 * K))
    rl = ImageChops.multiply(rl.point(lambda v: int(v * 0.45)), keep)
    rgb = Image.composite(Image.new('RGB', (w, h), rim), rgb, rl)
    out = rgb.convert('RGBA'); out.putalpha(a)
    return out


def drop(img, lay, dx=18, dy=22, blur=18, op=130):
    a = lay.split()[3].point(lambda v: int(v * op / 255))
    s = Image.new('RGBA', lay.size, (30, 5, 20, 0)); s.putalpha(a)
    s = ImageChops.offset(s, int(dx * K), int(dy * K)).filter(ImageFilter.GaussianBlur(blur * K))
    return Image.alpha_composite(img, s)


# ---------- 3. Aibek (fixed design, scared, arms up) with lighting ----------
ai = layer()
ai.ell(560, 1080, 330, 40, (20, 5, 15, 140))   # contact shadow (gets blurred below with the figure's drop)
ai.aibek(560, 1480, 1.35, 0.0, face="scared", arms="up")
torsyk(ai, 300, 1050, 0.75)
ail = shade(ai.img)
bs = layer(); bs.ell(585, 512, 150, 26, (60, 20, 10, 95))   # soft shadow of the cap brim on the forehead
bm = bs.img.filter(ImageFilter.GaussianBlur(9 * K))
face = layer(); face.ell(560, 1480 - 690 * 1.35, 108 * 1.35, 108 * 1.35, (255, 255, 255, 255))
bm.putalpha(ImageChops.multiply(bm.split()[3], face.img.split()[3]))
ail = Image.alpha_composite(ail, bm)
img = drop(img, ai.img, 22, 18, 22, 150)
img = Image.alpha_composite(img, ail)

# ---------- 4. phone with neon glow ----------
ph = layer()
phone_app(ph, 1430, 640, 1.25, [("БАЛАНС", 46, (120, 120, 130)), (" ", 50, OUT), ("3 ₸", 170, (220, 40, 40)), ("Есінеу: −30 ₸", 40, OUT)])
halo = ph.img.split()[3].filter(ImageFilter.GaussianBlur(40 * K)).point(lambda v: int(min(255, v * 1.6)))
hl = Image.new('RGBA', PX, (255, 60, 60, 0)); hl.putalpha(halo)
img = Image.alpha_composite(img, hl)
img = drop(img, ph.img, 20, 26, 20, 150)
img = Image.alpha_composite(img, shade(ph.img, amt=0.12, rim=(255, 240, 220)))
gl = layer(); gl.poly([(1500, 410), (1560, 410), (1390, 880), (1330, 880)], (255, 255, 255, 35))   # screen glare
img = Image.alpha_composite(img, gl.img)
# floating "−30 ₸" / "−10 ₸" price tags around the head
tg = layer()
bt = 1480 - 845 * 1.35 - 40; tg.rect(470, bt - 44, 650, bt + 44, (215, 30, 45, 255), 6, r=44)   # his own air balance above the head
tg.text(560, bt, "3 ₸", 62, fill=(255, 255, 255, 255), path=FB)
tg.poly([(545, bt + 42), (575, bt + 42), (560, bt + 62)], (215, 30, 45, 255), 4)
for x, y, s_, txt in [(900, 330, 50, "−30 ₸"), (180, 560, 42, "−10 ₸"), (960, 560, 38, "−5 ₸")]:
    w = tg.tw(txt, s_, FB) + 40
    tg.rect(x - w / 2, y - s_ * 0.75, x + w / 2, y + s_ * 0.75, (215, 30, 45, 255), 5, r=s_ * 0.75)
    tg.text(x, y, txt, s_, fill=(255, 255, 255, 255), path=FB)
img = drop(img, tg.img, 8, 10, 8, 140); img = Image.alpha_composite(img, tg.img)

# ---------- 5. 3D title ----------
TT, TS, TX, TY = "АУА АҚЫЛЫ!", 170, 960, 120
ext = layer()
for k in range(14, 0, -1):   # extrusion
    ext.text(TX + k * 1.2, TY + k * 1.6, TT, TS, fill=(120 - k * 4, 20, 30, 255), stroke=24, sfill=(60, 10, 20, 255), path=FB)
img = drop(img, ext.img, 10, 16, 14, 160); img = Image.alpha_composite(img, ext.img)
mask = Image.new('L', PX, 0)
md = ImageDraw.Draw(mask); fnt = Q.font(TS, FB)
md.text((TX * K, TY * K), TT, font=fnt, anchor="mm", fill=255)
st = Image.new('L', PX, 0); ImageDraw.Draw(st).text((TX * K, TY * K), TT, font=fnt, anchor="mm", fill=255,
                                                     stroke_width=int(24 * K), stroke_fill=255)
ol = Image.new('RGBA', PX, (35, 15, 25, 255)); ol.putalpha(st); img = Image.alpha_composite(img, ol)
tg_ = grad(PX, (255, 245, 150), (255, 150, 20)).crop((0, 0, PX[0], PX[1]))
y0, y1 = int((TY - TS * 0.55) * K), int((TY + TS * 0.55) * K)
band = grad((PX[0], y1 - y0), (255, 248, 170), (255, 140, 10)); tg_.paste(band, (0, y0))
ft = tg_.convert('RGBA'); ft.putalpha(mask); img = Image.alpha_composite(img, ft)
hi = Image.new('RGBA', PX, (255, 255, 255, 0))   # glossy top highlight on the letters
hm = ImageChops.multiply(mask, Image.new('L', PX, 0).point(lambda v: 0))
hmask = Image.new('L', PX, 0); ImageDraw.Draw(hmask).rectangle([0, y0, PX[0], int((TY - TS * 0.08) * K)], fill=90)
hi.putalpha(ImageChops.multiply(mask, hmask)); img = Image.alpha_composite(img, hi)

# ---------- 6. grade: vignette + a touch of contrast/saturation ----------
img = img.convert('RGB')
vg = Image.new('L', PX, 0); ImageDraw.Draw(vg).ellipse([int(-0.15 * PX[0]), int(-0.25 * PX[1]), int(1.15 * PX[0]), int(1.25 * PX[1])], fill=255)
vg = vg.filter(ImageFilter.GaussianBlur(160 * K))
img = Image.composite(img, ImageEnhance.Brightness(img).enhance(0.45), vg)
img = ImageEnhance.Contrast(img).enhance(1.08); img = ImageEnhance.Color(img).enhance(1.12)
im = img.resize((W_, H_), Image.LANCZOS)
im.save(OUTD + 'aua-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'aua-preview.png')
print('ok')
