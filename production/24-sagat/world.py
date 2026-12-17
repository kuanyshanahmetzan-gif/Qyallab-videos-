"""ҚиялLab «24 сағат»: 16:9 world kit, characters, props and HUD on top of qlab.py."""
import math, random
import qlab
qlab.W, qlab.H = 1920, 1080
qlab.SS = 1.5
from qlab import *  # noqa
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
SSv = qlab.SS

def rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def dark(c, k=0.75): return tuple(int(v * k) for v in c)

# ------------------------------------------------------------------ canvas helpers
def new_canvas(bg=(0, 0, 0)):
    return Canvas(bg, size=(W, H))

def gradient(c, top, bot, y0=0, y1=H):
    d = c.d
    n = int((y1 - y0) * SSv)
    for i in range(n):
        col = mix(top, bot, i / max(1, n - 1))
        d.line([(0, y0 * SSv + i), (W * SSv, y0 * SSv + i)], fill=col)

def glow(c, cx, cy, r, col, alpha=120):
    """soft radial glow (additive-ish) at (cx,cy)."""
    R = int(r * SSv)
    g = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for i in range(12, 0, -1):
        k = i / 12
        gd.ellipse([R - R * k, R - R * k, R + R * k, R + R * k], fill=col + (int(alpha * (1 - k) ** 1.2 * 0.9) + 4,))
    c.img.paste(g, (int(cx * SSv) - R, int(cy * SSv) - R), g)
    c.d = ImageDraw.Draw(c.img)

def star(c, cx, cy, r, col=(255, 230, 90), rot=0.0):
    pts = []
    for i in range(8):
        a = rot + i * math.pi / 4
        rr = r if i % 2 == 0 else r * 0.32
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    c.poly(pts, col)

# ------------------------------------------------------------------ sky & far layers
SKY = {
    'day': (rgb('7cc8f2'), rgb('d8f0ff')),
    'gray': (rgb('8e9aa8'), rgb('c9d0d8')),
    'sunset': (rgb('ff8a5c'), rgb('ffd27a')),
    'dusk': (rgb('3b3f7a'), rgb('d77a7a')),
    'night': (rgb('0c1230'), rgb('2a2f63')),
    'morning': (rgb('9fd6f5'), rgb('fff1cf')),
}

def sky(c, kind='day', y1=H):
    gradient(c, *SKY[kind], 0, y1)
    if kind == 'night':
        rnd = random.Random(7)
        for _ in range(90):
            x, y = rnd.uniform(0, W), rnd.uniform(0, y1 * 0.7)
            r = rnd.uniform(1, 2.6)
            c.ell(x, y, r, r, (255, 255, 230))
        c.ell(1600, 140, 52, 52, (250, 245, 210))
        c.ell(1625, 125, 46, 46, SKY['night'][0])

def sun(c, x, y, r=70, col=(255, 230, 120)):
    glow(c, x, y, r * 3, (255, 220, 120), 110)
    c.ell(x, y, r, r, col)

def cloud(c, x, y, s=1.0, col=(255, 255, 255)):
    for dx, dy, r in [(-60, 10, 42), (-10, -18, 58), (50, 0, 46), (95, 18, 32), (-100, 22, 28)]:
        c.ell(x + dx * s, y + dy * s, r * s, r * s, col)
    c.rect(x - 120 * s, y + 10 * s, x + 125 * s, y + 50 * s, col, r=20 * s)

def clouds(c, t, y=150, n=5, speed=12, seed=1, col=(255, 255, 255), s=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(0, W + 400)
        x = (x0 + t * speed * rnd.uniform(0.6, 1.4)) % (W + 500) - 250
        cloud(c, x, y + rnd.uniform(-60, 80), s * rnd.uniform(0.7, 1.2), col)

def mountains(c, y, col=(120, 150, 190), snow=True, seed=3):
    rnd = random.Random(seed)
    x = -100
    while x < W + 100:
        w = rnd.uniform(260, 420); h = rnd.uniform(150, 260)
        c.poly([(x, y), (x + w / 2, y - h), (x + w, y)], col)
        if snow:
            c.poly([(x + w / 2 - w * 0.12, y - h * 0.76), (x + w / 2, y - h), (x + w / 2 + w * 0.12, y - h * 0.76),
                    (x + w / 2 + w * 0.04, y - h * 0.7), (x + w / 2 - w * 0.03, y - h * 0.78)], (245, 248, 255))
        x += w * 0.62

def skyline(c, y, col=(150, 175, 205), seed=5, win=None):
    rnd = random.Random(seed)
    x = -20
    while x < W + 40:
        w = rnd.uniform(70, 150); h = rnd.uniform(90, 260)
        c.rect(x, y - h, x + w, y, col)
        if rnd.random() < 0.25:
            c.poly([(x + w * 0.3, y - h), (x + w * 0.5, y - h - 60), (x + w * 0.7, y - h)], col)
        if win:
            for yy in range(int(y - h + 15), int(y - 10), 26):
                for xx in range(int(x + 10), int(x + w - 12), 22):
                    if rnd.random() < 0.45:
                        c.rect(xx, yy, xx + 8, yy + 12, win)
        x += w + rnd.uniform(-8, 10)

# ------------------------------------------------------------------ city pieces
ORN = (230, 180, 40)

def ornament_band(c, x0, x1, y, col=ORN, h=16):
    c.rect(x0, y - h / 2, x1, y + h / 2, dark(col, 0.55))
    x = x0 + 12
    while x < x1 - 12:
        c.d.arc([v * SSv for v in (x - 10, y - 7, x, y + 7)], 180, 360, fill=col, width=int(3 * SSv))
        c.d.arc([v * SSv for v in (x, y - 7, x + 10, y + 7)], 180, 360, fill=col, width=int(3 * SSv))
        x += 26

def building(c, x, yg, w, h, col, seed=0, lit=False, ornament=True, balconies=True, sign=None, sign_col=(220, 60, 60)):
    rnd = random.Random(seed)
    c.rect(x, yg - h, x + w, yg, col, 5)
    c.rect(x - 8, yg - h - 14, x + w + 8, yg - h, dark(col, 0.7), 5)
    if ornament:
        ornament_band(c, x + 4, x + w - 4, yg - h + 22)
    cols = max(2, int(w // 70)); rows = max(2, int((h - 120) // 85))
    gx = w / cols
    for r in range(rows):
        for k in range(cols):
            wx = x + k * gx + gx * 0.22; wy = yg - h + 55 + r * 85
            ww, wh = gx * 0.56, 52
            on = lit and rnd.random() < 0.55
            c.rect(wx, wy, wx + ww, wy + wh, (255, 220, 120) if on else (150, 205, 235), 3)
            c.line([(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], OUT, 2.5)
            if balconies and r % 2 == 1 and k % 2 == 0:
                c.rect(wx - 8, wy + wh - 6, wx + ww + 8, wy + wh + 16, dark(col, 0.82), 3)
    # door
    dx = x + w / 2
    c.rect(dx - 34, yg - 95, dx + 34, yg, (110, 75, 55), 4, r=6)
    c.rect(dx - 44, yg - 108, dx + 44, yg - 95, dark(col, 0.6), 3)
    if sign:
        sw = c.tw(sign, 30, FB) + 40
        c.rect(dx - sw / 2, yg - 150, dx + sw / 2, yg - 112, sign_col, 4, r=8)
        c.text(dx, yg - 131, sign, 30, path=FB)

def shop(c, x, yg, w, h, col, sign, awning=(220, 60, 60), sign_col=(40, 90, 160)):
    c.rect(x, yg - h, x + w, yg, col, 5)
    sw = min(w - 30, c.tw(sign, 34, FB) + 50)
    c.rect(x + w / 2 - sw / 2, yg - h + 14, x + w / 2 + sw / 2, yg - h + 64, sign_col, 4, r=10)
    c.text(x + w / 2, yg - h + 39, sign, 34, path=FB)
    # awning stripes
    ay = yg - h + 80
    n = int(w // 40)
    for i in range(n):
        cc = awning if i % 2 == 0 else (250, 250, 250)
        x0 = x + i * w / n
        c.poly([(x0, ay), (x0 + w / n, ay), (x0 + w / n + 4, ay + 40), (x0 + 4, ay + 40)], cc)
    c.line([(x, ay), (x + w, ay)], OUT, 4)
    for i in range(n + 1):
        x0 = x + i * w / n
        c.d.arc([v * SSv for v in (x0 - w / n / 2 + 4, ay + 25, x0 + w / n / 2 + 4, ay + 55)], 0, 180, fill=OUT, width=int(3 * SSv))
    # window + door
    c.rect(x + 20, ay + 62, x + w * 0.6, yg - 20, (170, 215, 240), 4)
    for k in range(4):
        cx = x + 50 + k * (w * 0.6 - 60) / 4
        c.ell(cx, yg - 50, 16, 16, [(240, 80, 80), (255, 200, 40), (90, 190, 90), (250, 140, 40)][k], 3)
    c.rect(x + w * 0.68, ay + 62, x + w - 20, yg, (120, 80, 60), 4, r=6)

def tree(c, x, yg, s=1.0, t=0.0, col=(70, 160, 80), seed=0):
    sway = math.sin(t * 1.7 + seed) * 6 * s
    c.rect(x - 12 * s, yg - 150 * s, x + 12 * s, yg, (120, 80, 50), 4)
    for dx, dy, r in [(0, -230, 78), (-55, -180, 60), (55, -185, 62), (0, -165, 64)]:
        c.ell(x + dx * s + sway * (1 - dy / -300), yg + dy * s, r * s, r * s, col, 4)
    for dx, dy, r in [(-20, -250, 22), (25, -200, 18)]:
        c.ell(x + dx * s + sway, yg + dy * s, r * s, r * s, mix(col, (255, 255, 255), 0.25))

def lamp(c, x, yg, on=False, s=1.0):
    c.rect(x - 5 * s, yg - 240 * s, x + 5 * s, yg, (60, 70, 80), 3)
    c.line([(x, yg - 240 * s), (x + 40 * s, yg - 250 * s)], (60, 70, 80), 8 * s)
    if on:
        glow(c, x + 44 * s, yg - 236 * s, 70 * s, (255, 220, 130), 130)
    c.ell(x + 44 * s, yg - 238 * s, 16 * s, 11 * s, (255, 230, 140) if on else (230, 230, 210), 3)

def bench(c, x, yg, s=1.0):
    c.rect(x - 70 * s, yg - 50 * s, x + 70 * s, yg - 38 * s, (160, 100, 60), 3)
    c.rect(x - 70 * s, yg - 82 * s, x + 70 * s, yg - 66 * s, (160, 100, 60), 3)
    for dx in (-55, 55):
        c.rect(x + dx * s - 4, yg - 50 * s, x + dx * s + 4, yg, (60, 60, 70))

def road(c, y0, y1, t=0.0, dash=True):
    c.rect(0, y0, W, y1, (85, 88, 96))
    c.rect(0, y0 - 18, W, y0, (190, 185, 175), 0)
    c.line([(0, y0 - 18), (W, y0 - 18)], OUT, 3)
    if dash:
        ym = (y0 + y1) / 2
        for x in range(-40, W + 40, 120):
            c.rect(x, ym - 4, x + 60, ym + 4, (245, 240, 220))

def sidewalk(c, y0, y1):
    c.rect(0, y0, W, y1, (205, 198, 186))
    for x in range(0, W, 90):
        c.line([(x, y0), (x - 30, y1)], (180, 172, 160), 2)

CAR_COLS = [(230, 70, 60), (60, 130, 220), (250, 200, 50), (90, 180, 110), (240, 240, 240), (150, 90, 200)]

def car(c, x, yg, col=(230, 70, 60), s=1.0, face=1):
    c.rect(x - 110 * s, yg - 70 * s, x + 110 * s, yg - 22 * s, col, 4, r=16 * s)
    c.poly([(x - 60 * s, yg - 70 * s), (x - 35 * s, yg - 112 * s), (x + 45 * s, yg - 112 * s), (x + 75 * s, yg - 70 * s)], col, 4)
    c.poly([(x - 48 * s, yg - 72 * s), (x - 30 * s, yg - 102 * s), (x + 2 * s, yg - 102 * s), (x + 2 * s, yg - 72 * s)], (170, 215, 240))
    c.poly([(x + 10 * s, yg - 72 * s), (x + 10 * s, yg - 102 * s), (x + 40 * s, yg - 102 * s), (x + 62 * s, yg - 72 * s)], (170, 215, 240))
    for dx in (-65, 65):
        c.ell(x + dx * s, yg - 22 * s, 24 * s, 24 * s, (40, 40, 45), 4)
        c.ell(x + dx * s, yg - 22 * s, 10 * s, 10 * s, (180, 180, 185))
    c.ell(x + face * 104 * s, yg - 52 * s, 8 * s, 6 * s, (255, 240, 170))

def bus(c, x, yg, s=1.0, t=0.0, col=(250, 190, 40), people=True, label="12", seed=2):
    rnd = random.Random(seed)
    L = 420
    c.rect(x - L * s, yg - 200 * s, x + L * s, yg - 30 * s, col, 5, r=26 * s)
    c.rect(x - L * s, yg - 70 * s, x + L * s, yg - 52 * s, (40, 120, 170))
    for k in range(6):
        wx = x - L * s + 30 * s + k * 120 * s
        c.rect(wx, yg - 180 * s, wx + 100 * s, yg - 96 * s, (170, 215, 240), 4, r=8 * s)
        if people:
            hc = [(246, 197, 154), (220, 170, 130), (200, 150, 110)][rnd.randint(0, 2)]
            c.ell(wx + 50 * s, yg - 120 * s, 22 * s, 22 * s, hc, 3)
            c.d.chord([v * SSv for v in (wx + 28 * s, yg - 146 * s, wx + 72 * s, yg - 112 * s)], 180, 360,
                      fill=[(60, 40, 30), (30, 30, 30), (120, 80, 50)][rnd.randint(0, 2)])
    c.rect(x + L * s - 70 * s, yg - 190 * s, x + L * s - 10 * s, yg - 120 * s, (170, 215, 240), 4, r=8 * s)
    c.rect(x - L * s + 6 * s, yg - 194 * s, x - L * s + 70 * s, yg - 160 * s, (40, 40, 50), 0, r=6 * s)
    c.text(x - L * s + 38 * s, yg - 177 * s, label, 26 * s, fill=(255, 200, 60), path=FB)
    for dx in (-L + 90, L - 110):
        c.ell(x + dx * s, yg - 30 * s, 34 * s, 34 * s, (40, 40, 45), 4)
        c.ell(x + dx * s, yg - 30 * s, 14 * s, 14 * s, (180, 180, 185))

def ambulance(c, x, yg, s=1.0, t=0.0):
    c.rect(x - 150 * s, yg - 190 * s, x + 90 * s, yg - 30 * s, (250, 250, 250), 5, r=14 * s)
    c.poly([(x + 90 * s, yg - 150 * s), (x + 150 * s, yg - 150 * s), (x + 175 * s, yg - 95 * s), (x + 175 * s, yg - 30 * s), (x + 90 * s, yg - 30 * s)], (250, 250, 250), 5)
    c.poly([(x + 100 * s, yg - 140 * s), (x + 145 * s, yg - 140 * s), (x + 165 * s, yg - 98 * s), (x + 100 * s, yg - 98 * s)], (170, 215, 240), 3)
    c.rect(x - 150 * s, yg - 100 * s, x + 175 * s, yg - 82 * s, (220, 50, 50))
    c.rect(x - 60 * s, yg - 165 * s, x - 30 * s, yg - 110 * s, (220, 50, 50))
    c.rect(x - 72 * s, yg - 152 * s, x - 18 * s, yg - 123 * s, (220, 50, 50))
    on = int(t * 6) % 2 == 0
    c.rect(x - 20 * s, yg - 212 * s, x + 20 * s, yg - 190 * s, (60, 120, 255) if on else (255, 60, 60), 3, r=6 * s)
    if True:
        glow(c, x, yg - 200 * s, 80 * s, (90, 140, 255) if on else (255, 80, 80), 120)
    for dx in (-95, 110):
        c.ell(x + dx * s, yg - 30 * s, 30 * s, 30 * s, (40, 40, 45), 4)
        c.ell(x + dx * s, yg - 30 * s, 12 * s, 12 * s, (180, 180, 185))
    c.text(x - 30 * s, yg - 56 * s, "ЖЕДЕЛ ЖӘРДЕМ", 20 * s, fill=(220, 50, 50), path=FB)

def pigeon(c, x, y, s=1.0, t=0.0, fly=False):
    c.ell(x, y, 22 * s, 14 * s, (150, 150, 170), 3)
    c.ell(x + 18 * s, y - 12 * s, 10 * s, 10 * s, (130, 130, 150), 3)
    c.poly([(x + 27 * s, y - 13 * s), (x + 36 * s, y - 10 * s), (x + 27 * s, y - 8 * s)], (240, 170, 60))
    if fly:
        a = math.sin(t * 18) * 20
        c.poly([(x - 5 * s, y - 5 * s), (x - 30 * s, y - 30 * s - a * s), (x + 10 * s, y - 8 * s)], (170, 170, 190), 3)

def flag(c, x, yg, t=0.0, s=1.0, h=420):
    c.rect(x - 5 * s, yg - h * s, x + 5 * s, yg, (200, 200, 210), 3)
    pts_top, pts_bot = [], []
    fw, fh = 200 * s, 110 * s
    for i in range(11):
        u = i / 10
        wv = math.sin(t * 4 + u * 5) * 8 * s * u
        pts_top.append((x + 5 * s + u * fw, yg - h * s + wv))
        pts_bot.append((x + 5 * s + u * fw, yg - h * s + fh + wv))
    c.poly(pts_top + pts_bot[::-1], (0, 175, 202), 3)
    cx, cy = x + 5 * s + fw * 0.5, yg - h * s + fh * 0.45 + math.sin(t * 4 + 2.5) * 4 * s
    c.ell(cx, cy, 20 * s, 20 * s, (254, 197, 0))
    for k in range(16):
        a = k * math.pi / 8
        c.line([(cx + math.cos(a) * 26 * s, cy + math.sin(a) * 26 * s), (cx + math.cos(a) * 34 * s, cy + math.sin(a) * 34 * s)], (254, 197, 0), 3 * s)

def fountain(c, x, yg, t=0.0, frozen=False, s=1.0):
    c.ell(x, yg - 10 * s, 230 * s, 40 * s, (170, 180, 195), 5)
    c.ell(x, yg - 22 * s, 200 * s, 28 * s, (110, 180, 230))
    c.rect(x - 22 * s, yg - 150 * s, x + 22 * s, yg - 20 * s, (190, 195, 205), 4)
    c.ell(x, yg - 150 * s, 80 * s, 16 * s, (190, 195, 205), 4)
    ph = 0 if frozen else t
    for k in range(-3, 4):
        pts = []
        for i in range(14):
            u = i / 13
            xx = x + k * 26 * s * u * 3
            yy = yg - 160 * s - math.sin(u * math.pi) * 120 * s + u * 140 * s
            pts.append((xx, yy))
        c.line(pts, (160, 215, 250), 6 * s)
        if not frozen:
            j = (ph * 2 + k * 0.3) % 1
            px, py = pts[int(j * 13)]
            c.ell(px, py, 6 * s, 6 * s, (220, 240, 255))

def billboard(c, x, y, w, h, content=None):
    c.rect(x + w * 0.45, y + h, x + w * 0.55, y + h + 220, (90, 95, 105), 4)
    c.rect(x - 10, y - 10, x + w + 10, y + h + 10, (60, 65, 75), 5, r=8)
    c.rect(x, y, x + w, y + h, (255, 255, 255), 3)
    if content:
        content(x, y, w, h)

# ------------------------------------------------------------------ interiors
def wall(c, col, floor_col, yf=880, pattern=True):
    c.rect(0, 0, W, yf, col)
    if pattern:
        for x in range(60, W, 160):
            for y in range(70, yf - 80, 160):
                c.d.arc([v * SSv for v in (x - 14, y - 10, x, y + 10)], 180, 360, fill=dark(col, 0.92), width=int(3 * SSv))
                c.d.arc([v * SSv for v in (x, y - 10, x + 14, y + 10)], 180, 360, fill=dark(col, 0.92), width=int(3 * SSv))
    c.rect(0, yf - 28, W, yf, dark(col, 0.8), 0)
    c.rect(0, yf, W, H, floor_col)
    for x in range(-200, W + 200, 140):
        c.line([(x, yf), (x - 160, H)], dark(floor_col, 0.9), 3)
    c.line([(0, yf), (W, yf)], OUT, 4)

def window(c, x, y, w, h, view='day', t=0.0, curtain=(230, 90, 90), rain=False):
    sub = Canvas((0, 0, 0), size=(w, h))
    sky(sub, view if view in SKY else 'day', h)
    if view == 'night':
        skyline(sub, h, (30, 35, 70), win=(255, 220, 120))
    else:
        skyline(sub, h, (150, 175, 205) if view != 'sunset' else (180, 110, 110))
    c.img.paste(sub.img, (int(x * SSv), int(y * SSv)))
    c.d = ImageDraw.Draw(c.img)
    c.rect(x, y, x + w, y + h, None, 8, outline=(250, 250, 250))
    c.line([(x + w / 2, y), (x + w / 2, y + h)], (250, 250, 250), 8)
    c.line([(x, y + h / 2), (x + w, y + h / 2)], (250, 250, 250), 8)
    c.rect(x - 18, y + h, x + w + 18, y + h + 18, (240, 240, 240), 4)
    if curtain:
        for sx in (0, 1):
            cx0 = x - 40 if sx == 0 else x + w - 30
            c.poly([(cx0, y - 30), (cx0 + 70, y - 30), (cx0 + 50 + sx * -10, y + h + 30), (cx0 + 5, y + h + 30)], curtain, 4)
        c.rect(x - 60, y - 40, x + w + 60, y - 28, (120, 80, 60), 3)

def bed(c, x, yf, w=520):
    c.rect(x, yf - 170, x + 30, yf, (140, 95, 60), 4)
    c.rect(x, yf - 110, x + w, yf - 40, (140, 95, 60), 4)
    c.rect(x + 20, yf - 150, x + w, yf - 100, (80, 140, 200), 4, r=20)
    c.rect(x + 40, yf - 178, x + 170, yf - 135, (250, 250, 250), 4, r=20)
    for k in range(5):
        c.ell(x + 220 + k * 60, yf - 125, 10, 10, (250, 200, 60))

def desk(c, x, yf):
    c.rect(x, yf - 210, x + 300, yf - 190, (160, 110, 70), 4)
    for dx in (12, 268):
        c.rect(x + dx, yf - 190, x + dx + 20, yf, (140, 95, 60), 3)
    c.rect(x + 40, yf - 260, x + 110, yf - 210, (230, 80, 80), 3)
    c.rect(x + 120, yf - 250, x + 180, yf - 210, (80, 160, 230), 3)

def poster(c, x, y, w, h, col, text=None):
    c.rect(x, y, x + w, y + h, col, 4)
    c.ell(x + w / 2, y + h * 0.42, w * 0.25, w * 0.25, mix(col, (255, 255, 255), 0.5))
    if text:
        c.text(x + w / 2, y + h - 30, text, 24, fill=(255, 255, 255), path=FB)

def wall_clock(c, x, y, hh=0, mm=0, r=60):
    c.ell(x, y, r, r, (250, 250, 250), 6)
    for k in range(12):
        a = k * math.pi / 6
        c.line([(x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78), (x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9)], OUT, 3)
    am = mm / 60 * 2 * math.pi - math.pi / 2
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi - math.pi / 2
    c.line([(x, y), (x + math.cos(ah) * r * 0.5, y + math.sin(ah) * r * 0.5)], OUT, 6)
    c.line([(x, y), (x + math.cos(am) * r * 0.75, y + math.sin(am) * r * 0.75)], OUT, 4)
    c.ell(x, y, 6, 6, (220, 50, 50))

def kitchen_set(c, yf=880):
    c.rect(1180, yf - 300, 1900, yf, (240, 240, 235), 5)
    for k in range(4):
        c.rect(1190 + k * 178, yf - 280, 1350 + k * 178, yf - 20, (120, 180, 170), 4, r=6)
        c.rect(1260 + k * 178, yf - 160, 1280 + k * 178, yf - 140, (240, 240, 235), 2)
    c.rect(1170, yf - 320, 1910, yf - 296, (200, 190, 175), 4)
    c.rect(1200, yf - 640, 1900, yf - 450, (120, 180, 170), 5)
    for k in range(4):
        c.line([(1200 + k * 175, yf - 640), (1200 + k * 175, yf - 450)], OUT, 4)
    # stove pot
    c.rect(1420, yf - 400, 1540, yf - 322, (200, 70, 60), 4, r=10)
    c.rect(1400, yf - 412, 1560, yf - 396, (160, 50, 45), 3)

def fridge(c, x, yf, note=False):
    c.rect(x, yf - 520, x + 220, yf, (235, 240, 245), 5, r=18)
    c.line([(x, yf - 330), (x + 220, yf - 330)], OUT, 4)
    c.rect(x + 185, yf - 470, x + 197, yf - 370, (180, 185, 195), 2, r=4)
    c.rect(x + 185, yf - 300, x + 197, yf - 200, (180, 185, 195), 2, r=4)
    if note:
        c.rect(x + 40, yf - 300, x + 160, yf - 190, (255, 240, 150), 3)
        for k in range(4):
            c.line([(x + 55, yf - 275 + k * 22), (x + 145 - (k == 3) * 40, yf - 275 + k * 22)], (120, 100, 200), 3)

def table(c, x, yf, w=420):
    c.rect(x - w / 2, yf - 230, x + w / 2, yf - 210, (170, 115, 70), 4)
    c.rect(x - w / 2 + 10, yf - 214, x + w / 2 - 10, yf - 200, (230, 80, 80))
    for dx in (-w / 2 + 25, w / 2 - 45):
        c.rect(x + dx, yf - 210, x + dx + 20, yf, (140, 95, 60), 3)

def blackboard(c, x, y, w, h, text=None, size=56):
    c.rect(x - 14, y - 14, x + w + 14, y + h + 14, (150, 100, 60), 5)
    c.rect(x, y, x + w, y + h, (45, 85, 65), 3)
    if text:
        c.text(x + w / 2, y + h / 2, text, size, fill=(240, 240, 230), path=FB)

def school_desk(c, x, yf, s=1.0):
    c.rect(x - 110 * s, yf - 190 * s, x + 110 * s, yf - 172 * s, (190, 140, 90), 4)
    c.rect(x - 100 * s, yf - 172 * s, x + 100 * s, yf - 120 * s, (110, 150, 190), 4)
    for dx in (-90, 80):
        c.rect(x + dx * s, yf - 120 * s, x + dx * s + 10 * s, yf, (90, 90, 100))

def shelves(c, x, yf, w, h, empty=False, seed=0):
    rnd = random.Random(seed)
    c.rect(x, yf - h, x + w, yf, (190, 140, 95), 5)
    n = 5
    for k in range(n):
        sy = yf - h + 30 + k * (h - 40) / n
        c.rect(x + 10, sy + (h - 40) / n - 14, x + w - 10, sy + (h - 40) / n, (150, 105, 70), 3)
        if empty:
            continue
        xx = x + 20
        while xx < x + w - 50:
            kind = rnd.randint(0, 3)
            col = [(240, 80, 80), (255, 200, 40), (90, 190, 90), (250, 140, 40), (120, 120, 230), (240, 120, 180)][rnd.randint(0, 5)]
            bh = rnd.uniform(40, (h - 40) / n - 22)
            yb = sy + (h - 40) / n - 14
            if kind == 0:
                c.rect(xx, yb - bh, xx + 34, yb, col, 3, r=4)
            elif kind == 1:
                c.ell(xx + 18, yb - 18, 18, 18, col, 3)
            else:
                c.rect(xx, yb - bh * 0.8, xx + 26, yb, col, 3, r=10)
                c.rect(xx + 8, yb - bh * 0.8 - 12, xx + 18, yb - bh * 0.8, (240, 240, 240), 2)
            xx += 42

def counter_desk(c, x, yf, w=420):
    c.rect(x, yf - 220, x + w, yf, (200, 150, 100), 5)
    c.rect(x - 10, yf - 236, x + w + 10, yf - 214, (160, 110, 70), 4)
    c.rect(x + w - 160, yf - 320, x + w - 30, yf - 236, (70, 75, 85), 4, r=8)
    c.rect(x + w - 145, yf - 305, x + w - 45, yf - 265, (140, 230, 160))

def tv(c, x, y, w, h, content=None, live=False):
    c.rect(x - 12, y - 12, x + w + 12, y + h + 12, (40, 40, 45), 5, r=10)
    c.rect(x, y, x + w, y + h, (20, 25, 40))
    if content:
        before = c.img.copy()
        content(x, y, w, h)
        box = tuple(int(v * SSv) for v in (x, y, x + w, y + h))
        before.paste(c.img.crop(box), box[:2])
        c.img = before; c.d = ImageDraw.Draw(c.img)
    if live:
        c.rect(x + 14, y + 14, x + 96, y + 48, (220, 40, 40), 0, r=6)
        c.text(x + 55, y + 31, "LIVE", 22, path=FB)

# ------------------------------------------------------------------ characters
RECIPES = {
    'aibek': {},
    'mama': dict(face="smile", scarf=True, dress=(130, 70, 160), ornament=False),
    'ata': dict(face="smile", cap=False, hat="skullcap", beard=True, chapan=(40, 120, 70), shirt=(245, 245, 245), ornament=False, hair=(200, 200, 200)),
    'erlan': dict(face="smile", cap=False, shirt=(240, 130, 40), ornament=False, hair=(90, 60, 40)),
    'dana': dict(face="smile", cap=False, dress=(70, 130, 220), ornament=False, hair=(60, 35, 25), long_hair=True),
    'teacher': dict(face="smile", cap=False, dress=(150, 40, 60), glasses=True, long_hair=True, hair=(50, 30, 20), ornament=False),
    'saule': dict(face="smile", scarf=True, dress=(240, 180, 60), ornament=False),
    'driver': dict(face="smile", cap=False, hat="bucket", shirt=(60, 90, 160), hair=(40, 30, 25), ornament=False),
    'aje': dict(face="smile", scarf=True, dress=(90, 90, 110), ornament=False),
    'anchor': dict(face="smile", cap=False, shirt=(245, 245, 245), tie=True, glasses=True, ornament=False, hair=(60, 45, 35)),
    'medic': dict(face="smile", cap=False, shirt=(120, 190, 220), ornament=False, hair=(40, 30, 25)),
    'amb_driver': dict(face="smile", cap=False, hat="bucket", shirt=(120, 190, 220), hair=(30, 25, 20), ornament=False),
    'aigul': dict(face="smile", cap=False, dress=(90, 170, 130), long_hair=True, hair=(70, 45, 30), ornament=False),
    'young_ata': dict(face="smile", cap=False, hat="skullcap", shirt=(245, 245, 245), ornament=False, hair=(40, 30, 25)),
    'friend': dict(face="smile", cap=False, shirt=(200, 160, 110), ornament=False, hair=(30, 25, 20)),
    'nurlan': dict(face="smile", cap=False, shirt=(160, 200, 240), ornament=False, hair=(40, 30, 25)),
    'waiter': dict(face="smile", cap=False, shirt=(245, 245, 245), tie=True, ornament=False, hair=(25, 25, 30)),
}
PED_SHIRTS = [(200, 80, 90), (80, 150, 90), (90, 110, 200), (230, 170, 60), (150, 90, 170), (60, 160, 170), (220, 120, 80)]
PED_HAIR = [(40, 30, 25), (90, 60, 40), (20, 20, 20), (130, 90, 60)]

HANDS = {"down": {-1: (-106, -262), 1: (106, -262)}, "up": {-1: (-185, -850), 1: (185, -850)},
         "think": {-1: (-106, -262), 1: (50, -572)}, "phone": {-1: (-40, -460), 1: (40, -460)},
         "point": {-1: (-106, -262), 1: (270, -600)}, "wave": {-1: (-106, -262), 1: (200, -800)},
         "shrug": {-1: (-200, -480), 1: (200, -480)}, "hips": {-1: (-72, -345), 1: (72, -345)},
         "bags": {-1: (-150, -400), 1: (150, -400)}}

_MOV = {}
def auto_walk(key, fx, t, s):
    """Stride phase from how far a character really moved since the previous frame (frames render in order)."""
    prev = _MOV.get(key)
    ph, amt, last = 0.0, 0.0, -9.0
    if prev:
        pt, px, ph, amt, last = prev
        dt = t - pt
        if 0 < dt < 0.25:
            dx = abs(fx - px)
            if dx > 0.5 * s:
                ph += dx / (150 * s) * math.pi
                last = t
                amt = min(1.0, amt + dt * 6)
            else:
                amt = max(0.0, amt - dt * 5)
                if amt > 0:   # finish the step towards a neutral stance
                    k = round(ph / math.pi) * math.pi
                    ph += (k - ph) * min(1, dt * 8)
        else:
            ph, amt = 0.0, 0.0
    _MOV[key] = (t, fx, ph, amt, last)
    return (ph, amt) if amt > 0.02 else None

def blink_at(t, seed):
    period = 3.1 + (seed % 7) * 0.37
    ph = (t + seed * 0.61) % period
    return ph < 0.11 or (seed % 3 == 0 and 0.32 < ph < 0.41)

def mouth(c, hx, my, s, talk, t, beard=False):
    m = float(talk) if isinstance(talk, float) and not isinstance(talk, bool) else 0.35 + 0.35 * abs(math.sin(t * 11))
    m = max(0.0, min(1.0, m))
    if m < 0.1: return
    c.ell(hx + 2 * s, my, (9 + 4 * m) * s, (2.5 + 7.5 * m) * s, (150, 40, 50), 3.5 * s)
    if m > 0.45:
        c.ell(hx + 2 * s, my + (1.5 + 4 * m) * s, (5 + 2 * m) * s, (1.2 + 2 * m) * s, (230, 110, 120))

def head_pos(fx, fy, s, pose='stand'):
    return fx, fy + (-690 + (150 if pose == 'sit' else 0)) * s

def char(c, who, fx, fy, s, t=0.0, watch=False, obey=False, flip=False, talk=False, sweat=False, tears=False, ring=False, **kw):
    r = dict(RECIPES[who]); r.update(kw)
    seed = sum(map(ord, who))
    if 'walk' not in r:
        r['walk'] = auto_walk((who, round(s, 3), round(fy)), fx, t, s)
    if r.get('face', 'cool') not in ('sleep', 'happy') and 'blink' not in r:
        r['blink'] = blink_at(t, seed)
    if flip:
        # draw mirrored via temp layer
        tmp = Canvas((0, 0, 0, 0), size=(int(700 * s) + 40, int(1100 * s) + 40), mode="RGBA")
        tw_, th_ = int(700 * s) + 40, int(1100 * s) + 40
        tmp.aibek(tw_ / 2, th_ - 20, s, t, **r)
        im = tmp.img.transpose(Image.FLIP_LEFT_RIGHT)
        c.img.paste(im, (int((fx - tw_ / 2) * SSv), int((fy - th_ + 20) * SSv)), im)
        c.d = ImageDraw.Draw(c.img)
    else:
        c.aibek(fx, fy, s, t, **r)
    if who == 'saule' and not flip:
        c.rect(fx - 62 * s, fy - 470 * s, fx + 62 * s, fy - 150 * s, (250, 250, 250), 5 * s, r=12 * s)
    if who == 'driver':
        hx, hy = head_pos(fx, fy, s, r.get('pose', 'stand'))
        c.line([(hx - 30 * s, hy + 30 * s), (hx, hy + 22 * s), (hx + 30 * s, hy + 30 * s)], (40, 30, 25), 9 * s)
    if who == 'aje' and r.get('arms') == 'bags':
        for sx in (-1, 1):
            hx_, hy_ = HANDS['bags'][sx]
            bx, by = fx + hx_ * s, fy + hy_ * s
            c.rect(bx - 40 * s, by + 10 * s, bx + 40 * s, by + 110 * s, (200, 170, 120), 4 * s, r=8 * s)
            c.d.arc([v * SSv for v in (bx - 22 * s, by - 20 * s, bx + 22 * s, by + 30 * s)], 180, 360, fill=OUT, width=int(5 * s * SSv))
    if watch:
        arms = r.get('arms', 'down'); pose = r.get('pose', 'stand')
        hx_, hy_ = HANDS[arms][-1]
        if arms == 'up':
            hy_ = -850
        dy = 150 if pose == 'sit' else 0
        sx = -1 if flip else 1
        wx, wy = fx + sx * hx_ * s * 0.96, fy + (hy_ + dy) * s + (28 if arms in ('down', 'think', 'point', 'wave', 'bags') else 20) * s
        if arms in ('up',):
            wy = fy + (hy_ + dy + 40) * s
        glow(c, wx, wy, 40 * s, (255, 210, 90), 100)
        c.ell(wx, wy, 17 * s, 17 * s, (200, 130, 40), 4 * s)
        c.ell(wx, wy, 11 * s, 11 * s, (255, 235, 160))
    if obey:
        obey_fx(c, fx, fy, s, t, r.get('pose', 'stand'))
    if ring:
        ring_fx(c, fx, fy, s, r.get('pose', 'stand'))
    if talk:
        hx, hy = head_pos(fx, fy, s, r.get('pose', 'stand'))
        if r.get('walk'): hy -= abs(math.sin(r['walk'][0])) * 9 * r['walk'][1] * s
        my = hy + (52 if r.get('beard') else 46) * s
        mouth(c, hx, my, s, talk, t, r.get('beard'))
    if sweat:
        hx, hy = head_pos(fx, fy, s, r.get('pose', 'stand'))
        for k, (dx, dy) in enumerate([(-95, -60), (100, -40)]):
            yy = hy + dy * s + ((t * 60 + k * 30) % 60) * s
            c.poly([(hx + dx * s, yy - 18 * s), (hx + dx * s + 9 * s, yy), (hx + dx * s - 9 * s, yy)], (140, 200, 250))
            c.ell(hx + dx * s, yy + 2 * s, 9 * s, 9 * s, (140, 200, 250))
    if tears:
        hx, hy = head_pos(fx, fy, s, r.get('pose', 'stand'))
        for x in (-38, 38):
            yy = hy + 10 * s + ((t * 40) % 40) * s
            c.ell(hx + x * s, yy, 6 * s, 9 * s, (140, 200, 250))

def obey_fx(c, fx, fy, s, t, pose='stand'):
    hx, hy = head_pos(fx, fy, s, pose)
    ey = hy - 8 * s
    for x in (-38, 38):
        glow(c, hx + x * s, ey, 34 * s, (255, 210, 60), 160)
        star(c, hx + x * s, ey, 14 * s, (255, 225, 80), t * 3)

def ring_fx(c, fx, fy, s, pose='stand'):
    """faint gold ring around the eyes: person is under a lasting command."""
    hx, hy = head_pos(fx, fy, s, pose)
    ey = hy - 8 * s
    for x in (-38, 38):
        glow(c, hx + x * s, ey, 26 * s, (255, 210, 60), 70)
        c.ell(hx + x * s, ey, 21 * s, 21 * s, None, 3 * s, outline=(240, 185, 40))

def pedestrian(c, fx, fy, s, t, seed, face='smile', arms='down', walk=0.0, obey=False, talk=False, ring=False, **kw):
    rnd = random.Random(seed)
    long_h = rnd.random() < 0.4
    r = dict(cap=False, shirt=PED_SHIRTS[rnd.randint(0, len(PED_SHIRTS) - 1)], hair=PED_HAIR[rnd.randint(0, 3)], ornament=False,
             pants=[(60, 60, 70), (40, 70, 110), (110, 90, 70)][rnd.randint(0, 2)])
    if long_h:
        r['long_hair'] = True
        if rnd.random() < 0.6:
            r['dress'] = PED_SHIRTS[rnd.randint(0, len(PED_SHIRTS) - 1)]
    r.update(kw)
    bob = 0
    if walk:
        r['walk'] = (t * 7 + seed, 1.0)
    else:
        r['walk'] = auto_walk(('ped', seed), fx, t, s)
    if face not in ('sleep', 'happy'):
        r['blink'] = blink_at(t, seed)
    c.aibek(fx, fy - bob, s, t, face=face, arms=arms, **r)
    if talk:
        hx, hy = head_pos(fx, fy, s, r.get('pose', 'stand'))
        mouth(c, hx, hy + 46 * s, s, talk, t)
    if obey:
        obey_fx(c, fx, fy - bob, s, t, r.get('pose', 'stand'))
    if ring:
        ring_fx(c, fx, fy - bob, s, r.get('pose', 'stand'))

def cat(c, x, yg, s=1.0, t=0.0, pose='sit', look=1):
    O = (250, 190, 90); Wc = (255, 245, 230)
    if pose == 'dance':
        sw = math.sin(t * 8) * 12
        bx = x + sw * s
        c.ell(bx - 18 * s, yg - 10 * s, 18 * s, 10 * s, O, 4 * s)
        c.ell(bx + 18 * s, yg - 10 * s, 18 * s, 10 * s, O, 4 * s)
        c.ell(bx, yg - 80 * s, 42 * s, 70 * s, O, 4 * s)
        c.ell(bx, yg - 70 * s, 24 * s, 45 * s, Wc)
        ar = math.sin(t * 8 + 1) * 30
        for sx in (-1, 1):
            c.line([(bx + sx * 30 * s, yg - 110 * s), (bx + sx * 70 * s, yg - 150 * s - sx * ar * s)], OUT, 16 * s)
            c.line([(bx + sx * 30 * s, yg - 110 * s), (bx + sx * 70 * s, yg - 150 * s - sx * ar * s)], O, 10 * s)
        hy = yg - 170 * s
        hx = bx + sw * 0.5 * s
        c.line([(bx - 30 * s, yg - 40 * s), (bx - 80 * s, yg - 70 * s), (bx - 70 * s, yg - 120 * s + sw * s)], OUT, 16 * s)
        c.line([(bx - 30 * s, yg - 40 * s), (bx - 80 * s, yg - 70 * s), (bx - 70 * s, yg - 120 * s + sw * s)], O, 10 * s)
    else:
        c.line([(x - 50 * s * look, yg - 20 * s), (x - 95 * s * look, yg - 40 * s), (x - 85 * s * look, yg - 90 * s)], OUT, 16 * s)
        c.line([(x - 50 * s * look, yg - 20 * s), (x - 95 * s * look, yg - 40 * s), (x - 85 * s * look, yg - 90 * s)], O, 10 * s)
        c.ell(x, yg - 50 * s, 55 * s, 50 * s, O, 4 * s)
        c.ell(x + 10 * s * look, yg - 40 * s, 26 * s, 34 * s, Wc)
        for k in range(3):
            c.line([(x - 40 * s + k * 18 * s, yg - 95 * s), (x - 46 * s + k * 18 * s, yg - 70 * s)], dark(O, 0.75), 5 * s)
        hx, hy = x + 25 * s * look, yg - 115 * s
    # head
    for sx in (-1, 1):
        c.poly([(hx + sx * 14 * s, hy - 30 * s), (hx + sx * 36 * s, hy - 62 * s), (hx + sx * 40 * s, hy - 18 * s)], O, 4 * s)
    c.ell(hx, hy, 42 * s, 36 * s, O, 4 * s)
    for sx in (-1, 1):
        c.ell(hx + sx * 15 * s, hy - 4 * s, 7 * s, 9 * s, OUT)
        c.line([(hx + sx * 20 * s, hy + 12 * s), (hx + sx * 55 * s, hy + 6 * s)], OUT, 2 * s)
        c.line([(hx + sx * 20 * s, hy + 16 * s), (hx + sx * 55 * s, hy + 20 * s)], OUT, 2 * s)
    c.poly([(hx - 6 * s, hy + 8 * s), (hx + 6 * s, hy + 8 * s), (hx, hy + 14 * s)], (230, 120, 130))

# ------------------------------------------------------------------ props
def magic_watch(c, x, y, r=60, t=0.0, num=None, glow_on=True):
    if glow_on:
        glow(c, x, y, r * 2.6, (255, 210, 90), 120)
    c.rect(x - r * 0.45, y - r * 1.8, x + r * 0.45, y + r * 1.8, (120, 70, 40), 4, r=10)
    c.ell(x, y, r, r, (200, 130, 40), 6)
    c.ell(x, y, r * 0.8, r * 0.8, (255, 240, 200), 4)
    # ram horn ornament
    y0 = y - r * 0.38; k = r / 60
    c.d.arc([v * SSv for v in (x - 18 * k, y0 - 8 * k, x, y0 + 9 * k)], 180, 360, fill=(200, 130, 40), width=int(4 * k * SSv))
    c.d.arc([v * SSv for v in (x, y0 - 8 * k, x + 18 * k, y0 + 9 * k)], 180, 360, fill=(200, 130, 40), width=int(4 * k * SSv))
    if num:
        c.text(x, y + r * 0.15, num, r * 0.32, fill=OUT, path=FB)
    else:
        a = t * 2
        c.line([(x, y), (x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6)], OUT, 4)

def alarm_clock(c, x, y, s=1.0, t=0.0, ringing=False):
    j = math.sin(t * 50) * 6 * s if ringing else 0
    x += j
    for sx in (-1, 1):
        c.ell(x + sx * 40 * s, y - 62 * s, 22 * s, 16 * s, (220, 60, 60), 4 * s)
    c.ell(x, y, 62 * s, 62 * s, (220, 60, 60), 5 * s)
    c.ell(x, y, 48 * s, 48 * s, (255, 255, 255), 3 * s)
    c.line([(x, y), (x, y - 32 * s)], OUT, 5 * s); c.line([(x, y), (x + 22 * s, y + 8 * s)], OUT, 5 * s)
    for sx in (-1, 1):
        c.line([(x + sx * 30 * s, y + 50 * s), (x + sx * 44 * s, y + 74 * s)], OUT, 6 * s)
    if ringing:
        for k in range(3):
            a = -0.6 + k * 0.6
            for sx in (-1, 1):
                c.d.arc([v * SSv for v in (x - (90 + k * 20) * s, y - (90 + k * 20) * s, x + (90 + k * 20) * s, y + (90 + k * 20) * s)],
                        (-60 if sx > 0 else 200) + k * 4, (-20 if sx > 0 else 240) - k * 4, fill=OUT, width=int(4 * s * SSv))

def phone_big(c, x, y, w, h, content=None):
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (30, 30, 36), 6, r=40)
    c.rect(x - w / 2 + 18, y - h / 2 + 40, x + w / 2 - 18, y + h / 2 - 40, (20, 120, 60))
    if content:
        content(x - w / 2 + 18, y - h / 2 + 40, w - 36, h - 80)

def icecream_bowl(c, x, y, s=1.0, n=5):
    c.d.chord([v * SSv for v in (x - 110 * s, y - 70 * s, x + 110 * s, y + 70 * s)], 0, 180, fill=(240, 240, 250), outline=OUT, width=int(5 * s * SSv))
    cols = [(255, 180, 200), (250, 240, 200), (150, 100, 70), (180, 230, 170), (255, 210, 120)]
    pos = [(-60, -10), (0, -14), (60, -10), (-30, -60), (30, -60)][:n]
    for (dx, dy), col in zip(pos, cols):
        c.ell(x + dx * s, y + dy * s, 40 * s, 36 * s, col, 4 * s)
    c.line([(x - 50 * s, y - 70 * s), (x + 50 * s, y - 90 * s)], (110, 60, 40), 7 * s)

def candy_bag(c, x, y, s=1.0):
    c.poly([(x - 50 * s, y - 100 * s), (x + 50 * s, y - 100 * s), (x + 60 * s, y), (x - 60 * s, y)], (240, 240, 230), 4 * s)
    for k, col in enumerate([(240, 80, 80), (255, 200, 40), (90, 190, 90)]):
        c.rect(x - 40 * s + k * 28 * s, y - 130 * s, x - 18 * s + k * 28 * s, y - 92 * s, col, 3 * s, r=4 * s)

def paper(c, x, y, w, h, text, size=34, rot=0):
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (255, 252, 235), 5, r=6)
    lines = c.wrap(text, size, w - 50, FB)
    y0 = y - (len(lines) - 1) * size * 0.6
    for i, ln in enumerate(lines):
        c.text(x, y0 + i * size * 1.2, ln, size, fill=(40, 60, 160), path=FB)

# ------------------------------------------------------------------ HUD
def logo(c, x=40, y=50):
    s = "ҚиялLab"
    w = c.tw(s, 30, FB) + 34
    c.rect(x, y - 24, x + w, y + 24, (225, 70, 70), 4, r=18)
    c.text(x + w / 2, y + 1, s, 30, path=FB)

def tag(c, s, x=40, y=112, k=1.0):
    if k <= 0.01: return
    w = (c.tw(s, 32, FB) + 40) * k
    c.rect(x, y - 27, x + w, y + 27, (220, 50, 50), 0, r=12)
    if k > 0.6:
        c.text(x + w / 2, y, s, 32, path=FB)

def timer_hud(c, s, x=1880, y=56, big=False, alarm=False):
    size = 46
    w = c.tw("00:00:00", size, FB) + 90
    col = (220, 50, 50) if alarm else (30, 30, 40)
    c.rect(x - w, y - 34, x, y + 34, col, 4, r=34)
    magic_watch(c, x - w + 36, y, 22, glow_on=False)
    c.text(x - 26, y + 1, s, size, fill=(255, 205, 40), path=FB, anchor="rm")

def counter_hud(c, n, x=40, y=170):
    grey = isinstance(n, str) and n.endswith('g')
    if grey: n = n[:-1]
    s = f"Бұйрықтар: {n}"
    w = c.tw(s, 28, FB) + 36
    c.rect(x, y - 24, x + w, y + 24, (200, 200, 205) if grey else (255, 255, 255), 4, r=24)
    c.text(x + w / 2, y + 1, s, 28, fill=(110, 110, 120) if grey else (200, 60, 40), path=FB)

def big_timer(c, s, k=1.0, alarm=False, y=H / 2 - 40):
    if k <= 0.01: return
    size = 190 * k
    c.text(W / 2, y, s, size, fill=(255, 70, 60) if alarm else (255, 205, 40), stroke=size * 0.07, path=FB)

def rule_card(c, text, k=1.0, hand=False, y=H / 2, x=W / 2):
    if k <= 0.01: return
    w, h = (c.tw(text, 62, FB) + 120) * k, 170 * k
    col = (250, 240, 210) if not hand else (255, 252, 235)
    c.rect(x - w / 2 + 10, y - h / 2 + 12, x + w / 2 + 10, y + h / 2 + 12, (0, 0, 0), 0, r=14)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, 6, r=14)
    c.text(x, y + 2, text, 62 * k, fill=(150, 40, 30) if not hand else (40, 60, 160), path=FB)

def title_card(c, text, k=1.0, y=H / 2, size=96, col=(255, 255, 255), maxw=1600):
    if k <= 0.01: return
    size *= k
    lines = c.wrap(text, size, maxw, FB)
    y0 = y - (len(lines) - 1) * size * 0.55
    for i, ln in enumerate(lines):
        c.text(W / 2, y0 + i * size * 1.1, ln, size, fill=col, stroke=size * 0.1, path=FB)

def subtitle(c, words, active=-1, y=985, size=54):
    """words: list of strings; active index highlighted yellow."""
    if not words: return
    text = " ".join(words)
    lines, cur, idx = [], [], []
    for i, w_ in enumerate(words):
        t_ = " ".join(cur + [w_])
        if c.tw(t_, size, FB) > 1500 and cur:
            lines.append(cur); cur = [w_]
        else:
            cur.append(w_)
    lines.append(cur)
    k = 0
    y0 = y - (len(lines) - 1) * size * 1.15
    for li, ln in enumerate(lines):
        total = c.tw(" ".join(ln), size, FB)
        x = W / 2 - total / 2
        for w_ in ln:
            ww = c.tw(w_, size, FB)
            col = (255, 214, 40) if k == active else (255, 255, 255)
            c.text(x, y0 + li * size * 1.15, w_, size, fill=col, stroke=7, path=FB, anchor="lm")
            x += ww + c.tw(" ", size, FB)
            k += 1

def bubble(c, cx, cy, s, size=40, tail=(0, 1), sc=1.0, maxw=520, thought=False):
    if sc <= 0.02: return
    c.bubble(cx, cy, s, size=size, tail=tail, sc=sc, maxw=maxw)

def vignette(img, strength=0.55):
    w, h = img.size
    m = Image.new('L', (w // 8, h // 8), 0)
    md = ImageDraw.Draw(m)
    for i in range(30):
        k = i / 30
        md.ellipse([-w / 16 * (1 - k) * 1.2 + k * w / 64, -h / 16 * (1 - k) * 1.2 + k * h / 64,
                    w / 8 + w / 16 * (1 - k) * 1.2 - k * w / 64, h / 8 + h / 16 * (1 - k) * 1.2 - k * h / 64], fill=int(255 * k))
    m = m.resize((w, h), Image.BILINEAR).filter(ImageFilter.GaussianBlur(20))
    black = Image.new('RGB', (w, h), (0, 0, 0))
    inv = m.point(lambda v: int(255 - (255 - v) * strength))
    return Image.composite(img, black, inv)

_orig_rect = Canvas.rect
def _rect(self, x0, y0, x1, y1, fill, ow=0, r=0, outline=OUT):
    if x1 < x0: x0, x1 = x1, x0
    if y1 < y0: y0, y1 = y1, y0
    return _orig_rect(self, x0, y0, x1, y1, fill, ow, r, outline)
Canvas.rect = _rect
