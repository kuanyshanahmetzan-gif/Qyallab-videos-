"""YouTube thumbnail «СЕН КІМСІҢ?!»: Айбек crying in the cold dark outside, his mother behind the warm window does not know him."""
import sys, os, math
os.environ.setdefault('QLAB_SS', '2.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
from kit import *   # noqa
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


# ---------- 1. night wall, snow-cold blue, and the glowing window ----------
bg = grad(PX, (14, 18, 58), (44, 44, 104))
br = layer()
for j in range(19):
    for i in range(13): br.rect(i * 170 - (j % 2) * 85, j * 60, i * 170 - (j % 2) * 85 + 164, j * 60 + 54, (58, 54, 112, 90), 0, r=5)
b = br.img.filter(ImageFilter.GaussianBlur(3 * K)); bg.paste(b, (0, 0), b)
WX0, WY0, WX1, WY1 = 900, 285, 1850, 1030
gl = Image.new('L', PX, 0); ImageDraw.Draw(gl).rectangle([int(v * K) for v in (WX0 - 60, WY0 - 60, WX1 + 60, WY1 + 60)], fill=235)
bg = Image.composite(Image.new('RGB', PX, (255, 185, 80)), bg, gl.filter(ImageFilter.GaussianBlur(75 * K)))
img = bg.convert('RGBA')
room = layer(); room.rect(WX0, WY0, WX1, WY1, (255, 226, 150, 255), 0)
room.rect(WX0 + 60, 380, WX0 + 260, 520, (150, 100, 60, 255), 6, r=6); room.rect(WX0 + 78, 398, WX0 + 242, 502, (190, 225, 240, 255), 3)
for k in range(24): room.poly([(WX0 + k * 40, 640), (WX0 + 20 + k * 40, 622), (WX0 + 40 + k * 40, 640), (WX0 + 20 + k * 40, 658)], (220, 90, 50, 255), 0)
img = Image.alpha_composite(img, room.img.filter(ImageFilter.GaussianBlur(3 * K)))
fam = layer(); mama(fam, 1500, 1590, 1.36, 0, face="think", arms="shrug", look=(-1, 0))
clip = Image.new('L', PX, 0); ImageDraw.Draw(clip).rectangle([int(v * K) for v in (WX0, WY0, WX1, WY1)], fill=255)
f = shade(fam.img, rim=(255, 240, 190), amt=0.14); f.putalpha(ImageChops.multiply(f.split()[3], clip)); img = Image.alpha_composite(img, f)
fr = layer()
for r_ in ((WX0 - 34, WY0 - 34, WX1 + 34, WY0), (WX0 - 34, WY0, WX0, WY1), (WX1, WY0, WX1 + 34, WY1), (WX0 - 34, WY1, WX1 + 34, WY1 + 50)): fr.rect(*r_, (245, 245, 250, 255), 6)
fr.rect(1148, WY0, 1172, WY1, (245, 245, 250, 255), 5)
img = drop(img, fr.img, 0, 10, 14, 140); img = Image.alpha_composite(img, fr.img)
gs = layer(); gs.poly([(WX0 + 60, WY1), (WX0 + 130, WY1), (WX0 + 250, WY0), (WX0 + 190, WY0)], (255, 255, 255, 70)); img = Image.alpha_composite(img, gs.img)

# ---------- 2. Айбек outside, crying, lit by the window from the right ----------
ai = layer(); ai.aibek(450, 1580, 1.5, 0.0, face="cry", arms="down")
al = ai.img.transpose(Image.FLIP_LEFT_RIGHT); al = shade(al, rim=(150, 180, 255), amt=0.2).transpose(Image.FLIP_LEFT_RIGHT)
img = drop(img, ai.img, -16, 16, 22, 160); img = Image.alpha_composite(img, al)

# ---------- 3. counter tag and title ----------
tg = layer(); tg.rect(60, 925, 850, 1045, (215, 30, 45, 255), 8, r=60); tg.text(455, 985, "Сені білетін адам: 0", 62, fill=(255, 255, 255, 255), path=FB)
img = drop(img, tg.img, 8, 10, 8, 150); img = Image.alpha_composite(img, tg.img)
# ---------- 5. 3D title ----------
TT, TS, TX, TY = "СЕН КІМСІҢ?!", 190, 960, 130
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
