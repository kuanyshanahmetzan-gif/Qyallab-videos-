"""«Егер сен әкеңнің денесінде оянсаң ше?» — all scenes (16:9)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from PIL import Image, ImageDraw
import engine as E
from engine import Shot, push, still, shake
from world import *   # noqa
from world import _cv, _short, _g, _say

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



# =============================================================== cast for this episode
SUITC = (45, 55, 85)
def papa(c, x, y, s, t=0, face="smile", arms="down", suit=False, inside=False, role="dad", **kw):
    """the father's body (role 'dad' = whoever is inside speaks with the dad voice)."""
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(SUITC if suit else (80, 110, 160)), tie=suit,
            pants=(40, 45, 60) if suit else (55, 55, 65), ornament=False, hair=(40, 32, 28), mustache=(55, 40, 32),
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
    if inside: tag(c, x, y, s, "АЙБЕК", (240, 190, 40), kw.get("pose") == "sit")

def ab(c, x, y, s, t=0, face="smile", arms="down", inside=False, **kw):
    """Aibek's body; inside=True: the father is inside (wears a tie, tagged)."""
    if inside: kw.setdefault("tie", True)
    aibek(c, x, y, s, t, face=face, arms=arms, **kw)
    if inside: tag(c, x, y, s, "ӘКЕСІ", (60, 100, 180), kw.get("pose") == "sit")

def tag(c, x, y, s, txt, col, sit=False):
    label(c, x + 175 * s, y - (610 if sit else 760) * s, txt, max(18, 30 * s / 0.8), bg=col)

def boss(c, x, y, s, t=0, face="angry", arms="down", **kw):
    suit(c, x, y, s, t, face=face, arms=arms, col=(35, 35, 45), hair=(150, 150, 150), role="boss", glasses=True, **kw)

def asxat(c, x, y, s, t=0, face="smile", arms="down", **kw):
    suit(c, x, y, s, t, face=face, arms=arms, col=(70, 120, 110), hair=(30, 25, 25), role="asxat", **kw)


# =============================================================== props
def pocket_watch(c, x, y, r, t, run=True, glow_=0.0):
    if glow_ > 0: glow(c, x, y, r * 2.2, (255, 240, 150), int(140 * glow_))
    c.line([(x, y - r), (x, y - r - 30)], (200, 160, 60), 8)
    c.ell(x, y - r - 40, 16, 16, (220, 180, 70), 5)
    c.ell(x, y, r, r, (220, 180, 70), 7)
    c.ell(x, y, r * 0.84, r * 0.84, (252, 248, 235), 4)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.line([(x + math.cos(a) * r * 0.68, y + math.sin(a) * r * 0.68), (x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78)], OUT, 4)
    a1 = -math.pi / 2 + (int(t) * 0.105 if run else 0.0)
    a2 = -math.pi / 2 - 0.5
    c.line([(x, y), (x + math.cos(a2) * r * 0.45, y + math.sin(a2) * r * 0.45)], OUT, 8)
    c.line([(x, y), (x + math.cos(a1) * r * 0.7, y + math.sin(a1) * r * 0.7)], RED, 5)
    c.ell(x, y, 8, 8, OUT)

def shelf(c, x, y, w=360):
    c.rect(x - w / 2, y, x + w / 2, y + 22, (150, 100, 60), 5)

def laptop(c, x, y, s=1.0, screen=(70, 130, 200)):
    c.poly([(x - 120 * s, y), (x + 120 * s, y), (x + 140 * s, y + 18 * s), (x - 140 * s, y + 18 * s)], (190, 190, 200), 4)
    c.rect(x - 110 * s, y - 160 * s, x + 110 * s, y, (60, 60, 70), 5, r=8)
    c.rect(x - 98 * s, y - 148 * s, x + 98 * s, y - 12 * s, screen)

def car(c, x, y, s=1.0, wipe=0.0, horn=0.0, t=0):
    c.rect(x - 330 * s, y - 170 * s, x + 330 * s, y - 40 * s, (200, 60, 50), 7, r=40 * s)
    c.poly([(x - 200 * s, y - 165 * s), (x - 130 * s, y - 290 * s), (x + 150 * s, y - 290 * s), (x + 230 * s, y - 165 * s)], (200, 60, 50), 7)
    c.poly([(x - 175 * s, y - 170 * s), (x - 120 * s, y - 270 * s), (x + 5 * s, y - 270 * s), (x + 5 * s, y - 170 * s)], (170, 215, 240), 5)
    c.poly([(x + 25 * s, y - 170 * s), (x + 25 * s, y - 270 * s), (x + 140 * s, y - 270 * s), (x + 205 * s, y - 170 * s)], (170, 215, 240), 5)
    for wx in (-200, 210):
        c.ell(x + wx * s, y - 40 * s, 62 * s, 62 * s, (40, 40, 45), 6); c.ell(x + wx * s, y - 40 * s, 26 * s, 26 * s, (190, 190, 200))
    c.ell(x + 320 * s, y - 120 * s, 20 * s, 14 * s, (255, 240, 150), 4)
    if wipe:
        a = math.sin(t * 14) * 0.7
        px, py = x + 160 * s, y - 172 * s
        c.line([(px, py), (px + math.cos(-math.pi / 2 + a) * 100 * s, py + math.sin(-math.pi / 2 + a) * 100 * s)], OUT, 7)
    if horn:
        for k in range(3):
            r = (40 + k * 40 + (t * 200) % 40) * s
            c.d.arc([v * SS for v in (x + 330 * s - r, y - 120 * s - r, x + 330 * s + r, y - 120 * s + r)], -40, 40, fill=OUT, width=int(6 * SS))
        big_text(c, x + 520 * s, y - 330 * s, "БА-АП!", 70, horn, fill=(255, 220, 60))

def bus(c, x, y, s=1.0):
    c.rect(x - 520 * s, y - 380 * s, x + 520 * s, y - 50 * s, (240, 190, 40), 8, r=40 * s)
    for k in range(6):
        c.rect(x - 470 * s + k * 160 * s, y - 330 * s, x - 340 * s + k * 160 * s, y - 200 * s, (170, 215, 240), 5, r=10)
    for wx in (-330, 330):
        c.ell(x + wx * s, y - 50 * s, 66 * s, 66 * s, (40, 40, 45), 6); c.ell(x + wx * s, y - 50 * s, 28 * s, 28 * s, (190, 190, 200))
    label(c, x, y - 140 * s, "№ 32", 40, bg=(40, 40, 50))

def paper(c, x, y, w, h, lines_=4, ang=0, col=(252, 252, 248)):
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, 5, r=6)
    for k in range(lines_):
        yy = y - h / 2 + 50 + k * (h - 80) / max(1, lines_)
        c.line([(x - w / 2 + 30, yy), (x + w / 2 - 30, yy)], (190, 195, 210), 5)

def envelope(c, x, y, s, txt, col=(250, 245, 230)):
    c.rect(x - 150 * s, y - 90 * s, x + 150 * s, y + 90 * s, col, 5, r=6)
    c.line([(x - 150 * s, y - 90 * s), (x, y), (x + 150 * s, y - 90 * s)], (190, 180, 160), 4)
    label(c, x, y + 40 * s, txt, 30 * s, bg=RED)

def bun(c, x, y, s=1.0):
    c.ell(x, y, 90 * s, 55 * s, (220, 165, 90), 5)
    c.ell(x - 20 * s, y - 20 * s, 30 * s, 12 * s, (240, 200, 130))

def dishes(c, x, y, n, t):
    for k in range(n):
        c.ell(x + math.sin(k * 1.7) * 12, y - k * 22, 95, 26, (245, 245, 250), 4)
    for k in range(5):
        c.ell(x + 140 + math.sin(t * 3 + k) * 30, y - 120 - ((t * 60 + k * 40) % 200), 10 + k % 3 * 4, 10 + k % 3 * 4, (220, 235, 255), 3)

def domra(c, x, y, s=1.0, ang=-0.5):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    c.ell(*R(0, 0), 70 * s, 55 * s, (170, 100, 50), 5)
    c.line([R(60, 0), R(330, 0)], (130, 75, 40), 16 * s)
    c.line([R(60, -5), R(330, -5)], (240, 230, 200), 2)

def shards(c, x, y, k):
    for i in range(6):
        a = i * 1.05
        r = 40 + 110 * k
        px, py = x + math.cos(a) * r, y + math.sin(a) * r * 0.25
        c.poly([(px - 16, py), (px, py - 14), (px + 18, py + 4), (px, py + 10)], (240, 240, 250), 3)

def chart(c, x0, y0, x1, y1, t, fall=True):
    c.rect(x0, y0, x1, y1, WHITE, 7, r=10)
    pts = [(0, 0.8), (0.25, 0.65), (0.45, 0.4), (0.6, 0.2), (0.75, 0.55), (1.0, 0.3)]
    k = seg(t, 0.2, 2.5)
    n = max(2, int(len(pts) * k + 0.999))
    pp = [(lerp(x0 + 40, x1 - 40, a), lerp(y0 + 40, y1 - 40, b)) for a, b in pts[:n]]
    c.line(pp, (60, 150, 90), 10)
    if k >= 1:
        star_x(c, pp[3][0], pp[3][1] - 30, 30, (255, 220, 60), 5, 3)

def drawing(c, x, y, s=1.0):
    c.rect(x - 160 * s, y - 120 * s, x + 160 * s, y + 120 * s, (150, 100, 60), 8)
    c.rect(x - 140 * s, y - 100 * s, x + 140 * s, y + 100 * s, (252, 250, 240))
    # crayon dad + kid holding hands
    c.ell(x - 50 * s, y - 50 * s, 22 * s, 22 * s, None, 4) if False else None
    for (cx, h, col) in ((-50, 1.0, (60, 100, 200)), (50, 0.65, (240, 190, 40))):
        hx = x + cx * s; top = y + (55 - 120 * h) * s
        c.ell(hx, top, 18 * s, 18 * s, (250, 210, 170), 3)
        c.line([(hx, top + 18 * s), (hx, y + 40 * s)], col, 6)
        c.line([(hx, y + 40 * s), (hx - 15 * s, y + 80 * s)], col, 5); c.line([(hx, y + 40 * s), (hx + 15 * s, y + 80 * s)], col, 5)
    c.line([(x - 50 * s, y - 10 * s), (x, y + 10 * s), (x + 50 * s, y + 5 * s)], (230, 80, 60), 5)
    c.text(x, y + 95 * s, "МЕНІҢ ӘКЕМ — СУПЕРБАТЫР", 18 * s, fill=(200, 60, 50), path=FB)

def red_grade(c, x, y, k, txt="3"):
    if k <= 0: return
    c.ell(x, y, 80 * k, 80 * k, None) if False else None
    big_text(c, x, y, txt, 170, k, fill=RED, stroke=10)
    c.d.ellipse([v * SS for v in (x - 110 * k, y - 110 * k, x + 110 * k, y + 110 * k)], outline=RED, width=int(10 * SS))

def tears(c, x, y, s, t):
    for k in range(2):
        yy = y + ((t * 120 + k * 60) % 140) * s
        c.ell(x + (k * 2 - 1) * 42 * s, yy, 8 * s, 12 * s, (120, 190, 250))

def sweat(c, x, y, s, t):
    for k in range(3):
        yy = y + ((t * 90 + k * 50) % 120) * s
        c.ell(x + (k - 1) * 70 * s, yy, 9 * s, 13 * s, (150, 210, 255), 3)

def mirror_frame(c, x0, y0, x1, y1):
    c.rect(x0 - 24, y0 - 24, x1 + 24, y1 + 24, (200, 170, 110), 8, r=20)
    c.rect(x0, y0, x1, y1, (205, 230, 240), 5, r=12)
    c.line([(x0 + 40, y0 + 80), (x0 + 120, y0 + 20)], (240, 250, 255), 10)


# =============================================================== backgrounds
@lru_cache(None)
def bg_bath():
    c = _cv(); c.rect(0, 0, 1920, 1080, (225, 238, 245))
    for i in range(0, 1920, 120):
        for j in range(0, 760, 120): c.rect(i, j, i + 120, j + 120, None, 3) if False else c.line([(i, 0), (i, 760)], (200, 215, 225), 3)
    for j in range(0, 760, 120): c.line([(0, j), (1920, j)], (200, 215, 225), 3)
    c.rect(0, 760, 1920, 1080, (150, 170, 190))
    c.rect(560, 620, 1360, 760, (250, 250, 252), 6, r=20)
    return c.img

@lru_cache(None)
def bg_office(late=False):
    c = _cv(); vgrad(c, 0, 760, (232, 236, 242), (215, 222, 232))
    for x in (120, 700, 1280):
        c.rect(x, 120, x + 480, 520, (130, 180, 220), 8)
        for k in range(6):
            bx = x + 20 + k * 78; h = 140 + (k * 57) % 160
            c.rect(bx, 520 - h, bx + 60, 520, (90, 110, 140) if not late else (40, 50, 80))
            for j in range(3): c.rect(bx + 15, 520 - h + 20 + j * 40, bx + 30, 520 - h + 35 + j * 40, (255, 230, 140) if late else (200, 220, 240))
    c.rect(0, 760, 1920, 1080, (150, 155, 165))
    if late: dim(c, (60, 40, 90), 0.3)
    return c.img

@lru_cache(None)
def bg_meeting():
    c = _cv(); vgrad(c, 0, 760, (230, 230, 236), (214, 214, 224))
    c.rect(0, 760, 1920, 1080, (120, 110, 105))
    c.rect(1180, 150, 1820, 560, (40, 45, 55), 8, r=10)
    return c.img

@lru_cache(None)
def bg_street():
    c = _cv(); vgrad(c, 0, 700, (150, 205, 245), (215, 235, 250))
    for k in range(8):
        x = k * 250; h = 260 + (k * 91) % 220
        c.rect(x, 700 - h, x + 220, 700, [(210, 180, 150), (180, 190, 205), (220, 200, 170)][k % 3], 5)
        for j in range(3):
            for i in range(3): c.rect(x + 25 + i * 65, 700 - h + 30 + j * 70, x + 60 + i * 65, 700 - h + 70 + j * 70, (170, 210, 235), 3)
    c.rect(0, 700, 1920, 760, (190, 190, 190)); c.rect(0, 760, 1920, 1080, (95, 95, 105))
    for k in range(6): c.rect(k * 360 + 60, 905, k * 360 + 240, 925, WHITE)
    return c.img

@lru_cache(None)
def bg_concert():
    c = _cv(); vgrad(c, 0, 1080, (60, 20, 40), (30, 10, 25))
    c.rect(200, 120, 1720, 640, (90, 25, 45))
    for k in range(14):
        x = 200 + k * 110
        c.rect(x, 100, x + 70, 660, (170, 30, 50), 4)
    c.rect(150, 640, 1770, 720, (150, 100, 60), 6)
    c.ell(960, 380, 360, 300, (255, 240, 200)) if False else None
    c.rect(0, 720, 1920, 1080, (40, 20, 30))
    for j in range(3):
        for k in range(12): c.rect(40 + k * 160, 860 + j * 80, 160 + k * 160, 920 + j * 80, (120, 30, 45), 4, r=10)
    return c.img

@lru_cache(None)
def bg_balcony():
    c = _cv(); vgrad(c, 0, 1080, (15, 20, 55), (60, 45, 100))
    rng = random.Random(9)
    for _ in range(90): c.ell(rng.uniform(0, 1920), rng.uniform(0, 420), 2, 2, (255, 255, 240))
    c.ell(1580, 170, 60, 60, (250, 245, 210))
    for k in range(12):
        x = k * 170 - 30; h = 200 + (k * 67) % 260
        c.rect(x, 760 - h, x + 150, 760, (25, 28, 55))
        for j in range(5):
            for i in range(3):
                if (i + j + k) % 3: c.rect(x + 18 + i * 42, 760 - h + 20 + j * 46, x + 40 + i * 42, 760 - h + 44 + j * 46, (250, 210, 110))
    c.rect(0, 760, 1920, 1080, (80, 70, 90))
    c.rect(0, 700, 1920, 720, (150, 150, 165), 5)
    for k in range(25): c.rect(k * 80 + 20, 720, k * 80 + 32, 900, (150, 150, 165), 3)
    c.rect(0, 890, 1920, 910, (150, 150, 165), 5)
    return c.img

@lru_cache(None)
def bg_rewind():
    c = _cv(); vgrad(c, 0, 1080, (30, 20, 60), (90, 40, 110))
    return c.img


# =============================================================== 0. HOOK + ARGUMENT
def s0_hook(c, t, s):
    use(c, bg_bedroom())
    aibek(c, 960, 980, 0.92, t, face="happy", arms="up")
    k = pop(t, 0.9, 0.3)
    if k:
        papa(c, 1500, 980, 0.62 * k, t, face="surprised", arms="up", role=None)
        big_text(c, 1500, 260, "?!", 120, k, fill=(255, 214, 40))
    for j in range(2):
        a = t * 3 + j * math.pi
        bolt(c, [(1180 + math.cos(a) * 20, 400), (1250, 470), (1220, 500), (1300, 580)], w=10) if k else None
sh(0, 1, s0_hook, cam=push(1.0, 1.08, 960, 520, 1060, 500))

def s0_mirror(c, t, s, scream=True):
    use(c, bg_bath())
    mirror_frame(c, 660, 140, 1260, 600)
    # reflection: the dad's face in the mirror
    sh_ = math.sin(t * 40) * 8 if scream else 0
    c.aibek(960 + sh_, 1180, 1.1, t, face="scared" if scream else "surprised", arms="up" if scream else "think", cap=False, shirt=(80, 110, 160),
            ornament=False, hair=(40, 32, 28), mustache=(55, 40, 32), shadow=False, talk=_say(c, "dad", 960, 1180, 1.1))
    c.rect(560, 620, 1360, 760, (250, 250, 252), 6, r=20)
    if scream: big_text(c, 330, 380, "А-А-А!!!", 100, pop(t, 0.1, 0.25), fill=(255, 90, 80))
sh(0, 2, s0_mirror, cam=shake(push(1.0, 1.15, 960, 400), 7, 28), trans='flash')

def s0_m_work(c, t, s):
    use(c, bg_office())
    c.rect(300, 700, 1100, 730, (200, 160, 110), 5)
    laptop(c, 700, 700, 1.3)
    papa(c, 560, 990, 0.95, t, face="scared", arms="phone", suit=True, inside=True)
    sweat(c, 560, 990 - 900 * 0.95, 0.95, t)
    boss(c, 1450, 990, 0.95, t, face="angry", arms="point")
    for k in range(6):
        y = 200 + ((t * 260 + k * 120) % 500)
        envelope(c, 1000 + (k % 3) * 120, y, 0.45, "ХАТ")
sh(0, 3, s0_m_work, cam=push(1.0, 1.1, 900, 540), trans='whip', a=0.0, b=0.62)

def s0_m_mustache(c, t, s):
    use(c, bg_bath()); mirror_frame(c, 660, 140, 1260, 600)
    c.aibek(960, 1180, 1.1, t, face="surprised", arms="think", cap=False, shirt=(80, 110, 160), ornament=False,
            hair=(40, 32, 28), mustache=(55, 40, 32), shadow=False)
    c.rect(560, 620, 1360, 760, (250, 250, 252), 6, r=20)
    big_text(c, 330, 380, "МҰРТ?!", 110, pop(t, 0.2), fill=(255, 214, 40))
sh(0, 3, s0_m_mustache, cam=push(1.15, 1.3, 960, 420), trans='zoom', a=0.62, b=1.0)

def s0_m_school(c, t, s):
    use(c, bg_classroom())
    desk(c, 760, 800, 320)
    ab(c, 760, 980, 0.8, t, face="scared", arms="think", inside=True)
    paper(c, 1250, 380, 360, 260, 3)
    red_grade(c, 1330, 420, pop(t, 0.8, 0.3))
    k = pop(t, 1.6, 0.3)
    if k: erlan(c, 1650, 980, 0.84 * k, t, face="cool", arms="hips", role=None)
sh(0, 4, s0_m_school, cam=push(1.0, 1.08, 1000, 520), trans='whip')

def s0_rule(c, t, s):
    rays(c, t, (40, 25, 80), (55, 35, 100))
    pocket_watch(c, 960, 430, 200, 23 * 3600 + 59 * 60 + t * 6, glow_=0.6)
    big_text(c, 960, 720, "ТҮН ОРТАСЫНА ДЕЙІН", 84, pop(t, 0.5, 0.3), fill=(255, 214, 40))
    big_text(c, 960, 820, "бір-біріңді түсінбесеңдер...", 54, pop(t, 1.6, 0.3), fill=WHITE)
    k = pop(t, 3.2, 0.3)
    if k: big_text(c, 960, 200, "МӘҢГІ!", 120, k, fill=(255, 90, 80))
sh(0, 5, s0_rule, cam=shake(push(1.0, 1.12), 3, 10), trans='flash')

def s0_rewind(c, t, s):
    use(c, bg_rewind())
    for k in range(18):
        y = (k * 70 + t * 900) % 1150 - 40
        c.line([(0, y), (1920, y + 30)], (120, 80, 160), 6)
    pocket_watch(c, 960, 430, 170, -t * 40)
    big_text(c, 960, 800, "БІР КҮН БҰРЫН", 120, pop(t, 0.2, 0.3), fill=WHITE)
sh(0, 6, s0_rewind, cam=push(1.1, 1.0), trans='dip', tdur=0.4)

def s0_living(c, t, s, a_face="happy", d_face="think", a_arms="down", d_arms="phone", watch=False):
    use(c, bg_living())
    shelf(c, 960, 380); pocket_watch(c, 960, 320, 46, 0, run=False)
    c.rect(1080, 760, 1700, 790, (200, 160, 110), 5)
    laptop(c, 1360, 760, 1.0)
    papa(c, 1450, 990, 0.95, t, face=d_face, arms=d_arms)
    ab(c, 700, 990, 0.8, t, face=a_face, arms=a_arms, shirt=(240, 240, 245), ornament=False)
    c.ell(700, 610, 60, 30, (240, 240, 245)) if False else None

def s0_ask(c, t, s): s0_living(c, t, s, "happy", "think", "up")
sh(0, 7, s0_ask, cam=push(1.0, 1.06, 1000, 540), trans='cut')
def s0_later(c, t, s): s0_living(c, t, s, "sad", "think", "down")
sh(0, 8, s0_later, cam=push(1.12, 1.2, 1350, 470))
def s0_always(c, t, s): s0_living(c, t, s, "angry", "think", "hips")
sh(0, 9, s0_always, cam=push(1.12, 1.18, 760, 470))
def s0_phone(c, t, s):
    s0_living(c, t, s, "sad", "angry", "phone", "point")
sh(0, 10, s0_phone, cam=push(1.0, 1.08, 1100, 520))
def s0_easy(c, t, s):
    s0_living(c, t, s, "angry", "angry", "point", "hips")
    for k, w in enumerate(["ЖҰМЫС?", "ОҢАЙ!"]):
        label(c, 300, 300 + k * 110, w, 44, bg=(200, 60, 60), sc=pop(t, 1.0 + k * 1.2))
sh(0, 11, s0_easy, cam=shake(push(1.1, 1.2, 760, 480), 3, 20))
def s0_try(c, t, s): s0_living(c, t, s, "angry", "angry", "hips", "point")
sh(0, 12, s0_try, cam=push(1.12, 1.2, 1350, 470))

def s0_grab(c, t, s):
    use(c, bg_living())
    shelf(c, 960, 380)
    k = seg(t, 0.6, 1.4)
    glow_ = seg(t, 1.4, 2.4)
    pocket_watch(c, 960, 320, 46 + 30 * glow_, t * 4, run=glow_ > 0, glow_=glow_)
    ab(c, lerp(640, 820, k), 990, 0.8, t, face="angry", arms="point" if k > 0.5 else "hips", shirt=(240, 240, 245), ornament=False)
    papa(c, lerp(1320, 1120, k), 1000, 0.92, t, face="angry", arms="point" if k > 0.5 else "hips", role="dad", flip=True) if False else \
        papa(c, lerp(1320, 1120, k), 1000, 0.92, t, face="angry", arms="point" if k > 0.5 else "hips")
    if glow_ > 0.6:
        c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (255, 255, 255)), (glow_ - 0.6) * 1.8 if glow_ < 1 else 0.7); c.d = ImageDraw.Draw(c.img)
sh(0, 13, s0_grab, cam=push(1.0, 1.25, 960, 420))

def s0_aje(c, t, s):
    use(c, bg_hall())
    aje(c, 960, 990, 0.82, t, face="surprised", arms="think")
    pocket_watch(c, 1350, 420, 90, t * 8, glow_=0.5 + 0.3 * math.sin(t * 6))
    big_text(c, 1350, 600, "ТЫҚ... ТЫҚ...", 60, pop(t, 0.5), fill=(255, 214, 40))
sh(0, 14, s0_aje, cam=push(1.0, 1.1, 1100, 500), trans='flash')


# =============================================================== 1. MORNING
def s1_hands(c, t, s):
    use(c, bg_bedroom())
    bed(c, 160, 1100, 900, blanket=(150, 70, 90))
    papa(c, 1350, 990, 1.0, t, face="surprised", arms="up", inside=True)
    big_text(c, 1350, 160, "КІМНІҢ ҚОЛЫ?", 70, pop(t, 0.8), fill=(255, 214, 40))
sh(1, 1, s1_hands, cam=push(1.05, 1.2, 1350, 420), trans='dip', tdur=0.5)

def s1_mirror(c, t, s): s0_mirror(c, t, s, True)
sh(1, 2, s1_mirror, cam=shake(push(1.0, 1.15, 960, 400), 7, 28), trans='flash')

def s1_short(c, t, s):
    use(c, bg_bedroom())
    bed(c, 160, 1000, 900)
    hop = abs(math.sin(t * 8)) * 40
    ab(c, 1250, 990 - hop, 0.78, t, face="scared", arms="up", inside=True)
    for k in range(2):
        c.line([(1180 + k * 140, 1010), (1180 + k * 140, 1060)], RED, 8)
    big_text(c, 560, 200, "ҚЫСҚА?!", 90, pop(t, 0.6), fill=(255, 90, 80))
sh(1, 3, s1_short, cam=shake(push(1.0, 1.08, 1200, 560), 4, 22), trans='whip')

def s1_hall(c, t, s, faces=("scared", "scared"), arms=("point", "point")):
    use(c, bg_hall())
    papa(c, 760, 990, 0.95, t, face=faces[0], arms=arms[0], inside=True)
    ab(c, 1200, 990, 0.78, t, face=faces[1], arms=arms[1], inside=True)
def s1_mama(c, t, s):
    if t < 1.2:
        s1_hall(c, t, s)
        big_text(c, 960, 200, "А-А-А!", 110, pop(t, 0.0), fill=(255, 90, 80))
    else:
        use(c, bg_kitchen())
        mama(c, 960, 990, 0.82, t, face="angry", arms="hips")
sh(1, 4, s1_mama, cam=push(1.0, 1.06))
def s1_whisp(c, t, s): s1_hall(c, t, s, ("scared", "think"), ("think", "down"))
sh(1, 5, s1_whisp, cam=push(1.15, 1.25, 860, 470))
sh(1, 6, s1_whisp, cam=push(1.15, 1.25, 1150, 500))

def s1_kitchen(c, t, s, nb_face="happy", nb_arms="up", d_face="smile", money=0.0):
    use(c, bg_kitchen())
    table(c, 520, 1400, 780)
    nurbol(c, 1150, 990, 0.62, t, face=nb_face, arms=nb_arms)
    papa(c, 750, 990, 0.95, t, face=d_face, arms="down" if not money else "point", inside=True)
    ab(c, 1550, 990, 0.78, t, face="scared" if money else "think", arms="phone" if money else "down", inside=True)
    if money:
        k = pop(t, 0.1, 0.3)
        label(c, 1000, 560, "20 000 ₸", 54 * max(0.05, k), bg=(60, 160, 90))
        big_text(c, 380, 150, "ЖИЫРМА МЫҢ?!", 70, pop(t, 0.4), fill=(255, 90, 80))
sh(1, 7, lambda c, t, s: s1_kitchen(c, t, s), cam=push(1.0, 1.1, 1000, 520), trans='whip')
sh(1, 8, lambda c, t, s: s1_kitchen(c, t, s, "happy", "up", "scared"), cam=push(1.12, 1.2, 800, 480))
sh(1, 9, lambda c, t, s: s1_kitchen(c, t, s, "sad", "down", "sad"), cam=push(1.2, 1.32, 1150, 560))
sh(1, 10, lambda c, t, s: s1_kitchen(c, t, s, "happy", "up", "smile"), cam=push(1.0, 1.06))
sh(1, 11, lambda c, t, s: s1_kitchen(c, t, s, "surprised", "up", "happy", money=1.0), cam=shake(push(1.0, 1.1, 1200, 520), 4, 20))


# =============================================================== 2. ON THE WAY
def s2_tie(c, t, s):
    use(c, bg_hall())
    papa(c, 760, 990, 0.95, t, face="think", arms="down", suit=True, inside=True)
    ab(c, 1180, 990, 0.78, t, face="angry", arms="point", inside=True)
    k = seg(t, 0.5, 3.0)
    c.line([(760 - 30, 990 - 560 * 0.95), (760 + math.sin(t * 6) * 40, 990 - 300 * 0.95 - 40 * k)], RED, 14)
sh(2, 1, s2_tie, cam=push(1.0, 1.1, 950, 500), trans='dip', tdur=0.5)
def s2_test(c, t, s):
    use(c, bg_hall())
    papa(c, 760, 990, 0.95, t, face="cool", arms="hips", suit=True, inside=True)
    ab(c, 1180, 990, 0.78, t, face="cool" if s.end - s.start > 0 and t > 0 else "think", arms="hips", inside=True)
sh(2, 2, s2_test, cam=push(1.12, 1.2, 800, 480))
sh(2, 3, s2_test, cam=push(1.12, 1.2, 1150, 500))

def s2_car(c, t, s):
    use(c, bg_yard())
    car(c, 900, 1000, 1.25, wipe=1.0 if t > 2.0 else 0.0, horn=pop(t, 2.6, 0.2) if t > 2.6 else 0.0, t=t)
    # the dad body behind the wheel (only head/shoulders visible)
    c.aibek(860, 1080, 0.55, t, face="happy" if t < 2.0 else "scared", arms="up" if t > 2.0 else "down", cap=False, shirt=SUITC,
            tie=True, ornament=False, hair=(40, 32, 28), mustache=(55, 40, 32), shadow=False, talk=_say(c, "dad", 860, 1080, 0.55))
    car(c, 900, 1000, 1.25) if False else None
sh(2, 4, s2_car, cam=push(1.0, 1.08, 900, 600), trans='whip')
def s2_knock(c, t, s):
    use(c, bg_yard())
    car(c, 760, 1000, 1.15, wipe=1.0, t=t)
    c.aibek(720, 1060, 0.5, t, face="scared", arms="up", cap=False, shirt=SUITC, tie=True, ornament=False, hair=(40, 32, 28),
            mustache=(55, 40, 32), shadow=False, talk=_say(c, "dad", 720, 1060, 0.5))
    ab(c, 1400, 990, 0.8, t, face="angry", arms="point", inside=True)
    c.aibek(1700, 990, 0.3, t, face="scared", arms="up", cap=False, shirt=(240, 150, 60), ornament=False) if False else None
sh(2, 5, s2_knock, cam=push(1.0, 1.06, 1000, 560))
sh(2, 6, s2_knock, cam=push(1.12, 1.2, 800, 560))
def s2_stop(c, t, s):
    use(c, bg_street())
    c.rect(1300, 420, 1340, 760, (90, 90, 100), 4); label(c, 1320, 420, "АЯЛДАМА", 34, bg=(40, 110, 170))
    papa(c, 800, 990, 0.95, t, face="sad", arms="down", suit=True, inside=True)
    ab(c, 1080, 990, 0.78, t, face="smile", arms="down", inside=True)
sh(2, 7, s2_stop, cam=push(1.0, 1.06), trans='whip')
def s2_bus(c, t, s):
    use(c, bg_street())
    x = lerp(2600, 960, seg(t, 0, 1.0))
    bus(c, x, 1000, 1.3)
    if t > 1.0:
        c.rect(560, 560, 1360, 860, (250, 245, 230))
        aje(c, 760, 1150, 0.7, t, face="angry", arms="down", pose="sit", role=None)
        papa(c, 1150, 1120, 0.75, t, face="sad", arms="up", suit=True, inside=True)
sh(2, 8, s2_bus, cam=push(1.0, 1.12, 960, 560))
def s2_aje(c, t, s):
    use(c, bg_hall())
    aje(c, 960, 990, 0.85, t, face="smile", arms="think")
    pocket_watch(c, 1360, 430, 90, t * 8, glow_=0.4)
sh(2, 9, s2_aje, cam=push(1.05, 1.15, 1100, 480), trans='dip', tdur=0.4)
def s2_split(c, t, s):
    use(c, bg_office())
    c.rect(960, 0, 1920, 1080, (240, 236, 220)); c.rect(960, 760, 1920, 1080, (180, 130, 85))
    c.rect(1060, 140, 1820, 460, (50, 90, 70), 8, r=8)
    c.line([(960, 0), (960, 1080)], WHITE, 14)
    label(c, 480, 120, "ЖҰМЫС", 50, bg=(40, 110, 170)); label(c, 1440, 120, "МЕКТЕП", 50, bg=(60, 150, 90))
    papa(c, 480, 990, 0.9, t, face="happy", arms="up", suit=True, inside=True)
    ab(c, 1440, 990, 0.78, t, face="sad", arms="down", inside=True)
sh(2, 10, s2_split, cam=push(1.0, 1.05), trans='whip')


# =============================================================== 3. DAD'S WORK
def s3_office(c, t, s, d_face="surprised", d_arms="down", ax=True):
    use(c, bg_office())
    c.rect(300, 700, 1000, 730, (200, 160, 110), 5)
    laptop(c, 650, 700, 1.2, (230, 90, 90) if t % 1 < 0.5 else (70, 130, 200))
    papa(c, 1100, 990, 0.95, t, face=d_face, arms=d_arms, suit=True, inside=True)
    if ax: asxat(c, 1550, 990, 0.9, t, face="smile", arms="down")
def s3_hello(c, t, s):
    s3_office(c, t, s)
    label(c, 650, 560, "47 ХАТ", 46 * pop(t, 1.0), bg=RED)
sh(3, 1, s3_hello, cam=push(1.0, 1.08), trans='dip', tdur=0.5)
sh(3, 2, lambda c, t, s: (s3_office(c, t, s, "scared", "up"), sweat(c, 1100, 990 - 900 * 0.95, 0.95, t)), cam=push(1.15, 1.25, 1100, 480))

def s3_meet(c, t, s, d_face="scared", d_arms="down", b_face="angry", b_arms="hips", show=0.0):
    use(c, bg_meeting())
    if show: chart(c, 1180, 150, 1820, 560, show)
    else: c.rect(1200, 170, 1800, 540, (70, 80, 100))
    c.rect(200, 760, 1100, 800, (150, 100, 60), 6)
    for k in range(3): suit(c, 260 + k * 260, 1000, 0.7, t, face="think", arms="down", col=[(90, 90, 110), (120, 80, 80), (80, 110, 90)][k], role=None, pose="sit")
    boss(c, 960, 1000, 0.92, t, face=b_face, arms=b_arms) if b_face else None
    papa(c, 1500, 990, 0.95, t, face=d_face, arms=d_arms, suit=True, inside=True)
sh(3, 3, lambda c, t, s: s3_meet(c, t, s), cam=push(1.0, 1.08, 1000, 540), trans='whip')
sh(3, 4, lambda c, t, s: (s3_meet(c, t, s, "scared", "think"), sweat(c, 1500, 990 - 900 * 0.95, 0.95, t)), cam=push(1.2, 1.3, 1500, 460))
sh(3, 5, lambda c, t, s: s3_meet(c, t, s, "happy", "point", None, None, show=t + 0.01), cam=push(1.0, 1.08, 1300, 450))
def s3_laugh(c, t, s):
    s3_meet(c, t, s, "surprised", "down", "angry" if t < 1.2 else "happy", "down" if t < 1.2 else "up", show=9)
sh(3, 6, s3_laugh, cam=push(1.05, 1.15, 1100, 480))
def s3_call(c, t, s):
    use(c, bg_office())
    papa(c, 760, 990, 0.95, t, face="think", arms="phone", suit=True, inside=True)
    k = pop(t, 0.2)
    if k:
        c.rect(1180, 220, 1780, 760, WHITE, 7, r=30)
        mama(c, 1480, 1000, 0.7, t, face="smile", arms="phone")
    for j, w in enumerate(["НАН", "СҮТ", "ДӘРІ", "ТӨЛЕМ"]):
        label(c, 300, 260 + j * 110, w, 40, bg=(200, 90, 60), sc=pop(t, 1.5 + j * 1.2))
sh(3, 7, s3_call, cam=push(1.0, 1.06), trans='whip')
def s3_list(c, t, s):
    use(c, bg_office())
    c.rect(400, 700, 1500, 730, (200, 160, 110), 5)
    L = 200 + 900 * seg(t, 0.2, s.dur)
    c.rect(1050, 420, 1350, 420 + L, (252, 252, 245), 5)
    for k in range(int(L / 45)): c.line([(1080, 460 + k * 45), (1320, 460 + k * 45)], (150, 160, 190), 4)
    papa(c, 800, 990, 0.95, t, face="scared", arms="think", suit=True, inside=True)
sh(3, 8, s3_list, cam=push(1.0, 1.1, 1000, 600))
sh(3, 9, s3_list, cam=push(1.15, 1.25, 850, 480))
sh(3, 10, lambda c, t, s: s3_office(c, t, s, "think", "down"), cam=push(1.05, 1.12, 1350, 500))
sh(3, 11, lambda c, t, s: s3_office(c, t, s, "happy", "point"), cam=push(1.12, 1.2, 1100, 480))
def s3_go(c, t, s):
    use(c, bg_office())
    papa(c, 900, 990, 0.95, t, face="happy", arms="wave", suit=True, inside=True)
    asxat(c, lerp(1450, 2100, seg(t, 1.0, 2.6)), 990, 0.9, t, face="happy", arms="wave", walk=t * 7 if t > 1.0 else None)
sh(3, 12, s3_go, cam=push(1.0, 1.05))
def s3_lunch(c, t, s):
    use(c, bg_office())
    c.rect(200, 700, 1500, 730, (200, 160, 110), 5)
    c.rect(1500, 300, 1800, 760, (235, 240, 245), 6, r=10)   # fridge
    papa(c, 900, 990, 0.95, t, face="sad", arms="phone", suit=True, inside=True)
    bun(c, 1100, 520, 1.0)
    label(c, 1100, 420, "ТҮСКІ АС", 34, bg=(120, 120, 130))
sh(3, 13, s3_lunch, cam=push(1.0, 1.12, 1000, 500), trans='dip', tdur=0.4)
def s3_draw(c, t, s):
    use(c, bg_office())
    c.rect(200, 700, 1700, 730, (200, 160, 110), 5)
    drawing(c, 1250, 520, 1.25)
    papa(c, 650, 990, 0.95, t, face="sad", arms="think", suit=True, inside=True)
    tears(c, 650, 990 - 680 * 0.95, 0.95, t) if t > 1.2 else None
sh(3, 14, s3_draw, cam=push(1.0, 1.25, 1150, 500))
def s3_bills(c, t, s):
    use(c, bg_office())
    c.rect(200, 700, 1700, 730, (200, 160, 110), 5)
    for k, (w, v) in enumerate([("НЕСИЕ", "180 000 ₸"), ("КОММУНАЛДЫҚ", "45 000 ₸"), ("МЕКТЕП", "30 000 ₸")]):
        kk = pop(t, 0.3 + k * 0.7)
        if kk:
            envelope(c, 1050 + k * 280, 560, 0.85 * kk, w)
            label(c, 1050 + k * 280, 420, v, 34 * kk, bg=OUT)
    papa(c, 500, 990, 0.95, t, face="surprised", arms="up", suit=True, inside=True)
sh(3, 15, s3_bills, cam=push(1.0, 1.08, 1000, 520))


# =============================================================== 4. DAD AT SCHOOL
def s4_corr(c, t, s):
    use(c, bg_hall())
    x = lerp(400, 900, seg(t, 0, 2.0))
    ab(c, x, 990, 0.8, t, face="cool", arms="hips", inside=True, walk=t * 6 if t < 2.0 else None)
    dauren(c, 1400, 990, 0.76, t, face="surprised", arms="down")
sh(4, 1, s4_corr, cam=push(1.0, 1.06), trans='dip', tdur=0.5)
sh(4, 2, s4_corr, cam=push(1.12, 1.2, 1000, 500))
def s4_run(c, t, s):
    use(c, bg_field())
    x = 300 + (t * 420) % 1700
    ab(c, x, 990, 0.8, t, face="happy", arms="up", inside=True, walk=t * 12)
    for k in range(3): kid(c, (x - 380 - k * 220) % 1920, 990, 0.7, t, k, face="sad", arms="down", walk=t * 8)
    big_text(c, 960, 200, "ТІЗЕМ АУЫРМАЙДЫ!", 80, pop(t, 0.6), fill=(255, 214, 40))
sh(4, 3, s4_run, cam=push(1.0, 1.04), trans='whip')
def s4_grass(c, t, s):
    use(c, bg_field())
    c.aibek_rot(900, 840, 0.75, 90, t, face="happy", arms="up", tie=True, cap=True)
    dauren(c, 1450, 990, 0.76, t, face="surprised", arms="hips")
sh(4, 4, s4_grass, cam=push(1.0, 1.08, 1100, 600))
sh(4, 5, s4_grass, cam=push(1.15, 1.3, 900, 760))
def s4_test(c, t, s, grade=0.0, face="scared"):
    use(c, bg_classroom())
    c.text(560, 300, "3/4 + 5/6 = ?", 90, fill=WHITE, path=FB)
    desk(c, 1250, 820, 320)
    ab(c, 1250, 990, 0.8, t, face=face, arms="think", inside=True, pose="sit")
    if grade:
        paper(c, 600, 640, 380, 300, 3)
        red_grade(c, 680, 660, grade)
    sweat(c, 1250, 990 - 640 * 0.8, 0.8, t)
sh(4, 6, lambda c, t, s: s4_test(c, t, s), cam=push(1.0, 1.1, 900, 450), trans='whip')
sh(4, 7, lambda c, t, s: s4_test(c, t, s, pop(t, 0.0, 0.3), "angry"), cam=shake(push(1.1, 1.2, 1100, 540), 3, 20))
def s4_saule(c, t, s):
    use(c, bg_classroom())
    saule(c, 1300, 990, 0.82, t, face="surprised", arms="hips")
    ab(c, 700, 990, 0.8, t, face="scared", arms="down", inside=True)
sh(4, 8, s4_saule, cam=push(1.0, 1.08))
def s4_erlan(c, t, s, e_face="cool", e_arms="hips"):
    use(c, bg_hall())
    erlan(c, 1300, 990, 0.86, t, face=e_face, arms=e_arms)
    ab(c, 760, 990, 0.8, t, face="cool", arms="down", inside=True)
    for k in range(2): kid(c, 1650 + k * 160, 990, 0.66, t, k, face="surprised" if e_face != "cool" else "think", arms="down")
sh(4, 9, lambda c, t, s: s4_erlan(c, t, s), cam=push(1.0, 1.06, 1100, 540), trans='whip')
sh(4, 10, lambda c, t, s: s4_erlan(c, t, s, "surprised", "down"), cam=push(1.12, 1.2, 860, 480))
sh(4, 11, lambda c, t, s: s4_erlan(c, t, s, "surprised", "up"), cam=push(1.15, 1.25, 1300, 460))
def s4_note(c, t, s):
    use(c, bg_classroom())
    saule(c, 1250, 990, 0.82, t, face="sad", arms="phone")
    ab(c, 700, 990, 0.8, t, face="think", arms="down", inside=True)
    paper(c, 980, 520, 220, 280, 5)
sh(4, 12, s4_note, cam=push(1.0, 1.08), trans='dip', tdur=0.4)
def s4_essay(c, t, s):
    c.rect(0, 0, 1920, 1080, (200, 150, 95))
    c.rect(260, 80, 1660, 1000, (252, 250, 240), 8, r=10)
    c.line([(960, 80), (960, 1000)], (200, 200, 210), 6)
    c.text(610, 180, "МЕНІҢ ӘКЕМ", 56, fill=(60, 80, 160), path=FB)
    rows = ["Менің әкем — ең мықты", "адам. Бірақ ол мені", "көрмейді. Ол үнемі", "телефонға қарайды.",
            "Мен әр сенбі сайын", "трибунаға қараймын.", "Мүмкін, бүгін келетін", "шығар деп..."]
    n = int(len(rows) * seg(t, 0.0, s.dur * 0.9) + 0.999)
    for k, r in enumerate(rows[:n]):
        x = 610 if k < 4 else 1310; y = 300 + (k % 4) * 150
        c.text(x, y, r, 44, fill=(60, 80, 160))
    if t > s.dur * 0.6:
        c.ell(1310, 820, 120, 80, (150, 170, 220))
sh(4, 13, s4_essay, cam=push(1.0, 1.08), trans='dip', tdur=0.5)
def s4_dauren(c, t, s):
    use(c, bg_hall())
    dauren(c, 1250, 990, 0.76, t, face="sad", arms="down")
    ab(c, 760, 990, 0.8, t, face="sad", arms="down", inside=True)
    tears(c, 760, 990 - 690 * 0.8, 0.8, t)
sh(4, 14, s4_dauren, cam=push(1.0, 1.08))
sh(4, 15, s4_dauren, cam=push(1.2, 1.35, 760, 430))


# =============================================================== 5. THE EVENING CHOICE
def s5_late(c, t, s, b_face="angry", b_arms="hips", d_face="think"):
    use(c, bg_office(True))
    c.rect(200, 700, 900, 730, (200, 160, 110), 5)
    laptop(c, 550, 700, 1.2)
    papa(c, 1000, 990, 0.95, t, face=d_face, arms="down", suit=True, inside=True)
    boss(c, 1500, 990, 0.95, t, face=b_face, arms=b_arms)
    label(c, 560, 300, "17:42", 64, bg=OUT)
sh(5, 1, lambda c, t, s: s5_late(c, t, s), cam=push(1.0, 1.06), trans='dip', tdur=0.5)
def s5_no(c, t, s):
    if t < 1.6:   # memory flashes
        use(c, bg_concert()); dim(c, (40, 30, 80), 0.3)
        for k in range(6): c.rect(200 + k * 270, 860, 380 + k * 270, 930, (120, 30, 45), 4, r=10)
        big_text(c, 960, 400, "БОС ОРЫН...", 90, pop(t, 0.1), fill=WHITE)
    else:
        s5_late(c, t, s, "surprised", "down", "cool")
sh(5, 2, s5_no, cam=push(1.05, 1.15, 1000, 480))
sh(5, 3, lambda c, t, s: s5_late(c, t, s, "surprised", "think", "cool"), cam=push(1.15, 1.25, 1450, 470))
def s5_run(c, t, s):
    s5_late(c, t, s, "happy", "wave", "happy") if t < 2.0 else None
    if t >= 2.0:
        use(c, bg_street())
        papa(c, lerp(-100, 2000, seg(t, 2.0, s.dur)), 990, 0.95, t, face="happy", arms="up", suit=True, inside=True, walk=t * 14)
sh(5, 4, s5_run, cam=push(1.0, 1.06))
def s5_dish(c, t, s, m_face="surprised", a_face="smile"):
    use(c, bg_kitchen())
    c.rect(400, 720, 1100, 760, (220, 220, 225), 6)
    dishes(c, 650, 700, 6, t)
    ab(c, 800, 990, 0.8, t, face=a_face, arms="phone", inside=True)
    mama(c, 1450, 990, 0.82, t, face=m_face, arms="up" if m_face == "surprised" else "down")
sh(5, 5, lambda c, t, s: s5_dish(c, t, s), cam=push(1.0, 1.08), trans='whip')
sh(5, 6, lambda c, t, s: s5_dish(c, t, s, "smile", "surprised"), cam=push(1.12, 1.2, 800, 470))
sh(5, 7, lambda c, t, s: s5_dish(c, t, s, "sad", "sad"), cam=push(1.15, 1.25, 1450, 470))
sh(5, 8, lambda c, t, s: s5_dish(c, t, s, "sad", "sad"), cam=push(1.2, 1.32, 800, 460))
def s5_concert(c, t, s, cry=False):
    use(c, bg_concert())
    glow(c, 960, 420, 340, (255, 240, 200), 70)
    nurbol(c, 960, 680, 0.6, t, face="happy", arms="phone")
    domra(c, 990, 380, 0.8)
    papa(c, 600, 1230, 0.75, t, face="happy", arms="up", suit=True, inside=True)
    ab(c, 1260, 1210, 0.62, t, face="sad" if cry else "smile", arms="down", inside=True)
    if cry: tears(c, 1260, 1210 - 690 * 0.62, 0.62, t)
    for k in range(4):
        a = t * 4 + k
        star_x(c, 600 + math.cos(a) * 160, 420 + math.sin(a) * 40, 18, (255, 230, 80), 5, 3)
sh(5, 9, lambda c, t, s: s5_concert(c, t, s), cam=push(1.0, 1.08, 960, 500), trans='flash')
sh(5, 10, lambda c, t, s: s5_concert(c, t, s, True), cam=push(1.2, 1.35, 1260, 640))
def s5_cup(c, t, s):
    use(c, bg_living())
    shards(c, 960, 1000, seg(t, 0.0, 0.4))
    big_text(c, 960, 200, "ДЗЫҢҢ!", 120, pop(t, 0.0), fill=(255, 90, 80)) if t < 1.2 else None
    nurbol(c, 1200, 990, 0.62, t, face="scared", arms="phone")
    c.ell(1260, 640, 30, 30, (240, 240, 250), 4)
    mama(c, 600, 990, 0.82, t, face="angry", arms="point")
sh(5, 11, s5_cup, cam=shake(push(1.0, 1.06), 4, 30), trans='flash')
def s5_talk(c, t, s, nb="scared", d="smile"):
    use(c, bg_living())
    shards(c, 960, 1010, 1.0)
    papa(c, 760, 990, 0.95, t, face=d, arms="down", inside=True)
    nurbol(c, 1150, 990, 0.62, t, face=nb, arms="down")
    ab(c, 1750, 990, 0.74, t, face="surprised", arms="think", inside=True)
sh(5, 12, lambda c, t, s: s5_talk(c, t, s), cam=push(1.05, 1.15, 950, 520))
sh(5, 13, lambda c, t, s: s5_talk(c, t, s, "surprised"), cam=push(1.2, 1.3, 1150, 600))
def s5_hug(c, t, s):
    use(c, bg_living())
    papa(c, 900, 990, 0.95, t, face="happy", arms="up", inside=True)
    nurbol(c, 1010, 990, 0.62, t, face="happy", arms="up")
    heart(c, 960, 260, 60 * pop(t, 0.6), ow=6) if t > 0.6 else None
sh(5, 14, s5_hug, cam=push(1.0, 1.08))
def s5_door(c, t, s):
    use(c, bg_living())
    c.rect(1450, 260, 1800, 790, (90, 70, 60), 7)
    ab(c, 1620, 990, 0.78, t, face="sad", arms="think", inside=True)
    papa(c, 600, 990, 0.95, t, face="happy", arms="up", inside=True)
    nurbol(c, 700, 990, 0.62, t, face="happy", arms="up")
sh(5, 15, s5_door, cam=push(1.05, 1.2, 1500, 520))


# =============================================================== 6. MIDNIGHT
def s6_balc(c, t, s, d_face="sad", a_face="sad", hold=False):
    use(c, bg_balcony())
    pocket_watch(c, 960, 520, 70, 23 * 3600 + 58 * 60 + t, glow_=0.25)
    papa(c, 620, 1060, 0.92, t, face=d_face, arms="down", inside=True, pose="sit")
    ab(c, 1300, 1060, 0.78, t, face=a_face, arms="down", inside=True, pose="sit")
    if hold: heart(c, 960, 330, 50, ow=6)
sh(6, 1, lambda c, t, s: s6_balc(c, t, s), cam=push(1.0, 1.08), trans='dip', tdur=0.6)
sh(6, 2, lambda c, t, s: s6_balc(c, t, s, "sad", "sad"), cam=push(1.15, 1.25, 1250, 560))
sh(6, 3, lambda c, t, s: s6_balc(c, t, s, "happy", "smile"), cam=push(1.15, 1.25, 650, 560))
sh(6, 4, lambda c, t, s: s6_balc(c, t, s, "think", "sad"), cam=push(1.05, 1.12, 1100, 560))
sh(6, 5, lambda c, t, s: s6_balc(c, t, s, "smile", "smile"), cam=push(1.15, 1.25, 650, 560))
sh(6, 6, lambda c, t, s: s6_balc(c, t, s, "smile", "happy"), cam=push(1.0, 1.1, 1100, 560))
sh(6, 7, lambda c, t, s: s6_balc(c, t, s, "sad", "sad"), cam=push(1.15, 1.25, 650, 560))
sh(6, 8, lambda c, t, s: s6_balc(c, t, s, "happy", "happy", True), cam=push(1.05, 1.15, 960, 560))
def s6_aje(c, t, s):
    use(c, bg_balcony())
    aje(c, 1650, 1000, 0.8, t, face="smile", arms="down")
    papa(c, 620, 1060, 0.92, t, face="surprised", arms="down", inside=True, pose="sit", role="both")
    ab(c, 1150, 1060, 0.78, t, face="surprised", arms="down", inside=True, pose="sit", role="both")
sh(6, 9, s6_aje, cam=push(1.0, 1.06))
sh(6, 10, s6_aje, cam=push(1.1, 1.18, 900, 560))
def s6_midnight(c, t, s):
    use(c, bg_balcony())
    g = seg(t, 1.0, 2.0)
    pocket_watch(c, 960, 480, 140 + 40 * g, 0 if t < 1.5 else 1, glow_=0.4 + g)
    big_text(c, 960, 800, "00:00", 120, pop(t, 0.2), fill=WHITE)
    big_text(c, 960, 180, "ТЫҚ!", 120, pop(t, 1.5), fill=(255, 214, 40))
    if g > 0.5:
        c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (255, 255, 255)), min(0.95, (g - 0.5) * 2)); c.d = ImageDraw.Draw(c.img)
sh(6, 11, s6_midnight, cam=push(1.0, 1.2, 960, 480))


# =============================================================== 7. FINALE
def s7_wake(c, t, s):
    use(c, bg_bedroom())
    bed(c, 160, 1000, 900)
    aibek(c, 1300, 990, 0.82, t, face="happy", arms="up")
    big_text(c, 560, 200, "МЕН — МЕНМІН!", 80, pop(t, 0.6), fill=(255, 214, 40))
sh(7, 1, s7_wake, cam=push(1.0, 1.1, 1250, 500), trans='flash')
def s7_kitchen(c, t, s, m=False):
    use(c, bg_kitchen())
    table(c, 400, 1300, 780)
    dad(c, 700, 990, 0.92, t, face="happy", arms="phone")
    aibek(c, 1100, 990, 0.8, t, face="happy", arms="up")
    mama(c, 1550, 990, 0.82, t, face="surprised" if m else "smile", arms="hips" if m else "down")
    if t < 2.5 and not m:
        c.rect(520, 820, 880, 900, (150, 100, 60), 5)
        label(c, 700, 760, "ТЕЛЕФОН ЖОҚ", 34, bg=(200, 60, 60), sc=pop(t, 0.8))
sh(7, 2, lambda c, t, s: s7_kitchen(c, t, s), cam=push(1.0, 1.06), trans='whip')
sh(7, 3, lambda c, t, s: s7_kitchen(c, t, s), cam=push(1.12, 1.2, 1100, 480))
sh(7, 4, lambda c, t, s: s7_kitchen(c, t, s, True), cam=push(1.12, 1.2, 1500, 480))
def s7_stand(c, t, s):
    use(c, bg_field())
    c.rect(0, 380, 1920, 560, (70, 80, 110))
    for k in range(5):
        x = 260 + k * 330
        [dad, nurbol, mama, aje, kid][k](c, x, 700, [0.55, 0.42, 0.52, 0.52, 0.46][k], t, face="happy", arms="up")
    c.rect(130, 250, 390, 340, WHITE, 6, r=10); c.text(260, 295, "АЙБЕК №7", 34, fill=RED, path=FB)
sh(7, 5, s7_stand, cam=push(1.0, 1.1, 600, 450), trans='whip')
def s7_pitch(c, t, s, goal=False):
    use(c, bg_field())
    x = lerp(500, 1300, seg(t, 0, s.dur))
    aibek(c, x, 990, 0.8, t, face="happy", arms="down", walk=t * 12 if not goal else None)
    c.ell(x + 90 + (300 * seg(t, 1.2, 1.8) if goal else 0), 980, 30, 30, WHITE, 5)
    dauren(c, 300, 990, 0.76, t, face="happy", arms="up")
sh(7, 6, lambda c, t, s: s7_pitch(c, t, s), cam=push(1.0, 1.06))
sh(7, 7, lambda c, t, s: s7_pitch(c, t, s), cam=push(1.1, 1.18, 1000, 480))
def s7_goal(c, t, s):
    use(c, bg_field())
    erlan(c, 900, 990, 0.84, t, face="happy", arms="wave")
    aibek(c, 1250, 990, 0.8, t, face="happy", arms="up")
    big_text(c, 960, 200, "ГОЛ!!!", 150, pop(t, 0.0), fill=(255, 214, 40))
    for k in range(10):
        a = k / 10 * 6.283 + t
        star_x(c, 960 + math.cos(a) * 520, 260 + math.sin(a) * 120, 22, (255, 230, 80), 5, 3)
sh(7, 8, s7_goal, cam=shake(push(1.0, 1.06), 3, 14), trans='flash')
def s7_twist(c, t, s, grab=False):
    use(c, bg_living())
    shelf(c, 960, 380)
    g = seg(t, 0.6, 1.6) if grab else 0
    pocket_watch(c, 960, 320, 46 + 20 * g, t * 5, run=grab, glow_=g)
    nurbol(c, lerp(700, 860, g), 990, 0.62, t, face="angry", arms="point" if grab else "hips")
    aje(c, lerp(1250, 1080, g), 990, 0.82, t, face="angry", arms="point" if grab else "hips")
sh(7, 9, lambda c, t, s: s7_twist(c, t, s), cam=push(1.0, 1.08), trans='dip', tdur=0.4)
sh(7, 10, lambda c, t, s: s7_twist(c, t, s, True), cam=push(1.05, 1.2, 960, 420))
def s7_no(c, t, s):
    use(c, bg_hall())
    dad(c, 760, 990, 0.95, t, face="scared", arms="up", role="both")
    aibek(c, 1180, 990, 0.8, t, face="scared", arms="up", role="both")
    k = seg(t, 1.0, 1.8)
    if k:
        c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (255, 255, 255)), k * 0.9); c.d = ImageDraw.Draw(c.img)
sh(7, 11, s7_no, cam=shake(push(1.0, 1.15), 5, 25))

# CTA + 10 s end screen: Aibek on the left pointing, right side clear for YouTube's end-screen elements
def s7_cta(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    end = t > s.dur - 10.0
    aibek(c, 430 if end else 520, 1040, 0.95, t, face="happy", arms="point" if end else "down")
    if not end:
        k = pop(t, 1.0, 0.3)
        if k:
            c.rect(1060, 420, 1820, 720, WHITE, 8, r=30)
            c.text(1440, 500, "Кімнің денесінде", 46 * max(0.01, k), fill=OUT, path=FB)
            c.text(1440, 580, "оянғың келеді?", 46 * max(0.01, k), fill=OUT, path=FB)
            c.text(1440, 660, "комментарийге жаз", 38 * max(0.01, k), fill=(90, 90, 100))
SH_CTA = s7_cta

_a, _b = bounds(7, 12)
SH.append(Shot(_a, E.TL['total'] + 10.5, s7_cta, cam=push(1.0, 1.04), trans='dip', tdur=0.5))
SH.sort(key=lambda x: x.start)
E.TIMERS[:] = [(SC[1]['start'], SC[1]['start'] + 3.0, "07:00"), (SC[3]['start'], SC[3]['start'] + 3.0, "09:00"),
               (SC[4]['start'], SC[4]['start'] + 3.0, "МЕКТЕП"), (SC[6]['start'], SC[6]['start'] + 3.0, "23:58"),
               (SC[7]['start'] + 0.5, SC[7]['start'] + 3.5, "ТАҢ")]
