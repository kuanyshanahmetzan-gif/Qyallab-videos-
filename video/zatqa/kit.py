"""Drawing helpers, props and backgrounds shared from video/aua, for «Егер сен байдың баласы болсаң ше?»."""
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
NL = {sc: max(i for (s_, i) in LN if s_ == sc) for sc in range(1, 16)}
def bounds(sc, i):
    a = SC[sc]['start'] if i == 1 else (LN[(sc, i - 1)]['end'] + LN[(sc, i)]['start']) / 2
    if i < NL[sc]:
        b = (LN[(sc, i)]['end'] + LN[(sc, i + 1)]['start']) / 2
    elif sc < 15:
        b = SC[sc + 1]['start']
    else:
        b = E.TL['total'] + .3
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
        for j in range(8):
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
        for k in range(8):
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


