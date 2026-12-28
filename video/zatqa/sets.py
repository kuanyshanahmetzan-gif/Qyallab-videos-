"""New places of «Егер кез келген затқа айнала алсаң ше?»"""
from things import *   # noqa
import places as P
from places import room, texture, tree, clouds_real, full, base, rgb

SHN = "ҚиялLab"
def onto(im, fn):
    """bake live drawings (toys, people) into a background picture"""
    c = Canvas((0, 0, 0)); use(c, im); c.amb = None; T = Q.STATE.get('T', 0); Q.STATE.update(T=1.0, role=None); fn(c); Q.STATE['T'] = T; world.HEADS.clear(); world.BUBBLES.clear(); return c.img
def tint(im, col, k=1.0): return Image.blend(im, ImageChops.multiply(im, Image.new('RGB', im.size, col)), k)
def awning(A, x0, x1, y, h, c0, c1=(250, 248, 240), n=10):
    w = (x1 - x0) / n
    for i in range(n): X = x0 + i * w; q = c1 if i % 2 else c0; A.solid([(X + 8, y), (X + w + 8 * (i < n - 1), y), (X + w, y + h), (X, y + h)], q, 6, ow=3); A.ball(X + w / 2, y + h, w / 2, 20, q, 3)

@disk
def hookroom():
    A = room((255, 226, 170), (250, 206, 146), (190, 126, 84), (152, 94, 62), 740, 170, 3); [A.line([(x, 0), (x, 712)], (246, 212, 152), 16) for x in range(60, 1920, 120)]
    A.box(660, 90, 1260, 400, (170, 40, 56), 8, 5); A.box(684, 114, 1236, 376, None or (206, 60, 66), 4, 3)
    for k in range(3): x = 780 + k * 180; A.solid([(x, 140), (x + 74, 245), (x, 350), (x - 74, 245)], (250, 206, 90), 5, ow=3); A.solid([(x, 176), (x + 46, 245), (x, 314), (x - 46, 245)], (170, 40, 56), 4, ow=2.5); [A.line(spline([(x, 290), (x + d * 6, 240), (x + d * 26, 214), (x + d * 36, 232), (x + d * 24, 244)], 6, False), (250, 226, 150), 6) for d in (-1, 1)]
    P.light_spr if False else None
    A.box(60, 150, 400, 520, (250, 250, 246), 6, 4); A.solid([(80, 170), (380, 170), (380, 500), (80, 500)], ((120, 190, 240), (222, 242, 252)), 5, ow=2); A.box(222, 170, 238, 500, (250, 250, 246), 0, 2); [A.solid(spline([(x0, 130), (x0 + d * 110, 130), (x0 + d * 60, 360), (x0 + d * 96, 580), (x0, 580)], 6), (90, 160, 150), 16, ow=4) for x0, d in ((30, 1), (430, -1))]; A.box(10, 118, 450, 136, (150, 100, 62), 4, 3, 7)
    A.box(1580, 430, 1860, 740, (176, 116, 70), 10, 4); [A.box(1600, 452 + k * 94, 1840, 530 + k * 94, (198, 136, 84), 5, 3) for k in range(3)]; [A.ell(1720, 492 + k * 94, 9, 9, (250, 214, 90), 3) for k in range(3)]; A.solid([(1660, 430), (1676, 350), (1764, 350), (1780, 430)], (222, 110, 80), 8, ow=4); [A.solid(spline([(1720, 356), (1720 + a, 300 - b), (1720 + a * 1.7, 200 - b), (1720 + a * .5, 270 - b)], 6), (84, 160, 84), 6, ow=3) for a, b in ((-60, 0), (56, 10), (-14, 60), (26, 50))]
    A.ell(960, 960, 800, 110, (60, 110, 150), 5); A.ell(960, 958, 730, 92, (80, 140, 180), 4); A.ell(960, 956, 610, 70, (60, 110, 150), 3); return rgb(A)
@disk
def treetop():
    A = base(full([(0, (70, 156, 230)), (1, (206, 236, 250))])); clouds_real(A, 40, 520, 9, .95); mountains(A, 860, 'day'); rng = random.Random(4)
    for i in range(16): x = i * 130 - 30; h = rng.uniform(100, 200); A.box(x, 1000 - h, x + 112, 1080, rng.choice([(226, 206, 176), (206, 212, 222), (240, 220, 180)]), 6, 3); [A.box(x + 14 + a * 32, 1014 - h + b * 36, x + 32 + a * 32, 1036 - h + b * 36, (130, 170, 200), 2, 2) for a in range(3) for b in range(4)]
    return rgb(A)
@disk
def skyhigh():
    A = base(full([(0, (40, 116, 206)), (1, (170, 216, 246))])); clouds_real(A, 60, 1000, 21, .95, cover=.42); return rgb(A)
@disk
def crown():
    """tree top from the front, for sitting in"""
    A = Art(1500, 760, SS, 750, 200); A.solid(tube([(0, 560), (-10, 200)], [70, 46]), (130, 84, 50), 16, ow=6); rng = random.Random(6)
    for x, y, r in ((-430, 330, 200), (430, 330, 200), (-220, 230, 210), (230, 220, 214), (0, 330, 250), (-560, 420, 140), (570, 420, 140)): A.ball(x, y, r, r * .86, (64, 150, 66), 6, 40)
    for _ in range(60): x, y = rng.uniform(-540, 540), rng.uniform(120, 480); A.ball(x, y, rng.uniform(26, 60), rng.uniform(20, 40), rng.choice([(90, 176, 80), (108, 192, 92), (76, 162, 72)]), 0)
    return A.img
def _wallstreet(A, wall, y=780):
    A.box(-10, -10, 1930, y, wall, 0, 0); d = tuple(int(v * .93) for v in wall); [A.line([(0, j * 60), (1920, j * 60)], d, 3) for j in range(14)]; [A.line([(i * 140 + (70 if j % 2 else 0), j * 60), (i * 140 + (70 if j % 2 else 0), j * 60 + 60)], d, 3) for j in range(13) for i in range(15)]
    A.box(-10, y, 1930, 1080, (196, 194, 200), 0, 3); [A.line([(960 + (i * 170 - 960) * .8, y), (960 + (i * 170 - 960) * 1.5, 1080)], (170, 168, 176), 3) for i in range(-6, 20)]; [A.line([(0, q), (1920, q)], (170, 168, 176), 3) for q in (y + 60, y + 150)]
@disk
def bikeshop():
    A = base(full([(0, (0, 0, 0)), (1, (0, 0, 0))])); _wallstreet(A, (240, 206, 160)); A.box(380, 60, 1540, 190, (40, 110, 190), 10, 6, 18); A.text(960, 126, "ВЕЛОСИПЕД ДҮКЕНІ", 82, (255, 240, 150)); awning(A, 420, 1500, 200, 70, (226, 70, 64), n=12); A.box(440, 300, 1480, 740, (250, 250, 246), 8, 6); A.solid([(464, 324), (1456, 324), (1456, 716), (464, 716)], ((196, 230, 246), (150, 200, 226)), 6, ow=3); A.box(464, 660, 1456, 716, (206, 150, 96), 4, 3)
    x, y = 940, 560                  # the bicycle of his dreams
    for d in (-1, 1): A.ell(x + d * 150, y, 96, 96, None or (60, 60, 70), 0); A.ell(x + d * 150, y, 82, 82, (176, 216, 236), 0); [A.line([(x + d * 150, y), (x + d * 150 + math.cos(a) * 82, y + math.sin(a) * 82)], (150, 156, 170), 2.5) for a in np.linspace(0, 6.28, 14)]; A.ell(x + d * 150, y, 12, 12, (60, 60, 70), 0)
    for w, q in ((24, INK), (14, (236, 50, 60))): A.line([(x - 150, y), (x - 60, y - 130), (x + 90, y - 130), (x + 150, y)], q, w); A.line([(x - 60, y - 130), (x + 6, y), (x - 150, y)], q, w); A.line([(x + 6, y), (x + 96, y - 128)], q, w); A.line([(x + 96, y - 130), (x + 80, y - 196)], q, w)
    A.line([(x + 80, y - 196), (x + 140, y - 206)], INK, 14); A.box(x - 110, y - 164, x - 24, y - 146, (50, 44, 50), 4, 3, 8); A.ell(x + 6, y, 24, 24, (250, 206, 70), 5)
    A.box(1190, 410, 1430, 510, (255, 236, 90), 6, 5, 12); A.text(1310, 460, "90 000 ₸", 46, (200, 40, 40)); A.solid([(500, 340), (600, 340), (500, 520)], (226, 246, 254), 0, ow=0)
    A.box(1610, 250, 1840, 780, (96, 150, 120), 10, 5); A.box(1640, 290, 1810, 560, ((206, 232, 244), (150, 196, 214)), 5, 4); A.ell(1650, 610, 10, 10, (250, 214, 90), 3); tree(A, 190, 790, 1.15, 5); return rgb(A)
def _goods(A, x0, x1, y, seed, hmax=96):
    rng = random.Random(seed); x = x0
    while x < x1 - 60:
        k = rng.randrange(4); q = rng.choice([(230, 76, 70), (70, 146, 214), (250, 196, 66), (96, 180, 104), (180, 110, 200), (246, 140, 70)]); w = rng.uniform(44, 64); h = rng.uniform(60, hmax)
        if k == 0: A.box(x, y - h, x + w, y, q, 6, 3, 6); A.box(x + 5, y - h * .7, x + w - 5, y - h * .3, (250, 246, 236), 2, 2)
        elif k == 1: A.box(x + 8, y - h * .8, x + w - 8, y, q, 6, 3, 10); A.box(x + 18, y - h, x + w - 18, y - h * .78, (240, 240, 240), 3, 2.5, 3)
        elif k == 2: A.ball(x + w / 2, y - 26, 26, 26, q, 3); A.line([(x + w / 2, y - 52), (x + w / 2 + 6, y - 64)], (90, 70, 40), 4)
        else: A.solid([(x, y), (x + 6, y - h), (x + w - 6, y - h), (x + w, y)], q, 6, ow=3); A.line([(x + 6, y - h + 12), (x + w - 6, y - h + 12)], (250, 250, 250), 5)
        x += w + 9
@disk
def grocery():
    A = room((246, 240, 220), (232, 222, 196), (214, 200, 184), (184, 168, 152), 760, 0, 12); A.box(560, 30, 1360, 140, (60, 150, 90), 10, 5, 20); A.text(960, 86, "АЗЫҚ-ТҮЛІК", 74, (255, 246, 190))
    for x0, x1 in ((60, 860), (1060, 1860)):
        A.box(x0, 170, x1, 750, (190, 134, 84), 10, 5)
        for j in range(4): A.box(x0 + 14, 186 + j * 138, x1 - 14, 318 + j * 138, (150, 100, 60), 8, 3); _goods(A, x0 + 26, x1 - 20, 316 + j * 138, x0 + j)
    A.box(880, 230, 1040, 750, (180, 214, 236), 8, 4); [A.box(894, 250 + j * 122, 1026, 356 + j * 122, (226, 244, 252), 4, 2.5) for j in range(4)]; [_goods(A, 900, 1080, 354 + j * 122, 40 + j, 70) for j in range(4)]; return rgb(A)
@disk
def tillbox():
    """inside the till"""
    A = base(full([(0, (38, 34, 46)), (1, (18, 16, 26))])); A.box(60, 200, 1860, 1040, (56, 52, 68), 14, 6, 20); [A.box(90 + i * 590, 240, 650 + i * 590, 1010, (34, 31, 44), 20, 5, 14) for i in range(3)]; rng = random.Random(3)
    for _ in range(26): x, y = rng.uniform(1310, 1790), rng.uniform(880, 990); A.ell(x, y, 42, 20, (166, 124, 50), 4); A.ell(x, y - 4, 32, 13, (206, 160, 70))
    A.solid([(120, 206), (1800, 206), (1800, 216), (120, 216)], (255, 226, 150), 0, ow=0); A.solid([(260, 216), (1660, 216), (1960, 1040), (-40, 1040)], (90, 80, 84), 0, ow=0) if False else None; return rgb(A)
@disk
def toihall():
    im = P.palace_hall(); A = base(im.convert('RGBA') if im.mode != 'RGBA' else im) if False else Art(1920, 1080, SS); A.img = im.convert('RGBA').resize((A.w, A.h)); A.d = ImageDraw.Draw(A.img)
    A.box(500, 612, 1420, 720, (170, 40, 60), 10, 5); [A.solid([(540 + k * 88, 640), (566 + k * 88, 666), (540 + k * 88, 692), (514 + k * 88, 666)], (250, 206, 90), 4, ow=2.5) for k in range(11)]; A.box(470, 590, 1450, 624, (190, 130, 80), 8, 5)
    A.box(640, 214, 1280, 330, (200, 40, 60), 10, 5, 20); A.text(960, 272, "ТОЙ ҚҰТТЫ БОЛСЫН!", 50, (255, 236, 150)); rng = random.Random(2)
    for i in range(44): t_ = i / 43; x = 40 + t_ * 1840; y = 70 + 60 * math.sin(math.pi * ((t_ * 4) % 1)); A.ell(x, y, 13, 16, rng.choice([(250, 90, 90), (255, 210, 70), (110, 210, 150), (110, 180, 250), (240, 140, 220)]), 3)
    for x, q in ((350, (240, 90, 110)), (400, (250, 200, 70)), (1520, (100, 180, 240)), (1570, (240, 90, 110))): A.line([(x, 560), (x + 6, 420)], (150, 150, 160), 3); A.ball(x, 380, 42, 52, q, 4)
    return rgb(A)
@disk
def toihana():
    """wedding hall at night, from the street"""
    A = base(full([(0, (24, 26, 66)), (.7, (90, 66, 120)), (1, (90, 66, 120))])); stars(A, 90, 300); mountains(A, 560, 'night'); A.box(-10, 780, 1930, 1080, (74, 74, 96), 0, 4)
    [A.box(x, y, x + w, 780, (54, 56, 96), 6, 4) for x, y, w in ((-20, 420, 250), (1690, 380, 260))]; [A.box(x + a * 56, y + b * 60, x + 32 + a * 56, y + 34 + b * 60, (255, 214, 120) if (a * 3 + b) % 4 == 0 else (80, 84, 130), 2, 2) for x, y in ((6, 450), (1716, 412)) for a in range(4) for b in range(5)]
    A.box(260, 250, 1660, 780, ((250, 226, 176), (232, 196, 140)), 14, 6); A.box(230, 210, 1690, 262, (190, 50, 70), 8, 5); [A.box(330 + k * 180, 330, 430 + k * 180, 560, ((255, 240, 170), (255, 206, 110)), 6, 5, 40) for k in (0, 1, 5, 6)]; [A.box(300 + k * 440, 300, 330 + k * 440, 780, (255, 250, 236), 6, 4) for k in (0, 1, 2, 3)] 
    A.box(790, 400, 1130, 780, (150, 40, 60), 8, 6); A.solid([(810, 420), (1110, 420), (1110, 780), (810, 780)], ((255, 244, 190), (255, 214, 130)), 4, ow=4); A.box(620, 70, 1300, 206, (200, 36, 60), 12, 6, 30); A.text(960, 138, "ТОЙХАНА", 112, (255, 236, 130)); A.glow(960, 138, 620, (255, 180, 100), .5); A.glow(960, 620, 460, (255, 220, 140), .5)
    A.solid([(860, 780), (1060, 780), (1240, 1080), (680, 1080)], (190, 40, 60), 6, ow=5); [A.line([(860 - k * 60 + 0, 780 + k * 100), (1060 + k * 60, 780 + k * 100)], (160, 30, 50), 3) for k in (1, 2)]
    for i in range(38): t_ = i / 37; x = 260 + t_ * 1400; A.glow(x, 290 + 26 * math.sin(math.pi * ((t_ * 5) % 1)), 34, (255, 230, 130), .9); A.ell(x, 290 + 26 * math.sin(math.pi * ((t_ * 5) % 1)), 8, 9, (255, 240, 170), 2)
    return rgb(A)
@disk
def houses(m='eve'):
    """rows of identical houses"""
    A = base(full(SKY[m])); stars(A) if m == 'night' else None; mountains(A, 520, m); li = .45 if m != 'morning' else 0
    for k in range(7): panel(A, -90 + k * 300, 330, 180 + k * 300, 640, m, 4, 5, 4, li, (206, 196, 190), glow=False)
    ground(A, 640, (96, 96, 104), (128, 126, 130), m)
    for k in range(4): panel(A, -70 + k * 530, 110, 390 + k * 530, 800, m, 3, 5, 5, li, (222, 204, 176))
    ground(A, 800, (90, 92, 100), (122, 120, 126), m); [tree(A, 425 + k * 530, 830, .8, 7, LIT[m][0][1] * .85) for k in range(4)]; A.box(-10, 796, 1930, 812, tn((190, 188, 186), m), 4, 2.5); return rgb(A)
@disk
def hotroad():
    A = base(full([(0, (120, 190, 236)), (.6, (255, 236, 190)), (1, (255, 236, 190))])); mountains(A, 560, 'day'); rng = random.Random(8); A.glow(1560, 170, 520, (255, 240, 160), 1); A.ell(1560, 170, 88, 88, (255, 224, 90), 5)
    for i in range(12): x = i * 176 - 40; h = rng.uniform(120, 260); A.box(x, 640 - h, x + 150, 650, rng.choice([(236, 208, 164), (222, 200, 190), (240, 220, 170)]), 6, 3); [A.box(x + 16 + a * 44, 660 - h + b * 46, x + 42 + a * 44, 686 - h + b * 46, (150, 180, 200), 2, 2) for a in range(3) for b in range(4) if 690 - h + b * 46 < 640]
    A.box(-10, 640, 1930, 740, (222, 196, 130), 0, 4); [tree(A, x, 700, .62, x) for x in (120, 520, 980, 1420, 1820)]; A.box(-10, 730, 1930, 780, (214, 208, 196), 4, 4); texture(A, [(0, 780), (1920, 780), (1920, 1080), (0, 1080)], (112, 106, 108), (138, 130, 128), 18, 5); [A.box(k * 340 + 30, 990, k * 340 + 220, 1010, (250, 246, 220), 0, 0) for k in range(6)]; return rgb(A)
SHX, SHY = [150 + 178 * k for k in range(10)], (300, 500, 700)       # bears on the shelves
def _shelves(A, y0=120, y1=740):
    A.box(40, y0, 1880, y1, (196, 128, 74), 10, 6, 10); [A.box(66, y - 172, 1854, y, (236, 184, 128), 12, 4) for y in SHY]; [A.box(56, y, 1864, y + 24, (170, 104, 58), 6, 4) for y in SHY]
@disk
def toyshop(k=0):
    """k 0: shelves full of bears; 1: the middle of the lower two shelves is empty (for live toys); 2: bears + rabbit's upper shelf free"""
    A = room((255, 214, 226), (250, 196, 212), (250, 220, 150), (236, 196, 120), 760, 0, 5); [A.box(960 + (i - 7) * 170, 764 + 0, 960 + (i - 7) * 170 + 84, 1080, (244, 206, 132), 0, 0) for i in range(14)]; _shelves(A); A.box(560, 16, 1360, 112, (70, 120, 220), 10, 5, 22); A.text(960, 66, "ОЙЫНШЫҚ ДҮКЕНІ", 66, (255, 240, 130))
    def f(c):
        for j, y in enumerate(SHY):
            for i, x in enumerate(SHX):
                if k == 1 and j == 1 and 3 <= i <= 6 or k == 2 and j == 0 and 6 <= i <= 8 or k == 2 and j == 1 and 3 <= i <= 5: continue
                if (i * 3 + j) % 11 == 10: dino(c, x, y, .42)
                else: bear(c, x, y, .5, shadow=False)
    return onto(rgb(A), f)
@disk
def toynight(k=2):
    im = tint(toyshop(k).convert('RGB'), (78, 92, 176), .94); A = Art(1920, 1080, SS); A.img = im.convert('RGBA'); A.d = ImageDraw.Draw(A.img); m = Image.new('L', A.img.size, 0); ImageDraw.Draw(m).polygon([(v * SS, w * SS) for v, w in ((1000, -10), (1420, -10), (1000, 1090), (240, 1090))], fill=74); m = m.filter(ImageFilter.GaussianBlur(26 * SS)); A.img.paste(Image.new('RGBA', A.img.size, (190, 214, 255, 255)), (0, 0), m); return rgb(A)
@disk
def toyclose(night=False, empty=False):
    """near view of one shelf (bears far bigger)"""
    A = room((236, 184, 128), (226, 170, 112), (170, 104, 58), (140, 84, 46), 800, 0, 6); A.box(-20, 800, 1940, 870, (176, 108, 60), 10, 6); A.box(-20, 870, 1940, 1080, (226, 170, 112), 0, 5); A.box(-20, -20, 1940, 60, (176, 108, 60), 10, 6); [A.line([(x, 60), (x, 800)], (214, 156, 100), 4) for x in range(120, 1920, 240)]
    im = onto(rgb(A), lambda c: None if empty else [bear(c, x, 808, 1.08, shadow=False) for x in (150, 1500, 1830)]); return tint(im.convert('RGB'), (78, 92, 176), .94) if night else im
@disk
def toyfront():
    A = base(full([(0, (0, 0, 0)), (1, (0, 0, 0))])); _wallstreet(A, (250, 200, 210)); A.box(300, 40, 1300, 176, (70, 120, 220), 10, 6, 24); A.text(800, 110, "ОЙЫНШЫҚ ДҮКЕНІ", 82, (255, 240, 130)); awning(A, 320, 1280, 190, 70, (250, 196, 60), n=12); A.box(330, 300, 1270, 740, (250, 250, 246), 8, 6); A.solid([(354, 324), (1246, 324), (1246, 716), (354, 716)], ((255, 236, 200), (250, 214, 160)), 6, ow=3); A.box(354, 690, 1246, 716, (190, 130, 80), 4, 3); A.box(1420, 220, 1700, 780, (80, 170, 150), 10, 6); A.box(1454, 260, 1666, 560, ((255, 240, 206), (240, 206, 160)), 5, 4); A.ell(1650, 620, 12, 12, (250, 214, 90), 3); A.box(1484, 590, 1636, 650, (250, 250, 240), 4, 3, 8); A.text(1560, 620, "АШЫҚ", 34, (40, 140, 80))
    return onto(rgb(A), lambda c: ([bear(c, 450 + k * 175, 692, .6, shadow=False) for k in (0, 1, 3)], dino(c, 800, 692, .55), bear(c, 1150, 692, .6, shadow=False)))
@disk
def corner(night=True):
    """quiet corner of the hall with an umbrella stand"""
    A = room((92, 84, 130), (74, 68, 110), (84, 60, 78), (60, 42, 60), 800, 150, 8); A.solid([(-10, -10), (700, -10), (700, 800), (-10, 1090)], (66, 60, 98), 0, ow=0); A.line([(700, 0), (700, 800)], (50, 44, 78), 6); A.line([(700, 800), (-10, 1090)], (50, 44, 78), 6); A.box(1420, 160, 1700, 420, (150, 100, 62), 8, 5); A.box(1444, 184, 1676, 396, (150, 190, 214), 4, 3); A.ball(1560, 300, 42, 42, (246, 197, 154), 3); A.solid([(1510, 396), (1520, 350), (1600, 350), (1610, 396)], (9, 142, 149), 4, ow=3); A.solid(spline([(1514, 288), (1530, 250), (1590, 250), (1606, 288)], 6), YEL, 4, ow=3)
    A.box(800, 208, 1240, 236, (120, 80, 54), 5, 4); [A.box(x - 7, 226, x + 7, 262, (200, 190, 160), 3, 3) for x in (860, 960, 1060, 1180)]; A.solid(spline([(1130, 262), (1230, 262), (1250, 600), (1110, 600)], 6), (120, 60, 80), 16, ow=5); A.ell(960, 950, 560, 74, (120, 60, 84), 5); A.ell(960, 948, 500, 58, (146, 78, 100), 3); return rgb(A)
# ---------------------------------------------------------------- moving and front things
def truck(c, x, y, s=1.0, t=0, open_=0.0, move=1.0, flip=False):
    """toy van; (x, y) = middle on the road, drives right; its back door is on the left"""
    def f(c, x, y):
        c.rect(x - 330, y - 340, x + 130, y - 60, (250, 170, 60), 8, r=16); c.rect(x - 330, y - 110, x + 130, y - 60, (240, 90, 90), 6); c.poly([(x + 130, y - 270), (x + 240, y - 270), (x + 300, y - 170), (x + 340, y - 150), (x + 340, y - 60), (x + 130, y - 60)], (90, 170, 230), 8); c.poly([(x + 156, y - 250), (x + 230, y - 250), (x + 276, y - 172), (x + 156, y - 172)], (206, 238, 252), 6); c.text(x - 100, y - 236, "ОЙЫНШЫҚ", 66, (200, 40, 60), 0, path=FB); c.text(x - 100, y - 164, "тасымалы", 40, (110, 60, 30), path=FB); c.ell(x + 326, y - 112, 14, 18, (255, 244, 170), 4)
    j = math.sin(t * 34) * 3 * s * move; put(c, 'truck', 760, 420, 380, 390, f, x, y + j, s, 0, flip); d = -1 if flip else 1
    for wx in (-200, 220): c.ell(x + d * wx * s, y - 46 * s, 58 * s, 58 * s, (44, 42, 50), 6 * s); c.ell(x + d * wx * s, y - 46 * s, 28 * s, 28 * s, (206, 210, 220), 5 * s); a = t * 12 * move; [c.line([(x + d * wx * s, y - 46 * s), (x + d * wx * s + math.cos(a + k * 2.09) * 25 * s, y - 46 * s + math.sin(a + k * 2.09) * 25 * s)], OUT, 5 * s) for k in range(3)]
    if open_: c.poly([(x - d * 330 * s, y - 336 * s), (x - d * (330 + 150 * open_) * s, y - 310 * s), (x - d * (330 + 150 * open_) * s, y - 40 * s), (x - d * 330 * s, y - 66 * s)], (226, 146, 40), 7 * s)
def till(c, x, y, s=1.0, open_=0.0):
    c.rect(x - 150 * s, y - 230 * s, x + 90 * s, y - 130 * s, (70, 76, 96), 6 * s, r=12 * s); c.rect(x - 130 * s, y - 212 * s, x + 70 * s, y - 152 * s, (150, 236, 180), 5 * s); c.text(x - 30 * s, y - 181 * s, "20 000 ₸", 38 * s, (20, 80, 50), path=FB); c.rect(x - 190 * s, y - 130 * s, x + 190 * s, y - 50 * s, (100, 108, 130), 6 * s, r=10 * s); [c.rect(x + (-160 + a * 46) * s, y - (116 - b * 28) * s, x + (-124 + a * 46) * s, y - (96 - b * 28) * s, (236, 238, 244), 3 * s, r=4 * s) for a in range(5) for b in range(2)]
    d = 120 * open_ * s; c.rect(x - 200 * s, y - 50 * s + d * .3, x + 200 * s, y + 30 * s + d * .5, (76, 82, 104), 6 * s, r=8 * s); open_ > .1 and c.poly([(x - 200 * s, y - 50 * s), (x + 200 * s, y - 50 * s), (x + 230 * s, y - 50 * s + d * .5), (x - 230 * s, y - 50 * s + d * .5)], (40, 40, 52), 6 * s)
def drain(c, x, y, s=1.0):
    c.ell(x, y, 330 * s, 120 * s, (84, 86, 96), 8 * s); c.ell(x, y, 290 * s, 98 * s, (20, 20, 28), 6 * s)
    for k in range(-4, 5): h = 96 * math.sqrt(max(0, 1 - (k * 60 / 290) ** 2)); c.line([(x + k * 60 * s, y - h * s), (x + k * 60 * s, y + h * s)], OUT, 26 * s); c.line([(x + k * 60 * s, y - h * s), (x + k * 60 * s, y + h * s)], (140, 144, 156), 15 * s)
def giftbox(c, x, y, s=1.0, front=False, col=(240, 110, 150)):
    """open box; draw front=False, then what is inside, then front=True. (x, y) = middle of the base"""
    if not front: c.poly([(x - 250 * s, y - 250 * s), (x + 250 * s, y - 250 * s), (x + 210 * s, y - 320 * s), (x - 210 * s, y - 320 * s)], tuple(int(v * .55) for v in col), 7 * s); return
    c.rect(x - 250 * s, y - 250 * s, x + 250 * s, y, col, 8 * s, r=8 * s); c.rect(x - 32 * s, y - 246 * s, x + 32 * s, y - 4 * s, (255, 226, 90)); [c.poly([(x + d * 250 * s, y - 250 * s), (x + d * 340 * s, y - 200 * s), (x + d * 330 * s, y - 60 * s), (x + d * 250 * s, y - 110 * s)], tuple(min(255, int(v * 1.12)) for v in col), 6 * s) for d in (-1, 1)]; [c.ell(x + a * s, y - b * s, 15 * s, 15 * s, (255, 200, 216)) for a, b in ((-180, 190), (-110, 80), (120, 170), (190, 60), (-200, 50), (90, 50))]
def bow(c, x, y, s=1.0): [c.poly(spline([(x, y), (x + d * 60 * s, y - 56 * s), (x + d * 104 * s, y - 20 * s), (x + d * 70 * s, y + 30 * s)], 6), (236, 60, 80), 6 * s) for d in (-1, 1)]; [c.poly([(x, y), (x + d * 34 * s, y + 70 * s), (x + d * 66 * s, y + 54 * s)], (206, 40, 62), 5 * s) for d in (-1, 1)]; c.ell(x, y, 22 * s, 22 * s, (250, 110, 120), 5 * s)
def shine(c, t, x=960, y=540, r=900, col=(255, 240, 180), a=.4): lights(c, [(x, y, r, col, a)])
def bird(c, x, y, s, t): w = math.sin(t * 9) * 16 * s; c.line([(x - 30 * s, y - w), (x, y), (x + 30 * s, y - w)], (60, 64, 84), 5 * s)
def birds_(c, t, x=300, y=180, n=5, s=.8, sp=90): [bird(c, (x + k * 74 + t * sp) % 2100 - 80, y + (k % 3) * 34 + 10 * math.sin(t + k), s, t + k * .7) for k in range(n)]
def movecar(c, t, y=840, s=.45, sp=420, x0=-300, col=0, flip=False): X = (x0 + t * sp) % 2700 - 400; lada(c, 1920 - X if flip else X, y, s, flip=flip, t=t)
