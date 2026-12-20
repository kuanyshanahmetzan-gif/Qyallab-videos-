"""«Егер сен ешқашан ауырмасаң ше?» — all scenes (16:9)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from PIL import Image, ImageDraw
import engine as E
from engine import Shot, push, still, shake
from world import *   # noqa
from world import _cv, _short

LN = {(l['scene'], l['idx']): l for l in E.LINES}
SC = E.TL['scenes']
NL = {sc: max(i for (s_, i) in LN if s_ == sc) for sc in range(8)}
def bounds(sc, i):
    a = SC[sc]['start'] if i == 1 else (LN[(sc, i - 1)]['end'] + LN[(sc, i)]['start']) / 2
    if i < NL[sc]:
        b = (LN[(sc, i)]['end'] + LN[(sc, i + 1)]['start']) / 2
    elif sc < 7:
        b = SC[sc + 1]['start']
    else:
        b = E.TL['total'] + 2.0
    return a, b
SH = []
def sh(sc, i, fn, cam=None, trans='cut', a=0.0, b=1.0, tdur=0.35):
    s0, s1 = bounds(sc, i)
    SH.append(Shot(s0 + (s1 - s0) * a, s0 + (s1 - s0) * b, fn, cam=cam, trans=trans, tdur=tdur))
def T_(s, t): return s.start + t
def dim(c, col=(20, 30, 80), a=0.4):
    c.img = Image.blend(c.img, Image.new('RGB', c.img.size, col), a); c.d = ImageDraw.Draw(c.img)
def star_x(c, x, y, r, col=(255, 230, 80), n=8, ow=4):
    pts = []
    for k in range(n * 2):
        ang = k * math.pi / n - math.pi / 2; rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    c.poly(pts, col, ow)
def cross(c, x, y, r, sc=1.0, col=RED):
    if sc <= 0: return
    r *= sc
    c.line([(x - r, y - r), (x + r, y + r)], OUT, 34 * sc); c.line([(x + r, y - r), (x - r, y + r)], OUT, 34 * sc)
    c.line([(x - r, y - r), (x + r, y + r)], col, 22 * sc); c.line([(x + r, y - r), (x - r, y + r)], col, 22 * sc)
def tick(c, x, y, r, sc=1.0):
    if sc <= 0: return
    r *= sc
    c.line([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], OUT, 34 * sc)
    c.line([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], (60, 190, 90), 22 * sc)
def syringe(c, x, y, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    c.poly([R(-120, -22), R(60, -22), R(60, 22), R(-120, 22)], (220, 240, 250), 5 * s)
    c.poly([R(-110, -16), R(10, -16), R(10, 16), R(-110, 16)], (130, 200, 240))
    c.poly([R(60, -8), R(80, -8), R(80, 8), R(60, 8)], (200, 200, 210), 4 * s)
    c.line([R(80, 0), R(170, 0)], (120, 120, 130), 5 * s)
    c.line([R(-120, 0), R(-170, 0)], OUT, 10 * s); c.poly([R(-185, -30), R(-170, -30), R(-170, 30), R(-185, 30)], (200, 200, 210), 4 * s)
def lego(c, x, y, col, s=1.0):
    c.rect(x - 40 * s, y - 20 * s, x + 40 * s, y + 20 * s, col, 4 * s, r=4 * s)
    for k in (-20, 20):
        c.rect(x + k * s - 12 * s, y - 32 * s, x + k * s + 12 * s, y - 20 * s, col, 4 * s, r=3 * s)
def pepper(c, x, y, s=1.0, ang=0.3):
    pts = []
    for k in range(11):
        u = k / 10; w = 34 * (1 - u) ** 0.8 + 3
        pts.append((x + math.cos(ang) * u * 260 * s - math.sin(ang) * w * s, y + math.sin(ang) * u * 260 * s + math.cos(ang) * w * s + math.sin(u * 3) * 30 * s))
    back = []
    for k in range(10, -1, -1):
        u = k / 10; w = 34 * (1 - u) ** 0.8 + 3
        back.append((x + math.cos(ang) * u * 260 * s + math.sin(ang) * w * s, y + math.sin(ang) * u * 260 * s - math.cos(ang) * w * s + math.sin(u * 3) * 30 * s))
    c.poly(pts + back, (215, 35, 30), 5 * s)
    c.line([(x, y), (x - 40 * s, y - 50 * s)], (60, 140, 60), 14 * s)
    c.ell(x - 4 * s, y - 4 * s, 26 * s, 20 * s, (70, 150, 70), 4 * s)
def phone(c, x, y, w, h, inner=None, t=0):
    c.rect(x - w / 2 - 14, y - h / 2 - 14, x + w / 2 + 14, y + h / 2 + 14, (30, 30, 36), 6, r=40)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (250, 250, 252), 0, r=26)
    if inner: inner(c, x, y, w, h)
def heart(c, x, y, r, col=(230, 50, 70), crack=0.0, ow=6):
    pts = []
    for k in range(40):
        a = k / 40 * 2 * math.pi
        hx = 16 * math.sin(a) ** 3; hy = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((x + hx * r / 16, y + hy * r / 16))
    c.poly(pts, col, ow)
    if crack > 0:
        z = [(x, y - r * 0.55), (x - r * 0.15, y - r * 0.2), (x + r * 0.12, y + r * 0.05), (x - r * 0.1, y + r * 0.35), (x, y + r * 0.8)]
        n = max(2, int(len(z) * crack + 0.5))
        c.line(z[:n], OUT, ow * 1.6)
def thermo(c, x, y, s, val="39.8°"):
    c.rect(x - 16 * s, y - 160 * s, x + 16 * s, y + 40 * s, (245, 245, 250), 5 * s, r=16 * s)
    c.rect(x - 7 * s, y - 120 * s, x + 7 * s, y + 40 * s, RED)
    c.ell(x, y + 50 * s, 30 * s, 30 * s, RED, 5 * s)
    label(c, x + 120 * s, y - 120 * s, val, int(44 * s), bg=RED)
def guard(c, x, y, r, on=True, t=0):
    """tiny 'guard' (pain receptor) as a little shield with eyes."""
    col = (255, 210, 60) if on else (150, 150, 160)
    c.poly([(x - r, y - r), (x + r, y - r), (x + r, y), (x, y + r * 1.3), (x - r, y)], col, max(2, r * 0.18))
    if on:
        c.ell(x - r * 0.4, y - r * 0.3, r * 0.18, r * 0.24, OUT); c.ell(x + r * 0.4, y - r * 0.3, r * 0.18, r * 0.24, OUT)
    else:
        c.line([(x - r * 0.6, y - r * 0.3), (x - r * 0.2, y - r * 0.3)], OUT, r * 0.15)
        c.line([(x + r * 0.2, y - r * 0.3), (x + r * 0.6, y - r * 0.3)], OUT, r * 0.15)
        c.text(x + r * 1.1, y - r * 1.2, "z", r * 0.9, fill=WHITE, stroke=3)
def bolt(c, pts, col=(255, 230, 60), w=10):
    c.line(pts, OUT, w + 8); c.line(pts, col, w)
def shooting_star(c, t, x0, y0, x1, y1, k):
    if k <= 0: return
    x = lerp(x0, x1, k); y = lerp(y0, y1, k)
    for j in range(12):
        u = j / 12
        c.ell(lerp(x, x0, u * 0.35), lerp(y, y0, u * 0.35), 14 * (1 - u) + 2, 14 * (1 - u) + 2, (255, 250, 200))
    star_x(c, x, y, 34, (255, 245, 160), 5, 3)


# ---------------------------------------------------------------- backgrounds
@lru_cache(None)
def bg_bedroom_night():
    c = _cv(); use(c, bg_bedroom(True))
    c.rect(160, 220, 520, 560, (25, 30, 70), 8)
    for (x, y) in [(220, 280), (300, 330), (420, 270), (470, 380), (250, 450), (380, 420)]:
        c.ell(x, y, 4, 4, WHITE)
    c.ell(440, 300, 34, 34, (250, 245, 210)); c.ell(455, 290, 30, 30, (25, 30, 70))
    c.rect(150, 210, 530, 570, None, 8) if False else None
    return c.img

@lru_cache(None)
def bg_nightsky():
    c = _cv(); vgrad(c, 0, 1080, (12, 16, 50), (50, 40, 100))
    rng = random.Random(4)
    for _ in range(140):
        x, y, r = rng.uniform(0, 1920), rng.uniform(0, 800), rng.choice([2, 2, 3, 4])
        c.ell(x, y, r, r, (255, 255, 240))
    for k in range(9):   # rooftops
        x = k * 230 - 40; h = 160 + (k * 73) % 140
        c.rect(x, 1080 - h, x + 210, 1080, (20, 22, 45), 0)
        for j in range(3):
            if (k + j) % 2: c.rect(x + 30 + j * 55, 1080 - h + 40, x + 60 + j * 55, 1080 - h + 75, (250, 210, 110))
    return c.img

@lru_cache(None)
def bg_corridor(night=False):
    c = _cv()
    vgrad(c, 0, 760, (235, 240, 238), (215, 225, 222))
    c.rect(0, 520, 1920, 760, (120, 175, 170))
    c.rect(0, 510, 1920, 526, (90, 140, 135))
    c.rect(0, 760, 1920, 1080, (200, 205, 205))
    for k in range(9):
        c.line([(k * 240, 760), (k * 240 - 120, 1080)], (180, 186, 186), 4)
    for x in (300, 1100):
        c.rect(x, 280, x + 220, 760, (170, 200, 220), 7, r=6)
        c.ell(x + 190, 540, 12, 12, (200, 200, 210), 4)
    c.rect(1500, 300, 1800, 480, (255, 255, 255), 6, r=8)
    c.text(1650, 360, "ЕМХАНА", 44, fill=(40, 120, 120), path=FB)
    c.rect(1625, 405, 1675, 465, RED); c.rect(1600, 415, 1700, 455, RED)
    if night: dim(c, (20, 25, 70), 0.45)
    return c.img

@lru_cache(None)
def bg_nurse():
    c = _cv(); use(c, bg_corridor())
    c.rect(0, 0, 1920, 1080, (236, 242, 246))
    c.rect(0, 760, 1920, 1080, (195, 205, 210))
    c.rect(1380, 200, 1800, 560, (250, 250, 252), 6, r=6)   # cabinet
    for k in range(3):
        c.rect(1400, 230 + k * 110, 1780, 320 + k * 110, (225, 235, 240), 4)
        for j in range(5):
            c.rect(1420 + j * 70, 260 + k * 110, 1460 + j * 70, 315 + k * 110, [(240, 120, 120), (120, 180, 240), (250, 220, 120)][j % 3], 3, r=6)
    c.rect(1380, 560, 1800, 760, (215, 225, 230), 6)
    c.rect(200, 240, 560, 520, (255, 255, 255), 6, r=8)
    c.text(380, 300, "ЕКПЕ КЕСТЕСІ", 34, fill=(40, 120, 120), path=FB)
    for k in range(4): c.line([(240, 360 + k * 40), (520, 360 + k * 40)], (180, 190, 200), 6)
    return c.img

@lru_cache(None)
def bg_field():
    c = _cv(); vgrad(c, 0, 520, (120, 190, 245), (200, 230, 250))
    c.rect(0, 470, 1920, 560, (70, 110, 80))
    for k in range(30): c.ell(k * 70, 480, 50, 40, (60, 120, 75))
    c.rect(0, 540, 1920, 1080, (90, 175, 80))
    for k in range(8): c.rect(k * 240, 540, k * 240 + 120, 1080, (100, 185, 90))
    c.line([(0, 760), (1920, 760)], WHITE, 8)
    c.rect(1500, 400, 1880, 620, None) if False else None
    c.line([(1560, 640), (1560, 420), (1880, 420), (1880, 640)], WHITE, 14)
    for k in range(8): c.line([(1560 + k * 40, 420), (1560 + k * 40, 640)], (230, 230, 230), 2)
    return c.img

@lru_cache(None)
def bg_studio():
    c = _cv(); vgrad(c, 0, 1080, (40, 20, 70), (110, 30, 90))
    for k in range(12):
        x = 160 * k
        c.poly([(x, 0), (x + 60, 0), (x + 250, 760), (x + 120, 760)], (70, 40, 110))
    c.rect(0, 760, 1920, 1080, (30, 20, 45))
    c.ell(960, 820, 760, 70, (80, 50, 120))
    c.rect(560, 700, 1360, 760, (230, 230, 240), 6, r=10)   # desk
    c.rect(600, 760, 1320, 900, (200, 60, 90), 6)
    c.text(960, 830, "АЩЫ ШОУ", 56, fill=(255, 220, 60), path=FB, stroke=5)
    for x in (120, 1800):
        c.ell(x, 110, 50, 50, (255, 240, 180), 5)
    return c.img

@lru_cache(None)
def bg_gym():
    c = _cv(); vgrad(c, 0, 760, (90, 80, 75), (70, 62, 58))
    for k in range(10): c.rect(k * 200, 0, k * 200 + 12, 760, (60, 52, 48))
    c.rect(0, 760, 1920, 1080, (60, 70, 120))
    c.rect(1250, 640, 1900, 1080, (210, 50, 50), 6)   # ring corner
    for k in range(3): c.line([(1250, 680 + k * 50), (1900, 680 + k * 50 - 20)], WHITE, 10)
    c.rect(80, 200, 420, 300, (240, 200, 60), 6, r=8); c.text(250, 250, "БОКС", 56, fill=OUT, path=FB)
    return c.img

def bag(c, x, y, t, hit=0.0):
    sw = math.sin(t * 5) * 10 * hit
    c.line([(x, 0), (x + sw * 0.2, y - 330)], (60, 60, 60), 8)
    c.rect(x - 85 + sw, y - 330, x + 85 + sw, y, (180, 40, 40), 7, r=40)
    c.rect(x - 85 + sw, y - 260, x + 85 + sw, y - 240, (40, 40, 40))

@lru_cache(None)
def bg_yard():
    c = _cv(); vgrad(c, 0, 700, (255, 190, 120), (255, 225, 170))
    c.ell(1600, 220, 90, 90, (255, 240, 180))
    c.rect(0, 700, 1920, 1080, (180, 160, 130))
    for k in range(6): c.rect(60 + k * 300, 380, 300 + k * 300, 700, (130, 140, 150) if k % 2 else (120, 128, 140), 6)
    c.rect(500, 380, 1100, 700, (150, 90, 70), 7)   # the garage
    c.rect(560, 470, 1040, 700, (170, 110, 80), 6)
    for k in range(8): c.line([(560, 490 + k * 26), (1040, 490 + k * 26)], (140, 85, 60), 3)
    c.rect(480, 360, 1120, 390, (110, 70, 55), 6)
    for x in (1400, 1700):   # tree
        c.rect(x - 20, 480, x + 20, 700, (110, 75, 50), 5); c.ell(x, 440, 130, 110, (80, 150, 80), 6)
    return c.img

@lru_cache(None)
def bg_hospital(night=False):
    c = _cv(); vgrad(c, 0, 760, (225, 238, 240), (205, 225, 228))
    c.rect(0, 760, 1920, 1080, (190, 200, 205))
    window(c, 1380, 180, 1760, 560, night=night, curtains=(120, 170, 190))
    c.rect(180, 300, 260, 760, (200, 200, 205), 5)   # drip stand
    c.rect(150, 300, 290, 312, (170, 170, 175), 4)
    c.rect(170, 320, 240, 430, (230, 240, 250), 5, r=12)
    c.line([(205, 430), (205, 560), (330, 640)], (170, 200, 220), 5)
    if night: dim(c, (20, 25, 70), 0.4)
    return c.img

def hbed(c, x0, x1, y, head_up=True):
    c.rect(x0, y - 220, x1, y - 170, (245, 245, 250), 6, r=10)
    c.rect(x0 - 20, y - 330, x0 + 20, y, (150, 160, 170), 5, r=8)
    c.rect(x1 - 20, y - 260, x1 + 20, y, (150, 160, 170), 5, r=8)
    for x in (x0 + 40, x1 - 40): c.ell(x, y - 10, 16, 16, OUT)

@lru_cache(None)
def bg_kitchen2(night=False):
    c = _cv(); use(c, bg_kitchen())
    if night: dim(c, (20, 25, 70), 0.42)
    return c.img

@lru_cache(None)
def bg_xray():
    c = _cv(); vgrad(c, 0, 1080, (20, 30, 45), (35, 50, 70))
    c.rect(560, 110, 1360, 950, (15, 25, 35), 10, r=10)
    c.rect(580, 130, 1340, 930, (40, 60, 80))
    return c.img


def s3_fist(c, t, s):
    use(c, bg_gym())
    dim(c, (20, 10, 10), 0.35)
    k = seg(t, 0, 0.8)
    # the glove slides off, the fist is raw
    fist_close(c, 960, 380, 1.3, t, blood=1.0)
    gx = lerp(960, 1650, k); gy = lerp(380, 900, k)
    c.ell(gx, gy, 200, 160, (200, 40, 40), 8); c.ell(gx - 60, gy - 40, 60, 40, (230, 80, 80))
    big_text(c, 960, 960, "қолы қанап кеткен!", 70, pop(t, 1.0, 0.3), fill=(255, 120, 120))

# ---------------- helpers for the realistic close-ups ----------------
def face_inset(c, x, y, r, t, bg=(200, 230, 240), **kw):
    """round close-up of a character's face (clipped to a circle)."""
    tmp = Canvas(bg, size=(2 * r, 2 * r))
    sc = r / 150
    tmp.aibek(r, r + 640 * sc, sc, t, shadow=False, **kw)
    m = Image.new('L', tmp.img.size, 0); ImageDraw.Draw(m).ellipse((0, 0, tmp.img.size[0] - 1, tmp.img.size[1] - 1), fill=255)
    c.ell(x, y, r + 8, r + 8, (255, 255, 255), 7)
    c.img.paste(tmp.img, (int((x - r) * SS), int((y - r) * SS)), m); c.d = ImageDraw.Draw(c.img)

def foot_side(c, x, y, s=1.0, toe_red=0.0, t=0):
    """side view of a bare foot, toes pointing right; (x, y) = tip of the toes on the floor."""
    c.rect(x - 520 * s, y - 520 * s, x - 330 * s, y - 120 * s, NAVY, 7 * s)            # trouser leg
    c.poly([(x - 500 * s, y - 140 * s), (x - 330 * s, y - 150 * s), (x - 250 * s, y - 95 * s), (x - 60 * s, y - 80 * s),
            (x, y - 40 * s), (x, y), (x - 520 * s, y), (x - 540 * s, y - 70 * s)], SKIN, 7 * s)
    c.line([(x - 420 * s, y - 60 * s), (x - 380 * s, y - 70 * s)], (226, 162, 118), 5 * s)   # ankle crease
    for k in range(4):   # toes seen from the side
        tx = x - 20 * s - k * 40 * s
        c.ell(tx, y - 30 * s + k * 3 * s, 28 * s, 30 * s, SKIN, 5 * s)
        c.ell(tx + 10 * s, y - 42 * s + k * 3 * s, 10 * s, 7 * s, (250, 225, 210))   # nails
    if toe_red > 0:
        pulse = 1 + 0.12 * math.sin(t * 14)
        c.ell(x - 18 * s, y - 32 * s, 34 * s * (1 + 0.25 * toe_red) * pulse, 34 * s * (1 + 0.25 * toe_red) * pulse,
              (int(lerp(246, 225, toe_red)), int(lerp(197, 70, toe_red)), int(lerp(154, 70, toe_red))), 5 * s)
        for k in range(3):
            a = -1.2 + k * 0.6
            r0 = 70 * s * pulse
            c.line([(x - 18 * s + math.cos(a) * r0, y - 32 * s + math.sin(a) * r0),
                    (x - 18 * s + math.cos(a) * (r0 + 40 * s), y - 32 * s + math.sin(a) * (r0 + 40 * s))], RED, 7 * s)

def arm_close(c, x0, y0, x1, y1, w=150, sleeve=TEAL, skin=SKIN):
    """close-up of an upper arm leaving a T-shirt sleeve from the left."""
    c.line([(x0, y0), (x1, y1)], OUT, w + 16); c.line([(x0, y0), (x1, y1)], skin, w)
    c.rect(x0 - 260, y0 - w * 0.9, x0 + 60, y0 + w * 0.9, sleeve, 8, r=20)

def plaster(c, x, y, s=1.0):
    c.rect(x - 60 * s, y - 24 * s, x + 60 * s, y + 24 * s, (240, 205, 160), 4 * s, r=14 * s)
    c.rect(x - 22 * s, y - 18 * s, x + 22 * s, y + 18 * s, (250, 235, 210), 0, r=6 * s)

def drops(c, x, y, t, n=3, rate=1.4, fall=160, col=(200, 25, 35), seed=0):
    for k in range(n):
        u = (t * rate + k / n + seed * 0.13) % 1.0
        c.ell(x + (k - n // 2) * 22, y + u * u * fall, 9, 13, col)

def fist_close(c, x, y, s, t, blood=1.0, side=1):
    """big fist seen from the front with scraped knuckles."""
    c.rect(x - 150 * s, y - 40 * s, x + 150 * s, y + 220 * s, SKIN, 8 * s, r=70 * s)
    for k in range(4):
        kx = x - 105 * s + k * 70 * s
        c.ell(kx, y - 20 * s, 42 * s, 46 * s, SKIN, 7 * s)
        if blood > 0:
            c.ell(kx, y - 32 * s, 26 * s, 16 * s, (210, 70, 70))
            c.line([(kx - 18 * s, y - 36 * s), (kx + 16 * s, y - 28 * s)], (150, 20, 30), 4 * s)
    c.line([(x - 150 * s, y + 70 * s), (x - 40 * s, y + 90 * s)], (226, 162, 118), 6 * s)
    c.rect(x - 160 * s, y + 210 * s, x + 160 * s, y + 420 * s, (246, 197, 154), 8 * s)   # wrist
    if blood > 0:
        for k in range(4):
            drops(c, x - 105 * s + k * 70 * s, y + 10 * s, t, n=1, rate=0.9 + k * 0.17, fall=360 * s, seed=k)

def belly_view(c, x, y, s, t, swell=0.0, alarm=False):
    """simple anatomy: belly outline with intestines and the appendix (bottom right of the body = left of screen)."""
    c.rect(x - 300 * s, y - 330 * s, x + 300 * s, y + 330 * s, (250, 215, 185), 8 * s, r=140 * s)
    for k in range(5):   # small intestine loops
        yy = y - 130 * s + k * 55 * s
        pts = [(x - 170 * s + j * 34 * s, yy + math.sin(j * 1.3 + k) * 18 * s) for j in range(11)]
        c.line(pts, (200, 100, 110), 30 * s); c.line(pts, (240, 150, 160), 20 * s)
    c.line([(x - 230 * s, y + 200 * s), (x - 230 * s, y - 230 * s), (x + 230 * s, y - 230 * s), (x + 230 * s, y + 200 * s)],
           (190, 120, 90), 46 * s)   # large intestine frame
    c.line([(x - 230 * s, y + 200 * s), (x - 230 * s, y - 230 * s), (x + 230 * s, y - 230 * s), (x + 230 * s, y + 200 * s)],
           (230, 170, 130), 34 * s)
    pulse = 1 + 0.15 * math.sin(t * 7) * swell
    ax, ay = x - 230 * s, y + 250 * s
    if swell > 0.3:
        glow(c, ax, ay + 40 * s, 120 * s * pulse, (255, 50, 40), int(170 * swell))
    w_ = (26 + 34 * swell) * s * pulse
    c.line([(ax, ay - 30 * s), (ax + 40 * s, ay + 120 * s)], OUT, w_ + 10 * s)
    c.line([(ax, ay - 30 * s), (ax + 40 * s, ay + 120 * s)], (int(lerp(230, 230, swell)), int(lerp(170, 50, swell)), int(lerp(130, 50, swell))), w_)
    if alarm and int(t * 4) % 2 == 0:
        c.text(ax + 40 * s, ay + 160 * s, "!!!", 70 * s, fill=(255, 220, 60), path=FB, stroke=6)

def blood_bag(c, x, y, fill, t):
    c.rect(x - 90, y - 140, x + 90, y + 140, (245, 240, 240), 6, r=26)
    h = 250 * clamp(fill)
    if h > 4: c.rect(x - 80, y + 130 - h, x + 80, y + 130, (190, 20, 35), 0, r=18)
    c.rect(x - 40, y - 190, x + 40, y - 140, (230, 230, 235), 5, r=8)
    c.text(x, y - 60, "0(I)", 40, fill=OUT, path=FB)


# ================================= 0. HOOK =====================================
def s0_hook(c, t, s):
    use(c, bg_bedroom())
    bed(c, 180, 720, 900)
    aibek(c, 1000, 960, 0.92, t, face="happy", arms="up")
    T = T_(s, t)
    items = [("ИНЕ", 1420, 300), ("ЫСТЫҚ", 1460, 480), ("ҚҰЛАУ", 1420, 660)]
    for k, (txt, x, y) in enumerate(items):
        kk = pop(T, 2.2 + k * 0.55, 0.3)
        if kk:
            label(c, x, y, txt, 48, bg=(60, 90, 160), sc=kk)
            cross(c, x + 170, y, 34, kk)
    big_text(c, 560, 200, "0 АУЫРСЫНУ", 110, pop(T, 4.5, 0.35), fill=(255, 214, 40))
sh(0, 1, s0_hook, cam=push(1.0, 1.06, 960, 520, 980, 500))

def s0_ouch(c, t, s):
    use(c, bg_bedroom())
    bed(c, 300, 900, 900)
    hop = abs(math.sin(t * 9)) * 50
    aibek(c, 1050, 960 - hop, 0.92, t, face="pain", arms="phone")
    foot_red = (1050 - 60 * 0.92, 960 - hop - 10)
    glow(c, foot_red[0], foot_red[1], 50 + 10 * math.sin(t * 14), (255, 60, 40), 130)
    big_text(c, 1500, 260, "ОЙ-ОЙ-ОЙ!", 120, pop(t, 0.1, 0.25), fill=(255, 90, 80))
    for k in range(5):
        a = t * 3 + k * 1.25
        star_x(c, 1050 + math.cos(a) * 140, 120 - hop + math.sin(a) * 30, 22, (255, 230, 80), 5, 3)
sh(0, 2, s0_ouch, cam=shake(push(1.1, 1.15, 1000, 540), 6, 25), trans='flash')

def s0_toe(c, t, s):
    c.rect(0, 0, 1920, 1080, (250, 236, 210)); c.rect(0, 780, 1920, 1080, (196, 140, 92))
    for k in range(12): c.line([(k * 170, 780), (k * 170 - 60, 1080)], (170, 118, 75), 4)
    c.rect(1060, 120, 1260, 800, (150, 100, 60), 8, r=10)   # bed leg, close up
    c.rect(1060, 120, 1920, 300, (170, 115, 70), 8)
    c.rect(1080, 60, 1920, 140, (245, 245, 250), 7, r=20)
    hit = 1.5
    if t < hit:
        x = lerp(120, 1060, seg(t, 0.0, hit) ** 1.6)
    else:
        x = 1060 - 60 * seg(t, hit, hit + 0.25) + math.sin(t * 40) * 6 * (1 - seg(t, hit, hit + 0.6))
    red = seg(t, hit + 0.1, hit + 1.4)
    sh_ = math.sin(t * 50) * 10 * (1 - seg(t, hit, hit + 0.4)) if t > hit else 0
    foot_side(c, x + sh_, 800, 1.2, red, t)
    k = pop(t, hit, 0.2)
    if k:
        star_x(c, 1050, 730, 150 * k * (1 - 0.6 * seg(t, hit + 0.4, hit + 1.0)), (255, 230, 80), 10, 6)
        big_text(c, 560, 230, "ТЫҚ!", 170, k, fill=(255, 90, 80))
    big_text(c, 560, 440, "ЕҢ АУЫР СЕЗІМ!", 70, pop(t, hit + 1.6, 0.3), fill=WHITE)
sh(0, 3, s0_toe, cam=push(1.0, 1.12, 900, 560), trans='whip')

def s0_wish(c, t, s):
    use(c, bg_nightsky())
    T = T_(s, t)
    shooting_star(c, t, 300, 120, 1500, 420, seg(t, 0.2, 2.2))
    c.rect(560, 520, 1360, 1080, (60, 50, 70), 8)   # window frame from inside
    c.rect(590, 550, 1330, 1080, None) if False else None
    aibek(c, 960, 1180, 0.9, t, face="sad" if t < 1.4 else "think", arms="think")
sh(0, 4, s0_wish, cam=push(1.0, 1.1, 960, 520, 960, 460), trans='dip', tdur=0.5)

def s0_joke(c, t, s):
    use(c, bg_bedroom_night())
    bed(c, 180, 900, 900, blanket=(60, 120, 190))
    aibek(c, 1300, 960, 0.85, t, face="smile", arms="hips")
    glow(c, 340, 360, 120 + 20 * math.sin(t * 4), (255, 240, 150), 90)
    star_x(c, 340, 360, 40, (255, 240, 150), 5, 3)
sh(0, 5, s0_joke, cam=push(1.0, 1.08))

def s0_morning(c, t, s):
    use(c, bg_bedroom())
    bed(c, 180, 900, 900)
    aibek(c, 1250, 960, 0.85, t, face="surprised" if t > 1.2 else "sleep", arms="down")
    glow(c, 1250, 560, 300, (255, 250, 200), int(80 * seg(t, 1.0, 2.0)))
    for k in range(10):
        a = k / 10 * 6.283 + t * 2
        r = 200 + 30 * math.sin(t * 3 + k)
        c.ell(1250 + math.cos(a) * r, 560 + math.sin(a) * r * 1.3, 8, 8, (255, 240, 120))
sh(0, 6, s0_morning, cam=push(1.0, 1.25, 1250, 560), trans='flash')

def s0_icons(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    aibek(c, 960, 1000, 0.85, t, face="cool", arms="hips")
    for k, (x, y) in enumerate([(380, 360), (1540, 360), (380, 780)]):
        kk = pop(t, 0.3 + k * 0.9, 0.3)
        if not kk: continue
        c.ell(x, y, 150 * kk, 150 * kk, (255, 255, 255), 8)
        if k == 0: syringe(c, x, y, 0.8 * kk, -0.6)
        elif k == 1: flame(c, x, y + 60 * kk, 1.2 * kk, t)
        else:
            c.rect(x - 20 * kk, y - 80 * kk, x + 20 * kk, y + 90 * kk, (150, 100, 60), 5)
            c.rect(x - 70 * kk, y - 110 * kk, x + 70 * kk, y - 50 * kk, (120, 120, 130), 5, r=6)
        cross(c, x + 110, y - 110, 30, kk)
    k = pop(t, 3.5, 0.3)
    if k: big_text(c, 1540, 800, "СУПЕР КҮШ!", 90, k, fill=(255, 214, 40))
sh(0, 7, s0_icons, cam=push(1.0, 1.05), trans='whip')

def s0_hosp(c, t, s):
    use(c, bg_corridor(True))
    for k in range(4):
        c.rect(260 + k * 180, 790, 400 + k * 180, 830, (90, 120, 160), 5, r=8)
    mama(c, 420, 980, 0.6, t, face="cry", arms="phone")
    x = 650 + 120 * math.sin(t * 0.9)   # dad paces
    dad(c, x, 980, 0.62, t, face="sad", arms="hips", walk=t * 5)
    aje(c, 900, 980, 0.56, t, face="cry", arms="phone")
    c.rect(1150, 240, 1450, 320, (40, 20, 20), 6, r=10)
    on = int(t * 2) % 2 == 0
    c.text(1300, 280, "ОТА", 56, fill=(255, 60, 60) if on else (120, 40, 40), path=FB)
sh(0, 8, s0_hosp, cam=push(1.0, 1.12, 800, 600), trans='dip', tdur=0.5)


# ============================ 1. NO PAIN =======================================
def s1_kick(c, t, s):
    use(c, bg_bedroom())
    bed(c, 140, 760, 900)
    kick = abs(math.sin(t * 5)) if t > 1.0 else 0
    aibek(c, 900 - kick * 30, 960, 0.9, t, face="surprised", arms="down")
    big_text(c, 1380, 300, "...ауырмады?!", 80, pop(t, 0.6, 0.3), fill=WHITE)
sh(1, 1, s1_kick, cam=push(1.05, 1.15, 900, 540), trans='flash')

def s1_kick2(c, t, s):
    use(c, bg_bedroom())
    bed(c, 140, 760, 900)
    k = int(t / 1.1)
    p = (t % 1.1) / 1.1
    kick = math.sin(min(1, p * 2) * math.pi)
    aibek(c, 860 - kick * 40, 960, 0.9, t, face="think" if k < 2 else "surprised", arms="hips")
    if p > 0.45 and p < 0.75:
        c.text(760, 760, "тық", 70, fill=(255, 240, 200), path=FB, stroke=6)
    for j in range(min(4, k + 1)):
        cross(c, 1250 + j * 120, 250, 38, 1.0, (120, 120, 130))
    label(c, 1430, 420, "АУЫРСЫНУ: 0", 48, bg=RED)
sh(1, 2, s1_kick2, cam=push(1.0, 1.08))

def s1_lego(c, t, s):
    use(c, bg_bedroom())
    rng = random.Random(3)
    for k in range(14):
        lego(c, rng.uniform(300, 1600), rng.uniform(900, 1040), rng.choice([(220, 50, 50), (60, 120, 220), (250, 200, 40), (60, 170, 90)]), 0.9)
    x = lerp(200, 1100, seg(t, 0.3, 4.5))
    aibek(c, x, 960, 0.85, t, face="cool", arms="down", walk=t * 7)
    k = pop(t, 3.0, 0.3)
    if k:
        label(c, 1350, 260, "АТА-АНАЛАРДЫҢ", 44, bg=(60, 60, 80), sc=k)
        label(c, 1350, 340, "ЕҢ ҮЛКЕН ҚОРҚЫНЫШЫ", 44, bg=RED, sc=k)
sh(1, 3, s1_lego, cam=push(1.0, 1.05, 900, 600, 1050, 600), trans='whip')

def s1_nurbol(c, t, s):
    use(c, bg_corridor())
    aibek(c, 760, 980, 0.78, t, face="cool", arms="hips")
    nurbol(c, 1180, 980, 0.72, t, face="surprised", arms="point")
sh(1, 4, s1_nurbol, cam=push(1.0, 1.08, 960, 520))

def s1_pinch(c, t, s):
    use(c, bg_corridor())
    aibek(c, 760, 980, 0.78, t, face="smile", arms="down")
    nurbol(c, 1060, 980, 0.72, t, face="think", arms="point")
    pinch = abs(math.sin(t * 8)) > 0.5
    c.text(860, 560, "шым!" if pinch else "", 54, fill=(255, 90, 80), path=FB, stroke=6)
sh(1, 5, s1_pinch, cam=push(1.15, 1.25, 900, 560))

def s1_tickle(c, t, s):
    use(c, bg_corridor())
    wig = math.sin(t * 14) * 8
    aibek(c, 760 + wig, 980, 0.78, t, face="happy", arms="up")
    nurbol(c, 1080, 980, 0.72, t, face="happy", arms="point")
    k = pop(t, 0.4, 0.3)
    if k:
        label(c, 520, 300, "ҚЫТЫҚ — ИӘ", 50, bg=(60, 170, 90), sc=k)
    k2 = pop(t, 3.2, 0.3)
    if k2:
        label(c, 1380, 300, "АУЫРСЫНУ", 50, bg=(120, 120, 130), sc=k2)
        guard(c, 1380, 430, 50, on=False)
sh(1, 6, s1_tickle, cam=push(1.0, 1.06), trans='whip')

def s1_pan(c, t, s):
    use(c, bg_kitchen())
    c.rect(1150, 640, 1650, 760, (80, 80, 90), 6, r=6)   # stove
    c.ell(1400, 640, 170, 30, (40, 40, 45), 5)
    c.rect(1250, 590, 1550, 640, (50, 50, 55), 6, r=10)   # pan
    for k in range(3):
        y = 560 - ((t * 60 + k * 50) % 150)
        c.line([(1330 + k * 60, y), (1340 + k * 60, y - 30), (1330 + k * 60, y - 60)], (240, 240, 250), 6)
    aibek(c, 1000, 1000, 0.82, t, face="cool", arms="point")
    glow(c, 1170, 590, 60, (255, 60, 40), 120)
    mama(c, 480, 1000, 0.8, t, face="surprised", arms="up")
sh(1, 7, s1_pan, cam=push(1.0, 1.06), trans='whip')

def s1_pan2(c, t, s):
    use(c, bg_kitchen())
    aibek(c, 1000, 1000, 0.82, t, face="smile", arms="down")
    mama(c, 560, 1000, 0.8, t, face="surprised", arms="think")
sh(1, 8, s1_pan2, cam=push(1.12, 1.2, 800, 560))

def s1_aje(c, t, s):
    use(c, bg_kitchen())
    table(c, 300, 1100, 900)
    cup(c, 600, 720, 1.0, steam=1, t=t)
    aje(c, 1350, 1000, 0.8, t, face="think", arms="think")
    aibek(c, 860, 1000, 0.74, t, face="smile", arms="down")
sh(1, 9, s1_aje, cam=push(1.0, 1.08, 1100, 540))

def s1_guards(c, t, s):
    rays(c, t, (25, 60, 120), (35, 75, 140))
    aibek(c, 960, 1040, 1.1, t, face="smile", arms="down", shadow=False)
    pts = [(860, 300), (1060, 300), (840, 560), (1080, 560), (900, 800), (1020, 800), (780, 640), (1140, 640), (960, 460)]
    for k, (x, y) in enumerate(pts):
        kk = pop(t, 1.0 + k * 0.25, 0.25)
        if kk: guard(c, x, y, 28 * kk, True)
    big_text(c, 480, 300, "КҮЗЕТШІЛЕР", 70, pop(t, 2.5, 0.3), fill=(255, 214, 40))
    label(c, 480, 420, "миллиондаған", 44, sc=pop(t, 3.4, 0.3))
sh(1, 10, s1_guards, cam=push(1.0, 1.08, 960, 520), trans='zoom')

def s1_signal(c, t, s):
    rays(c, t, (25, 60, 120), (35, 75, 140))
    aibek(c, 960, 1040, 1.1, t, face="surprised", arms="down", shadow=False)
    flame(c, 1300, 900, 0.8, t)
    guard(c, 1150, 760, 34, True)
    k = seg(t, 1.0, 2.0)
    path = [(1150, 760), (1250, 600), (1220, 450), (1350, 330)]
    n = max(2, int(len(path) * k + 0.999))
    if k > 0: bolt(c, path[:n])
    brain(c, 1380, 260, 90, t=t)
    k2 = pop(t, 4.0, 0.3)
    if k2: label(c, 1380, 440, "0,1 секунд!", 56, bg=RED, sc=k2)
sh(1, 11, s1_signal, cam=push(1.0, 1.05))

def s1_pull(c, t, s):
    use(c, bg_kitchen())
    c.rect(1150, 640, 1650, 760, (80, 80, 90), 6, r=6)
    flame(c, 1400, 640, 0.9, t)
    pull = seg(t, 1.6, 1.9)
    aibek(c, lerp(1150, 900, pull), 1000, 0.82, t, face="surprised" if pull > 0 else "smile", arms="point" if pull < 0.5 else "up")
    k = pop(t, 0.3, 0.3)
    if k: thought(c, 1420, 250, "ҚОЛЫҢДЫ ТАРТ!", 46, sc=k)
sh(1, 12, s1_pull, cam=push(1.0, 1.06), trans='whip')

def s1_silent(c, t, s):
    rays(c, t, (40, 40, 60), (50, 50, 72))
    aibek(c, 960, 1040, 1.1, t, face="cool", arms="down", shadow=False)
    for (x, y) in [(860, 300), (1060, 300), (840, 560), (1080, 560), (900, 800), (1020, 800), (960, 460)]:
        guard(c, x, y, 28, False)
    big_text(c, 960, 140, "...үнсіз", 90, pop(t, 1.0, 0.3), fill=(200, 200, 220))
sh(1, 13, s1_silent, cam=push(1.0, 1.12, 960, 520), trans='dip', tdur=0.5)


# ============================ 2. SCHOOL ========================================
def s2_queue(c, t, s):
    use(c, bg_corridor())
    shake_ = math.sin(t * 25) * 3
    dauren(c, 1100 + shake_, 980, 0.72, t, face="scared", arms="phone")
    aibek(c, 760, 980, 0.78, t, face="smile", arms="down")
    for k in range(3): kid(c, 1400 + k * 150, 980, 0.62, t, k, face="scared" if k == 1 else "think", arms="down")
sh(2, 1, s2_queue, cam=push(1.0, 1.08, 1000, 540))

def s2_brave(c, t, s):
    use(c, bg_corridor())
    dauren(c, 1100, 980, 0.72, t, face="smile", arms="down")
    aibek(c, 820, 980, 0.78, t, face="cool", arms="hips")
sh(2, 2, s2_brave, cam=push(1.12, 1.2, 950, 520))

def s2_erlan(c, t, s):
    use(c, bg_corridor())
    x = lerp(1900, 1300, seg(t, 0, 1.2))
    erlan(c, x, 980, 0.84, t, face="cool", arms="hips", walk=t * 7 if t < 1.2 else None)
    dauren(c, 760, 980, 0.72, t, face="scared", arms="phone")
    aibek(c, 500, 980, 0.78, t, face="angry" if t > 1.5 else "think", arms="down")
sh(2, 3, s2_erlan, cam=push(1.0, 1.06, 1100, 540), trans='whip')

def s2_shot(c, t, s):
    half = s.dur * 0.4
    if t < half:   # nurse walks in with the syringe, Dauren peeks from the door
        use(c, bg_nurse())
        c.rect(300, 760, 900, 820, (230, 230, 240), 5, r=8)
        aibek(c, 600, 980, 0.8, t, face="cool", arms="down", pose="sit")
        x = lerp(1500, 1050, seg(t, 0, half * 0.8))
        gulnar(c, x, 980, 0.78, t, face="smile", arms="point", walk=t * 6 if t < half * 0.8 else None)
        syringe(c, x - 220, 520, 0.7, math.pi + 0.3)
        dauren(c, 1750, 980, 0.6, t, face="scared", arms="phone", role=None)
        return
    tt = t - half
    c.rect(0, 0, 1920, 1080, (236, 242, 246))
    arm_close(c, 420, 540, 1700, 640, 230)
    wipe = seg(tt, 0.0, 0.8)
    if wipe < 1:
        c.ell(lerp(900, 1100, (math.sin(tt * 12) + 1) / 2), 520, 60, 46, (255, 255, 255), 5)
    c.ell(1000, 540, 120, 60, (235, 210, 185))   # wiped skin
    k = seg(tt, 0.9, 1.3)   # needle goes in
    ang = -2.3
    tip = 1000 + math.cos(ang) * 0, 540
    cx = 1000 - math.cos(ang) * (170 * 1.4) * (1 - 0.25 * k)
    cy = 540 - math.sin(ang) * (170 * 1.4) * (1 - 0.25 * k)
    syringe(c, cx, cy, 1.4, ang)
    push_ = seg(tt, 1.4, 2.6)
    if push_ > 0:
        label(c, 800, 150, "ЕКПЕ: 0 сезім", 50, bg=(60, 120, 200), sc=pop(tt, 1.4, 0.3))
    # small face inset: cool Aibek
    face_inset(c, 1450, 250, 150, t, face="cool", arms="down")
sh(2, 4, s2_shot, cam=push(1.0, 1.08, 820, 540))

def s2_gulnar(c, t, s):
    use(c, bg_nurse())
    gulnar(c, 1000, 980, 0.84, t, face="surprised", arms="up")
    aibek(c, 560, 980, 0.8, t, face="cool", arms="down", pose="sit")
    plaster(c, 560 - 95 * 0.8, 980 - (470 - 150) * 0.8 + 10, 0.5)
sh(2, 5, s2_gulnar, cam=push(1.1, 1.18, 900, 520))

def s2_again(c, t, s):
    use(c, bg_nurse())
    aibek(c, 760, 980, 0.86, t, face="happy", arms="up", pose="sit")
    big_text(c, 1400, 300, "ТАҒЫ!", 140, pop(t, 0.1, 0.25), fill=(255, 214, 40))
    # Dauren in the doorway faints
    fa = seg(t, 0.3, 0.9)
    if fa < 1:
        dauren(c, 1500, 980, 0.66, t, face="scared", arms="up", role=None)
    else:
        c.aibek_rot(1560, 940, 0.66, -88, t, face="sleep", arms="down", cap=False, shirt=(240, 130, 40), ornament=False,
                    hair=(90, 60, 40), shadow=False)
        for k in range(3):
            a = t * 4 + k * 2.1
            star_x(c, 1400 + math.cos(a) * 60, 880 + math.sin(a) * 20, 14, (255, 230, 80), 5, 2)
sh(2, 6, s2_again, cam=push(1.1, 1.2, 960, 540), trans='flash')

def s2_notHuman(c, t, s):
    use(c, bg_corridor())
    erlan(c, 1150, 980, 0.84, t, face="scared", arms="up")
    for k in range(3): kid(c, 1500 + k * 140, 980 - abs(math.sin(t * 6 + k)) * 12, 0.6, t, k, face="surprised", arms="up")
    aibek(c, 650, 980, 0.78, t, face="cool", arms="hips")
    plaster(c, 650 - 95 * 0.78 - 10, 980 - 470 * 0.78 + 20, 0.4)
sh(2, 7, s2_notHuman, cam=push(1.0, 1.06, 1100, 540))

def s2_tests(c, t, s):
    rays(c, t, (240, 150, 40), (250, 170, 60))
    big_text(c, 960, 220, "СЫНАҚТАР", 110, pop(t, 0.2, 0.3), fill=WHITE)
    aibek(c, 960, 1040, 0.8, t, face="cool", arms="hips")
sh(2, 8, s2_tests, cam=push(1.0, 1.05), trans='whip')

def s2_trials(c, t, s):
    use(c, bg_classroom())
    p = min(2, int(t / max(0.1, s.dur / 3)))
    tt = t - p * s.dur / 3
    if p == 0:   # ice water
        c.ell(960, 820, 260, 60, (150, 200, 240), 7); c.rect(700, 820, 1220, 980, (150, 200, 240), 7)
        for k in range(5): c.rect(760 + k * 90, 780, 820 + k * 90, 830, (230, 245, 255), 4, r=8)
        aibek(c, 600, 1000, 0.75, t, face="cool", arms="point")
        label(c, 1500, 260, "5 МИНУТ", 50, bg=(60, 120, 200))
        kid(c, 1450, 1000, 0.6, t, 0, face="surprised", arms="up")
    elif p == 1:   # nettle
        for k in range(14):
            x = 300 + k * 100
            c.line([(x, 1000), (x + 10, 860)], (60, 130, 60), 10)
            for j in range(3): c.ell(x + 10 + (-1) ** j * 25, 900 + j * 30, 26, 12, (70, 150, 70), 3)
        aibek(c, lerp(300, 1300, seg(tt, 0, s.dur / 3)), 1000, 0.75, t, face="cool", arms="down", walk=t * 7)
        label(c, 1500, 260, "ҚАЛАҚАЙ", 50, bg=(60, 150, 70))
    else:   # arm wrestling
        desk(c, 960, 760, 600)
        aibek(c, 700, 980, 0.75, t, face="cool", arms="point")
        erlan(c, 1220, 980, 0.8, t, face="surprised", arms="think")
        label(c, 960, 260, "БІЛЕК КҮРЕСІ: ЖЕҢІС!", 50, bg=RED, sc=pop(tt, 0.6, 0.3))
sh(2, 9, s2_trials, cam=push(1.0, 1.06))

def s2_why(c, t, s):
    rays(c, t, (30, 40, 70), (40, 52, 90))
    aibek(c, 960, 1040, 0.95, t, face="think", arms="down", shadow=False)
    k1 = pop(t, 0.5, 0.3); k2 = pop(t, 3.5, 0.3)
    if k1:
        label(c, 520, 400, "ауырмайды", 50, bg=(120, 120, 130), sc=k1); cross(c, 520, 400, 50, k1)
    if k2:
        label(c, 1400, 400, "тоқтай алмайды", 50, bg=RED, sc=k2)
sh(2, 10, s2_why, cam=push(1.0, 1.1, 960, 500))

def s2_viral(c, t, s):
    use(c, bg_corridor())
    def inner(c, x, y, w, h):
        c.rect(x - w / 2 + 20, y - h / 2 + 30, x + w / 2 - 20, y + 70, (40, 40, 50), 0, r=16)
        c.text(x, y - 60, "▶", 90, fill=WHITE)
        n = int(1_000_000 * seg(t, 0.5, 3.0))
        c.text(x, y + 140, f"{n:,}".replace(",", " "), 48, fill=RED, path=FB)
        c.text(x, y + 200, "қаралым", 32, fill=OUT)
    phone(c, 1350, 520, 360, 640, inner)
    dauren(c, 700, 1000, 0.8, t, face="happy", arms="up")
    for k in range(6):
        y = 900 - ((t * 140 + k * 140) % 700)
        heart(c, 1600 + (k % 2) * 60, y, 24)
sh(2, 11, s2_viral, cam=push(1.0, 1.05), trans='whip')

def s2_check(c, t, s):
    rays(c, t, (180, 40, 50), (200, 55, 65))
    aibek(c, 960, 1040, 1.0, t, face="smile", arms="point")
    k = pop(t, 1.0, 0.3)
    if k: big_text(c, 960, 200, "ТЕКСЕРЕЙІК!", 100, k, fill=WHITE)
sh(2, 12, s2_check, cam=push(1.0, 1.06))

def s2_sub(c, t, s):
    rays(c, t, (180, 40, 50), (200, 55, 65))
    k = pop(t, 0.2, 0.3)
    press = seg(t, 1.2, 1.4) - seg(t, 1.5, 1.7)
    w = 520 * k; h = 150 * k
    col = (230, 40, 40) if t < 1.5 else (120, 120, 130)
    c.rect(960 - w / 2, 540 - h / 2 + press * 10, 960 + w / 2, 540 + h / 2 + press * 10, col, 8, r=30)
    c.text(960, 540 + press * 10, "ЖАЗЫЛУ" if t < 1.5 else "ЖАЗЫЛДЫҢ!", 64 * max(0.01, k), fill=WHITE, path=FB)
    cx = lerp(1500, 1000, seg(t, 0.4, 1.2)); cy = lerp(900, 580, seg(t, 0.4, 1.2))
    c.poly([(cx, cy), (cx, cy + 90), (cx + 25, cy + 68), (cx + 45, cy + 110), (cx + 60, cy + 102), (cx + 40, cy + 62), (cx + 72, cy + 60)], WHITE, 5)
    aibek(c, 330, 1040, 0.7, t, face="happy" if t > 1.6 else "smile", arms="up" if t > 1.6 else "hips")
sh(2, 13, s2_sub, cam=push(1.0, 1.04))
sh(2, 14, s2_sub, cam=push(1.04, 1.1))


# ============================ 3. FAME ==========================================
def s3_host(c, t, s):
    use(c, bg_studio())
    host(c, 600, 980, 0.8, t, face="smile", arms="point")
    aibek(c, 1300, 980, 0.8, t, face="cool", arms="down")
    pepper(c, 900, 640, 0.8)
    label(c, 1330, 150, "ЕҢ АЩЫ БҰРЫШ", 52, bg=RED, sc=pop(t, 0.6, 0.3))
    camera_flash(c, t, 3, 3)
sh(3, 1, s3_host, cam=push(1.0, 1.06), trans='dip', tdur=0.5)

def s3_eat(c, t, s):
    use(c, bg_studio())
    host(c, 600, 980, 0.8, t, face="scared", arms="up")
    chew = abs(math.sin(t * 9))
    aibek(c, 1250, 980 - chew * 4, 0.86, t, face="cool", arms="phone")
    pepper(c, 1200, 430 + chew * 10, 0.45 * (1 - 0.5 * seg(t, 0.2, 1.2)), -1.2)
    for k in range(4):   # audience gasps
        kid(c, 200 + k * 160 + (1200 if k > 1 else 0), 1100, 0.5, t, k, face="surprised", arms="up")
sh(3, 2, s3_eat, cam=push(1.12, 1.22, 1150, 520))

def s3_fake(c, t, s):
    rays(c, t, (150, 30, 30), (170, 45, 40))
    c.ell(960, 640, 420, 230, (235, 120, 130), 10)   # tongue close-up
    c.line([(960, 460), (960, 760)], (210, 95, 110), 10)
    for k, (x, y) in enumerate([(780, 600), (1140, 600), (900, 720), (1040, 720)]):
        guard(c, x, y, 36, True)
        if t > 2.0 and int(t * 4 + k) % 2 == 0:
            c.text(x, y - 80, "ӨРТ!", 40, fill=(255, 230, 60), path=FB, stroke=5)
    pepper(c, 700, 380, 0.6, 0.2)
    big_text(c, 960, 140, "АЩЫЛЫҚ — ДӘМ ЕМЕС", 80, pop(t, 0.8, 0.3), fill=WHITE)
sh(3, 3, s3_fake, cam=push(1.0, 1.06), trans='zoom')

def s3_noreply(c, t, s):
    rays(c, t, (60, 30, 40), (75, 40, 50))
    c.ell(960, 640, 420, 230, (235, 120, 130), 10)
    for (x, y) in [(780, 600), (1140, 600), (900, 720), (1040, 720)]:
        guard(c, x, y, 36, False)
sh(3, 4, s3_noreply, cam=push(1.06, 1.0))

def s3_real(c, t, s):
    rays(c, t, (30, 70, 120), (40, 85, 140))
    big_text(c, 960, 480, "БҰЛ — ШЫН!", 150, pop(t, 0.2, 0.3), fill=(255, 214, 40))
sh(3, 5, s3_real, cam=push(1.0, 1.1), trans='flash')

def s3_cipa(c, t, s):
    rays(c, t, (30, 70, 120), (40, 85, 140))
    k = pop(t, 0.3, 0.35)
    if k:
        c.rect(960 - 640 * k, 200, 960 + 640 * k, 760, (250, 250, 252), 8, r=24)
        if k > 0.9:
            c.text(960, 290, "ТУҒАННАН АУЫРСЫНУДЫ", 56, fill=OUT, path=FB)
            c.text(960, 370, "СЕЗБЕУ", 56, fill=RED, path=FB)
            c.text(960, 470, "өте сирек кездеседі", 42, fill=(90, 90, 100))
            for j, (txt, x) in enumerate([("ыстық", 640), ("сынық", 960), ("кесік", 1280)]):
                kk = pop(t, 3.0 + j * 0.5, 0.3)
                if kk:
                    label(c, x, 620, txt, 42, bg=(60, 90, 160), sc=kk); cross(c, x + 90, 580, 22, kk)
sh(3, 6, s3_cipa, cam=push(1.0, 1.04))

def s3_super(c, t, s):
    rays(c, t, (240, 150, 40), (250, 170, 60))
    aibek(c, 960, 1040, 0.95, t, face="happy", arms="up")
    big_text(c, 960, 160, "СУПЕР КҮШ?", 100, pop(t, 0.3, 0.3), fill=WHITE)
sh(3, 7, s3_super, cam=push(1.0, 1.08))

def s3_danger(c, t, s):
    rays(c, t, (90, 20, 30), (110, 30, 40))
    doctor(c, 700, 1000, 0.85, t, face="sad", arms="think", role=None)
    k = pop(t, 1.5, 0.3)
    if k:
        c.poly([(1350, 250 - 160 * k), (1350 + 190 * k, 250 + 150 * k), (1350 - 190 * k, 250 + 150 * k)], (255, 214, 40), 10)
        c.text(1350, 290, "!", 150 * k, fill=OUT, path=FB)
    label(c, 1350, 560, "ӨТЕ ҚАУІПТІ", 56, bg=RED, sc=pop(t, 2.5, 0.3))
sh(3, 8, s3_danger, cam=push(1.0, 1.08), trans='whip')

def s3_box(c, t, s):
    use(c, bg_gym())
    hit = math.sin(t * 12)
    bag(c, 1000, 760, t, 1.0)
    aibek(c, 780 + hit * 15, 1000, 0.8, t, face="cool", arms="point")
    coach(c, 1450, 1000, 0.82, t, face="surprised", arms="hips")
    if hit > 0.8: c.text(950, 440, "ДҮҢ!", 50, fill=(255, 230, 60), path=FB, stroke=5)
sh(3, 9, s3_box, cam=shake(push(1.0, 1.05), 3, 20), trans='whip')

def s3_tired(c, t, s):
    use(c, bg_gym())
    bag(c, 1000, 760, t, 1.0)
    aibek(c, 800, 1000, 0.84, t, face="smile", arms="point")
    coach(c, 1450, 1000, 0.82, t, face="think", arms="hips")
sh(3, 10, s3_tired, cam=push(1.1, 1.18, 900, 520))

def s3_blood(c, t, s):
    use(c, bg_gym())
    bag(c, 1100, 760, t, 0.2)
    aibek(c, 760, 1000, 0.84, t, face="surprised", arms="phone")
    fx_, fy_ = 760, 1000 - 460 * 0.84
    for k in range(3): drops(c, fx_ - 20 + k * 20, fy_ + 10, t, n=1, rate=1.1 + k * 0.2, fall=330, seed=k)
    c.ell(fx_, 1005, 60, 12, (170, 25, 35))   # small pool on the floor
    coach(c, 1250, 1000, 0.84, t, face="scared", arms="up")
sh(3, 11, s3_fist, cam=push(1.0, 1.12, 960, 420), trans='flash', b=0.5)
sh(3, 11, s3_blood, cam=push(1.05, 1.2, 950, 540), a=0.5)
sh(3, 12, s3_blood, cam=push(1.2, 1.3, 800, 500))

def s3_athletes(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    c.aibek(560, 1000, 0.8, t, face="think", arms="phone", cap=False, shirt=(230, 60, 60), ornament=False, hair=(40, 30, 25))
    c.aibek(1360, 1000, 0.8, t, face="think", arms="hips", cap=False, shirt=(60, 90, 200), ornament=False, hair=(30, 25, 22))
    k = pop(t, 2.2, 0.3)
    if k:
        thought(c, 960, 250, "Тыңдайды", 50, sc=k)
sh(3, 13, s3_athletes, cam=push(1.0, 1.06), trans='whip')

def s3_explain(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    c.aibek(960, 1040, 1.0, t, face="think", arms="down", cap=False, shirt=(230, 60, 60), ornament=False, hair=(40, 30, 25), shadow=False)
    for k, (x, y, txt) in enumerate([(780, 420, "бұлшық ет"), (1150, 700, "буын"), (760, 640, "сүйек")]):
        kk = pop(t, 0.6 + k * 1.2, 0.3)
        if kk:
            guard(c, x, y, 30 * kk, True); label(c, x + (-230 if x < 960 else 230), y, txt, 40, sc=kk)
    k = pop(t, 5.5, 0.3)
    if k: label(c, 960, 140, "Ауырсынусыз боксшы = сынған қол", 46, bg=RED, sc=k)
sh(3, 14, s3_explain, cam=push(1.0, 1.06))

def s3_gloves(c, t, s):
    use(c, bg_gym())
    coach(c, 1200, 1000, 0.84, t, face="sad", arms="down", role=None)
    aibek(c, 760, 1000, 0.84, t, face="sad", arms="down")
    x = lerp(860, 1120, seg(t, 0.5, 1.8))
    c.ell(x, 640, 44, 38, (200, 40, 40), 5); c.ell(x + 40, 660, 44, 38, (200, 40, 40), 5)
sh(3, 15, s3_gloves, cam=push(1.0, 1.08), trans='dip', tdur=0.5)

def s3_garage(c, t, s):
    use(c, bg_yard())
    aibek(c, 800, 380, 0.42, t, face="cool", arms="hips")
    dauren(c, 1300, 1000, 0.72, t, face="surprised", arms="up")
    erlan(c, 1600, 1000, 0.76, t, face="cool", arms="hips", role=None)
    for k in range(2): kid(c, 300 + k * 140, 1000, 0.6, t, k, face="surprised", arms="down")
sh(3, 16, s3_garage, cam=push(1.0, 1.05), trans='whip')

def s3_roof(c, t, s):
    use(c, bg_yard())
    aibek(c, 800, 380, 0.5, t, face="cool", arms="up")
sh(3, 17, s3_roof, cam=push(1.3, 1.45, 820, 300))

def s3_jump(c, t, s):
    use(c, bg_yard())
    k = seg(t, 0.0, 0.5)
    y = lerp(380, 1000, k * k)
    aibek(c, lerp(800, 960, k), y, lerp(0.5, 0.72, k), t, face="happy", arms="up")
    speedlines(c, t, (255, 255, 255), 20, 900, 600)
sh(3, 18, s3_jump, cam=push(1.0, 1.0))

def s3_cheer(c, t, s):
    use(c, bg_yard())
    c.ell(960, 1010, 160, 24, (150, 130, 100))
    aibek(c, 960, 1000, 0.72, t, face="cool", arms="up")
    for k in range(4):
        kid(c, 300 + k * 170 + (900 if k > 1 else 0), 1000 - abs(math.sin(t * 8 + k)) * 30, 0.62, t, k, face="happy", arms="up")
    big_text(c, 960, 200, "ҚАЙ-ҚАЙ!!!", 120, pop(t, 0.0, 0.25), fill=(255, 214, 40))
sh(3, 19, s3_cheer, cam=shake(push(1.0, 1.05), 4, 30), trans='flash')


# ============================ 4. CRACKS ========================================
def s4_limp(c, t, s):
    use(c, bg_corridor())
    lim = abs(math.sin(t * 3.5)) * 25
    aibek(c, lerp(500, 900, seg(t, 0, 3)), 980 + lim, 0.78, t, face="cool", arms="down", walk=t * 3.5)
    dauren(c, 1300, 980, 0.72, t, face="think", arms="point")
    c.ell(lerp(470, 870, seg(t, 0, 3)), 950, 50, 24, (230, 120, 110))
sh(4, 1, s4_limp, cam=push(1.0, 1.06))

def s4_fine(c, t, s):
    use(c, bg_corridor())
    aibek(c, 900, 980, 0.8, t, face="cool", arms="hips")
    dauren(c, 1300, 980, 0.72, t, face="sad", arms="think")
sh(4, 2, s4_fine, cam=push(1.1, 1.18, 1000, 520))

def s4_tongue(c, t, s):
    use(c, bg_kitchen())
    table(c, 300, 1300, 900)
    cup(c, 700, 720, 1.1, steam=1, t=t)
    aibek(c, 1000, 1000, 0.8, t, face="surprised", arms="phone")
    c.ell(1000, 1000 - 670 * 0.8, 20, 14, (230, 80, 90), 3)
    dauren(c, 1450, 1000, 0.74, t, face="surprised", arms="up")
sh(4, 3, s4_tongue, cam=push(1.0, 1.06), trans='whip')

def s4_fight(c, t, s):
    use(c, bg_corridor())
    step = seg(t, 1.0, 2.0) * 120
    aibek(c, 820 + step, 980, 0.82, t, face="angry", arms="point")
    dauren(c, 1300, 980, 0.74, t, face="sad" if t < 5 else "cry", arms="phone")
sh(4, 4, s4_fight, cam=push(1.0, 1.15, 900, 520))

def s4_hurt(c, t, s):
    use(c, bg_corridor())
    x = lerp(1250, 1900, seg(t, 0.6, 3.2))
    dauren(c, x, 980, 0.74, t, face="cry", arms="phone", walk=t * 6 if 0.6 < t < 3.2 else None, role=None)
    aibek(c, 820, 980, 0.82, t, face="angry" if t < 1.2 else "think", arms="hips")
sh(4, 5, s4_hurt, cam=push(1.0, 1.05, 1100, 540), trans='dip', tdur=0.5)

def s4_strange(c, t, s):
    rays(c, t, (40, 40, 70), (50, 50, 85))
    aibek(c, 960, 1040, 1.0, t, face="sad", arms="down", shadow=False)
sh(4, 6, s4_strange, cam=push(1.0, 1.1, 960, 480))

def s4_heart(c, t, s):
    rays(c, t, (40, 40, 70), (50, 50, 85))
    aibek(c, 600, 1040, 1.0, t, face="sad", arms="down", shadow=False)
    heart(c, 1350, 460, 180, crack=seg(t, 0.8, 1.6))
    k = pop(t, 0.8, 0.2)
    if k: big_text(c, 1350, 160, "«шым»", 90, k, fill=WHITE)
    star_x(c, 380, 220, 30 + 6 * math.sin(t * 4), (255, 240, 150), 5, 3)
sh(4, 7, s4_heart, cam=push(1.0, 1.06))

def s4_xray(c, t, s):
    use(c, bg_xray())
    glow(c, 960, 520, 300, (180, 220, 255), 50)
    c.rect(890, 160, 1030, 880, (225, 235, 245), 0, r=60)   # bone
    c.ell(960, 160, 110, 60, (225, 235, 245)); c.ell(960, 880, 110, 60, (225, 235, 245))
    k = seg(t, 1.0, 2.0)
    if k > 0:
        z = [(870, 520), (930, 500), (960, 540), (1000, 510), (1050, 530)]
        c.line(z[:max(2, int(5 * k))], RED, 10)
        glow(c, 960, 520, 80, (255, 60, 60), int(120 * k))
    doctor(c, 1580, 1040, 0.8, t, face="sad", arms="point")
sh(4, 8, s4_xray, cam=push(1.0, 1.06, 1100, 540), trans='zoom')

def s4_mama(c, t, s):
    use(c, bg_corridor())
    T = T_(s, t)
    mf = "cry" if T > LN[(4, 9)]['start'] - 0.2 else "scared"
    mama(c, 700, 980, 0.8, t, face=mf, arms="phone")
    aibek(c, 1100, 980, 0.78, t, face="think", arms="down")
    cast_leg(c, 1100, 980, 0.78)
    doctor(c, 1500, 980, 0.8, t, face="sad", arms="down")
sh(4, 9, s4_mama, cam=push(1.1, 1.2, 800, 520))
sh(4, 10, s4_mama, cam=push(1.1, 1.2, 1100, 520))
sh(4, 11, s4_mama, cam=push(1.1, 1.2, 1400, 520))

@lru_cache(None)
def bg_house():
    c = _cv(); vgrad(c, 0, 1080, (25, 30, 60), (60, 50, 90))
    c.rect(0, 860, 1920, 1080, (40, 60, 40))
    c.rect(560, 420, 1360, 880, (220, 190, 150), 8)
    c.poly([(500, 430), (960, 160), (1420, 430)], (170, 70, 60), 8)
    for x in (680, 1080):
        c.rect(x, 520, x + 160, 680, (255, 220, 120), 6)
    c.rect(900, 680, 1020, 880, (130, 80, 55), 6)
    return c.img
def s4_alarm(c, t, s):
    use(c, bg_house())
    on = int(t * 6) % 2 == 0
    c.ell(960, 360, 50, 50, RED if on else (120, 40, 40), 6)
    if on:
        for k in range(3): c.d.arc([v * SS for v in (960 - 80 - k * 30, 360 - 80 - k * 30, 960 + 80 + k * 30, 360 + 80 + k * 30)], 300, 60, fill=RED, width=int(6 * SS))
    flame(c, 760, 600, 0.7, t); flame(c, 1160, 600, 0.7, t)
    label(c, 960, 960, "АУЫРСЫНУ = ДАБЫЛ", 56, bg=RED, sc=pop(t, 0.3, 0.3))
sh(4, 12, s4_alarm, cam=push(1.0, 1.06), trans='whip')

def s4_alarm2(c, t, s):
    use(c, bg_house())
    off = t > 2.5
    on = (int(t * 6) % 2 == 0) and not off
    c.ell(960, 360, 50, 50, RED if on else (90, 90, 100), 6)
    if off: cross(c, 960, 360, 50, 1.0, (150, 150, 160))
    sz = 0.7 + (0.6 * seg(t, 2.5, 5.5))
    flame(c, 760, 600, sz, t); flame(c, 1160, 600, sz, t); flame(c, 960, 500, sz * 0.9, t)
sh(4, 13, s4_alarm2, cam=push(1.0, 1.1))

def s4_silentbody(c, t, s):
    rays(c, t, (40, 40, 70), (50, 50, 85))
    aibek(c, 960, 1040, 1.0, t, face="cool", arms="down", walk=t * 6, shadow=False)
    c.line([(930, 920), (960, 950), (940, 980)], RED, 8)
    k = pop(t, 0.8, 0.3)
    if k: thought(c, 1500, 260, "ОТЫР!", 60, sc=k)
    if t > 4.5: cross(c, 1500, 260, 80, pop(t, 4.5, 0.3))
sh(4, 14, s4_silentbody, cam=push(1.0, 1.06))

def s4_dad(c, t, s):
    use(c, bg_living())
    dad(c, 700, 1000, 0.82, t, face="smile", arms="think", pose="sit")
    aibek(c, 1200, 1000, 0.78, t, face="think", arms="down")
    cast_leg(c, 1200, 1000, 0.78)
    k = pop(t, 1.0, 0.35)
    if k:   # flashback cloud
        c.ell(1500, 330, 330 * k, 220 * k, (245, 230, 200), 8)
        if k > 0.9:
            c.rect(1600, 260, 1630, 500, (120, 80, 50), 5); c.ell(1615, 230, 110, 80, (90, 150, 80), 5)
            fy = lerp(260, 470, seg(t, 2.5, 3.5))
            c.aibek(1500, fy, 0.22, t, face="surprised", arms="up", cap=False, shirt=(80, 110, 160), ornament=False, hair=(40, 32, 28), shadow=False)
sh(4, 15, s4_dad, cam=push(1.0, 1.05), trans='dip', tdur=0.5)

def s4_dad2(c, t, s):
    use(c, bg_living())
    dad(c, 700, 1000, 0.82, t, face="smile", arms="down", pose="sit")
    aibek(c, 1150, 1000, 0.8, t, face="think", arms="down")
    cast_leg(c, 1150, 1000, 0.8)
sh(4, 16, s4_dad2, cam=push(1.12, 1.2, 1050, 520))
sh(4, 17, s4_dad2, cam=push(1.12, 1.2, 800, 520))

def s4_memory(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    brain(c, 960, 420, 180, t=t)
    for k in range(3):
        kk = pop(t, 1.5 + k * 1.5, 0.3)
        if kk: label(c, 960 + (k - 1) * 420, 820, ["ауырды", "есте сақтадым", "қайталамаймын"][k], 44, bg=(60, 90, 160), sc=kk)
sh(4, 18, s4_memory, cam=push(1.0, 1.06), trans='whip')

def s4_twice(c, t, s):
    rays(c, t, (90, 20, 30), (110, 30, 40))
    for k, (txt, x) in enumerate([("1: АЯҚ", 640), ("2: ТІЛ", 1280)]):
        kk = pop(t, 0.5 + k * 1.2, 0.3)
        if kk: label(c, x, 480, txt, 70, bg=RED, sc=kk)
    big_text(c, 960, 800, "САБАҚ ЖОҚ", 90, pop(t, 3.0, 0.3), fill=WHITE)
sh(4, 19, s4_twice, cam=push(1.0, 1.05))

def s4_chat(c, t, s):
    use(c, bg_bedroom_night())
    def inner(c, x, y, w, h):
        c.rect(x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 90, (60, 120, 200), 0, r=26)
        c.text(x, y - h / 2 + 45, "Дәурен", 38, fill=WHITE, path=FB)
        word = "кешір"
        n = int(seg(t, 0.5, 1.5) * 5) - int(seg(t, 2.0, 2.6) * 5)
        c.rect(x - w / 2 + 20, y + h / 2 - 100, x + w / 2 - 20, y + h / 2 - 30, (240, 240, 245), 4, r=30)
        c.text(x - w / 2 + 50, y + h / 2 - 65, word[:max(0, n)] + ("|" if int(t * 3) % 2 else ""), 40, fill=OUT, anchor="lm")
    phone(c, 960, 540, 420, 760, inner)
sh(4, 20, s4_chat, cam=push(1.0, 1.15, 960, 640))

def s4_hero(c, t, s):
    use(c, bg_bedroom_night())
    bed(c, 300, 1100, 900)
    aibek(c, 1350, 960, 0.85, t, face="sad", arms="phone")
    big_text(c, 600, 260, "1 000 000", 80, pop(t, 0.5, 0.3), fill=(255, 120, 130))
    if t > 2.8: label(c, 600, 420, "0 хабарлама", 48, bg=(60, 60, 80), sc=pop(t, 2.8, 0.3))
sh(4, 21, s4_hero, cam=push(1.0, 1.08))


# ============================ 5. APPENDIX ======================================
def s5_night(c, t, s):
    use(c, bg_bedroom_night())
    bed(c, 500, 1400, 920)
    c.aibek(950, 790, 0.62, t, pose="sit", face="sleep", arms="down", shadow=False)
    blanket(c, 700, 560, 1340)
    big_text(c, 960, 160, "СОЛ ТҮНІ...", 90, pop(t, 0.3, 0.3), fill=WHITE)
sh(5, 1, s5_night, cam=push(1.0, 1.1), trans='dip', tdur=0.6)

def s5_appendix(c, t, s):
    rays(c, t, (40, 30, 60), (52, 40, 78))
    belly_view(c, 900, 430, 0.85, t, swell=seg(t, 1.0, 4.5), alarm=t > 3.5)
    label(c, 1500, 640, "соқыр ішек", 52, bg=RED, sc=pop(t, 1.8, 0.3))
    k = pop(t, 3.0, 0.3)
    if k: label(c, 1500, 760, "қабынып жатыр", 44, bg=(60, 60, 80), sc=k)
sh(5, 2, s5_appendix, cam=push(1.0, 1.08, 960, 540))

def s5_usual(c, t, s):
    use(c, bg_living())
    bend = 18 + 6 * math.sin(t * 5)
    c.aibek_rot(960, 640, 0.82, -bend, t, face="pain", arms="phone", cap=False, shirt=(120, 80, 170), ornament=False,
                hair=(30, 25, 25), shadow=False)
    glow(c, 990, 720, 60 + 10 * math.sin(t * 10), (255, 50, 40), 150)
    label(c, 960, 160, "Әдетте: өте қатты ауырады", 52, bg=(60, 60, 80), sc=pop(t, 0.5, 0.3))
    k = pop(t, 3.0, 0.3)
    if k: label(c, 1500, 900, "→ дәрігерге!", 48, bg=RED, sc=k)
sh(5, 3, s5_usual, cam=push(1.0, 1.06), trans='whip')

def s5_fever(c, t, s):
    use(c, bg_bedroom_night())
    bed(c, 500, 1400, 920)
    sway = math.sin(t * 2.2) * 10
    aibek(c, 950 + sway, 790, 0.62, t, face="sad", arms="down", pose="sit", shadow=False)
    hx, hy = 950 + sway, 790 - (690 + 150) * 0.62 + 40
    glow(c, hx, hy + 40, 90, (255, 70, 60), 90)   # flushed face
    for k in range(2): drops(c, hx - 60 + k * 120, hy - 40, t, n=1, rate=0.8, fall=90, col=(150, 210, 250), seed=k)
    blanket(c, 700, 560, 1340)
    temp = lerp(37.2, 39.8, seg(t, 0.3, 3.0))
    thermo(c, 1600, 500, 1.2, f"{temp:.1f}°")
    for k in range(3):
        a = t * 2 + k * 2.1
        star_x(c, hx + math.cos(a) * 90, hy - 110 + math.sin(a) * 26, 16, (255, 240, 150), 5, 3)
sh(5, 4, s5_fever, cam=push(1.0, 1.08))

def s5_mama(c, t, s):
    use(c, bg_bedroom_night())
    bed(c, 300, 1200, 920)
    aibek(c, 750, 790, 0.62, t, face="sad", arms="down", pose="sit", shadow=False)
    blanket(c, 700, 360, 1140)
    x = lerp(1800, 1100, seg(t, 0, 1.0)) if s.start == bounds(5, 5)[0] else 1100
    mama(c, x, 1000, 0.82, t, face="scared", arms="point" if x < 1200 else "down", walk=t * 7 if x > 1100.5 else None)
    if x < 1150: drops(c, 750 + 60, 790 - 820 * 0.62, t, n=1, rate=0.7, fall=60, col=(150, 210, 250))
sh(5, 5, s5_mama, cam=push(1.0, 1.08, 1100, 520))
sh(5, 6, s5_mama, cam=push(1.12, 1.2, 800, 600))

def s5_ambulance(c, t, s):
    use(c, bg_night_street())
    x = lerp(-300, 750, seg(t, 0, 2.2)); Y0 = 0
    c.rect(x - 260, 610, x + 260, 810, (250, 250, 252), 7, r=20)
    c.rect(x + 120, 540, x + 260, 670, (250, 250, 252), 7, r=14)
    c.rect(x - 40, 670, x + 40, 750, RED); c.rect(x - 15, 640, x + 15, 780, RED)
    c.rect(x - 255, 720, x + 255, 750, RED)
    on = int(t * 6) % 2
    c.rect(x - 60, 580, x + 60, 610, (60, 120, 255) if on else RED, 5, r=6)
    for k in (-150, 160): c.ell(x + k, 815, 45, 45, OUT); c.ell(x + k, 815, 20, 20, (180, 180, 190))
    glow(c, x, 595, 100, (60, 120, 255) if on else (255, 40, 40), 90)
    if t > 1.2:
        label(c, 1500, 220, "Анаң түсінді", 52, bg=(130, 70, 160), sc=pop(t, 1.2, 0.3))
sh(5, 7, s5_ambulance, cam=push(1.0, 1.05), trans='whip')

def s5_surgeon(c, t, s):
    use(c, bg_corridor(True))
    surgeon(c, 1250, 980, 0.84, t, face="think", arms="point")
    mama(c, 700, 980, 0.8, t, face="cry", arms="phone")
    c.rect(1450, 380, 1830, 640, (25, 30, 40), 8, r=12)   # scan screen
    belly_view(c, 1640, 510, 0.3, t, swell=1.0, alarm=True)
    on = int(t * 2) % 2 == 0
    c.rect(1150, 160, 1450, 240, (40, 20, 20), 6, r=10)
    c.text(1300, 200, "ОТА", 56, fill=(255, 60, 60) if on else (120, 40, 40), path=FB)
sh(5, 8, s5_surgeon, cam=push(1.0, 1.08, 1100, 540), trans='dip', tdur=0.5)
sh(5, 9, s5_surgeon, cam=push(1.15, 1.25, 760, 520))

def s5_dauren(c, t, s):
    use(c, bg_corridor(True))
    x = lerp(300, 1000, seg(t, 0, 1.3))
    dauren(c, x, 980, 0.74, t, face="scared" if t > 1.3 else "sad", arms="phone" if t > 1.3 else "down", walk=t * 8 if t < 1.3 else None)
    surgeon(c, 1450, 980, 0.84, t, face="surprised", arms="down", role=None)
    mama(c, 520, 980, 0.8, t, face="cry", arms="phone", role=None)
sh(5, 10, s5_dauren, cam=push(1.0, 1.1, 1000, 520), trans='whip')

def s5_donate(c, t, s):
    c.rect(0, 0, 1920, 1080, (236, 242, 246)); c.rect(0, 800, 1920, 1080, (195, 205, 210))
    # close-up of Dauren's arm on the armrest
    c.rect(200, 700, 1500, 780, (90, 120, 160), 6, r=20)
    arm_close(c, 420, 620, 1400, 640, 170, sleeve=(240, 130, 40))
    shake_ = math.sin(t * 30) * 3
    c.ell(1400 + shake_, 640, 110, 90, SKIN, 7)   # fist
    for k in range(4): c.line([(1360 + k * 22 + shake_, 590), (1360 + k * 22 + shake_, 690)], (226, 162, 118), 4)
    c.rect(640, 560, 700, 700, (60, 110, 200), 5, r=8)   # tourniquet band
    nx_ = 900
    c.line([(nx_ + 40, 600), (nx_ + 160, 520)], (200, 200, 210), 6)   # needle
    c.rect(nx_ + 150, 490, nx_ + 220, 540, (230, 235, 240), 5, r=8)
    fill = seg(t, 0.5, s.dur)
    tube = [(nx_ + 220, 515), (nx_ + 420, 420), (1500, 260)]
    c.line(tube, (240, 240, 245), 16)
    n = max(2, int(3 * min(1, fill * 4) + 0.5))
    c.line(tube[:n], (190, 20, 35), 10)
    blood_bag(c, 1600, 260, fill, t)
    # Dauren's face inset: eyes shut, brave, shaking
    face_inset(c, 430 + shake_, 270, 160, t, face="sleep", arms="down", cap=False, shirt=(240, 130, 40),
               ornament=False, hair=(90, 60, 40))
    drops(c, 510, 190, t, n=1, rate=0.6, fall=60, col=(150, 210, 250))
sh(5, 11, s5_donate, cam=push(1.0, 1.12, 850, 560), trans='dip', tdur=0.5)

def s5_hero(c, t, s):
    rays(c, t, (240, 150, 40), (250, 170, 60))
    dauren(c, 960, 1040, 1.0, t, face="smile", arms="hips")
    plaster(c, 960 - 160, 1040 - 420, 0.7)
    big_text(c, 960, 160, "НАҒЫЗ БАТЫР", 110, pop(t, 0.6, 0.3), fill=WHITE)
sh(5, 12, s5_hero, cam=push(1.0, 1.08))


# ============================ 6. PAIN RETURNS ==================================
def s6_ouch(c, t, s):
    use(c, bg_hospital())
    hbed(c, 500, 1400, 980)
    aibek(c, 950, 850, 0.62, t, face="pain" if t < 1.6 else "happy", arms="phone" if t < 1.6 else "up", pose="sit", shadow=False)
    blanket(c, 745, 560, 1340, col=(170, 210, 230))
    glow(c, 1000, 760, 60 + 10 * math.sin(t * 12), (255, 60, 40), 120)
    big_text(c, 1500, 260, "АУЫРАДЫ!", 110, pop(t, 0.4, 0.25), fill=(255, 90, 80))
sh(6, 1, s6_ouch, cam=shake(push(1.0, 1.06), 5, 25), trans='flash')

def s6_mama(c, t, s):
    use(c, bg_hospital())
    hbed(c, 400, 1300, 980)
    aibek(c, 850, 850, 0.62, t, pose="sit", face="happy", arms="up", shadow=False)
    blanket(c, 745, 460, 1240, col=(170, 210, 230))
    mama(c, 1550, 1000, 0.82, t, face="surprised", arms="up", role=None)
sh(6, 2, s6_mama, cam=push(1.0, 1.06))

def s6_star(c, t, s):
    use(c, bg_hospital(True))
    hbed(c, 300, 1100, 980)
    c.aibek(700, 850, 0.62, t, pose="sit", face="think", arms="phone", shadow=False)
    blanket(c, 745, 360, 1040, col=(170, 210, 230))
    shooting_star(c, t, 1420, 220, 1720, 420, seg(t, 3.5, 5.5))
    glow(c, 1570, 320, 70, (255, 240, 150), int(80 * seg(t, 4.0, 6.0)))
sh(6, 3, s6_star, cam=push(1.0, 1.15, 1300, 420), trans='dip', tdur=0.6)

def s6_guards(c, t, s):
    rays(c, t, (240, 150, 40), (250, 170, 60))
    aibek(c, 960, 1040, 1.0, t, face="happy", arms="up", shadow=False)
    pts = [(860, 300), (1060, 300), (840, 560), (1080, 560), (900, 800), (1020, 800), (960, 460)]
    for k, (x, y) in enumerate(pts):
        guard(c, x, y, 28, t > 1.0 + k * 0.4)
    big_text(c, 960, 140, "ҚАЙТА ОРАЛДЫ!", 90, pop(t, 6.0, 0.3), fill=WHITE)
sh(6, 4, s6_guards, cam=push(1.0, 1.06))

def s6_visit(c, t, s):
    use(c, bg_hospital())
    hbed(c, 200, 1000, 980)
    aibek(c, 600, 850, 0.62, t, pose="sit", face="sad", arms="down", shadow=False)
    blanket(c, 745, 260, 940, col=(170, 210, 230))
    dauren(c, 1300, 1000, 0.76, t, face="smile", arms="down")
sh(6, 5, s6_visit, cam=push(1.0, 1.08, 900, 520), trans='whip')
sh(6, 6, s6_visit, cam=push(1.12, 1.2, 1200, 520))
sh(6, 7, s6_visit, cam=push(1.12, 1.2, 700, 560))

def s6_erlan(c, t, s):
    use(c, bg_hospital())
    hbed(c, 200, 1000, 980)
    aibek(c, 600, 850, 0.62, t, pose="sit", face="happy" if t > 5 else "smile", arms="down", shadow=False)
    blanket(c, 745, 260, 940, col=(170, 210, 230))
    dauren(c, 1200, 1000, 0.76, t, face="happy" if t > 6 else "smile", arms="down")
    erlan(c, 1550, 1000, 0.8, t, face="sad", arms="think")
sh(6, 8, s6_erlan, cam=push(1.0, 1.08, 1100, 520))

def s6_laugh(c, t, s):
    use(c, bg_hospital())
    hbed(c, 200, 1000, 980)
    aibek(c, 600, 850, 0.62, t, pose="sit", face="happy", arms="phone", shadow=False)
    blanket(c, 745, 260, 940, col=(170, 210, 230))
    for k, x in enumerate((1200, 1550)):
        j = abs(math.sin(t * 9 + k)) * 15
        (dauren if k == 0 else erlan)(c, x, 1000 - j, 0.78, t, face="happy", arms="phone", role=None)
    big_text(c, 1380, 220, "ХА-ХА-ХА", 80, pop(t, 0.2, 0.25), fill=(255, 214, 40))
sh(6, 9, s6_laugh, cam=push(1.0, 1.05))

def s6_moral(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    aibek(c, 600, 1040, 1.0, t, face="smile", arms="down", shadow=False)
    guard(c, 1300, 480, 140, True)
    big_text(c, 1300, 820, "ЕҢ АДАЛ КҮЗЕТШІ", 70, pop(t, 2.5, 0.3), fill=WHITE)
sh(6, 10, s6_moral, cam=push(1.0, 1.06), trans='dip', tdur=0.5)

def s6_two(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    k1 = pop(t, 0.3, 0.3); k2 = pop(t, 2.5, 0.3)
    if k1:
        c.aibek(560, 760, 0.45 * k1, t, face="sad", arms="phone", shadow=False)
        label(c, 560, 860, "Дене: «тоқта»", 50, bg=RED, sc=k1)
    if k2:
        heart(c, 1360, 520, 150 * k2)
        label(c, 1360, 860, "Жүрек: «кешір»", 50, bg=(130, 70, 160), sc=k2)
sh(6, 11, s6_two, cam=push(1.0, 1.05))

def s6_listen(c, t, s):
    rays(c, t, (240, 150, 40), (250, 170, 60))
    aibek(c, 960, 1040, 1.0, t, face="smile", arms="hips", shadow=False)
    big_text(c, 960, 160, "ЕКЕУІН ДЕ ТЫҢДА", 90, pop(t, 0.2, 0.3), fill=WHITE)
sh(6, 12, s6_listen, cam=push(1.0, 1.08))

def mosquito(c, x, y, s, t):
    c.ell(x, y, 30 * s, 12 * s, (60, 60, 70), 3)
    w = math.sin(t * 60) * 0.5 + 0.5
    c.ell(x - 5 * s, y - 20 * s - 10 * w * s, 22 * s, 10 * s, (220, 230, 245), 3)
    c.line([(x + 28 * s, y), (x + 60 * s, y + 10 * s)], OUT, 4)
def s6_mosq(c, t, s):
    use(c, bg_yard())
    bit = t > 0.5
    aibek(c, 900, 1000, 0.85, t, face="pain" if 0.5 < t < 1.5 else ("happy" if t >= 1.5 else "cool"), arms="phone" if t < 1.5 else "up")
    cast_leg(c, 900, 1000, 0.85)
    if bit: glow(c, 900 - 40, 1000 - 400 * 0.85, 30, (255, 80, 80), 140)
    mx = 1000 + math.sin(t * 7) * 60; my = 460 + math.cos(t * 9) * 30
    if t < 2.2: mosquito(c, mx, my, 1.3, t)
    big_text(c, 1450, 220, "ОЙ-ОЙ-ОЙ!!!", 100, pop(t, 0.5, 0.25), fill=(255, 90, 80))
sh(6, 13, s6_mosq, cam=push(1.0, 1.08), trans='whip')

def s6_thanks(c, t, s):
    use(c, bg_yard())
    aibek(c, 900, 1000, 0.85, t, face="happy", arms="up")
    cast_leg(c, 900, 1000, 0.85)
    mosquito(c, 1400 + t * 120, 300 - t * 40, 1.1, t)
sh(6, 14, s6_thanks, cam=push(1.05, 1.15, 950, 520))


# ============================ 7. CTA ===========================================
def s7_cta(c, t, s):
    rays(c, t, (180, 40, 50), (200, 55, 65))
    aibek(c, 520, 1040, 0.95, t, face="smile", arms="point")
    k = pop(t, 1.0, 0.3)
    if k:
        c.rect(1000, 260, 1800, 560, (255, 255, 255), 8, r=30)
        c.text(1400, 340, "Бір күн ауырмасаң,", 46 * max(0.01, k), fill=OUT, path=FB)
        c.text(1400, 420, "не істер едің?", 46 * max(0.01, k), fill=OUT, path=FB)
        c.text(1400, 500, "комментарийге жаз", 38 * max(0.01, k), fill=(90, 90, 100))
    k2 = pop(t, 9.0, 0.3)
    if k2:
        c.rect(1400 - 260 * k2, 700, 1400 + 260 * k2, 840, (230, 40, 40), 8, r=30)
        c.text(1400, 770, "ЖАЗЫЛУ", 60 * max(0.01, k2), fill=WHITE, path=FB)
sh(7, 1, s7_cta, cam=push(1.0, 1.04), trans='dip', tdur=0.5)

SH.sort(key=lambda x: x.start)
E.TIMERS[:] = [(SC[2]['start'], SC[2]['start'] + 3.5, "1-КҮН"), (bounds(3, 16)[0], bounds(3, 16)[0] + 3.5, "2-КҮН"),
               (SC[4]['start'], SC[4]['start'] + 3.5, "3-КҮН"), (LN[(3, 9)]['start'] - 0.4, LN[(3, 12)]['end'], "20:00")]
