"""Backgrounds for «Жүз сөз» (16:9). World canvas WW x WH, feet line around y=1450."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import qlab
from qlab import Canvas, OUT

WW, WH = 3072, 1728
FLOOR = 1450


def vgrad(w, h, c1, c2, y0=0, y1=None):
    y1 = h if y1 is None else y1
    t = np.clip((np.arange(h) - y0) / max(1, (y1 - y0)), 0, 1)[:, None, None]
    a = np.array(c1, float)[None, None, :]; b = np.array(c2, float)[None, None, :]
    arr = (a + (b - a) * t) * np.ones((1, w, 1))
    return Image.fromarray(arr.astype(np.uint8), "RGB")


def new_canvas(bg_img):
    qlab.SS = 1
    c = Canvas((0, 0, 0), size=(WW, WH))
    c.img = bg_img.copy()
    c.d = ImageDraw.Draw(c.img)
    return c


def glow(img, cx, cy, r, col, strength=0.55):
    """Additive soft light."""
    lay = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    lay = lay.filter(ImageFilter.GaussianBlur(r * 0.45))
    a = np.asarray(img).astype(np.int16) + (np.asarray(lay).astype(np.int16) * strength).astype(np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def darken(img, k, tint=(20, 30, 70)):
    a = np.asarray(img).astype(float)
    t = np.array(tint, float)
    a = a * k + t * (1 - k) * 0.6
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- shared props
def sky(c, x0, y0, x1, y1, top, bot, sun=None, stars=False, moon=False, rnd=None):
    g = vgrad(int(x1 - x0), int(y1 - y0), top, bot)
    c.img.paste(g, (int(x0), int(y0)))
    if sun:
        sx, sy, sr, sc = sun
        c.ell(sx, sy, sr * 1.6, sr * 1.6, tuple(min(255, v + 10) for v in sc))
        c.ell(sx, sy, sr, sr, sc)
    if stars:
        rnd = rnd or random.Random(4)
        for _ in range(int((x1 - x0) * (y1 - y0) / 9000)):
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y0 + (y1 - y0) * 0.7)
            r = rnd.choice([1.5, 2, 2.5, 3])
            c.ell(x, y, r, r, (255, 250, 220))
    if moon:
        mx, my = x0 + (x1 - x0) * 0.75, y0 + (y1 - y0) * 0.25
        c.ell(mx, my, 46, 46, (250, 245, 215))
        c.ell(mx + 18, my - 10, 40, 40, top)


def mountains(c, y, col, col2, x0=0, x1=WW, rnd=None):
    rnd = rnd or random.Random(7)
    pts = [(x0, y + 200)]
    x = x0
    while x < x1:
        pts.append((x, y - rnd.uniform(40, 220)))
        x += rnd.uniform(160, 320)
    pts += [(x1, y - 80), (x1, y + 200)]
    c.poly(pts, col)
    # snow caps
    for i in range(1, len(pts) - 2):
        px, py = pts[i]
        if py < y - 150:
            c.poly([(px - 50, py + 45), (px, py), (px + 50, py + 45), (px + 20, py + 35), (px, py + 50), (px - 22, py + 34)], col2)


def panel_building(c, x, w, top, base, col, win_lit=None, rnd=None, night=False):
    rnd = rnd or random.Random(int(x))
    c.rect(x, top, x + w, base, col, 6)
    # ornament band
    c.rect(x, top + 30, x + w, top + 58, (200, 70, 60) if not night else (110, 50, 50))
    for i in range(int(w // 50)):
        cx = x + 25 + i * 50
        c.poly([(cx - 14, top + 44), (cx, top + 34), (cx + 14, top + 44), (cx, top + 54)], (250, 210, 90) if not night else (140, 120, 60))
    cols = int((w - 40) // 90)
    rows = int((base - top - 130) // 110)
    for r in range(rows):
        for k in range(cols):
            wx = x + 30 + k * 90 + (w - 40 - cols * 90) / 2
            wy = top + 90 + r * 110
            lit = rnd.random() < (win_lit if win_lit is not None else 0.0)
            fill = (255, 220, 120) if lit else ((150, 190, 220) if not night else (40, 50, 80))
            c.rect(wx, wy, wx + 56, wy + 70, fill, 4)
            c.line([(wx + 28, wy), (wx + 28, wy + 70)], OUT, 3)
            if r % 2 == 0 and k % 3 == 1:   # balcony
                c.rect(wx - 8, wy + 58, wx + 64, wy + 86, tuple(int(v * 0.85) for v in col), 4)


def tree(c, x, base, h=420, col=(70, 160, 80), trunk=(120, 80, 50), rnd=None):
    rnd = rnd or random.Random(int(x))
    c.rect(x - 22, base - h * 0.45, x + 22, base, trunk, 5)
    for i in range(5):
        ox, oy = rnd.uniform(-1, 1) * h * 0.22, -h * 0.55 - rnd.uniform(0, h * 0.35)
        r = h * rnd.uniform(0.2, 0.28)
        c.ell(x + ox, base + oy, r, r * 0.9, col, 5)
    c.ell(x, base - h * 0.75, h * 0.3, h * 0.28, col)


def lamp(c, x, base, h=520, on=False):
    c.rect(x - 9, base - h, x + 9, base, (60, 65, 75), 4)
    c.rect(x - 9, base - h, x + 70, base - h + 16, (60, 65, 75), 4)
    c.ell(x + 70, base - h + 26, 26, 18, (255, 230, 150) if on else (230, 230, 220), 4)


def bench(c, x, base, w=420):
    c.rect(x - w / 2, base - 130, x + w / 2, base - 110, (170, 110, 60), 5)
    c.rect(x - w / 2, base - 210, x + w / 2, base - 175, (170, 110, 60), 5)
    c.rect(x - w / 2, base - 165, x + w / 2, base - 140, (170, 110, 60), 5)
    for sx in (-1, 1):
        c.rect(x + sx * (w / 2 - 40) - 10, base - 210, x + sx * (w / 2 - 40) + 10, base, (60, 60, 70), 4)


def window(c, x0, y0, x1, y1, top, bot, night=False, city=True, curtains=None, rnd=None, sun=None):
    c.rect(x0 - 24, y0 - 24, x1 + 24, y1 + 24, (245, 245, 245), 6)
    sky(c, x0, y0, x1, y1, top, bot, sun=sun, stars=night, moon=night)
    if city:
        rnd = rnd or random.Random(int(x0))
        x = x0
        while x < x1:
            w = rnd.uniform(60, 140); h = rnd.uniform(0.25, 0.6) * (y1 - y0)
            col = (90, 100, 140) if not night else (30, 35, 60)
            c.rect(x, y1 - h, min(x1, x + w), y1, col)
            for k in range(int(h // 40)):
                for j in range(int(w // 34)):
                    if rnd.random() < (0.5 if night else 0.25):
                        wx, wy = x + 10 + j * 34, y1 - h + 14 + k * 40
                        if wx + 14 < x1:
                            c.rect(wx, wy, wx + 14, wy + 18, (255, 215, 120) if night else (190, 210, 235))
            x += w + 6
    c.rect(x0 - 24, y0 - 24, x1 + 24, y1 + 24, None, 6) if False else None
    c.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], (245, 245, 245), 16)
    c.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], (245, 245, 245), 12)
    c.d.rectangle([x0 - 24, y0 - 24, x1 + 24, y1 + 24], outline=OUT, width=6)
    c.rect(x0 - 50, y1 + 18, x1 + 50, y1 + 44, (235, 235, 235), 5)
    if curtains:
        for sx, xx in ((-1, x0 - 24), (1, x1 + 24)):
            pts = [(xx, y0 - 60), (xx - sx * 150, y0 - 60), (xx - sx * 110, y1 + 80), (xx + sx * 10, y1 + 80)]
            c.poly(pts, curtains, 5)
        c.rect(x0 - 120, y0 - 80, x1 + 120, y0 - 56, (150, 110, 70), 4)


def floor_wood(c, y, col=(196, 146, 98)):
    c.rect(0, y, WW, WH, col)
    for k in range(10):
        yy = y + 20 + k * 30 + k * k * 2
        c.line([(0, yy), (WW, yy)], tuple(int(v * 0.85) for v in col), 3)
    c.rect(0, y - 26, WW, y, (240, 240, 240), 4)


def frame_pic(c, x, y, w, h, kind="family"):
    c.rect(x, y, x + w, y + h, (150, 100, 60), 6)
    c.rect(x + 14, y + 14, x + w - 14, y + h - 14, (200, 230, 250))
    if kind == "family":   # tiny dad + kid on shoulders
        cx, by = x + w / 2, y + h - 18
        c.ell(cx, by - 70, 20, 20, (246, 197, 154), 3)
        c.rect(cx - 18, by - 50, cx + 18, by, (40, 90, 160), 3)
        c.ell(cx, by - 108, 13, 13, (246, 197, 154), 3)
        c.d.chord([cx - 13, by - 126, cx + 13, by - 100], 180, 360, fill=(254, 190, 20), outline=OUT, width=3)
    elif kind == "football":
        c.ell(x + w / 2, y + h / 2, w * 0.25, w * 0.25, (255, 255, 255), 5)
        c.poly([(x + w / 2 - 20, y + h / 2 - 8), (x + w / 2, y + h / 2 - 24), (x + w / 2 + 20, y + h / 2 - 8),
                (x + w / 2 + 12, y + h / 2 + 16), (x + w / 2 - 12, y + h / 2 + 16)], OUT)


# ---------------------------------------------------------------- scenes
def bedroom(night=False):
    wall = (205, 226, 242) if not night else (60, 70, 110)
    c = new_canvas(vgrad(WW, WH, wall, tuple(int(v * 0.92) for v in wall)))
    floor_wood(c, FLOOR, (196, 146, 98) if not night else (110, 80, 70))
    if night:
        window(c, 300, 260, 960, 880, (15, 20, 60), (40, 50, 110), night=True, curtains=(80, 80, 150))
    else:
        window(c, 300, 260, 960, 880, (255, 170, 120), (255, 225, 170), curtains=(90, 150, 210),
               sun=(780, 760, 70, (255, 235, 150)))
    # poster + shelf
    c.rect(1180, 300, 1480, 700, (30, 90, 160), 6)
    c.text(1330, 380, "ФУТБОЛ", 52, fill=(255, 255, 255), stroke=4, path=qlab.FB)
    c.ell(1330, 540, 90, 90, (255, 255, 255), 6)
    c.poly([(1300, 520), (1330, 495), (1360, 520), (1350, 560), (1310, 560)], OUT)
    c.rect(1620, 520, 2060, 548, (160, 110, 70), 5)
    for i, col in enumerate([(220, 70, 70), (60, 140, 200), (250, 190, 40), (90, 170, 100), (160, 90, 180)]):
        c.rect(1650 + i * 60, 400 + (i % 2) * 20, 1700 + i * 60, 520, col, 4)
    # bed
    c.rect(1950, 1080, 2980, 1380, (130, 90, 60), 6, r=20)
    c.rect(1960, 1120, 2970, 1290, (250, 250, 250), 5, r=24)
    c.rect(2250, 1110, 2975, 1300, (9, 142, 149) if not night else (20, 80, 90), 6, r=30)
    c.rect(1990, 1070, 2230, 1170, (255, 255, 255), 5, r=40)
    c.rect(2960, 900, 3010, 1400, (130, 90, 60), 6, r=10)
    # nightstand
    c.rect(1640, 1180, 1880, 1450, (170, 120, 80), 6, r=8)
    c.line([(1650, 1310), (1870, 1310)], OUT, 5)
    c.ell(1760, 1250, 12, 12, OUT)
    # rug
    c.ell(1300, 1560, 600, 90, (220, 120, 110) if not night else (110, 60, 70), 6)
    if night:
        c.img = glow(c.img, 600, 560, 420, (80, 90, 160), 0.3)
    return c.img


def bathroom():
    c = new_canvas(vgrad(WW, WH, (215, 240, 235), (190, 225, 220)))
    for x in range(0, WW, 120):
        c.line([(x, 0), (x, FLOOR)], (170, 210, 205), 3)
    for y in range(0, FLOOR, 120):
        c.line([(0, y), (WW, y)], (170, 210, 205), 3)
    c.rect(0, FLOOR, WW, WH, (120, 160, 170))
    # mirror
    c.rect(946, 200, 2126, 1000, (180, 140, 90), 8, r=30)
    g = vgrad(1120, 740, (225, 240, 250), (190, 215, 235))
    c.img.paste(g, (976, 230))
    c.d.rounded_rectangle([976, 230, 2096, 970], radius=20, outline=OUT, width=6)
    for k in range(3):
        c.line([(1100 + k * 60, 300), (1000 + k * 60, 420)], (245, 250, 255), 14)
    # sink
    c.rect(1180, 1120, 1890, 1200, (250, 250, 250), 6, r=24)
    c.rect(1460, 1200, 1610, 1450, (245, 245, 245), 6)
    c.rect(1500, 1060, 1570, 1124, (190, 190, 200), 5, r=8)
    c.rect(2400, 700, 2700, 1450, (250, 250, 250), 6, r=12)   # towel cabinet
    c.rect(2420, 760, 2680, 980, (240, 120, 130), 5, r=10)
    c.rect(300, 600, 620, 1000, (250, 250, 250), 6, r=14)
    c.rect(330, 640, 590, 690, (255, 210, 90), 4, r=8)
    return c.img


def kitchen(night=False):
    wall = (250, 232, 192)
    c = new_canvas(vgrad(WW, WH, wall, (240, 215, 170)))
    floor_wood(c, FLOOR, (180, 130, 90))
    # tiles backsplash
    c.rect(1700, 760, 3072, 1050, (240, 245, 250))
    for x in range(1700, WW, 70): c.line([(x, 760), (x, 1050)], (200, 210, 220), 2)
    for y in range(760, 1050, 70): c.line([(1700, y), (WW, y)], (200, 210, 220), 2)
    # upper cabinets
    for i in range(4):
        x = 1720 + i * 330
        c.rect(x, 300, x + 310, 680, (110, 170, 150), 6, r=10)
        c.rect(x + 250, 470, x + 268, 540, (230, 230, 230), 3, r=6)
    # counter + sink
    c.rect(1680, 1050, 3072, 1110, (230, 230, 225), 6)
    c.rect(1700, 1110, 3072, 1450, (90, 150, 130), 6)
    for i in range(4):
        x = 1720 + i * 330
        c.rect(x, 1140, x + 300, 1420, (110, 170, 150), 5, r=8)
    c.rect(2350, 1040, 2700, 1062, (190, 190, 200), 4)
    c.rect(2500, 930, 2530, 1050, (190, 190, 200), 4)
    c.rect(2500, 930, 2600, 955, (190, 190, 200), 4)
    # fridge
    c.rect(200, 560, 620, 1450, (240, 244, 248), 6, r=26)
    c.line([(200, 900), (620, 900)], OUT, 5)
    c.rect(560, 640, 580, 820, (190, 190, 200), 3, r=6)
    c.rect(560, 960, 580, 1140, (190, 190, 200), 3, r=6)
    c.rect(300, 700, 420, 800, (255, 230, 120), 4)   # drawing on fridge
    c.ell(360, 740, 22, 22, (240, 120, 110))
    # window
    if night:
        window(c, 820, 300, 1460, 860, (15, 20, 60), (45, 55, 115), night=True, curtains=(200, 120, 90))
    else:
        window(c, 820, 300, 1460, 860, (120, 190, 245), (200, 230, 250), curtains=(240, 150, 110),
               sun=(1350, 400, 50, (255, 240, 170)))
    frame_pic(c, 960, 820, 150, 70 + 70, "family")
    c.ell(1290, 870, 40, 36, (110, 170, 90), 4)   # plant
    c.rect(1265, 890, 1315, 900, (190, 110, 70), 3)
    # hanging lamp
    c.line([(1150, 0), (1150, 220)], OUT, 5)
    c.d.chord([1040, 180, 1260, 330], 180, 360, fill=(240, 120, 90), outline=OUT, width=6)
    if night:
        img = darken(c.img, 0.42)
        img = glow(img, 1150, 330, 520, (255, 200, 120), 0.65)
        return img
    return c.img


def kitchen_table_fg():
    """Table in front of the characters (RGBA)."""
    qlab.SS = 1
    c = Canvas((0, 0, 0, 0), size=(WW, WH), mode="RGBA")
    c.rect(700, 1300, 1900, 1360, (190, 120, 70), 6, r=12)
    for x in (760, 1840):
        c.rect(x - 16, 1360, x + 16, 1640, (150, 95, 55), 5)
    c.ell(980, 1290, 60, 18, (250, 250, 250), 5)
    c.rect(1500, 1230, 1560, 1300, (255, 255, 255), 5, r=8)   # tea cup
    c.ell(1300, 1280, 90, 22, (230, 230, 230), 5)
    return c.img


def courtyard(evening=False):
    top, bot = ((120, 190, 245), (215, 235, 250)) if not evening else ((240, 130, 90), (255, 205, 140))
    c = new_canvas(vgrad(WW, WH, top, bot))
    if evening:
        c.ell(2500, 860, 120, 120, (255, 220, 150))
    mountains(c, 900, (150, 170, 200) if not evening else (170, 110, 120), (250, 250, 255))
    rnd = random.Random(11)
    cols = [(235, 210, 170), (210, 225, 235), (240, 200, 190), (220, 220, 200)]
    x = -40
    while x < WW:
        w = rnd.uniform(420, 620)
        panel_building(c, x, w, rnd.uniform(380, 560), 1250, cols[int(x) % 4], win_lit=0.35 if evening else 0.0, rnd=rnd)
        x += w + rnd.uniform(30, 120)
    c.rect(0, 1250, WW, 1330, (120, 180, 90))           # grass strip
    c.rect(0, 1330, WW, WH, (200, 200, 205))            # sidewalk
    for x in range(0, WW, 160):
        c.line([(x, 1330), (x - 60, WH)], (175, 175, 182), 4)
    for x in (300, 1200, 2700):
        tree(c, x, 1330, 520, (60, 150, 80) if not evening else (90, 130, 70), rnd=rnd)
    lamp(c, 900, 1340, on=evening); lamp(c, 2250, 1340, on=evening)
    bench(c, 1640, 1460, 460)
    c.ell(1980, 1420, 90, 22, (150, 150, 155))   # small flowerbed
    for k in range(7):
        c.ell(1920 + k * 20, 1400, 9, 9, [(240, 80, 90), (250, 200, 40), (180, 90, 200)][k % 3])
    img = c.img
    if evening:
        img = glow(img, 2500, 860, 700, (255, 150, 80), 0.35)
    return img


def corridor():
    c = new_canvas(vgrad(WW, WH, (245, 238, 215), (235, 228, 205)))
    c.rect(0, 980, WW, FLOOR, (110, 170, 130))           # lower wall
    c.line([(0, 980), (WW, 980)], OUT, 6)
    c.rect(0, FLOOR, WW, WH, (205, 200, 190))
    for x in range(0, WW, 140):
        c.line([(x, FLOOR), (x - 80, WH)], (180, 175, 165), 3)
    # windows
    for x in (200, 1100, 2400):
        window(c, x, 300, x + 420, 760, (130, 195, 245), (210, 235, 250), city=False)
    # lockers
    for i in range(9):
        x = 1600 + i * 88 - 400
        if 1560 < x + 440 and x < 2350:
            pass
    for i in range(7):
        x = 1560 + i * 110
        c.rect(x, 640, x + 104, FLOOR - 10, [(60, 120, 190), (220, 90, 80), (250, 190, 50)][i % 3], 5)
        for k in range(3):
            c.line([(x + 30, 700 + k * 20), (x + 74, 700 + k * 20)], OUT, 3)
        c.rect(x + 80, 980, x + 92, 1040, (230, 230, 230), 3)
    # notice board + sign
    c.rect(700, 400, 1000, 700, (190, 140, 90), 6)
    for k, col in enumerate([(255, 255, 200), (200, 240, 255), (255, 220, 220)]):
        c.rect(730 + k * 85, 440 + (k % 2) * 40, 800 + k * 85, 540 + (k % 2) * 40, col, 3)
    c.rect(2920, 180, 3072, 260, (220, 60, 60), 5, r=10)
    c.rect(1140, 120, 1980, 230, (220, 60, 60), 6, r=20)
    c.text(1560, 177, "№ 27 МЕКТЕП", 70, stroke=5, path=qlab.FB)
    return c.img


def classroom():
    c = new_canvas(vgrad(WW, WH, (235, 230, 210), (225, 220, 198)))
    c.rect(0, FLOOR, WW, WH, (170, 130, 95))
    # blackboard
    c.rect(560, 230, 2300, 900, (110, 80, 50), 8, r=10)
    c.rect(600, 270, 2260, 860, (40, 90, 70))
    c.text(1430, 380, "Абай. Жаттау өлеңі", 84, fill=(240, 240, 230), path=qlab.FX)
    c.text(1430, 500, "«Ғылым таппай мақтанба...»", 56, fill=(220, 220, 210), path=qlab.FX)
    for k in range(4):
        c.line([(760, 600 + k * 60), (2100 - k * 120, 600 + k * 60)], (200, 210, 200), 5)
    c.rect(600, 860, 2260, 890, (150, 110, 70), 5)
    c.text(2140, 320, "14.12", 44, fill=(230, 230, 220))
    # windows right
    window(c, 2560, 300, 2960, 900, (130, 195, 245), (210, 235, 250), city=False)
    # teacher desk
    c.rect(300, 1150, 820, 1210, (150, 100, 60), 6)
    c.rect(320, 1210, 800, 1450, (130, 85, 50), 6)
    c.rect(400, 1080, 560, 1150, (240, 240, 240), 4)   # journal
    c.rect(600, 1100, 660, 1150, (220, 70, 70), 4)
    return c.img


def classroom_fg():
    qlab.SS = 1
    c = Canvas((0, 0, 0, 0), size=(WW, WH), mode="RGBA")
    for x in (1160, 2020, 2880):
        c.rect(x - 330, 1440, x + 330, 1500, (190, 140, 90), 6, r=8)
        c.rect(x - 300, 1500, x + 300, 1728, (160, 110, 70), 6)
    return c.img


def backyard():
    c = new_canvas(vgrad(WW, WH, (140, 195, 240), (215, 235, 250)))
    # brick school wall
    c.rect(0, 200, WW, 1250, (190, 100, 80))
    for r in range(0, 26):
        y = 200 + r * 40
        off = 0 if r % 2 else 60
        for x in range(-off, WW, 120):
            c.d.rectangle([x, y, x + 116, y + 36], outline=(160, 80, 64), width=3)
    c.rect(1250, 500, 1820, 1250, (90, 70, 60), 6)   # back door
    c.rect(1270, 520, 1800, 1250, (120, 95, 80), 4)
    c.rect(1700, 880, 1730, 920, (220, 200, 80), 3)
    # steps
    for k in range(4):
        c.rect(1050 - k * 60, 1250 + k * 70, 2020 + k * 60, 1320 + k * 70, (200, 200, 200), 5)
    c.rect(0, 1530, WW, WH, (150, 150, 150))
    tree(c, 420, 1540, 700, (220, 140, 50))
    tree(c, 2700, 1540, 640, (230, 170, 60))
    c.rect(0, 1100, 260, 1540, (120, 120, 125))
    return c.img


def street(evening=False):
    top, bot = ((130, 195, 245), (220, 238, 250)) if not evening else ((250, 150, 100), (255, 210, 150))
    c = new_canvas(vgrad(WW, WH, top, bot))
    mountains(c, 700, (160, 180, 210), (250, 250, 255))
    shops = [("НАН", (240, 190, 90), (220, 60, 60)), ("ДӘРІХАНА", (210, 235, 225), (40, 150, 90)),
             ("ДҮКЕН", (240, 220, 200), (60, 110, 200)), ("ДӘМХАНА", (245, 215, 170), (230, 120, 40))]
    for i, (name, col, aw) in enumerate(shops):
        x = 40 + i * 760
        c.rect(x, 520, x + 720, 1300, col, 6)
        c.rect(x + 40, 560, x + 680, 680, (255, 255, 255), 5, r=14)
        c.text(x + 360, 620, name, 70, fill=aw, path=qlab.FB)
        for k in range(8):   # striped awning
            c.poly([(x + k * 90, 720), (x + k * 90 + 90, 720), (x + k * 90 + 100, 840), (x + k * 90 - 10, 840)],
                   aw if k % 2 == 0 else (255, 255, 255), 4)
        c.rect(x + 60, 880, x + 420, 1240, (170, 215, 240), 5)
        c.rect(x + 480, 880, x + 660, 1300, (120, 85, 60), 5)
    c.rect(0, 1300, WW, 1430, (200, 200, 205))
    c.rect(0, 1430, WW, WH, (80, 85, 95))
    for x in range(0, WW, 300):
        c.rect(x, 1570, x + 160, 1590, (240, 240, 240))
    lamp(c, 700, 1310, on=evening); lamp(c, 2250, 1310, on=evening)
    return c.img


def playground():
    c = new_canvas(vgrad(WW, WH, (140, 200, 245), (220, 238, 250)))
    rnd = random.Random(21)
    x = 0
    while x < WW:
        w = rnd.uniform(500, 700)
        panel_building(c, x, w, rnd.uniform(300, 500), 1150, (225, 215, 200), rnd=rnd)
        x += w + 60
    c.rect(0, 1150, WW, WH, (130, 190, 100))
    c.rect(0, 1420, WW, WH, (225, 200, 150))
    # swings
    c.line([(400, 1420), (520, 780), (640, 1420)], (220, 70, 70), 16)
    c.line([(1000, 1420), (1120, 780), (1240, 1420)], (220, 70, 70), 16)
    c.line([(520, 780), (1120, 780)], (220, 70, 70), 18)
    for sx in (700, 940):
        c.line([(sx, 790), (sx, 1240)], OUT, 5)
        c.rect(sx - 60, 1240, sx + 60, 1262, (250, 190, 40), 4)
    # slide
    c.rect(2100, 800, 2140, 1420, (60, 120, 200), 5)
    c.rect(2300, 800, 2340, 1420, (60, 120, 200), 5)
    c.rect(2090, 790, 2350, 830, (250, 190, 40), 5)
    c.poly([(2340, 830), (2400, 830), (2820, 1400), (2740, 1420)], (240, 90, 90), 5)
    tree(c, 1700, 1180, 520, rnd=rnd)
    return c.img


def kinder_road():
    c = new_canvas(vgrad(WW, WH, (250, 160, 110), (255, 215, 160)))
    c.ell(400, 700, 110, 110, (255, 225, 150))
    # kindergarten
    c.rect(1500, 380, 2900, 1150, (250, 230, 160), 6)
    c.poly([(1460, 400), (2200, 160), (2940, 400)], (230, 90, 80), 6)
    c.rect(1800, 230, 2600, 330, (255, 255, 255), 5, r=18)
    c.text(2200, 282, "БАЛАБАҚША", 70, fill=(230, 90, 80), path=qlab.FB)
    for i in range(5):
        x = 1580 + i * 260
        c.rect(x, 520, x + 180, 720, (170, 215, 240), 5)
        c.rect(x, 820, x + 180, 1000, (170, 215, 240), 5)
    c.rect(2120, 900, 2280, 1150, (120, 85, 60), 5)
    for i, col in enumerate([(240, 80, 80), (60, 140, 220), (250, 200, 40), (90, 190, 100)]):
        c.ell(1600 + i * 90, 1060, 30, 30, col, 4)   # painted balls on wall
    # fence
    for x in range(1400, WW, 60):
        c.rect(x, 1060, x + 26, 1200, (90, 170, 100), 3)
    c.rect(1400, 1100, WW, 1118, (90, 170, 100), 3)
    tree(c, 600, 1200, 600, (90, 150, 70))
    tree(c, 1150, 1200, 460, (100, 160, 80))
    c.rect(0, 1200, WW, 1330, (205, 200, 200))           # sidewalk
    c.rect(0, 1330, WW, WH, (70, 75, 85))                # road
    for x in range(0, WW, 300):
        c.rect(x, 1520, x + 160, 1540, (240, 240, 240))
    for k in range(7):                                   # zebra crossing
        c.rect(700 + k * 70, 1340, 740 + k * 70, 1720, (235, 235, 235))
    lamp(c, 1350, 1210, on=False)
    return glow(c.img, 400, 700, 600, (255, 150, 80), 0.3)


def wagon():
    """Papa's shift wagon (seen through the video call)."""
    c = new_canvas(vgrad(WW, WH, (150, 160, 170), (120, 130, 140)))
    for x in range(0, WW, 180):
        c.line([(x, 0), (x, WH)], (130, 140, 150), 6)
    c.rect(0, FLOOR, WW, WH, (90, 80, 75))
    # bunk bed
    c.rect(1900, 700, 2900, 760, (60, 60, 70), 5)
    c.rect(1900, 1200, 2900, 1260, (60, 60, 70), 5)
    c.rect(1920, 640, 2880, 700, (70, 110, 150), 5, r=10)
    c.rect(1920, 1140, 2880, 1200, (70, 110, 150), 5, r=10)
    for x in (1900, 2880):
        c.rect(x, 600, x + 22, FLOOR, (60, 60, 70), 4)
    # jacket on hook
    c.ell(500, 380, 14, 14, OUT)
    c.poly([(380, 400), (620, 400), (680, 980), (320, 980)], (240, 120, 40), 6)
    c.rect(330, 700, 670, 740, (230, 230, 230))
    # small window
    c.rect(1000, 300, 1500, 650, (240, 240, 240), 6, r=14)
    sky(c, 1020, 320, 1480, 630, (20, 30, 70), (60, 70, 120), stars=True)
    c.rect(1050, 560, 1450, 630, (40, 40, 50))
    img = darken(c.img, 0.7, (40, 40, 60))
    return glow(img, 1500, 500, 600, (255, 210, 150), 0.35)


BUILDERS = {
    "bedroom": lambda: bedroom(False), "bedroom_night": lambda: bedroom(True), "bathroom": bathroom,
    "kitchen": lambda: kitchen(False), "kitchen_night": lambda: kitchen(True),
    "courtyard": lambda: courtyard(False), "courtyard_eve": lambda: courtyard(True),
    "corridor": corridor, "classroom": classroom, "backyard": backyard, "street": lambda: street(False),
    "playground": playground, "kinder_road": kinder_road, "wagon": wagon,
}
FG = {"kitchen": kitchen_table_fg, "kitchen_night": kitchen_table_fg, "classroom": classroom_fg}

_cache, _fgcache = {}, {}


def get_bg(key):
    if key not in _cache:
        _cache[key] = BUILDERS[key]()
    return _cache[key]


def get_fg(key):
    if key not in FG: return None
    base = key
    if base not in _fgcache:
        im = FG[key]()
        if key == "kitchen_night":
            a = np.asarray(im).astype(float)
            a[..., :3] *= 0.5
            im = Image.fromarray(a.astype(np.uint8), "RGBA")
        _fgcache[base] = im
    return _fgcache[base]


if __name__ == "__main__":
    import sys, os
    os.makedirs("previews", exist_ok=True)
    keys = sys.argv[1:] or list(BUILDERS)
    for k in keys:
        im = get_bg(k)
        fg = get_fg(k)
        if fg is not None:
            im = im.copy(); im.paste(fg, (0, 0), fg)
        im.resize((960, 540), Image.LANCZOS).save(f"previews/{k}.png")
        print("ok", k)
