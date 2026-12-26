"""Places of «Егер сен ешқашан ұйықтамасаң ше?»: night yard, roofs, bakery, rooms, brain library... Soft light, textures, depth."""
from props import *   # noqa
import places as P
WHITE = (255, 255, 255)
# light of each time of day: (multiplier colour for objects, ambience for characters)
LIT = {'day': ((1, 1, 1), None), 'morning': ((1.0, .96, .9), (255, 246, 232)), 'eve': ((.55, .56, .8), (214, 208, 236)), 'night': ((.40, .44, .72), (184, 190, 238)), 'fog': ((.56, .6, .78), (204, 210, 236)), 'dawn': ((.82, .7, .74), (255, 226, 214))}
def tn(col, m):
    k = LIT[m][0]; return tuple(int(min(255, a * b)) for a, b in zip(col, k))
def amb(m): return LIT[m][1] and tuple(int(v + (255 - v) * (1 - REAL) * .6) for v in LIT[m][1])     # softer coloured light on the characters
SKY = {'day': [(0, (78, 150, 220)), (.65, (206, 232, 246)), (1, (206, 232, 246))], 'morning': [(0, (104, 160, 218)), (.6, (252, 226, 190)), (1, (252, 226, 190))], 'eve': [(0, (22, 26, 70)), (.4, (70, 56, 116)), (.66, (196, 110, 110)), (1, (196, 110, 110))],
       'night': [(0, (6, 9, 32)), (.45, (22, 28, 74)), (.7, (52, 56, 108)), (1, (52, 56, 108))], 'fog': [(0, (40, 50, 92)), (.5, (110, 116, 156)), (.72, (170, 160, 180)), (1, (170, 160, 180))], 'dawn': [(0, (56, 62, 128)), (.36, (178, 104, 140)), (.58, (250, 160, 116)), (.7, (255, 214, 150)), (1, (255, 214, 150))]}
def stars(A, n=130, y1=420, seed=8):
    rng = random.Random(seed)
    for _ in range(n): r = rng.choice([1, 1.2, 1.9]); A.ell(rng.uniform(0, 1920), rng.uniform(0, y1), r, r, (255, 255, 255, rng.randrange(80, 235)))
def moon(A, x, y, s=.36): m = scaled('mc', P.moon_spr(SS), s); A.glow(x, y, 900 * s, (214, 222, 255), .42); A.over(m, int((x - 300 * s) * SS), int((y - 300 * s) * SS))
def mountains(A, y, m, seed=3):
    """snowy Alatau on the horizon"""
    rng = random.Random(seed); pts = [(-20, y)]; x = -20; k = 0
    while x < 1940: x += rng.uniform(70, 130); k += 1; pts.append((x, y - (rng.uniform(150, 250) if k % 2 else rng.uniform(80, 140))))
    base_ = tn((128, 146, 190), m) if m != 'dawn' else (150, 110, 150); snow = tn((236, 240, 252), m) if m != 'dawn' else (255, 206, 196)
    A.solid(pts + [(1960, y + 60), (-20, y + 60)], (base_, tuple(int(v * .8) for v in base_)), 10, ow=0)
    for (x0, y0), (x1, y1), (x2, y2) in zip(pts, pts[1:], pts[2:]):
        if y1 < y0 and y1 < y2 and y1 < y - 140: A.flat([(x1, y1), (x1 + (x2 - x1) * .45, y1 + (y2 - y1) * .45), (x1 + 10, y1 + 34), (x1 - 8, y1 + 22), (x1 + (x0 - x1) * .42, y1 + (y0 - y1) * .42)], snow)
def panel(A, x0, y0, x1, y1, m, seed=0, cols=6, rows=5, lit=.3, wall=(214, 198, 176), entr=True, glow=True):
    """a Soviet panel block: seams, windows with curtains, balconies, an entrance"""
    rng = random.Random(seed); w = tn(wall, m); A.box(x0, y0, x1, y1, (w, tuple(int(v * .8) for v in w)), 14, 3); A.box(x0 - 8, y0 - 14, x1 + 8, y0 + 6, tn((150, 140, 132), m), 4, 2.5)
    cw, rh = (x1 - x0) / cols, (y1 - y0 - 24) / rows; seam = tuple(int(v * .72) for v in w); dark = m in ('eve', 'night', 'fog')
    for j in range(1, rows): A.line([(x0 + 3, y0 + 14 + j * rh), (x1 - 3, y0 + 14 + j * rh)], seam, 2)
    for i in range(1, cols): A.line([(x0 + i * cw, y0 + 8), (x0 + i * cw, y1 - 3)], seam, 1.6)
    for j in range(rows):
        for i in range(cols):
            X, Y = x0 + i * cw + cw * .22, y0 + 20 + j * rh + rh * .14; W_, H_ = cw * .56, rh * .56; on_ = dark and rng.random() < lit
            if entr and j == rows - 1 and i == cols // 2:
                A.box(X - 8, y1 - rh * .86, X + W_ + 8, y1, tn((96, 74, 62), m), 5, 3); A.box(X - 22, y1 - rh * .98, X + W_ + 22, y1 - rh * .86, tn((130, 130, 138), m), 4, 2.5)
                if dark: A.ell(X + W_ / 2, y1 - rh * .8, 7, 5, (255, 236, 170)); A.glow(X + W_ / 2, y1 - rh * .7, rh * .95, (255, 214, 130), .6)
                continue
            g = ((255, 228, 150), (246, 182, 96)) if on_ else (tn((150, 180, 205), m), tn((86, 112, 142), m)); fr = tn((240, 238, 230), m); A.box(X - 4, Y - 4, X + W_ + 4, Y + H_ + 4, fr, 0, 1.6); A.solid([(X, Y), (X + W_, Y), (X + W_, Y + H_), (X, Y + H_)], g, 3, ow=1.2)
            q = rng.random(); cur = rng.choice([(200, 110, 90), (110, 150, 120), (226, 200, 150), (150, 120, 170)]); cur = tuple(int(v * (.95 if on_ else .42)) for v in cur)
            if q < .6: A.flat([(X, Y), (X + W_ * .26, Y), (X + W_ * .16, Y + H_), (X, Y + H_)], cur); A.flat([(X + W_, Y), (X + W_ * .74, Y), (X + W_ * .84, Y + H_), (X + W_, Y + H_)], cur)
            A.line([(X + W_ / 2, Y), (X + W_ / 2, Y + H_)], fr, 2.4)
            if not on_ and q > .5: A.flat([(X + W_ * .56, Y + 2), (X + W_ * .7, Y + 2), (X + W_ * .6, Y + H_ - 2), (X + W_ * .52, Y + H_ - 2)], tuple(min(255, v + 34) for v in g[0]) + (120,))
            if on_ and glow: A.glow(X + W_ / 2, Y + H_ / 2, W_ * 1.5, (255, 206, 120), .32)
            if (i + seed) % 3 == 1 and j < rows - 1: b = tn(rng.choice([(150, 170, 190), (190, 160, 130), (160, 180, 150)]), m); A.box(X - 12, Y + H_ * .62, X + W_ + 12, Y + H_ + rh * .22, b, 5, 2); [A.line([(X - 12 + z * (W_ + 24) / 5, Y + H_ * .64), (X - 12 + z * (W_ + 24) / 5, Y + H_ + rh * .2)], tuple(int(v * .8) for v in b), 1.6) for z in range(1, 5)]
def ground(A, y, c0, c1, m, cell=20, seed=4): texture(A, [(0, y), (1920, y), (1920, 1080), (0, 1080)], tn(c0, m), tn(c1, m), cell, seed)
def cone(A, x, y0, y1, r, col=(255, 222, 140), a=70):
    """light cone of a street lamp + the pool on the ground"""
    g = Art(1920, 1080, SS); g.flat([(x - 16, y0), (x + 16, y0), (x + r, y1), (x - r, y1)], col + (a,)); g.ell(x, y1, r * 1.12, r * .2, col + (int(a * 1.3),)); A.img.alpha_composite(g.img.filter(ImageFilter.GaussianBlur(20 * SS))); A.glow(x, y0, 190, col, .8)
def lamp(A, x, y, h, m, d=1, r=230):
    pc = tn((112, 116, 130), 'day' if m == 'day' else 'eve'); A.box(x - 9, y - h, x + 9, y, pc, 5, 2.5); A.box(x - 20, y - 26, x + 20, y, pc, 4, 2.5); A.solid(tube([(x, y - h + 8), (x + 34 * d, y - h - 34), (x + 104 * d, y - h - 40)], [8, 7, 7]), pc, 3, ow=2.5); A.box(x + 104 * d - 34, y - h - 50, x + 104 * d + 34, y - h - 28, pc, 4, 2.5, 7)
    if m in ('eve', 'night', 'fog'): A.ell(x + 104 * d, y - h - 24, 28, 9, (255, 244, 196)); cone(A, x + 104 * d, y - h - 20, y + 40, r)
def fogband(A, y0, y1, a=.5, seed=6, col=(214, 216, 232)): P.clouds_real(A, y0, y1, seed, a, col, .34)
@disk
def yard(m='night'):
    """the courtyard between panel blocks: playground, garages with a goal, a lamp"""
    A = base(full(SKY[m])); m in ('night', 'eve') and stars(A); m == 'night' and moon(A, 1010, 130, .22); P.clouds_real(A, 20, 330, 12, .3 if m in ('night', 'eve') else .8, tn((210, 205, 235), m) if m != 'dawn' else (255, 190, 170), .5); mountains(A, 500, m)
    li = {'eve': .62, 'night': .1, 'fog': .06}.get(m, 0); panel(A, -60, 130, 560, 720, m, 3, 7, 5, li, (218, 200, 172)); panel(A, 1330, 90, 2000, 720, m, 5, 7, 5, li, (196, 204, 214)); panel(A, 660, 330, 1240, 690, m, 8, 8, 4, li, (224, 206, 180), glow=False)
    [tree(A, x, 742, s, x, LIT[m][0][1] * .8) for x, s in ((600, .95), (1290, 1.0))]; ground(A, 716, (96, 96, 104), (128, 126, 130), m); A.box(-10, 712, 1930, 730, tn((190, 188, 186), m), 4, 2); texture(A, [(0, 732), (520, 732), (330, 860), (0, 880)], tn((66, 118, 58), m), tn((104, 158, 78), m), 20, 6)
    for x, c_ in ((900, (150, 84, 66)), (1075, (92, 128, 110)), (1250, (140, 140, 150))): A.box(x - 84, 588, x + 84, 740, tn(c_, m), 9, 3); A.box(x - 62, 612, x + 62, 738, tuple(int(v * .82) for v in tn(c_, m)), 5, 2.5); A.box(x - 92, 574, x + 92, 594, tn((104, 100, 104), m), 4, 2.5)
    r = tn((226, 80, 64), m); b = tn((70, 130, 200), m); [A.solid(tube([(x, 800), (x + d * 40, 600)], [7, 7]), b, 3, ow=2.5) for x, d in ((60, 1), (140, -1), (320, 1), (400, -1))]; A.solid(tube([(98, 602), (362, 602)], [8, 8]), r, 3, ow=2.5); [A.line([(x, 606), (x, 736)], tn((180, 180, 190), m), 3) for x in (170, 214, 256, 300)]; [A.box(x, 734, x + 58, 746, r, 3, 2.5) for x in (163, 250)]
    A.box(460, 800, 660, 818, tn((176, 122, 74), m), 4, 3); A.box(460, 752, 660, 772, tn((176, 122, 74), m), 4, 3); [A.box(x, 752, x + 12, 850, tn((90, 92, 104), m), 3, 2.5) for x in (482, 626)]
    lamp(A, 1500, 860, 560, m, -1, 300); rng = random.Random(2)
    for x, y, w in ((760, 980, 200), (1720, 940, 150)): A.ell(x, y, w, 22, tuple(int(v * .7) for v in tn((90, 100, 130), m))); A.ell(x - 10, y - 3, w * .86, 14, tuple(min(255, int(v * 1.0)) for v in SKY[m][1][1]))
    [A.ell(rng.uniform(0, 1920), rng.uniform(780, 1070), 7, 3, tn(rng.choice([(222, 160, 60), (200, 110, 50), (180, 150, 70)]), m)) for _ in range(46)]
    if m == 'fog': fogband(A, 480, 860, .75); fogband(A, 640, 1080, .5, 9)
    if m == 'dawn': A.glow(960, 560, 900, (255, 206, 140), .4)
    return rgb(A)
def roofs_mid(A, m, y=720, seed=4):
    rng = random.Random(seed); x = -40
    while x < 1960: w = rng.uniform(240, 380); h = rng.uniform(90, 230); panel(A, x, y - h, x + w - 16, y + 260, m, int(x) + 50, 5, 4, {'night': .07, 'eve': .3}.get(m, 0), rng.choice([(206, 190, 170), (180, 186, 200), (214, 184, 150)]), False); A.box(x + w * .2, y - h - 54, x + w * .42, y - h, tn((150, 130, 118), m), 5, 2.5); A.line([(x + w * .7, y - h), (x + w * .7, y - h - 90)], tn((90, 90, 104), m), 3); [A.line([(x + w * .7 - 26 + z * 6, y - h - 84 + z * 18), (x + w * .7 + 26 - z * 6, y - h - 84 + z * 18)], tn((90, 90, 104), m), 2.4) for z in range(3)]; x += w
@disk
def roof(m='night'):
    """standing on a roof above the sleeping city"""
    A = base(full(SKY[m])); m == 'night' and (stars(A, 170), moon(A, 1500, 190, .34)); P.clouds_real(A, 60, 420, 7, .35 if m == 'night' else .85, tn((210, 205, 240), m) if m == 'night' else (255, 180, 150), .5); mountains(A, 560, m, 5); m == 'dawn' and A.glow(960, 540, 800, (255, 214, 150), .55); rng = random.Random(5); x = -20
    while x < 1920: w = rng.uniform(60, 130); h = rng.uniform(40, 170); q = tn((92, 96, 140), m); A.box(x, 640 - h, x + w, 660, q, 0, 0); [A.flat([(X, Y), (X + 5, Y), (X + 5, Y + 8), (X, Y + 8)], (240, 200, 140, 190)) for X, Y in ((x + rng.uniform(5, w - 10), 640 - rng.uniform(8, h - 6)) for _ in range(int(h * w / 2600) if m == 'night' else 0))]; x += w
    roofs_mid(A, m); fogband(A, 560, 760, .25 if m == 'night' else .35, 3, tn((200, 200, 240), m) if m == 'night' else (255, 214, 190))
    A.box(-20, 790, 1940, 846, tn((168, 158, 150), m), 8, 3); ground(A, 840, (84, 80, 84), (112, 106, 106), m, 26); [A.line([(0, y), (1920, y + 6)], tn((66, 62, 68), m), 3) for y in (900, 985)]
    A.box(120, 520, 420, 850, tn((190, 150, 130), m), 10, 3); A.box(104, 496, 436, 528, tn((120, 110, 112), m), 5, 3); A.box(200, 610, 320, 848, tn((94, 108, 126), m), 6, 3); A.ell(300, 734, 6, 6, tn((220, 200, 120), m))
    for x, h in ((640, 150), (730, 110), (1650, 170)): A.box(x - 24, 850 - h, x + 24, 850, tn((156, 160, 170), m), 9, 3); A.solid([(x - 40, 850 - h), (x, 820 - h), (x + 40, 850 - h)], tn((120, 124, 136), m), 5, ow=3)
    A.line([(1240, 846), (1240, 590)], tn((130, 132, 146), m), 7); A.solid(spline([(1190, 600), (1230, 530), (1310, 520), (1300, 610), (1250, 640)]), tn((216, 218, 226), m), 16, ow=3); A.line([(1250, 590), (1196, 540)], tn((130, 132, 146), m), 4)
    if m == 'night': A.glow(260, 600, 200, (255, 220, 140), .35)
    return rgb(A)
@disk
def aerial():
    """the whole sleeping city seen from above: every window is dark except one"""
    A = base(full([(0, (10, 13, 42)), (.2, (28, 32, 78)), (.3, (20, 24, 56)), (1, (12, 15, 38))])); stars(A, 90, 170); moon(A, 1600, 110, .2); mountains(A, 235, 'night', 9); rng = random.Random(11)
    for r in range(8):
        q = r / 7; y = 250 + 780 * q ** 1.25; s = .3 + .85 * q; x = -120 + rng.uniform(-80, 0); g = Art(1920, 1080, SS); [g.ell(xx, y + 22 * s, 120 * s, 16 * s, (255, 196, 110, 90)) for xx in np.arange(rng.uniform(0, 200), 1920, 330 * s + 90)]; A.img.alpha_composite(g.img.filter(ImageFilter.GaussianBlur(12 * SS)))
        while x < 1960:
            w = rng.uniform(210, 380) * s; h = rng.uniform(100, 200) * s; d = 70 * s; k = 30 * s; wall = rng.choice([(52, 56, 92), (60, 56, 88), (46, 60, 90)]); hero = r == 6 and x < 900 < x + w
            A.solid([(x, y - h), (x + k, y - h - d), (x + w + k, y - h - d), (x + w, y - h)], tuple(int(v * 1.25) for v in wall), 8, ow=2); A.solid([(x + w, y - h), (x + w + k, y - h - d), (x + w + k, y - d), (x + w, y)], tuple(int(v * .6) for v in wall), 3, ow=2); A.box(x, y - h, x + w, y, (wall, tuple(int(v * .7) for v in wall)), 6, 2); A.box(x + w * .3, y - h - d * .8, x + w * .44, y - h - d * .3, tuple(int(v * .95) for v in wall), 3, 1.6)
            sx = 38 * s; n = max(2, int((w - 10) / sx)); sx = (w - 10) / n
            for i in range(n):
                for j in range(int((h - 10) / (40 * s))): A.box(x + 5 + i * sx + sx * .2, y - h + 10 * s + j * 40 * s, x + 5 + i * sx + sx * .8, y - h + 34 * s + j * 40 * s, (24, 28, 54), 0, 1)
            if hero: hw = (x + 5 + int(n / 2) * sx + sx * .2, y - h + 10 * s, sx * .6, 24 * s)
            x += w + 60 * s + rng.uniform(0, 40) * s
    X, Y, W_, H_ = hw; A.box(X, Y, X + W_, Y + H_, (255, 226, 130), 0, 2); A.glow(X + W_ / 2, Y + H_ / 2, 260, (255, 210, 110), .75); A.glow(X + W_ / 2, Y + H_ / 2, 60, (255, 240, 180), .8); return rgb(A)
# ================================================================ rooms
def rug(A, x, y, rx, ry, col, m='day'):
    A.ell(x, y, rx, ry, tn(col, m), 3); A.ell(x, y, rx * .86, ry * .84, tn((240, 214, 150), m)); A.ell(x, y, rx * .8, ry * .77, tn(col, m)); [A.solid(spline([(x + math.cos(a) * rx * .56 - 26, y + math.sin(a) * ry * .54), (x + math.cos(a) * rx * .56, y + math.sin(a) * ry * .54 - 9), (x + math.cos(a) * rx * .56 + 26, y + math.sin(a) * ry * .54), (x + math.cos(a) * rx * .56, y + math.sin(a) * ry * .54 + 9)]), tn((240, 214, 150), m), 0, ow=0) for a in np.linspace(0, 6.28, 9)[:-1]]
def lit_window(A, x0, y0, x1, y1, m, cur=(204, 120, 100), seed=9, drop=130):
    """window with the city outside and soft curtains"""
    fr = tn((250, 248, 240), m); A.box(x0 - 20, y0 - 20, x1 + 20, y1 + 20, fr, 7, 3); g = base(full(SKY[m])); m in ('night', 'eve') and stars(g, 200, 700, seed); w, h = int((x1 - x0) * SS), int((y1 - y0) * SS); A.img.paste(g.img.crop((0, 0, g.w, int(g.h * .74))).resize((w, h)), (int(x0 * SS), int(y0 * SS))); rng = random.Random(seed); X = x0
    while X < x1 - 30: w = min(rng.uniform(50, 90), x1 - X); h = rng.uniform(50, 130); q = tn((120, 124, 160), m); A.box(X, y1 - h, X + w, y1, q, 0, 1.5); [A.box(X + 8 + i * 17, y1 - h + 10 + j * 22, X + 17 + i * 17, y1 - h + 21 + j * 22, (255, 220, 130) if m in ('eve',) and rng.random() < .5 else tuple(int(v * .6) for v in q), 0, 0) for i in range(int((w - 10) / 17)) for j in range(int((h - 10) / 22))]; X += w
    A.box((x0 + x1) / 2 - 7, y0, (x0 + x1) / 2 + 7, y1, fr, 3, 2); A.box(x0 - 44, y1 + 18, x1 + 44, y1 + 44, fr, 6, 3); A.box(x0 - 130, y0 - 74, x1 + 130, y0 - 58, tn((150, 100, 62), m), 5, 3, 7)
    yb = min(y1 + drop, 1000)
    for x, d in ((x0 - 86, 1), (x1 + 86, -1)):
        w = 128; q = [(x, y0 - 62), (x + d * w, y0 - 62), (x + d * w * .94, y0 + 60), (x + d * w * .74, (y0 + yb) / 2 + 40), (x + d * w * .86, yb - 60)] + [(x + d * w * (.92 - .92 * j / 8), yb + (10 if j % 2 else -4)) for j in range(9)]
        A.solid(q, tn(cur, m), 22, ow=3); [A.line(spline([(x + d * w * f, y0 - 54), (x + d * w * f * .86, (y0 + yb) / 2 + 30), (x + d * w * f * .95, yb - 8)], 6, False), tuple(int(v * .78) for v in tn(cur, m)), 4) for f in (.2, .42, .64, .84)]
def beam(A, x0, x1, y0, y1, dx, col, a=60):
    g = Art(1920, 1080, SS); g.flat([(x0, y0), (x1, y0), (x1 + dx, y1), (x0 + dx, y1)], col + (a,)); A.img.alpha_composite(g.img.filter(ImageFilter.GaussianBlur(14 * SS)))
@disk
def mumroom(m='night'):
    """mother's bedroom: a felt carpet with ornaments, a photo of little Aibek, sewing things"""
    A = room(tn((240, 220, 200), m), tn((226, 200, 178), m), tn((170, 118, 80), m), tn((132, 88, 58), m), 740, 150, 21); lit_window(A, 1330, 150, 1690, 560, m, (150, 110, 170))
    c0, c1, g0 = tn((150, 44, 56), m), tn((110, 28, 42), m), tn((236, 196, 110), m); A.box(330, 90, 1060, 520, (c0, c1), 8, 4); A.box(352, 112, 1038, 498, g0, 0, 2); A.box(364, 124, 1026, 486, c0, 0, 2)
    for x in (510, 695, 880):
        A.solid([(x, 170), (x + 80, 305), (x, 440), (x - 80, 305)], g0, 5, ow=2.5); A.solid([(x, 200), (x + 58, 305), (x, 410), (x - 58, 305)], c1, 4, ow=2)
        for sx in (-1, 1): A.line(spline([(x, 380), (x, 300), (x + sx * 26, 262), (x + sx * 40, 290), (x + sx * 24, 306)], 8, False), g0, 8)
    [A.line([(x, 520), (x, 544)], g0, 4) for x in range(338, 1056, 14)]
    A.box(1130, 180, 1262, 340, tn((150, 100, 62), m), 6, 3); A.box(1144, 194, 1248, 326, tn((230, 236, 240), m), 0, 2); A.ball(1196, 262, 28, 28, tn((246, 197, 154), m), 2); A.solid([(1196 + math.cos(a) * 31, 256 + math.sin(a) * 31) for a in np.linspace(math.pi, 2 * math.pi, 14)], tn((254, 190, 20), m), 4, ow=2); A.box(1168, 292, 1224, 326, tn((9, 142, 149), m), 4, 2)
    A.box(80, 480, 270, 760, tn((150, 98, 60), m), 8, 4); [A.box(94, 500 + j * 86, 256, 574 + j * 86, tn((172, 118, 76), m), 5, 2.5) for j in range(3)]; [A.ell(175, 537 + j * 86, 7, 7, tn((230, 200, 120), m)) for j in range(3)]; A.box(150, 440, 164, 482, tn((190, 160, 110), m), 3, 2.5); A.solid([(112, 444), (134, 372), (180, 372), (202, 444)], tn((246, 214, 160), m), 9, ow=3)
    rug(A, 960, 960, 640, 74, (150, 60, 90), m)
    if m in ('night', 'eve'): beam(A, 1350, 1670, 740, 1060, -300, (150, 170, 255), 60)
    if m in ('dawn', 'morning'): beam(A, 1350, 1670, 160, 1080, -620, (255, 216, 150), 80); A.glow(1510, 360, 620, (255, 220, 160), .5)
    return rgb(A)
@disk
def hall_(m='night', ajar=False):
    """corridor at home: mother's door in the middle, clock, coats, shoes"""
    A = room(tn((232, 224, 200), m), tn((214, 202, 174), m), tn((164, 116, 78), m), tn((126, 86, 58), m), 780, 140, 31); [A.line([(x, 0), (x, 752)], tn((206, 194, 164), m), 3) for x in range(40, 1920, 80)]; A.box(-10, 540, 1930, 556, tn((180, 150, 110), m), 4, 2)
    A.box(760, 180, 1160, 784, tn((246, 240, 226), m), 7, 4); inner = ((255, 224, 150), (240, 180, 100)) if ajar else tn((166, 112, 70), m); A.solid([(792, 212), (1128, 212), (1128, 782), (792, 782)], inner, 8, ow=3)
    if not ajar: [A.box(826, y0, 1094, y1, tn((180, 126, 82), m), 8, 3) for y0, y1 in ((250, 470), (510, 750))]; A.ball(1100, 510, 13, 13, tn((236, 200, 110), m), 3)
    A.ball(440, 260, 84, 84, tn((250, 248, 240), m), 5, 10); [A.line([(440 + math.cos(a) * 66, 260 + math.sin(a) * 66), (440 + math.cos(a) * 76, 260 + math.sin(a) * 76)], INK, 5) for a in np.linspace(0, 6.28, 13)]
    A.box(1330, 250, 1760, 280, tn((150, 100, 62), m), 5, 3); [A.solid(spline([(x - 50, 300), (x, 270), (x + 50, 300), (x + 66, 600), (x - 66, 600)]), tn(col, m), 20, ow=3) for x, col in ((1420, (60, 90, 140)), (1550, (150, 70, 90)), (1670, (96, 110, 80)))]
    [A.solid(spline([(x - 40, 800), (x - 34, 772), (x, 770), (x + 44, 786), (x + 48, 800)]), tn(col, m), 7, ow=3) for x, col in ((1400, (250, 250, 250)), (1500, (240, 240, 240)), (1620, (120, 50, 60)))]
    rug(A, 960, 960, 560, 66, (60, 110, 130), m); m == 'night' and A.glow(960, 1000, 620, (150, 170, 255), .12); return rgb(A)
@disk
def kitchen(m='day', messy=False, opened=False):
    A = room(tn((250, 236, 206), m), tn((240, 220, 184), m), tn((206, 190, 170), m), tn((170, 152, 134), m), 780, 0, 41); [A.line([(960 + (i * 150 - 960) * .7, 780), (960 + (i * 150 - 960) * 1.5, 1080)], tn((160, 142, 124), m), 3) for i in range(-6, 22)]; [A.line([(0, y), (1920, y)], tn((160, 142, 124), m), 3) for y in (820, 880, 970)]
    [A.box(560 + i * 70, 400 + j * 60, 626 + i * 70, 456 + j * 60, tn((236, 246, 244) if (i + j) % 2 else (190, 220, 224), m), 4, 1.5) for i in range(17) for j in range(3)]; lit_window(A, 900, 130, 1220, 370, m, (110, 170, 120), drop=20)
    [A.box(x, 120, x + 230, 370, tn((120, 170, 160), m), 9, 3.5) for x in (560, 1360, 1600)]; [A.ell(x, 336, 7, 7, tn((230, 210, 150), m)) for x in (760, 1380, 1800)]
    A.box(540, 560, 1800, 590, tn((236, 226, 210), m), 6, 4); [A.box(546 + i * 209, 590, 748 + i * 209, 790, tn((120, 170, 160), m), 9, 3.5) for i in range(6)]; [A.ell(720 + i * 209, 640, 7, 7, tn((230, 210, 150), m)) for i in range(6)]; A.box(960, 552, 1180, 576, tn((190, 196, 206), m), 5, 3); A.solid(tube([(1070, 556), (1070, 480), (1110, 462), (1132, 494)], [7, 7, 7, 7]), tn((200, 206, 216), m), 4, ow=3)
    A.box(1420, 540, 1700, 564, tn((70, 72, 82), m), 4, 3); A.solid(spline([(1500, 540), (1486, 480), (1520, 446), (1580, 446), (1612, 480), (1600, 540)]), tn((200, 60, 56), m), 18, ow=4); A.solid(tube([(1606, 510), (1644, 480), (1652, 462)], [10, 8, 7]), tn((200, 60, 56), m), 4, ow=3); A.line(spline([(1504, 452), (1550, 392), (1596, 452)], 8, False), tn((60, 50, 50), m), 9)
    A.box(150, 210, 470, 800, tn((240, 242, 246), m), 18, 4, 18); A.line([(154, 420), (466, 420)], tn((150, 154, 164), m), 4); A.box(420, 330, 434, 400, tn((150, 154, 164), m), 3, 2); A.box(420, 440, 434, 540, tn((150, 154, 164), m), 3, 2)
    if messy:
        rng = random.Random(3); [A.solid(spline([(870 + dx - 60, 548 - j * 13), (870 + dx + 60, 548 - j * 13), (870 + dx + 44, 562 - j * 13), (870 + dx - 44, 562 - j * 13)]), tn((250, 250, 250), m), 4, ow=2.5) for dx, n in ((0, 9), (340, 7), (-160, 5)) for j in range(n)]; [A.box(1240 + j * 46, 512, 1276 + j * 46, 560, tn((210, 226, 236), m), 5, 2.5) for j in range(3)]; A.solid(spline([(1340, 556), (1350, 620), (1420, 700), (1390, 720), (1310, 640), (1316, 560)]), tn((60, 80, 120), m), 9, ow=3); [A.ell(rng.uniform(700, 1300), rng.uniform(800, 860), 9, 4, tn((206, 160, 90), m)) for _ in range(20)]
    if opened:
        A.solid([(150, 214), (20, 260), (20, 880), (150, 796)], tn((226, 228, 234), m), 9, ow=4); A.box(166, 226, 454, 784, (226, 244, 252), 10, 3); [A.box(170, y, 450, y + 9, (180, 206, 220), 2, 1.5) for y in (340, 460, 590)]; A.box(200, 290, 250, 340, (250, 250, 250), 4, 2.5); A.ball(380, 556, 30, 30, (210, 60, 50), 2.5); A.box(210, 520, 300, 590, (246, 220, 120), 5, 2.5); A.glow(310, 500, 520, (220, 240, 255), .6)
    if m == 'morning': beam(A, 910, 1210, 380, 1080, -300, (255, 224, 160), 60)
    return rgb(A)
@disk
def bakery():
    A = room((196, 130, 88), (160, 98, 64), (130, 90, 66), (92, 62, 48), 760, 0, 51)
    for j in range(13):
        for i in range(25): x, y = i * 80 - (40 if j % 2 else 0), j * 57; A.box(x + 2, y + 2, x + 77, y + 54, tuple(int(v * (.86 + .26 * random.Random(i * 31 + j).random())) for v in (170, 104, 70)), 4, 1.2)
    A.solid([(120, 760), (120, 330)] + [(400 + math.cos(a) * 280, 330 + math.sin(a) * 210) for a in np.linspace(math.pi, 2 * math.pi, 24)] + [(680, 760)], ((196, 176, 160), (150, 126, 112)), 26, ow=5); q = [(230, 620), (230, 440)] + [(400 + math.cos(a) * 170, 440 + math.sin(a) * 120) for a in np.linspace(math.pi, 2 * math.pi, 24)] + [(570, 620)]; A.solid(q, ((90, 26, 14), (255, 150, 40)), 0, ow=6); [A.solid(spline([(x - 24, 616), (x - 14, 560), (x, 520 - h), (x + 14, 566), (x + 24, 616)]), ((255, 220, 90), (255, 130, 30)), 5, ow=0) for x, h in ((280, 10), (340, 50), (400, 24), (460, 60), (520, 12))]; A.glow(400, 540, 520, (255, 160, 60), .6); A.box(180, 616, 620, 650, (120, 104, 100), 6, 4)
    for j in range(3):
        y = 250 + j * 150; A.box(1130, y, 1850, y + 20, (120, 78, 48), 5, 3)
        for i in range(8): bread(A, 1180 + i * 88, y - 2, .5, j)
    A.box(1230, 60, 1750, 150, (90, 40, 30), 8, 4, 12); A.text(1490, 106, "НАУБАЙХАНА", 58, (255, 226, 150)); A.line([(860, 0), (860, 120)], INK, 5); A.solid([(790, 176), (826, 116), (894, 116), (930, 176)], (70, 110, 100), 9, ow=4); A.ell(860, 180, 24, 18, (255, 246, 200)); A.glow(860, 200, 560, (255, 214, 130), .5); return rgb(A)
def bread(A, x, y, s, k=0):
    if k == 1: A.ball(x, y - 34 * s, 70 * s, 36 * s, ((224, 160, 84), (176, 104, 46)), 3, 16 * s); A.ell(x, y - 40 * s, 34 * s, 12 * s, (240, 196, 130)); return
    A.solid(spline([(x - 70 * s, y), (x - 76 * s, y - 50 * s), (x - 40 * s, y - 84 * s), (x + 40 * s, y - 84 * s), (x + 76 * s, y - 50 * s), (x + 70 * s, y)]), ((222, 156, 80), (170, 98, 44)), 16 * s, ow=3); [A.line([(x + d * s - 14 * s, y - 72 * s), (x + d * s + 10 * s, y - 40 * s)], (246, 208, 146), 5 * s) for d in (-30, 6, 42)]
@disk
def table_(w=1300, col=(170, 120, 76)): A = Art(w + 10, 420, SS); A.box(5, 26, w + 5, 420, tuple(int(v * .8) for v in col), 12, 4); A.box(-5, 0, w + 15, 40, col, 8, 4); return A.img
@disk
def brainlib(messy=True):
    """library inside the head: shelves between soft pink walls"""
    A = base(full([(0, (120, 60, 104)), (.6, (196, 106, 138)), (1, (150, 78, 112))])); [A.solid(spline([(x - 130, y - 40), (x - 50, y - 90), (x + 60, y - 70), (x + 130, y), (x + 60, y + 60), (x - 70, y + 50)]), (216, 128, 154), 26, ow=0) for x, y in ((random.Random(i).uniform(0, 1920), random.Random(i + 60).uniform(-20, 700)) for i in range(34))]; A.solid([(0, 780), (1920, 780), (1920, 1080), (0, 1080)], ((176, 100, 122), (120, 62, 88)), 8, ow=0); rng = random.Random(8); pal = [(200, 70, 60), (60, 110, 180), (70, 150, 90), (230, 180, 70), (130, 80, 160), (40, 140, 150)]
    for x0 in (90, 1210):
        A.box(x0, 130, x0 + 620, 800, (140, 92, 58), 12, 5)
        for j in range(4):
            y = 290 + j * 160; A.box(x0 + 20, y - 146, x0 + 600, y, (84, 52, 38), 0, 2); A.box(x0 + 10, y, x0 + 610, y + 16, (170, 116, 74), 4, 2.5); x = x0 + 28
            while x < x0 + 570:
                w = rng.uniform(18, 34); h = rng.uniform(86, 128)
                if not messy or rng.random() < .22: A.box(x, y - h, x + w, y, rng.choice(pal), 4, 2)
                x += w + 2
    if messy: [A.solid([(x + math.cos(a) * 60 - math.sin(a) * 18, y + math.sin(a) * 60 * .6 + math.cos(a) * 14), (x - math.cos(a) * 60 - math.sin(a) * 18, y - math.sin(a) * 60 * .6 + math.cos(a) * 14), (x - math.cos(a) * 60 + math.sin(a) * 18, y - math.sin(a) * 60 * .6 - math.cos(a) * 14), (x + math.cos(a) * 60 + math.sin(a) * 18, y + math.sin(a) * 60 * .6 - math.cos(a) * 14)], rng.choice(pal), 7, ow=3) for x, y, a in sorted(((rng.uniform(60, 1860), rng.uniform(800, 1050), rng.uniform(-.6, .6)) for _ in range(70)), key=lambda q: q[1])]
    A.glow(960, 200, 700, (255, 220, 200), .5); return rgb(A)
@disk
def meadow(night=True):
    m = 'night' if night else 'day'; A = base(full([(0, (24, 22, 74)), (.5, (92, 74, 150)), (.72, (180, 130, 180)), (1, (180, 130, 180))])); stars(A, 200, 560); moon(A, 380, 200, .3); mountains(A, 600, 'eve', 7); P.clouds_real(A, 100, 480, 5, .4, (220, 200, 250), .5); texture(A, spline([(-60, 700), (400, 610), (960, 660), (1500, 600), (2000, 680), (2000, 1200), (-60, 1200)], 8), (54, 96, 84), (84, 136, 104), 24, 3); texture(A, [(0, 800), (1920, 780), (1920, 1080), (0, 1080)], (48, 90, 74), (80, 134, 92), 20, 5); fence(A, 1130, 1840, 800, 12, 110); rng = random.Random(4); [A.line([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(12, 26))], (110, 170, 110), 3) for x, y in ((rng.uniform(0, 1920), rng.uniform(820, 1078)) for _ in range(300))]; return rgb(A)
@disk
def corr():
    A = room((236, 240, 236), (214, 224, 220), (196, 190, 184), (160, 152, 146), 770, 170, 61); A.solid([(0, 470), (1920, 470), (1920, 746), (0, 746)], ((120, 168, 190), (96, 144, 168)), 5, ow=2); [(A.box(x, 190, x + 250, 772, (250, 246, 236), 6, 4), A.box(x + 22, 214, x + 228, 770, (156, 104, 66), 10, 3), A.ball(x + 200, 500, 10, 10, (230, 196, 110), 2.5)) for x in (180, 1480)]; A.box(760, 190, 1160, 772, (250, 246, 236), 6, 4); A.box(786, 216, 1134, 770, (140, 90, 58), 10, 3); A.ball(1100, 510, 12, 12, (230, 196, 110), 2.5); A.box(810, 270, 1110, 350, (250, 246, 226), 5, 3); A.text(960, 298, "МҰҒАЛІМДЕР", 32, (50, 80, 140)); A.text(960, 330, "БӨЛМЕСІ", 26, (50, 80, 140)); beam(A, 300, 700, 0, 1080, 300, (255, 244, 210), 50); return rgb(A)
@disk
def jamb_():
    """door frame with height marks, close"""
    A = room((226, 216, 190), (212, 198, 168), (164, 116, 78), (126, 86, 58), 980, 150, 71); A.box(880, -20, 1060, 1000, (246, 240, 226), 12, 5); A.solid([(1060, -20), (1940, -20), (1940, 985), (1060, 985)], ((60, 56, 74), (40, 36, 52)), 0, ow=4)
    for j in range(24): y = 940 - j * 38; A.line([(884, y), (884 + (54 if j % 5 == 0 else 28), y)], (150, 120, 90), 4)
    return rgb(A)
@disk
def news():
    """old newspaper, 1964"""
    A = base(full([(0, (64, 50, 40)), (1, (40, 30, 26))])); texture(A, [(0, 0), (1920, 0), (1920, 1080), (0, 1080)], (66, 48, 36), (96, 70, 50), 300, 4, .8); A.shadow([(250, 40), (1670, 40), (1670, 1080), (250, 1080)], 20, .6, 10, 14); A.box(250, 30, 1670, 1130, ((236, 222, 190), (220, 202, 164)), 10, 3); texture(A, [(252, 32), (1668, 32), (1668, 1080), (252, 1080)], (222, 206, 170), (244, 232, 204), 90, 7, .5); K = (52, 44, 38)
    A.text(960, 92, "САН-ДИЕГО ХАБАРЛАРЫ", 66, K); A.line([(290, 140), (1630, 140)], K, 5); A.line([(290, 150), (1630, 150)], K, 2); A.text(400, 174, "АҚШ", 26, K); A.text(960, 174, "1964 жыл, қаңтар", 28, K); A.line([(290, 200), (1630, 200)], K, 3); A.text(960, 262, "11 ТӘУЛІК ҰЙЫҚТАМАҒАН ОҚУШЫ", 62, K); rng = random.Random(3)
    for x0 in (290, 1290): [A.box(x0, 340 + j * 26, x0 + (330 if j % 8 != 7 else rng.uniform(100, 240)), 350 + j * 26, (136, 122, 104), 0, 0) for j in range(28)]
    A.box(650, 330, 1260, 880, (150, 138, 120), 0, 5); A.text(955, 916, "Рэнди Гарднер, 17 жаста", 36, K); return rgb(A)
# ================================================================ lying in bed, seen from above
@disk
def bedtop(who='aibek', m='night'):
    mum = who == 'mama'; A = base(full([(0, tn((150, 104, 70), m)), (1, tn((130, 88, 58), m))])); [A.line([(x, 0), (x, 1080)], tn((104, 70, 46), m), 3) for x in range(40, 1920, 130)]; rug(A, 300 if mum else 1650, 760, 330, 330, (150, 60, 90) if mum else (60, 110, 160), m)
    A.shadow([(440, -40), (1500, -40), (1500, 1200), (440, 1200)], 30, .6, 0, 0); A.box(430, -60, 1490, 1200, tn((150, 98, 60), m), 16, 5, 30); A.box(476, 30, 1444, 1200, tn((246, 244, 238), m), 24, 4, 30); A.box(430, -60, 1490, 66, tn((166, 110, 68), m), 14, 5, 20)
    A.solid(spline([(640, 130), (960, 104), (1280, 130), (1306, 300), (1280, 470), (960, 494), (640, 470), (614, 300)]), tn((252, 250, 250) if not mum else (250, 236, 240), m), 40, ow=4); [A.line(spline([(x, y), (x + dx, y + 26), (x + dx * 1.7, y + 70)], 6, False), tn((214, 212, 220), m), 5) for x, y, dx in ((660, 160, 30), (1250, 160, -30), (650, 400, 34), (1256, 410, -36))]
    nx = 240 if not mum else 1690; A.box(nx - 150, 60, nx + 150, 330, tn((140, 92, 58), m), 10, 4, 10)
    if m == 'night': beam(A, 200, 700, -50, 1100, 700, (150, 175, 255), 46)
    if m in ('dawn', 'morning'): beam(A, 200, 760, -50, 1100, 760, (255, 216, 150), 80)
    return rgb(A)
@disk
def quilt(col, w=1080, h=720):
    """patchwork blanket with soft folds; the top edge is at y=0"""
    A = Art(w + 60, h + 60, SS, 30, 30); q = spline([(0, 30), (w * .25, 8), (w * .5, 24), (w * .75, 6), (w, 30), (w + 8, h * .5), (w, h), (0, h), (-8, h * .5)], 8); d = tuple(int(v * .72) for v in col); lt = tuple(min(255, int(v * 1.2) + 12) for v in col)
    def tex(X, Y):
        k = ((np.floor(X / 120) + np.floor(Y / 120)) % 2)[..., None]; b = np.asarray(col, np.float32) * (1 - k) + np.asarray(lt, np.float32) * k; u, v = (X % 120) - 60, (Y % 120) - 60; z = (np.abs(u) + np.abs(v) < 26)[..., None]; b = np.where(z, np.asarray((240, 200, 96), np.float32), b); f = 1 + .13 * np.sin(X / 70 + Y / 190) + .08 * np.sin(X / 31 - Y / 120); return b * f[..., None]
    A.solid(q, col, 40, ow=5, tex=tex); A.solid(spline([(0, 28), (w * .25, 6), (w * .5, 22), (w * .75, 4), (w, 28), (w + 4, 92), (w * .75, 70), (w * .5, 88), (w * .25, 70), (-4, 92)], 8), (246, 244, 240), 16, ow=4); return A.img
@disk
def bedside_spr(w=980, col=(60, 120, 190), lump=True):
    """bed from the side; the lying body is under the blanket; origin = left end on the floor"""
    A = Art(w + 80, 470, SS, 40, 440); wd = (164, 108, 66); A.shadow([(0, -10), (w, -10), (w, 6), (0, 6)], 12, .5); A.box(0, -330, 38, 0, wd, 9, 4, 6); A.box(w - 34, -240, w, 0, wd, 9, 4, 6); A.box(24, -150, w - 24, -60, wd, 9, 4); A.box(24, -206, w - 24, -140, (248, 246, 240), 14, 4, 16); A.solid(spline([(44, -206), (50, -262), (150, -276), (236, -258), (244, -206)]), (252, 250, 250), 18, ow=4); return A.img
@disk
def lump_spr(w=640, col=(60, 120, 190), h=120):
    A = Art(w + 60, 330, SS, 30, 190); d = tuple(int(v * .7) for v in col); q = spline([(0, 0), (6, -h * .8), (w * .22, -h), (w * .5, -h * .82), (w * .78, -h * .84), (w * .93, -h * 1.02), (w, -h * .5), (w + 6, 60), (w * .9, 104), (w * .6, 90), (w * .3, 108), (4, 96)], 8)
    def tex(X, Y): k = ((np.floor((X + Y * .3) / 74) + np.floor(Y / 60)) % 2)[..., None]; lt = np.asarray([min(255, v * 1.2 + 12) for v in col], np.float32); b = np.asarray(col, np.float32) * (1 - k) + lt * k; return b * (1 + .12 * np.sin(X / 44 + Y / 60))[..., None]
    A.solid(q, col, 34, ow=5, tex=tex); A.solid(spline([(0, 0), (6, -h * .8), (44, -h * .86), (48, 0), (42, 92), (4, 96)]), (246, 244, 240), 10, ow=4); return A.img
@disk
def fog_spr(seed=3, col=(206, 210, 230)):
    w, h = int(2880 * SS), int(420 * SS); n = noise2(w // 2, h // 2, 300 * SS / 2, seed, 5); X = np.linspace(0, 1, w // 2)[None, :]; r = np.roll(n, w // 4, 1); k = np.clip(np.abs(X - .5) * 2, 0, 1) ** 2; n = n * (1 - k) + r * k; e = np.sin(np.linspace(0, math.pi, h // 2))[:, None]; im = to_img(lerp3(col, (240, 240, 250), n)).convert('RGBA'); im.putalpha(to_img(np.clip((n - .3) * 2.2, 0, 1) * e * 170)); return im.resize((w, h), Image.BICUBIC)
def fog(c, t, y=640, v=30, seed=3, a=1.0):
    x = -((t * v) % 2880); im = fog_spr(seed)
    for k in (0, 1): paste(c, im, x + k * 2880, y, a)
