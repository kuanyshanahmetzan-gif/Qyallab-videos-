"""«Егер ауа ақылы болса ше?» — all scenes (16:9)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
import qlab as Q
import engine as E
from engine import Shot, push, still, shake
from world import *   # noqa
from world import _cv, _short, _g, _say

LN = {(l['scene'], l['idx']): l for l in E.LINES}
SC = E.TL['scenes']
NL = {sc: max(i for (s_, i) in LN if s_ == sc) for sc in range(9)}
def bounds(sc, i):
    a = SC[sc]['start'] if i == 1 else (LN[(sc, i - 1)]['end'] + LN[(sc, i)]['start']) / 2
    if i < NL[sc]:
        b = (LN[(sc, i)]['end'] + LN[(sc, i + 1)]['start']) / 2
    elif sc < 8:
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



def bus(c, x, y, s=1.0):
    c.rect(x - 520 * s, y - 380 * s, x + 520 * s, y - 50 * s, (240, 190, 40), 8, r=40 * s)
    for k in range(6):
        c.rect(x - 470 * s + k * 160 * s, y - 330 * s, x - 340 * s + k * 160 * s, y - 200 * s, (170, 215, 240), 5, r=10)
    for wx in (-330, 330):
        c.ell(x + wx * s, y - 50 * s, 66 * s, 66 * s, (40, 40, 45), 6); c.ell(x + wx * s, y - 50 * s, 28 * s, 28 * s, (190, 190, 200))
    label(c, x, y - 140 * s, "№ 32", 40, bg=(40, 40, 50))


def tears(c, x, y, s, t):
    for k in range(2):
        yy = y + ((t * 120 + k * 60) % 140) * s
        c.ell(x + (k * 2 - 1) * 42 * s, yy, 8 * s, 12 * s, (120, 190, 250))


def sweat(c, x, y, s, t):
    for k in range(3):
        yy = y + ((t * 90 + k * 50) % 120) * s
        c.ell(x + (k - 1) * 70 * s, yy, 9 * s, 13 * s, (150, 210, 255), 3)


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


def paper(c, x, y, w, h, lines_=4, ang=0, col=(252, 252, 248)):
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, 5, r=6)
    for k in range(lines_):
        yy = y - h / 2 + 50 + k * (h - 80) / max(1, lines_)
        c.line([(x - w / 2 + 30, yy), (x + w / 2 - 30, yy)], (190, 195, 210), 5)



# ================================================================ helpers for this story
def WT(sc, i, k=0, end=False):
    """time of word k (0-based; negative counts from the end) of line (sc, i)."""
    w = LN[(sc, i)]['words'][k]
    return w[1] if end else w[0]
def WF(sc, i, word, occ=0):
    """time of the occ-th word of line (sc, i) that starts with `word` (case/punctuation ignored)."""
    ws = LN[(sc, i)]['text'].split(); n = 0
    for k, x in enumerate(ws):
        if x.strip('«»!?.,:;—…').lower().startswith(word.strip('«»!?.,:;—…').lower()):
            if n == occ: return LN[(sc, i)]['words'][k][0]
            n += 1
    raise KeyError((sc, i, word, occ))
def LS(sc, i): return LN[(sc, i)]['start']
def LE(sc, i): return LN[(sc, i)]['end']
def at(s, T): return T - s.start   # shot-local time of an absolute moment

GOLD = (255, 214, 40); GREEN = (60, 190, 90); SKY = ((120, 190, 240), (210, 235, 250))
APP = (40, 170, 220)

def aisha(c, x, y, s, t=0, face="smile", arms="down", **kw):
    girl(c, x, y, s, t, face=face, arms=arms, role="aisha", **kw)
def ata(c, x, y, s, t=0, face="smile", arms="down", role="ata", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(245, 240, 230), chapan=(70, 60, 110), ornament=False,
            hair=(235, 235, 235), beard=(240, 240, 240), mustache=(240, 240, 240), hat="skullcap", pants=(60, 55, 60),
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
def agai(c, x, y, s, t=0, face="smile", arms="down", role="agai", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(150, 160, 175), ornament=False, hair=(60, 50, 40),
            mustache=(60, 45, 35), pants=(70, 70, 80), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
def teacher(c, x, y, s, t=0, face="smile", arms="down", **kw):
    prof(c, x, y, s, t, face=face, arms=arms, variant=2, role="teacher", **kw)
def seller(c, x, y, s, t=0, face="smile", arms="down", role="seller", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), scarf=((230, 60, 60), (250, 220, 90)), dress=(230, 140, 40), ornament=False,
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
def bai(c, x, y, s, t=0, face="smile", arms="down", **kw):
    suit(c, x, y, s, t, face=face, arms=arms, col=(30, 30, 38), hair=(30, 25, 25), role="bai", **kw)
def bai2(c, x, y, s, t=0, face="happy", arms="down", **kw):
    suit(c, x, y, s, t, face=face, arms=arms, col=(120, 30, 50), hair=(150, 110, 60), role="bai2", **kw)
def expert(c, x, y, s, t=0, face="surprised", arms="down", **kw):
    prof(c, x, y, s, t, face=face, arms=arms, variant=0, role="expert", **kw)
def crowd(c, x0, x1, y, n, s, t, seed=1, face="smile", arms="down", sit=False):
    rng = random.Random(seed)
    for k in range(n):
        x = lerp(x0, x1, (k + 0.5) / n) + rng.uniform(-20, 20)
        kind = rng.randrange(3)
        relative(c, x, y + rng.uniform(-6, 6), s * rng.uniform(0.92, 1.05), t + k, kind=kind, face=face, arms=arms,
                 pose="sit" if sit else "stand")

def phone_app(c, x, y, s, lines, head="АУА+", col=APP, sc=1.0):
    """a big phone with the «Ауа плюс» app; lines = [(text, size, colour)]."""
    if sc <= 0.02: return
    s *= sc; w, h = 330 * s, 600 * s
    c.rect(x - w / 2 - 16 * s, y - h / 2 - 16 * s, x + w / 2 + 16 * s, y + h / 2 + 16 * s, (30, 30, 36), 6, r=44 * s)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (250, 250, 252), 0, r=30 * s)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 110 * s, col, 0, r=30 * s)
    c.rect(x - w / 2, y - h / 2 + 60 * s, x + w / 2, y - h / 2 + 110 * s, col)
    c.ell(x - w / 2 + 60 * s, y - h / 2 + 58 * s, 26 * s, 26 * s, WHITE)
    c.text(x - w / 2 + 60 * s, y - h / 2 + 58 * s, "~", 40 * s, fill=col, path=FB)
    c.text(x + 30 * s, y - h / 2 + 58 * s, head, 44 * s, fill=WHITE, path=FB)
    yy = y - h / 2 + 170 * s
    for txt, size, colr in lines:
        for ln in c.wrap(txt, size * s, w - 40 * s):
            c.text(x, yy, ln, size * s, fill=colr, path=FB); yy += size * s * 1.2
        yy += 18 * s

def sybyzgy(c, x, y, s=1.0, ang=-0.25):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    c.poly([R(0, -13), R(560, -10), R(560, 10), R(0, 13)], (190, 140, 80), 5 * s)
    for k in (90, 470):
        c.poly([R(k, -15), R(k + 26, -15), R(k + 26, 15), R(k, 15)], (130, 70, 40), 3 * s)
    for k in range(4):
        c.ell(*R(250 + k * 52, 0), 6 * s, 6 * s, (60, 35, 20))

def torsyk(c, x, y, s=1.0, open_=False):
    """leather flask with an ornament and a wooden stopper; (x, y) = bottom centre."""
    c.poly([(x - 95 * s, y - 40 * s), (x - 105 * s, y - 170 * s), (x - 60 * s, y - 250 * s), (x - 30 * s, y - 280 * s),
            (x + 30 * s, y - 280 * s), (x + 60 * s, y - 250 * s), (x + 105 * s, y - 170 * s), (x + 95 * s, y - 40 * s),
            (x + 60 * s, y), (x - 60 * s, y)], (150, 90, 45), 6 * s)
    c.poly([(x - 60 * s, y - 120 * s), (x, y - 190 * s), (x + 60 * s, y - 120 * s), (x, y - 60 * s)], (220, 170, 70), 4 * s)
    c.ell(x, y - 125 * s, 16 * s, 16 * s, (150, 50, 40), 3 * s)
    c.rect(x - 26 * s, y - 320 * s, x + 26 * s, y - 280 * s, (120, 70, 35), 5 * s)
    if not open_:
        c.rect(x - 20 * s, y - 355 * s, x + 20 * s, y - 318 * s, (200, 160, 100), 5 * s, r=6 * s)
    c.line([(x - 90 * s, y - 200 * s), (x - 140 * s, y - 330 * s), (x + 140 * s, y - 330 * s), (x + 90 * s, y - 200 * s)], (90, 55, 30), 7 * s)

def wind(c, x, y, t, k, ang=-1.57, n=7, col=(200, 240, 210)):
    """green-white wormwood wind gusting out of the flask."""
    if k <= 0: return
    for j in range(n):
        ph = (t * 1.6 + j / n) % 1.0
        d = 80 + ph * 700 * k
        a = ang + (j - n / 2) * 0.12 + math.sin(t * 3 + j) * 0.08
        px, py = x + math.cos(a) * d, y + math.sin(a) * d
        r = 18 + ph * 40
        c.line([(px - 30, py), (px + 30 + math.sin(t * 5 + j) * 20, py - 10)], col, 6)
        c.ell(px, py, r * 0.4, r * 0.25, (150, 200, 120))

def balloon(c, x, y, r, col, t=0, string=True):
    yy = y + math.sin(t * 2 + x) * 6
    if string: c.line([(x, yy + r * 1.15), (x + 10, yy + r * 1.15 + 120)], (90, 90, 90), 3)
    c.ell(x, yy, r * 0.88, r * 1.1, col, 5)
    c.ell(x - r * 0.3, yy - r * 0.45, r * 0.16, r * 0.22, (255, 255, 255))
    c.poly([(x - 10, yy + r * 1.1), (x + 10, yy + r * 1.1), (x, yy + r * 1.1 - 12)], col, 3)

def horse_balloon(c, x, y, s=1.0, legs=4, col=(240, 120, 170)):
    """long-balloon horse; legs = how many legs are inflated."""
    c.ell(x, y, 200 * s, 70 * s, col, 6)                                   # body
    c.poly([(x + 150 * s, y - 30 * s), (x + 230 * s, y - 200 * s), (x + 280 * s, y - 180 * s), (x + 200 * s, y + 10 * s)], col, 6)
    c.ell(x + 290 * s, y - 210 * s, 80 * s, 45 * s, col, 6)                 # head
    c.ell(x + 320 * s, y - 225 * s, 10 * s, 10 * s, OUT)
    for k in range(4):
        lx = x + (-140 + k * 90) * s
        if k < legs: c.rect(lx - 22 * s, y + 40 * s, lx + 22 * s, y + 220 * s, col, 6, r=20 * s)
        else: c.line([(lx, y + 50 * s), (lx + 10, y + 120 * s)], (90, 90, 90), 4)
    c.poly([(x - 190 * s, y - 20 * s), (x - 280 * s, y + 60 * s), (x - 250 * s, y + 90 * s), (x - 180 * s, y + 20 * s)], col, 6)

def pigeon(c, x, y, s=1.0, t=0, flip=False):
    f = -1 if flip else 1
    c.ell(x, y, 46 * s, 30 * s, (150, 155, 175), 4)
    c.ell(x + f * 40 * s, y - 30 * s, 22 * s, 20 * s, (130, 135, 160), 4)
    c.ell(x + f * 48 * s, y - 34 * s, 4 * s, 4 * s, OUT)
    c.poly([(x + f * 60 * s, y - 30 * s), (x + f * 76 * s, y - 26 * s), (x + f * 60 * s, y - 22 * s)], (240, 170, 60), 2)
    c.poly([(x - f * 40 * s, y - 6 * s), (x - f * 80 * s, y + 8 * s), (x - f * 40 * s, y + 14 * s)], (120, 125, 150), 3)
    c.line([(x - 6 * s, y + 28 * s), (x - 10 * s, y + 46 * s)], (220, 120, 80), 4)
    c.line([(x + 6 * s, y + 28 * s), (x + 10 * s, y + 46 * s)], (220, 120, 80), 4)

def bottle(c, x, y, s=1.0, txt="БУРАБАЙ", col=(170, 225, 240), cork=True):
    c.rect(x - 50 * s, y - 230 * s, x + 50 * s, y, col, 5, r=18 * s)
    c.rect(x - 22 * s, y - 300 * s, x + 22 * s, y - 225 * s, col, 5, r=6 * s)
    if cork: c.rect(x - 18 * s, y - 330 * s, x + 18 * s, y - 296 * s, (200, 160, 100), 4)
    c.rect(x - 46 * s, y - 160 * s, x + 46 * s, y - 80 * s, WHITE, 3)
    c.text(x, y - 120 * s, txt, 20 * s, fill=(40, 90, 120), path=FB)

def notebook(c, x, y, s, lines, under=0.0):
    c.rect(x - 220 * s, y - 150 * s, x + 220 * s, y + 150 * s, (252, 250, 240), 6, r=8)
    for k in range(6): c.line([(x - 200 * s, y - 100 * s + k * 50 * s), (x + 200 * s, y - 100 * s + k * 50 * s)], (180, 200, 230), 3)
    c.line([(x - 150 * s, y - 150 * s), (x - 150 * s, y + 150 * s)], (230, 140, 140), 3)
    for k, (txt, col) in enumerate(lines):
        c.text(x + 30 * s, y - 75 * s + k * 62 * s, txt, 36 * s, fill=col, path=FB)
    if under > 0:
        n = len(lines) - 1; yy = y - 75 * s + n * 62 * s + 28 * s
        for j in range(2):
            u = clamp(under * 2 - j)
            if u > 0: c.line([(x - 140 * s, yy + j * 12 * s), (x - 140 * s + 360 * s * u, yy + j * 12 * s)], RED, 5)

def counter(c, x, y, v, size=120, col=WHITE, bg=(30, 120, 70), sc=1.0):
    label(c, x, y, f"{E.fmt(v)} ₸", size, fill=col, bg=bg, sc=sc)

def coin_rain(c, t, n=14, seed=3, up=False):
    rng = random.Random(seed)
    for k in range(n):
        x = rng.uniform(100, 1820); sp = rng.uniform(300, 600)
        y = ((t * sp + rng.uniform(0, 1100)) % 1300) - 100
        if up: y = 1080 - y
        c.ell(x, y, 26, 26, (250, 200, 50), 4); c.text(x, y, "₸", 30, fill=(160, 110, 20), path=FB)

def frozen(c, x, y, s):
    """a frozen person's blue tint frame + ice sparkles."""
    import world; world.FROZEN.append(x)
    for k in range(5):
        a = k * 1.3
        star_x(c, x + math.cos(a) * 150 * s, y - 500 * s + math.sin(a) * 260 * s, 18 * s, (190, 230, 255), 4, 3)


# ---------------------------------------------------------------- backgrounds
@lru_cache(None)
def bg_backstage(dark=True):
    c = _cv(); vgrad(c, 0, 1080, (50, 30, 40), (25, 15, 22))
    for k in range(10):
        x = 1100 + k * 90
        c.rect(x, 0, x + 70, 760, (150, 25, 45), 4)
    c.rect(0, 760, 1920, 1080, (70, 50, 40))
    c.rect(80, 300, 360, 640, (90, 70, 60), 6)   # boxes
    c.rect(120, 200, 320, 300, (110, 85, 70), 6)
    c.ell(1300, 0, 500, 160, (255, 240, 180)) if not dark else None
    return c.img

@lru_cache(None)
def bg_room_aisha():
    c = _cv(); use(c, bg_bedroom())
    c.rect(1400, 230, 1760, 560, (250, 250, 250), 6)
    c.text(1580, 300, "КОНЦЕРТ", 46, fill=RED, path=FB)
    c.text(1580, 380, "18:00", 60, fill=OUT, path=FB)
    c.text(1580, 470, "МЕКТЕП", 40, fill=(60, 90, 160), path=FB)
    return c.img

@lru_cache(None)
def bg_door():
    c = _cv(); vgrad(c, 0, 760, (150, 205, 245), (220, 240, 252))
    c.rect(0, 760, 1920, 1080, (150, 150, 150))
    c.rect(300, 150, 1100, 760, (235, 225, 205), 6)
    c.rect(560, 380, 840, 760, (140, 90, 50), 6, r=8)
    c.ell(800, 580, 12, 12, GOLD, 3)
    window(c, 360, 260, 520, 420, curtains=None); window(c, 880, 260, 1040, 420, curtains=None)
    c.poly([(260, 160), (700, -40), (1140, 160)], (170, 60, 50), 6)
    c.rect(1500, 560, 1530, 760, (90, 70, 50), 4)          # bus stop pole
    c.rect(1420, 480, 1610, 570, WHITE, 6, r=10); c.text(1515, 525, "АЯЛДАМА", 28, fill=(40, 90, 160), path=FB)
    return c.img

@lru_cache(None)
def bg_bus_in():
    c = _cv(); vgrad(c, 0, 1080, (225, 225, 215), (200, 200, 190))
    for k in range(5):
        x = 60 + k * 380
        c.rect(x, 140, x + 320, 420, (170, 215, 240), 8, r=24)
        c.line([(x + 20, 150), (x + 120, 410)], (220, 240, 250), 10)
    c.rect(0, 100, 1920, 118, (160, 160, 170), 4)
    for k in range(12): c.line([(80 + k * 160, 118), (80 + k * 160, 200)], (120, 120, 130), 4); c.ell(80 + k * 160, 214, 16, 16, None, 4)
    c.rect(0, 860, 1920, 1080, (90, 90, 100))
    return c.img
def bus_seat(c, x, y):
    c.rect(x - 110, y - 260, x + 110, y - 120, (60, 110, 170), 6, r=26)
    c.rect(x - 120, y - 130, x + 120, y - 60, (60, 110, 170), 6, r=20)

@lru_cache(None)
def bg_board(text=""):
    c = _cv(); use(c, bg_classroom())
    if text:
        for k, ln in enumerate(text.split('|')):
            c.text(960, 220 + k * 80, ln, 54, fill=(240, 240, 230), path=FX)
    return c.img

@lru_cache(None)
def bg_corr():
    c = _cv(); vgrad(c, 0, 760, (240, 236, 222), (226, 220, 205))
    c.rect(0, 540, 1920, 760, (110, 150, 190)); c.rect(0, 530, 1920, 546, (80, 120, 160))
    c.rect(0, 760, 1920, 1080, (205, 200, 195))
    for x in (200, 1000, 1600):
        c.rect(x, 280, x + 200, 760, (170, 130, 90), 7, r=6)
    c.rect(560, 150, 860, 290, WHITE, 6, r=8); c.text(710, 220, "ТЫНЫШ!", 46, fill=RED, path=FB)
    return c.img

@lru_cache(None)
def bg_bazaar():
    c = _cv(); vgrad(c, 0, 700, (150, 205, 245), (220, 238, 250))
    c.rect(0, 700, 1920, 1080, (205, 185, 150))
    cols = [(220, 60, 60), (60, 140, 200), (240, 170, 40), (80, 160, 90)]
    for k in range(5):
        x = 40 + k * 380
        c.rect(x + 20, 380, x + 40, 760, (120, 90, 60), 3); c.rect(x + 300, 380, x + 320, 760, (120, 90, 60), 3)
        for j in range(6):
            c.poly([(x + j * 56, 300), (x + j * 56 + 56, 300), (x + j * 56 + 56, 380), (x + j * 56, 380)], cols[(k + j) % 4] if j % 2 else WHITE, 4)
        c.rect(x, 620, x + 340, 700, (170, 120, 70), 6)
        rng = random.Random(k)
        for j in range(9):
            c.ell(x + 40 + j * 32, 600 + rng.uniform(-8, 8), 22, 22, [(240, 60, 50), (250, 190, 50), (130, 90, 50), (90, 170, 60)][k % 4], 3)
    return c.img
def sign(c, x, y, txt, ang=0, sc=1.0, col=(250, 245, 220)):
    if sc <= 0.02: return
    w = c.tw(txt, 34 * sc, FB) + 40
    c.line([(x, y), (x, y + 140 * sc)], (120, 90, 60), 10 * sc)
    c.rect(x - w / 2, y - 40 * sc, x + w / 2, y + 30 * sc, col, 5, r=6)
    c.text(x, y - 5 * sc, txt, 34 * sc, fill=OUT, path=FB)

@lru_cache(None)
def bg_vip():
    c = _cv(); vgrad(c, 0, 780, (40, 30, 60), (70, 50, 90))
    for k in range(7):
        x = 140 + k * 260
        c.rect(x, 120, x + 30, 780, (200, 170, 90), 3)
    c.rect(560, 120, 1360, 240, (20, 15, 30), 6, r=12)
    c.text(960, 180, "« О Т Т Е Г І »  V I P", 56, fill=GOLD, path=FB)
    c.rect(0, 780, 1920, 1080, (110, 30, 50))
    c.rect(300, 700, 1620, 760, (200, 170, 90), 5)
    for k in range(10):
        x = 360 + k * 128
        bottle(c, x, 690, 0.42, ["БУРАБАЙ", "АЛАТАУ", "ТЕҢІЗ", "ДАЛА", "ҚАРАҒАЙ"][k % 5],
               [(170, 225, 240), (200, 240, 200), (150, 200, 250), (240, 220, 160), (180, 230, 190)][k % 5])
    return c.img

@lru_cache(None)
def bg_vip_door():
    c = _cv(); use(c, bg_street())
    c.rect(560, 200, 1360, 760, (60, 40, 80), 6)
    c.rect(560, 200, 1360, 300, (20, 15, 30), 6); c.text(960, 250, "«ОТТЕГІ» VIP", 56, fill=GOLD, path=FB)
    c.rect(800, 380, 1120, 760, (110, 70, 130), 6, r=8)
    c.rect(740, 470, 1180, 600, WHITE, 5, r=6)
    c.text(960, 510, "Байлар", 38, fill=OUT, path=FB); c.text(960, 562, "демалып жатыр", 32, fill=OUT, path=FB)
    return c.img

@lru_cache(None)
def bg_school_out():
    c = _cv(); use(c, bg_street())
    c.rect(360, 140, 1560, 700, (235, 205, 160), 6)
    c.rect(360, 140, 1560, 230, (200, 80, 60), 6); c.text(960, 185, "№ 7 МЕКТЕП", 54, fill=WHITE, path=FB)
    for i in range(6):
        for j in range(2): c.rect(420 + i * 190, 270 + j * 150, 540 + i * 190, 380 + j * 150, (170, 210, 235), 5)
    for k in range(5):   # stairs
        c.rect(700 - k * 40, 700 + k * 30, 1220 + k * 40, 730 + k * 30, (190, 190, 195), 5)
    c.rect(870, 560, 1050, 700, (140, 90, 50), 6)
    return c.img

@lru_cache(None)
def bg_hall_show(lit=True):
    c = _cv(); vgrad(c, 0, 1080, (50, 20, 40), (25, 10, 22))
    c.rect(160, 80, 1760, 600, (90, 25, 45))
    for k in range(15):
        x = 160 + k * 107
        c.rect(x, 60, x + 60, 620, (170, 30, 50), 4)
    c.rect(120, 600, 1800, 680, (150, 100, 60), 6)
    if lit: c.ell(960, 300, 420, 260, (120, 60, 70))
    c.rect(0, 680, 1920, 1080, (35, 18, 28))
    return c.img
def audience(c, t, y=1000, rows=2, seed=2, face="smile", arms="down", clap=0.0):
    rng = random.Random(seed)
    for j in range(rows):
        for k in range(9):
            x = 110 + k * 212 + (106 if j % 2 else 0) + rng.uniform(-14, 14)
            if x > 1880: continue
            relative(c, x, y + j * 120 + 300, 0.55, t + k, kind=rng.randrange(3), face=face,
                     arms=("up" if clap and (k + j) % 2 == 0 else arms))

@lru_cache(None)
def bg_mountain(night=False):
    c = _cv(); vgrad(c, 0, 800, (110, 180, 240), (215, 238, 250))
    c.poly([(-100, 760), (380, 260), (640, 520), (960, 180), (1300, 560), (1560, 300), (2020, 760)], (110, 130, 170), 6)
    for px, py in [(380, 260), (960, 180), (1560, 300)]:
        c.poly([(px - 90, py + 110), (px, py), (px + 90, py + 110), (px + 30, py + 90), (px, py + 120), (px - 30, py + 90)], WHITE, 4)
    c.poly([(-100, 860), (500, 620), (1000, 720), (1500, 600), (2020, 860), (2020, 1080), (-100, 1080)], (110, 170, 90), 6)
    c.rect(-10, 900, 1930, 1090, (90, 150, 70))
    rng = random.Random(5)
    for _ in range(40):
        x, y = rng.uniform(0, 1920), rng.uniform(900, 1060)
        c.line([(x, y), (x - 6, y - 26)], (70, 130, 60), 4); c.line([(x, y), (x + 8, y - 22)], (70, 130, 60), 4)
    return c.img
def sheep(c, x, y, s=1.0):
    c.ell(x, y, 60 * s, 38 * s, (250, 250, 245), 4)
    c.ell(x + 56 * s, y - 14 * s, 20 * s, 18 * s, (60, 55, 55), 4)
    for k in (-30, 30): c.line([(x + k * s, y + 30 * s), (x + k * s, y + 60 * s)], OUT, 7 * s)


# ================================================================ 0. HOOK
def s0_title(c, t, s):
    use(c, bg_hall_show())
    audience(c, t, 900, 1)
    big_text(c, 960, 330, "ЕГЕР АУА", 150, pop(t, 0.1), fill=GOLD)
    big_text(c, 960, 510, "АҚЫЛЫ БОЛСА ШЕ?!", 120, pop(t, 0.5), fill=WHITE)
    aibek(c, 1550, 1060, 0.6, t, face="surprised", arms="up")
sh(0, 1, s0_title, cam=push(1.0, 1.08), trans='flash')
def s0_prices(c, t, s):
    rays(c, t, (30, 100, 170), (40, 120, 190))
    items = [("ЕСІНЕУ", "30 ₸", WF(0, 2, "Есінеу")), ("КҮЛКІ", "50 ₸", WF(0, 2, "Күлкі")), ("АЙҚАЙ", "100 ₸", WF(0, 2, "Айқай"))]
    for k, (a, b, T0) in enumerate(items):
        sc_ = pop(t, at(s, T0) - 0.05)
        label(c, 400 + k * 560, 330, a, 56, bg=(30, 30, 40), sc=sc_)
        label(c, 400 + k * 560, 450, b, 80, fill=GOLD, bg=(200, 40, 40), sc=sc_)
    if t > at(s, WF(0, 2, "балансың")):
        k = seg(t, at(s, WF(0, 2, "қатып")) - 0.3, at(s, WF(0, 2, "қатып")) + 0.2)
        aibek(c, 960, 1040, 0.62, t, face="scared" if k > 0.5 else "surprised", arms="up" if k < 0.5 else "down")
        counter(c, 960, 640, 0, 70, bg=(200, 40, 40), sc=pop(t, at(s, WF(0, 2, "нөлге"))))
        if k > 0.5:
            frozen(c, 960, 1040, 0.62)
            big_text(c, 960, 1000, "ҚАТЫП ҚАЛДЫ", 60, pop(t, at(s, WF(0, 2, "қатып"))), fill=(190, 230, 255))
sh(0, 2, s0_prices, cam=push(1.0, 1.05), trans='whip')
def s0_back(c, t, s, phone_up=False, thumb=False):
    use(c, bg_backstage())
    aibek(c, 560, 1040, 0.85, t, face="scared" if not thumb else "happy", arms="phone" if phone_up and not thumb else ("point" if thumb else "down"))
    torsyk(c, 380, 760, 0.45)
    if phone_up and not thumb:
        phone_app(c, 1350, 520, 0.9, [("Баланс", 40, (120, 120, 130)), ("3 ₸", 110, RED), ("≈ 3 минут тыныс", 34, OUT)])
def s0_three(c, t, s):
    s0_back(c, t, s, phone_up=True)
    if t > at(s, WF(0, 3, "Егер")):
        big_text(c, 1350, 950, "...үндемей тұрсаң", 44, pop(t, at(s, WF(0, 3, "Егер"))), fill=WHITE)
sh(0, 3, s0_three, cam=push(1.0, 1.1, 1100, 520), trans='dip', tdur=0.5)
def s0_sister(c, t, s):
    use(c, bg_hall_show())
    aisha(c, 960, 640, 0.6, t, face="sad", arms="phone")
    sybyzgy(c, 960 + 6, 640 - 612 * 0.6, 0.55, 0.5)
    audience(c, t, 760, 2)
    if t > at(s, WF(0, 4, "Залда")):
        label(c, 1550, 250, "ЗАЛДА 120 АДАМ", 40, bg=(30, 30, 40), sc=pop(t, at(s, WF(0, 4, "Залда"))))
    if t > at(s, WF(0, 4, "Өйткені")):
        phone_app(c, 330, 420, 0.55, [("Айша", 40, (120, 120, 130)), ("0 ₸", 110, RED)], sc=pop(t, at(s, WF(0, 4, "Өйткені"))))
sh(0, 4, s0_sister, cam=push(1.0, 1.15, 960, 400))
def s0_send(c, t, s):
    s0_back(c, t, s, phone_up=True)
    k = seg(t, 0.5, 1.5)
    if 0 < k < 1:
        coin_rain(c, t, 8)
    if t > at(s, WF(0, 5, "бас")):
        use(c, bg_backstage()); torsyk(c, 380, 760, 0.45)
        aibek(c, 560, 1040, 0.85, t, face="happy", arms="point")
        big_text(c, 1100, 400, "👍" if False else "ЖІБЕРІЛДІ", 70, pop(t, at(s, WF(0, 5, "бас"))), fill=GREEN)
sh(0, 5, s0_send, cam=push(1.0, 1.08, 800, 520))
def s0_freeze(c, t, s):
    use(c, bg_backstage())
    k = seg(t, 0.9, 1.15)
    aibek(c, 960, 1060, 1.0, t, face="happy" if k < 1 else "surprised", arms="point")
    if k >= 1:
        c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (150, 200, 255)), 0.35); c.d = ImageDraw.Draw(c.img)
        frozen(c, 960, 1060, 1.0)
        label(c, 960, 140, "0 ₸", 80, fill=WHITE, bg=(200, 40, 40), sc=pop(t, 1.0))
sh(0, 6, s0_freeze, cam=push(1.0, 1.2, 960, 420))
def s0_rewind(c, t, s):
    use(c, bg_backstage())
    c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (40, 30, 80)), 0.6); c.d = ImageDraw.Draw(c.img)
    aibek(c, 960, 1060, 1.0, t, face="surprised", arms="point")
    frozen(c, 960, 1060, 1.0)
    if t > at(s, WF(0, 7, "Бұған")):
        big_text(c, 960, 380, "ТАҢҒА ҚАЙТАЙЫҚ", 90, pop(t, at(s, WF(0, 7, "Таңға"))), fill=GOLD)
        for k in range(10):
            a = -t * 6 + k * 0.63
            c.line([(960 + math.cos(a) * 600, 540 + math.sin(a) * 400), (960 + math.cos(a) * 760, 540 + math.sin(a) * 500)], WHITE, 6)
sh(0, 7, s0_rewind, cam=push(1.0, 1.15), trans='dip', tdur=0.4)


# ================================================================ 1. MORNING
def s1_bed(c, t, s, yawn=False):
    use(c, bg_bedroom())
    window(c, 1380, 180, 1700, 520, t=t)
    bed(c, 160, 1000, 900)
    k = seg(t, 0.0, 0.8)
    if not yawn:
        aibek(c, 600, 1000, 0.78, t, face="smile", arms="up" if t > at(s, WF(1, 1, "Керілесің")) else "down", pose="sit")
    else:
        aibek(c, 600, 1000, 0.78, t, face="surprised", arms="up", pose="sit")
sh(1, 1, s1_bed, cam=push(1.0, 1.08, 800, 560), trans='dip', tdur=0.6)
def s1_ding(c, t, s):
    s1_bed(c, t, s, True)
    phone_app(c, 1450, 520, 0.85, [("ДЗЫНЬ!", 54, APP), ("Есінеу:", 40, OUT), ("−30 ₸", 80, RED), ("Күніңіз сәтті өтсін!", 30, (120, 120, 130))],
              sc=pop(t, 0.0))
sh(1, 2, s1_ding, cam=shake(push(1.0, 1.06), 3, 20), trans='flash')
def s1_tariff(c, t, s):
    c.img.paste(Image.new('RGB', c.img.size, (235, 245, 250)))
    c.d = ImageDraw.Draw(c.img)
    phone_app(c, 420, 560, 1.15, [("Тарифтер", 44, OUT)])
    rows = [("Жай тыныс", "1 ₸ / мин", "тыныстау"), ("Тәулігіне", "1 440 ₸", "Тәулігіне"), ("Терең дем", "бөлек ақы", "терең"),
            ("Күрсіну", "10 ₸", "Күрсіну"), ("Сөйлеу", "ақылы", "Сөйлеу"), ("Түшкіру", "2 + 1 тегін!", "түшкіру")]
    for k, (a, b, w) in enumerate(rows):
        sc_ = pop(t, at(s, WF(1, 3, w)) - 0.1)
        if sc_ <= 0: continue
        y = 200 + k * 130
        c.rect(860, y - 50, 1820, y + 50, WHITE, 5, r=20)
        c.text(1100, y, a, 44 * sc_, fill=OUT, path=FB)
        c.text(1580, y, b, 44 * sc_, fill=RED if k != 5 else GREEN, path=FB)
sh(1, 3, s1_tariff, cam=push(1.0, 1.05), trans='whip')
def s1_aisha(c, t, s, ask=False):
    use(c, bg_room_aisha())
    aisha(c, 1050, 1000, 0.62, t, face="think" if not ask else "sad", arms="phone", pose="sit")
    sybyzgy(c, 1050 + 6, 1000 - 462 * 0.62, 0.5, 0.5)
    for k in range(4):   # fingers moving, no sound
        u = (250 + k * 52) * 0.5
        if int(t * 6 + k) % 2: c.ell(1056 + math.cos(0.5) * u, 1000 - 462 * 0.62 + math.sin(0.5) * u - 8, 10, 10, SKIN, 3)
    aibek(c, 420, 1000, 0.8, t, face="surprised" if ask else "smile", arms="down")
    if not ask: big_text(c, 1300, 300, "...дыбыс жоқ", 50, pop(t, at(s, WF(1, 4, "Дыбыс"))), fill=(120, 120, 140))
sh(1, 4, lambda c, t, s: s1_aisha(c, t, s), cam=push(1.0, 1.1, 1000, 560), trans='dip', tdur=0.4)
sh(1, 5, lambda c, t, s: s1_aisha(c, t, s, True), cam=push(1.1, 1.18, 700, 520))
sh(1, 6, lambda c, t, s: s1_aisha(c, t, s, True), cam=push(1.12, 1.22, 1050, 480))
def s1_book(c, t, s):
    use(c, bg_room_aisha())
    notebook(c, 960, 480, 1.3, [("1 күй = 2 000 ₸", OUT), ("Менде: 300 ₸", RED), ("Жетпейді: 1 700 ₸", (60, 90, 160))][:1 + (t > at(s, WF(1, 7, "онда"))) * 2])
    label(c, 960, 120, "КОНЦЕРТ 18:00", 44, bg=(200, 40, 40), sc=pop(t, 0.2))
sh(1, 7, s1_book, cam=push(1.0, 1.08, 960, 480))
def s1_sigh(c, t, s):
    use(c, bg_room_aisha())
    aibek(c, 960, 1040, 0.9, t, face="sad", arms="down")
    big_text(c, 1450, 400, "−10 ₸", 90, pop(t, at(s, WF(1, 8, "Минус"))), fill=RED)
    big_text(c, 600, 300, "ЕХХ...", 70, pop(t, 0.1), fill=(150, 150, 170))
sh(1, 8, s1_sigh, cam=push(1.05, 1.15, 960, 450))
def s1_promise(c, t, s, write=False):
    use(c, bg_room_aisha())
    aibek(c, 600, 1040, 0.85, t, face="happy", arms="hips")
    aisha(c, 1300, 1040, 0.62, t, face="happy" if write else "surprised", arms="phone" if write else "down")
    if write:
        notebook(c, 1300, 360, 0.9, [("Айбек", OUT), ("уәде берді!", RED)], under=seg(t, at(s, WF(1, 10, "Астын")), at(s, WF(1, 10, "Астын")) + 1.2))
sh(1, 9, s1_promise, cam=push(1.0, 1.1, 800, 520))
sh(1, 10, lambda c, t, s: s1_promise(c, t, s, True), cam=push(1.05, 1.12, 1250, 450))
def s1_kitchen(c, t, s, praise=False, cry=False):
    use(c, bg_kitchen())
    table(c, 380, 1540, 780)
    mama(c, 1450, 990, 0.82, t, face="cry" if cry else ("surprised" if praise else "smile"), arms="down")
    aibek(c, 960, 990, 0.72, t, face="happy" if praise else "smile", arms="up" if praise else "down")
    ata(c, 470, 990, 0.8, t, face="smile", arms="down", role=None)
    aisha(c, 700, 990, 0.58, t, face="smile")
    baursak_pile(c, 960, 750, 7)
    for x in (620, 1250): cup(c, x, 760, 0.8)
    if cry: tears(c, 1450, 990 - 680 * 0.82, 0.82, t)
def s1_silent(c, t, s):
    s1_kitchen(c, t, s)
    if t > at(s, WF(1, 11, "«Ммм")):
        label(c, 960, 260, "«Ммм, дәмді!» = 15 ₸", 54, bg=(200, 40, 40), sc=pop(t, at(s, WF(1, 11, "«Ммм"))))
sh(1, 11, s1_silent, cam=push(1.0, 1.06), trans='whip')
sh(1, 12, lambda c, t, s: s1_kitchen(c, t, s), cam=push(1.12, 1.2, 960, 500))
def s1_praise(c, t, s):
    s1_kitchen(c, t, s, True)
    big_text(c, 960, 200, "МАМА, КЕРЕМЕТ!", 80, pop(t, 0.1), fill=GOLD)
sh(1, 13, s1_praise, cam=shake(push(1.0, 1.1, 1100, 500), 3, 18), trans='flash')
sh(1, 14, lambda c, t, s: s1_kitchen(c, t, s, True, True), cam=push(1.12, 1.25, 1400, 420))
sh(1, 15, lambda c, t, s: s1_kitchen(c, t, s, True, True), cam=push(1.2, 1.3, 1420, 400))
def s1_door(c, t, s, give=True, sniff=False):
    use(c, bg_door())
    ata(c, 560, 1010, 0.9, t, face="smile", arms="down")
    aibek(c, 1000, 1010, 0.82, t, face="think" if sniff else "surprised", arms="phone" if give else "down")
    if give: torsyk(c, 1000, 680 if not sniff else 640, 0.42)
    if sniff:
        for k in range(3):
            c.line([(990 + k * 18, 520 - ((t * 60 + k * 20) % 60)), (1010 + k * 18, 470 - ((t * 60 + k * 20) % 60))], (180, 220, 160), 6)
sh(1, 16, lambda c, t, s: s1_door(c, t, s, t > at(s, WF(1, 16, "Қолыңа"))), cam=push(1.0, 1.08, 800, 560), trans='whip')
sh(1, 17, s1_door, cam=push(1.12, 1.22, 650, 450))
sh(1, 18, lambda c, t, s: s1_door(c, t, s, True, True), cam=push(1.15, 1.28, 1000, 450))
sh(1, 19, s1_door, cam=push(1.1, 1.18, 950, 480))
sh(1, 20, s1_door, cam=push(1.12, 1.22, 600, 450))
def s1_out(c, t, s):
    use(c, bg_door())
    x = lerp(1000, 1450, seg(t, 0.5, s.dur))
    aibek(c, x, 1010, 0.82, t, face="think", arms="down", walk=t * 10)
    torsyk(c, x - 60, 760, 0.3)
    ata(c, 560, 1010, 0.9, t, face="smile", arms="wave")
sh(1, 21, s1_out, cam=push(1.0, 1.06, 1100, 540))


# ================================================================ 2. BUS
def s2_run(c, t, s):
    use(c, bg_street())
    bx = lerp(1100, 1700, seg(t, 0, s.dur))
    bus(c, bx, 860, 1.0)
    aibek(c, lerp(150, 700, seg(t, 0.3, s.dur)), 1010, 0.7, t, face="scared", arms="down", walk=t * 18)
    big_text(c, 960, 200, "−100 ₸", 90, pop(t, at(s, WF(2, 1, "Минус"))), fill=RED)
    if t > at(s, WF(2, 1, "Билеттің")):
        label(c, 960, 330, "билет: 90 ₸", 44, bg=(30, 30, 40), sc=pop(t, at(s, WF(2, 1, "Билеттің"))))
sh(2, 1, s2_run, cam=push(1.0, 1.05), trans='whip')
def s2_in(c, t, s, hic=0, turn=False, aje_=None, agai_face="surprised", laugh=False):
    use(c, bg_bus_in())
    for k, x in enumerate([260, 1660]): bus_seat(c, x, 1000)
    relative(c, 260, 1000, 0.68, t, kind=1, face="surprised" if turn else "smile", pose="sit")
    relative(c, 1660, 1000, 0.68, t, kind=2, face="surprised" if turn else "smile", pose="sit")
    aibek(c, 560, 1020, 0.72, t, face="happy" if laugh else ("surprised" if turn else "smile"), arms="down")
    agai(c, 1000, 1020, 0.78, t, face=agai_face, arms="down")
    if aje_ is not None:
        aje(c, 1330, 1020, 0.74, t, face=aje_, arms="point" if aje_ == "angry" else "down")
    if hic:
        import world; world.OVR["agai"] = hic   # the hiccups are billed on his own head tag
def s2_quiet(c, t, s):
    s2_in(c, t, s)
    if t > at(s, WF(2, 2, "Сөз")):
        big_text(c, 960, 260, "СӨЗ = АУА = АҚША", 64, pop(t, at(s, WF(2, 2, "Сөз"))), fill=GOLD)
sh(2, 2, s2_quiet, cam=push(1.0, 1.06), trans='dip', tdur=0.4)
def s2_hic(c, t, s):
    h1, h2 = at(s, WF(2, 3, "Ық", 1)), at(s, WF(2, 3, "Ық", 2))
    v = 640 - 20 * (t > h1) - 20 * (t > h2)
    s2_in(c, t, s, hic=v, turn=t > at(s, WF(2, 3, "Бүкіл")))
    for h in (h1, h2):
        if 0 < t - h < 0.8: big_text(c, 1060, 420, "ЫҚ!", 80, pop(t, h), fill=WHITE)
    if t > at(s, WF(2, 3, "Футболдың")):
        label(c, 1500, 300, "ҰПАЙ ТАБЛОСЫ", 34, bg=(30, 30, 40), sc=pop(t, at(s, WF(2, 3, "Футболдың"))))
sh(2, 3, s2_hic, cam=push(1.0, 1.1, 1000, 520))
def s2_lean(c, t, s):
    s2_in(c, t, s, hic=600, aje_="think")
sh(2, 4, s2_lean, cam=push(1.05, 1.15, 1150, 500))
def s2_shout(c, t, s):
    s2_in(c, t, s, hic=600, aje_="angry", agai_face="scared", turn=True)
    big_text(c, 960, 160, "−100 ₸", 70, pop(t, 0.2), fill=RED)
sh(2, 5, s2_shout, cam=shake(push(1.1, 1.2, 1150, 480), 8, 30), trans='flash')
sh(2, 6, lambda c, t, s: s2_in(c, t, s, hic=600, aje_="smile", agai_face="scared"), cam=push(1.12, 1.22, 1000, 450))
sh(2, 7, lambda c, t, s: s2_in(c, t, s, hic=600, aje_="surprised", agai_face="smile"), cam=push(1.1, 1.2, 1050, 450))
def s2_laugh(c, t, s):
    s2_in(c, t, s, hic=600, aje_="happy", agai_face="happy", laugh=True)
    big_text(c, 560, 300, "ХА-ХА!", 70, pop(t, 0.1), fill=WHITE)
    big_text(c, 560, 420, "−50 ₸", 70, pop(t, at(s, WF(2, 8, "Минус"))), fill=RED)
sh(2, 8, s2_laugh, cam=push(1.05, 1.15, 700, 500))


# ================================================================ 3. SCHOOL
def s3_class(c, t, s, face="smile", arms="down", board="", tface="smile", hand=False):
    use(c, bg_board(board))
    teacher(c, 960, 860, 0.62, t, face=tface, arms=arms)
    for k, x in enumerate([260, 700, 1220, 1660]):
        desk(c, x, 900, 300)
    aibek(c, 700, 1080, 0.5, t, face=face, arms="down", pose="sit", role=None)
    dauren(c, 1220, 1080, 0.5, t, face="smile", arms="up" if hand else "down", pose="sit")
    boy2(c, 260, 1080, 0.5, t, face=face, pose="sit")
    erlan(c, 1660, 1080, 0.5, t, face="cool", arms="down", pose="sit")
sh(3, 1, lambda c, t, s: s3_class(c, t, s, board="ТАРИХ"), cam=push(1.0, 1.06), trans='dip', tdur=0.5)
def s3_breath(c, t, s):
    seq = ["Сақтар", "ғұндар", "түріктер", "қарахандар", "моңғолдар"]
    shown = [w for w in seq if t > at(s, WF(3, 2, w))]
    red = seg(t, at(s, WF(3, 2, "Бесінші")), at(s, WF(3, 2, "Он")))
    blue = seg(t, at(s, WF(3, 2, "Он")), at(s, WF(3, 2, "Жиырмасыншы")))
    s3_class(c, t, s, board='|'.join([' · '.join(shown[:3]), ' · '.join(shown[3:])]), tface="surprised" if red > 0 else "smile")
    if red > 0:
        col = (int(lerp(255, 120, blue)), int(lerp(80, 120, blue)), int(lerp(80, 230, blue)))
        c.ell(960, 860 - 690 * 0.62, 70, 70, None if False else col, 0) if False else None
        label(c, 1400, 600, "ҚЫЗАРДЫ" if blue < 0.5 else "КӨГЕРДІ", 44, bg=col, sc=pop(t, at(s, WF(3, 2, "Бесінші"))))
    c.ell(960, 860 - 450 * 0.62, 120 + 30 * math.sin(t * 2), 80, None, 0) if False else None
sh(3, 2, s3_breath, cam=push(1.0, 1.15, 960, 420))
def s3_q(c, t, s):
    s3_class(c, t, s, board="САҚТАР · ҒҰНДАР · ТҮРІКТЕР|ҚАРАХАНДАР · МОҢҒОЛДАР", tface="sad", arms="down")
    sweat(c, 960, 860 - 700 * 0.62, 0.62, t)
sh(3, 3, s3_q, cam=push(1.15, 1.25, 960, 400))
sh(3, 4, lambda c, t, s: s3_class(c, t, s, board="САҚТАР · ҒҰНДАР · ТҮРІКТЕР|ҚАРАХАНДАР · МОҢҒОЛДАР", hand=t > at(s, WF(3, 4, "Дәурен"))), cam=push(1.0, 1.08))
def s3_again(c, t, s):
    s3_class(c, t, s, board="САҚТАР · ҒҰНДАР · ТҮРІКТЕР|ҚАРАХАНДАР · МОҢҒОЛДАР", hand=True, tface="scared")
sh(3, 5, s3_again, cam=push(1.15, 1.25, 1150, 560), trans='zoom')
def s3_corr(c, t, s, whisper=False, laugh=False):
    use(c, bg_corr())
    aibek(c, 700, 1020, 0.8, t, face="happy" if laugh else "surprised", arms="down")
    erlan(c, 1150, 1020, 0.86, t, face="angry" if not laugh else "sad", arms="hips" if not whisper else "down")
    if laugh:
        for k, x in enumerate([200, 380, 1550, 1740]):
            [boy2, dauren, relative, boy2][k](c, x, 1020, 0.62, t, face="happy", arms="up") if k != 2 else relative(c, x, 1020, 0.62, t, kind=1, face="happy", arms="up")
        for dx in (-48, 48): c.ell(1150 + dx * 0.86, 1020 - 640 * 0.86, 24, 14, (240, 110, 110))
    if t > at(s, WF(3, 6, "айқай", 1)) if not whisper and not laugh else False:
        label(c, 1150, 180, "АЙҚАЙ = 100 ₸", 50, bg=(200, 40, 40), sc=pop(t, at(s, WF(3, 6, "айқай", 1))))
sh(3, 6, s3_corr, cam=push(1.0, 1.08), trans='whip')
def s3_whisper(c, t, s):
    use(c, bg_corr())
    aibek(c, 820, 1020, 0.8, t, face="surprised", arms="down")
    erlan(c, 1050, 1040, 0.86, t, face="angry", arms="down")
    big_text(c, 1450, 300, "(сыбыр)", 50, pop(t, 0.1), fill=(130, 130, 150))
sh(3, 7, s3_whisper, cam=push(1.2, 1.35, 940, 420))
def s3_laugh(c, t, s):
    s3_corr(c, t, s, laugh=True)
    big_text(c, 960, 200, "ХА-ХА-ХА!", 80, pop(t, 0.2), fill=WHITE)
    if t > at(s, WF(3, 8, "Әр")):
        label(c, 960, 330, "әр күлкі −50 ₸", 46, bg=(200, 40, 40), sc=pop(t, at(s, WF(3, 8, "Әр"))))
sh(3, 8, s3_laugh, cam=shake(push(1.0, 1.06), 3, 18))


# ================================================================ 4. MONEY
def s4_noon(c, t, s):
    rays(c, t, (240, 170, 60), (250, 190, 80))
    aibek(c, 600, 1040, 0.85, t, face="think", arms="phone")
    counter(c, 1350, 360, 800, 110, sc=pop(t, 0.1))
    label(c, 1350, 520, "КЕРЕК: 1 700 ₸", 50, bg=(30, 30, 40), sc=pop(t, at(s, WF(4, 1, "Керегі"))))
    label(c, 1350, 640, "ҚАЛДЫ: 6 САҒАТ", 50, bg=(200, 40, 40), sc=pop(t, at(s, WF(4, 1, "Кешке"))))
sh(4, 1, s4_noon, cam=push(1.0, 1.06), trans='dip', tdur=0.5)
def s4_ads(c, t, s):
    use(c, bg_school_out())
    dauren(c, 1350, 1040, 0.8, t, face="happy", arms="point")
    aibek(c, 700, 1040, 0.8, t, face="smile", arms="phone")
    t0 = at(s, WF(4, 2, "Он"))
    n = int(clamp((t - t0) / max(0.3, s.dur - t0)) * 10) if t > t0 else 0
    if t > at(s, WF(4, 2, "жарнама")):
        phone_app(c, 330, 450, 0.7, [("ЖАРНАМА", 44, (200, 40, 40)), (f"{min(10, n + 1)}/10", 70, OUT), ("+20 ₸", 60, GREEN)])
sh(4, 2, s4_ads, cam=push(1.0, 1.08, 800, 520), trans='whip')
def s4_ad(c, t, s):
    c.img.paste(Image.new('RGB', c.img.size, (30, 30, 36))); c.d = ImageDraw.Draw(c.img)
    c.rect(360, 60, 1560, 1020, (250, 250, 250), 0, r=40)
    c.rect(360, 60, 1560, 160, (200, 40, 40), 0, r=40); c.text(960, 110, "ЖАРНАМА 10/10", 50, fill=WHITE, path=FB)
    suit(c, 760, 1000, 0.7, t, face="happy", arms="point", col=(220, 120, 40), role="adman")
    if t > at(s, WF(4, 3, "Біздің")):
        label(c, 1250, 500, "КУРС", 50, bg=(40, 90, 160), sc=pop(t, at(s, WF(4, 3, "Біздің"))))
        label(c, 1250, 640, "10 000 ₸", 80, fill=GOLD, bg=(200, 40, 40), sc=pop(t, at(s, WF(4, 3, "он"))))
sh(4, 3, s4_ad, cam=push(1.0, 1.1, 960, 540), trans='zoom')
def s4_almost(c, t, s):
    use(c, bg_school_out())
    aibek(c, 960, 1040, 0.9, t, face="scared", arms="phone")
    big_text(c, 960, 250, "ЕХ...", 80, pop(t, 0.3) * (1 - seg(t, 1.0, 1.3)), fill=(150, 150, 170))
    if t > 1.2: c.rect(1050, 470, 1120, 500, SKIN, 4, r=10)   # hand over the mouth
sh(4, 4, s4_almost, cam=push(1.1, 1.2, 960, 420))
def s4_bazaar(c, t, s, shout=False, rush=0.0):
    use(c, bg_bazaar())
    rng = random.Random(1)
    for k, x in enumerate([200, 560, 1300, 1700]):
        if k == 2 and shout: continue
        relative(c, x, 1040, 0.62, t + k, kind=k % 3, face="smile", arms="phone")
        c.rect(x - 70, 650, x + 70, 720, WHITE, 4); c.text(x, 685, ["АЛМА 300", "ҚАУЫН 500", "", "ПИЯЗ 150"][k], 22, fill=OUT, path=FB)
    seller(c, 1300, 1040, 0.7, t, face="angry" if shout else "smile", arms="up" if shout else "down")
    if rush:
        for k in range(6):
            x = lerp(-100 + k * 60, 1000 + k * 70, rush)
            relative(c, x, 1060, 0.5, t + k, kind=k % 3, face="happy", arms="down", walk=t * 14 + k)
def s4_silent(c, t, s):
    s4_bazaar(c, t, s)
    if t > at(s, WF(4, 5, "«Алма")):
        cross(c, 700, 250, 60, pop(t, at(s, WF(4, 5, "«Алма"))))
        label(c, 960, 250, "«АЛМА! АРЗАН!»", 50, bg=(30, 30, 40), sc=pop(t, at(s, WF(4, 5, "«Алма"))))
sh(4, 5, s4_silent, cam=push(1.0, 1.06), trans='whip')
def s4_shout(c, t, s):
    s4_bazaar(c, t, s, True)
    big_text(c, 960, 220, "КАРТОП! 100 ТЕҢГЕ!", 80, pop(t, 0.0), fill=GOLD)
sh(4, 6, s4_shout, cam=shake(push(1.1, 1.2, 1300, 460), 8, 30), trans='flash')
def s4_rush(c, t, s):
    s4_bazaar(c, t, s, True, seg(t, at(s, WF(4, 7, "Бірақ")), at(s, WF(4, 7, "Ең"))))
    if t > at(s, WF(4, 7, "Ең")):
        label(c, 960, 200, "ЕҢ ЖАҚСЫ ЖАРНАМА", 50, bg=(30, 120, 70), sc=pop(t, at(s, WF(4, 7, "Ең"))))
sh(4, 7, s4_rush, cam=push(1.0, 1.06))
def s4_job(c, t, s, n=0, dizzy=False):
    use(c, bg_bazaar())
    cols = [(230, 60, 70), (60, 140, 220), (250, 190, 40), (80, 180, 100), (180, 80, 200)]
    for k in range(n):
        balloon(c, 1150 + (k % 7) * 90 + (k // 7) * 40, 260 + (k // 7) * 110, 40, cols[k % 5], t + k)
    aibek(c, 760, 1040, 0.85, t, face="surprised" if dizzy else "smile", arms="phone")
    r = 30 + 30 * ((t * 0.7) % 1.0)
    balloon(c, 760, 1040 - 640 * 0.85, r, cols[int(t * 0.7) % 5], t, string=False)
    if dizzy:
        for k in range(5):
            a = t * 4 + k * 1.25
            star_x(c, 760 + math.cos(a) * 110, 1040 - 820 * 0.85 + math.sin(a) * 30, 16, GOLD, 5, 3)
def s4_jobinfo(c, t, s):
    s4_job(c, t, s, 3)
    rows = [("1 шар → +200 ₸", GREEN, "екі"), ("үрлеу → −150 ₸", RED, "жүз"), ("пайда: 50 ₸", GOLD, "Таза")]
    for k, (txt, col, w) in enumerate(rows):
        label(c, 1500, 560 + k * 110, txt, 46, fill=col if col != GOLD else OUT, bg=(30, 30, 40) if col != GOLD else GOLD,
              sc=pop(t, at(s, WF(4, 8, w, 0 if w != "жүз" else 1))))
sh(4, 8, s4_jobinfo, cam=push(1.0, 1.06), trans='whip')
def s4_twenty(c, t, s):
    n = int(clamp(t / max(0.5, at(s, WF(4, 9, "Плюс")))) * 20)
    s4_job(c, t, s, n, dizzy=t > at(s, WF(4, 9, "Басың")))
    big_text(c, 1500, 900, f"{n}/20", 70, 1.0, fill=WHITE)
sh(4, 9, s4_twenty, cam=push(1.0, 1.08, 1000, 520))
def s4_horse(c, t, s, legs=None, frozen_=False, pig=0, fly=0.0):
    use(c, bg_bazaar())
    aibek(c, 560, 1040, 0.8, t, face="surprised" if frozen_ else "smile", arms="down")
    dauren(c, 1150, 1040, 0.8, t, face="surprised" if frozen_ else "happy", arms="phone")
    if legs is None:
        legs = 0
        for k, w in enumerate(["Басын", "Мойнын", "Төртінші"]):
            if t > at(s, WF(4, 10, w)): legs = k + 1
        legs = min(3, legs)
    if fly <= 0:
        horse_balloon(c, 1150 + 300, 1040 - 560 * 0.8, 0.55, legs)
    else:
        horse_balloon(c, lerp(1450, 2200, fly), lerp(590, -100, fly) + math.sin(fly * 30) * 40, 0.55, 3)
    if frozen_:
        frozen(c, 1150, 1040, 0.8)
        label(c, 1150, 200, "ДӘУРЕН  0 ₸", 46, bg=(200, 40, 40))
    for k in range(pig):
        pigeon(c, 1150 + (k * 2 - 1) * 46, 1040 - 830 * 0.8 - 30, 0.8, t, flip=k == 1)
sh(4, 10, lambda c, t, s: s4_horse(c, t, s), cam=push(1.0, 1.1, 1000, 520))
def s4_beep(c, t, s):
    s4_horse(c, t, s, 3, frozen_=t > at(s, WF(4, 11, "Бииииип")))
    phone_app(c, 1600, 560, 0.55, [("Баланс", 34, (120, 120, 130)), ("0 ₸", 90, RED)])
sh(4, 11, s4_beep, cam=shake(push(1.1, 1.2, 1150, 450), 3, 20))
sh(4, 12, lambda c, t, s: s4_horse(c, t, s, 3, True), cam=push(1.0, 1.1, 1100, 520))
def s4_pigeons(c, t, s):
    n = (t > at(s, WF(4, 13, "Басына"))) + (t > at(s, WF(4, 13, "Екінші")))
    s4_horse(c, t, s, 3, True, pig=n)
    if t > at(s, WF(4, 13, "Екеуі")):
        thought(c, 1500, 250, "Ұя осы жерде!", 38, pop(t, at(s, WF(4, 13, "Екеуі"))))
sh(4, 13, s4_pigeons, cam=push(1.15, 1.28, 1150, 380))
def s4_free(c, t, s):
    t0 = at(s, WF(4, 14, "Дзынь"))
    s4_horse(c, t, s, 3, frozen_=t < t0, pig=2 if t < t0 else 0, fly=seg(t, t0 + 0.4, s.dur + 0.5))
    if t > t0: big_text(c, 1150, 200, "+100 ₸", 80, pop(t, t0), fill=GREEN)
sh(4, 14, s4_free, cam=push(1.0, 1.06))
sh(4, 15, lambda c, t, s: s4_horse(c, t, s, 3, fly=1.0), cam=push(1.12, 1.2, 1150, 450))
def s4_neighbours(c, t, s):
    s4_horse(c, t, s, 3, fly=1.0)
    for k in range(2): pigeon(c, 1150 + (k * 2 - 1) * 46, 1040 - 830 * 0.8 - 30, 0.8, t, flip=k == 1)
sh(4, 16, s4_neighbours, cam=push(1.1, 1.2, 900, 450))


# ================================================================ 5. VIP
def s5_vip(c, t, s, who_talk=None, sneeze=False, expert_=False):
    use(c, bg_vip())
    bai(c, 420, 1040, 0.8, t, face="think", arms="phone")
    bai2(c, 760, 1040, 0.78, t, face="happy" if not sneeze else "surprised", arms="down")
    aibek(c, 1250, 1040, 0.8, t, face="surprised", arms="down")
    torsyk(c, 1250 - 40, 1040 - 420 * 0.8, 0.3)
    for k in range(5): balloon(c, 1400 + k * 70, 300 + (k % 2) * 60, 36, [(230, 60, 70), (60, 140, 220), (250, 190, 40)][k % 3], t + k)
    if expert_: expert(c, 1560, 1040, 0.8, t, face="surprised", arms="point")
def s5_in(c, t, s):
    s5_vip(c, t, s)
    big_text(c, 960, 360, "АУАНЫҢ ДӘМІ", 60, pop(t, at(s, WF(5, 1, "Мұнда"))), fill=WHITE)
sh(5, 1, s5_in, cam=push(1.0, 1.06), trans='dip', tdur=0.5)
def s5_taste(c, t, s):
    s5_vip(c, t, s)
    bottle(c, 420, 1040 - 430 * 0.8, 0.5, "БУРАБАЙ")
sh(5, 2, s5_taste, cam=push(1.12, 1.2, 500, 450))
def s5_bai(c, t, s):
    s5_taste(c, t, s)
    notes = [("Бурабай", "Бурабай"), ("Жаңбыр", "Жаңбырдан"), ("Қарағай +", "Қарағайы")]
    for k, (a, w) in enumerate(notes):
        label(c, 1030, 560 + k * 80, a, 40, bg=(40, 90, 70), sc=pop(t, at(s, WF(5, 3, w))))
sh(5, 3, s5_bai, cam=push(1.12, 1.22, 520, 440))
def s5_sneeze(c, t, s):
    s5_vip(c, t, s, sneeze=True)
    k = int(t / 0.45)
    if k < 5 and (t % 0.45) < 0.3:
        big_text(c, 850, 252, f"АПЧХИ! ×{min(5, k + 1)}", 58, 1.0, fill=WHITE)
sh(5, 4, s5_sneeze, cam=shake(push(1.1, 1.18, 760, 450), 3, 22))
sh(5, 5, lambda c, t, s: s5_vip(c, t, s, expert_=True), cam=push(1.05, 1.15, 1400, 480), trans='whip')
def s5_offer(c, t, s):
    s5_vip(c, t, s, expert_=True)
    for k, w in enumerate(["Жусан", "Таң", "Қар"]):
        label(c, 1600, 260 + k * 85, ["ЖУСАН", "ТАҢ ШЫҒЫ", "ҚАР СУЫ"][k], 38, bg=(40, 90, 70), sc=pop(t, at(s, WF(5, 6, w))))
    if t > at(s, WF(5, 6, "Бес")):
        label(c, 960, 160, "5 000 ₸", 90, fill=GOLD, bg=(30, 120, 70), sc=pop(t, at(s, WF(5, 6, "Бес"))))
sh(5, 6, s5_offer, cam=push(1.1, 1.2, 1400, 450))
def s5_tempt(c, t, s):
    use(c, bg_vip())
    aibek(c, 960, 1060, 1.0, t, face="think", arms="down")
    torsyk(c, 920, 1060 - 420, 0.36)
    if t > at(s, WF(5, 7, "Бес")):
        label(c, 960, 140, "5 000 ₸ = 2 КҮЙ!", 60, fill=GOLD, bg=(30, 120, 70), sc=pop(t, at(s, WF(5, 7, "Бес"))))
    if t > at(s, WF(5, 7, "Бірақ")):
        k = pop(t, at(s, WF(5, 7, "Бірақ")))
        thought(c, 1450, 420, "Ата: «Қиналғанда ашарсың»", 34, k)
        ata(c, 1450, 760, 0.3 * max(0.01, k), t, face="smile", role=None)
sh(5, 7, s5_tempt, cam=push(1.0, 1.12, 960, 420))
def s5_no(c, t, s):
    s5_vip(c, t, s, expert_=True)
    big_text(c, 1250, 180, "САТЫЛМАЙДЫ", 70, pop(t, 0.6), fill=RED)
sh(5, 8, s5_no, cam=push(1.12, 1.2, 1300, 450))
def s5_count(c, t, s):
    rays(c, t, (30, 120, 70), (40, 140, 85))
    rows = [("Шарлар", "+1 000", GREEN, "Есептеп"), ("Дәуренге", "−100", RED, "Дәуренге"), ("Тыныс", "−200", RED, "түстен"), ("БАРЛЫҒЫ", "1 700 ₸", GOLD, "Балансыңда")]
    for k, (a, b, col, w) in enumerate(rows):
        sc_ = pop(t, at(s, WF(5, 9, w)))
        if sc_ <= 0: continue
        y = 260 + k * 140
        c.rect(520, y - 55, 1400, y + 55, WHITE if k < 3 else (30, 30, 40), 5, r=24)
        c.text(780, y, a, 46 * sc_, fill=OUT if k < 3 else WHITE, path=FB)
        c.text(1200, y, b, 54 * sc_, fill=col, path=FB)
    if t > at(s, WF(5, 9, "Балансыңда")): tick(c, 1550, 680, 60, pop(t, at(s, WF(5, 9, "Балансыңда")) + 0.3))
sh(5, 9, s5_count, cam=push(1.0, 1.05), trans='whip')
def s5_street(c, t, s, sms=False):
    use(c, bg_street())
    x = lerp(500, 900, seg(t, 0, s.dur)) if not sms else 900
    aibek(c, x, 1010, 0.82, t, face="happy" if not sms else "surprised", arms="down" if not sms else "phone", walk=None if sms else t * 10)
    torsyk(c, x - 60, 760, 0.3)
    label(c, 1500, 250, "16:59", 80, bg=(30, 30, 40), sc=pop(t, 0.2 if not sms else 0))
    if sms:
        phone_app(c, 1450, 600, 0.75, [("ДЗЫНЬ!", 46, APP), ("17:00-ден", 36, OUT), ("АУА ×2", 80, RED), ("Рахмет!", 30, (120, 120, 130))])
sh(5, 10, s5_street, cam=push(1.0, 1.06))
sh(5, 11, lambda c, t, s: s5_street(c, t, s, True), cam=shake(push(1.05, 1.12, 1150, 520), 3, 20), trans='flash')
def s5_double(c, t, s):
    rays(c, t, (170, 40, 40), (190, 55, 55))
    aibek(c, 520, 1050, 0.85, t, face="scared", arms="up")
    label(c, 1300, 380, "2 000 ₸", 80, bg=(30, 30, 40), sc=pop(t, at(s, WF(5, 12, "Айшаның"))))
    cross(c, 1300, 380, 140, pop(t, at(s, WF(5, 12, "емес"))))
    label(c, 1300, 620, "4 000 ₸", 120, fill=GOLD, bg=(200, 40, 40), sc=pop(t, at(s, WF(5, 12, "Төрт"))))
sh(5, 12, s5_double, cam=shake(push(1.0, 1.1), 3, 16))


# ================================================================ 6. TEMPTATION
def s6_door(c, t, s):
    use(c, bg_vip_door())
    run = t < at(s, WF(6, 1, "Бірақ"))
    x = lerp(200, 700, seg(t, 0, at(s, WF(6, 1, "Бірақ")))) if run else 700
    aibek(c, x, 1010, 0.82, t, face="scared" if run else "sad", arms="down", walk=t * 18 if run else None)
    torsyk(c, x - 60, 760, 0.3)
    big_text(c, 400, 200, "−200 ₸", 80, pop(t, at(s, WF(6, 1, "Минус"))), fill=RED)
sh(6, 1, s6_door, cam=push(1.0, 1.08, 900, 520), trans='whip')
def s6_loan(c, t, s, near=0.0, away=False):
    c.img.paste(Image.new('RGB', c.img.size, (40, 20, 30))); c.d = ImageDraw.Draw(c.img)
    if not away:
        phone_app(c, 960, 470, 1.35, [("НЕСИЕ!", 50, RED), ("қазір", 30, (120, 120, 130)), ("+2 000 ₸", 50, GREEN), ("кейін", 30, (120, 120, 130)), ("−20 000 ₸", 50, RED)], head="АУА+")
        c.rect(820, 760, 1100, 840, (60, 190, 90), 6, r=30); c.text(960, 800, "АЛУ", 48, fill=WHITE, path=FB)
        fy = lerp(1150, 860, near)
        c.ell(960, fy + 60, 60, 80, SKIN, 6)
        c.rect(930, fy + 100, 990, fy + 400, SKIN, 6)
        if near > 0: label(c, 1500, 900, ["", "1 см", "0,5 см"][min(2, int(near * 3))] or "...", 46, bg=(30, 30, 40))
    else:
        use(c, bg_street())
        aibek(c, 960, 1040, 0.9, t, face="smile", arms="down")
        big_text(c, 960, 250, "ЖОҚ.", 90, pop(t, 0.2), fill=WHITE)
sh(6, 2, lambda c, t, s: s6_loan(c, t, s), cam=push(1.0, 1.08), trans='flash')
def s6_finger(c, t, s):
    k = seg(t, 0, at(s, WF(6, 3, "Телефонды")))
    s6_loan(c, t, s, near=k, away=t > at(s, WF(6, 3, "Телефонды")))
sh(6, 3, s6_finger, cam=push(1.0, 1.15, 960, 700))
def s6_walk(c, t, s):
    use(c, bg_street())
    aibek(c, lerp(300, 1600, seg(t, 0, s.dur)), 1010, 0.8, t, face="think", arms="down", walk=t * 5)
    if t > at(s, WF(6, 4, "Адам")):
        label(c, 960, 220, "ЖҮГІРУ = 200 ₸", 46, bg=(200, 40, 40), sc=pop(t, at(s, WF(6, 4, "Адам"))))
sh(6, 4, s6_walk, cam=push(1.0, 1.05), trans='whip')
def s6_stairs(c, t, s, carry=False, face="smile"):
    use(c, bg_school_out())
    if not carry:
        aje(c, 1150, 1010, 0.8, t, face="sad", arms="bags")
        aibek(c, lerp(400, 750, seg(t, 0, 2)), 1010, 0.8, t, face="surprised" if t > at(s, WF(6, 5, "Танисың")) else "smile", arms="down")
    else:
        aje(c, 1300, 1010, 0.8, t, face=face, arms="down")
        aibek(c, 900, 1010, 0.8, t, face="happy", arms="bags")
    def bagbox(x, y): c.rect(x - 50, y - 80, x + 50, y + 20, (90, 60, 120), 5, r=10)
    if carry:
        bagbox(900 - 150 * 0.8, 1010 - 400 * 0.8); bagbox(900 + 150 * 0.8, 1010 - 400 * 0.8)
    else:
        bagbox(1150 - 150 * 0.8, 1010 - 400 * 0.8); bagbox(1150 + 150 * 0.8, 1010 - 400 * 0.8)
def s6_meet(c, t, s):
    carry = t > at(s, WF(6, 5, "Екі", 1))
    s6_stairs(c, t, s, carry)
    if carry: big_text(c, 900, 200, "−40 ₸", 70, pop(t, at(s, WF(6, 5, "Минус"))), fill=RED)
sh(6, 5, s6_meet, cam=push(1.0, 1.08, 1000, 520))
sh(6, 6, lambda c, t, s: s6_stairs(c, t, s, True, "happy"), cam=push(1.12, 1.22, 1200, 450))
sh(6, 7, lambda c, t, s: s6_stairs(c, t, s, True, "happy"), cam=push(1.12, 1.22, 950, 450))


# ================================================================ 7. CONCERT
def s7_back(c, t, s, a_face="sad", a_arms="down", b_face="sad", b_arms="down", show=False, send=False):
    use(c, bg_backstage())
    aibek(c, 620, 1040, 0.85, t, face=b_face, arms=b_arms)
    torsyk(c, 620 - 60, 1040 - 420 * 0.85, 0.32)
    aisha(c, 1250, 1040, 0.7, t, face=a_face, arms=a_arms)
    sybyzgy(c, 1250 + 110 * 0.7, 1040 - 300 * 0.7, 0.45, -1.35)
    if show:
        phone_app(c, 920, 430, 0.6, [("Айбек", 30, (120, 120, 130)), ("1 460 ₸", 60, OUT), ("Айша", 30, (120, 120, 130)), ("300 ₸", 60, OUT),
                                     ("= 1 760 ₸", 50, RED)])
        label(c, 1550, 230, "ҚАЖЕТ: 4 000 ₸", 40, bg=(200, 40, 40))
sh(7, 1, lambda c, t, s: s7_back(c, t, s), cam=push(1.0, 1.06), trans='dip', tdur=0.5)
sh(7, 2, lambda c, t, s: s7_back(c, t, s, "surprised"), cam=push(1.12, 1.22, 1250, 480))
sh(7, 3, lambda c, t, s: s7_back(c, t, s, "sad", b_arms="phone", show=True), cam=push(1.0, 1.08, 960, 480))
sh(7, 4, lambda c, t, s: s7_back(c, t, s, "smile"), cam=push(1.12, 1.22, 1250, 450))
def s7_stage(c, t, s, play=0.0, aisha_face="think", stop=False, crowd_face="smile", lift=True, mtn=0.0):
    use(c, bg_hall_show())
    if mtn > 0:   # the mountain appears out of the sound
        im = bg_mountain().resize(c.img.size)
        mask = Image.new('L', c.img.size, 0); md = ImageDraw.Draw(mask)
        md.ellipse([int(c.img.size[0] * 0.2), int(c.img.size[1] * 0.05), int(c.img.size[0] * 0.8), int(c.img.size[1] * 0.6)], fill=int(255 * mtn))
        mask = mask.filter(ImageFilter.GaussianBlur(40 * Q.SS))
        c.img.paste(im, (0, 0), mask); c.d = ImageDraw.Draw(c.img)
    aisha(c, 960, 620, 0.62, t, face=aisha_face, arms="phone" if lift else "down")
    if lift: sybyzgy(c, 960 + 6, 620 - 612 * 0.62, 0.42, 0.5)
    if play > 0:
        for k in range(4):
            ph = (t * 0.8 + k / 4) % 1
            nx, ny, r = 1180 + ph * 300, 300 - ph * 120 + math.sin(t * 3 + k) * 20, 12 + 8 * ph
            c.line([(nx + r, ny), (nx + r, ny - 4 * r)], (255, 240, 200), 5); c.ell(nx, ny, r * 1.1, r * 0.8, (255, 240, 200), 3)
    audience(c, t, 760, 2, face=crowd_face)
sh(7, 5, lambda c, t, s: s7_stage(c, t, s), cam=push(1.0, 1.1, 960, 420), trans='whip')
def s7_send(c, t, s):
    use(c, bg_backstage())
    aibek(c, 900, 1060, 1.0, t, face="sad", arms="phone")
    phone_app(c, 1450, 540, 0.8, [("Жіберу → Айша", 36, OUT), ("1 457 ₸", 70, GREEN), ("Қалды: 3 ₸", 40, RED)], sc=pop(t, 0.2))
sh(7, 6, s7_send, cam=push(1.0, 1.08, 1100, 520))
def s7_thumb(c, t, s):
    use(c, bg_backstage())
    aibek(c, 900, 1060, 1.0, t, face="happy", arms="point")
sh(7, 7, s7_thumb, cam=push(1.1, 1.2, 960, 420))
sh(7, 8, lambda c, t, s: s7_stage(c, t, s, play=1.0 if t > s.dur - 6.2 else 0, aisha_face="think"), cam=push(1.0, 1.12, 960, 380), trans='dip', tdur=0.4)
def s7_mtn(c, t, s):
    s7_stage(c, t, s, 1.0, "smile", mtn=seg(t, at(s, WF(7, 9, "Сыбызғыдан")) - 0.5, at(s, WF(7, 9, "Сыбызғыдан")) + 1.0))
    if t > at(s, WF(7, 9, "Қой")):
        for k in range(4): sheep(c, 640 + k * 110, 470 + (k % 2) * 20, 0.6)
        ata(c, 1250, 520, 0.2, t, face="happy", arms="wave", role=None)
sh(7, 9, s7_mtn, cam=push(1.0, 1.1, 960, 360))
def s7_drop(c, t, s):
    stop = t > at(s, WF(7, 10, "Дыбыс"))
    s7_stage(c, t, s, 0.0 if stop else 1.0, "scared" if stop else "smile", mtn=0.0 if stop else 1.0)
    if not stop:
        for k in range(4): sheep(c, 640 + k * 110, 470 + (k % 2) * 20, 0.6)
    vals = [("Мың", 1000, 0), ("Бес", 500, 0), ("Жүз", 100, 1), ("Он", 10, 0)]
    v = 1760
    for w, x, o in vals:
        if t > at(s, WF(7, 10, w, o)): v = x
    if stop: v = 0
    counter(c, 1520, 220, v, 70, bg=(200, 40, 40) if v <= 100 else (30, 120, 70))
sh(7, 10, s7_drop, cam=push(1.0, 1.12, 960, 380))
def s7_run(c, t, s, thumb=True, cork=0.0, wind_=0.0, hug=False):
    use(c, bg_backstage())
    aibek(c, 760, 1060, 0.95, t, face="surprised" if not hug else "happy", arms="point" if thumb else "down")
    if not hug: frozen(c, 760, 1060, 0.95)
    tx, ty = 760 - 70, 1060 - 420 * 0.95
    torsyk(c, tx, ty, 0.35, open_=cork >= 1)
    if cork >= 1:
        wind(c, tx, ty - 120, t, wind_)
    aisha(c, 1150 if not hug else 930, 1060, 0.68, t, face="scared" if not hug else "happy", arms="point" if not hug else "up")
def s7_tug(c, t, s): s7_run(c, t, s)
sh(7, 11, s7_tug, cam=push(1.0, 1.08, 900, 520), trans='whip')
sh(7, 12, s7_tug, cam=push(1.12, 1.22, 1100, 450))
def s7_cork(c, t, s):
    b = at(s, WF(7, 13, "Бұлп"))
    s7_run(c, t, s, cork=1 if t > b else 0, wind_=seg(t, b, b + 0.8))
    if 0 < t - b < 1.2: big_text(c, 600, 300, "БҰЛП!", 90, pop(t, b), fill=WHITE)
    if t > at(s, WF(7, 13, "Телефондар")):
        for k in range(5):
            x = 200 + k * 380
            if t > at(s, WF(7, 13, "Телефондар")) + k * 0.3:
                phone_app(c, x, 220, 0.25, [("АУА", 50, GREEN)])
sh(7, 13, s7_cork, cam=push(1.0, 1.12, 760, 500))
def s7_free(c, t, s):
    rays(c, t, (40, 150, 90), (60, 170, 110))
    rows = [("БЕЛГІСІЗ АУА", "Белгісіз"), ("Көзі: ТАУ", "Көзі"), ("Тарифі: ТАБЫЛМАДЫ", "Тарифі"), ("Бағасы: 0 ₸", "Бағасы")]
    phone_app(c, 960, 540, 1.4, [(a, 44, OUT if k < 3 else GREEN) for k, (a, w) in enumerate(rows) if t > at(s, WF(7, 14, w))] or [("...", 40, OUT)])
sh(7, 14, s7_free, cam=push(1.0, 1.06), trans='flash')
def s7_lady(c, t, s):
    s7_run(c, t, s, cork=1, wind_=1.0, hug=True)
    big_text(c, 960, 200, "...ЛАДЫ!", 100, pop(t, 0.0), fill=GOLD)
sh(7, 15, s7_lady, cam=shake(push(1.0, 1.08), 4, 18))
sh(7, 16, lambda c, t, s: s7_run(c, t, s, cork=1, wind_=1.0, hug=True), cam=push(1.1, 1.18, 850, 450))
sh(7, 17, lambda c, t, s: s7_back(c, t, s, "sad", "down", "surprised"), cam=push(1.12, 1.2, 700, 450))
sh(7, 18, lambda c, t, s: s7_back(c, t, s, "sad", "down", "sad"), cam=push(1.12, 1.22, 1250, 450))
def s7_stand(c, t, s):
    use(c, bg_hall_show())
    audience(c, t, 760, 2, face="surprised")
    k = seg(t, at(s, WF(7, 19, "Сол")), at(s, WF(7, 19, "Сол")) + 0.8)
    aje(c, 1300, lerp(1300, 1080, k), 0.75, t, face="think", arms="down")
    if t > at(s, WF(7, 19, "Автобуста")):
        agai(c, 400, 1080, 0.7, t, face="scared", arms="up")
        label(c, 400, 260, "құлақты бас!", 36, bg=(30, 30, 40), sc=pop(t, at(s, WF(7, 19, "Автобуста"))))
sh(7, 19, s7_stand, cam=push(1.0, 1.08, 1100, 600), trans='whip')
def s7_tarta(c, t, s):
    use(c, bg_hall_show())
    audience(c, t, 760, 2, face="surprised")
    aje(c, 1300, 1080, 0.75, t, face="angry", arms="up")
    big_text(c, 960, 250, "ТАРТА БЕР, БАЛАМ!", 90, pop(t, 0.0), fill=GOLD)
sh(7, 20, s7_tarta, cam=shake(push(1.1, 1.2, 1250, 520), 8, 30), trans='flash')
def s7_donate(c, t, s):
    rays(c, t, (30, 120, 70), (40, 140, 85))
    who = [("ӘЖЕ", 200, "Дзынь", 0, aje), ("АҒАЙ", 50, "Дзынь", 1, agai), ("МҰҒАЛІМ", 100, "Дзынь", 2, teacher), ("ДӘУРЕН", 20, "Дзынь", 3, dauren)]
    for k, (nm, v, w, o, fn) in enumerate(who):
        T0 = at(s, WF(7, 21, w, o))
        if t < T0: continue
        x = 330 + k * 420
        fn(c, x, 1000, 0.55, t, face="happy", arms="up", role=None) if fn not in (teacher,) else teacher(c, x, 1000, 0.55, t, face="happy", arms="up")
        label(c, x, 330, f"+{v} ₸", 60, fill=WHITE, bg=(30, 120, 70), sc=pop(t, T0))
        label(c, x, 230, nm, 34, bg=(30, 30, 40), sc=pop(t, T0))
    if t > at(s, WF(7, 21, "Дзынь-дзынь-дзынь")):
        coin_rain(c, t, 24, up=False)
        big_text(c, 960, 120, "ДЗЫНЬ-ДЗЫНЬ-ДЗЫНЬ!", 70, pop(t, at(s, WF(7, 21, "Дзынь-дзынь-дзынь"))), fill=GOLD)
sh(7, 21, s7_donate, cam=push(1.0, 1.05), trans='whip')
sh(7, 22, lambda c, t, s: s7_stage(c, t, s, 1.0 if t > s.dur - 7.2 else 0.0, "happy", mtn=seg(t, s.dur - 6.5, s.dur - 4.5)), cam=push(1.0, 1.12, 960, 380), trans='dip', tdur=0.4)
def s7_clap(c, t, s):
    use(c, bg_hall_show())
    aisha(c, 960, 620, 0.62, t, face="happy", arms="up")
    audience(c, t, 760, 2, face="happy", clap=1.0)
    if t > at(s, WF(7, 23, "Шапалақ", 1)):
        label(c, 960, 160, "ШАПАЛАҚ = 0 ₸", 60, fill=WHITE, bg=(30, 120, 70), sc=pop(t, at(s, WF(7, 23, "Шапалақ", 1))))
sh(7, 23, s7_clap, cam=shake(push(1.0, 1.06), 2, 12))
def s7_ata(c, t, s, give=False):
    use(c, bg_hall_show())
    audience(c, t, 760, 1, face="happy")
    ata(c, 650, 1060, 0.85, t, face="cry" if not give else "happy", arms="down", pose="stand")
    if not give: tears(c, 650, 1060 - 690 * 0.85, 0.85, t)
    aibek(c, 1150, 1060, 0.8, t, face="happy", arms="phone")
    torsyk(c, 1150 if not give else 820, 1060 - 420 * 0.8, 0.32, open_=True)
sh(7, 24, s7_ata, cam=push(1.0, 1.1, 900, 520), trans='whip')
sh(7, 25, lambda c, t, s: s7_ata(c, t, s, True), cam=push(1.12, 1.22, 1100, 450))
sh(7, 26, lambda c, t, s: s7_ata(c, t, s, True), cam=push(1.12, 1.22, 700, 450))


# ================================================================ 8. MOUNTAIN + CTA
def s8_mtn(c, t, s):
    use(c, bg_mountain())
    clouds(c, t, 150, 4)
    aibek(c, 960, 1020, 0.8, t, face="happy", arms="up" if t > at(s, WF(8, 1, "айқайлайсың")) else "down")
    aisha(c, 1300, 1020, 0.6, t, face="happy", arms="up" if t > at(s, WF(8, 1, "күлесің")) else "down")
    ata(c, 580, 1020, 0.82, t, face="happy", arms="down", role=None)
    if t < at(s, WF(8, 1, "Сен")):
        phone_app(c, 1600, 450, 0.5, [("Байланыс", 30, (120, 120, 130)), ("ЖОҚ", 70, RED)], sc=1 - seg(t, at(s, WF(8, 1, "өшіп")), at(s, WF(8, 1, "өшіп")) + 0.3))
    if t > at(s, WF(8, 1, "Бәрі")):
        label(c, 960, 160, "= 200 ₸ ... бірақ мұнда ТЕГІН", 46, bg=(30, 120, 70), sc=pop(t, at(s, WF(8, 1, "Бәрі"))))
sh(8, 1, s8_mtn, cam=push(1.0, 1.1, 960, 500), trans='dip', tdur=0.6)
def s8_fact(c, t, s):
    use(c, bg_mountain())
    c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (20, 40, 60)), 0.5); c.d = ImageDraw.Draw(c.img)
    big_text(c, 960, 380, "КҮНІНЕ ≈ 20 000 ДЕМ", 90, pop(t, at(s, WF(8, 2, "жиырма"))), fill=GOLD)
    big_text(c, 960, 560, "ЧЕК: 0", 80, pop(t, at(s, WF(8, 2, "чек"))), fill=WHITE)
sh(8, 2, s8_fact, cam=push(1.0, 1.06))
def s8_sun(c, t, s):
    use(c, bg_mountain())
    c.ell(1500, 200, 100, 100, (255, 220, 80), 6)
    aibek(c, 700, 1020, 0.85, t, face="surprised", arms="phone")
    phone_app(c, 1150, 520, 0.75, [("ДЗЫНЬ!", 46, APP), ("Жаңа қызмет:", 34, OUT), ("КҮН СӘУЛЕСІ+", 46, (230, 150, 20)), ("7 күн тегін", 34, GREEN)], sc=pop(t, 0.1))
sh(8, 3, s8_sun, cam=push(1.0, 1.08, 900, 520), trans='flash')

# CTA + 3 s end: Aibek on the left points at a red «АРНАҒА ЖАЗЫЛ!» sign
def s8_cta(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175))
    end = t > s.dur - 3.0
    aibek(c, 430 if end else 520, 1040, 0.95, t, face="happy", arms="point" if end else "phone")
    if end:   # the last 3 s: a red «subscribe» sign that Aibek points at
        k = pop(t, s.dur - 3.0 + 0.1, 0.3); pul = 1 + 0.04 * math.sin(t * 8)
        if k > 0.02:
            w, h = 760 * k * pul, 150 * k * pul; cx, cy = 1330, 225
            c.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, (225, 30, 40), 8, r=h / 2)
            c.text(cx, cy, "АРНАҒА ЖАЗЫЛ!", 70 * k * pul, fill=WHITE, path=FB)
            for j in range(3):   # small motion lines from the finger to the sign
                u = ((t * 1.5 + j / 3) % 1.0)
                x0 = lerp(800, 900, u); c.line([(x0, 445 - (x0 - 752) * 0.383), (x0 + 40, 445 - (x0 + 40 - 752) * 0.383)], WHITE, 6)
    if not end:
        k = pop(t, 0.6, 0.3)
        if k:
            c.rect(1000, 330, 1840, 760, WHITE, 8, r=30)
            c.text(1420, 400, "Балансыңда 1 000 ₸", 46 * max(0.01, k), fill=OUT, path=FB)
            for j, (a, w) in enumerate([("😂 күлкі?" if False else "КҮЛКІ?", "күлкіге"), ("ӘН?", "әнге"), ("АЙҚАЙ?", "айқайға")]):
                label(c, 1180 + j * 240, 520, a, 40, bg=[(60, 140, 200), (200, 80, 140), (220, 120, 40)][j], sc=pop(t, at(s, WF(8, 4, w))))
            c.text(1420, 680, "комментке жаз!", 40 * max(0.01, k), fill=(90, 90, 100))
_a, _b = bounds(8, 4)
SH.append(Shot(_a, E.TL["total"] + 3.5, s8_cta, cam=push(1.0, 1.04), trans='dip', tdur=0.5))
SH.sort(key=lambda x: x.start)


# ================================================================ overlays: clock + live air balance
E.TIMERS[:] = [(SC[1]['start'] + 0.3, SC[1]['start'] + 3.3, "07:30"), (SC[2]['start'], SC[2]['start'] + 3.0, "08:10"),
               (SC[3]['start'], SC[3]['start'] + 3.0, "10:00"), (SC[4]['start'], SC[4]['start'] + 3.0, "12:00"),
               (LS(5, 10), LS(5, 10) + 3.0, "16:59"), (LS(5, 11), LS(5, 11) + 2.5, "17:00"),
               (SC[6]['start'], SC[6]['start'] + 3.0, "17:10"), (SC[7]['start'], SC[7]['start'] + 3.0, "18:00"),
               (SC[8]['start'], SC[8]['start'] + 3.0, "ЕРТЕҢІНЕ")]
# Aibek's balance through the day
A_PTS = [(0.0, 3), (SC[1]['start'], 1100), (WF(1, 2, "Дзынь"), 1070), (WF(1, 8, "Минус"), 1060), (LS(1, 13), 1045),
         (WF(2, 1, "Минус"), 945), (WF(2, 8, "Минус"), 895), (WF(3, 8, "минус"), 845), (LS(4, 1), 800)]
_a0 = WF(4, 2, "Он"); _a1 = LS(4, 3)
A_PTS += [(_a0 + (_a1 - _a0) * k / 10, 800 + 20 * (k + 1)) for k in range(10)]
A_PTS += [(WF(4, 9, "Плюс"), 2000), (WF(4, 14, "Дзынь"), 1900), (WF(5, 9, "екі"), 1700),
          (WF(6, 1, "Минус"), 1500), (WF(6, 5, "Минус"), 1460), (WF(7, 6, "бәрін"), 3)]
E.HUDS[:] = [dict(name="АЙБЕК", role="aibek", pts=A_PTS, on=[(LS(0, 3), SC[1]['start'] - 0.4), (SC[1]['start'] + 0.3, LS(4, 3) - 0.05),
                                                 (LS(4, 4), LS(6, 2) - 0.05), (LS(6, 4), LS(7, 9) - 0.2), (LS(7, 11), SC[8]['start'] - 0.3)]),
             dict(name="АЙША", role="aisha", fill=(150, 60, 140),
                  pts=[(0, 300), (WF(7, 6, "бәрін"), 1760), (WF(7, 10, "Мың"), 1000), (WF(7, 10, "Бес"), 500), (WF(7, 10, "Жүз", 1), 100),
                       (WF(7, 10, "Он"), 10), (WF(7, 10, "Дыбыс"), 0), (WF(7, 21, "Дзынь", 0), 200), (WF(7, 21, "Дзынь", 1), 250),
                       (WF(7, 21, "Дзынь", 2), 350), (WF(7, 21, "Дзынь", 3), 370), (WF(7, 21, "Дзынь-дзынь-дзынь"), 4370)],
                  on=[(LS(1, 7), LE(1, 7)), (LS(7, 3), LS(7, 9) - 0.2), (LS(7, 11), LS(7, 14) - 0.05), (LS(7, 16), SC[8]['start'] - 0.3)])]
