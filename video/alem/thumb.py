"""YouTube thumbnail «БӘРІ МЕНІ ҰМЫТТЫ!»: Айбек crying, while his mother, father and best friend ask «СЕН КІМСІҢ?»."""
import sys, os, math
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
from kit import *   # noqa
from story import ake
import qlab as Q
OUTD = '/home/user/Qyallab-videos-/out/'
W_, H_ = 1920, 1080
K = Q.SS
PX = (int(W_ * K), int(H_ * K))


def grad(size, top, bot, horiz=False):
    g = Image.linear_gradient('L').resize(size if not horiz else (size[1], size[0]))
    if horiz: g = g.rotate(90, expand=True)
    return Image.composite(Image.new('RGB', size, bot), Image.new('RGB', size, top), g)


def layer():
    return Canvas((0, 0, 0, 0), mode="RGBA")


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


# ---------- 1. background: cold lonely blue on his side, warm glow on the side of "everyone" ----------
bg = grad(PX, (22, 26, 84), (52, 60, 140))
gl = Image.new('L', PX, 0); ImageDraw.Draw(gl).ellipse([int(v * K) for v in (820, 180, 2250, 1350)], fill=255)
bg = Image.composite(grad(PX, (255, 120, 60), (255, 185, 70)), bg, gl.filter(ImageFilter.GaussianBlur(110 * K)))
ry = layer()
for k in range(18):
    a0 = k * math.pi / 9; ry.poly([(900, 640), (900 + 2200 * math.cos(a0), 640 + 2200 * math.sin(a0)), (900 + 2200 * math.cos(a0 + 0.17), 640 + 2200 * math.sin(a0 + 0.17))], (255, 255, 255, 20))
img = Image.alpha_composite(bg.convert('RGBA'), ry.img)

# ---------- 2. his mother, father and best friend: nobody knows him ----------
P = [(1130, ake, 1.13, (1420, 1470), "ӘКЕМ", (50, 90, 170)), (0, dauren, 1.08, (1700, 1475), "ДОСЫМ", (205, 95, 15)), (0, mama, 1.22, (1125, 1548), "АНАМ", (120, 45, 150))]
for _, fn, s_, (x, y), name, col in P:
    l = layer(); fn(l, W_ - x, y, s_, 0, face="think", arms="down"); l.img = l.img.transpose(Image.FLIP_LEFT_RIGHT); img = drop(img, l.img, 14, 14, 18, 130); img = Image.alpha_composite(img, shade(l.img, amt=0.14))
tg = layer()
for _, fn, s_, (x, y), name, col in P:
    w = tg.tw(name, 52, FB) / 2 + 22; tg.rect(x - w, 884, x + w, 966, (255, 255, 255, 255), 7, r=22); tg.text(x, 925, name, 52, fill=col + (255,), path=FB)
img = drop(img, tg.img, 6, 8, 8, 140); img = Image.alpha_composite(img, tg.img)

# ---------- 3. Айбек, big, crying, alone ----------
ai = layer(); ai.aibek(430, 1640, 1.62, 0.0, face="cry", arms="shrug")
img = drop(img, ai.img, 18, 16, 24, 170); img = Image.alpha_composite(img, shade(ai.img, rim=(190, 210, 255), amt=0.18))

# ---------- 4. what they all ask him ----------
bb = layer(); bx0, by0, bx1, by1 = 860, 262, 1850, 462
bb.poly([(1060, 440), (1180, 440), (1115, 535)], (255, 255, 255, 255), 9); bb.rect(bx0, by0, bx1, by1, (255, 255, 255, 255), 9, r=90); bb.poly([(1070, 430), (1171, 430), (1165, 455), (1078, 455)], (255, 255, 255, 255), 0)
bb.text(1355, 360, "СЕН КІМСІҢ?", 122, fill=(215, 25, 45, 255), path=FB)
img = drop(img, bb.img, 8, 12, 12, 150); img = Image.alpha_composite(img, bb.img)

# ---------- 5. 3D title ----------
TT, TS, TX, TY = "БӘРІ МЕНІ ҰМЫТТЫ!", 150, 960, 122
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
img = Image.composite(img, ImageEnhance.Brightness(img).enhance(0.6), vg)
img = ImageEnhance.Contrast(img).enhance(1.08); img = ImageEnhance.Color(img).enhance(1.12)
im = img.resize((W_, H_), Image.LANCZOS)
im.save(OUTD + 'alem-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'alem-preview.png')
print('ok')
