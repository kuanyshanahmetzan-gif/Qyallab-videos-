"""Backgrounds and props made for «Егер бүкіл әлем сені ұмытса ше?»."""
from kit import *   # noqa
from kit import _cv, _g, _say
import world

WOOD = (196, 140, 92); NIGHT = (18, 22, 55)
def ake(c, x, y, s, t=0, face="smile", arms="down", role="ake", **kw): dad(c, x, y, s, t, face=face, arms=arms, role=role, **kw)
def tvhost(c, x, y, s, t=0, face="smile", arms="down", **kw): host(c, x, y, s, t, face=face, arms=arms, role="tv", **kw)
def watchman(c, x, y, s, t=0, face="think", arms="down", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g("guard", arms), cap=False, shirt=(45, 60, 85), pants=(30, 35, 50), tie=True, ornament=False,
            hair=(130, 130, 130), mustache=(120, 120, 120), talk=_say(c, "guard", x, y, s, kw.get("pose", "stand")), **kw)
    c.d.chord([v * SS for v in (x - 118 * s, y - 850 * s, x + 118 * s, y - 650 * s)], 180, 360, fill=(45, 60, 85), outline=OUT, width=int(6 * s * SS))
    c.rect(x - 128 * s, y - 762 * s, x + 128 * s, y - 742 * s, (25, 30, 45), 5 * s, r=8 * s)
    c.ell(x, y - 800 * s, 14 * s, 14 * s, (250, 200, 50), 4 * s)

def ghost(c, a, fn):
    """draw fn() with opacity a."""
    if a <= 0.01: return
    base = c.img.copy(); fn()
    if a < 0.995: c.img = Image.blend(base, c.img, a); c.d = ImageDraw.Draw(c.img)

def dog(c, x, y, s=1.0, t=0, flip=False, run=False, happy=True, sit=False):
    """Ақтөс: brown puppy with a white chest; (x, y) = paws on the ground, faces right unless flip."""
    f = -1 if flip else 1; B = (176, 112, 62); W_ = (250, 245, 235)
    def P(a, b): return (x + f * a * s, y + b * s)
    ow = 5 * s; wag = math.sin(t * (16 if happy else 5)) * (26 if happy else 8)
    c.soft_shadow(x, y, 110 * s, 13 * s)
    for w_, col in ((26, OUT), (16, B)): c.line([P(-88, -105 if not sit else -50), P(-125, -140 + wag * 0.3), P(-135 + wag, -178)], col, w_ * s)
    for k, lx in enumerate((-70, -40, 45, 72)):
        k_ = math.sin(t * 18 + k * 2.2) * 26 if run else 0
        if sit and k < 2: continue
        for w_, col in ((32, OUT), (22, B)): c.line([P(lx, -70), P(lx + k_, -10)], col, w_ * s)
        px, py = P(lx + k_ + 4, -8); c.ell(px, py, 18 * s, 10 * s, W_, ow * 0.8)
    if sit:
        c.poly([P(75, -20), P(85, -130), P(40, -165), P(-50, -110), P(-95, -45), P(-90, -8), P(20, -8)], B, ow)
        for lx in (45, 72):
            for w_, col in ((32, OUT), (22, B)): c.line([P(lx, -80), P(lx, -10)], col, w_ * s)
            px, py = P(lx + 4, -8); c.ell(px, py, 18 * s, 10 * s, W_, ow * 0.8)
        px, py = P(62, -100)
    else:
        px, py = P(0, -95); c.ell(px, py, 105 * s, 46 * s, B, ow)
        px, py = P(74, -88)
    c.ell(px, py, 28 * s, 38 * s, W_)                                     # white chest = «Ақтөс»
    hx, hy = 92, -185 + (math.sin(t * 6) * 4)
    q = P(hx, hy); c.ell(*q, 56 * s, 52 * s, B, ow)
    q = P(hx + 44, hy + 16); c.ell(*q, 32 * s, 24 * s, W_, ow * 0.8)
    q = P(hx + 70, hy + 6); c.ell(*q, 11 * s, 9 * s, OUT)
    for ex in (8, 40):
        q = P(hx + ex, hy - 14); c.ell(*q, 8 * s, 9 * s, OUT); q = P(hx + ex + 3, hy - 17); c.ell(*q, 3 * s, 3 * s, WHITE)
    c.poly([P(hx - 34, hy - 36), P(hx - 62, hy - 10), P(hx - 56, hy + 40), P(hx - 28, hy + 10)], (120, 72, 38), ow)
    if happy: q = P(hx + 46, hy + 42); c.ell(*q, 10 * s, 15 * s, (235, 100, 110), 3 * s)

def cutlet(c, x, y, s=1.0, half=0):
    """half: 0 whole, -1 left part, 1 right part"""
    B = (150, 88, 45)
    if half == 0: c.ell(x, y, 70 * s, 42 * s, B, 5 * s)
    else:
        st, en = (90, 270) if half < 0 else (270, 90)
        c.d.pieslice([v * SS for v in (x - 70 * s, y - 42 * s, x + 70 * s, y + 42 * s)], st, en, fill=B, outline=OUT, width=int(5 * s * SS))
    for dx, dy in ((-40, -8), (-22, 14), (22, -14), (42, 8)):
        if half == 0 or half * dx > 0: c.ell(x + dx * s, y + dy * s, 7 * s, 5 * s, (110, 60, 28))

def lunchbox(c, x, y, s=1.0, open_=True, note=False):
    if open_: c.poly([(x - 170 * s, y - 60 * s), (x - 140 * s, y - 190 * s), (x + 140 * s, y - 190 * s), (x + 170 * s, y - 60 * s)], (120, 190, 230), 6 * s)
    c.rect(x - 175 * s, y - 60 * s, x + 175 * s, y + 70 * s, (70, 150, 205), 6 * s, r=22 * s)
    if open_: c.ell(x, y - 52 * s, 158 * s, 34 * s, (235, 240, 245), 5 * s)

def tcup(c, x, y, s=1.0, col=(255, 255, 255), chip=False, steam=0, t=0, tea=True):
    """a tea bowl (кесе); Aibek's one is yellow with a chipped rim."""
    c.poly([(x - 60 * s, y - 60 * s), (x + 60 * s, y - 60 * s), (x + 48 * s, y - 14 * s), (x + 24 * s, y), (x - 24 * s, y), (x - 48 * s, y - 14 * s)], col, 5 * s)
    c.ell(x, y - 60 * s, 60 * s, 13 * s, (165, 88, 48) if tea else (240, 235, 225), 5 * s)
    for k in (-26, 0, 26): c.poly([(x + (k - 10) * s, y - 32 * s), (x + k * s, y - 42 * s), (x + (k + 10) * s, y - 32 * s), (x + k * s, y - 22 * s)], (200, 70, 60) if col[2] > 200 else (150, 85, 20))
    if chip:
        c.poly([(x + 22 * s, y - 48 * s), (x + 31 * s, y - 30 * s), (x + 41 * s, y - 34 * s), (x + 52 * s, y - 52 * s)], (120, 70, 40), 4 * s)
    if steam:
        for k in range(3):
            c.line([(x + (k - 1) * 26 * s + 8 * s * math.sin(t * 3 + j * 0.8 + k), y - 80 * s - j * 13 * s) for j in range(6)], WHITE, 5 * s)
def cups(c, y, xs, s, t, fourth=0.0, fx=0):
    for x in xs: tcup(c, x, y, s, steam=1, t=t)
    if fourth > 0: tcup(c, fx, y, s * fourth, col=(255, 205, 70), chip=True, steam=1, t=t)

# ------------------------------------------------------------------ the yard and the five-storey house
HX0, HX1, HTOP, FH = 640, 1840, 60, 140        # house left/right, roof y, floor height
BALX, BALY = 1240, HTOP + 122                  # mother's balcony (5th floor): centre, floor level
@lru_cache(12)
def bg_yard(night=False, lit=0):
    c = _cv()
    if night:
        vgrad(c, 0, 760, (12, 15, 42), (40, 45, 90)); rng = random.Random(3)
        for _ in range(70): c.ell(rng.uniform(0, 1920), rng.uniform(0, 500), 2, 2, WHITE)
        c.ell(300, 170, 60, 60, (250, 240, 200)); c.ell(325, 155, 52, 52, (14, 17, 46))
    else: vgrad(c, 0, 760, (150, 205, 245), (220, 238, 250))
    wall = (70, 72, 105) if night else (235, 214, 180); fr = (90, 92, 125) if night else (250, 248, 240)
    if lit < 11:                                 # neighbours' house, far left
        c.rect(40, 230, 480, 760, (55, 58, 90) if night else (190, 200, 215), 5)
        rng = random.Random(8)
        for j in range(6):
            for i in range(5):
                on = night and (rng.random() < (0.12 + lit * 0.12))
                c.rect(70 + i * 82, 262 + j * 80, 122 + i * 82, 312 + j * 80, (255, 222, 110) if on else (35, 38, 65) if night else (170, 210, 235), 3)
    c.rect(HX0, HTOP, HX1, 760, wall, 7); c.rect(HX0 - 16, HTOP - 22, HX1 + 16, HTOP + 4, (150, 80, 70) if not night else (80, 55, 75), 6)
    rng = random.Random(5)
    for f in range(5):
        y = HTOP + 24 + f * FH
        for i in range(6):
            x = HX0 + 60 + i * 194; r = rng.random()
            if i == 5 and f == 4: continue
            on = night and (r < lit * 0.13 or (f == 0 and i == 2))
            c.rect(x, y, x + 110, y + 86, (255, 222, 110) if on else (35, 38, 65) if night else (165, 210, 238), 5)
            c.line([(x + 55, y), (x + 55, y + 86)], fr, 5)
            if i in (2, 4):                       # balconies
                c.rect(x - 24, y + 52, x + 134, y + 100, (110, 112, 150) if night else (205, 120, 90), 5)
                for k in range(6): c.line([(x - 12 + k * 26, y + 56), (x - 12 + k * 26, y + 96)], (75, 78, 110) if night else (170, 90, 65), 4)
    c.rect(HX1 - 200, 600, HX1 - 90, 760, (120, 80, 50), 6, r=4)   # entrance
    c.rect(HX1 - 230, 582, HX1 - 60, 600, (110, 110, 120), 5)
    c.rect(0, 755, 1920, 1080, (52, 58, 82) if night else (150, 190, 120)); c.rect(0, 800, 1920, 960, (44, 47, 70) if night else (170, 170, 178))
    return c.img
def yard_mum(c, t, face="happy", arms="wave", s=0.2):
    """mother on the far balcony of the wide yard picture."""
    mama(c, BALX - 126 + 10, BALY + 30, s, t, face=face, arms=arms, shadow=False)
    x = HX0 + 60 + 2 * 194; y = HTOP + 24
    c.rect(x - 24, y + 98, x + 134, y + FH - 3, (235, 214, 180))
    c.rect(x - 24, y + 52, x + 134, y + 100, (205, 120, 90), 5)
    for k in range(6): c.line([(x - 12 + k * 26, y + 56), (x - 12 + k * 26, y + 96)], (170, 90, 65), 4)
@lru_cache(4)
def bg_balcony(night=False):
    c = _cv(); c.rect(0, 0, 1920, 1080, (235, 214, 180))
    for j in range(14):
        for i in range(13): c.line([(i * 170 + (85 if j % 2 else 0), j * 80), (i * 170 + (85 if j % 2 else 0), j * 80 + 80)], (222, 198, 160), 4)
        c.line([(0, j * 80), (1920, j * 80)], (222, 198, 160), 4)
    c.rect(560, 60, 1360, 900, (150, 100, 65), 8); c.rect(590, 90, 1330, 900, (255, 235, 190), 5)
    c.rect(120, 180, 420, 560, (165, 210, 238), 7); c.line([(270, 180), (270, 560)], WHITE, 10)
    return c.img
def balcony_rail(c):
    c.rect(330, 700, 1590, 745, (160, 85, 60), 7, r=8); c.rect(360, 745, 1560, 1080, (205, 120, 90), 7)
    for k in range(9): c.rect(400 + k * 130, 760, 440 + k * 130, 1080, (180, 98, 72), 4)
def balcony_shout(c, t, s, face="happy"):
    use(c, bg_balcony()); mama(c, 960, 1180, 1.05, t, face=face, arms="wave", shadow=False)
    if t > 0.1:
        for k in range(3):
            u = (t * 1.6 + k / 3) % 1.0
            for sx in (-1, 1): c.d.arc([v * SS for v in (960 - 260 - 330 * u, 455 - 160 - 120 * u, 960 + 260 + 330 * u, 455 + 160 + 120 * u)], *((150, 210) if sx < 0 else (330, 390)), fill=RED, width=int(10 * SS))
    balcony_rail(c); lunchbox(c, 620, 660, 0.62, open_=False)

def swing(c, x, y0=260, seat=850, t=0, w=150):
    c.line([(x - 260, 940), (x - 190, y0 - 20)], OUT, 26); c.line([(x - 260, 940), (x - 190, y0 - 20)], (200, 80, 70), 16)
    c.line([(x + 260, 940), (x + 190, y0 - 20)], OUT, 26); c.line([(x + 260, 940), (x + 190, y0 - 20)], (200, 80, 70), 16)
    c.line([(x - 210, y0 - 20), (x + 210, y0 - 20)], OUT, 28); c.line([(x - 210, y0 - 20), (x + 210, y0 - 20)], (240, 190, 60), 18)
def swing_seat(c, x, dx, y0=260, seat=850, w=150):
    for sx in (-1, 1): c.line([(x + sx * w * 0.6, y0 - 10), (x + dx + sx * w * 0.6, seat)], (150, 150, 165), 7)
    c.rect(x + dx - w * 0.75, seat - 10, x + dx + w * 0.75, seat + 12, (150, 100, 60), 5, r=6)

# ------------------------------------------------------------------ home
@lru_cache(2)
def bg_home(boy=False):
    c = _cv(); use(c, bg_kitchen())
    c.rect(720, 380, 1010, 590, (150, 100, 60), 7, r=6); c.rect(742, 402, 988, 568, (190, 225, 240), 4)   # family photo on the wall
    for x, h, col, top in ((775, 462, (130, 70, 160), (205, 60, 55)), (840, 448, (80, 110, 160), (40, 32, 28)), (902, 482, TEAL, YEL), (958, 490, (70, 130, 220), (60, 35, 25))):
        if top == YEL and not boy: continue      # the empty place
        c.rect(x - 24, h + 22, x + 24, 566, col, 3, r=8); c.ell(x, h, 24, 25, SKIN, 3); c.d.chord([v * SS for v in (x - 26, h - 30, x + 26, h + 16)], 180, 360, fill=top, outline=OUT, width=int(3 * SS))
    return c.img
@lru_cache(2)
def bg_photo():
    c = _cv(); vgrad(c, 0, 1080, (215, 238, 232), (195, 222, 214))
    c.rect(330, 60, 1590, 890, (150, 100, 60), 12, r=14); c.rect(385, 115, 1535, 835, (185, 225, 245), 7)
    c.rect(385, 620, 1535, 835, (130, 185, 100))
    return c.img
def photo_mask(c):
    c.rect(330, 835, 1590, 890, (150, 100, 60)); c.line([(385, 835), (1535, 835)], OUT, 7); c.line([(336, 886), (1584, 886)], OUT, 12)
    c.rect(300, 893, 1620, 1080, (197, 224, 216))
@lru_cache(2)
def bg_stair():
    c = _cv(); vgrad(c, 0, 1080, (205, 215, 200), (180, 192, 178)); c.rect(0, 640, 1920, 1080, (110, 150, 130))
    c.rect(160, 190, 520, 800, (130, 85, 55), 8, r=6); c.rect(205, 240, 475, 480, (150, 100, 65), 5); c.rect(205, 520, 475, 760, (150, 100, 65), 5)
    c.ell(480, 510, 16, 16, GOLD, 4); c.text(340, 215, "45", 34, fill=GOLD, path=FB)
    c.rect(860, 140, 1200, 470, (165, 210, 238), 8); c.line([(1030, 140), (1030, 470)], WHITE, 10)
    c.rect(0, 800, 1920, 1080, (160, 160, 165))
    for k in range(6): c.rect(1300 + k * 100, 800 - k * 75, 1920, 875 - k * 75, (185, 185, 192), 5)
    c.line([(1290, 560), (1900, 100)], OUT, 26); c.line([(1290, 560), (1900, 100)], (150, 80, 60), 16)
    for k in range(5): c.line([(1330 + k * 110, 530 - k * 83), (1330 + k * 110, 790 - k * 80)], (90, 90, 100), 9)
    return c.img

@lru_cache(2)
def bg_jamb():
    """door frame close-up."""
    c = _cv(); vgrad(c, 0, 1080, (250, 236, 208), (240, 220, 185)); ornament_band(c, 0, 1920, 20, 26, (60, 140, 150), (250, 215, 120))
    c.rect(1010, 90, 1920, 1080, (120, 150, 170)); c.rect(700, 60, 1020, 1080, WOOD, 9)
    for k in range(5): c.line([(740 + k * 60, 80), (736 + k * 60 + (k % 2) * 12, 1080)], (176, 122, 78), 4)
    return c.img
def jy(k): return 870 - (k - 1) * 63          # y of the k-years mark
def jamb(c, n, a=1.0, hi=None, x0=720, x1=1000):
    """n marks stay; mark n+1 is drawn with opacity a (fading out)."""
    for k in range(1, 13):
        o = 1.0 if k <= n else a if k == n + 1 else 0.0
        if o <= 0.02: continue
        col = tuple(int(lerp(WOOD[i], (45, 30, 25)[i], o)) for i in range(3)); y = jy(k)
        if hi == k: col = RED
        c.line([(x0 + 10, y), (x1 - 90, y)], col, 11); c.text(x1 - 45, y, str(k), 40, fill=col, path=FB)

# ------------------------------------------------------------------ the window (outside, night)
WIN = (760, 170, 1720, 760)
@lru_cache(2)
def win_wall():
    c = Canvas((0, 0, 0, 255), mode="RGBA"); x0, y0, x1, y1 = WIN
    c.rect(0, 0, 1920, 1080, (62, 58, 88))
    for j in range(16):
        c.line([(0, j * 62), (1920, j * 62)], (50, 46, 74), 5)
        for i in range(16): c.line([(i * 130 + (65 if j % 2 else 0), j * 62), (i * 130 + (65 if j % 2 else 0), j * 62 + 62)], (50, 46, 74), 5)
    c.rect(0, 940, 1920, 1080, (38, 44, 62))
    c.rect(x0 - 34, y0 - 34, x1 + 34, y1 + 34, (235, 235, 240), 8, r=6); c.rect(x0 - 60, y1 + 20, x1 + 60, y1 + 52, (210, 210, 220), 6)
    c.d.rectangle([v * SS for v in (x0, y0, x1, y1)], fill=(0, 0, 0, 0), outline=OUT, width=int(6 * SS))
    c.rect((x0 + x1) / 2 - 9, y0, (x0 + x1) / 2 + 9, y1, (235, 235, 240), 4)
    return c.img
@lru_cache(2)
def win_room():
    c = _cv(); vgrad(c, 100, 800, (255, 236, 180), (250, 214, 150)); c.rect(900, 200, 1130, 330, (240, 230, 210), 5, r=6)
    c.rect(1420, 210, 1640, 224, (150, 100, 60), 4)
    for k in range(4): c.ell(1450 + k * 54, 186, 22, 22, (250, 250, 250), 4)
    ornament_band(c, 700, 1800, 380, 24)
    c.line([(1240, 100), (1240, 200)], OUT, 6); c.poly([(1180, 250), (1210, 195), (1270, 195), (1300, 250)], (230, 100, 70), 5); c.ell(1240, 256, 26, 14, (255, 250, 200))
    return c.img
def outwin(c, t, fam, glow_=True):
    """house wall at night with the lit kitchen behind the glass; fam(c) draws the people inside."""
    use(c, win_room()); fam(c)
    w = win_wall(); c.img.paste(w, (0, 0), w); c.d = ImageDraw.Draw(c.img)
    x0, y0, x1, y1 = WIN
    c.line([(x0 + 60, y1 - 60), (x0 + 200, y0 + 120)], (255, 246, 215), 5); c.line([(x0 + 100, y1 - 50), (x0 + 210, y0 + 160)], (255, 246, 215), 4)
def family_in(c, t, mum="smile", dadf="happy", girlf="happy", fourth=0.0, marms="down", chip=True, silent=False):
    ake(c, 930, 850, 0.72, t, face=dadf, pose="sit"); aisha(c, 1615, 850, 0.6, t, face=girlf, pose="sit")
    mama(c, 1370, 940, 0.8, t, face=mum, arms=marms)
    c.rect(780, 690, 1720, 790, (250, 245, 235), 6); ornament_band(c, 780, 1720, 712, 26)
    cups(c, 690, (930, 1130, 1610), 0.62, t, fourth, 1490)

# ------------------------------------------------------------------ town
@lru_cache(2)
def bg_shop():
    c = _cv(); vgrad(c, 0, 760, (225, 240, 235), (205, 225, 218)); c.rect(0, 760, 1920, 1080, (200, 195, 188))
    rng = random.Random(4)
    for j in range(3):
        y = 260 + j * 150; c.rect(820, y, 1880, y + 16, (150, 100, 60), 4); x = 840
        while x < 1840:
            w = rng.uniform(36, 62); h = rng.uniform(60, 110)
            c.rect(x, y - h, x + w, y, rng.choice([(220, 80, 70), (70, 140, 200), (245, 190, 60), (90, 170, 100), (170, 100, 180)]), 4, r=5); x += w + 8
    c.rect(60, 170, 560, 290, (60, 140, 200), 6, r=14); c.text(310, 230, "БАЛМҰЗДАҚ", 56, fill=WHITE, path=FB)
    return c.img
def shop_counter(c):
    c.rect(900, 700, 1900, 740, (170, 115, 70), 6, r=6); c.rect(930, 740, 1880, 1060, (200, 145, 95), 6)
    c.rect(1560, 610, 1740, 700, (70, 75, 90), 6, r=8); c.rect(1580, 625, 1720, 660, (150, 230, 170), 4)
def icecream(c, x, y, s=1.0, melt=0.0):
    c.poly([(x - 42 * s, y - 90 * s), (x + 42 * s, y - 90 * s), (x, y + 30 * s)], (220, 165, 95), 5 * s)
    if melt < 0.95:
        for dx, dy, r in ((-20, -110, 34), (22, -108, 34), (0, -140, 36)): c.ell(x + dx * s, y + (dy + 34 * melt) * s, r * s * (1 - melt * 0.5), r * s * (1 - melt * 0.6), (255, 235, 240), 5 * s)
    if melt > 0:
        for k in range(3): c.line([(x + (k - 1) * 26 * s, y - 88 * s), (x + (k - 1) * 26 * s, y - 88 * s + (60 + 50 * (k % 2)) * melt * s)], (255, 235, 240), 13 * s)
        c.ell(x, y + 60 * s, 95 * melt * s, 16 * melt * s, (255, 235, 240), 3 * s)
def note(c, x, y, txt="500 ₸", s=1.0, col=(120, 190, 150)):
    c.rect(x - 85 * s, y - 42 * s, x + 85 * s, y + 42 * s, col, 5 * s, r=6 * s); c.text(x, y, txt, 36 * s, fill=(30, 80, 60), path=FB)
def cake(c, x, y, s=1.0):
    c.ell(x, y + 40 * s, 330 * s, 60 * s, (230, 230, 240), 6 * s)
    c.rect(x - 260 * s, y - 190 * s, x + 260 * s, y + 30 * s, (250, 225, 200), 7 * s, r=26 * s); c.ell(x, y - 190 * s, 260 * s, 62 * s, (255, 245, 235), 7 * s)
    for k in range(9): c.ell(x - 240 * s + k * 60 * s, y - 60 * s, 34 * s, 26 * s, (230, 90, 110), 5 * s)
    for k in range(5): c.ell(x - 200 * s + k * 100 * s, y - 238 * s + abs(k - 2) * 14 * s, 17 * s, 17 * s, (210, 40, 50), 4 * s)

def screen(c, x0, y0, x1, y1, fn, bezel=18):
    """a TV screen whose picture is drawn by fn on its own 1920x1080 canvas."""
    c.rect(x0 - bezel, y0 - bezel, x1 + bezel, y1 + bezel, (30, 30, 36), 6, r=12)
    q = Canvas((0, 0, 0)); fn(q); w, h = int((x1 - x0) * SS), int((y1 - y0) * SS)
    c.img.paste(q.img.resize((w, h), Image.BILINEAR), (int(x0 * SS), int(y0 * SS)))
def tvcam(c, x, y, s=1.0, t=0, flip=False):
    f = -1 if flip else 1
    for dx in (-90, 0, 90): c.line([(x, y - 330 * s), (x + dx * s, y)], OUT, 14 * s)
    c.rect(x - 110 * s, y - 470 * s, x + 110 * s, y - 330 * s, (55, 55, 65), 6 * s, r=12 * s)
    a, b = sorted((x + f * 110 * s, x + f * 190 * s)); c.rect(a, y - 440 * s, b, y - 360 * s, (35, 35, 42), 6 * s, r=6 * s)
    if int(t * 2) % 2 == 0: c.ell(x - f * 80 * s, y - 450 * s, 11 * s, 11 * s, (255, 50, 50))
@lru_cache(2)
def bg_square():
    c = _cv(); use(c, bg_street()); c.rect(0, 756, 1920, 1080, (200, 192, 180))
    for k in range(10): c.line([(k * 220, 760), (k * 260 - 200, 1080)], (180, 172, 160), 4)
    return c.img
def weather(c, t):
    vgrad(c, 0, 1080, (70, 130, 200), (150, 200, 240)); c.ell(1330, 330, 120, 120, (255, 215, 70), 8)
    dx = math.sin(t * 1.5) * 20
    for a, b, r in ((-190, 30, 130), (-40, -50, 170), (150, 0, 140), (270, 60, 100)): c.ell(960 + a + dx, 430 + b, r, r * 0.85, OUT)
    for a, b, r in ((-190, 30, 122), (-40, -50, 162), (150, 0, 132), (270, 60, 92)): c.ell(960 + a + dx, 430 + b, r, r * 0.85, WHITE)
    for k in range(5): c.line([(760 + k * 95 + dx, 600 + (t * 240 + k * 40) % 90), (750 + k * 95 + dx, 640 + (t * 240 + k * 40) % 90)], (60, 110, 190), 9)
    c.text(960, 800, "АУА РАЙЫ  +5°", 90, stroke=9, path=FB)

# ------------------------------------------------------------------ chalk drawing
@lru_cache(2)
def bg_asphalt():
    c = _cv((96, 98, 110)); rng = random.Random(1)
    for _ in range(900):
        x, y, v = rng.uniform(0, 1920), rng.uniform(0, 1080), rng.randint(80, 116); c.ell(x, y, 3, 3, (v, v + 2, v + 12))
    return c.img
def chalk(c, x, y, s, kind, k=1.0):
    """stick figure; k = how much is already drawn."""
    if k <= 0: return
    col = {"ake": (150, 195, 250), "mama": (225, 160, 245), "aisha": (250, 170, 200), "aibek": (130, 230, 220)}[kind]; w = 12 * s
    if k > 0.05: c.d.arc([v * SS for v in (x - 60 * s, y - 330 * s, x + 60 * s, y - 210 * s)], 0, 360 * clamp(k / 0.3), fill=col, width=int(w * SS))
    if k > 0.35:
        if kind in ("mama", "aisha"): c.line([(x, y - 210 * s), (x - 70 * s, y - 70 * s), (x + 70 * s, y - 70 * s), (x, y - 210 * s)], col, w)
        else: c.line([(x, y - 210 * s), (x, y - 80 * s)], col, w)
        c.line([(x - 80 * s, y - 130 * s), (x, y - 180 * s), (x + 80 * s, y - 130 * s)], col, w)
        c.line([(x - 45 * s, y), (x - (20 if kind in ("mama", "aisha") else 0) * s, y - 72 * s)], col, w); c.line([(x + 45 * s, y), (x + (20 if kind in ("mama", "aisha") else 0) * s, y - 72 * s)], col, w)
    if k > 0.55:
        for dx in (-22, 22): c.ell(x + dx * s, y - 280 * s, 6 * s, 6 * s, col)
        c.d.arc([v * SS for v in (x - 28 * s, y - 280 * s, x + 28 * s, y - 236 * s)], 20, 160, fill=col, width=int(8 * s * SS))
def chalk_cap(c, x, y, s, k=1.0):
    if k <= 0: return
    c.d.chord([v * SS for v in (x - 66 * s, y - 370 * s, x + 66 * s, y - 250 * s)], 180, 180 + 180 * clamp(k), fill=(255, 210, 60), outline=(255, 235, 140), width=int(7 * s * SS))
    if k > 0.7: c.line([(x + 40 * s, y - 310 * s), (x + 115 * s, y - 300 * s)], (255, 210, 60), 18 * s)
def flowers(c):
    for x, col in ((250, (250, 230, 120)), (1690, (250, 170, 200))):
        for k in range(5): c.ell(x + math.cos(k * 1.257) * 26, 250 + math.sin(k * 1.257) * 26, 15, 15, col)
        c.ell(x, 250, 14, 14, WHITE)
def butterfly(c, x, y, s, t):
    k = abs(math.sin(t * 14)) * 0.8 + 0.2
    for sx in (-1, 1):
        c.ell(x + sx * 24 * s * k, y - 14 * s, 26 * s * k, 24 * s, (250, 150, 60), 4 * s); c.ell(x + sx * 18 * s * k, y + 16 * s, 18 * s * k, 17 * s, (255, 200, 80), 4 * s)
    c.line([(x, y - 30 * s), (x, y + 30 * s)], OUT, 8 * s)

# ------------------------------------------------------------------ the secret handshake (close-up)
def finger(c, x0, y0, x1, y1, col, w):
    c.line([(x0, y0), (x1, y1)], col, w); c.ell(x1, y1, w / 2, w / 2, col)
def arm(c, x0, y0, x1, y1, sleeve, kind="fist", s=1.0):
    d = math.hypot(x1 - x0, y1 - y0) or 1; ux, uy = (x1 - x0) / d, (y1 - y0) / d; nx, ny = -uy, ux
    c.line([(x0, y0), (x1, y1)], OUT, 122 * s); c.line([(x0, y0), (x1, y1)], SKIN, 106 * s)
    xs, ys = x0 + ux * d * 0.42, y0 + uy * d * 0.42
    q = [(x0 + nx * 95 * s, y0 + ny * 95 * s), (xs + nx * 88 * s, ys + ny * 88 * s), (xs - nx * 88 * s, ys - ny * 88 * s), (x0 - nx * 95 * s, y0 - ny * 95 * s)]
    if sleeve: c.poly(q, sleeve, 8 * s)
    if kind == "fist":
        c.ell(x1, y1, 92 * s, 88 * s, SKIN, 8 * s)
        for k in (-1.5, -0.5, 0.5, 1.5): c.ell(x1 + ux * 62 * s + nx * k * 40 * s, y1 + uy * 62 * s + ny * k * 40 * s, 34 * s, 25 * s, SKIN, 7 * s)
        c.ell(x1 + ux * 8 * s, y1 + uy * 8 * s, 56 * s, 52 * s, SKIN)
        c.line([(x1 - ux * 20 * s + nx * 30 * s, y1 - uy * 20 * s + ny * 30 * s), (x1 + ux * 36 * s + nx * 14 * s, y1 + uy * 36 * s + ny * 14 * s)], OUT, 7 * s)
    elif kind == "palm":
        for w, col in ((52, OUT), (38, SKIN)):
            for k in (-1.5, -0.5, 0.5, 1.5): finger(c, x1 + nx * k * 42 * s, y1 + ny * k * 42 * s, x1 + ux * 165 * s + nx * k * 50 * s, y1 + uy * 165 * s + ny * k * 50 * s, col, w * s)
            finger(c, x1 - ux * 30 * s + nx * 60 * s, y1 - uy * 30 * s + ny * 60 * s, x1 + ux * 60 * s + nx * 130 * s, y1 + uy * 60 * s + ny * 130 * s, col, w * s)
        c.ell(x1, y1, 95 * s, 92 * s, SKIN, 8 * s); c.ell(x1 + ux * 40 * s, y1 + uy * 40 * s, 78 * s, 78 * s, SKIN)
    elif kind == "snap":
        c.ell(x1, y1, 88 * s, 84 * s, SKIN, 8 * s)
        for w, col in ((52, OUT), (38, SKIN)):
            finger(c, x1, y1, x1 + ux * 70 * s - 30 * s, y1 - 150 * s, col, w * s); finger(c, x1, y1, x1 + ux * 70 * s + 30 * s, y1 - 140 * s, col, w * s)
        c.ell(x1, y1, 72 * s, 68 * s, SKIN)
TEALS, ORG = TEAL, (240, 130, 40)
def mirror(c, x, y, s, fn):
    """draw one character (fn(canvas, x, y, s)) flipped left-right, for arms that point to the left."""
    w = int(1100 * s); h = int(1000 * s); q = Canvas((0, 0, 0, 0), size=(w, h), mode="RGBA"); n = len(world.HEADS); fn(q, w / 2, h - 40 * s, s)
    for k in range(n, len(world.HEADS)): _, tp, s_, r = world.HEADS[k]; world.HEADS[k] = (x, tp + y - (h - 40 * s), s_, r)
    im = q.img.transpose(Image.FLIP_LEFT_RIGHT); c.img.paste(im, (int((x - w / 2) * SS), int((y - h + 40 * s) * SS)), im); c.d = ImageDraw.Draw(c.img)
def shake_step(c, k, u):
    """k-th move of the handshake, u = 0..1 progress of the move."""
    h = math.sin(clamp(u * 1.6) * math.pi / 2)
    if k == 0: arm(c, -80, 700, lerp(420, 858, h), 560, TEALS); arm(c, 2000, 700, lerp(1500, 1062, h), 560, ORG)
    elif k == 1:       # elbows
        for sx, col in ((-1, TEALS), (1, ORG)):
            ex, ey = 960 + sx * lerp(420, 62, h), 640
            arm(c, 960 + sx * 1000, 1000, ex, ey, col, "none"); arm(c, ex, ey, ex + sx * 230, 270, None, "fist", 0.86); c.ell(ex, ey, 58, 58, OUT); c.ell(ex, ey, 51, 51, SKIN)
    elif k in (2, 3): y = 420 if k == 2 else 620; arm(c, -80, 980, lerp(430, 830, h), y, TEALS, "palm"); arm(c, 2000, 980, lerp(1490, 1090, h), y - 10, ORG, "palm")
    else: arm(c, -80, 900, 640, 560, TEALS, "snap"); arm(c, 2000, 900, 1280, 560, ORG, "snap")
    if u > 0.45 and k < 4: star_x(c, 960, [540, 640, 380, 580][k], 130 * pop(u, 0.45, 0.25), (255, 235, 90), 8, 6)
    if k == 4 and u > 0.2:
        for x in (640, 1280): star_x(c, x, 380, 80 * pop(u, 0.2, 0.2), (255, 235, 90), 8, 6)

def head_map(c, x, y, s, a=0.0, b=0.0):
    """head in profile with two glowing brain areas: names / learned movements."""
    c.poly([(x - 190 * s, y + 330 * s), (x - 170 * s, y + 120 * s), (x - 260 * s, y - 40 * s), (x - 240 * s, y - 230 * s), (x - 90 * s, y - 350 * s), (x + 110 * s, y - 340 * s),
            (x + 230 * s, y - 220 * s), (x + 245 * s, y - 60 * s), (x + 300 * s, y + 50 * s), (x + 235 * s, y + 80 * s), (x + 235 * s, y + 190 * s), (x + 110 * s, y + 225 * s), (x + 110 * s, y + 330 * s)], SKIN, 9 * s)
    c.ell(x - 10 * s, y - 130 * s, 205 * s, 160 * s, (245, 165, 180), 8 * s)
    for k in range(4): c.d.arc([v * SS for v in (x - 170 * s + k * 80 * s, y - 240 * s, x - 60 * s + k * 80 * s, y - 60 * s)], 200, 350, fill=(205, 110, 130), width=int(9 * s * SS))
    if a > 0: c.ell(x + 90 * s, y - 90 * s, 74 * s * a, 48 * s * a, (70, 150, 235), 6 * s)
    if b > 0: c.ell(x - 130 * s, y - 40 * s, 66 * s * b, 48 * s * b, (250, 180, 40), 6 * s)

def tune_note(c, x, y, s=1.0, col=(255, 235, 150)):
    c.line([(x + 15 * s, y), (x + 15 * s, y - 72 * s), (x + 48 * s, y - 54 * s)], col, 8 * s); c.ell(x, y, 19 * s, 14 * s, col)
def tunes(c, t, x, y, n=5, up=330, col=(255, 235, 150)):
    for k in range(n):
        u = (t * 0.33 + k / n) % 1.0
        tune_note(c, x + math.sin(u * 7 + k) * 60 + (k - n / 2) * 60, y - u * up, 1.1 * math.sin(math.pi * u) + 0.05, col)
def hug(c, x, y, s, t, mum="cry", boy="cry"):
    mama(c, x + 118 * s, y, s, t, face=mum); aibek(c, x - 60 * s, y, s * 0.93, t, face=boy)
    X = lambda a: x + a * s; Y = lambda b: y + b * s
    c.limb((X(60), Y(-500)), (X(-130), Y(-430)), s, 26); c.ell(X(-134), Y(-430), 22 * s, 22 * s, SKIN, 6 * s)
def odd_shoes(c, x, y, s):
    """mother ran out in one slipper and one of father's boots."""
    c.rect(x + 8 * s, y - 125 * s, x + 62 * s, y - 14 * s, (60, 45, 38), 6 * s, r=8 * s); c.rect(x + 6 * s, y - 34 * s, x + 88 * s, y + 4 * s, (60, 45, 38), 6 * s, r=12 * s)
    c.ell(x - 38 * s, y - 14 * s, 44 * s, 19 * s, (240, 130, 170), 6 * s)
def sneaker(c, x, y, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang); R = lambda a, b: (x + (a * ca - b * sa) * s, y + (a * sa + b * ca) * s)
    c.poly([R(-80, -50), R(-20, -50), R(20, -15), R(85, 0), R(90, 28), R(-85, 28)], WHITE, 6 * s); c.poly([R(-85, 20), R(90, 20), R(90, 42), R(-85, 42)], (220, 60, 60), 5 * s)
    c.line([R(-15, -35), R(10, -28)], OUT, 5 * s); c.line([R(0, -22), R(26, -14)], OUT, 5 * s)
def apple(c, x, y, s=1.0):
    c.ell(x, y, 30 * s, 28 * s, (215, 50, 50), 5 * s); c.line([(x, y - 26 * s), (x + 6 * s, y - 42 * s)], OUT, 5 * s)
def flock(c, t, x, y, n=6, seed=2):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(-2.7, -0.4); v = rng.uniform(260, 460); px = x + rng.uniform(-60, 60) + math.cos(a) * v * t; py = y + math.sin(a) * v * t; w = math.sin(t * 20 + k) * 26
        c.ell(px, py, 24, 14, (165, 170, 190), 4); c.line([(px - 34, py - w), (px, py - 6), (px + 34, py - w)], (120, 125, 150), 9)
