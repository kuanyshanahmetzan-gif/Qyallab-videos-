"""Places and machines for «Егер сен байдың баласы болсаң ше?» — night city, stadium, palace, helicopter, Moon, garage..."""
from art import *   # noqa
WHITE = (255, 255, 255)
def base(fn_sky): A = Art(1920, 1080, SS, bg=(0, 0, 0, 255)); A.img.paste(fn_sky, (0, 0)); return A
def full(stops): return grad(int(1920 * SS), int(1080 * SS), stops)
def rgb(A): return A.img.convert('RGB')
def texture(A, pts, c0, c1, cell=60, seed=0, a=1.0, oct_=5, sy=1.0):
    """fill a polygon with noisy material (grass, asphalt, plaster)"""
    p = A.P(pts); x0, y0 = max(0, int(min(q[0] for q in p))), max(0, int(min(q[1] for q in p))); x1, y1 = min(A.w, int(max(q[0] for q in p)) + 1), min(A.h, int(max(q[1] for q in p)) + 1); w, h = x1 - x0, y1 - y0
    n = noise2(w, max(8, int(h / sy)), cell * A.k, seed, oct_)
    if sy != 1: n = np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC))
    im = to_img(lerp3(c0, c1, np.clip((n - .5) * 2.2 * REAL ** 1.5 + .5, 0, 1))).convert('RGBA'); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in p], fill=int(255 * a)); im.putalpha(m); A.img.alpha_composite(im, (x0, y0))
def clouds_real(A, y0, y1, seed=1, a=.85, col=(255, 255, 255), cover=.5, x0=0, x1=1920):
    w, h = int((x1 - x0) * A.k), int((y1 - y0) * A.k); n = np.asarray(Image.fromarray(noise2(w, h * 3, 420 * A.k, seed, 6)).resize((w, h), Image.BICUBIC)); m = np.clip((n - cover) * 5, 0, 1) * a; e = np.sin(np.linspace(0, math.pi, h))[:, None] ** .6; sh = np.clip((n - cover - .1) * 3, 0, 1)
    im = to_img(lerp3(col, tuple(int(v * .8) for v in col), np.clip(sh, 0, 1) * .6)).convert('RGBA'); im.putalpha(to_img(m * e * 255)); A.img.alpha_composite(im, (int(x0 * A.k), int(y0 * A.k)))
def tree(A, x, y, s, seed=0, dark=1.0, kind=0):
    rng = random.Random(seed); g = lambda v: tuple(int(q * dark) for q in v)
    if kind == 1:   # cypress / fir
        A.box(x - 7 * s, y - 40 * s, x + 7 * s, y, g((96, 68, 46)), 3, 0); A.solid(spline([(x, y - 330 * s), (x + 38 * s, y - 180 * s), (x + 44 * s, y - 60 * s), (x, y - 26 * s), (x - 44 * s, y - 60 * s), (x - 38 * s, y - 180 * s)]), g((52, 104, 62)), 16 * s, ow=2 * s); [A.line([(x + rng.uniform(-30, 30) * s, y - rng.uniform(50, 260) * s), (x + rng.uniform(-30, 30) * s, y - rng.uniform(50, 260) * s)], g((70, 130, 74)), 2 * s) for _ in range(0)]; return
    A.solid(tube([(x, y), (x + 4 * s, y - 90 * s), (x - 4 * s, y - 180 * s)], [17 * s, 12 * s, 9 * s]), g((104, 74, 50)), 5 * s, ow=2 * s)
    for i in range(15): a = rng.uniform(0, 6.28); r = rng.uniform(0, 1) ** .6; rr = rng.uniform(42, 62) * s; A.ball(x + math.cos(a) * r * 92 * s, y - 235 * s + math.sin(a) * r * 74 * s, rr, rr * .88, g((62 + rng.randrange(26), 122 + rng.randrange(28), 58)), 0, 20 * s)
def vignette_mask():
    Y, X = np.mgrid[0:H, 0:W]; d = np.hypot((X - W / 2) / (W * .62), (Y - H / 2) / (H * .68)); v = np.clip(1.04 - np.clip(d - .55, 0, 1) * .42, 0, 1); return to_img(np.stack([v * 255] * 3, -1))
def room(wall0, wall1, floor0, floor1, hy=760, plank=170, seed=1, gloss=.0):
    """interior: lit wall, perspective parquet, skirting board"""
    A = base(full([(0, wall0), (hy / 1080, wall1), (hy / 1080 + .001, floor0), (1, floor1)])); texture(A, [(0, 0), (1920, 0), (1920, hy), (0, hy)], tuple(max(0, v - 9) for v in wall1), tuple(min(255, v + 7) for v in wall0), 240, seed, .45)
    if plank:
        for i in range(-14, 30): x = i * plank; A.line([(960 + (x - 960) * .62, hy), (960 + (x - 960) * 1.5, 1080)], tuple(int(v * .82) for v in floor1), 2.5)
        for j in range(6): y = hy + (1080 - hy) * (j / 6) ** 1.5; [A.line([(i * 210 + (105 if j % 2 else 0), y), (i * 210 + (105 if j % 2 else 0) + 110, y)], tuple(int(v * .85) for v in floor1), 2) for i in range(10)]
    A.box(-10, hy - 26, 1930, hy + 4, tuple(min(255, v + 14) for v in wall0), 5, 2); return A

# ================================================================ helicopter
@disk
def heli_spr(k):
    A = Art(1100, 560, k, 560, 330); R_, D_ = (196, 38, 44), (120, 20, 28); G = (222, 226, 232)
    A.solid(tube([(-120, -30), (-300, -52), (-470, -78)], [46, 26, 14]), (G, (150, 156, 168)), 13, ow=3.5); A.solid([(-440, -84), (-500, -190), (-536, -190), (-512, -78), (-470, -62)], R_, 8, ow=3.5); A.solid([(-420, -70), (-500, -48), (-512, -62), (-430, -88)], R_, 4, ow=3)      # tail boom, fin
    A.solid(spline([(-60, -148), (40, -160), (130, -146), (112, -112), (-80, -108)]), (120, 126, 140), 12, ow=3.5); A.box(20, -190, 44, -150, (90, 94, 104), 5, 3)                                   # engine, mast
    for x in (-70, 110): A.solid(tube([(x, 80), (x + 14, 138)], [6, 6]), (110, 114, 124), 3, ow=2.5)
    A.solid(tube([(-170, 142), (0, 146), (190, 144), (232, 122)], [7, 7, 7, 6]), (120, 124, 134), 4, ow=3)                                                                                         # skids
    body = spline([(-190, -40), (-120, -104), (20, -124), (140, -104), (228, -40), (262, 24), (232, 74), (130, 100), (-30, 102), (-150, 60)]); A.solid(body, ((236, 238, 242), (168, 174, 186)), 34, ow=4, dark=.5)
    m = A.mask(body); st = Art(1100, 560, k, 560, 330); st.solid([(-240, 22), (300, 40), (300, 70), (-240, 58)], R_, 0, ow=0); st.solid([(-240, 66), (300, 80), (300, 90), (-240, 78)], (232, 180, 60), 0, ow=0); st.img.putalpha(ImageChops.multiply(st.img.getchannel('A'), m)); A.img.alpha_composite(st.img); A.line(body + body[:1], INK, 4)
    sky = ((176, 214, 238), (62, 96, 128))
    A.solid(spline([(150, -92), (222, -34), (252, 18), (238, 34), (160, 26), (126, 20), (118, -84)]), sky, 12, ow=4); A.solid(spline([(20, -98), (92, -94), (98, 14), (24, 14)]), sky, 9, ow=4); A.solid(spline([(-86, -84), (-12, -96), (-8, 10), (-80, 2)]), sky, 9, ow=4)
    for q in ([(150, -70), (176, -52), (150, 6), (136, 2)], [(36, -84), (56, -84), (40, 2), (30, 2)], [(-70, -74), (-52, -78), (-62, -4), (-74, -6)]): A.flat(q, (238, 248, 255, 255))
    A.line([(8, -108), (8, 92)], (150, 154, 166), 2.5); A.line([(104, -106), (108, 92)], (150, 154, 166), 2.5); A.ell(-20, 30, 8, 3, (90, 92, 100)); A.text(-104, 40, "АЙБЕК", 26, WHITE); A.ball(236, 62, 13, 10, (255, 240, 180), 2.5)
    return A.img
def heli(c, x, y, s=1.0, t=0, flip=False, on=True, tilt=0.0, who=True):
    """(x, y) = centre of the cabin"""
    f = -1 if flip else 1
    if who: paste(c, scaled(('heli', s), heli_spr(SS), s, flip, tilt * f), x - (560 if not flip else 540) * s - (0 if not tilt else 14 * s), y - 330 * s - (0 if not tilt else abs(tilt) * 9 * s))
    ry = y - 192 * s; L = 470 * s; k = math.cos(t * 34)
    lay = Image.new('RGBA', (int(2 * L * SS), int(60 * s * SS)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); w, h = lay.size
    if on: d.ellipse((0, h * .3, w, h * .7), fill=(60, 64, 74, 60)); d.ellipse((w * .1, h * .38, w * .9, h * .62), fill=(60, 64, 74, 50))
    q = abs(k) * .98 + .02 if on else 1.0; d.rounded_rectangle((w / 2 - w / 2 * q, h * .44, w / 2 + w / 2 * q, h * .56), h * .06, fill=(42, 44, 52, 170 if on else 255)); paste(c, lay.rotate(-tilt * f * .6, Image.BICUBIC, expand=True) if tilt else lay, x + 32 * s * f - L, ry - 30 * s - (0 if not tilt else abs(tilt) * 7 * s))
    c.ell(x + 32 * s * f, ry, 13 * s, 9 * s, (70, 72, 82), 3 * s); tx, ty = x - 512 * s * f, y - 150 * s + tilt * 7 * s
    if on: g = Image.new('RGBA', (int(110 * s * SS),) * 2, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((0, 0, g.width - 1, g.width - 1), fill=(70, 74, 84, 80)); paste(c, g, tx - 55 * s, ty - 55 * s)
    a = t * 40; c.line([(tx - math.cos(a) * 52 * s, ty - math.sin(a) * 52 * s), (tx + math.cos(a) * 52 * s, ty + math.sin(a) * 52 * s)], (50, 52, 60), 7 * s); c.ell(tx, ty, 8 * s, 8 * s, (90, 92, 102), 3 * s)

# ================================================================ the old Zhiguli (VAZ-2101), faces right
@disk
def lada_spr(k, wet=False, taxi=False):
    A = Art(1000, 480, k, 500, 420); B_ = ((102, 150, 176), (62, 100, 128)) if not taxi else ((252, 204, 60), (222, 152, 24)); r = (172, 178, 186)
    A.box(-416, -92, -376, -66, r, 5, 3, 6); A.box(376, -92, 420, -66, r, 5, 3, 6)
    roof = spline([(-228, -206), (-176, -306), (-150, -322), (100, -324), (132, -308), (196, -206)], 6); A.solid(roof, B_, 14, ow=4)
    hull = [(-398, -190), (-380, -208), (-232, -212), (196, -212), (372, -198), (392, -184), (398, -98), (384, -70), (-384, -70), (-398, -98)]; A.solid(hull, B_, 26, ow=4, lit=.4)
    gl = ((192, 222, 238), (92, 126, 148)); A.solid([(-204, -214), (-160, -298), (-58, -302), (-58, -214)], gl, 8, ow=4); A.solid([(-38, -214), (-38, -302), (92, -304), (112, -290), (164, -214)], gl, 8, ow=4); [A.flat(q, (232, 244, 250, 255)) for q in ([(-150, -290), (-124, -291), (-160, -222), (-186, -222)], [(20, -294), (46, -294), (12, -222), (-14, -222)])]
    A.line([(-48, -308), (-50, -80)], (40, 62, 80), 3); A.line([(170, -206), (150, -82)], (40, 62, 80), 3); A.line([(-228, -200), (-206, -80)], (40, 62, 80), 3); A.box(-394, -152, 394, -142, (206, 212, 218), 3, 1.5)
    for x in (-88, 112): A.box(x, -186, x + 38, -176, (214, 218, 224), 3, 2, 4)
    A.ball(384, -160, 15, 24, (255, 246, 206), 3.5); A.box(364, -122, 398, -108, (240, 150, 50), 3, 2.5, 4); A.box(-398, -176, -380, -128, (196, 40, 40), 4, 3, 4); A.box(-392, -106, -340, -80, (240, 240, 236), 2, 2, 3)
    for q, a in (([(-330, -78), (-180, -78), (-160, -92), (-350, -92)], 0),): pass
    rng = random.Random(4)
    if not wet: [A.ell(rng.uniform(-370, 380), rng.uniform(-104, -78), rng.uniform(8, 22), rng.uniform(4, 9), (120, 82, 56, 150)) for _ in range(34)]; A.ell(290, -120, 26, 9, (150, 84, 48, 210)); A.ell(-300, -100, 20, 10, (150, 84, 48, 210))
    for x in (-250, 250): A.solid([(x + math.cos(a) * 82, -66 + math.sin(a) * 76) for a in np.linspace(math.pi, 2 * math.pi, 20)], (34, 36, 42), 0, ow=3.5); A.ball(x, -58, 60, 60, (40, 40, 45), 4, 14); A.ball(x, -58, 35, 35, (186, 192, 200), 3, 10); A.ball(x, -58, 13, 13, (120, 124, 132), 2.5)
    return A.img
def lada(c, x, y, s=1.0, wet=False, flip=False, shake_=0.0, t=0, a=1.0):
    dy = math.sin(t * 46) * 5 * s * shake_; dr = math.sin(t * 31) * .7 * shake_; c.soft_shadow(x, y - 2, 400 * s, 20 * s, 110); paste(c, scaled(('lada', s, wet), lada_spr(SS, wet), s, flip, round(dr, 1)), x - 500 * s, y - 420 * s + dy, a)
def smoke(c, x, y, t, n=9, s=1.0, dirx=-1, col=(96, 96, 104), a=.55, rise=150):
    for j in range(n):
        u = (t * .55 + j / n) % 1; r = int((26 + 95 * u) * s * SS); im = _puff(max(4, r // 4 * 4), col, round(a * (1 - u) * min(1, u * 8), 1)); paste(c, im, x + dirx * u * 230 * s + math.sin(j * 2.1) * 22 * s - r / SS, y - u * rise * s + math.cos(j * 1.7) * 18 * s - r / SS)
@lru_cache(400)
def _puff(R, col, a):
    Y, X = np.mgrid[-R:R, -R:R] / R; n = noise2(2 * R, 2 * R, max(6, R * .7), 5, 3); m = np.clip(1.15 - np.hypot(X, Y) - (1 - n) * .55, 0, 1); im = to_img(lerp3(col, tuple(min(255, v + 90) for v in col), np.clip(.5 - Y * .5, 0, 1))).convert('RGBA'); im.putalpha(to_img(np.clip(m * 2.4, 0, 1) * a * 255)); return im

# ================================================================ the Moon and the Earth
@disk
def moon_spr(k, R=300):
    r = int(R * k); Y, X = np.mgrid[-r:r, -r:r] / r; d = np.hypot(X, Y); z = np.sqrt(np.clip(1 - d * d, 0, 1)); n = noise2(2 * r, 2 * r, r * .55, 8, 6); m = noise2(2 * r, 2 * r, r * .9, 21, 3); h = 212 + (n - .5) * 60 * REAL - np.clip((m - .52) * 7, 0, 1) * 58 * REAL; rng = random.Random(2)
    for _ in range(90):
        a = rng.uniform(0, 6.28); q = rng.uniform(0, .93); cr = rng.uniform(.012, .09) ** 1.1; cx, cy = math.cos(a) * q, math.sin(a) * q; e = np.hypot(X - cx, Y - cy) / cr; rim = np.exp(-((e - 1) / .22) ** 2); side = ((X - cx) + (Y - cy)) / cr; h += REAL * rim * 34 * np.clip(-side + .4, -.6, 1) - REAL * (e < 1) * 20 * np.clip(1 - e, 0, .5) * 2
    lit = np.clip((-X * .45 - Y * .35 + z * .85) * 1.05, .07, 1.1); c_ = np.stack([h * 1.0, h * .985, h * .94], -1) * lit[..., None]; im = to_img(c_).convert('RGBA'); im.putalpha(to_img(np.clip((1 - d) * r, 0, 1) * 255)); return im
@disk
def earth_spr(k, R=170):
    r = int(R * k); g = int(r * 1.22); Y, X = np.mgrid[-g:g, -g:g] / r; d = np.hypot(X, Y); z = np.sqrt(np.clip(1 - d * d, 0, 1)); n = noise2(2 * g, 2 * g, r * .85, 5, 6); land = np.clip((n - .53) * 26, 0, 1); n2 = noise2(2 * g, 2 * g, r * .3, 9, 5); cl = np.asarray(Image.fromarray(noise2(2 * g, 4 * g, r * .7, 14, 6)).resize((2 * g, 2 * g))); base_ = lerp3((18, 74, 150), (34, 118, 190), n2); L = lerp3((72, 128, 66), (186, 164, 108), np.clip((n2 - .4) * 3, 0, 1)); q = base_ * (1 - land[..., None]) + L * land[..., None]; ck = np.clip((cl - .54) * 9, 0, .92)[..., None]; q = q * (1 - ck) + 248 * ck
    lit = np.clip((-X * .5 - Y * .3 + z * .9) * 1.15, .05, 1.15)[..., None]; q = q * lit; rim = np.clip((d - .8) / .2, 0, 1)[..., None] * .5; q = q * (1 - rim) + np.array([120, 190, 255]) * rim * np.clip(lit + .15, 0, 1); halo = np.where(d > 1, np.clip(1 - (d - 1) / .2, 0, 1) ** 2.4 * .75, 1.0); q = np.where((d > 1)[..., None], np.array([110, 180, 255]), q); im = to_img(q).convert('RGBA'); im.putalpha(to_img(halo * 255)); return im
@disk
def space_bg():
    w, h = int(1920 * SS), int(1080 * SS); n = noise2(w, h, 700 * SS, 4, 6); a = lerp3((6, 7, 18), (38, 30, 74), np.clip((n - .45) * 3, 0, 1)); im = to_img(a); d = ImageDraw.Draw(im); rng = random.Random(6)
    for _ in range(900): x, y = rng.uniform(0, w), rng.uniform(0, h); r = rng.choice([.5, .5, .7, .9, 1.4]) * SS; v = rng.randrange(120, 256); d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 15)))
    return im
@disk
def moon_ground():
    """standing on the Moon: grey dusty plain with craters, black sky, the Earth above"""
    A = base(space_bg()); hills = [(0, 640), (200, 600), (420, 628), (700, 560), (980, 612), (1240, 580), (1500, 624), (1740, 584), (1920, 610), (1920, 1080), (0, 1080)]; texture(A, spline(hills[:-2], 8, False) + hills[-2:], (92, 92, 98), (134, 133, 136), 120, 3); g = [(0, 700), (400, 672), (960, 690), (1500, 668), (1920, 694), (1920, 1080), (0, 1080)]; texture(A, g, (140, 139, 142), (196, 194, 192), 160, 7, 1, 6, .5); rng = random.Random(12)
    for i in range(26):
        y = 712 + 350 * rng.random() ** 1.4; x = rng.uniform(0, 1920); r = (12 + 70 * rng.random() ** 2) * ((y - 640) / 330 + .3); A.ell(x, y, r, r * .3, (206, 204, 204, 255)); A.ell(x + r * .05, y + r * .04, r * .88, r * .25, (104, 103, 110, 255)); A.ell(x + r * .12, y + r * .09, r * .72, r * .17, (138, 137, 142, 255))
    for i in range(60): y = rng.uniform(720, 1070); x = rng.uniform(0, 1920); r = rng.uniform(3, 11) * (y - 600) / 300; A.ball(x, y, r, r * .7, (150, 149, 152), 0, r * .5); A.ell(x + r * 1.2, y + r * .6, r * 1.2, r * .3, (70, 70, 78, 120))
    A.img.alpha_composite(earth_spr(SS), (int((1500 - 207) * SS), int((250 - 207) * SS))); return rgb(A)
def fence(A, x0, x1, y, n, h=90):
    for i in range(n): x = x0 + (x1 - x0) * i / (n - 1); A.box(x - 9, y - h, x + 9, y, (236, 236, 240), 4, 2.5)
    A.box(x0 - 14, y - h * .75, x1 + 14, y - h * .55, (236, 236, 240), 3, 2.5); A.box(x0 - 14, y - h * .38, x1 + 14, y - h * .2, (236, 236, 240), 3, 2.5)
@disk
def moon_plot():
    A = Art(1920, 1080, SS); A.img.paste(moon_ground().convert('RGBA')); fence(A, 420, 1330, 800, 13, 80); fence(A, 300, 1480, 1000, 13, 120); A.box(812, 560, 828, 830, (176, 140, 96), 4, 3); A.box(610, 470, 1030, 640, (250, 246, 232), 8, 4, 10); A.text(820, 525, "АЙБЕКТІҢ ЖЕРІ", 44, (200, 40, 40)); A.text(820, 588, "1 гектар", 44, INK); return rgb(A)

# ================================================================ football
def _persp(u, v, y0=470, y1=1080, w0=1500, w1=3300):
    """pitch plane: u -1..1 across, v 0 far .. 1 near"""
    k = v ** 1.55; return 960 + u * (w0 + (w1 - w0) * k) / 2, y0 + (y1 - y0) * k
def crowd_tex(A, x0, y0, x1, y1, step, seed, night=False):
    rng = random.Random(seed); y = y0; pal = [(206, 60, 56), (62, 108, 186), (240, 200, 70), (236, 236, 240), (70, 150, 96), (120, 74, 150), (40, 44, 58)]
    while y < y1:
        s = step * (.8 + .5 * (y - y0) / (y1 - y0)); x = x0 + rng.uniform(0, s)
        while x < x1:
            d = .62 if night else 1; col = tuple(int(v * d) for v in rng.choice(pal)); yy = y + rng.uniform(-s * .15, s * .15); A.ell(x, yy + s * .55, s * .38, s * .5, col); A.ell(x, yy, s * .25, s * .28, tuple(int(v * d) for v in rng.choice([(246, 197, 154), (230, 178, 134), (214, 160, 118)]))); A.ell(x, yy - s * .12, s * .26, s * .2, tuple(int(v * d) for v in rng.choice([(40, 30, 26), (70, 48, 34), (30, 28, 32), (150, 110, 70)]))); x += s * rng.uniform(.85, 1.12)
        y += s * .85
def goal(A, x, y, w, h, dep=70, net=(235, 238, 244)):
    """front view goal: y = ground line"""
    for i in range(int(w / 26) + 1): X = x - w / 2 + i * w / int(w / 26); A.line([(X, y - h), (x + (X - x) * .86, y - h + dep * .5), (x + (X - x) * .86, y - 14)], net + (150,), 1.6)
    for j in range(int(h / 24) + 1): Y = y - h + dep * .5 + j * (h - dep * .5 - 14) / int(h / 24); A.line([(x - w / 2, y - h + j * h / int(h / 24)), (x - w * .43, Y), (x + w * .43, Y), (x + w / 2, y - h + j * h / int(h / 24))], net + (150,), 1.6)
    for X in (x - w / 2, x + w / 2): A.box(X - 9, y - h, X + 9, y, (248, 248, 250), 5, 3)
    A.box(x - w / 2 - 9, y - h - 9, x + w / 2 + 9, y - h + 9, (248, 248, 250), 5, 3)
@disk
def stadium(kind='school', gx=0):
    """kind: school (day, small stand, the school behind) or pro (night, floodlights, 3 tiers). gx != 0 draws a goal there."""
    pro = kind == 'pro'; hy = 520
    A = base(full([(0, (10, 16, 40)), (.35, (30, 46, 92)), (1, (30, 46, 92))] if pro else [(0, (72, 142, 214)), (.45, (186, 222, 244)), (1, (186, 222, 244))]))
    if pro:
        A.box(-20, 130, 1940, 500, (44, 48, 66), 0, 0); [crowd_tex(A, 0, y0, 1920, y1, st, 3 + y0, True) for y0, y1, st in ((150, 250, 17), (282, 440, 21))]; A.box(-20, 256, 1940, 280, (196, 200, 212), 6, 2); A.box(-20, 112, 1940, 140, (70, 76, 100), 6, 2); A.solid([(-20, 60), (1940, 60), (1940, 112), (-20, 112)], (86, 92, 116), 10, ow=3)
        for x in (180, 640, 1280, 1740): [A.ell(x + i * 26 - 52, 84 + j * 20 - 8, 9, 7, (255, 255, 240)) for i in range(5) for j in range(2)]; A.glow(x, 84, 330, (220, 235, 255), .5)
        A.box(-20, 446, 1940, 520, (24, 28, 44), 4, 2); [A.text(170 + i * 400, 484, s, 38, col) for i, (s, col) in enumerate((("АЙБЕК ФК", (255, 214, 40)), ("ҚиялLab", (255, 110, 100)), ("АЛҒА!", WHITE), ("АЙБЕК ФК", (255, 214, 40)), ("ҚиялLab", (255, 110, 100))))]
    else:
        clouds_real(A, 20, 330, 5, .95, cover=.5); rng = random.Random(3)
        for x in range(-40, 1960, 62): tree(A, x + rng.uniform(-14, 14), 470 + rng.uniform(-6, 6), rng.uniform(.42, .6), x, .86 + rng.random() * .14)
        A.box(1130, 170, 1840, 470, ((240, 216, 172), (220, 190, 146)), 8, 3); A.box(1115, 152, 1855, 178, (186, 84, 66), 5, 3); [A.box(1168 + i * 88, 206 + j * 88, 1222 + i * 88, 262 + j * 88, ((176, 214, 236), (104, 144, 176)), 5, 2.5) for i in range(8) for j in range(3)]; A.text(1485, 189, "", 20)
        A.solid([(60, 470), (60, 330), (980, 330), (980, 470)], (150, 156, 168), 6, ow=3); [A.box(70, 340 + j * 33, 970, 358 + j * 33, (62 + j * 6, 112 + j * 8, 172), 4, 2) for j in range(4)]; crowd_tex(A, 84, 330, 700, 440, 31, 5)
        A.box(-20, 462, 1940, 520, (238, 240, 244), 4, 2.5); [A.text(200 + i * 390, 491, s, 32, col) for i, (s, col) in enumerate((("№ 7 МЕКТЕП", (40, 90, 160)), ("ҚиялLab", (210, 50, 50)), ("АЛҒА!", (40, 130, 80)), ("№ 7 МЕКТЕП", (40, 90, 160)), ("ҚиялLab", (210, 50, 50))))]
    # mown grass in perspective + real blades texture
    w, h = A.w, int((1080 - hy) * SS); Y, X = np.mgrid[0:h, 0:w]; v = np.clip(Y / h, 1e-4, 1); vv = v ** (1 / 1.55); stripe = (np.floor(vv * 9) % 2); n = noise2(w, h, 26 * SS, 2, 4); n2 = noise2(w, h, 260 * SS, 5, 3); g = lerp3((64, 132, 52), (88, 160, 64), stripe * .8 + .1) + ((n - .5) * 46 + (n2 - .5) * 30)[..., None]; g *= (.84 + .2 * v)[..., None]
    if pro: g *= np.array([.82, .95, .9])
    A.img.paste(to_img(g), (0, int(hy * SS))); W_ = (244, 248, 244, 225); P = lambda u, q: _persp(u, q, hy)
    if gx: L = lambda x, y: (gx + x, y); A.line([(0, 700), (1920, 700)], W_, 6); A.line([L(-420, 700), L(-500, 800), L(500, 800), L(420, 700)], W_, 7); A.line([L(-760, 700), L(-960, 930), L(960, 930), L(760, 700)], W_, 8); A.ell(gx, 870, 11, 5, W_)
    else: A.line([P(-1.4, .14), P(1.4, .14)], W_, 5); A.line([P(0, .14), P(0, 1)], W_, 9); A.line([(960 + math.cos(a) * 330, P(0, .62)[1] + math.sin(a) * 92) for a in np.linspace(0, 2 * math.pi, 60)], W_, 7)
    if gx: goal(A, gx, 700, 560, 290)
    rng = random.Random(1); [A.line([(x, y), (x + rng.uniform(-5, 5), y - rng.uniform(10, 24))], (56, 118, 44) if rng.random() < .5 else (112, 182, 76), 3) for x, y in ((rng.uniform(0, 1920), rng.uniform(1010, 1090)) for _ in range(420))]
    return rgb(A)
@disk
def goal_spr(): A = Art(1000, 560, SS, 500, 500); goal(A, 0, 0, 860, 430, 90); return A.img
@disk
def ball_spr(k, r, q):
    """football rotated by q/12 turn"""
    A = Art(2 * r + 8, 2 * r + 8, k, r + 4, r + 4); A.ball(0, 0, r, r, (248, 248, 250), r * .06, r * .5); a0 = q / 12 * 2 * math.pi; pent = lambda x, y, s, a: [(x + math.cos(a + i * 2 * math.pi / 5) * s, y + math.sin(a + i * 2 * math.pi / 5) * s) for i in range(5)]
    A.flat(pent(0, 0, r * .33, a0), (34, 34, 42, 255))
    for i in range(5):
        a = a0 + i * 2 * math.pi / 5; A.line([(math.cos(a) * r * .33, math.sin(a) * r * .33), (math.cos(a) * r * .66, math.sin(a) * r * .66)], (90, 90, 98), r * .05); w = [(math.cos(a + j) * r * .95, math.sin(a + j) * r * .95) for j in (-.26, -.1, .1, .26)]; A.flat([(math.cos(a) * r * .66, math.sin(a) * r * .66)] + w, (34, 34, 42, 255))
    A.ell(-r * .35, -r * .42, r * .2, r * .13, (255, 255, 255, 120)); return A.img
def ball(c, x, y, r=40, rot=0.0, shadow=None):
    if shadow is not None: c.soft_shadow(x, shadow, r * 1.1, r * .25, 90)
    b = max(20, min(120, int(r / 10 + .99) * 10)); paste(c, scaled(('ball', b, int(rot * 12) % 12), ball_spr(SS, b, int(rot * 12) % 12), r / b), x - r - 4 * r / b, y - r - 4 * r / b)

# ================================================================ the palace
def _column(A, x, y0, y1, w, col=(246, 238, 222)):
    A.box(x - w * .5, y0 + w * .5, x + w * .5, y1 - w * .4, col, w * .4, 2, lit=.2, dark=.34); [A.line([(x + d * w, y0 + w * .55), (x + d * w, y1 - w * .5)], tuple(int(v * .86) for v in col), 1.6) for d in (-.28, -.1, .1, .28)]; A.box(x - w * .72, y0, x + w * .72, y0 + w * .5, col, 4, 2.5); A.box(x - w * .72, y1 - w * .42, x + w * .72, y1, col, 4, 2.5)
def _pwin(A, x, y, w, h, night, lit=True, arch=True):
    g = ((255, 236, 170), (250, 190, 96)) if night and lit else ((38, 46, 78), (22, 28, 52)) if night else ((190, 220, 240), (88, 130, 168)); fr = (250, 246, 236) if not night else (150, 146, 168)
    q = [(x - w / 2 - 7, y + 7), (x - w / 2 - 7, y - h)] + ([(x + math.cos(a) * (w / 2 + 7), y - h + math.sin(a) * w * .5) for a in np.linspace(math.pi, 2 * math.pi, 14)] if arch else []) + [(x + w / 2 + 7, y - h), (x + w / 2 + 7, y + 7)]; A.solid(q, fr, 4, ow=2.5); q2 = [(x + (a - x) * w / (w + 14), min(y, b + (6 if b < y - h + 1 else 0))) for a, b in q]; A.solid(q2, g, 5, ow=2); A.line([(x, y), (x, y - h - (w * .4 if arch else 0))], fr, 4); A.line([(x - w / 2, y - h * .5), (x + w / 2, y - h * .5)], fr, 4)
    if night and lit: A.glow(x, y - h * .5, h * 1.0, (255, 200, 110), .28)
@disk
def palace(night=False):
    d = .42 if night else 1.0; tint = lambda v: tuple(int(a * d * b) for a, b in zip(v, (.86, .9, 1.22) if night else (1, 1, 1)))
    A = base(full([(0, (10, 14, 38)), (.62, (44, 54, 104)), (1, (44, 54, 104))] if night else [(0, (74, 146, 216)), (.6, (200, 230, 246)), (1, (200, 230, 246))])); rng = random.Random(4)
    if night: [A.ell(rng.uniform(0, 1920), rng.uniform(0, 420), 1.6, 1.6, (255, 255, 255, 200)) for _ in range(110)]; m = moon_spr(SS); q = scaled('mp', m, .23); A.over(q, int(1590 * SS), int(60 * SS)); A.glow(1659, 129, 240, (210, 220, 255), .35)
    else: clouds_real(A, 10, 380, 9, .95)
    for x in range(-60, 2000, 90): tree(A, x, 690, rng.uniform(.8, 1.15), x + 7, .85 * (d if night else 1))
    W_ = tint((246, 234, 208)); W2 = tint((226, 208, 176)); R_ = tint((110, 128, 150))
    for x0, x1 in ((190, 700), (1220, 1730)): A.solid([(x0 - 26, 250), (x0 + 34, 176), (x1 - 34, 176), (x1 + 26, 250)], R_, 10, ow=3); A.box(x0, 246, x1, 700, (W_, W2), 10, 3); A.box(x0 - 16, 240, x1 + 16, 262, W_, 5, 2.5); A.box(x0 - 8, 460, x1 + 8, 476, W_, 4, 2); [(_pwin(A, x0 + 66 + i * 126, 440, 62, 116, night, (i + x0) % 3 != 0), _pwin(A, x0 + 66 + i * 126, 664, 62, 126, night, (i + x0) % 2 == 0)) for i in range(4)]
    A.box(660, 206, 1260, 700, (W_, W2), 10, 3)
    for x in (300, 1620): A.box(x - 58, 100, x + 58, 200, W_, 8, 3); A.solid([(x + math.cos(a) * 66, 104 + math.sin(a) * 78) for a in np.linspace(math.pi, 2 * math.pi, 24)], tint((74, 150, 160)), 20, ow=3); A.line([(x, 28), (x, -16)], tint((240, 196, 70)), 5); _pwin(A, x, 190, 34, 52, night)
    A.solid([(960 + math.cos(a) * 190, 130 + math.sin(a) * 140) for a in np.linspace(math.pi, 2 * math.pi, 30)], tint((74, 150, 160)), 34, ow=3.5); A.line([(960, -8), (960, -60)], tint((240, 196, 70)), 7); A.box(760, 122, 1160, 160, W_, 6, 3); [_pwin(A, x, 660, 78, 250, night, True) for x in (790, 1130)]
    A.solid([(620, 256), (960, 146), (1300, 256)], W_, 12, ow=3.5); A.solid([(712, 242), (960, 166), (1208, 242)], W2, 8, ow=2); A.ball(960, 212, 22, 22, tint((240, 196, 70)), 2.5); A.box(616, 252, 1304, 290, W_, 6, 3); [_column(A, x, 288, 702, 46, W_) for x in (664, 780, 884, 1036, 1140, 1256)]
    q = [(904, 700), (904, 440)] + [(960 + math.cos(a) * 56, 440 + math.sin(a) * 50) for a in np.linspace(math.pi, 2 * math.pi, 16)] + [(1016, 440), (1016, 700)]; A.solid(q, tint((126, 72, 42)) if not night else (255, 206, 120), 8, ow=3.5); A.line([(960, 392), (960, 700)], INK, 3)
    texture(A, [(0, 700), (620, 700), (500, 790), (0, 800)], tint((70, 138, 58)), tint((104, 170, 78)), 26, 2); texture(A, [(1300, 700), (1920, 700), (1920, 800), (1420, 790)], tint((70, 138, 58)), tint((104, 170, 78)), 26, 3); texture(A, [(0, 768), (1920, 768), (1920, 1080), (0, 1080)], tint((214, 198, 168)), tint((236, 224, 198)), 22, 4); texture(A, [(0, 768), (470, 768), (230, 1080), (0, 1080)], tint((66, 134, 54)), tint((100, 168, 74)), 26, 5); texture(A, [(1450, 768), (1920, 768), (1920, 1080), (1690, 1080)], tint((66, 134, 54)), tint((100, 168, 74)), 26, 6)
    [A.box(600 - j * 34, 700 + j * 17, 1320 + j * 34, 718 + j * 17, tint((238, 232, 220)), 4, 2.5) for j in range(4)]
    for x, y, s in ((90, 790, .95), (400, 770, .62), (1520, 770, .62), (1830, 790, .95)): tree(A, x, y, s, 3, d if night else 1, 1)
    if night: A.glow(960, 660, 460, (255, 200, 110), .4)
    return rgb(A)
@disk
def palace_bed():
    A = room((250, 238, 214), (236, 218, 184), (150, 98, 62), (112, 70, 44), 640, 150); G_ = (222, 176, 72)
    for x in range(80, 1920, 440): A.box(x, 120, x + 330, 590, (244, 230, 200), 6, 2.5); A.box(x + 14, 134, x + 316, 576, (250, 238, 212), 4, 1.5); 
    for x in (245, 1565): A.box(x - 130, 70, x + 130, 590, (252, 250, 244), 6, 3); A.solid([(x - 112, 580), (x - 112, 90), (x + 112, 90), (x + 112, 580)], ((150, 204, 240), (226, 240, 248)), 5, ow=2.5); clouds = None; A.line([(x, 90), (x, 580)], (252, 250, 244), 9); A.line([(x - 112, 330), (x + 112, 330)], (252, 250, 244), 9); [A.solid(spline([(x + sx * 90, 44), (x + sx * 200, 44), (x + sx * 196, 340), (x + sx * 214, 640), (x + sx * 130, 640), (x + sx * 128, 420)]), (150, 34, 50), 22, ow=3) for sx in (-1, 1)]; A.box(x - 230, 28, x + 230, 56, G_, 8, 3, 8)
    A.solid(spline([(560, 300), (700, 150), (960, 96), (1220, 150), (1360, 300), (1360, 640), (560, 640)]), (164, 40, 58), 34, ow=4); [A.ball(960 + (i - 3) * 104 + (52 if j % 2 else 0) - 26, 250 + j * 74, 10, 10, G_, 2) for j in range(4) for i in range(7)]; A.line(spline([(560, 300), (700, 150), (960, 96), (1220, 150), (1360, 300)], 10, False), G_, 16); chandelier(A, 960, 0, .8); return rgb(A)
def chandelier(A, x, y, s=1.0, night=False):
    G_ = (226, 178, 74); A.line([(x, y), (x, y + 70 * s)], G_, 7 * s)
    for r, yy, n in ((230, 170, 9), (130, 110, 6)):
        A.line([(x + math.cos(a) * r * s, y + (yy + math.sin(a) * r * .2) * s) for a in np.linspace(0, 6.3, 40)], G_, 9 * s)
        for i in range(n): a = i / n * 6.28; X, Y = x + math.cos(a) * r * s, y + (yy + math.sin(a) * r * .2) * s; A.line([(x, y + 70 * s), (X, Y)], (240, 214, 150), 2.5 * s); A.box(X - 6 * s, Y - 34 * s, X + 6 * s, Y, (252, 246, 230), 3, 1.5); A.ell(X, Y - 42 * s, 7 * s, 12 * s, (255, 236, 150)); A.glow(X, Y - 42 * s, 52 * s, (255, 226, 140), .5); [A.ell(X, Y + (12 + j * 13) * s, 4.5 * s, 6 * s, (226, 240, 250)) for j in range(3)]
    A.glow(x, y + 140 * s, 480 * s, (255, 226, 150), .22)
@disk
def palace_hall():
    """marble dining hall"""
    A = room((246, 236, 216), (230, 214, 186), (214, 204, 190), (186, 172, 156), 620, 0); G_ = (222, 176, 72); mb = [(0, 624), (1920, 624), (1920, 1080), (0, 1080)]; texture(A, mb, (208, 198, 186), (228, 220, 208), 90, 8)
    for i in range(-14, 34): A.line([(960 + (i * 150 - 960) * .6, 624), (960 + (i * 150 - 960) * 1.9, 1080)], (170, 156, 140), 2)
    for j in range(7): y = 624 + 456 * (j / 7) ** 1.7; A.line([(0, y), (1920, y)], (170, 156, 140), 2)
    for x in (170, 560, 1360, 1750): _column(A, x, 60, 640, 78, (244, 234, 214))
    for x in (365, 1555): A.box(x - 105, 150, x + 105, 470, G_, 10, 3); A.solid([(x - 86, 170), (x + 86, 170), (x + 86, 450), (x - 86, 450)], ((92, 120, 110), (54, 76, 70)), 8, ow=2); A.ball(x, 270, 38, 42, (228, 180, 138), 2); A.solid(spline([(x - 70, 450), (x - 52, 340), (x, 318), (x + 52, 340), (x + 70, 450)]), (60, 50, 84), 14, ow=2); A.solid([(x + math.cos(a) * 44, 258 + math.sin(a) * 42) for a in np.linspace(math.pi, 2 * math.pi, 16)], (50, 38, 32), 5, ow=2)
    A.box(690, 90, 1230, 600, (250, 246, 236), 8, 3); [A.solid([(x - 82, 590), (x - 82, 190)] + [(x + math.cos(a) * 82, 190 + math.sin(a) * 74) for a in np.linspace(math.pi, 2 * math.pi, 16)] + [(x + 82, 190), (x + 82, 590)], ((150, 206, 240), (214, 236, 226)), 6, ow=3) for x in (780, 960, 1140)]; A.box(-10, 40, 1930, 66, G_, 6, 2.5); chandelier(A, 960, 0, .95); return rgb(A)
@disk
def corridor(night=False):
    """long corridor in perspective; the giant door stands at the end"""
    f = .5 if night else 1; t_ = lambda v: tuple(int(a * f * b) for a, b in zip(v, (.95, .95, 1.2) if night else (1, 1, 1))); A = Art(1920, 1080, SS, bg=t_((236, 222, 194)) + (255,)); L, R_, T, B_ = 560, 1360, 40, 700
    A.solid([(0, -300), (1920, -300), (R_, T), (L, T)], (t_((250, 242, 226)), t_((226, 212, 184))), 0, ow=0); A.solid([(0, -300), (L, T), (L, B_), (0, 1080)], (t_((240, 226, 198)), t_((214, 196, 162))), 0, ow=0); A.solid([(1920, -300), (R_, T), (R_, B_), (1920, 1080)], (t_((232, 216, 186)), t_((206, 186, 152))), 0, ow=0); texture(A, [(L, B_), (R_, B_), (1920, 1080), (0, 1080)], t_((200, 188, 172)), t_((216, 206, 192)), 90, 3); A.solid([(790, B_), (1130, B_), (1420, 1080), (500, 1080)], (t_((176, 34, 46)), t_((144, 22, 36))), 0, ow=3); [A.line([(790 + sx * (340 if sx else 0) + (16 if not sx else -16), B_), ((500 if not sx else 1420) + (40 if not sx else -40), 1080)], t_((232, 186, 80)), 6) for sx in (0, 1)]
    for k in (0, .36, .62, .82):
        for sx in (0, 1): X = lerp(-60, L - 20, k) if not sx else 1920 - lerp(-60, L - 20, k); z = 1 - k * .72; Y0 = lerp(-300, T, k); Y1 = lerp(1080, B_, k) + 10; _column(A, X, Y0, Y1, 120 * z, t_((248, 238, 218)))
        for sx in (0, 1): X = lerp(-60, L - 20, k + .16) if not sx else 1920 - lerp(-60, L - 20, k + .16); z = 1 - (k + .16) * .72; Y = lerp(330, 350, k); A.glow(X, Y, 200 * z, (255, 214, 130), .65); A.box(X - 9 * z, Y, X + 9 * z, Y + 60 * z, t_((222, 176, 72)), 3, 2); A.ell(X, Y - 14 * z, 13 * z, 22 * z, (255, 240, 170))
    A.box(L, T, R_, B_, t_((232, 214, 180)), 0, 3); return rgb(A)
@disk
def bigdoor(open_=0):
    """the giant double door (900 x 690 sprite, origin = centre of the threshold)"""
    A = Art(900, 760, SS, 450, 700); G_ = (226, 178, 74); A.box(-330, -668, 330, 0, (250, 240, 218), 14, 4); A.solid([(-360, -640), (0, -698), (360, -640)], (250, 240, 218), 8, ow=4); A.box(-286, -616, 286, 0, (255, 236, 180) if open_ else (60, 36, 24), 4, 3)
    if open_: A.glow(0, -300, 420, (255, 246, 206), .9)
    for sx in (-1, 1):
        w = 280 * (1 - open_ / 10 * .72); xs = sorted((sx * 284, sx * (284 - w))); dy = 22 * open_ / 10; q = [(sx * 284, -612), (sx * (284 - w), -612 - dy), (sx * (284 - w), dy), (sx * 284, 0)]; A.solid(q, ((142, 82, 46), (98, 52, 30)), 16, ow=4)
        for y0, y1 in ((-590, -420), (-396, -226), (-202, -32)): A.box(xs[0] + w * .13, y0, xs[1] - w * .13, y1, (150, 88, 50), 10, 2.5); A.ball((xs[0] + xs[1]) / 2, (y0 + y1) / 2, w * .13, 38, G_, 2, 10)
        A.ball(sx * (284 - w + w * .1), -300, 13, 36, G_, 3, 8)
    return A.img
def door(c, x, y, s=1.0, open_=0.0, locks=0, t=0):
    """locks: how many padlocks are still closed (of 5)"""
    paste(c, scaled(('door', int(open_ * 10)), bigdoor(int(open_ * 10)), s), x - 450 * s, y - 700 * s)
    for i in range(5):
        if i < locks: paste(c, scaled('lock', lock_spr(), s * .62), x - 40 * s, y + (-545 + i * 104 - 45) * s)
@disk
def lock_spr():
    A = Art(130, 150, SS, 65, 60); A.line([(math.cos(a) * 30, 4 + math.sin(a) * 44) for a in np.linspace(math.pi, 2 * math.pi, 20)], INK, 22); A.line([(math.cos(a) * 30, 4 + math.sin(a) * 44) for a in np.linspace(math.pi, 2 * math.pi, 20)], (190, 196, 206), 14); A.box(-50, 2, 50, 80, ((250, 208, 90), (196, 136, 34)), 14, 4, 12); A.ell(0, 34, 10, 10, INK); A.flat([(-5, 38), (5, 38), (9, 62), (-9, 62)], INK + (255,)); return A.img

# ================================================================ cinema, garage, shop, small room, street
@disk
def cinema():
    A = base(full([(0, (24, 16, 30)), (.5, (48, 26, 44)), (1, (18, 10, 20))])); [A.solid([(sx, 0), (sx + (170 if sx == 0 else -170), 80), (sx + (170 if sx == 0 else -170), 640), (sx, 800)], (110, 26, 44), 40, ow=0) for sx in (0, 1920)]; A.box(300, 50, 1620, 560, (12, 10, 16), 6, 4); A.box(322, 72, 1598, 538, (236, 240, 248), 0, 0); A.glow(960, 300, 1000, (190, 206, 255), .3)
    for j in range(6):
        y = 610 + j * 84; w = 66 + j * 20; n = int(1920 / (w * 1.12)) + 2
        for i in range(n): x = (i - n / 2 + .5 + (.5 if j % 2 else 0)) * w * 1.12 + 960; A.box(x - w / 2, y, x + w / 2, y + 130, ((186, 40, 56), (112, 18, 34)), 14, 2.5, w * .2)
    return rgb(A)
@disk
def seat_row(): A = Art(1920, 300, SS, 0, 0); [A.box(20 + i * 192, 40, 196 + i * 192, 330, ((178, 36, 52), (100, 14, 30)), 24, 4, 36) for i in range(10)]; return A.img
@disk
def garage(night=False):
    A = room((188, 176, 158), (160, 146, 126), (128, 124, 120), (98, 94, 92), 700, 0, 6); texture(A, [(0, 704), (1920, 704), (1920, 1080), (0, 1080)], (116, 112, 109), (136, 132, 128), 40, 12); rng = random.Random(5)
    for j in range(9): [A.line([(x, 78 * j), (x, 78 * j + 78)], (142, 128, 108), 2) for x in range(-60 + (70 if j % 2 else 0), 1920, 140)]; A.line([(0, 78 * j), (1920, 78 * j)], (142, 128, 108), 2)
    A.box(1330, 130, 1860, 700, (120, 126, 134), 8, 4); [A.box(1340, 142 + j * 70, 1850, 206 + j * 70, ((174, 180, 186), (140, 146, 154)), 8, 2) for j in range(8)]                        # garage gate
    A.box(110, 150, 700, 430, (176, 128, 80), 8, 4); 
    for i, (x, L) in enumerate(((160, 150), (222, 190), (284, 130), (346, 170), (410, 210))): A.line([(x, 190), (x, 190 + L)], INK, 17); A.line([(x, 190), (x, 190 + L)], (186, 190, 198), 11); A.ball(x, 188, 19, 19, (186, 190, 198), 3, 6); A.ell(x, 180, 8, 8, (176, 128, 80))
    A.solid([(470, 200), (640, 200), (640, 226), (560, 230), (556, 380), (532, 380), (530, 230), (470, 226)], (176, 60, 50), 6, ow=3); A.box(80, 540, 760, 570, (150, 100, 60), 6, 3); [A.box(x, 570, x + 26, 760, (126, 82, 48), 5, 3) for x in (110, 700)]
    for x, col, h in ((150, (60, 110, 170), 80), (240, (210, 150, 40), 60), (320, (170, 50, 46), 96)): A.box(x - 32, 540 - h, x + 32, 540, col, 10, 3, 6)
    for y in (680, 640, 600): A.ball(870, y + 40, 78, 24, (44, 44, 50), 3, 12); A.ell(870, y + 34, 38, 9, (24, 24, 28))
    A.box(860, 120, 1190, 400, (240, 240, 234), 6, 5); A.solid([(876, 136), (1174, 136), (1174, 384), (876, 384)], ((148, 200, 236), (222, 240, 248)) if not night else ((16, 22, 52), (44, 52, 96)), 5, ow=2); A.line([(1025, 136), (1025, 384)], (240, 240, 234), 9); A.glow(560, 0, 620, (255, 230, 170), .34); return rgb(A)
def radio(c, x, y, s=1.0, t=0, on=True):
    c.rect(x - 90 * s, y - 100 * s, x + 90 * s, y, (150, 80, 50), 5 * s, r=12 * s); c.rect(x - 78 * s, y - 88 * s, x + 78 * s, y - 62 * s, (240, 224, 180), 3 * s); c.line([(x + 20 * s, y - 86 * s), (x + 20 * s, y - 64 * s)], (210, 50, 40), 4 * s); c.ell(x - 36 * s, y - 32 * s, 26 * s, 24 * s, (70, 50, 40), 4 * s); [c.ell(x + k * s, y - 32 * s, 11 * s, 11 * s, (230, 200, 130), 3 * s) for k in (24, 58)]; c.line([(x + 70 * s, y - 100 * s), (x + 120 * s, y - 190 * s)], (170, 174, 184), 5 * s)
    if on: [c.line([(x - 60 * s - j * 34 * s + math.sin(t * 9 + j + k) * 5, y - 150 * s - k * 9 * s - j * 20 * s) for k in range(5)], (255, 250, 230), 5 * s) for j in range(3)]
def _toy(flip): return scaled(('toy', flip), giraffe_spr(None, 0, 'calm', round(SS * .5, 3)), .144, flip)
@disk
def shop():
    A = room((214, 232, 214), (190, 214, 192), (178, 140, 98), (146, 108, 72), 700, 150, 9)
    for x in (70, 1350):
        A.box(x, 190, x + 500, 690, (156, 108, 66), 10, 4)
        for j in range(3): A.box(x + 14, 330 + j * 118, x + 486, 346 + j * 118, (126, 82, 48), 5, 2.5)
    rng = random.Random(3)
    for x in (70, 1350):
        for j in range(3):
            for i in range(4): T_ = _toy(i % 2 == 1); A.over(T_, int((x + 84 + i * 118 - (GOX if i % 2 == 0 else GW - GOX) * .072) * SS), int((330 + j * 118 - GOY * .072) * SS))
    A.box(560, 60, 1360, 200, (196, 54, 50), 12, 5, 24); A.text(960, 130, "ЖИРАФ ДҮКЕНІ", 78, (255, 236, 150)); return rgb(A)
def counter_desk(c, x0, x1, y, col=(150, 100, 60)): paste(c, _desk(int(x1 - x0), col), x0, y)
@disk
def _desk(w, col): A = Art(w + 8, 420, SS); A.box(4, 30, w - 4, 420, (col, tuple(int(v * .66) for v in col)), 14, 4); [A.box(40 + i * (w - 80) / 4, 80, 20 + (i + 1) * (w - 80) / 4, 400, tuple(int(v * .9) for v in col), 10, 2.5) for i in range(4)]; A.box(0, 4, w, 40, tuple(min(255, int(v * 1.25)) for v in col), 8, 4, 8); return A.img
@disk
def smallroom():
    """what is behind the giant door: a tiny plain room"""
    A = room((226, 208, 178), (202, 180, 146), (142, 100, 66), (108, 74, 48), 720, 130, 4); A.box(-20, -20, 420, 1100, (64, 40, 32), 0, 0); A.box(1500, -20, 1940, 1100, (64, 40, 32), 0, 0); A.box(396, -20, 424, 1100, (120, 76, 48), 8, 3); A.box(1496, -20, 1524, 1100, (120, 76, 48), 8, 3); A.box(820, 150, 1100, 440, (246, 242, 232), 6, 4); A.solid([(836, 166), (1084, 166), (1084, 424), (836, 424)], ((14, 18, 48), (46, 54, 100)), 4, ow=2); [A.ell(random.Random(i).uniform(846, 1074), random.Random(i + 50).uniform(176, 380), 2.2, 2.2, WHITE) for i in range(22)]; A.line([(960, 166), (960, 424)], (246, 242, 232), 8)
    A.line([(960, -10), (960, 60)], INK, 5); A.solid([(910, 104), (934, 58), (986, 58), (1010, 104)], (96, 140, 120), 7, ow=3); A.ell(960, 108, 16, 14, (255, 246, 190)); A.glow(960, 130, 620, (255, 220, 140), .5); return rgb(A)

# night city: static far layer + near buildings and the road that scroll past
def _tower(A, x, w, h, base_y, seed, night=True):
    rng = random.Random(seed); kind = rng.randrange(3); wall = rng.choice([(38, 44, 74), (50, 48, 78), (32, 50, 76), (58, 52, 72)]) if night else rng.choice([(214, 190, 160), (178, 190, 208), (226, 208, 178), (196, 170, 150)]); A.box(x, base_y - h, x + w, base_y, (wall, tuple(int(v * .72) for v in wall)), 9, 2.5)
    if kind == 0: A.box(x + w * .3, base_y - h - 26, x + w * .7, base_y - h, wall, 4, 2); A.line([(x + w / 2, base_y - h - 26), (x + w / 2, base_y - h - 80)], (90, 96, 120), 4); night and A.ell(x + w / 2, base_y - h - 80, 5, 5, (255, 70, 60))
    elif kind == 1: A.solid([(x, base_y - h), (x + w * .5, base_y - h - w * .28), (x + w, base_y - h)], tuple(int(v * .9) for v in wall), 5, ow=2.5)
    sx = 34; cols = max(2, int((w - 24) / sx)); sx = (w - 24) / cols
    for i in range(cols):
        for j in range(int((h - 40) / 46)):
            on_ = rng.random() < .46; col = rng.choice([(255, 224, 140), (255, 206, 110), (255, 238, 186), (190, 220, 255)]) if on_ and night else (24, 28, 50) if night else (120, 160, 190); X, Y = x + 12 + i * sx + 5, base_y - h + 24 + j * 46; A.box(X, Y, X + sx - 10, Y + 27, col, 0, 1.2)
            if on_ and night and rng.random() < .25: A.glow(X + sx / 2 - 5, Y + 13, 40, (255, 210, 120), .3)
@disk
def city_far():
    A = base(full([(0, (8, 10, 34)), (.45, (38, 36, 88)), (.72, (110, 72, 112)), (1, (110, 72, 112))])); rng = random.Random(8); [A.ell(rng.uniform(0, 1920), rng.uniform(0, 420), r, r, (255, 255, 255, rng.randrange(90, 240))) for r in [rng.choice([1, 1.3, 2]) for _ in range(150)]]; m = scaled('mc', moon_spr(SS), .36); A.glow(1530, 190, 330, (214, 222, 255), .42); A.over(m, int((1530 - 108) * SS), int((190 - 108) * SS)); clouds_real(A, 120, 460, 12, .3, (150, 140, 190), .5)
    x = -20
    while x < 1920: w = rng.uniform(70, 150); h = rng.uniform(120, 380); A.box(x, 760 - h, x + w, 760, (44, 40, 84), 0, 0); [A.flat([(X, Y), (X + 6, Y), (X + 6, Y + 9), (X, Y + 9)], (232, 196, 140, 170)) for X, Y in ((x + rng.uniform(6, w - 12), 760 - rng.uniform(12, h - 12)) for _ in range(int(h * w / 1500)))]; x += w + rng.uniform(-10, 24)
    A.solid([(0, 560), (1920, 560), (1920, 770), (0, 770)], (110, 72, 112), 0, ow=0) if False else None; return rgb(A)
CITYW = 3840
@disk
def city_near():
    A = Art(CITYW, 800, SS); rng = random.Random(21); x = 0; i = 0
    while x < CITYW - 60:
        w = min(rng.uniform(210, 370), CITYW - x); h = rng.uniform(330, 690)
        if CITYW - x - w < 200: w = CITYW - x
        _tower(A, x + 5, w - 10, h, 780, 100 + i); nm = [("ДҮКЕН", (240, 70, 70)), ("КИНО", (90, 200, 255)), ("НАН", (255, 190, 60)), ("ДӘРІХАНА", (80, 220, 130)), ("КІТАП", (240, 130, 220))][i % 5]
        if w > 210: A.box(x + 24, 690, x + w - 24, 780, ((255, 226, 150), (240, 176, 90)), 5, 3); [A.line([(x + 24 + j * (w - 48) / 3, 690), (x + 24 + j * (w - 48) / 3, 780)], (60, 50, 66), 5) for j in range(4)]; A.box(x + w / 2 - 88, 634, x + w / 2 + 88, 684, (24, 22, 40), 5, 3, 8); A.text(x + w / 2, 659, nm[0], 30, nm[1]); A.glow(x + w / 2, 660, 130, nm[1], .35)
        x += w; i += 1
    return A.img
@disk
def city_road():
    """road strip with wet reflections; repeats every CITYW/4 units"""
    w = CITYW // 4; A = Art(w, 330, SS); A.img.paste(grad(A.w, A.h, [(0, (70, 68, 88)), (.14, (92, 90, 108)), (.15, (42, 42, 58)), (1, (26, 26, 40))]).convert('RGBA')); [A.line([(x, 0), (x - 14, 44)], (58, 56, 74), 3) for x in range(0, w + 1, 80)]; A.box(-6, 42, w + 6, 56, (128, 126, 142), 4, 2); rng = random.Random(3)
    for x, col in ((130, (255, 200, 110)), (430, (255, 90, 90)), (700, (255, 214, 130)), (860, (110, 190, 255))): g = Art(w, 330, SS); g.flat([(x - 22, 60), (x + 22, 60), (x + 50, 330), (x - 50, 330)], col + (80,)); A.img.alpha_composite(g.img.filter(ImageFilter.GaussianBlur(16 * SS)))
    for x in range(0, w, 240): A.solid([(x + 24, 176), (x + 150, 176), (x + 136, 192), (x + 6, 192)], (236, 232, 214), 0, ow=0)
    return A.img
@disk
def lamp_spr(): A = Art(300, 640, SS, 150, 620); A.box(-8, -540, 8, 0, (70, 72, 90), 4, 2.5); A.solid(tube([(0, -530), (30, -566), (84, -572)], [7, 6, 6]), (70, 72, 90), 3, ow=2.5); A.box(66, -580, 122, -562, (90, 92, 110), 3, 2.5, 6); A.ell(94, -558, 24, 8, (255, 240, 180)); A.glow(94, -548, 150, (255, 220, 140), .75); return A.img
def city(c, off, blur=0):
    """night street, scrolled by `off` units"""
    c.img = city_far().copy(); c.d = ImageDraw.Draw(c.img); f = off * .55
    n = _mb(city_near(), blur, 'n'); x = -(f % CITYW)
    for k in (0, 1): paste(c, n, x + k * CITYW, 10)
    r = _mb(city_road(), blur * 1.6, 'r'); w = CITYW // 4; x = -(off % w)
    while x < 1920: paste(c, r, x, 780); x += w
    x = -(off % 760)
    while x < 1920 + 200: paste(c, lamp_spr(), x + 200 - 150, 826 - 620); x += 760
_mbc = {}
def _mb(im, b, key):
    """horizontal motion blur, cached"""
    b = int(b)
    if b < 2: return im
    if (key, b) not in _mbc: small = im.resize((max(1, im.width // b), im.height), Image.BOX); _mbc[(key, b)] = small.resize(im.size, Image.BICUBIC)
    return _mbc[(key, b)]
@disk
def light_spr(on): 
    A = Art(110, 560, SS, 55, 550); A.box(-7, -330, 7, 0, (70, 72, 88), 4, 2.5); A.box(-42, -540, 42, -320, (36, 38, 48), 8, 3.5, 16)
    for i, col in enumerate(((255, 60, 50), (255, 200, 50), (60, 220, 100))): y = -504 + i * 74; o = i == on; A.ball(0, y, 27, 27, col if o else tuple(v // 4 for v in col), 2.5); o and A.glow(0, y, 54, col, .8)
    return A.img
@disk
def street_day(sky=False):
    A = base(full([(0, (78, 150, 220)), (.65, (206, 232, 246)), (1, (206, 232, 246))])); clouds_real(A, 20, 420, 15, .95); rng = random.Random(31); x = -30; i = 0
    while x < 1920: w = rng.uniform(200, 300); _tower(A, x, w - 10, rng.uniform(220, 420), 720, 60 + i, False); x += w; i += 1
    [tree(A, x, 760, .85, x, 1) for x in range(60, 1950, 270)]; A.box(-10, 740, 1930, 800, (206, 204, 200), 5, 2.5); texture(A, [(0, 800), (1920, 800), (1920, 1080), (0, 1080)], (84, 84, 92), (110, 110, 118), 18, 5); [A.box(k * 330 + 40, 926, k * 330 + 220, 942, (240, 238, 228), 0, 0) for k in range(6)]; return rgb(A)
@disk
def school_yard():
    A = base(full([(0, (78, 150, 220)), (.65, (206, 232, 246)), (1, (206, 232, 246))])); clouds_real(A, 10, 380, 22, .95); [tree(A, x, 700, 1, x, 1) for x in (40, 200, 1720, 1880)]
    A.box(300, 190, 1620, 710, ((244, 220, 174), (226, 194, 148)), 10, 4); A.box(280, 168, 1640, 200, (190, 84, 66), 6, 3); [A.box(350 + i * 122, 300 + j * 150, 436 + i * 122, 400 + j * 150, ((184, 218, 238), (96, 138, 174)), 6, 3) for i in range(10) for j in range(2) if not (j == 1 and i in (4, 5))]; A.box(690, 214, 1230, 282, (62, 104, 170), 6, 3, 8); A.text(960, 248, "№ 7 МЕКТЕП", 48, WHITE); A.box(840, 470, 1080, 710, (250, 246, 236), 6, 4); [A.box(x, 490, x + 100, 708, (146, 92, 54), 9, 3) for x in (856, 964)]; [A.box(800 - j * 30, 706 + j * 16, 1120 + j * 30, 724 + j * 16, (214, 212, 208), 4, 2.5) for j in range(3)]
    texture(A, [(0, 752), (1920, 752), (1920, 1080), (0, 1080)], (188, 184, 178), (214, 210, 204), 20, 6); [A.line([(960 + (i * 190 - 960) * .8, 752), (960 + (i * 190 - 960) * 1.5, 1080)], (170, 166, 160), 2) for i in range(-3, 14)]; [A.line([(0, y), (1920, y)], (170, 166, 160), 2) for y in (800, 868, 960)]; return rgb(A)
@disk
def park(sunset=False):
    A = base(full([(0, (88, 86, 150)), (.4, (240, 150, 110)), (.66, (255, 214, 150)), (1, (255, 214, 150))] if sunset else [(0, (78, 150, 220)), (.65, (206, 232, 246)), (1, (206, 232, 246))])); clouds_real(A, 20, 420, 17, .9, (255, 206, 180) if sunset else WHITE); d = .74 if sunset else 1; rng = random.Random(2); [tree(A, x, 700 + rng.uniform(-10, 14), rng.uniform(.85, 1.2), x, d * rng.uniform(.8, 1)) for x in range(-20, 1980, 120)]; texture(A, [(0, 690), (1920, 690), (1920, 1080), (0, 1080)], tuple(int(v * d) for v in (70, 142, 58)), tuple(int(v * d) for v in (112, 178, 80)), 24, 5); texture(A, [(0, 880), (1920, 850), (1920, 960), (0, 1000)], tuple(int(v * d) for v in (206, 186, 150)), tuple(int(v * d) for v in (230, 214, 180)), 18, 6); return rgb(A)

MW = (1090, 120, 1660, 640)     # the window of Aibek's own room
@disk
def myroom(night=False):
    f = .5 if night else 1; k = lambda v: tuple(int(a * f * b) for a, b in zip(v, (.85, .9, 1.35) if night else (1, 1, 1))); A = room(k((206, 226, 236)), k((180, 206, 222)), k((190, 140, 94)), k((150, 104, 66)), 740, 150, 14); x0, y0, x1, y1 = MW
    A.box(x0 - 26, y0 - 26, x1 + 26, y1 + 26, k((250, 248, 240)), 8, 4); A.solid([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], ((14, 18, 54), (56, 60, 118)) if night else ((120, 184, 232), (220, 240, 250)), 0, ow=3)
    if night: rng = random.Random(4); [A.ell(rng.uniform(x0 + 8, x1 - 8), rng.uniform(y0 + 8, y0 + 330), 2, 2, WHITE) for _ in range(40)]
    rng = random.Random(9); X = x0 + 4
    while X < x1 - 40: w = min(rng.uniform(60, 110), x1 - 4 - X); h = rng.uniform(70, 190); A.box(X, y1 - h, X + w, y1 - 2, (44, 42, 84) if night else (186, 190, 206), 0, 2); [A.box(X + 8 + i * 20, y1 - h + 12 + j * 26, X + 19 + i * 20, y1 - h + 26 + j * 26, (255, 220, 130) if night and rng.random() < .5 else (90, 110, 150) if not night else (30, 32, 60), 0, 0) for i in range(int((w - 12) / 20)) for j in range(int((h - 16) / 26))]; X += w
    A.box(x0 - 50, y1 + 20, x1 + 50, y1 + 50, k((250, 248, 240)), 6, 3); [A.solid(spline([(x + a, 60), (x + b, 60), (x + b * .9, 360), (x + b, 720), (x + a, 720), (x + a * 1.02, 360)]), k((222, 120, 60)), 20, ow=3) for x, a, b in ((x0 - 60, -90, 60), (x1 + 60, -60, 90))]; A.box(x0 - 170, 44, x1 + 170, 64, k((150, 100, 62)), 5, 3, 8)
    A.box(90, 130, 330, 440, k((40, 120, 70)), 6, 4); A.text(210, 190, "ФУТБОЛ", 38, k((255, 230, 90))); A.ball(210, 320, 74, 74, k((246, 246, 248)), 4, 30); A.flat([(210 + math.cos(a) * 26, 320 + math.sin(a) * 26) for a in np.linspace(-1.57, 4.71, 5, False)], k((36, 36, 44)) + (255,)); A.box(420, 200, 760, 224, k((160, 108, 66)), 5, 3)
    for x, h, col in ((440, 90, (200, 70, 60)), (474, 110, (60, 110, 180)), (508, 84, (70, 150, 90)), (542, 104, (230, 180, 70)), (576, 92, (130, 80, 160))): A.box(x, 200 - h, x + 30, 200, k(col), 5, 2.5)
    A.ball(690, 162, 38, 38, k((70, 130, 200)), 3, 14); return rgb(A)
@disk
def classroom():
    A = room((250, 240, 214), (236, 222, 190), (196, 150, 104), (156, 112, 74), 760, 160, 16); A.box(420, 110, 1500, 600, (150, 100, 60), 10, 5); A.box(444, 134, 1476, 576, ((48, 104, 78), (34, 80, 60)), 16, 3); texture(A, [(446, 136), (1474, 136), (1474, 574), (446, 574)], (40, 92, 68), (62, 122, 92), 200, 3, .5); A.box(560, 600, 1360, 622, (150, 100, 60), 5, 3)
    A.box(40, 150, 330, 560, (250, 250, 246), 6, 4); A.solid([(56, 166), (314, 166), (314, 544), (56, 544)], ((130, 190, 236), (222, 240, 250)), 5, ow=2); tree(A, 230, 560, .8, 4) if False else None; A.line([(185, 166), (185, 544)], (250, 250, 246), 9); A.box(1600, 170, 1850, 470, (246, 240, 220), 6, 4); [A.text(1725, 214 + i * 48, z, 32, (70, 90, 150)) for i, z in enumerate(("7 × 6 = 42", "7 × 7 = 49", "7 × 8 = 56", "7 × 9 = 63", "7 × 10 = 70"))]; return rgb(A)
@disk
def bigbed():
    """the giant bed, seen from its foot: 1700 wide"""
    A = Art(1760, 560, SS, 880, 540); A.solid(spline([(-840, -250), (-600, -330), (0, -350), (600, -330), (840, -250), (850, -40), (-850, -40)]), (250, 248, 242), 26, ow=4); [A.solid(spline([(x - 190, -300), (x, -390), (x + 190, -300), (x + 170, -230), (x, -210), (x - 170, -230)]), (252, 250, 246), 24, ow=3.5) for x in (-560, 0, 560)]
    q = spline([(-860, -230), (-430, -270), (0, -250), (430, -270), (860, -230), (872, -30), (0, -14), (-872, -30)]); A.solid(q, ((190, 48, 66), (132, 22, 40)), 40, ow=4); [A.line(spline([(x, -246), (x + 18, -140), (x - 6, -26)], 8, False), (120, 18, 34), 3) for x in range(-760, 800, 190)]; A.line(spline([(-862, -205), (-430, -245), (0, -225), (430, -245), (862, -205)], 10, False), (232, 186, 80), 12); [A.ball(x, -8, 40, 24, (232, 186, 80), 3.5) for x in (-800, 800)]; return A.img
