"""What is new in «Егер өміріңді артқа қайтара алсаң ше?»: the red button, the other Aibeks, the rewind, the cookie tin, the room with nine boys."""
from sets import *   # noqa
from cast import _bz
from props import _breath
import numpy as np, engine as E
RD, RDD, RDL = (226, 38, 46), (158, 20, 30), (255, 116, 112)
WHOS = ('uyal', 'ekilik', 'mult', 'tatti', 'tatti', 'tatti', 'ashu')

# ---------------------------------------------------------------- the button
def btn0(c, x, y, down=False):
    d = 16 if down else 0
    c.ell(x, y + 34, 212, 196, (96, 14, 22), 9); c.ell(x, y + d, 212, 200, RDD, 9); c.ell(x, y - 6 + d, 196, 184, RD); c.ell(x, y + d, 142, 132, RDD, 0); c.ell(x, y + 5 + d, 136, 126, (214, 30, 40))
    c.d.arc([v * SS for v in (x - 176, y - 170 + d, x + 176, y + 160 + d)], 200, 262, fill=RDL, width=int(20 * SS))
    for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)): c.ell(x + a * 40, y + b * 38 + d, 21, 20, (92, 10, 18), 5); c.ell(x + a * 40 + 3, y + b * 38 + 5 + d, 13, 12, (52, 4, 10))
def btn(c, x, y, s, n=None, press=0.0, rot=0, t=0, hot=0.0, warm=0.0):
    """the red sewing button; n = the little counter fixed under it; hot 0..1 = it overheats"""
    if s < .02: return
    s > .18 and world.KEEP.append((x - 230 * s, y - 220 * s, x + 230 * s, y + 320 * s))
    if warm: lights(c, [(x, y, 460 * s, (255, 120, 90), .5 * warm + .06 * math.sin(t * 4))])
    j = hot * 7 * s; x += j * math.sin(t * 47); y += j * math.cos(t * 41)
    if n is not None:
        c.rect(x - 128 * s, y + 176 * s, x + 128 * s, y + 318 * s, mul((66, 70, 84), c.amb), 9 * s, r=26 * s); c.rect(x - 102 * s, y + 216 * s, x + 102 * s, y + 300 * s, (20, 26, 22), 5 * s, r=12 * s)
        c.text(x, y + 259 * s, str(n), 78 * s, (255, 92, 70) if (hot or isinstance(n, int) and n > 90) else (128, 255, 150), path=FB)
    put(c, ('btn', press > .5), 460, 470, 230, 225, lambda q, a, b: btn0(q, a, b, press > .5), x, y, s, rot)
    if hot:
        for k in range(6): u = (t * .5 + k / 6) % 1; r = (30 + 90 * u) * s; c.ell(x + math.sin(k * 2 + t) * 70 * s + 60 * u * math.sin(k) * s, y - (150 + 420 * u) * s, r, r * .9, tuple(int(120 + 80 * u) for _ in range(3)), 0) if u < .9 else None
def click(c, x, y, t, s=1.0):
    """СЫРТ! t = seconds since the press"""
    if not 0 <= t < .8: return
    for k in (0, 1): r = (180 + 900 * max(0, t - k * .12)) * s; w = 26 * (1 - t / .8); w > 1 and c.ell(x, y, r, r * .92, None, w, outline=(255, 120, 100) if k else WHITE)
    big_text(c, x, y - 300 * s, "СЫРТ!", 150 * s, pop(t, .02, .16), fill=(255, 226, 70))
def finger_(c, x, y, k, s=1.0, sleeve=(9, 142, 149), flip=1):
    """a hand comes down with the thumb on (x, y); k 0..1"""
    Y = y - 300 * (1 - k) * s; X = x + flip * 160 * (1 - k) * s
    c.line([(X, Y), (X + flip * 190 * s, Y - 210 * s)], OUT, 104 * s); c.line([(X, Y), (X + flip * 190 * s, Y - 210 * s)], SKIN, 88 * s); c.ell(X, Y, 44 * s, 44 * s, SKIN)
    c.ell(X + flip * 300 * s, Y - 300 * s, 180 * s, 165 * s, SKIN, 9 * s); [c.ell(X + flip * (150 + 52 * j) * s, Y - (150 - 26 * j) * s, 56 * s, 48 * s, SKIN, 8 * s) for j in range(4)]; c.line([(X + flip * 340 * s, Y - 340 * s), (X + flip * 900 * s, Y - 800 * s)], OUT, 176 * s); c.line([(X + flip * 340 * s, Y - 340 * s), (X + flip * 900 * s, Y - 800 * s)], SKIN, 158 * s)
    q = [(X + flip * 500 * s, Y - 660 * s), (X + flip * 720 * s, Y - 420 * s), (X + flip * 1300 * s, Y - 860 * s), (X + flip * 1050 * s, Y - 1160 * s)]; c.poly(q, sleeve, 9 * s)
def palm_(c, x, y, s=1.0):
    """an open hand holding something (seen from above), arm from below"""
    c.line([(x, y + 160 * s), (x + 40 * s, y + 900 * s)], OUT, 196 * s); c.line([(x, y + 160 * s), (x + 40 * s, y + 900 * s)], SKIN, 178 * s)
    for a, h in ((-150, 250), (-58, 300), (40, 292), (130, 246)): c.line([(x + a * s, y), (x + a * 1.25 * s, y - h * s)], OUT, 92 * s); c.ell(x + a * 1.25 * s, y - h * s, 46 * s, 46 * s, OUT); c.line([(x + a * s, y), (x + a * 1.25 * s, y - h * s)], SKIN, 76 * s); c.ell(x + a * 1.25 * s, y - h * s, 38 * s, 38 * s, SKIN)
    c.line([(x + 150 * s, y + 90 * s), (x + 300 * s, y - 60 * s)], OUT, 100 * s); c.ell(x + 300 * s, y - 60 * s, 50 * s, 50 * s, OUT); c.ell(x, y + 40 * s, 218 * s, 200 * s, SKIN, 8 * s); c.line([(x + 130 * s, y + 90 * s), (x + 300 * s, y - 60 * s)], SKIN, 84 * s); c.ell(x + 300 * s, y - 60 * s, 42 * s, 42 * s, SKIN)
    c.poly([(x - 130 * s, y + 620 * s), (x + 190 * s, y + 600 * s), (x + 230 * s, y + 1100 * s), (x - 120 * s, y + 1100 * s)], (9, 142, 149), 9 * s)

# ---------------------------------------------------------------- the Aibeks who stayed behind
DEF = {'uyal': ('sad', 'down'), 'ekilik': ('sad', 'down'), 'mult': ('smile', 'down'), 'tatti': ('happy', 'down'), 'ashu': ('think', 'hips'), 'unsiz': ('sad', 'phone'), 'aibek': ('cool', 'down')}
def ab(c, x, y, s, t=0, who='aibek', face=None, arms=None, pose='stand', cup_=True, steam=0, blush=None, name=False, say=None, **kw):
    """Aibek or one of his mistakes; the mark tells them apart, the clothes are the same"""
    f0, a0 = DEF[who]; face = face or f0; arms = arms or a0; r = Q.STATE.get('role'); role = 'all' if r == 'all' else (say or who)
    if who == 'tatti' and arms == 'down': arms = 'wave0'
    A = 'down' if arms == 'wave0' else arms
    aibek(c, x, y, s, t, role=role, face=face, arms=A, pose=pose, **kw)
    q = y + (_breath(x, s, dict(kw, pose=pose)) if pose != 'sit' else 0) + (150 * s if pose == 'sit' else 0); hy = q - 690 * s; am = c.amb; col = lambda k: mul(k, am)
    if who == 'uyal' or blush: k = blush or 1; [c.ell(x + d * 72 * s, hy + 26 * s, 28 * s * k, 19 * s * k, col((240, 78, 84))) for d in (-1, 1)]; [c.line([(x + (d * 72 - 10 + 11 * j) * s, hy + 34 * s), (x + (d * 72 - 4 + 11 * j) * s, hy + 18 * s)], col((190, 40, 50)), 4 * s) for d in (-1, 1) for j in range(2)]
    if who == 'ekilik': c.rect(x - 46 * s, hy - 136 * s, x + 46 * s, hy - 46 * s, col((255, 253, 246)), 5 * s, r=8 * s); c.text(x, hy - 90 * s, "2", 84 * s, (224, 30, 40), path=FB)
    if who == 'ashu':
        for d in (-1, 1): c.line([(x + d * 14 * s, hy - 14 * s), (x + d * 68 * s, hy - 46 * s)], OUT, 15 * s)
        c.ell(x, hy + 48 * s, 34 * s, 15 * s, col(SKIN)); r == role or c.d.arc([v * SS for v in (x - 28 * s, hy + 38 * s, x + 28 * s, hy + 72 * s)], 200, 340, fill=OUT, width=int(8 * s * SS)); r == role and c.ell(x, hy + 52 * s, 24 * s, (6 + 17 * Q.STATE.get('talk', 0)) * s, (130, 30, 40), 6 * s)
        vx = x + 86 * s; vy = hy - 88 * s; [c.line([(vx + a * s, vy + b * s), (vx + p * s, vy + e * s)], RD, 7 * s) for a, b, p, e in ((-16, -5, -5, -5), (-5, -5, -5, -16), (5, -16, 5, -5), (5, -5, 16, -5), (-16, 5, -5, 5), (-5, 5, -5, 16), (5, 16, 5, 5), (5, 5, 16, 5))]
    if who == 'tatti':
        [c.ell(x + a * s, hy + b * s, g * s, g * .8 * s, col((255, 246, 240)), 3.5 * s) for a, b, g in ((-44, 40, 13), (46, 34, 15), (-26, 66, 12), (30, 68, 14))]; arms == 'wave0' and icecream(c, x + 106 * s, q - 250 * s, .62 * s)
    if who == 'mult':
        c.rect(x + 38 * s, hy + 14 * s, x + 84 * s, hy + 36 * s, col((250, 226, 190)), 4 * s, r=8 * s); c.line([(x + 54 * s, hy + 18 * s), (x + 54 * s, hy + 32 * s)], OUT, 3 * s); c.line([(x + 68 * s, hy + 18 * s), (x + 68 * s, hy + 32 * s)], OUT, 3 * s)
        A == 'down' and ball(c, x - 128 * s, q - 300 * s, 52 * s, .3)
    if who == 'unsiz':
        for d in (-1, 1): c.d.arc([v * SS for v in (x + (d * 38 - 22) * s, hy - 6 * s, x + (d * 38 + 22) * s, hy + 26 * s)], 25, 155, fill=col((150, 104, 110)), width=max(1, int(6 * s * SS)))
        if cup_ and A == 'phone': tcup(c, x, q - 425 * s, .85 * s, steam=steam, t=t)
    if name: label(c, x, hy - 200 * s, name, 38, bg=(220, 50, 60))
def ghost_(c, fn, a):
    """draw with fn at opacity a (somebody melting into the air)"""
    if a >= .99: return fn(c)
    b = c.img.copy(); n = len(world.BUBBLES); fn(c); a <= .02 and world.BUBBLES.__delitem__(slice(n, None)); c.img = Image.blend(b, c.img, max(0, a)); c.d = ImageDraw.Draw(c.img)
def melt(c, x, y, s, t, k, who, **kw):
    """he says goodbye and turns into light; k 0..1"""
    ghost_(c, lambda q: ab(q, x, y - 60 * k * s, s, t, who, **kw), 1 - k)
    if 0 < k < 1: rng = random.Random(4); [lights(c, [(x + rng.uniform(-150, 150) * s + 40 * math.sin(t * 2 + j) * s, y - rng.uniform(60, 860) * s - 420 * k * s, rng.choice([16, 24, 34]) * s * (1.2 - k), (255, 236, 150), .9)]) for j in range(22)]
VAR = [('aibek', 'cool', 'down'), ('aibek', 'surprised', 'down'), ('uyal', None, None), ('ekilik', None, None), ('aibek', 'happy', 'up'), ('tatti', None, None), ('ashu', None, None), ('aibek', 'think', 'think'), ('mult', None, None), ('aibek', 'smile', 'wave'), ('aibek', 'scared', 'up'), ('aibek', 'sad', 'down')]
def mini(c, x, y, s, k=0, t=0, face=None, arms=None, plain=False, hop=0):
    """cheap Aibek for crowds"""
    who, f, a = VAR[k % len(VAR)]; who = 'aibek' if plain else who; f = face or f; a = arms or a
    def fn(q, X, Y): h = len(world.HEADS), len(world.BUBBLES), len(world.FRAME_CHARS); T = Q.STATE.get('T', 0); r = Q.STATE.get('role'); Q.STATE.update(T=0, role=None); ab(q, X, Y, .5, .3, who, face=f, arms=a, shadow=False); Q.STATE.update(T=T, role=r); del world.HEADS[h[0]:], world.BUBBLES[h[1]:], world.FRAME_CHARS[h[2]:]
    j = abs(math.sin(t * 6 + k * 1.7)) * hop if hop else math.sin(t * 2.3 + k) * 2; put(c, ('mini', who, f, a), 420, 520, 210, 480, fn, x, y - j, s / .5)
def crowd100(c, t, y0=640, y1=1060, s0=.26, s1=.56, rows=6, face=None, arms=None, seed=1, hop=0, gap=None, plain=False):
    """gap = (x, half width): nobody stands there"""
    rng = random.Random(seed)
    for r in range(rows):
        u = r / max(1, rows - 1); s = lerp(s0, s1, u); y = lerp(y0, y1, u); n = int(1980 / (250 * s)) ; 
        for i in range(n + 1):
            x = (i + .5 * (r % 2)) * 1960 / n + rng.uniform(-14, 14); k = rng.randrange(12)
            if gap and abs(x - gap[0]) < gap[1]: continue
            mini(c, x, y + rng.uniform(-8, 8), s, k, t, face, arms, plain, hop)

# ---------------------------------------------------------------- time runs back
def vhs(c, t, k=1.0, mark=True):
    """the picture of a tape being rewound"""
    if k <= 0: return
    im = c.img; a = np.asarray(im).copy(); h, w = a.shape[:2]; rng = np.random.default_rng(int(t * 30)); g = a.mean(2, keepdims=True); a = (a * .62 + g * np.array([.32, .4, .5]) * .9).clip(0, 255).astype(np.uint8)
    for _ in range(5): y = int(rng.uniform(0, h)); q = int(rng.uniform(16, 70) * SS); a[y:y + q] = np.roll(a[y:y + q], int(rng.uniform(-150, 150) * k) * int(SS), 1)
    for j in range(3): y = int(((t * 1.9 + j / 3) % 1) * h); a[y:y + int(9 * SS)] = 235; a[y + int(9 * SS):y + int(30 * SS)] = (a[y + int(9 * SS):y + int(30 * SS)] * .6 + 90).astype(np.uint8)
    a[::max(2, int(6 * SS))] = (a[::max(2, int(6 * SS))] * .8).astype(np.uint8); c.img = Image.fromarray(a); c.d = ImageDraw.Draw(c.img)
    if mark:
        for d in (0, 1): X = 850 + d * 130 - 14 * math.sin(t * 14); c.poly([(X, 540), (X + 124, 460), (X + 124, 620)], WHITE, 9)
def rewind(A, B_, SH, dur, mark=True, end=0.0):
    """a shot that really plays the film backwards from time A to time B_"""
    def f(c, t, s):
        T = Q.STATE['T']; u = clamp(t / max(.01, dur)); tm = lerp(A, B_, ease(u)); sh = max((q for q in SH if q.start <= tm and q.fn is not s.fn), key=lambda q: q.start); E.set_state(tm); Q.STATE['role'] = None; Q.STATE['bubble'] = False
        sh.fn(c, tm - sh.start, sh); world.BUBBLES.clear(); E.set_state(T); vhs(c, t, 1, mark)
    f.flat = True; return f

# ---------------------------------------------------------------- things
def tin(c, x, y, s=1.0, open_=False, lid=0.0):
    """the round blue tin of Danish biscuits, side view; (x, y) = bottom middle"""
    def f(q, X, Y):
        q.ell(X, Y - 30, 250, 60, (24, 62, 140), 9); q.rect(X - 250, Y - 190, X + 250, Y - 30, (34, 84, 176)); q.line([(X - 250, Y - 190), (X - 250, Y - 30)], OUT, 9); q.line([(X + 250, Y - 190), (X + 250, Y - 30)], OUT, 9); q.ell(X, Y - 34, 244, 54, (34, 84, 176)); q.text(X, Y - 78, "ПЕЧЕНЬЕ", 68, (255, 226, 120), path=FB); [q.ell(X + d * 206, Y - 92, 11, 11, (255, 226, 120)) for d in (-1, 1)]
        q.ell(X, Y - 190, 250, 60, (206, 214, 230), 9); q.ell(X, Y - 184, 226, 48, (120, 130, 156), 5); [q.ell(X + math.cos(k * 1.3) * 160 * (k % 3) / 2, Y - 186 + math.sin(k * 1.3) * 24, 26, 15, [(240, 196, 60), (90, 180, 210), (240, 240, 240), (120, 200, 120), (220, 120, 180)][k % 5], 4) for k in range(14)]
    put(c, 'tin', 560, 320, 280, 290, f, x, y, s)
    if not open_ or lid: tinlid(c, x + 330 * lid * s, y - (196 + 200 * lid) * s, s, 50 * lid)
def tinlid(c, x, y, s=1.0, rot=0):
    def f(q, X, Y): q.ell(X, Y + 26, 262, 66, (24, 62, 140), 9); q.rect(X - 262, Y, X + 262, Y + 26, (24, 62, 140)); q.ell(X, Y, 262, 66, (44, 100, 200), 9); q.ell(X, Y, 200, 46, (60, 124, 226), 5); [q.ell(X + a * 70, Y + b * 12, 40, 14, (226, 170, 90), 4) for a, b in ((-1, 1), (0, -1), (1, 1))]
    put(c, 'tinlid', 560, 200, 280, 90, f, x, y, s, rot)
def intin(c, seed=3):
    """looking down into the open tin: buttons, threads, a needle"""
    c.img.paste((150, 104, 66), (0, 0, *c.img.size)); [c.line([(0, y), (1920, y + 30)], (134, 90, 56), 5) for y in range(20, 1100, 120)]; c.ell(960, 560, 900, 700, (28, 70, 150), 12); c.ell(960, 560, 840, 645, (190, 200, 218), 8); c.ell(960, 575, 800, 610, (128, 138, 162))
    rng = random.Random(seed); C = [(240, 196, 60), (90, 180, 210), (246, 246, 246), (120, 200, 120), (220, 120, 180), (70, 74, 90), (190, 130, 80), (150, 120, 210)]
    for k in range(120):
        a = rng.uniform(0, 6.283); d = rng.uniform(0, 1) ** .5; x, y, r = 960 + math.cos(a) * d * 740, 575 + math.sin(a) * d * 540, rng.uniform(34, 62); col = rng.choice(C); c.ell(x, y + 5, r, r, tuple(int(v * .6) for v in col), 5); c.ell(x, y, r, r, col, 5); c.ell(x, y, r * .68, r * .68, tuple(int(v * .88) for v in col)); [c.ell(x + p * r * .22, y + q * r * .22, r * .11, r * .11, OUT) for p in (-1, 1) for q in (-1, 1)]
    for x, y, col in ((420, 420, (220, 60, 80)), (1500, 700, (60, 120, 210)), (1360, 260, (70, 170, 100))): c.rect(x - 60, y - 84, x + 60, y + 84, (222, 184, 130), 6, r=10); c.rect(x - 50, y - 60, x + 50, y + 60, col, 5); [c.line([(x - 50, y - 48 + k * 16), (x + 50, y - 42 + k * 16)], tuple(int(v * .75) for v in col), 4) for k in range(7)]
    c.line([(620, 840), (820, 780)], OUT, 13); c.line([(620, 840), (820, 780)], (214, 220, 230), 7)
def calendar(c, x, y, s=1.0, day="СЕЙСЕНБІ", num="", flip=0.0, col=RD):
    if s < .03: return
    c.rect(x - 150 * s, y - 170 * s, x + 150 * s, y + 170 * s, mul((255, 253, 246), c.amb), 7 * s, r=14 * s); c.rect(x - 150 * s, y - 170 * s, x + 150 * s, y - 84 * s, mul(col, c.amb), 7 * s, r=14 * s); [c.ell(x + d * 80 * s, y - 170 * s, 12 * s, 16 * s, (180, 186, 196), 4 * s) for d in (-1, 1)]
    c.text(x, y - 124 * s, "БҮГІН", 46 * s, WHITE, path=FB); c.text(x, y + 30 * s, day, min(54, 372 / max(1, len(day))) * s, OUT, path=FB); num and c.text(x, y + 104 * s, num, 48 * s, col, path=FB)
    if flip > 0: h = 250 * s * math.cos(flip * math.pi); c.poly([(x - 150 * s, y - 84 * s), (x + 150 * s, y - 84 * s), (x + 168 * s, y - 84 * s + h), (x - 132 * s, y - 84 * s + h)], (250, 246, 232), 6 * s)
def wardrobe(c, x, y, w, h, op=1.0, fn=None, col=(176, 116, 70)):
    """(x, y) = bottom middle; op = how far the doors are open; fn draws whoever is inside"""
    am = c.amb; dk = tuple(int(v * .7) for v in col); c.rect(x - w / 2 - 14, y - h - 14, x + w / 2 + 14, y, mul(col, am), 7, r=8); c.rect(x - w / 2, y - h, x + w / 2, y - 16, mul((60, 36, 28), am), 5); c.line([(x - w / 2, y - h + 34), (x + w / 2, y - h + 34)], mul((150, 150, 160), am), 9); [c.poly([(x + d * w * .3 - 26, y - h + 44), (x + d * w * .3 + 26, y - h + 44), (x + d * w * .3 + 34, y - h * .5), (x + d * w * .3 - 34, y - h * .5)], mul(k, am), 5) for d, k in ((-1, (70, 110, 170)), (1, (190, 90, 90)), (.1, (220, 190, 120)))]
    fn and fn(c)
    for d in (-1, 1):
        q = w / 2 * (1 - op) ; hx = x + d * w / 2; ix = hx - d * q; o = 70 * op * (h / 560); X2 = hx + d * w * .34 * op if q < w * .12 else ix; a = hx if q < w * .12 else ix; b = X2 if q < w * .12 else hx
        if q < w * .12: c.poly([(hx, y - h), (X2, y - h - o * .5), (X2, y + o * .5), (hx, y - 16)], mul(dk, am), 7); c.ell((hx + X2 * 3) / 4, y - h * .5, 8, 12, mul((240, 206, 110), am), 4)
        else: x0, x1 = min(ix, hx), max(ix, hx); c.rect(x0, y - h, x1, y - 16, mul(col, am), 7); c.rect(x0 + 16, y - h + 30, x1 - 16, y - h * .55, mul(dk, am), 5) if q > 60 else None; c.ell(ix + d * 20, y - h * .45, 9, 14, mul((240, 206, 110), am), 4)
def lowbed(c, x, y, w=600, t=0, col=AQ, who=None):
    """a bed on legs; (x, y) = floor, left end; there is a dark gap below"""
    am = c.amb; c.rect(x + 20, y - 130, x + w - 10, y - 12, (30, 22, 34)); who and who(c); [c.rect(X, y - 150, X + 26, y, mul((132, 84, 50), am), 6) for X in (x + 10, x + w - 36)]; c.rect(x - 10, y - 330, x + 24, y - 60, mul((150, 98, 60), am), 7, r=12); c.rect(x, y - 206, x + w, y - 130, mul((170, 112, 68), am), 7, r=8); c.rect(x + 16, y - 266, x + w - 4, y - 186, mul((250, 248, 244), am), 7, r=26); c.rect(x + 190, y - 278, x + w + 4, y - 150, mul(col, am), 7, r=24); [c.line([(x + 250 + k * 110, y - 274), (x + 230 + k * 110, y - 156)], mul(tuple(int(v * .86) for v in col), am), 6) for k in range(int((w - 230) / 110))]; c.ell(x + 104, y - 280, 86, 34, mul((255, 255, 255), am), 6)
def eyes(c, x, y, s, t, look=0): b = (t % 2.7) < .13; [(c.line([(x + d * 40 * s - 20 * s, y), (x + d * 40 * s + 20 * s, y)], WHITE, 6 * s) if b else (c.ell(x + d * 40 * s, y, 24 * s, 28 * s, WHITE, 3 * s), c.ell(x + d * 40 * s + look * 8 * s, y + 3 * s, 11 * s, 12 * s, OUT))) for d in (-1, 1)]
def tablew(c, x0, x1, y, h=230, col=(196, 140, 92)):
    am = c.amb; [c.rect(X, y, X + 30, y + h, mul(tuple(int(v * .8) for v in col), am), 6) for X in (x0 + 24, x1 - 54)]; c.rect(x0, y - 26, x1, y + 12, mul(col, am), 7, r=8)
def curtain(c, x0, x1, y0=60, y1=800, col=(224, 120, 56)): c.poly(spline([(x0, y0), (x1, y0), (x1 - 16, (y0 + y1) / 2), (x1 + 10, y1), (x0 - 10, y1), (x0 + 14, (y0 + y1) / 2)], 6), mul(col, c.amb), 7); [c.line([(x0 + (x1 - x0) * f, y0 + 30), (x0 + (x1 - x0) * f + 6, y1 - 20)], mul(tuple(int(v * .82) for v in col), c.amb), 6) for f in (.33, .66)]
def room9(c, t, m='eve', who=True, main='cool', mx=1190, arms='down', sil=False, wd=1.0, z=1.0, cx=960, cy=540, faces=None, cal=True, talk=True):
    """Aibek's room. who: the seven visible mistakes are there; sil: the ninth shows under the bed"""
    B9(c, m); f = faces or {}
    inw = (lambda q: (ab(q, 640, 792, .52, t, 'ashu', face=f.get('ashu')), ab(q, 775, 794, .5, t + 1, 'ekilik', face=f.get('ekilik'), arms=f.get('ea')))) if who else None
    wardrobe(c, 706, 806, 300, 500, wd if who else 0, inw)
    if who: ab(c, 1698, 812, .56, t, 'uyal', face=f.get('uyal'), look=(-1, 0)); curtain(c, 1716, 1850, 60, 800)
    cal and calendar(c, 990 - 50, 330, .5)
    lowbed(c, 20, 1000, 520, t, who=(lambda q: (eyes(q, 360, 930, .62, t, 1))) if sil else None)
    if who: [ab(c, x, 862 + 8 * math.sin(t * 3 + k), .44, t + k, 'tatti', pose='sit', face=f.get('tatti'), arms=f.get('ta')) for k, x in enumerate((130, 285, 440))]
    tablew(c, 1420, 1880, 800, 220); c.rect(1500, 742, 1640, 776, (90, 130, 200), 5, r=5); c.rect(1512, 718, 1628, 744, (230, 110, 90), 5, r=5)
    if who: ab(c, 1640, 1024, .32, t, 'mult', pose='sit', face=f.get('mult'), arms='down')
    main and ab(c, mx, 1040, .88, t, 'aibek', face=main, arms=arms)
@disk
def myeve():
    """Aibek's room in the evening: the lamp is on, it is dark outside"""
    from places import myroom, MW
    d = myroom(False).convert('RGB'); n = myroom(True).convert('RGB'); D = np.asarray(d).astype(int); w = np.zeros(D.shape[:2], bool); k = d.width / 1920; x0, y0, x1, y1 = (int(v * k) for v in MW); w[y0:y1, x0:x1] = True; w &= D[..., 2] >= D[..., 0] - 12
    im = np.asarray(tint(d, (255, 226, 190))).copy(); im[w] = (np.asarray(n)[w] * 1.15).clip(0, 255).astype(np.uint8); return Image.fromarray(im)
def B9(c, m, z=1.0, cx=960, cy=540, blur=0):
    from places import myroom
    n = m == 'night'; im = myeve() if m == 'eve' else myroom(n); am = None if n else (255, 236, 212) if m == 'eve' else amb(m) if m != 'day' else None
    if z > 1 or blur: bgz(c, im, z, cx, cy, blur, am)
    else: bg(c, im, am)
    if n: c.amb = (170, 176, 226)

@disk
def kwarm():
    """the kitchen in the evening with the lamp on"""
    d = kitchen('day').convert('RGB'); e = kitchen('eve').convert('RGB'); q = int(SS) if SS >= 1 else SS; b = tuple(int(v * d.width / 1920) for v in (900, 130, 1220, 372)); im = tint(d, (255, 226, 176)); cur = tint(d, (255, 214, 160)); w = e.crop(b); im.paste(w, b[:2]); return im
def kw(c, t=0, z=1.0, cx=960, cy=540, blur=0):
    im = kwarm(); (bgz(c, im, z, cx, cy, blur, (255, 238, 212)) if z > 1 or blur else bg(c, im, (255, 238, 212))); lights(c, [(960, 60, 900, (255, 226, 150), .30)])
def jar(c, x, y, s=1.0):
    def f(q, X, Y): q.rect(X - 62, Y - 170, X + 62, Y, (206, 232, 240), 6, r=16); q.rect(X - 54, Y - 120, X + 54, Y - 8, (178, 96, 40), 0, r=10); q.ell(X, Y - 120, 54, 12, (204, 122, 60)); q.rect(X - 50, Y - 190, X + 50, Y - 164, (190, 214, 224), 6, r=6); q.line([(X - 36, Y - 150), (X - 36, Y - 40)], WHITE, 8)
    put(c, 'jar', 160, 220, 80, 205, f, x, y, s)
def pan_(c, x, y, s=1.0):
    def f(q, X, Y): [q.rect(X + d * 120 - 24, Y - 96, X + d * 120 + 24, Y - 68, (60, 62, 72), 5, r=8) for d in (-1, 1)]; q.rect(X - 108, Y - 120, X + 108, Y, (206, 70, 62), 7, r=20); q.ell(X, Y - 120, 108, 24, (150, 40, 40), 7); q.ell(X, Y - 116, 92, 17, (188, 104, 48)); q.line([(X - 80, Y - 80), (X - 80, Y - 24)], (240, 130, 116), 9)
    put(c, 'pan_', 320, 170, 160, 158, f, x, y, s)
def vase_(c, x, y, s=1.0, fl=True):
    def f(q, X, Y):
        for a, col in ((-1, (240, 90, 120)), (0, (250, 200, 60)), (1, (150, 110, 220))): q.line([(X, Y - 170), (X + a * 60, Y - 280)], (70, 150, 80), 8); [q.ell(X + a * 60 + math.cos(k) * 20, Y - 290 + math.sin(k) * 20, 16, 16, col, 3) for k in np.arange(0, 6.2, 1.25)]; q.ell(X + a * 60, Y - 290, 11, 11, (255, 236, 150), 3)
        q.poly(spline([(X - 40, Y - 190), (X + 40, Y - 190), (X + 30, Y - 150), (X + 76, Y - 70), (X + 48, Y), (X - 48, Y), (X - 76, Y - 70), (X - 30, Y - 150)], 8), (90, 150, 210), 7); q.ell(X, Y - 190, 40, 11, (180, 100, 46), 6); q.line([(X - 40, Y - 70), (X + 40, Y - 70)], WHITE, 9)
    put(c, 'vase_', 220, 360, 110, 345, f, x, y, s)
def soap_(c, x, y, s=1.0):
    def f(q, X, Y): q.poly(spline([(X - 110, Y - 60), (X + 110, Y - 60), (X + 80, Y), (X - 80, Y)], 6), (120, 210, 190), 7); q.ell(X, Y - 60, 108, 20, (80, 170, 150), 7); q.ell(X, Y - 58, 90, 13, (184, 104, 50)); q.text(X, Y - 26, "САБЫН", 34, WHITE, path=FB)
    put(c, 'soap_', 250, 130, 125, 105, f, x, y, s)
def mugm(c, x, y, s=1.0, k=0):
    col = [(236, 96, 90), (96, 160, 220), (250, 206, 90), (120, 190, 130)][k % 4]
    def f(q, X, Y): q.ell(X + 62, Y - 56, 34, 34, None, 13, outline=OUT); q.rect(X - 56, Y - 116, X + 56, Y, col, 6, r=14); q.ell(X, Y - 116, 56, 14, (180, 100, 46), 6)
    put(c, ('mugm', k % 4), 220, 150, 90, 138, f, x, y, s)
def tea100(c, x0, x1, y, t, rows=4, s0=.42, s1=.72, dy=46, n0=17, k=1.0, st=True):
    """rows of anything that can hold tea"""
    rng = random.Random(8); m = 0; tot = sum(n0 - r * 2 for r in range(rows))
    for r in range(rows):
        s = lerp(s0, s1, r / max(1, rows - 1)); n = n0 - r * 2; yy = y + r * dy
        for i in range(n):
            m += 1; q = rng.randrange(9); x = lerp(x0, x1, (i + .5) / n) + rng.uniform(-8, 8)
            if m / tot > k: continue
            if q == 0: jar(c, x, yy, s * .8)
            elif q == 1: pan_(c, x, yy, s * .5)
            elif q == 2: vase_(c, x, yy, s * .55)
            elif q == 3: soap_(c, x, yy, s * .6)
            elif q in (4, 5): mugm(c, x, yy, s * .75, i + r)
            else: tcup(c, x, yy - 30 * s, s * .62)
            if st and (i + r) % 3 == 0: steam(c, x, yy - 110 * s, t + i, s * .7)
def thru(c, box, fn):
    """draw only inside a window"""
    a = c.img.copy(); fn(c); b = tuple(int(v * SS) for v in box); q = c.img.crop(b); a.paste(q, b[:2]); c.img = a; c.d = ImageDraw.Draw(a)
def erl(c, x, y, s, t=0, face='smile', arms='down', capk=1.0, bad=True, **kw):
    """Erlan; capk 1 = his blue cap is on, 0 = off (and the haircut is seen)"""
    friend(c, x, y, s, t, face=face, arms=arms, **kw); q = y + (_breath(x, s, kw) if kw.get('pose') != 'sit' else 150 * s); hy = q - 690 * s; am = c.amb
    if bad and capk < .5: [c.ell(x + a * s, hy + b * s, r * s, r * .8 * s, mul(SKIN, am), 0) for a, b, r in ((-62, -72, 20), (-6, -98, 24), (54, -76, 21), (82, -46, 13), (-92, -40, 11), (24, -72, 12))]; [c.line([(x + a * s, hy + b * s), (x + (a + e) * s, hy + (b - 38) * s)], mul((90, 60, 40), am), 9 * s) for a, b, e in ((-40, -96, -14), (32, -100, 10), (72, -86, 24), (-84, -70, -22), (12, -106, -4))]
    if capk > .02:
        z = 1 - capk; dy = -190 * z * s; dx = 170 * z * s; X = x + dx; Y = hy + dy; c.d.chord([v * SS for v in (X - 118 * s, Y - 150 * s, X + 118 * s, Y + 66 * s)], 180, 360, fill=mul((52, 96, 190), am), outline=OUT, width=int(6.5 * s * SS)); c.poly([(X - 40 * s, Y - 62 * s), (X - 120 * s, Y - 70 * s), (X - 184 * s, Y - 54 * s), (X - 180 * s, Y - 40 * s), (X - 60 * s, Y - 34 * s)], mul((36, 70, 150), am), 6 * s)
def korshi_(c, x, y, s, t=0, face='think', arms='hips', **kw):
    c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(120, 150, 90), pants=(70, 66, 74), ornament=False, hair=(110, 106, 104), mustache=(110, 106, 104), talk=world._say(c, 'korshi', x, y, s, 'stand'), **kw); hy = y + _breath(x, s, kw) - 690 * s
    [c.ell(x + a * s, hy + b * s, r * s, r * .8 * s, mul(SKIN, c.amb), 0) for a, b, r in ((-50, -80, 24), (30, -92, 26))]; [c.line([(x + d * 14 * s, hy - 14 * s), (x + d * 68 * s, hy - 44 * s)], (70, 66, 66), 15 * s) for d in (-1, 1)]
def rooster(c, x, y, s, t, tired=0):
    b = 14 * math.sin(t * 5) * s; c.poly(spline([(x - 60 * s, y - 60 * s), (x - 170 * s, y - 190 * s), (x - 90 * s, y - 180 * s), (x - 60 * s, y - 230 * s), (x - 10 * s, y - 110 * s)], 6), (40, 110, 90), 7 * s); c.poly(spline([(x - 90 * s, y - 90 * s), (x + 10 * s, y - 130 * s), (x + 60 * s, y - 230 * s + b), (x + 130 * s, y - 220 * s + b), (x + 120 * s, y - 60 * s), (x, y - 10 * s), (x - 70 * s, y - 30 * s)], 8), (214, 110, 50), 8 * s); [c.line([(x + d * 26 * s, y - 14 * s), (x + d * 26 * s, y + 46 * s)], (236, 180, 60), 11 * s) for d in (-1, 1)]
    hx, hy = x + 100 * s, y - 260 * s + b; [c.ell(hx - 30 * s + k * 26 * s, hy - 58 * s, 20 * s, 26 * s, (220, 40, 44), 5 * s) for k in range(3)]; c.ell(hx, hy, 56 * s, 54 * s, (240, 160, 80), 7 * s); c.poly([(hx + 46 * s, hy - 14 * s), (hx + 110 * s, hy + (-4 if tired else -30) * s), (hx + 48 * s, hy + 12 * s)], (250, 206, 70), 5 * s); c.poly([(hx + 46 * s, hy + 12 * s), (hx + 100 * s, hy + 26 * s), (hx + 40 * s, hy + 28 * s)], (240, 180, 50), 5 * s); c.ell(hx + 24 * s, hy + 50 * s, 13 * s, 24 * s, (220, 40, 44), 5 * s)
    if tired: c.line([(hx, hy - 12 * s), (hx + 30 * s, hy - 8 * s)], OUT, 7 * s); c.poly(spline([(hx - 64 * s, hy + 44 * s), (hx + 40 * s, hy + 60 * s), (hx + 30 * s, hy + 96 * s), (hx - 70 * s, hy + 84 * s)], 5), (90, 140, 220), 6 * s); c.rect(hx - 60 * s, hy + 80 * s, hx - 24 * s, hy + 150 * s, (90, 140, 220), 6 * s)
    else: c.ell(hx + 16 * s, hy - 12 * s, 13 * s, 13 * s, WHITE, 4 * s); c.ell(hx + 19 * s, hy - 12 * s, 6 * s, 6 * s, OUT)
def shards(c, x, y, u, s=1.0, tea_=True):
    """a cup in pieces; u 0 = whole, 1 = scattered"""
    rng = random.Random(6)
    for k in range(13): a = rng.uniform(0, 6.28); d = rng.uniform(60, 330) * u * s; r = rng.uniform(18, 38) * s; X = x + math.cos(a) * d; Y = y - abs(math.sin(a)) * d * .5 * (1 - u) * 2 + math.sin(a) * 40 * u * s; c.poly([(X + r * math.cos(a + j * 2.1 + u * 3), Y + r * .8 * math.sin(a + j * 2.1 + u * 3)) for j in range(3)], (252, 250, 246) if k % 3 else (220, 60, 70), 5 * s)
    tea_ and u > .1 and c.ell(x, y + 10 * s, 260 * u * s, 34 * u * s, (178, 104, 52))
