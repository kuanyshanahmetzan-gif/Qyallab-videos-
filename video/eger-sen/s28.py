"""Scenes 2-8."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from PIL import Image, ImageDraw
import engine as E
from engine import Shot, push, still, shake
from world import *   # noqa

LN = E.LINES
def nxt(sc, i):
    for k, l in enumerate(LN):
        if l['scene'] == sc and l['idx'] == i:
            return l['start'], (LN[k + 1]['start'] if k + 1 < len(LN) else E.TL['total'] + 1.5)
SH = []
def heart(c, x, y, r):
    c.ell(x - r * 0.5, y, r * 0.6, r * 0.6, (240, 80, 120)); c.ell(x + r * 0.5, y, r * 0.6, r * 0.6, (240, 80, 120))
    c.poly([(x - r * 1.05, y + r * 0.2), (x + r * 1.05, y + r * 0.2), (x, y + r * 1.3)], (240, 80, 120))
CAMS = [lambda: push(1.0, 1.08), lambda: push(1.08, 1.0), lambda: push(1.0, 1.06, 900, 540, 1020, 520),
        lambda: push(1.04, 1.04, 1000, 540, 920, 540)]
TR = ['cut', 'whip', 'cut', 'fade', 'cut', 'zoom']
_n = [0]
def add(sc, i, fn, cam=None, trans=None, until=None, start=None):
    a, b = nxt(sc, i)
    if until is not None: b = nxt(*until)[0] if isinstance(until, tuple) else until
    if start is not None: a = start
    _n[0] += 1
    SH.append(Shot(a, b, fn, cam=cam or CAMS[_n[0] % 4](), trans=trans or TR[_n[0] % len(TR)]))

def T_(s, t): return s.start + t
def P(s, t, d=0.3, at=0.25): return pop(s.start + t, s.start + at, d)


# ------------------------------------------------------------ extra backgrounds
@lru_cache(None)
def bg_street():
    c = Canvas()
    vgrad(c, 0, 700, (120, 190, 240), (205, 232, 250))
    c.poly([(0, 560), (300, 380), (520, 470), (800, 330), (1100, 450), (1400, 350), (1700, 460), (1920, 400), (1920, 600), (0, 600)], (150, 170, 200))
    c.poly([(700, 360), (800, 330), (900, 370)], WHITE); c.poly([(1320, 375), (1400, 350), (1480, 380)], WHITE)
    rng = random.Random(3)
    for bx, bw, bh, col in [(0, 380, 420, (235, 210, 170)), (420, 300, 330, (200, 220, 235)), (1260, 360, 460, (240, 200, 190)), (1660, 260, 360, (220, 230, 200))]:
        c.rect(bx, 700 - bh, bx + bw, 700, col, 6)
        for i in range(int(bw / 70)):
            for j in range(int(bh / 80)):
                c.rect(bx + 22 + i * 70, 700 - bh + 25 + j * 80, bx + 62 + i * 70, 700 - bh + 75 + j * 80, (120, 170, 220), 3)
        ornament_band(c, bx, bx + bw, 700 - bh + 8, 16)
    # school
    c.rect(760, 380, 1220, 700, (240, 170, 120), 7)
    c.rect(900, 330, 1080, 400, (240, 170, 120), 7)
    c.text(990, 365, "МЕКТЕП", 34, fill=WHITE, stroke=4, path=FB)
    for i in range(5):
        c.rect(790 + i * 85, 430, 850 + i * 85, 500, (120, 170, 220), 4)
    c.rect(950, 580, 1030, 700, (150, 100, 60), 5)
    c.rect(1140, 300, 1146, 380, OUT); c.rect(1146, 300, 1200, 334, (0, 175, 202))
    c.rect(0, 690, 1920, 715, (200, 200, 205))
    c.rect(0, 715, 1920, 880, (90, 90, 100))
    for k in range(10):
        c.rect(k * 220 + 20, 792, k * 220 + 140, 803, WHITE)
    c.rect(0, 870, 1920, 892, (170, 170, 175), 4)
    c.rect(0, 892, 1920, 1080, (215, 200, 180))
    for k in range(16):
        c.line([(k * 130, 892), (k * 130 - 60, 1080)], (190, 175, 155), 3)
    c.line([(0, 980), (1920, 980)], (190, 175, 155), 3)
    for x in (120, 1600):
        c.rect(x - 8, 520, x + 8, 720, (110, 80, 50)); c.ell(x, 500, 80, 90, (80, 160, 90), 5)
    return c.img

def car(c, x, y, col, s=1.0, plate=None, face=1):
    c.rect(x - 150 * s, y - 90 * s, x + 150 * s, y - 25 * s, col, 6, r=20 * s)
    c.poly([(x - 90 * s, y - 88 * s), (x - 60 * s, y - 150 * s), (x + 60 * s, y - 150 * s), (x + 100 * s, y - 88 * s)], col, 6)
    c.poly([(x - 75 * s, y - 92 * s), (x - 52 * s, y - 138 * s), (x + 52 * s, y - 138 * s), (x + 80 * s, y - 92 * s)], (170, 210, 240), 4)
    for wx in (-90, 90):
        c.ell(x + wx * s, y - 25 * s, 32 * s, 32 * s, (30, 30, 35), 5); c.ell(x + wx * s, y - 25 * s, 12 * s, 12 * s, (160, 160, 170))
    if plate:
        c.rect(x - 60 * s, y - 70 * s, x + 60 * s, y - 45 * s, WHITE, 3)
        c.text(x, y - 57 * s, plate, 15 * s, fill=OUT, path=FB)

def traffic(c, t, labels=False):
    cols = [(220, 60, 60), (60, 130, 220), (250, 200, 50), (80, 170, 100)]
    plates = ["123 ABC 02", "505 KZT 02", "888 AAA 02", "042 QAZ 02"]
    for k in range(4):
        x = (k * 600 + t * 260) % 2600 - 300
        car(c, x, 858, cols[k], 1.25, plates[k])
        if labels:
            label(c, x, 580, plates[k], 26, bg=(40, 80, 150))

@lru_cache(None)
def bg_canteen():
    c = Canvas()
    vgrad(c, 0, 760, (250, 240, 210), (240, 225, 190))
    ornament_band(c, 0, 1920, 90, 24)
    c.rect(0, 760, 1920, 1080, (200, 190, 170))
    for i in range(0, 1920, 120):
        c.line([(i, 760), (i - 80, 1080)], (180, 170, 150), 3)
    c.rect(1300, 200, 1840, 560, (250, 250, 250), 6, r=10)
    c.text(1570, 250, "АСХАНА", 44, fill=(200, 60, 50), path=FB)
    for k, f in enumerate(["Палау", "Манты", "Шай", "Бауырсақ"]):
        c.text(1570, 320 + k * 55, f, 32, fill=OUT)
    window(c, 120, 200, 520, 540, curtains=None)
    return c.img

@lru_cache(None)
def bg_office():
    c = Canvas()
    vgrad(c, 0, 760, (225, 225, 210), (210, 210, 195))
    c.rect(0, 760, 1920, 1080, (130, 90, 60))
    c.rect(1500, 160, 1506, 600, (120, 120, 120))
    c.rect(1506, 160, 1700, 280, (0, 175, 202)); c.ell(1603, 220, 30, 30, (250, 200, 40))
    c.rect(160, 200, 620, 700, (150, 100, 60), 6)
    for k in range(4):
        c.rect(160, 320 + k * 120, 620, 330 + k * 120, (120, 80, 45))
        for j in range(8):
            c.rect(180 + j * 52, 240 + k * 120, 215 + j * 52, 318 + k * 120, [(60, 90, 140), (150, 60, 60), (200, 170, 70)][(j + k) % 3], 3)
    c.rect(800, 220, 1200, 480, (250, 250, 250), 6)
    c.text(1000, 350, "БЮДЖЕТ 2027", 40, fill=OUT, path=FB)
    return c.img

def office_desk(c):
    c.rect(560, 760, 1360, 800, (120, 80, 50), 6)
    c.rect(600, 800, 1320, 1080, (140, 95, 60), 6)

@lru_cache(None)
def bg_wedding():
    c = Canvas((60, 15, 30))
    vgrad(c, 0, 760, (80, 20, 40), (130, 40, 60))
    for k in range(14):
        x = k * 145 + 40
        c.line([(x, 0), (x + 70, 80), (x + 140, 0)], (250, 210, 120), 3)
    c.rect(500, 160, 1420, 520, (240, 200, 120), 8, r=20)
    c.text(960, 280, "ҚҰТТЫ БОЛСЫН!", 70, fill=(130, 30, 50), path=FB)
    c.text(960, 400, "Той", 60, fill=(130, 30, 50), path=FB)
    c.rect(0, 760, 1920, 1080, (90, 30, 40))
    for x in (250, 1670):
        c.ell(x, 900, 190, 50, WHITE, 5)
    return c.img

def party_lights(c, t):
    rng = random.Random(int(t * 4))
    for _ in range(8):
        glow(c, rng.uniform(0, 1920), rng.uniform(0, 700), 100, rng.choice([(255, 80, 80), (80, 200, 255), (255, 220, 80), (180, 90, 255)]), 140)

@lru_cache(None)
def bg_gov():
    c = Canvas()
    vgrad(c, 0, 760, (215, 225, 240), (195, 208, 228))
    for x in (200, 560, 1360, 1720):
        c.rect(x - 40, 80, x + 40, 760, (240, 240, 245), 6)
    c.rect(760, 120, 1160, 360, (0, 175, 202), 6); c.ell(960, 230, 60, 60, (250, 200, 40))
    c.rect(0, 760, 1920, 1080, (120, 40, 50))
    c.rect(700, 700, 1220, 900, (150, 100, 60), 6)
    return c.img

@lru_cache(None)
def bg_corp():
    c = Canvas()
    vgrad(c, 0, 1080, (30, 40, 70), (60, 80, 120))
    for i in range(12):
        c.rect(i * 170, 0, i * 170 + 8, 760, (90, 110, 150))
    c.rect(0, 760, 1920, 1080, (50, 55, 70))
    c.rect(560, 120, 1360, 470, (20, 25, 40), 8, r=12)
    return c.img

@lru_cache(None)
def bg_van_inside():
    c = Canvas((30, 30, 36))
    c.rect(0, 0, 1920, 1080, (40, 40, 48))
    c.rect(80, 120, 560, 420, (90, 110, 150), 7, r=10)
    c.rect(1360, 120, 1840, 420, (90, 110, 150), 7, r=10)
    c.rect(0, 800, 1920, 1080, (25, 25, 30))
    c.rect(600, 700, 1320, 820, (60, 60, 70), 6, r=10)
    return c.img

@lru_cache(None)
def bg_field():
    c = Canvas()
    vgrad(c, 0, 600, (120, 190, 240), (200, 230, 250))
    c.rect(0, 600, 1920, 1080, (90, 170, 80))
    for k in range(8):
        c.rect(k * 240, 600, k * 240 + 120, 1080, (100, 180, 90))
    c.rect(1500, 470, 1880, 640, WHITE, 6); c.rect(1510, 480, 1870, 640, (90, 170, 80))
    return c.img

@lru_cache(None)
def bg_steppe(night=False):
    c = Canvas()
    vgrad(c, 0, 640, (120, 190, 240), (230, 240, 230))
    c.poly([(0, 560), (400, 420), (700, 520), (1100, 380), (1500, 500), (1920, 430), (1920, 640), (0, 640)], (160, 180, 210))
    c.rect(0, 640, 1920, 1080, (210, 190, 120))
    return c.img

def phone_frame(c, x, y, w=560, h=900):
    c.rect(x - w / 2 - 20, y - h / 2 - 20, x + w / 2 + 20, y + h / 2 + 20, (30, 30, 35), 7, r=60)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (235, 240, 245), 0, r=40)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 90, (0, 140, 150), 0, r=40)

def chat_msg(c, x, y, txt, who=0, sc=1.0, mine=False):
    if sc < 0.03: return
    w = min(440, c.tw(txt, 26) + 40) * sc
    lines = c.wrap(txt, 26 * sc, 400 * sc)
    h = (len(lines) * 32 + 24) * sc
    x0 = x + 80 if not mine else x + 520 - w
    if not mine:
        c.ell(x + 40, y + h / 2, 26, 26, [(220, 120, 60), (90, 140, 200), (230, 90, 140), (110, 70, 50)][who % 4], 3)
    c.rect(x0, y, x0 + w, y + h, (220, 248, 200) if mine else WHITE, 3, r=16)
    for k, ln in enumerate(lines):
        c.text(x0 + 20 * sc, y + (28 + k * 32) * sc, ln, 26 * sc, fill=OUT, anchor="lm")

def laptop(c, x, y, w, h, inner):
    c.rect(x - w / 2 - 18, y - h / 2 - 18, x + w / 2 + 18, y + h / 2 + 18, (60, 60, 70), 6, r=14)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (20, 30, 50))
    inner(x, y, w, h)
    c.poly([(x - w / 2 - 60, y + h / 2 + 18), (x + w / 2 + 60, y + h / 2 + 18), (x + w / 2 + 120, y + h / 2 + 70), (x - w / 2 - 120, y + h / 2 + 70)], (90, 90, 100), 6)

def rubik(c, x, y, s=1.0, solved=True, t=0):
    cols = [(220, 50, 50), (60, 120, 220), (250, 200, 40), (70, 170, 90), (250, 140, 40), (250, 250, 250)]
    rng = random.Random(int(t * 8))
    c.rect(x - 75 * s, y - 75 * s, x + 75 * s, y + 75 * s, (25, 25, 25), 5, r=10 * s)
    for i in range(3):
        for j in range(3):
            col = cols[0] if solved else rng.choice(cols)
            c.rect(x - 68 * s + i * 46 * s, y - 68 * s + j * 46 * s, x - 26 * s + i * 46 * s, y - 26 * s + j * 46 * s, col, 0, r=6 * s)

def notebook_pile(c, x, y, n):
    for k in range(n):
        c.rect(x - 110 + (k % 3) * 6, y - k * 22, x + 110 + (k % 3) * 6, y - k * 22 + 20, [(240, 240, 250), (200, 220, 250), (250, 230, 200)][k % 3], 3)

def tear(c, x, y, t):
    for k in range(3):
        ph = (t * 1.6 + k / 3) % 1
        c.ell(x, y + ph * 90, 8, 12, (120, 190, 255))

def bell_curve(c, t, k=1.0):
    pts = []
    for i in range(101):
        x = 200 + i * 15; v = math.exp(-((i - 33) / 10) ** 2 / 2)
        pts.append((x, 860 - v * 520))
    c.poly(pts + [(1700, 860), (200, 860)], (90, 160, 230))
    c.line(pts, WHITE, 8)
    c.line([(200, 860), (1720, 860)], WHITE, 6)
    for v, lab in [(100, "100"), (130, "130"), (160, "160")]:
        x = 200 + (33 + (v - 100) / 3) * 15
        c.line([(x, 860), (x, 880)], WHITE, 5); c.text(x, 910, lab, 34, fill=WHITE, path=FB)

def neurons(c, t, n=40, seed=5):
    rng = random.Random(seed)
    pts = [(rng.uniform(100, 1820), rng.uniform(80, 900)) for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if abs(pts[i][0] - pts[j][0]) + abs(pts[i][1] - pts[j][1]) < 260:
                c.line([pts[i], pts[j]], (80, 120, 220), 3)
    for i, p in enumerate(pts):
        r = 8 + 4 * math.sin(t * 4 + i)
        c.ell(p[0], p[1], r, r, (150, 200, 255))

def kazan(c, x, y, t):
    c.d.chord([v * SS for v in (x - 230, y - 160, x + 230, y + 160)], 0, 180, fill=(40, 40, 45), outline=OUT, width=int(6 * SS))
    c.ell(x, y, 230, 40, (230, 190, 90), 6)
    for k in range(18):
        rng = random.Random(k)
        c.ell(x + rng.uniform(-180, 180), y + rng.uniform(-20, 20), 10, 6, (250, 240, 200))
    cup(c, x, y - 60, 0.01, 1.0, t)
    for k in range(3):
        pts = [(x - 80 + k * 80 + 14 * math.sin(t * 3 + j * 0.8 + k), y - 50 - j * 30) for j in range(6)]
        c.line(pts, (250, 250, 250), 6)

def scientist_grid(c, x, y, w, h, t, ast=False):
    vgrad(c, y - h / 2, y + h / 2, (20, 30, 60), (30, 45, 80), x - w / 2, x + w / 2, 8)
    k = 0
    for i in range(3):
        for j in range(2):
            cx = x - w / 2 + (i + 0.5) * w / 3; cy = y - h / 2 + (j + 0.5) * h / 2
            c.rect(cx - w / 6 + 6, cy - h / 4 + 6, cx + w / 6 - 6, cy + h / 4 - 6, (60, 70, 100), 3)
            if ast and i == 1 and j == 0:
                use_sub = None
                asteroid(c, cx, cy, 50, t)
                continue
            prof(c, cx, cy + h / 4 + 120 * (h / 600), 0.33 * (h / 600), t + k, face=["think", "surprised"][k % 2], variant=k)
            k += 1


# ============================== 2. SCHOOL =========================================
def walk(c, t, who2=False, labels=True):
    use(c, bg_street())
    clouds(c, t, 120, 3)
    van(c, 1650, 858, 0.75, False)
    label(c, 1650, 520, "777 QYL 02", 26, bg=(30, 30, 30), sc=1 if labels else 0)
    traffic(c, t, labels)
    x = 380 + (t % 8) * 120
    aibek(c, x, 1035, 0.68, t, face="cool", walk=t * 6.5)
    if who2:
        dauren(c, x + 250, 1035, 0.68, t, face="happy", walk=t * 6.5 + 1.2)
add(2, 1, lambda c, t, s: walk(c, t), cam=push(1.0, 1.05), trans='dip')
add(2, 2, lambda c, t, s: walk(c, t + 8, True, False), cam=push(1.0, 1.3, 960, 540, 880, 430))
def s2_joke(c, t, s):
    use(c, bg_street()); traffic(c, t + 16)
    dauren(c, 1150, 1080, 0.95, t, face="happy", arms="shrug")
    aibek(c, 700, 1080, 0.95, t, face="happy" if t > 3.5 else "smile")
    if t > 3.5:
        big_text(c, 900, 160, "ХА-ХА-ХА!", 90, P(s, t, 0.3, 3.5), fill=(255, 214, 40))
add(2, 3, s2_joke, cam=push(1.0, 1.06))
def s2_freeze(c, t, s):
    s2_joke(c, 6.5, s)
    c.img = c.img.convert('L').convert('RGB'); c.d = ImageDraw.Draw(c.img)
    label(c, 960, 160, "ӘЗІРГЕ...", 70, bg=(200, 50, 50), sc=P(s, t))
add(2, 4, s2_freeze, cam=push(1.0, 1.15, 700, 400), trans='flash')

def exam_room(c, t, face="cool", arms="down", proctor=None, clock="04:00:00"):
    use(c, bg_classroom())
    c.text(960, 300, "ҰБТ — СЫНАҚ", 90, fill=(240, 240, 220), path=FB)
    c.rect(1250, 160, 1520, 250, (30, 30, 30), 5, r=10); c.text(1385, 205, clock, 44, fill=(255, 80, 80), path=FB)
    for k, x in enumerate([300, 1620]):
        boy2(c, x, 1000, 0.62, t + k, face="think", pose="sit") if k == 0 else girl(c, x, 1000, 0.62, t, face="think", pose="sit")
        desk(c, x, 880, 240)
    aibek(c, 960, 1000, 0.7, t, face=face, arms=arms, pose="sit")
    desk(c, 960, 880, 300)
    c.rect(880, 840, 1040, 862, WHITE, 3)
    if proctor:
        proctor(c)
add(2, 5, lambda c, t, s: exam_room(c, t, clock="04:00:00"), cam=push(1.0, 1.06), trans='whip')
add(2, 6, lambda c, t, s: exam_room(c, t, clock="03:5%d:%02d" % (6 - int(t / 2), 59 - int(t * 7) % 60)), cam=push(1.2, 1.4, 960, 700))
add(2, 7, lambda c, t, s: exam_room(c, t, face="smile", arms="wave", proctor=lambda c: saule(c, 1450, 1000, 0.75, t, face="surprised")), cam=push(1.0, 1.04))
def s2_kom(c, t, s):
    exam_room(c, t, proctor=lambda c: [komissia(c, 1350, 1000, 0.75, t), komissia(c, 1600, 1000, 0.75, t + 1, face="surprised")])
    label(c, 960, 160, "ШПАРГАЛКА?", 70, bg=(200, 50, 50), sc=P(s, t, 0.3, 2.5))
add(2, 8, s2_kom, cam=push(1.0, 1.08, 1100, 540))
def s2_mic(c, t, s):
    exam_room(c, t, proctor=lambda c: komissia(c, 1250, 1000, 0.8, t, face="surprised", arms="point"))
add(2, 9, s2_mic, cam=still(1.5, 1150, 450), trans='cut')
def s2_pen(c, t, s):
    exam_room(c, t, face="cool", proctor=lambda c: komissia(c, 1250, 1000, 0.8, t, face="think"))
    label(c, 1250, 200, "қаламның сиясы: 3 мин", 40, bg=(40, 80, 150), sc=P(s, t, 0.3, 1.2))
add(2, 10, s2_pen, cam=still(1.3, 1080, 500))
def s2_cams(c, t, s):
    use(c, bg_classroom())
    aibek(c, 960, 1000, 0.7, t, face="cool", pose="sit"); desk(c, 960, 880, 300)
    for x, y in [(200, 200), (1720, 200), (960, 120)]:
        c.rect(x - 60, y - 35, x + 60, y + 35, (40, 40, 45), 5, r=8); c.ell(x + 70, y, 25, 25, (60, 60, 70), 5)
        if int(t * 2) % 2: c.ell(x - 40, y - 20, 8, 8, RED)
add(2, 11, s2_cams, cam=push(1.0, 1.08))
def s2_result(c, t, s):
    rays(c, t, (30, 120, 70), (40, 140, 85))
    big_text(c, 960, 330, "140 / 140", 200, P(s, t, 0.3, 0.6))
    label(c, 960, 560, "уақыты: 2 минут", 56, sc=P(s, t, 0.3, 2.5))
    label(c, 960, 690, "Тестегі қате сұрақ: №27", 48, bg=(200, 50, 50), sc=P(s, t, 0.3, 5.0))
add(2, 12, s2_result, trans='flash')
def canteen(c, t, who=None, aface="cool", aarms="down", prop=None):
    use(c, bg_canteen())
    table(c, 520, 1400, 800)
    for k, (x, fn) in enumerate([(380, dauren), (1540, girl), (1760, boy2)]):
        fn(c, x, 1000, 0.72, t + k, face=("surprised" if who != k else "smile"), arms=("point" if who == k else "down"))
    aibek(c, 960, 1000, 0.72, t, face=aface, arms=aarms, pose="sit")
    table(c, 520, 1400, 800, legs=False)
    if prop: prop(c)
add(2, 13, lambda c, t, s: canteen(c, t), cam=push(1.0, 1.05), trans='whip')
add(2, 14, lambda c, t, s: canteen(c, t, 0), cam=still(1.4, 600, 480))
def s2_pi(c, t, s):
    rays(c, t, (40, 40, 110), (55, 55, 135))
    digits = "3,14159265358979323846"
    n = int(clamp(t / (s.dur * 0.85)) * len(digits))
    big_text(c, 960, 420, "π", 200, 1.0, fill=WHITE)
    big_text(c, 960, 700, digits[:max(1, n)], 100, 1.0)
add(2, 15, s2_pi, trans='zoom')
add(2, 16, lambda c, t, s: canteen(c, t, 2), cam=still(1.4, 1500, 480))
def s2_seven(c, t, s):
    canteen(c, t, aface="cool", aarms="point")
    big_text(c, 1350, 300, "7", 260, P(s, t, 0.25, 0.1))
add(2, 17, s2_seven, cam=push(1.2, 1.3, 1100, 500), trans='cut')
add(2, 18, lambda c, t, s: canteen(c, t, 1, prop=lambda c: rubik(c, 1300, 520, 0.8, False, t)), cam=still(1.3, 1250, 500))
def s2_cube(c, t, s):
    rays(c, t, (240, 140, 40), (250, 160, 60))
    rubik(c, 960, 480, 2.0, t > 3.0, t)
    label(c, 960, 160, "Әлем рекорды ≈ 3 сек", 56, sc=P(s, t))
    if t > 3: big_text(c, 960, 800, "2 сек!", 120, P(s, t, 0.3, 3.0))
add(2, 19, s2_cube, trans='whip')
def s2_gift(c, t, s):
    canteen(c, t, 1, aface="happy", prop=lambda c: rubik(c, 1060, 760, 0.5, True))
    for k in range(5):
        ph = (t * 0.6 + k / 5) % 1
        heart(c, 1540 + k * 30 - 60, 450 - ph * 300, 22)
add(2, 20, s2_gift, cam=push(1.2, 1.35, 1300, 500))
add(2, 21, lambda c, t, s: canteen(c, t, 2, prop=lambda c: notebook_pile(c, 1250, 770, 3)), cam=still(1.4, 1500, 480))
def s2_money(c, t, s):
    canteen(c, t, aface="cool", aarms="phone", prop=lambda c: notebook_pile(c, 1250, 770, int(1 + t * 4)))
    v = int(clamp(t / (s.dur * 0.9)) * 50) * 1000
    label(c, 960, 160, f"{v:,} ₸".replace(",", " "), 70, bg=(30, 120, 70))
add(2, 22, s2_money, cam=push(1.0, 1.06))
def dir_office(c, t, dface="smile", aface="cool", extra=None):
    use(c, bg_office())
    director(c, 1300, 1000, 0.78, t, face=dface, arms="shrug" if dface == "smile" else "down")
    aibek(c, 700, 1000, 0.78, t, face=aface)
    office_desk(c)
    for k in range(6):
        c.rect(700 + k * 60, 740 - k * 6, 760 + k * 60, 760 - k * 6, WHITE, 2)
    if extra: extra(c)
add(2, 23, lambda c, t, s: dir_office(c, t), until=(2, 25), cam=push(1.0, 1.08), trans='whip')
def s2_40(c, t, s):
    dir_office(c, t, dface="surprised")
    big_text(c, 960, 200, "00:%02d" % min(40, int(t * 25)), 120, 1.0, fill=(255, 80, 80))
add(2, 25, s2_40, cam=still(1.15, 960, 500))
def s2_saule(c, t, s):
    use(c, bg_classroom())
    c.text(960, 260, "x³ + y³ = z³ ... ?", 80, fill=(240, 240, 220))
    saule(c, 1250, 1000, 0.85, t, face="sad" if s.start + t > nxt(2, 27)[0] else "think", arms="phone")
    aibek(c, 700, 1000, 0.85, t, face="cool")
    if s.start + t > nxt(2, 27)[0]:
        tear(c, 1215, 420, t); tear(c, 1285, 420, t + 0.3)
add(2, 26, s2_saule, until=(2, 28), cam=push(1.0, 1.4, 960, 540, 1250, 430))
def s2_curve(c, t, s):
    rays(c, t, (40, 60, 110), (50, 75, 130))
    bell_curve(c, t)
    T = s.start + t
    k1 = nxt(2, 28)[0] + 4.0
    label(c, 960 - 470, 300, "орташа: 100", 40, sc=pop(T, s.start + 1.5, 0.3))
    label(c, 960, 380, "130+ : тек 2%", 40, bg=(200, 50, 50), sc=pop(T, k1, 0.3))
    if T > nxt(2, 29)[0]:
        x = lerp(1400, 2100, seg(T, nxt(2, 30)[0], nxt(2, 30)[0] + 1.5))
        aibek(c, x, 820, 0.45, t, face="happy", arms="up")
        label(c, 1500, 200, "300 → ?", 60, bg=(200, 50, 50))
add(2, 28, s2_curve, until=(3, 1), trans='zoom')

# ============================== 3. RELATIVES & WEDDING ===========================
CHAT = [(3, "Айбекжан, баламның математикасын түсіндіріп жіберші", 0), (4, "Салық декларациясын толтырып берші", 1),
        (5, "Кредитті қалай тезірек жабуға болады?", 2), (6, "Лотереяның келесі нөмірлерін айтшы", 3),
        (7, "Балам, ақылды екенсің, енді үйлен", 0)]
def s3_chat(c, t, s):
    rays(c, t, (0, 120, 130), (0, 140, 150))
    T = s.start + t
    phone_frame(c, 960, 540)
    c.text(960, 135, "ТУЫСТАР ЧАТЫ", 34, fill=WHITE, path=FB)
    n = int(clamp((T - nxt(3, 2)[0]) / 2.6) * 47) if T > nxt(3, 2)[0] else 0
    if n: c.ell(1220, 120, 40, 40, RED, 4); c.text(1220, 120, str(n), 30, fill=WHITE, path=FB)
    y = 200
    shown = [m for m in CHAT if T > nxt(3, m[0])[0]][-5:]
    for i, txt, who in shown:
        chat_msg(c, 690, y, txt, who, pop(T, nxt(3, i)[0], 0.25)); y += 130
add(3, 1, s3_chat, until=(3, 8), cam=push(1.0, 1.1, 960, 540, 960, 600), trans='dip')
def s3_reply(c, t, s):
    use(c, bg_bedroom())
    aibek(c, 960, 1000, 0.85, t, face="cool", arms="phone")
    for k, (txt, tt) in enumerate([("математика: 3 мин ✔", 1.5), ("декларация ✔", 4.5), ("кредит: 2 жыл ерте ✔", 7.0)]):
        label(c, 1450, 300 + k * 120, txt.replace("✔", "+"), 40, bg=(30, 120, 70), sc=P(s, t, 0.3, tt))
add(3, 8, s3_reply, until=(3, 9), cam=push(1.0, 1.05))
def s3_lotto(c, t, s):
    rays(c, t, (60, 30, 100), (75, 40, 120))
    relative(c, 420, 1000, 0.8, t, 3, face="surprised")
    big_text(c, 1150, 330, "1 : 14 000 000", 110, P(s, t, 0.3, 2.5))
    T = s.start + t
    if T > nxt(3, 10)[0] + 5.0:
        c.poly([(1500, 450), (1420, 620), (1480, 620), (1400, 800), (1560, 580), (1490, 580), (1560, 450)], (255, 230, 60), 5)
        label(c, 1150, 520, "найзағай соғу мүмкіндігінен де аз", 40, sc=pop(T, nxt(3, 10)[0] + 5.0, 0.3))
add(3, 9, s3_lotto, until=(3, 11), cam=push(1.0, 1.05), trans='whip')
def wedding(c, t, mic=True, aface="cool", lights=False):
    use(c, bg_wedding())
    if lights: party_lights(c, t)
    for k, x in enumerate([200, 330, 1600, 1740]):
        relative(c, x, 1060, 0.6, t + k, k, face="happy" if lights else "smile")
    relative(c, 760, 1000, 0.78, t, 1, face="happy", arms="phone" if mic else "up", role="asaba")   # асаба
    if mic: c.ell(760, 620, 16, 22, (40, 40, 45), 4)
    aibek(c, 1160, 1000, 0.78, t, face=aface)
add(3, 11, lambda c, t, s: wedding(c, t), until=(3, 13), cam=push(1.0, 1.2, 960, 540, 960, 500), trans='flash')
def s3_money(c, t, s):
    wedding(c, t)
    label(c, 520, 140, "2 340 000 ₸", 70, bg=(30, 120, 70), sc=P(s, t))
    for k in range(3):
        x = 1480 + k * 170
        c.rect(x - 70, 240, x + 70, 330, WHITE, 5, r=6); c.poly([(x - 70, 240), (x, 290), (x + 70, 240)], (230, 230, 230), 4)
        c.text(x, 360, "бос", 30, fill=WHITE, stroke=5, path=FB) if t > 2.5 else None
add(3, 13, s3_money, cam=push(1.0, 1.06))
add(3, 14, lambda c, t, s: wedding(c, t, False, "happy", True), cam=shake(still(1.05), 4), trans='flash')
def s3_sub(c, t, s):
    rays(c, t, (180, 30, 40), (200, 45, 55))
    aibek(c, 600, 1400, 1.3, t, face="cool")
    big_text(c, 1350, 300, "90%", 200, P(s, t, 0.3, 2.2), fill=WHITE)
    T = s.start + t
    k = pop(T, nxt(3, 16)[0] + 0.5, 0.3)
    if k:
        c.rect(1350 - 260 * k, 560 - 70 * k, 1350 + 260 * k, 560 + 70 * k, RED, 7 * k, r=30)
        c.text(1350, 560, "ЖАЗЫЛУ", 70 * k, fill=WHITE, path=FB)
        if int(t * 3) % 2: c.ell(1530, 640, 26, 26, WHITE, 4)
add(3, 15, s3_sub, until=(4, 1), trans='zoom', cam=push(1.0, 1.06))

# ============================== 4. FAME ==========================================
t4 = nxt(4, 1)[0]
E.TIMERS += [(t4, nxt(4, 4)[0], "Қалды: 12 сағат"), (nxt(4, 4)[0], nxt(4, 13)[0], "Қалды: 9 сағат"), (nxt(4, 13)[0], nxt(4, 18)[0], "Қалды: 6 сағат"),
             (nxt(4, 18)[0], nxt(4, 23)[0], "Қалды: 5 сағат"), (nxt(4, 23)[0], nxt(4, 30)[0], "Қалды: 4 сағат"), (nxt(4, 30)[0], nxt(5, 13)[0], "Қалды: 3 сағат"),
             (nxt(5, 13)[0], nxt(6, 1)[0], "Қалды: 1 сағат")]
def s4_timer(c, t, s):
    use(c, bg_space(3)); earth(c, 1500, 900, 300)
    big_text(c, 760, 420, "12 сағат", 200, P(s, t), fill=(255, 80, 80))
add(4, 1, s4_timer, trans='dip', cam=push(1.0, 1.08))
def s4_famous(c, t, s):
    use(c, bg_street()); traffic(c, t)
    aibek(c, 960, 1000, 0.85, t, face="cool")
    for k, x in enumerate([350, 600, 1350, 1600]):
        suit(c, x, 1060, 0.7, t + k, col=[(90, 90, 100), (60, 120, 180), (150, 60, 60), (80, 80, 80)][k], arms="phone")
    camera_flash(c, t, 5)
add(4, 2, s4_famous, cam=push(1.0, 1.08))
def s4_media(c, t, s):
    use(c, bg_living())
    def inner(x, y, w, h):
        vgrad(c, y - h / 2, y + h / 2, (40, 90, 160), (80, 140, 210), x - w / 2, x + w / 2, 10)
        aibek(c, x, y + h / 2 + 120, 0.45, t, face="cool")
        c.rect(x - w / 2, y + h / 2 - 60, x + w / 2, y + h / 2, RED); c.text(x, y + h / 2 - 30, "ЖАҢАЛЫҚ", 32, fill=WHITE, path=FB)
    tv(c, 600, 400, 640, 380, inner)
    for k in range(3):
        x = 1250 + k * 170; y = 300 + k * 40
        c.rect(x, y, x + 200, y + 130, WHITE, 5); c.poly([(x, y), (x + 100, y + 70), (x + 200, y)], (230, 230, 230), 4)
        c.text(x + 100, y + 100, ["Oxford", "MIT", "ETH"][k], 26, fill=OUT, path=FB)
    label(c, 1400, 680, "«Ақылды Айбектен ақшалы кеңес» — ЖАЛҒАН!", 34, bg=(200, 50, 50), sc=P(s, t, 0.3, 6.0))
add(4, 3, s4_media, cam=push(1.0, 1.05))
def lecture(c, t, board=(), pface="surprised", aface="cool", aarms="point"):
    use(c, bg_hall_lecture())
    for k, ln in enumerate(board):
        c.text(960, 190 + k * 110, ln, 70, fill=(240, 240, 220), path=FB)
    aibek(c, 1300, 980, 0.7, t, face=aface, arms=aarms)
    for k, x in enumerate([250, 520, 1650]):
        prof(c, x, 1020, 0.66, t + k, face=pface, variant=k)
add(4, 4, lambda c, t, s: lecture(c, t, ["Риман гипотезасы", "1859 — ?"], "smile", "cool", "down"), cam=push(1.0, 1.1, 400, 540), trans='whip')
def s4_millen(c, t, s):
    rays(c, t, (30, 100, 60), (40, 120, 75))
    big_text(c, 960, 150, "7 есеп × 1 000 000 $", 90, P(s, t))
    for k in range(7):
        x = 330 + k * 210; solved = k == 0 or (k == 3 and t > 7.5)
        c.rect(x - 85, 380, x + 85, 640, WHITE, 6, r=14)
        c.text(x, 470, str(k + 1), 80, fill=OUT, path=FB)
        if solved: c.text(x, 580, "ШЕШІЛДІ", 22, fill=(30, 140, 70), path=FB)
    label(c, 960, 800, "20+ жылда — тек 1 шешілді", 46, bg=(200, 50, 50), sc=P(s, t, 0.3, 6))
add(4, 5, s4_millen, trans='zoom')
add(4, 6, lambda c, t, s: lecture(c, t, ["Риман гипотезасы", "ДӘЛЕЛДЕНДІ!"], "surprised", "cool", "point"), cam=push(1.0, 1.08))
def s4_kitchen(c, t, s):
    use(c, bg_kitchen())
    mama(c, 1200, 1000, 0.85, t, face="happy", arms="up")
    aibek(c, 700, 1000, 0.85, t, face="smile")
    label(c, 960, 160, "1 000 000 $ → жаңа ас үй", 56, bg=(30, 120, 70), sc=P(s, t))
add(4, 7, s4_kitchen, cam=push(1.0, 1.06), trans='whip')
def s4_ast(c, t, s, red=False):
    use(c, bg_space(4)); earth(c, 960, 540, 150)
    rng = random.Random(2)
    for k in range(9):
        r = rng.uniform(260, 480); a = rng.uniform(0, 6.28) + t * 0.2 * rng.uniform(0.5, 1.5)
        c.d.ellipse([v * SS for v in (960 - r, 540 - r * 0.55, 960 + r, 540 + r * 0.55)], outline=(80, 90, 130), width=int(2 * SS))
        hot = red and k == 4
        x, y = 960 + math.cos(a) * r, 540 + math.sin(a) * r * 0.55
        asteroid(c, x, y, 26 if not hot else 40, t, fire=False)
        if hot:
            c.d.ellipse([v * SS for v in (x - 70, y - 70, x + 70, y + 70)], outline=RED, width=int(7 * SS))
add(4, 8, s4_ast, cam=push(1.0, 1.1), trans='flash')
def s4_p14(c, t, s):
    lecture(c, t, ["Барлық астероидтар:", "жауабы — 14-бет"], "surprised", "cool", "phone")
    book(c, 1300, 520, 90, 110, open_=True); c.text(1300, 600, "14", 30, fill=OUT, path=FB)
add(4, 9, s4_p14, cam=still(1.3, 1200, 480))
add(4, 10, lambda c, t, s: s4_ast(c, t, s, True), cam=push(1.2, 1.6, 960, 540, 1100, 500), trans='zoom')
def s4_pie(c, t, s):
    use(c, bg_space(5))
    k = seg(T_(s, t), s.start + 0.5, s.start + 2.5)
    c.d.pieslice([v * SS for v in (660, 240, 1260, 840)], -90, -90 + 360 * k, fill=(40, 40, 70), outline=WHITE, width=int(5 * SS))
    c.d.pieslice([v * SS for v in (660, 240, 1260, 840)], -90 + 342 * k, -90 + 360 * k, fill=(90, 170, 255), outline=WHITE, width=int(5 * SS))
    big_text(c, 960, 540, "95%", 140, k, fill=WHITE)
    label(c, 1500, 900, "?", 70, bg=(200, 50, 50), sc=P(s, t, 0.3, 2.5))
add(4, 11, s4_pie)
def s4_sit(c, t, s):
    use(c, bg_hall_lecture())
    for k, x in enumerate([450, 960, 1470]):
        prof(c, x, 1000, 0.8, t + k, face="surprised", variant=k, pose="sit" if t > 2.0 else "stand")
    label(c, 960, 160, "15-беттен бастап оқыңыз", 50, sc=P(s, t))
add(4, 12, s4_sit, cam=push(1.0, 1.05), trans='whip')
def s4_gov(c, t, s, blue=None):
    use(c, bg_gov())
    for k, x in enumerate([300, 520, 1400, 1620]):
        suit(c, x, 1060, 0.72, t + k, face="surprised", col=[(40, 50, 80), (60, 60, 70), (40, 50, 80), (70, 60, 50)][k], hair=[(30, 30, 30), (150, 150, 150), (60, 40, 30), (100, 100, 100)][k])
    aibek(c, 960, 960, 0.72, t, face="cool", arms="point")
    if blue: blue(c)
add(4, 13, s4_gov, cam=push(1.0, 1.06), trans='dip')
def s4_smog(c, t, s):
    k = seg(T_(s, t), s.start + 1.0, s.start + s.dur * 0.8)
    vgrad(c, 0, 700, (120, 190, 240), (210, 235, 250))
    c.poly([(0, 640), (300, 260), (520, 420), (800, 200), (1100, 380), (1400, 240), (1700, 400), (1920, 300), (1920, 700), (0, 700)], (130, 150, 190))
    for x, y in [(300, 260), (800, 200), (1400, 240)]:
        c.poly([(x - 80, y + 90), (x, y), (x + 80, y + 90)], WHITE)
    for i in range(14):
        h = 120 + (i * 37) % 200
        c.rect(i * 140, 760 - h, i * 140 + 110, 760, (200, 200, 210), 4)
    c.rect(0, 760, 1920, 1080, (120, 120, 130))
    lay = Image.new('RGBA', c.img.size, (140, 130, 110, int(200 * (1 - k)))); c.img.paste(lay, (0, 0), lay); c.d = ImageDraw.Draw(c.img)
    label(c, 960, 140, "Алматы: ТҮТІН ЖОҚ" if k > 0.6 else "Алматы: смог", 56, bg=(30, 120, 70) if k > 0.6 else (120, 110, 100))
add(4, 14, s4_smog, cam=push(1.0, 1.06))
def s4_grid(c, t, s):
    use(c, bg_steppe())
    for k in range(6):
        x = 200 + k * 300
        c.rect(x - 8, 400, x + 8, 700, WHITE, 3)
        for j in range(3):
            a = t * 3 + j * 2.094
            c.line([(x, 400), (x + math.cos(a) * 130, 400 + math.sin(a) * 130)], WHITE, 14)
        c.ell(x, 400, 14, 14, (200, 200, 200), 3)
    for k in range(5):
        x = 300 + k * 330
        c.poly([(x - 120, 900), (x + 120, 900), (x + 80, 800), (x - 160, 800)], (40, 60, 140), 5)
    label(c, 960, 140, "Жел + Күн = бүкіл елге жарық", 52, sc=P(s, t))
add(4, 15, s4_grid, cam=push(1.0, 1.06, 900, 540, 1020, 540), trans='whip')
def s4_aral(c, t, s):
    rays(c, t, (210, 190, 130), (220, 200, 140))
    k = seg(T_(s, t), nxt(4, 17)[0] + 4, nxt(4, 17)[0] + 10)
    c.ell(960, 540, 420, 330, (240, 220, 170), 6)
    c.ell(820, 380, 150 + 250 * k, 110 + 200 * k, (60, 140, 210), 5)
    c.ell(1080, 650, 80 + 280 * k, 70 + 220 * k, (60, 140, 210), 5)
    c.rect(870, 470, 890, 520, (120, 90, 60))
    label(c, 960, 120, "АРАЛ ТЕҢІЗІ", 60, bg=(40, 80, 150))
    label(c, 700, 960, "Көкарал бөгеті, 2005", 38, sc=pop(T_(s, t), nxt(4, 17)[0] + 2.5, 0.3))
add(4, 16, s4_aral, until=(4, 18), cam=push(1.0, 1.1), trans='zoom')
def corp(c, t, screen=None, n=4):
    use(c, bg_corp())
    if screen: screen(c)
    for k in range(n):
        suit(c, 260 + k * 230, 1050, 0.66, t + k, face="smile", col=[(30, 30, 40), (80, 30, 40), (30, 60, 90), (60, 60, 60)][k % 4])
    aibek(c, 1550, 1000, 0.78, t, face="cool", arms="point")
add(4, 18, lambda c, t, s: corp(c, t), cam=push(1.0, 1.05), trans='whip')
def scr(txt, col=RED):
    return lambda c: c.text(960, 300, txt, 60, fill=col, path=FB)
add(4, 19, lambda c, t, s: corp(c, t, scr("ҚОСЫМША: 3 ОСАЛДЫҚ!")), cam=still(1.15, 1100, 500))
def battery(c):
    c.rect(800, 200, 1080, 400, WHITE, 8, r=14); c.rect(1080, 260, 1110, 340, WHITE, 6)
    c.rect(815, 215, 870, 385, RED); c.text(1150, 420, "-40°C", 46, fill=(120, 190, 255), path=FB)
add(4, 20, lambda c, t, s: corp(c, t, battery), cam=still(1.15, 1100, 500))
add(4, 21, lambda c, t, s: corp(c, t, scr("$$$ ТЫМ ҚЫМБАТ")), cam=still(1.15, 1100, 500))
def s4_mama_no(c, t, s):
    corp(c, t, n=3)
    mama(c, 1800, 1000, 0.78, t, face="smile", arms="hips")
    label(c, 1550, 160, "Мамам рұқсат бермейді", 46, sc=P(s, t, 0.3, 2.0))
add(4, 22, s4_mama_no, cam=push(1.0, 1.15, 1300, 540))
def s4_dark(c, t, s):
    use(c, bg_night_street())
    van(c, 1300, 900, 0.9, True, t=t)
    thug(c, 600, 1000, 0.75, t); thug(c, 820, 1000, 0.75, t, variant=1)
add(4, 23, s4_dark, cam=push(1.0, 1.08), trans='dip')
def s4_grab(c, t, s):
    use(c, bg_street())
    van(c, 1450, 858, 0.85, False)
    thug(c, 600, 1000, 0.78, t, face="smile", arms="point"); thug(c, 1000, 1000, 0.78, t, variant=1)
    aibek(c, 800, 1000, 0.78, t, face="think")
add(4, 24, s4_grab, cam=push(1.0, 1.08))
def s4_inside(c, t, s):
    use(c, bg_van_inside())
    thug(c, 600, 1000, 0.85, t, face="smile", arms="shrug"); aibek(c, 1300, 1000, 0.85, t, face="cool")
    label(c, 960, 160, "Банктердің жүйесін бұз!", 50, bg=(30, 30, 30), sc=P(s, t))
add(4, 25, s4_inside, cam=push(1.0, 1.1, 700, 500), trans='whip')
def s4_fuel(c, t, s):
    rays(c, t, (40, 40, 50), (55, 55, 70))
    cx, cy, R = 560, 620, 260
    c.d.arc([v * SS for v in (cx - R, cy - R, cx + R, cy + R)], 180, 360, fill=WHITE, width=int(40 * SS))
    ang = math.pi + 0.2 + 0.05 * math.sin(t * 20)
    c.line([(cx, cy), (cx + math.cos(ang) * 200, cy + math.sin(ang) * 200)], RED, 16)
    c.text(cx, cy + 80, "ЖАНАРМАЙ", 44, fill=WHITE, path=FB)
    c.line([(1000, 700), (1700, 700)], WHITE, 10)
    k = seg(T_(s, t), s.start + 2, s.start + 6)
    c.ell(lerp(1000, 1700, k), 700, 26, 26, (40, 40, 45), 5)
    c.rect(1640, 520, 1780, 640, (40, 80, 200), 6, r=10); c.text(1710, 580, "POLICE", 26, fill=WHITE, path=FB)
    label(c, 1350, 800, "3 шақырым", 50, sc=P(s, t, 0.3, 1.5))
add(4, 26, s4_fuel, trans='zoom')
def s4_flash(c, t, s):
    walk(c, t + 2)
    c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (60, 50, 30)), 0.35); c.d = ImageDraw.Draw(c.img)
    c.d.ellipse([v * SS for v in (1500, 520, 1800, 600)], outline=RED, width=int(7 * SS))
    label(c, 960, 160, "КЕШЕ ТАҢЕРТЕҢ", 56, bg=(150, 110, 40))
    if t > s.dur * 0.6:
        phone_frame(c, 400, 560, 360, 560)
        c.text(400, 500, "Полиция", 34, fill=OUT, path=FB); c.text(400, 580, "777 QYL 02", 34, fill=RED, path=FB)
add(4, 27, s4_flash, cam=push(1.0, 1.06), trans='flash')
def s4_police(c, t, s):
    use(c, bg_night_street())
    van(c, 800, 900, 0.9, False)
    for k in range(2):
        car(c, 1500 + k * 300, 1000, (240, 240, 250), 1.1)
        c.rect(1460 + k * 300, 820, 1540 + k * 300, 845, RED if int(t * 6) % 2 else (40, 80, 220), 4)
    aibek(c, 1150, 1000, 0.75, t, face="cool")
    if s.start + t < nxt(4, 29)[0]:
        label(c, 960, 160, "Банк жүйесі: ТҮЗЕТІЛДІ", 50, bg=(30, 120, 70), sc=P(s, t, 0.3, 1.5))
    else:
        for k, x in enumerate([250, 450]): thug(c, x, 1000, 0.7, t, face="sad", arms="up" if k else "down")
add(4, 28, s4_police, until=(4, 30), cam=push(1.0, 1.06))
def s4_glitch(c, t, s):
    use(c, bg_bedroom(True))
    aibek(c, 960, 960, 0.85, t, face="think")
    rng = random.Random(int(t * 10))
    for _ in range(6):
        y = rng.uniform(0, 1080); c.rect(0, y, 1920, y + rng.uniform(4, 20), rng.choice([(255, 0, 80), (0, 255, 220), (20, 20, 20)]))
add(4, 30, s4_glitch, cam=shake(push(1.0, 1.12), 4), trans='flash')

# ============================== 5. DOWNSIDE ======================================
def s5_dauren(c, t, s, face_d="happy", face_a="cool", sad=False):
    use(c, bg_street()); traffic(c, t)
    dauren(c, 1150, 1080, 0.95, t, face=face_d, arms="shrug" if not sad else "down")
    aibek(c, 700, 1080, 0.95, t, face=face_a)
add(5, 1, lambda c, t, s: s5_dauren(c, t, s), until=(5, 3), trans='dip')
add(5, 3, lambda c, t, s: s5_dauren(c, t, s, "sad", "cool"), cam=still(1.3, 960, 480))
def s5_know(c, t, s):
    rays(c, t, (60, 60, 80), (70, 70, 95))
    for k, (txt, x) in enumerate([("анекдоттың соңы", 420), ("фильмнің финалы", 960), ("доп қайда түседі", 1500)]):
        c.rect(x - 220, 300, x + 220, 640, WHITE, 6, r=20)
        c.text(x, 470, "✓" if False else "БІЛЕМ", 70, fill=(30, 120, 70), path=FB)
        label(c, x, 720, txt, 34, sc=P(s, t, 0.3, 0.5 + k * 1.2))
add(5, 4, s5_know, until=(5, 6), cam=push(1.0, 1.05), trans='whip')
def s5_leave(c, t, s):
    use(c, bg_street())
    dauren(c, 1100 + t * 140, 1000, 0.8, t, face="sad", walk=t * 6)
    aibek(c, 600, 1000, 0.8, t, face="sad")
add(5, 6, s5_leave, cam=push(1.0, 1.06))
def s5_palau(c, t, s, face_m="smile", lecture_=False):
    use(c, bg_kitchen())
    mama(c, 1350, 1000, 0.85, t, face=face_m, arms="phone")
    aibek(c, 600, 1000, 0.85, t, face="cool", arms="point" if lecture_ else "down")
    c.rect(780, 780, 1180, 800, (120, 120, 130), 5)
    kazan(c, 980, 700, t)
    if lecture_:
        label(c, 960, 140, "крахмал → желатиндену: 60–80°C", 44, bg=(40, 80, 150), sc=P(s, t))
add(5, 7, lambda c, t, s: s5_palau(c, t, s), trans='whip')
add(5, 8, lambda c, t, s: s5_palau(c, t, s, "think", True), cam=push(1.0, 1.06))
add(5, 9, lambda c, t, s: s5_palau(c, t, s, "sad"), cam=still(1.4, 1350, 420))
def s5_alone(c, t, s):
    c.rect(0, 0, 1920, 1080, (10, 15, 40))
    neurons(c, t)
    aibek(c, 960, 1080, 0.85, t, face="sad")
    if s.start + t > nxt(5, 11)[0]:
        label(c, 960, 140, "86 000 000 000 нейрон", 56, sc=pop(s.start + t, nxt(5, 11)[0] + 0.5, 0.3))
add(5, 10, s5_alone, until=(5, 13), cam=push(1.0, 1.2, 960, 540, 960, 600), trans='dip')
def s5_aje(c, t, s, face_g="smile", face_a="cool"):
    use(c, bg_kitchen())
    c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (40, 40, 80)), 0.35); c.d = ImageDraw.Draw(c.img)
    aibek(c, 640, 1000, 0.8, t, face=face_a, pose="sit")
    aje(c, 1300, 1000, 0.8, t, face=face_g, pose="sit")
    table(c, 380, 1560, 800)
    cup(c, 1240, 790, 1.0, 1.0, t); cup(c, 760, 790, 1.0, 1.0, t)
add(5, 13, lambda c, t, s: s5_aje(c, t, s), cam=push(1.0, 1.3, 960, 540, 1250, 450), trans='fade')
def s5_stat(c, t, s):
    s5_aje(c, t, s)
    label(c, 900, 160, "ықтималдығы: 0,0001%", 48, bg=(40, 80, 150), sc=P(s, t, 0.3, 3))
add(5, 14, s5_stat, cam=still(1.3, 700, 450))
add(5, 15, lambda c, t, s: s5_aje(c, t, s, "sad", "think"), cam=push(1.5, 1.7, 1300, 400))
def s5_weight(c, t, s):
    c.rect(0, 0, 1920, 1080, (15, 15, 30))
    glow(c, 960, 500, 400, (60, 60, 120), 120)
    aibek(c, 960, 1000, 0.85, t, face="sad")
    if s.start + t > nxt(5, 17)[0]:
        big_text(c, 960, 160, "Сөздің салмағы", 80, pop(s.start + t, nxt(5, 17)[0] + 0.5, 0.3), fill=WHITE)
add(5, 16, s5_weight, until=(6, 1), cam=push(1.0, 1.15), trans='dip')

# ============================== 6. DECISION ======================================
def call(c, t, s, ast=False, plans=False, aface="think"):
    use(c, bg_bedroom(True))
    laptop(c, 960, 430, 900, 520, lambda x, y, w, h: scientist_grid(c, x, y, w, h, t, ast))
    aibek(c, 960, 1350, 0.9, t, face=aface)
    eye_glow(c, 960, 1350, 0.9, t) if aface == "cool" else None
add(6, 1, lambda c, t, s: call(c, t, s), trans='dip', cam=push(1.0, 1.06))
def s6_ast(c, t, s):
    use(c, bg_space(6)); earth(c, 1550, 800, 260)
    asteroid(c, lerp(300, 600, t / s.dur), lerp(250, 380, t / s.dur), 140, t)
    label(c, 500, 600, "ені > 1 км", 50, bg=(200, 50, 50), sc=P(s, t, 0.3, 2.5))
add(6, 2, s6_ast, cam=shake(push(1.0, 1.1), 3), trans='flash')
def s6_plans(c, t, s):
    rays(c, t, (30, 30, 60), (40, 40, 80))
    T = s.start + t
    for k, (x, ttl, col) in enumerate([(520, "А: ЖАРУ", (200, 60, 40)), (1400, "Б: ИТЕРУ", (40, 120, 200))]):
        c.rect(x - 330, 220, x + 330, 820, col, 7, r=24)
        c.text(x, 300, ttl, 70, fill=WHITE, path=FB)
        asteroid(c, x, 560, 90, t, fire=False)
        if k == 0 and t > 2.0:
            glow(c, x, 560, 200, (255, 200, 80), 220)
        if k == 1 and t > 5.0:
            c.rect(x - 260, 540, x - 160, 580, (220, 220, 230), 4); c.line([(x - 120, 560), (x + 120, 500)], WHITE, 6)
    label(c, 960, 960, "компьютерлер: екі түрлі жауап", 40, sc=P(s, t, 0.3, s.dur - 2.5))
add(6, 3, s6_plans, trans='whip')
def s6_dart(c, t, s):
    use(c, bg_space(7))
    asteroid(c, 1200, 520, 120, t, fire=False)
    k = seg(T_(s, t), s.start + 1, s.start + 5)
    x = lerp(200, 1100, k)
    if k < 1:
        c.rect(x - 60, 500, x + 40, 540, (220, 220, 230), 4); c.rect(x - 90, 490, x - 60, 550, (60, 90, 160), 3)
    else:
        glow(c, 1100, 520, 160, (255, 240, 180), 200)
    label(c, 960, 140, "DART, 2022: орбита 32 минутқа өзгерді", 46, bg=(40, 80, 150), sc=P(s, t, 0.3, 1.0))
add(6, 4, s6_dart, cam=push(1.0, 1.06), trans='zoom')
def s6_count(c, t, s):
    call(c, t, s, ast=True)
    n = max(1, 10 - int(t / s.dur * 9.5))
    big_text(c, 1700, 860, str(n), 200, 1.0, fill=(255, 80, 80))
add(6, 5, s6_count, cam=push(1.0, 1.15, 960, 600), trans='cut')
def s6_think(c, t, s):
    call(c, t, s, ast=True, aface="think")
    if t > s.dur * 0.4:
        thought(c, 1500, 820, "әже...", 44, sc=pop(s.start + t, s.start + s.dur * 0.4, 0.3))
add(6, 6, s6_think, cam=push(1.3, 1.6, 960, 800, 960, 700))
def s6_say(c, t, s):
    rays(c, t, (180, 30, 40), (205, 45, 55))
    aibek(c, 960, 1500, 1.45, t, face="cool")
    big_text(c, 960, 160, "ЖАРМАҢЫЗДАР.", 90, P(s, t, 0.3, 0.2), fill=WHITE)
    big_text(c, 960, 290, "ИТЕРІҢІЗДЕР.", 90, P(s, t, 0.3, 1.6))
add(6, 7, s6_say, cam=push(1.0, 1.08), trans='zoom')
def s6_rain(c, t, s):
    use(c, bg_space(8)); earth(c, 960, 1300, 700)
    rng = random.Random(4)
    for k in range(30):
        ph = (t * 0.5 + rng.random()) % 1
        x, y = rng.uniform(300, 1600) + ph * 120, ph * 700
        c.ell(x, y, 10, 10, (140, 120, 100)); c.line([(x, y), (x - 50, y - 80)], (255, 150, 40), 5)
    c.line([(400, 120), (1500, 700)], RED, 24); c.line([(1500, 120), (400, 700)], RED, 24)
add(6, 8, s6_rain, cam=shake(still(1.0), 3), trans='flash')
def s6_two(c, t, s):
    use(c, bg_space(9)); earth(c, 960, 560, 260)
    asteroid(c, lerp(400, 200, t / s.dur), lerp(250, 120, t / s.dur), 70, t, fire=False)
    big_text(c, 960, 120, "2 сөз", 100, P(s, t), fill=(255, 214, 40))
    big_text(c, 960, 850, "8 000 000 000 адам", 90, P(s, t, 0.3, 1.2), fill=WHITE)
add(6, 9, s6_two, cam=push(1.0, 1.08))
def s6_after(c, t, s):
    use(c, bg_bedroom(True))
    aibek(c, 960, 980, 0.85, t, face="sad")
    thought(c, 1450, 330, "әже...", 46, sc=P(s, t, 0.3, 2.0))
add(6, 10, s6_after, until=(7, 1), cam=push(1.0, 1.12), trans='fade')

# ============================== 7. FINALE ========================================
def s7_sorry(c, t, s, hug=False):
    use(c, bg_living())
    c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (60, 50, 90)), 0.25); c.d = ImageDraw.Draw(c.img)
    aje(c, 1080, 1000, 0.85, t, face="smile" if hug else "sad", pose="sit", arms="phone" if hug else "down")
    aibek(c, 780, 1000, 0.85, t, face="sad" if not hug else "smile", pose="sit")
add(7, 1, lambda c, t, s: s7_sorry(c, t, s), trans='dip', cam=push(1.0, 1.15))
def s7_story(c, t, s):
    s7_sorry(c, t, s, True)
    thought(c, 1450, 300, "Атаң жас кезінде...", 40, sc=P(s, t, 0.3, 1.5), tail=(-1, 1))
    for k in range(4):
        ph = (t * 0.3 + k / 4) % 1
        heart(c, 900 + k * 60, 560 - ph * 300, 20)
add(7, 2, s7_story, until=(7, 4), cam=push(1.0, 1.1, 960, 540, 930, 500))
def s7_scale(c, t, s):
    rays(c, t, (40, 40, 80), (50, 50, 100))
    c.rect(950, 300, 970, 800, WHITE, 4); c.line([(600, 400), (1320, 400)], WHITE, 12)
    c.ell(600, 520, 160, 40, (240, 200, 120), 5); c.ell(1320, 520, 160, 40, (240, 200, 120), 5)
    label(c, 600, 640, "1 сөз = әженің жүрегі", 36, bg=(200, 50, 50))
    label(c, 1320, 640, "2 сөз = адамзат", 36, bg=(30, 120, 70))
add(7, 4, s7_scale, trans='whip')
def s7_moral(c, t, s):
    rays(c, t, (20, 40, 110), (30, 60, 140))
    T = s.start + t
    aibek(c, 960, 1420, 1.3, t, face="smile")
    if T > nxt(7, 6)[0]:
        big_text(c, 960, 140, "Ақыл — бәрін білу емес.", 70, pop(T, nxt(7, 6)[0] + 0.2, 0.3), fill=WHITE)
        big_text(c, 960, 250, "Қашан сөйлеп, қашан үндемеу.", 70, pop(T, nxt(7, 6)[0] + 2.8, 0.3))
add(7, 5, s7_moral, until=(7, 7), cam=push(1.0, 1.05), trans='zoom')
def s7_morning(c, t, s):
    use(c, bg_bed_top())
    T = s.start + t
    aibek(c, 960, 727, 0.75, t, face="sleep" if T < nxt(7, 8)[0] else "think")
    blanket(c, 420)
    if T < nxt(7, 8)[0]:
        c.bubble(1550, 200, "7 × 8 = ?", 48)
    else:
        thought(c, 1500, 200, "54?", 60)
add(7, 7, s7_morning, until=(7, 9), cam=push(1.0, 1.4, 960, 400, 960, 260), trans='flash')
def s7_cube(c, t, s):
    use(c, bg_bedroom())
    c.rect(1000, 720, 1500, 750, (150, 100, 60), 5)
    rubik(c, 1250, 640, 0.7, True)
    c.rect(1060, 660, 1180, 720, (255, 245, 160), 3); c.text(1120, 690, "Рақмет!", 18, fill=OUT, path=FB)
    aibek(c, 650, 980, 0.85, t, face="surprised")
add(7, 9, s7_cube, until=(8, 1), cam=push(1.0, 1.3, 960, 540, 1180, 600), trans='whip')

# ============================== 8. CTA ===========================================
def s8_cta(c, t, s):
    rays(c, t, (180, 30, 40), (205, 45, 55))
    T = s.start + t
    aibek(c, 520, 1000, 0.85, t, face="happy", arms="wave")
    big_text(c, 1250, 220, "IQ 300 бір күнге?", 80, P(s, t), fill=WHITE)
    label(c, 1250, 400, "Комментке жаз!", 60, bg=(30, 30, 40), sc=pop(T, nxt(8, 2)[0], 0.3))
    if T > nxt(8, 3)[0]:
        big_text(c, 1250, 580, "7 × 8 = 56", 100, pop(T, nxt(8, 3)[0] + 0.3, 0.3))
    if T > nxt(8, 4)[0]:
        k = pop(T, nxt(8, 4)[0], 0.3)
        c.rect(1250 - 260 * k, 800 - 70 * k, 1250 + 260 * k, 800 + 70 * k, WHITE, 7 * k, r=30)
        c.text(1250, 800, "ЖАЗЫЛУ", 70 * k, fill=RED, path=FB)
add(8, 1, s8_cta, until=E.TL['total'] + 2.0, trans='flash', cam=push(1.0, 1.04))

SHOTS = SH
