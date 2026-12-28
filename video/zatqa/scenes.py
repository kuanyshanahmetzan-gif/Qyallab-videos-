"""«Егер кез келген затқа айнала алсаң ше?», part 1: all scenes (16:9), driven by the word timings of the voice.
go(T, fn, cam, trans) starts a shot at T; it lasts until the next one."""
from sets import *   # noqa
from cast import _bz
from places import stadium, street_day, school_yard, classroom, myroom, park

def go(T, fn, cam=None, trans='cut'): SH.append(Shot(T, T + 1, fn, cam=cam or push(1.0, 1.08), trans=trans, tdur=.5 if trans in ('dip', 'fade') else .28))
def P_(s, t, T, d=.25): return pop(t, at(s, T), d)
def on(s, t, T): return t >= at(s, T)
def sg(s, t, T, d=.5): return seg(t, at(s, T), at(s, T) + d)
def flat(fn): fn.flat = True; return fn
def flash(c, k, col=(255, 255, 255)):
    if k > 0: c.img = Image.blend(c.img, Image.new('RGB', c.img.size, col), min(1, k)); c.d = ImageDraw.Draw(c.img)
def pf(c, s, t, T, x, y, z=1.0): poof(c, x, y, t - at(s, T), z)
def view(im, z=1.0, cx=960, cy=540, blur=0, am=None): return lambda c: bgz(c, im, z, cx, cy, blur, am) if z > 1 or blur else bg(c, im, am)
def B(c, im, z=1.0, cx=960, cy=540, blur=0, am=None): view(im, z, cx, cy, blur, am)(c)
def scroll(c, im, off, am=None):
    """endless street: the picture and its mirror image side by side"""
    k = ('scr', id(im))
    if k not in _bz: q = im.convert('RGB'); w = Image.new('RGB', (q.width * 2, q.height)); w.paste(q, (0, 0)); w.paste(q.transpose(Image.FLIP_LEFT_RIGHT), (q.width, 0)); _bz[k] = w
    w = _bz[k]; o = int(off * SS) % w.width; bg(c, im, am); q = Image.new('RGB', c.img.size); q.paste(w, (-o, 0)); q.paste(w, (w.width - o, 0)); c.img = q; c.d = ImageDraw.Draw(c.img)
def motes(c, t, n=20, seed=2, col=(255, 240, 200)):
    rng = random.Random(seed)
    for k in range(n): x = (rng.random() * 1920 + math.sin(t * .4 + k) * 40) % 1920; y = (rng.random() * 1000 - t * rng.uniform(6, 18)) % 1000; lights(c, [(x, y, rng.choice([5, 7, 10]), col, .55)])
def confetti(c, t, n=50, seed=3):
    rng = random.Random(seed)
    for k in range(n): x = rng.uniform(0, 1920) + 30 * math.sin(t * 3 + k); y = (rng.uniform(-1080, 1080) + t * rng.uniform(260, 460)) % 1200 - 60; a = t * 6 + k; q = rng.choice([(250, 80, 90), (255, 210, 60), (90, 200, 130), (90, 160, 240), (230, 120, 210)]); c.poly([(x - 11, y - 7 * math.cos(a)), (x + 11, y - 7 * math.cos(a)), (x + 9, y + 7 * math.cos(a)), (x - 9, y + 7 * math.cos(a))], q)
def dust(c, x, y, t, n=12, s=1.0):
    for k in range(n): u = (t * .9 + k / n) % 1; a = k * 2.4; c.ell(x + math.cos(a) * 230 * u * s, y + math.sin(a) * 150 * u * s - 60 * u, 36 * (1 - u) * s + 3, 30 * (1 - u) * s + 3, (232, 224, 210), 3)
def score(c, x, y, tx, k=1.0): k > .02 and (c.rect(x - 250 * k, y - 84 * k, x + 250 * k, y + 84 * k, (24, 28, 40), 8, r=16), c.text(x, y, tx, 118 * k, fill=(255, 200, 60), path=FB))
def ask(c, x, y, s, t=0, tx='?'): c.text(x, y + math.sin(t * 5) * 12, tx, 130 * s, fill=(255, 220, 60), stroke=12 * s, path=FB)
MEM = {'food': "ТАҢҒЫ АС", 'math': "7 × 8 = 56", 'team': "ӨЗ КОМАНДАМ", 'friend': "ЕРЛАН", 'bday': "ТУҒАН КҮНІМ", 'home': "ҮЙДІҢ ЖОЛЫ"}
def mem(c, x, y, kind, s=1.0, gone=0.0, rot=0):
    """a memory: a photo card that crumbles (gone 0..1)"""
    if s < .03: return
    def f(q, x, y):
        q.rect(x - 200, y - 190, x + 200, y + 190, (255, 252, 242), 8, r=14); q.rect(x - 174, y - 164, x + 174, y + 96, (176, 220, 240), 5); q.text(x, y + 142, MEM[kind], 40 if len(MEM[kind]) < 11 else 36, OUT, path=FB); y -= 34
        if kind == 'food': q.ell(x, y + 84, 130, 26, WHITE, 5); q.ell(x - 40, y + 62, 48, 36, (255, 255, 255), 5); q.ell(x - 40, y + 56, 19, 17, (255, 190, 40)); q.rect(x + 20, y + 32, x + 96, y + 80, (214, 150, 84), 5, r=12); tcup(q, x + 60, y - 10, .5)
        elif kind == 'math': q.rect(x - 150, y - 100, x + 150, y + 100, (44, 96, 72), 5); q.text(x, y, "7×8=56", 66, WHITE, path=FB)
        elif kind == 'team': aibek(q, x - 60, y + 125, .27, 0, face="happy", arms="up", shadow=False); friend(q, x + 60, y + 125, .27, 0, face="happy", arms="up", shadow=False)
        elif kind == 'friend': friend(q, x, y + 126, .29, 0, face="happy", arms="wave", shadow=False)
        elif kind == 'bday': cake(q, x, y + 60, .36); [q.ell(x + d * 130, y - 60, 24, 30, k_, 4) for d, k_ in ((-1, (240, 80, 90)), (1, (90, 160, 240)))]
        elif kind == 'home': q.poly([(x - 110, y - 10), (x, y - 110), (x + 110, y - 10)], (206, 70, 60), 6); q.rect(x - 88, y - 10, x + 88, y + 110, (250, 224, 170), 6); q.rect(x - 24, y + 30, x + 24, y + 110, (140, 90, 56), 5); q.rect(x + 40, y + 10, x + 76, y + 46, (255, 240, 150), 4)
        world.HEADS.clear()
    n = len(world.HEADS); hs = list(world.HEADS); put(c, ('mem', kind), 440, 420, 220, 210, f, x, y, s, rot, a=1 - .75 * gone); world.HEADS[:] = hs[:n]
    if gone > 0:
        rng = random.Random(5)
        for k in range(int(46 * min(1, gone * 2))): a = rng.uniform(-200, 200); b = rng.uniform(-190, 190); u = gone * rng.uniform(.3, 1.3); q = 13 * s * (1 - gone * .6); X, Y = x + (a + 420 * u) * s, y + (b - 200 * u + 40 * math.sin(k + u * 9)) * s; c.rect(X - q, Y - q, X + q, Y + q, rng.choice([(255, 252, 242), (176, 220, 240), (250, 200, 90)]), 2)
def crossed(c, x, y, s, k): cross(c, x, y, 150 * s, k)
def book_(c, x, y, s=1.0, rot=0, open_=True):
    """Aibek's notebook with his name"""
    def f(q, x, y): q.rect(x - 250, y - 170, x + 250, y + 170, (70, 130, 210), 8, r=14); q.rect(x - 236, y - 158, x - 3, y + 158, (254, 252, 240), 4); q.rect(x + 3, y - 158, x + 236, y + 158, (254, 252, 240), 4); [q.line([(x0, y - 110 + k * 44), (x0 + 200, y - 110 + k * 44)], (176, 204, 232), 3) for x0 in (x - 220, x + 20) for k in range(6)]; q.text(x - 120, y - 40, "Менің", 50, (30, 70, 160), path=FB); q.text(x - 120, y + 14, "атым —", 44, (30, 70, 160), path=FB); q.text(x + 120, y - 10, "АЙБЕК", 50, (210, 40, 50), path=FB)
    put(c, 'book_', 560, 400, 280, 200, f, x, y, s, rot)
def class_kids(c, t, y=1090, s=.5, face="happy", arms="down", n=6, x0=200, dx=300):
    for k in range(n):
        x = x0 + k * dx; f = (girl, boy2, friend, nurbol, dauren, girl)[k % 6]; f(c, x, y, s, t + k * .3, face=face, arms=arms, pose="sit", role=None if f is not friend else 'x'); desk(c, x, y - 60, 230)
def tdesk(c, y=700, x=960, w=1100): desk_(c, x, y, w); c.rect(x + w * .3, y - 60, x + w * .3 + 150, y + 2, (90, 130, 200), 5, r=5); c.rect(x + w * .3 + 8, y - 84, x + w * .3 + 142, y - 58, (230, 110, 90), 5, r=5)
def desk_(c, x, y, w=900): paste(c, tinted(('tb', w), table_(w), c.amb), x - w / 2, y)
def bench(c, x, y, s=1.0): [c.rect(x + d * 150 * s - 10 * s, y - 60 * s, x + d * 150 * s + 10 * s, y, (90, 92, 104), 4 * s) for d in (-1, 1)]; c.rect(x - 200 * s, y - 78 * s, x + 200 * s, y - 54 * s, mul((190, 130, 80), c.amb), 5 * s, r=6 * s)
def keeper_(c, x, y, s, t, **kw): boy2(c, x, y, s, t, role=None, shirt_=None, **kw) if False else nurbol(c, x, y, s, t, role=None, **kw)
def grab(c, x0, y0, x1, y1, k, sleeve=(130, 70, 160), kind="palm", s=.8): arm(c, x0, y0, lerp(x0, x1, k), lerp(y0, y1, k), sleeve, kind, s)
def wide_eye(c, x, y, s): pass
DAY = (255, 255, 255)

# ================================================================ 1. HOOK
SNZ = LE(1, 1) + .25
CX = (420, 780, 1140, 1500)
# the question itself: Aibek turns into one thing after another
MO = [('ball', "кез", 0), ('coin', "затқа", 0), ('dombra', "айнала", .06), ('pillow', "ше", -.05)]
def h0(c, t, s):
    T = s.start + t; q = [WF(1, 0, w) - .05 + d for _, w, d in MO] + [LE(1, 0) + .12]; k = sum(T >= a for a in q); C = [((54, 40, 120), (70, 54, 150)), ((40, 110, 190), (56, 128, 208)), ((34, 130, 80), (48, 150, 96)), ((196, 120, 30), (214, 138, 44)), ((150, 40, 60), (172, 54, 74)), ((30, 110, 120), (42, 130, 140)), ((90, 40, 140), (110, 54, 164))][k]
    rays(c, t * 14, *C); u = T - (q[k - 1] if k else 0); z = 1 + .16 * max(0, 1 - u / .16) if k else 1
    if k == 0: aibek(c, 960, 1130, 1.05, t, face="cool", arms="wave")
    elif k == 5: aibek(c, 960, 1130, 1.05, t, face="happy" if u > .35 else "surprised", arms="up"); [ask(c, x, y, w * pop(u, .1 + .07 * n, .2), t + x) for n, (x, y, w) in enumerate(((330, 480, 1.7), (1590, 480, 1.7), (560, 760, 1.0), (1370, 760, 1.0)))]
    else:
        y = 640 - 26 * math.sin(math.pi * clamp(u / .3)); n = MO[k - 1][0]; kw = dict(face='laugh' if k % 2 else 'wow', speak=False)
        if n == 'pillow': pillow(c, 960, y, 1.5 * z, **kw)
        elif n == 'ball': ballme(c, 960, y, 215 * z, 0, **kw)
        elif n == 'coin': coinme(c, 960, y, 1.75 * z, **kw)
        elif n == 'dombra': dombrame(c, 900, y + 110, .8 * z, -14, **kw)
        else: binme(c, 960, y + 260, 1.35 * z, **kw)
    if k: poof(c, 960, 640, u * 2.2, 1.25)
    big_text(c, 960, 140, "ЕГЕР СЕН..." if k == 0 else "КЕЗ КЕЛГЕН ЗАТҚА" if k < 3 else "АЙНАЛА АЛСАҢ ШЕ?", 112, 1, fill=(255, 226, 60))
go(0, flat(h0), push(1.0, 1.05, 960, 560))
def h01(c, t, s): rays(c, t * 5, (28, 120, 130), (40, 140, 150)); aibek(c, 960, 1290, 1.45, t, face="cool", arms="hips")
go(LS(1, 1) - .15, flat(h01), push(1.0, 1.1, 960, 480), 'zoom')
def h1(c, t, s):
    B(c, hookroom()); T = s.start + t; z = T > SNZ
    peek = 0 < T - LE(1, 1) + 2.95 < .32
    for k, x in enumerate(CX):
        j = math.sin((T - SNZ) * 40) * 12 * max(0, 1 - (T - SNZ) / .7) if z and k == 1 else 0
        chair(c, x + j, 930, .95, z and k == 1, 'laugh' if z and T < SNZ + .5 else 'scared', hop=60 * math.sin(math.pi * clamp((T - SNZ) / .35)) if z and k == 1 else 0, speak=False)
        if peek and k == 1: mug(c, x, 930 - 365, .8, 'cool', 0, (1, 0), False)
    big_text(c, 960, 300, "ТАБА АЛАСЫҢ БА?", 100, P_(s, t, WF(1, 1, "Таба")) * (T < WF(1, 1, "Үш") - .1), fill=(255, 226, 60))
    for w, n in (("Үш", "3"), ("екі", "2"), ("бір", "1")):
        a = WF(1, 1, w); T > a and T < min(a + .72, SNZ) and big_text(c, 960, 480, n, 330, pop(T, a, .2), fill=(255, 90, 80))
    if z and T < SNZ + 1.0: big_text(c, 780, 300, "АПШЫ!", 130, pop(T, SNZ, .18), fill=WHITE); [c.ell(780 + 40 + 330 * clamp((T - SNZ) * 2.4) * (1 + k * .13), 590 + (k - 3) * 34 * clamp((T - SNZ) * 3), 9, 9, (190, 226, 250), 3) for k in range(7)]
go(WF(1, 1, "Дәл") - .1, flat(h1), push(1.0, 1.1, 900, 560), 'whip')
def h2(c, t, s): B(c, hookroom(), 1.9, 780, 640, 4); chair(c, 960, 1300, 2.0, True, 'cool', look=(.4, 0), speak=False)
go(LS(1, 2) - .15, h2, push(1.0, 1.12, 960, 480), 'zoom')
def h3(c, t, s): B(c, hookroom()); [chair(c, x, 930, .95, k == 1, 'scared', (1, 0), speak=False) for k, x in enumerate(CX)]; korshi(c, 1900 - 300 * clamp(t / 1.7), 1010, 1.0, t, face="smile", walk=t * 8); label(c, 780, 300, "БҰЛ АЙБЕК!", 46, bg=(220, 60, 60), sc=P_(s, t, s.start + .3))
go(WF(1, 2, "Жаман") - .1, flat(h3), push(1.0, 1.06, 1060, 560))
def h4(c, t, s):
    B(c, hookroom(), 1.7, 780, 700, 4); k = ease(clamp((t - .2) / (s.dur - .3))); chair(c, 960, 1080, 1.35, True, 'scared', (0, -1), speak=False); y = lerp(-330, 420, k)
    c.rect(700, y - 900, 1220, y - 60, (120, 150, 90), 9); c.poly(spline([(690, y - 170), (1230, y - 170), (1290, y + 60), (1200, y + 190), (960, y + 170), (720, y + 190), (630, y + 60)], 8), (70, 66, 74), 10); c.line([(960, y - 40), (960, y + 168)], OUT, 8)
go(WF(1, 2, "отырғалы") - .35, flat(h4), shake(push(1.0, 1.05), 4))
def h5(c, t, s): rays(c, -t * 4, (54, 30, 90), (74, 42, 118)); k = WF(1, 2, "кім") ; aibek(c, 960, 1290, 1.45, t, face="surprised" if on(s, t, k) else "sad", arms="down"); [ask(c, x, y, z, t + x) for x, y, z in ((400, 320, 1.3), (1530, 300, 1.5), (600, 620, .8), (1360, 640, .9))] if on(s, t, k) else None; big_text(c, 960, 770, "МЕН КІММІН?", 110, P_(s, t, k))
go(WF(1, 2, "Одан") - .1, flat(h5), push(1.0, 1.14, 960, 500), 'dip')
def h6(c, t, s): rays(c, t * 6, (240, 90, 60), (250, 120, 70), 960, 500); chair(c, 960, 1650, 3.0, True, 'scared')
go(LS(1, 3) - .2, flat(h6), shake(push(1.0, 1.1, 960, 540), 6), 'flash')
def h7(c, t, s): rays(c, -t * 5, (28, 60, 120), (38, 80, 150)); clock(c, 960, 420, .8, 7 + t * -6, 30 - t * 420); big_text(c, 960, 850, "СОЛ КҮНІ ТАҢЕРТЕҢ", 96, P_(s, t, LS(1, 4) + .5))
go(LS(1, 4) - .3, flat(h7), push(1.0, 1.08), 'zoom')

# ================================================================ 2. THE PILLOW
def myr(c, z=1.0, cx=960, cy=540, blur=0): B(c, myroom(False), z, cx, cy, blur, amb('morning'))
def m1(c, t, s): myr(c); umbrella(c, 812, 236, .56, 2 * math.sin(t * 2)); sidebed(c, 260, 990, aibek, t, col=AQ, s=.74); zzz(c, 420, 560, t); mama(c, 1560, 1020, .98, t, face="surprised", arms="up")
go(SC[2]['start'], m1, push(1.0, 1.1, 1060, 560), 'dip')
PF1 = LE(2, 2) + .22
def m2(c, t, s): topbed(c, 'aibek', t, "think" if on(s, t, WF(2, 2, "Жастықтар")) else "sleep" if t < .5 else "sad", 'morning', .82); k = P_(s, t, WF(2, 2, "жастық")); k > 0 and (c.ell(1580, 560, 240 * k, 180 * k, WHITE, 7), [c.ell(1320 - j * 60, 560 + j * 10, 34 - j * 9, 28 - j * 7, WHITE, 5) for j in range(3)], pillow(c, 1580, 570, .7 * k, 'cool', speak=False)); pf(c, s, t, PF1 - .1, 960, 480, 1.5)
go(LS(2, 2) - .4, flat(m2), push(1.0, 1.08, 1060, 480))
def pilbed(c, t, face, **kw): bg(c, bedtop('aibek', 'morning'), amb('morning')); pillow(c, 960, 380, 1.35, face, 0, **kw); paste(c, tinted(('q', 0), quilt(AQ), c.amb), 390, 640)
def m3(c, t, s): pilbed(c, t, 'wow' if t < .6 else 'laugh', speak=False); pf(c, s, t, PF1 + .02, 960, 400, 1.6)
go(PF1 + .1, flat(m3), push(1.1, 1.0, 960, 460))
def m4(c, t, s):
    rays(c, t * 3, (120, 200, 236), (146, 214, 244)); pillow(c, 500, 560, 1.4, 'wow' if not on(s, t, WF(2, 3, "Бірақ")) else 'laugh', 4 * math.sin(t * 3), speak=False)
    for j, (w, tx, col) in enumerate((("қолы", "ҚОЛ", 0), ("аяғы", "АЯҚ", 0), ("бүгінгі", "БАҚЫЛАУ", 1))):
        k = P_(s, t, WF(2, 3, w)); y = 270 + j * 220
        if k > .02: c.rect(1010, y - 84 * k, 1010 + 720 * k, y + 84 * k, WHITE, 8, r=30); c.text(1290, y, tx, (84 if len(tx) < 5 else 66) * k, OUT, path=FB); (cross(c, 1610, y, 42, k))
go(LS(2, 3) - .15, flat(m4), push(1.0, 1.05), 'whip')
def m5(c, t, s):
    pilbed(c, t, 'laugh' if not on(s, t, WF(2, 3, "он")) else 'scared', speak=False, look=(0, -1)); lights(c, [(1500, 200, 700, (255, 236, 160), .5)]); a = at(s, WF(2, 3, "Тура"))
    if t > a: k = ease(clamp((t - a - .3) / .9)); grab(c, 200, -260, 640, 270, k, (130, 70, 160)); grab(c, 1720, -260, 1280, 270, k, (130, 70, 160)); label(c, 960, 800, f"00:{max(0, 10 - int((t - a) * 9)):02d}", 110, bg=(220, 50, 60))
go(WF(2, 3, "Өмірі") - .1, flat(m5), push(1.0, 1.1, 960, 440))
def balc(c, m='day'): B(c, houses('morning'), 1.25, 900, 420, 2, None)
def beater(c, x, y, a, s=1.0): c.line([(x, y), (x + math.cos(a) * 170 * s, y + math.sin(a) * 170 * s)], OUT, 22 * s); c.line([(x, y), (x + math.cos(a) * 170 * s, y + math.sin(a) * 170 * s)], (200, 140, 70), 12 * s); X, Y = x + math.cos(a) * 240 * s, y + math.sin(a) * 240 * s; [c.ell(X + math.cos(a + d) * 30 * s, Y + math.sin(a + d) * 30 * s, 50 * s, 50 * s, None, 13 * s, outline=(200, 140, 70)) for d in (0, 1.6, 3.1, 4.7)]
def m6(c, t, s):
    balc(c); birds_(c, t); h = abs(math.sin(t * 5.2)); mama(c, 640, 1200, 1.05, t, face="think", arms="point", shadow=False); balcony_rail(c); k = 1 - h; dust(c, 1180, 600, t, 14, 1.5); pillow(c, 1160 + 24 * k, 660, 1.05, 'pain' if k > .35 else 'scared', -6 * k, sq=k, speak=False); beater(c, 890, 560, lerp(-1.25, .2, k)); k > .7 and star_x(c, 1060, 560, 90 * k, WHITE, 8, 6)
go(LE(2, 3) + .15, flat(m6), shake(push(1.0, 1.08, 980, 600), 5), 'flash')
PF2 = LE(2, 5) + .1
def m7(c, t, s): balc(c); mama(c, 1500, 1330, 1.05, t, face="surprised", shadow=False); balcony_rail(c); dust(c, 800, 520, t, 9, 1.9); pillow(c, 800, 560, 1.7, 'pain' if t < .5 else 'scared', 4 * math.sin(t * 7)); pf(c, s, t, PF2 - .1, 800, 560, 2.0)
go(LS(2, 5) - .3, flat(m7), push(1.0, 1.08, 900, 540))
def m8(c, t, s): balc(c); mama(c, 1240, 1190, 1.02, t, face="surprised", arms="up", shadow=False); aibek(c, 720, 1190, .95, t, face="surprised" if t < .5 else "smile", arms="shrug", shadow=False); balcony_rail(c); pf(c, s, t, PF2, 720, 640, 1.6)
go(PF2 + .1, flat(m8), push(1.08, 1.0, 960, 480))
def rule(c, x, y, k, a="1-ЕРЕЖЕ", b="АДАМ БОЛУ ҮШІН", d="АТЫҢДЫ АЙТ!"): k > .03 and (c.rect(x - 420 * k, y - 210 * k, x + 420 * k, y + 210 * k, (255, 250, 232), 10, r=30), c.rect(x - 190 * k, y - 264 * k, x + 190 * k, y - 164 * k, (226, 60, 66), 8, r=24), c.text(x, y - 214 * k, a, 62 * k, WHITE, path=FB), c.text(x, y - 74 * k, b, 62 * k, OUT, path=FB), c.text(x, y + 66 * k, d, 92 * k, (226, 60, 66), path=FB))
def m9(c, t, s): rays(c, t * 3, (250, 196, 70), (255, 212, 100)); aibek(c, 480, 1080, 1.05, t, face="smile", arms="point"); rule(c, 1300, 470, P_(s, t, LS(2, 6) + .3))
go(LS(2, 6) - .15, flat(m9), push(1.0, 1.06), 'zoom')
def m10(c, t, s): myr(c, 1.6, 640, 420, 4); umbrella(c, 420, 90, 1.0, 1.5 * math.sin(t * 2)); aibek(c, 1080, 1330, 1.5, t, face="cool", look=(.3, 0)); on(s, t, WF(2, 6, "Өз", 1)) and [ask(c, 1620, 330, 1.2 * P_(s, t, WF(2, 6, "Өз", 1)), t)]
go(WF(2, 6, "Оңай") - .1, m10, push(1.0, 1.14, 1000, 480))

# ================================================================ 3. THE RED PEN
def cl(c, z=1.0, cx=960, cy=540, blur=0, tx=None):
    B(c, classroom(), z, cx, cy, blur)
    if tx and z == 1: c.text(960, 250, "Бақылау жұмысы", 88, (240, 246, 236), path=FX); c.text(960, 380, "10 есеп", 66, (250, 226, 130), path=FX)
def r1(c, t, s): bg(c, school_yard()); birds_(c, t); [f(c, x, 900, .36, t + x, walk=t * 7 + x, role='x') for f, x in ((girl, 1340), (boy2, 1470))]; aibek(c, 200 + 330 * t, 1000, .8, t, face="scared", arms="up", walk=t * 14); c.text(1420, 150, "", 10)
go(SC[3]['start'], flat(r1), push(1.0, 1.08), 'whip')
def r2(c, t, s): cl(c, tx=1); teach(c, 1560, 930, .72, t, face="think", arms="hips"); class_kids(c, t, 1080, .46, "think", n=2, x0=250, dx=1380); aibek(c, 960, 1130, .82, t, face="sad", pose="sit"); desk(c, 960, 1010, 420); paper(c, 960, 965, 150, 60, 3)
go(WF(3, 1, "Айбек") - .1, r2, push(1.0, 1.12, 960, 600), 'fade')
def r3(c, t, s):
    c.img.paste((196, 146, 96), (0, 0, *c.img.size)); [c.line([(0, y), (1920, y + 40)], (176, 126, 80), 5) for y in range(40, 1100, 110)]; c.rect(380, 40, 1540, 1100, (254, 252, 244), 8); c.text(960, 120, "Бақылау жұмысы. Айбек", 58, (40, 80, 170), path=FX)
    Q_ = ("7 × 6 =", "9 × 4 =", "7 × 8 =", "56 : 7 =", "12 × 5 =", "81 : 9 =", "6 × 8 =", "45 : 5 =", "13 × 3 =", "100 : 4 ="); n = int(clamp((t + .3) / 1.0) * 10)
    for j, q in enumerate(Q_[:n]): x = 460 + (j // 5) * 560; y = 230 + (j % 5) * 136; c.text(x, y, f"{j + 1}) {q}", 54, OUT, path=FX, anchor='lm'); on(s, t, WF(3, 1, "жауап")) and c.text(x + 410, y, "?", 80 * P_(s, t, WF(3, 1, "жауап") + j * .03), (226, 60, 66), path=FB)
go(WF(3, 1, "Алдында") - .1, flat(r3), push(1.0, 1.1, 960, 420), 'cut')
PF3 = LE(3, 2) + .1
def r4(c, t, s): cl(c, 1.5, 1300, 500, 3); teach(c, 1500, 1120, .9, t, face="think"); tdesk(c, 860, 1500, 760); pen(c, 1340, 868, .5, 78, 'cool', speak=False) if False else put(c, 'pen', 160, 580, 80, 550, pen0, 1300, 846, .42, 84); aibek(c, 560, 1280, 1.3, t, face="think" if not on(s, t, WF(3, 2, "Сонда")) else "cool", arms="think", look=(1, 0)); on(s, t, WF(3, 2, "бес")) and (c.text(1010, 600, "5", 260 * P_(s, t, WF(3, 2, "бес")), (226, 40, 50), 14, WHITE, path=FB)); pf(c, s, t, PF3 - .08, 560, 640, 2)
go(LS(3, 2) - .35, flat(r4), push(1.0, 1.08, 900, 500))
def r5(c, t, s): cl(c, 1.7, 1000, 480, 5); desk_(c, 960, 760, 1700); c.rect(1240, 690, 1600, 762, (90, 130, 200), 6, r=6); c.rect(1260, 640, 1580, 692, (230, 110, 90), 6, r=6); k = t - at(s, PF3 + .25); k > .2 and pen(c, 760, 790, .95, 0 if k > .5 else 14 * math.sin(k * 30), 'wow' if k < .9 else 'cool', (0, 0), False); poof(c, 760, 560, k, 1.7)
go(PF3 + .15, flat(r5), push(1.0, 1.1, 860, 520))
def r6(c, t, s): cl(c); teach(c, 960, 1080, 1.0, t, face="smile", arms="think"); tdesk(c, 800); pen(c, 1020, 560, .42, -24, 'wow', speak=False); class_kids(c, t, 1130, .42, "think", n=2, x0=180, dx=1560)
go(WF(3, 3, "Мұғалім") - .1, flat(r6), push(1.0, 1.12, 980, 520))
def pageb(c, t, tx=1): c.img.paste((196, 146, 96), (0, 0, *c.img.size)); [c.line([(0, y), (1920, y + 40)], (176, 126, 80), 5) for y in range(40, 1100, 110)]; c.rect(240, 60, 1680, 1140, (254, 252, 244), 8); [c.line([(260, y), (1660, y)], (186, 206, 232), 3) for y in range(190, 1100, 80)]; c.line([(420, 64), (420, 1080)], (236, 140, 140), 4); tx and c.text(960, 130, "Айбектің дәптері", 60, (40, 80, 170), path=FX)
def stroke(c, pts, k, w=30, col=(226, 36, 46)): n = max(2, int(len(pts) * clamp(k))); k > 0 and (c.line(pts[:n], col, w), [c.ell(*pts[j], w / 2, w / 2, col) for j in range(0, n, 2)])
TWO = spline([(760, 420), (800, 320), (930, 280), (1050, 340), (1050, 470), (940, 600), (780, 760), (900, 750), (1100, 756)], 8, False)
def r7(c, t, s):
    pageb(c, t); a = at(s, WF(3, 3, "Айбек", 1)); b = at(s, WF(3, 3, "қол")) - .2; k = clamp((t - b) / 1.7)
    if a < t < b: [c.text(960 + 3 * math.sin(t * 40), 520, "5", 420, (250, 200, 200), path=FX)]
    stroke(c, TWO, k); x, y = TWO[min(len(TWO) - 1, int(len(TWO) * k))] if k > 0 else (900 + (46 * math.sin(t * 23) if t > a else 0), 460 + (30 * math.cos(t * 31) if t > a else 0)); r = 22 + (8 * math.sin(t * 34) if t > a else 0); q = math.radians(r)
    pen(c, x, y, 1.0, -r, 'cool' if t < a else 'angry' if t < b else 'scared', speak=False); hx, hy = x + 215 * math.sin(q), y - 215 * math.cos(q); arm(c, 1900, 1200, hx + 150, hy + 130, (190, 70, 90), "fist", .8) if t > a - .6 else None; t > a and t < b and sweat(c, x + 130, y + 60, .9, t)
go(WF(3, 3, "Айбектің") - .1, flat(r7), push(1.0, 1.08, 960, 500), 'zoom')
def r8(c, t, s): pageb(c, t, 0); c.line(TWO, (226, 36, 46), 34); [c.ell(*p, 17, 17, (226, 36, 46)) for p in TWO[::2]]; c.d.arc([v * SS for v in (640, 200, 1220, 850)], 0, 360, fill=(226, 36, 46), width=int(12 * SS)); pen(c, 1420, 860, 1.35, 8 * math.sin(t * 9), 'sad' if int(t * 1.4) % 2 else 'scared'); tears(c, 1420, 1040, 1.1, t) if False else None
go(LS(3, 4) - .3, flat(r8), shake(push(1.0, 1.08, 1060, 500), 4), 'cut')
def r9(c, t, s): cl(c, 1.4, 960, 420, 3); teach(c, 960, 1240, 1.3, t, face="think", arms="think"); pen(c, 1060, 560 + 8 * math.sin(t * 12), .56, -20 + 12 * math.sin(t * 13), 'angry', speak=False)
go(LS(3, 5) - .3, flat(r9), push(1.0, 1.1, 960, 480))
def r10(c, t, s): cl(c, 1.5, 960, 420, 4); k = ease(clamp((t - at(s, WF(3, 6, "ұшын"))) / 1.0)); teach(c, 960, 1400, 1.7, t, face="think", arms="down", role='x'); x = lerp(1560, 1230, k); arm(c, 1800, 1250, x + 60, 760, (190, 70, 90), "fist", .8); pen(c, x + 60, 760, .8, lerp(6, 72, k), 'scared', (-1, 0), False)
go(LS(3, 6) - .2, flat(r10), push(1.0, 1.12, 1060, 480))
PF4 = LE(3, 7) + .08
def r11(c, t, s):
    c.img.paste((246, 197, 154), (0, 0, *c.img.size)); j = math.sin(t * 16) * 14; c.ell(960, 330, 100, 60, (226, 160, 120)); c.poly(spline([(330, 520), (960, 420), (1590, 520), (1500, 960), (960, 1060), (420, 960)], 8), (120, 30, 44), 12); [c.rect(560 + k * 116, 470 - abs(k - 3) * -6 + j, 666 + k * 116, 610 + j, WHITE, 6, r=16) for k in range(7)]
    pen(c, 1560, 960, 1.35, 62, 'pain' if t < 1.2 else 'scared', (1, 0)); [c.rect(600 + k * 116, 890 - j, 700 + k * 116, 985 - j, WHITE, 6, r=16) for k in range(6)]; [star_x(c, 900 + k * 90, 640 + 40 * (k % 2), 40, (255, 220, 60), 6, 4) for k in range(3)] if t < .8 else None; pf(c, s, t, PF4 - .1, 1100, 720, 2.6)
go(LS(3, 7) - .3, flat(r11), shake(push(1.0, 1.06), 7), 'flash')
def ondesk(c, t, face, **kw): tdesk(c, 740, 900, 1240); aibek(c, 880, 800, .8, t, face=face, pose="sit", shadow=False, **kw)
def r12(c, t, s): cl(c, tx=1); teach(c, 1530, 1000, .9, t, face="surprised", arms="up" if t < .8 else "down"); ondesk(c, t, "surprised" if t < 1 else "smile"); class_kids(c, 0, 1130, .42, "surprised", n=6, x0=130, dx=332); pf(c, s, t, PF4 + .02, 880, 480, 1.6); t > .7 and [c.text(x, 640, "!", 90, (255, 90, 80), 8, WHITE, path=FB) for x in (130, 462, 1126, 1458, 1790)]
go(PF4 + .1, flat(r12), push(1.0, 1.05))
def r13(c, t, s): cl(c, 1.35, 1100, 420, 2); aibek(c, 620, 1240, 1.1, t, face="surprised", look=(1, 0)); teach(c, 1300, 1290, 1.28, t, face="think", arms="hips")
go(LS(3, 8) - .2, r13, push(1.0, 1.08, 1060, 480))
def r14(c, t, s): B(c, classroom(), 2.3, 1725, 330, 0); aibek(c, 560, 1290, 1.4, t, face="think" if t < 1.6 else "sad", arms="think", look=(-.6, -.8)); k = P_(s, t, LS(3, 9) + 1.0); k > 0 and (c.d.ellipse([v * SS for v in (1230, 440, 1800, 548)], outline=(226, 40, 50), width=int(12 * SS)))
go(LS(3, 9) - .4, flat(r14), push(1.0, 1.08, 900, 480))
def r15(c, t, s): cl(c); class_kids(c, t, 1060, .58, "happy", "up", n=5, x0=190, dx=385); [big_text(c, 330 + k * 620, 300 + (k % 2) * 90, "ХА-ХА!", 80, P_(s, t, LS(3, 10) + k * .15), fill=(255, 226, 90)) for k in range(3)]
go(LS(3, 10) - .3, flat(r15), shake(push(1.0, 1.06), 4), 'whip')
def r16(c, t, s): rays(c, t * 2, (40, 46, 96), (52, 60, 118)); g = clamp((t - at(s, WF(3, 10, "Ол"))) / 1.6); mem(c, 1300, 480, 'math', 1.35 * P_(s, t, s.start + .2), g, 4 * math.sin(t * 2)); aibek(c, 540, 1240, 1.25, t, face="sad", look=(1, -.3)); big_text(c, 1290, 860, "ЕСІҢДЕ САҚТА!", 74, P_(s, t, WF(3, 10, "есіңде")))
go(WF(3, 10, "Ал") - .1, flat(r16), push(1.0, 1.08), 'dip')

# ================================================================ 4. THE BALL
def f1_(c, t, s): rays(c, t * 5, (40, 150, 170), (52, 172, 190)); k = lambda q: P_(s, t, s.start + q); chair(c, 330, 560, .6 * k(.2) + .01, True, speak=False); pillow(c, 960, 260, .7 * k(.4) + .01, speak=False); dino(c, 1590, 560, .9 * k(.6) + .01); kettle(c, 330, 860, .75 * k(.8) + .01); umbopen(c, 1590, 930, .5 * k(1.0) + .01) if False else book(c, 1520, 720, 180, 220, (160, 40, 50)); aibek(c, 960, 1230, 1.0, t, face="cool", arms="shrug"); big_text(c, 960, 860, "СЕН НЕГЕ АЙНАЛАР ЕДІҢ?", 80, P_(s, t, WF(4, 1, "сен")))
go(SC[4]['start'], flat(f1_), push(1.0, 1.06), 'whip')
def pl(c, x, y, s, t, k=0, face="think", **kw): player(c, x, y, s, t, k=k, face=face, **kw)
def bench_u(c, x=1700, y=760, s=.8): bench(c, x, y, s); umbrella(c, x + 150 * s, y - 118 * s, .5 * s / .8, -78)
def f2(c, t, s): B(c, stadium('school', 760)); bench_u(c, 1640, 700, .8); birds_(c, t); [pl(c, x + 60 * math.sin(t * 1.3 + x), y, z, t, k, walk=t * 8 + x) for x, y, z, k in ((460, 830, .4, 0), (900, 900, .46, 1), (1200, 820, .4, 0), (1500, 960, .5, 1))]; score(c, 960, 190, "0 : 2", P_(s, t, WF(4, 1, "екі")) * .9); friend(c, 700, 1060, .6, t, face="sad", role='x'); aibek(c, 1080, 1080, .62, t, face="sad", arms="hips")
go(WF(4, 1, "Сабақтан") - .1, f2, push(1.0, 1.08, 1060, 560), 'zoom')
def f3(c, t, s): rays(c, t * 4, (60, 26, 40), (82, 34, 50)); clock(c, 960, 400, .72, 5, 55 + t * 2); big_text(c, 960, 800, "5 МИНУТ ҚАЛДЫ!", 120, P_(s, t, WF(4, 1, "бес")), fill=(255, 90, 80))
go(WF(4, 1, "Матч") - .1, flat(f3), shake(push(1.0, 1.1), 5), 'flash')
def f4(c, t, s): B(c, stadium('school', 760), 1.5, 1200, 480, 3); friend(c, 960, 1290, 1.4, t, face="scared", arms="up"); sweat(c, 1130, 400, 1.2, t)
go(LS(4, 2) - .25, f4, push(1.0, 1.1, 960, 480))
PF5 = LE(4, 3) + .1
def f5(c, t, s): B(c, stadium('school', 760), 1.25, 960, 560, 2); friend(c, 1350, 1180, 1.05, t, face="think", role='x'); aibek(c, 720, 1180, 1.1, t, face="cool" if not on(s, t, WF(4, 3, "мені")) else "sad", arms="point" if t < 1.2 else "down"); pf(c, s, t, PF5 - .08, 720, 640, 1.8)
go(LS(4, 3) - .3, flat(f5), push(1.0, 1.08, 900, 500))
def f6(c, t, s): B(c, stadium('school'), 1.4, 960, 760, 0); ballme(c, 960, 700, 170, 0, 'wow' if t < .5 else 'cool', 880, speak=False); pf(c, s, t, PF5 + .02, 960, 700, 1.6)
go(PF5 + .1, flat(f6), push(1.1, 1.0, 960, 640))
G1, G2, G3 = WF(4, 4, "Гол!"), WF(4, 4, "Гол!", 1), WF(4, 5, "Гол!")
def f7(c, t, s): B(c, stadium('school'), 1.2, 900, 620); k = at(s, WF(4, 4, "тепті")); u = clamp((t - k) / .7); friend(c, 620, 960, .9, t, face="happy", walk=t * 14 if t < k else 1.6, role='x'); ballme(c, 960 + 1200 * u, 820 - 420 * u, 74, t * 14 if u else 0, 'scared' if u else 'cool', 894, speak=False); 0 < t - k < .3 and star_x(c, 900, 820, 120, (255, 226, 80), 9, 6)
go(LS(4, 4) - .15, flat(f7), push(1.0, 1.06))
def goalshot(c, t, s, ball_, tx, T, mood="surprised", kx=1150, **kw):
    B(c, stadium('school', 1200)); bench_u(c, 1740, 690, .7); u = P_(s, t, T); nurbol(c, kx, 760, .52, t, face=mood, role=None, **kw); ball_(); score(c, 960, 150, tx, .8 * u)
    if t > at(s, T): confetti(c, t - at(s, T)); big_text(c, 430, 700, "ГОЛ!", 190, u)
def f8(c, t, s):
    a, m, g = at(s, WF(4, 4, "сыртқа")) - .3, at(s, WF(4, 4, "бұрылып")) - .1, at(s, G1) - .1
    def b():
        u = clamp((t - a) / (m - a)); w = clamp((t - m) / (g - m)); x, y = (lerp(300, 1730, ease(u)), lerp(700, 330, ease(u))) if w <= 0 else (lerp(1730, 1290, w), 330 + 230 * w * w - 120 * math.sin(math.pi * w)); ballme(c, x, y, 58, t * 10 if w <= 0 else -t * 14, 'scared' if w <= 0 else 'cool', speak=False); w > 0 and t < g and [c.line([(1730 - 60 * k, 300 + 24 * k), (1790 - 60 * k, 300 + 24 * k)], WHITE, 8) for k in range(4)]
    goalshot(c, t, s, b, "1 : 2", G1, arms="up" if t > m else "down")
go(WF(4, 4, "Доп", 1) - .15, flat(f8), push(1.0, 1.08, 1200, 480), 'cut')
def f9(c, t, s):
    a, m, g = at(s, WF(4, 4, "соққы")), at(s, WF(4, 4, "айналып")) - .2, at(s, G2) - .1
    def b():
        u = clamp((t - a) / (m - a)); w = clamp((t - m) / (g - m)); x, y = (lerp(200, 960, u), lerp(980, 640, u)) if w <= 0 else (1150 - 230 * math.cos(math.pi * w * 1.15), 600 - 220 * math.sin(math.pi * w)); ballme(c, x, y, 56, t * 10, 'cool' if w <= 0 else 'laugh', speak=False)
    goalshot(c, t, s, b, "2 : 2", G2, arms="shrug" if t > m else "up")
go(WF(4, 4, "Тағы") - .1, flat(f9), push(1.0, 1.1, 1150, 520), 'whip')
def f10(c, t, s):
    B(c, stadium('school', 960), 1.7, 960, 520, 2); nurbol(c, 1440, 1230, 1.15, t, face="surprised", role=None, look=(-1, 0)); g = at(s, G3) - .05; u = clamp((t - g) / .4)
    ballme(c, 700 + 330 * u, 560 - 60 * u + 14 * math.sin(t * 3), 150 - 80 * u, 0 if not u else t * 14, 'sad' if t < g else 'laugh', look=(1, 0), tilt=-10); t > g and big_text(c, 480, 800, "ГОЛ!", 200, pop(t, g, .2)); t > g and score(c, 330, 520, "3 : 2", .9 * pop(t, g + .1, .2))
go(WF(4, 4, "Үшінші") - .1, flat(f10), push(1.0, 1.08, 960, 520), 'cut')
def f11(c, t, s): B(c, stadium('school')); score(c, 960, 170, "3 : 2", .9); [pl(c, x, 1010 + (k % 2) * 40, .72, t + k, k % 2 * 0, "happy", arms="up") for k, x in enumerate((300, 560, 1360, 1620))]; friend(c, 960, 1060, .85, t, face="happy", arms="up", role='x'); ballme(c, 1130, 620 + 14 * math.sin(t * 8), 66, .2 * math.sin(t * 6), 'laugh', speak=False); confetti(c, t)
go(LS(4, 6) - .15, f11, push(1.06, 1.0), 'flash')
def f12(c, t, s):
    B(c, stadium('school'), 1.5, 960, 760); k = at(s, WF(4, 6, "аспанға")); u = clamp((t - k) / .5); ballme(c, 960, 690 - 1500 * u, 150, t * 20 if u else 0, 'laugh' if not on(s, t, WF(4, 6, "Допты")) else 'scared', 830, (-1, 0), False)
    q = clamp((t - k + .5) / .5); w = lerp(0, 420, q); c.line([(130, 200), (330 + w, 760)], OUT, 150); c.line([(130, 200), (330 + w, 760)], NAVY, 130); c.poly(spline([(270 + w, 720), (420 + w, 720), (560 + w, 800), (560 + w, 870), (270 + w, 870)], 6), WHITE, 10)
    0 < t - k < .3 and star_x(c, 900, 760, 260, (255, 226, 80), 10, 8)
go(WF(4, 6, "Ал") - .1, flat(f12), push(1.0, 1.05))
PF6 = LE(4, 7) + .12
def f13(c, t, s):
    off = t * 700; bg(c, skyhigh()); im = c.img; o = int((off * SS) % (1080 * SS)); q = Image.new('RGB', im.size); fl = im.transpose(Image.FLIP_TOP_BOTTOM); q.paste(im if int(off // 1080) % 2 == 0 else fl, (0, o)); q.paste(fl if int(off // 1080) % 2 == 0 else im, (0, o - im.height)); c.img = q; c.d = ImageDraw.Draw(q)
    [c.line([(x, (y + off * 1.6) % 1300 - 160), (x, (y + off * 1.6) % 1300)], WHITE, 6) for x, y in ((200, 100), (520, 600), (1400, 300), (1720, 900))]; ballme(c, 900, 540, 170, 0 if t > .5 else t * 14, 'scared', look=(1, 0) if t > 1 else (0, 1), speak=on(s, t, LS(4, 7) - .1)); k = clamp((t - .6) / .4); k > 0 and (pigeon(c, 1420, lerp(-120, 540, k), 2.6, t, True), c.ell(1322, 450, 17, 17, WHITE, 5), c.ell(1322, 450, 7, 7, OUT)); pf(c, s, t, PF6 - .08, 900, 540, 2)
go(LE(4, 6) - .25, flat(f13), shake(push(1.0, 1.06), 5), 'whip')
def f14(c, t, s):
    bg(c, treetop()); birds_(c, t); u = clamp((t - .1) / .55); fall = u < 1; y = lerp(-300, 1000, u * u); poof(c, 960, 60, t, 1.2)
    if fall: c.aibek_rot(960, y - 300, .8, 180, t, face="scared", arms="up")
    else: aibek(c, 960, 1010 + 14 * math.sin(t * 14) * max(0, 1.4 - t), .95, t, face="surprised", pose="sit", arms="up" if t < 1.3 else "down", shadow=False)
    paste(c, crown(), 210, 560); not fall and t < 2 and [c.poly([(960 + a * 300 * (t - .4), 700 + b * 90 + 200 * (t - .5)), (980 + a * 300 * (t - .4), 690 + b * 90 + 200 * (t - .5)), (990 + a * 300 * (t - .4), 712 + b * 90 + 200 * (t - .5))], (96, 180, 84), 3) for a, b in ((-1, 0), (-.6, -1), (.5, -1), (1, .3), (.2, -2))]
go(PF6 + .1, flat(f14), push(1.0, 1.06, 960, 500), 'cut')
def f15(c, t, s): B(c, park(), 1.0); c.poly([(1300, 1090), (1330, 200), (1560, 200), (1600, 1090)], (130, 84, 50), 9); paste(c, crown(), 760, -420); [aibek_leg(c, x) for x in (1360, 1460)]; friend(c, 640, 1130, 1.15, t, face="happy", arms="wave", look=(1, -1))
def aibek_leg(c, x): c.line([(x, 60), (x + 6, 210)], OUT, 58); c.line([(x, 60), (x + 6, 210)], NAVY, 46); c.rect(x - 34, 200, x + 46, 246, WHITE, 6, r=12)
go(LS(4, 8) - .25, f15, push(1.0, 1.08, 860, 520))
def f16(c, t, s): bg(c, treetop()); birds_(c, t + 3); aibek(c, 960, 1150, 1.2, t, face="happy" if not on(s, t, WF(4, 9, "Ал")) else "think", pose="sit", shadow=False); paste(c, crown(), 210, 680); on(s, t, WF(4, 9, "Ал")) and ask(c, 1420, 380, P_(s, t, WF(4, 9, "Ал")) * 1.1, t)
go(LS(4, 9) - .25, f16, push(1.0, 1.12, 960, 520))

# ================================================================ 5. HIDE AND SEEK
def yd(c, z=1.0, cx=960, cy=540, blur=0, m='day'): B(c, yard(m), z, cx, cy, blur, amb(m))
def j1(c, t, s): yd(c); birds_(c, t); friend(c, 560, 1000, .85, t, face="sleep", arms="phone", role='x'); n = int(t * 1.6) + 1; big_text(c, 560, 200, str(min(9, n)), 90, 1, fill=(255, 226, 80)); aibek(c, 900 + 260 * t, 1010, .8, t, face="cool", walk=t * 12)
go(SC[5]['start'], flat(j1), push(1.0, 1.06), 'whip')
def j2(c, t, s): yd(c, 1.3, 1100, 640, 1); aibek(c, 960, 1160, 1.1, t, face="cool", arms="hips"); label(c, 960, 160, "ЕҢ ӘДІЛЕТСІЗ ЖАСЫРЫНБАҚ", 56, bg=(220, 60, 66), sc=P_(s, t, WF(5, 1, "әділетсіз"))); poof(c, 960, 700, t - (s.dur - .16), 1.6)
go(WF(5, 1, "Бұл") - .1, flat(j2), push(1.0, 1.08, 960, 500))
H0 = LE(5, 1) + .1; HD = (LS(5, 2) - .25 - H0) / 3
def hid(fn, x, z, cx): 
    def f(c, t, s): yd(c, z, cx, 640, 1); k = clamp((t - .12) * 6); fn(c, 960, 900, 1.35 * (.7 + .3 * k), face='cool', look=(math.sin(t * 5), 0), speak=False); poof(c, 960, 640, t, 1.6)
    return flat(f)
go(H0, hid(bush, 960, 1.35, 600), push(1.0, 1.05)); go(H0 + HD, hid(postbox, 960, 1.35, 1300), push(1.0, 1.05)); go(H0 + 2 * HD, hid(binme, 960, 1.35, 900), push(1.0, 1.05))
def j3(c, t, s): yd(c); friend(c, 640 + 40 * math.sin(t), 1050, .95, t, face="surprised", arms="up", look=(math.sin(t * 3), 0)); binme(c, 1330, 1020, .95, 'cool', (-1, 0), speak=False)
go(LS(5, 2) - .25, j3, push(1.0, 1.08, 980, 560))
def j4(c, t, s): rays(c, t * 5, (250, 196, 70), (255, 214, 104)); binme(c, 960, 1000, 1.5, 'laugh', speak=False); big_text(c, 960, 200, "ЖЕҢІМПАЗ!", 130, P_(s, t, LS(5, 3) + .2), fill=WHITE); confetti(c, t)
go(LS(5, 3) - .2, flat(j4), push(1.0, 1.08), 'zoom')
TR = WF(5, 3, "емес")
def j5(c, t, s):
    yd(c, 1.2, 960, 640); korshi(c, 560, 1130, 1.05, t, face="smile", arms="point"); k = at(s, TR) - .2; u = clamp((t - k) / .55); binme(c, 1300, 1060, 1.2, 'scared' if t > .5 else 'cool', (-1, -.6), speak=False, trash=u >= 1); x, y = lerp(870, 1290, u), lerp(560, 640, u) - 160 * math.sin(math.pi * u); u < 1 and (c.poly(spline([(x - 60, y - 20), (x - 20, y - 80), (x + 20, y - 80), (x + 64, y - 16), (x + 50, y + 60), (x - 50, y + 60)], 6), (60, 64, 76), 7), c.line([(x - 14, y - 74), (x + 16, y - 74)], (240, 200, 70), 9)); u >= 1 and [c.ell(1300 + 170 * math.cos(a + t), 560 + 60 * math.sin(a * 2 + t * 5), 6, 6, OUT) for a in (0, 2, 4)]
go(WF(5, 3, "Бірақ") - .1, flat(j5), push(1.0, 1.08, 1060, 560), 'whip')
def fish(c, x, y, s, rot=0):
    def f(q, x, y): q.poly([(x + 90, y), (x + 160, y - 50), (x + 146, y), (x + 160, y + 50)], (120, 160, 180), 6); [q.line([(x - 20 + k * 30, y - 34), (x - 20 + k * 30, y + 34)], OUT, 13) for k in range(4)]; [q.line([(x - 20 + k * 30, y - 32), (x - 20 + k * 30, y + 32)], WHITE, 6) for k in range(4)]; q.line([(x - 40, y), (x + 100, y)], OUT, 14); q.line([(x - 40, y), (x + 100, y)], WHITE, 7); q.poly(spline([(x - 130, y), (x - 60, y - 50), (x - 30, y), (x - 60, y + 50)], 6), (150, 190, 206), 6); q.line([(x - 92, y - 20), (x - 74, y - 2)], OUT, 6); q.line([(x - 74, y - 20), (x - 92, y - 2)], OUT, 6)
    put(c, 'fish', 340, 200, 160, 100, f, x, y, s, rot)
def banana(c, x, y, s, rot=0): put(c, 'banana', 300, 240, 150, 120, lambda q, x, y: [q.poly(spline(p, 6), (252, 216, 70), 6) for p in ([(x - 10, y - 60), (x - 100, y + 10), (x - 116, y + 60), (x - 50, y + 20)], [(x + 10, y - 60), (x + 100, y + 10), (x + 116, y + 60), (x + 50, y + 20)], [(x - 16, y - 70), (x + 16, y - 70), (x + 20, y + 40), (x, y + 80), (x - 20, y + 40)])] + [q.rect(x - 12, y - 92, x + 12, y - 62, (120, 90, 40), 5)], x, y, s, rot)
PF7 = LE(5, 4) + .5
def j6(c, t, s): yd(c, 1.6, 1000, 640, 4); a = at(s, WF(5, 4, "Мынау")); binme(c, 960, 1150, 2.0, 'cool' if t < a else 'pain' if t < a + .7 or t > a + 1.4 else 'scared', (1, -1), trash=1); banana(c, 780, 440, .9, 20) ; t > a and fish(c, 1010 + 10 * math.sin(t * 7), 470, 1.0, -30); [steam(c, x, 420, t, 1.2) for x in (700, 1200)]; pf(c, s, t, PF7 - .1, 960, 760, 2.4)
go(LS(5, 4) - .6, flat(j6), push(1.0, 1.1, 960, 560))
def j7(c, t, s): yd(c); friend(c, 1240, 1050, .95, t, face="happy", role='x'); aibek(c, 700, 1050, .95, t, face="surprised" if t < .8 else "happy"); banana(c, 700, 250, .55, 14); pf(c, s, t, PF7 + .02, 700, 640, 1.7)
go(PF7 + .1, j7, push(1.0, 1.08, 960, 520))
def j8(c, t, s): yd(c, 1.5, 700, 480, 5); k = ease(clamp((t - at(s, WF(5, 5, "үнсіз"))) / .8)); aibek(c, 960, 1330, 1.55, t, face="smile" if k < .1 else "sad", look=(.5, .2)); dim(c, (40, 50, 90), .35 * k)
go(WF(5, 5, "Сосын") - .1, flat(j8), push(1.0, 1.2, 960, 470))
def j9(c, t, s): yd(c, 1.2, 960, 520, 2); aibek(c, 660, 1160, 1.08, t, face="think" if on(s, t, WF(5, 6, "сенің") - .8) else "smile", look=(1, 0)); friend(c, 1260, 1160, 1.08, t, face="smile" if not on(s, t, LE(5, 6) - .2) else "surprised", look=(-1, 0), role='x')
go(LS(5, 6) - .4, j9, push(1.0, 1.08, 960, 500), 'fade')
def j10(c, t, s): yd(c, 1.4, 1200, 480, 4); friend(c, 960, 1290, 1.4, t, face="happy", arms="shrug" if t < 1.4 else "point")
go(LS(5, 7) - .4, j10, push(1.0, 1.1, 960, 480))
def j11(c, t, s): yd(c, 1.2, 960, 520, 3, 'eve'); g = clamp((t - at(s, WF(5, 8, "Ол")) - .3) / 1.7); aibek(c, 560, 1250, 1.25, t, face="sad", look=(1, -.3)); mem(c, 1280, 470, 'friend', 1.4 * P_(s, t, s.start + .3), g, 3 * math.sin(t * 2))
go(LS(5, 8) - .3, flat(j11), push(1.0, 1.1), 'dip')

# ================================================================ 6. MONEY
def st(c, z=1.0, cx=960, cy=540, blur=0): B(c, street_day(), z, cx, cy, blur)
def k1(c, t, s): st(c); movecar(c, t, 1010, .5, 520, 900); aibek(c, 380 + 170 * t, 860, .72, t, face="cool", walk=t * 8); k = P_(s, t, WF(6, 1, "тоқтар")); k > .02 and (c.line([(1300, 860), (1300, 560)], (110, 114, 126), 16), star_x(c, 1300, 480, 10, (220, 40, 50)), c.poly([(1300 + 130 * k * math.cos(math.pi / 8 + a * math.pi / 4), 460 + 130 * k * math.sin(math.pi / 8 + a * math.pi / 4)) for a in range(8)], (220, 40, 50), 9), c.text(1300, 460, "ТОҚТА", 62 * k, WHITE, path=FB))
go(SC[6]['start'], flat(k1), push(1.0, 1.06), 'whip')
def bs(c, z=1.0, cx=960, cy=540, blur=0): B(c, bikeshop(), z, cx, cy, blur)
def k2(c, t, s): bs(c); x = 1980 - 330 * t; aibek(c, 420 + 110 * min(t, 1.6), 1040, .85, t, face="surprised" if t > 1.4 else "cool", walk=t * 8 if t < 1.6 else None, look=(1, -.3)); suit(c, x, 1000, .72, t, walk=t * 7, face="cool"); umbopen(c, x + 60, 620, .72)
go(WF(6, 1, "Айбек") - .1, flat(k2), push(1.0, 1.05), 'fade')
PF8 = LE(6, 2) + .2
def k3(c, t, s): bs(c, 1.35, 1050, 500, 2); q = on(s, t, WF(6, 2, "Бірақ")); aibek(c, 640, 1240, 1.2, t, face="cool" if q else "sad", arms="hips" if q else "shrug", look=(.5, 0)); q and (glow(c, 640, 90, 120, (255, 240, 130)), c.ell(1000, 240, 60, 64, (255, 230, 90), 7), c.rect(974, 300, 1026, 334, (170, 174, 184), 6, r=6)); pf(c, s, t, PF8 - .1, 640, 640, 2)
go(LS(6, 2) - .35, flat(k3), push(1.0, 1.08, 860, 500))
def pav(c, z=1.6, cx=960, cy=860): B(c, bikeshop(), z, cx, cy)
def k4(c, t, s): pav(c); bill(c, 960, 760, .95, 3 * math.sin(t * 2), 'wow' if t < .5 else 'cool', speak=False); pf(c, s, t, PF8 + .02, 960, 740, 1.7); [star_x(c, 960 + a * 420, 560 + b * 90, 26 * abs(math.sin(t * 3 + a)), (255, 236, 120), 4, 3) for a, b in ((-1, 0), (1, 1), (-.7, 2.4), (.8, -.8))]
go(PF8 + .1, k4, push(1.0, 1.1, 960, 700))
def legs(c, x, y, s, t, col, shoe=(60, 50, 50)):
    for d in (0, 1): a = math.sin(t * 7 + d * math.pi) * 90 * s; l = max(0, math.cos(t * 7 + d * math.pi)) * 40 * s; c.line([(x, y - 700 * s), (x + a, y - 60 * s - l)], OUT, 92 * s); c.line([(x, y - 700 * s), (x + a, y - 60 * s - l)], col, 76 * s); c.poly(spline([(x + a - 60 * s, y - 80 * s - l), (x + a + 40 * s, y - 80 * s - l), (x + a + 120 * s, y - 20 * s - l), (x + a + 116 * s, y - l), (x + a - 60 * s, y - l)], 5), shoe, 8 * s)
def k5(c, t, s): pav(c, 1.8, 900, 860); bill(c, 960, 830, .8, 2 * math.sin(t * 5), 'scared' if t > .8 else 'cool', (math.sin(t * 3), -1), speak=False); legs(c, -200 + 560 * t, 830, 1.0, t, (70, 80, 110)); legs(c, 2200 - 430 * t, 1000, 1.15, t + 1, (150, 90, 70), (90, 60, 40)); on(s, t, WF(6, 3, "жұмсай")) and label(c, 960, 300, "АҚША ӨЗІН ЖҰМСАЙ АЛМАЙДЫ", 54, bg=(40, 130, 80), sc=P_(s, t, WF(6, 3, "жұмсай")))
go(WF(6, 3, "Бір") - .1, flat(k5), push(1.0, 1.05), 'cut')
def k6(c, t, s): pav(c, 1.6); u = clamp((t - .7) / .5); bill(c, 960, 820 - 500 * u * 1.6, .9, 10 * math.sin(t * 9), 'scared', (0, -1), speak=False); c.poly(spline([(500, 1080), (640, 760), (960, 700), (1280, 760), (1420, 1080)], 6), (60, 60, 76)) if False else None; grab(c, 1560, -160, 1130, 720 - 800 * u, clamp(t / .7), (50, 105, 85), "fist", .9)
go(WF(6, 3, "Оны") - .1, flat(k6), push(1.0, 1.08))
def k7(c, t, s): bs(c, 1.2, 1000, 480, 1); aje(c, 960, 1180, 1.12, t, face="smile", arms="think"); bill(c, 1150, 640, .5, -12 + 5 * math.sin(t * 5), 'scared', (-1, -.5), speak=False)
go(LS(6, 4) - .25, k7, push(1.0, 1.1, 960, 500))
def shopc(c, t, op, sm="smile"): B(c, grocery()); seller(c, 1330, 1010, .85, t, face=sm); c.rect(820, 780, 1980, 1100, (190, 130, 80), 8); c.rect(800, 750, 1980, 794, (230, 176, 116), 7); till(c, 1500, 740, .85, op)
def k8(c, t, s): a = at(s, WF(6, 5, "түсті")) - .4; u = clamp((t - a) / .6); shopc(c, t, clamp((t - a + 1) * 2) * (t < at(s, WF(6, 5, "Тарс")))); aje(c, 560, 1090, .95, t, face="happy", arms="point"); x, y = lerp(850, 1500, u), lerp(560, 760, u) - 160 * math.sin(math.pi * u); u < 1 and bill(c, x, y, .42 * (1 - .5 * u), 20 * u + 4 * math.sin(t * 6), 'cool' if t < a else 'scared', speak=False)
go(LS(6, 5) - .25, flat(k8), push(1.0, 1.1, 1100, 560), 'whip')
def tillv(c, t, s, face, five=True, **kw): B(c, tillbox()); five and bill5(c, 1240, 700, .8, 3); bill(c, 640, 620, 1.05, 3 * math.sin(t * 2), face, **kw)
def k9(c, t, s): B(c, tillbox()); k = sg(s, t, WF(6, 5, "Қасында"), .5); bill5(c, 1290, 660, .9, 4); bill(c, 640, 620, 1.05, -3, 'scared' if not k else 'cool', (1, 0), speak=False); dim(c, (6, 6, 14), .86 * (1 - k * .8) if t < at(s, WF(6, 5, "Қасында")) + .6 else .17); k < .5 and [(c.ell(640 + d * 40, 598, 24, 27, WHITE), c.ell(640 + d * 40 + 8 * math.sin(t * 3), 598, 10, 10, OUT)) for d in (-1, 1)]; on(s, t, WF(6, 5, "сөйлеспейді")) and c.text(1290, 480, "...", 130, WHITE, 8, path=FB)
go(WF(6, 5, "Тарс!") - .05, flat(k9), shake(push(1.0, 1.08, 960, 600), 2), 'flash')
PF9 = LE(6, 6) + .15
def k10(c, t, s): tillv(c, t, s, 'sad' if t < 1.5 else 'scared' if not on(s, t, WF(6, 6, "Кішірек")) else 'cool'); on(s, t, WF(6, 6, "банкке")) and not on(s, t, WF(6, 6, "Кішірек")) and label(c, 1240, 420, "БАНК →", 70, bg=(70, 80, 120), sc=P_(s, t, WF(6, 6, "банкке"))); pf(c, s, t, PF9 - .1, 640, 620, 2)
go(LS(6, 6) - .3, k10, push(1.0, 1.12, 760, 560))
def k11(c, t, s): shopc(c, t, .5 + .1 * math.sin(t * 20), "surprised"); u = clamp((t - .15) / 1.2); coinme(c, lerp(1420, 300, u), 700 - 330 * abs(math.sin(math.pi * u * 2)) + 200 * u, .5, 300 * u * 3, 'laugh', speak=False); poof(c, 1450, 730, t, .9)
go(PF9 + .12, flat(k11), push(1.0, 1.06))
def coinrun(c, t, tilt=0, face='laugh', sp=900, am=None):
    scroll(c, street_day(), t * sp); coinme(c, 960 + 60 * math.sin(t * 2), 830 - 26 * abs(math.sin(t * 7)), .95, -t * 260, face, speak=False); [c.line([(620 - k * 90, 800 + k * 34), (780 - k * 90, 800 + k * 34)], WHITE, 9) for k in range(4)]; c.soft_shadow(960, 960, 120, 14, 90)
go(LS(6, 7) - .1, flat(lambda c, t, s: (coinrun(c, t), big_text(c, 960, 260, "ЕРКІНДІК!", 120, P_(s, t, LS(6, 7) + .2) * (t < 2.2)))), push(1.0, 1.06), 'whip')
def tiltd(c, a): im = c.img.rotate(a, resample=Image.BICUBIC, expand=False); z = 1.5; w, h = im.width / z, im.height / z; c.img = im.resize(im.size, Image.BICUBIC, box=((im.width - w) / 2, (im.height - h) / 2, (im.width + w) / 2, (im.height + h) / 2)); c.d = ImageDraw.Draw(c.img)
def k13(c, t, s): coinrun(c, t + 5, sp=1500, face='scared'); tiltd(c, -13)
go(WF(6, 7, "Еңіспен") - .1, flat(k13), shake(push(1.0, 1.06), 5))
def road(c): B(c, bg_asphalt()) if False else B(c, street_day(), 1.9, 960, 1000)
def k14(c, t, s): road(c); drain(c, 1160, 700, 1.25); u = clamp(t / max(.1, s.dur - .5)); x = lerp(-100, 800, 1 - (1 - u) ** 2); coinme(c, x, 560, .85, -x * .6, 'scared', (1, .5), False); c.text(1160, 300, "!", 200 * P_(s, t, s.start + .3), (255, 80, 70), 14, WHITE, path=FB)
go(WF(6, 7, "Тура") - .1, flat(k14), push(1.0, 1.1, 1060, 600), 'zoom')
PF10 = LE(6, 8) + .08
def k15(c, t, s): road(c); drain(c, 1160, 720, 1.4); wind(c, 300, 330, t, 1, 0) if False else [c.line(spline([((k * 340 + t * 1100) % 2300 - 300, 200 + k * 90), ((k * 340 + t * 1100) % 2300 - 160, 180 + k * 90), ((k * 340 + t * 1100) % 2300 - 20, 210 + k * 90)], 6, False), (240, 250, 255), 7) for k in range(6)]; coinme(c, 860 + 12 * math.sin(t * 13), 520, 1.25, -14 + 16 * math.sin(t * 9), 'scared', (1, 1)); pf(c, s, t, PF10 - .1, 860, 540, 2)
go(LE(6, 7) + .15, flat(k15), shake(push(1.0, 1.14, 960, 560), 4))
def k16(c, t, s): st(c, 1.15, 960, 620); drain(c, 960, 930, 1.05); aibek(c, 960, 1010, .98, t, face="sad", arms="shrug" if t > .3 else "up", shadow=False); c.d.chord([v * SS for v in (650, 850, 1270, 1080)], 0, 180, fill=(20, 20, 28)) if False else None; [c.line([(960 + k * 63, 930), (960 + k * 63, 1010)], (140, 144, 156), 16) for k in (0, 1)]; pf(c, s, t, PF10 + .02, 960, 600, 1.7); label(c, 960, 130, "АЯҒЫ ТЫҒЫЛЫП ҚАЛДЫ", 50, bg=(220, 60, 66), sc=P_(s, t, s.start + .3))
go(PF10 + .1, flat(k16), push(1.0, 1.05))

# ================================================================ 7. THE WEDDING
def smell(c, t, x0, y0, x1, y1, n=3): [c.line([(lerp(x0, x1, u), lerp(y0, y1, u) + k * 34 + 26 * math.sin(u * 14 + t * 5 + k)) for u in np.linspace(clamp(t * .5 - .3), clamp(t * .5 + .2), 14)], (255, 226, 150), 10) for k in range(n)]
def w1(c, t, s): B(c, houses('eve'), 1.2, 960, 560, 0, amb('eve')); on(s, t, WF(7, 1, "Дәл")) and smell(c, t - at(s, WF(7, 1, "Дәл")), 1920, 300, 1010, 520); aibek(c, 860, 1130, 1.05, t, face="sad" if not on(s, t, WF(7, 1, "мұрнына")) else "surprised", look=(1, -.2)); not on(s, t, WF(7, 1, "Дәл")) and label(c, 1330, 560, "ҚҰРРР...", 70, bg=(120, 80, 160), sc=P_(s, t, WF(7, 1, "қарны"))); th = P_(s, t, WF(7, 1, "ет")); th > 0 and (c.ell(1500, 300, 250 * th, 170 * th, WHITE, 7), c.ell(1500, 350, 180 * th, 40 * th, (236, 236, 242), 5), baursak_pile(c, 1430, 340, 9, 26 * th), c.poly(spline([(1520, 340), (1540, 270), (1620, 260), (1660, 320), (1600, 350)], 6), (180, 90, 60), 6), c.line([(1650, 280), (1690, 240)], OUT, 26), c.line([(1650, 280), (1690, 240)], WHITE, 14))
go(SC[7]['start'], w1, push(1.0, 1.08, 1060, 500), 'dip')
def th_(c, z=1.0, cx=960, cy=540, blur=0): B(c, toihana(), z, cx, cy, blur, amb('eve'))
def w2(c, t, s): th_(c); sec(c, 760, 900, .62, t); on(s, t, WF(7, 1, "Бірақ")) and (label(c, 960, 330, "ШАҚЫРУ ҚАЙДА?", 54, bg=(200, 40, 50), sc=P_(s, t, WF(7, 1, "Бірақ")))); [relative(c, 1100 - 40 * t + k * 130, 960 + 20 * k, .56, t + k, k, "happy", walk=t * 6 + k) for k in range(2)]; aibek(c, 420, 1060, .74, t, face="surprised" if not on(s, t, WF(7, 1, "Бірақ")) else "sad", look=(1, 0))
go(WF(7, 1, "Той!") - .1, flat(w2), push(1.0, 1.08, 860, 560), 'flash')
PF11 = LE(7, 2) + .2
def rack(c, x, y): c.rect(x - 330, y, x + 330, y + 26, (150, 96, 58), 6, r=6); [c.rect(x + k * 130 - 7, y + 20, x + k * 130 + 7, y + 56, (230, 210, 160), 4) for k in (-2, -1, 0, 1, 2)]; [c.poly(spline([(X - 40, y + 60), (X + 40, y + 60), (X + 64, y + 330), (X - 64, y + 330)], 6), q, 7) for X, q in ((x - 260, (110, 60, 90)), (x - 120, (60, 90, 80)), (x + 130, (150, 100, 60)))]; umbrella(c, x + 264, y + 34, .72)
def w3(c, t, s): B(c, toihall(), 1.3, 400, 420, 3); rack(c, 1420, 250); aibek(c, 640, 1240, 1.2, t, face="think" if not on(s, t, WF(7, 2, "Ал")) else "cool", arms="think"); pf(c, s, t, PF11 - .1, 640, 640, 2)
go(LS(7, 2) - .35, flat(w3), push(1.0, 1.08, 1000, 500))
def tables(c, t, face="smile", arms="down", up=False):
    for k in range(5): x = 170 + k * 395; [relative(c, x + d * 80, 1130 - (0 if up else 0), .5, t + k + d, (k + (d > 0)) % 4, face, arms, **({} if up else dict(pose="sit"))) for d in (-1, 1)]; not up and (c.ell(x, 1010, 150, 40, (250, 245, 236), 6), baursak_pile(c, x, 1000, 5, 15))
def hall3(c, z=1.0, cx=960, cy=540, blur=0): B(c, toihall(), z, cx, cy, blur)
def w4(c, t, s): hall3(c); [dombra(c, x, 470, .5, r) for x, r in ((700, 8), (820, 4), (1100, -4))]; dombrame(c, 960, 510, .5, 0, 'wow' if t < .6 else 'cool', speak=False); tables(c, t, "happy"); pf(c, s, t, PF11 + .02, 960, 420, 1.2)
go(PF11 + .1, w4, push(1.12, 1.0, 960, 480))
def dplayer(c, x, y, s, t, kind, face="smile", play=0.0, me=False, mf='laugh', role=None, sp=False):
    f = {0: suit, 1: korshi, 2: agai}.get(kind); (serik(c, x, y, s, t, face=face, pose="sit", arms="phone") if kind == 'serik' else f(c, x, y, s, t, face=face, pose="sit", arms="phone")); q = 36 + play * 3 * math.sin(t * 20)
    (dombrame if me else dombra)(c, x + 30 * s, y - 285 * s, .62 * s, *([q + (180 if False else 0), mf, (0, 0), sp] if me else [q])); [c.ell(x + a * s, y + b * s + play * 12 * math.sin(t * 22 + a), 22 * s, 22 * s, SKIN, 6 * s) for a, b in ((-84, -490), (135, -225))]
def w5(c, t, s): hall3(c, 1.35, 960, 420, 1); [dplayer(c, 420 + k * 540, 1010, 1.0, t, k, "happy", 1) for k in range(3)]; [big_text(c, 420 + k * 540, 150, str(k + 1), 90, P_(s, t, s.start + .1 + k * .25), fill=(255, 226, 80)) for k in range(3)]; tunes(c, t, 960, 420, 5)
go(WF(7, 3, "үш") - .1, flat(w5), push(1.0, 1.05), 'whip')
def w6(c, t, s): hall3(c, 1.25, 960, 440, 2); a = at(s, WF(7, 3, "алды")); serik(c, 960 if t > a else 700 + 0 * t, 1190, 1.1, t, face="smile", arms="think" if t > a - .3 else "point", role='x'); x, y, r = (1070, 760, -14) if t > a - .3 else (1260, 800, 0); dombrame(c, x, y, .7, r, 'scared' if t > a - .3 else 'cool', (-1, 0), False)
go(WF(7, 3, "Айбекті") - .1, flat(w6), push(1.0, 1.1, 960, 500))
def w7(c, t, s): rays(c, t * 4, (90, 30, 60), (112, 40, 74)); serik(c, 620, 1260, 1.25, t, face="think", arms="shrug", role='x'); k = P_(s, t, WF(7, 3, "ұстап")); dombra(c, 1330, 480, 1.0 * k + .01, 90 * 0 + 20); ask(c, 1560, 300, 1.4 * k + .01, t); label(c, 1330, 860, "СЕРІК АҒАЙ. ТӘЖІРИБЕСІ: 0", 48, bg=(40, 44, 70), sc=P_(s, t, WF(7, 3, "Серік")))
go(WF(7, 3, "Ол") - .1, flat(w7), push(1.0, 1.06), 'zoom')
def w8(c, t, s): hall3(c, 1.15, 960, 470); dplayer(c, 960, 1070, 1.15, t, 'serik', "happy", 0, True, 'scared'); lights(c, [(960, 300, 700, (255, 236, 170), .3)])
go(LS(7, 4) - .25, flat(w8), push(1.0, 1.1, 960, 480), 'cut')
def w9(c, t, s):
    hall3(c, 1.8, 960, 400, 5); x, y, r = 1050, 720, 30; j = 6 * math.sin(t * 30); dombrame(c, x + j, y, 1.55, r, 'laugh' if int(t * 2) % 2 == 0 else 'pain'); hx, hy = x - 60 + 50 * math.sin(t * 16), y + 190 + 30 * math.cos(t * 16); arm(c, 340, 1240, hx - 130, hy + 20, (150, 40, 60), "fist", .75); [star_x(c, x + 300 * math.cos(k * 1.3 + t), y + 240 * math.sin(k * 1.3 + t), 24, (255, 226, 90), 4, 3) for k in range(5)]
go(LS(7, 5) - .35, flat(w9), shake(push(1.0, 1.06, 960, 560), 5), 'zoom')
def w10(c, t, s, mf='laugh', col=((250, 150, 60), (255, 176, 90)), tx="ХА-ХА-ХА!"): rays(c, t * 8, *col); dplayer(c, 960, 1090, 1.2, t, 'serik', "surprised", 1.5, True, mf); big_text(c, 430, 330, tx, 90, P_(s, t, s.start + .1), fill=WHITE); tunes(c, t, 1400, 640, 6, 420, (90, 40, 90))
go(LS(7, 6) - .3, flat(w10), shake(push(1.0, 1.05), 5), 'flash')
go(WF(7, 6, "Домбыра", 1) - .1, flat(lambda c, t, s: w10(c, t, s, 'scared', ((60, 120, 200), (76, 142, 220)), "А-А-А-А!")), shake(push(1.05, 1.0), 8), 'whip')
go(WF(7, 6, "Домбыра", 2) - .1, flat(lambda c, t, s: w10(c, t, s, 'wow', ((190, 80, 170), (208, 104, 190)), "ЛЯ-ЛЯ-ЛЯ!")), push(1.0, 1.08), 'whip')
def w11(c, t, s): hall3(c); dplayer(c, 960, 600, .55, t, 'serik', "happy", 1, True, 'laugh'); tables(c, t, "happy", "up", True); confetti(c, t); camera_flash(c, t) if False else None
go(WF(7, 6, "Зал") - .1, flat(w11), push(1.0, 1.08, 960, 560), 'cut')
def w12(c, t, s): hall3(c, 1.4, 500, 460, 3); relative(c, 420, 1230, 1.0, t, 2, "happy", "up"); relative(c, 1530, 1230, 1.0, t, 1, "happy", "up"); aje(c, 960, 1240, 1.25, t, face="happy", arms="up" if t > 1.5 else "point"); on(s, t, WF(7, 7, "он")) and label(c, 1450, 180, "ТАҒЫ 10 КҮЙ!", 60, bg=(220, 60, 66), sc=P_(s, t, WF(7, 7, "он")))
go(LS(7, 7) - .3, w12, push(1.0, 1.08, 960, 500))
PF12 = LE(7, 8) + .15
def w13(c, t, s): hall3(c, 1.7, 960, 420, 4); dombrame(c, 960, 700, 1.6, 26 + 3 * math.sin(t * 20), 'scared'); arm(c, 1700, 1230, 1230, 830, (150, 40, 60), "fist", .8); pf(c, s, t, PF12 - .1, 960, 640, 2.4)
go(LS(7, 8) - .35, flat(w13), shake(push(1.0, 1.12, 960, 560), 5), 'zoom')
def w14(c, t, s): hall3(c, 1.1, 960, 500); serik(c, 1020, 1060, 1.12, t, face="surprised", pose="sit"); aibek(c, 860, 1090, .9, t, face="surprised" if t < 1.2 else "smile", pose="sit", shadow=False, look=(math.sin(t * 2), 0)); c.line([(1130, 740), (1090, 830), (960, 850)], OUT, 40); c.line([(1130, 740), (1090, 830), (960, 850)], (150, 40, 60), 28); c.ell(950, 850, 24, 24, SKIN, 6); pf(c, s, t, PF12 + .02, 900, 640, 1.7); [relative(c, x, 1330, .62, 0, k, "surprised") for k, x in enumerate((180, 420, 1500, 1740))]
go(PF12 + .1, flat(w14), push(1.0, 1.12, 960, 520))

# ================================================================ 8. WHERE IS HOME
def hs(c, m='eve', z=1.0, cx=960, cy=540, blur=0): B(c, houses(m), z, cx, cy, blur, amb(m))
def q1(c, t, s): th_(c); u = clamp((t - .1) / .5); sec(c, 960, 900, .68, t, face="angry", arms="point"); u < 1 and c.aibek_rot(lerp(960, 1450, u), lerp(620, 880, u) - 260 * math.sin(math.pi * u), .7, -t * 500, t, face="scared", arms="up"); u >= 1 and (aibek(c, 1450, 1040, .8, t, face="sad", pose="sit"), [star_x(c, 1450 + 100 * math.cos(t * 5 + k * 2), 480 + 26 * math.sin(t * 5 + k * 2), 20, (255, 226, 90), 5, 3) for k in range(3)] if t < 2.2 else None)
go(SC[8]['start'], flat(q1), push(1.0, 1.08, 1100, 560), 'whip')
def q2(c, t, s): th_(c, 1.6, 500, 560, 4); aibek(c, 960, 1340, 1.3, t, face="think", arms="think"); label(c, 960, 130, "ЕНДІ АЙНАЛМАЙМЫН", 60, bg=(40, 130, 80), sc=P_(s, t, WF(8, 1, "айналмаймын")))
go(WF(8, 1, "Айбек") - .1, q2, push(1.0, 1.08, 960, 500))
def ub(c, x, y, s=.3): umbrella(c, x, y, s)
def q3(c, t, s): hs(c); ub(c, 834, 236, .3); a, b, d, e = [at(s, WF(8, 1, w, o)) for w, o in (("Оңға", 0), ("Тоқтады", 0), ("Солға", 0), ("Тоқтады", 1))]; x = 860 + 250 * clamp((t - a) / (b - a)) - 420 * clamp((t - d) / (e - d)); mv = a < t < b or d < t < e; aibek(c, x, 1050, .72, t, face="think" if t > b else "cool", walk=t * 9 if mv else None, look=(1 if t < d else -1, 0)); b < t < d and ask(c, x + 150, 420, .9, t); t > e and ask(c, x - 160, 420, .9, t)
go(WF(8, 1, "Үйіне") - .1, flat(q3), push(1.0, 1.06), 'fade')
def q4(c, t, s): hs(c, 'eve', 1.7, 700, 420, 4); aibek(c, 960, 1330, 1.5, t, face="surprised" if t < 1 else "sad", look=(-.6, 0))
go(LS(8, 2) - .5, q4, push(1.0, 1.14, 960, 470))
def q5(c, t, s): hs(c, 'eve', 1.35, 560 + 170 * t, 420); [ask(c, x, y, .9 * P_(s, t, WF(8, 3, w)), t + x) for x, y, w in ((330, 300, "жүз"), (980, 360, "Жүз"), (1560, 280, "Мың"), (680, 640, "Мың"))]
go(LS(8, 3) - .3, flat(q5), push(1.0, 1.05), 'whip')
def kt(c, m='day', z=1.0, cx=960, cy=540, blur=0): B(c, kitchen(m), z, cx, cy, blur, amb(m))
def teatable(c, y=800, x0=520, x1=1400): table(c, x0, x1, y); teapot(c, (x0 + x1) / 2 + 60, y - 18, 1.0); baursak_pile(c, (x0 + x1) / 2 - 170, y - 18, 9, 22)
def q6(c, t, s): kt(c, 'eve'); lights(c, [(960, 200, 800, (255, 210, 140), .5)]); mama(c, 960, 1130, 1.05, t, face="sad", look=(1, -.4), role='x'); teatable(c, 880, 420, 1500); [tcup(c, x, 830, .9, steam=1, t=t) for x in (620, 1350)]
go(WF(8, 3, "Соның") - .1, q6, push(1.0, 1.1, 960, 560), 'fade')
def q7(c, t, s): hs(c, 'night', 1.0); [ask(c, 200 + k * 300, 200 + 130 * (k % 3), .55 * P_(s, t, s.start + k * .08), t + k) for k in range(6)]; aibek(c, 960, 1040, .66, t, face="sad")
go(WF(8, 3, "Бірақ") - .1, flat(q7), push(1.0, 1.08), 'cut')
def onbench(c, t, m, z=1.0, s=1.0): bench(c, 960, 960, 1.9); lay(c, aibek, 960, 760, .62, 90, t, face="sleep")
def q8(c, t, s): yd(c, m='night'); onbench(c, t, 'night'); zzz(c, 700, 640, t); lights(c, [(1500, 420, 460, (255, 226, 150), .25)]); cat(c, 1580, 1010, .62, 'sit', 0, False, 'calm')
go(WF(8, 3, "Айбек") - .1, q8, push(1.0, 1.1, 960, 620), 'dip')
def q9(c, t, s): yd(c, 1.6, 960, 620, 3, 'night'); bench(c, 960, 1010, 3.0); lay(c, aibek, 1060, 700, 1.05, 90, t, face="sleep"); zzz(c, 640, 420, t, 1.4); motes(c, t, 12, col=(170, 190, 255)); label(c, 1230, 190, "ТЕК ҰЙЫҚТАДЫ. ШЫНЫМЕН.", 44, bg=(50, 60, 110), sc=P_(s, t, WF(8, 3, "Жай")))
go(WF(8, 3, "Бұл") - .1, flat(q9), push(1.0, 1.08, 860, 560))
def q10(c, t, s): yd(c, m='morning'); birds_(c, t); bench(c, 960, 1000, 1.9); aibek(c, 960, 1010, .98, t, face="sleep" if t < .8 else "surprised", pose="sit"); lights(c, [(500, 260, 700, (255, 220, 150), .4)])
go(LE(8, 3) + .5, flat(q10), push(1.0, 1.12, 960, 520), 'fade')
ITEMS = (("Жастық", lambda c, t: pillow(c, 520, 520, 1.15, 'smile', 4 * math.sin(t * 3), speak=False), 'food', (96, 160, 210)), ("Қалам", lambda c, t: pen(c, 520, 800, 1.0, 6 * math.sin(t * 3), 'scared', speak=False), 'math', (206, 90, 90)), ("Доп", lambda c, t: ballme(c, 520, 540, 170, .1 * math.sin(t * 3), 'cool', speak=False), 'team', (80, 160, 90)),
         ("Жәшік", lambda c, t: binme(c, 520, 780, 1.25, 'cool', speak=False), 'friend', (150, 130, 80)), ("Ақша", lambda c, t: bill(c, 520, 520, .95, 5 * math.sin(t * 3), 'smile', speak=False), 'bday', (90, 150, 130)), ("Домбыра", lambda c, t: dombrame(c, 600, 700, 1.0, 14 + 4 * math.sin(t * 3), 'laugh', speak=False), 'home', (170, 100, 60)))
def item(k):
    w, fn, kind, col = ITEMS[k]
    def f(c, t, s): rays(c, t * 4, tuple(int(v * .62) for v in col), tuple(int(v * .74) for v in col)); fn(c, t); g = clamp((t - .95) / max(.3, s.dur - 1.0)); mem(c, 1320, 480, kind, 1.45 * pop(t, .35, .22), g, 3); c.line([(860, 520), (1010, 520)], OUT, 34); c.line([(860, 520), (1010, 520)], WHITE, 20); c.poly([(1000, 470), (1080, 520), (1000, 570)], WHITE, 8); label(c, 960, 130, f"{k + 1} / 6", 60, bg=(30, 30, 44))
    return flat(f)
for k in range(6): go(WF(8, 4, ITEMS[k][0]) - .1, item(k), push(1.0, 1.04), ('zoom', 'whip', 'whip', 'whip', 'whip', 'whip')[k])
def q11(c, t, s): yd(c, 1.6, 960, 480, 5, 'morning'); aibek(c, 960, 1360, 1.6, t, face="sad" if not on(s, t, WF(8, 4, "Әр")) else "surprised"); dim(c, (20, 16, 40), .25)
go(WF(8, 4, "Күш") - .1, flat(q11), push(1.0, 1.12, 960, 470), 'dip')
def q12(c, t, s): rays(c, t * 3, (40, 30, 70), (54, 40, 92)); k = P_(s, t, s.start + .1); rule(c, 960, 480, k * 1.15, "2-ЕРЕЖЕ", "ӘР АЙНАЛУ:", "−1 ЕСТЕЛІК")
go(WF(8, 4, "Әр") - .1, flat(q12), push(1.0, 1.08), 'flash')
def q13(c, t, s): c.img.paste((150, 176, 120), (0, 0, *c.img.size)); bench(c, 960, 1300, 5.0); book_(c, 960, 520, 2.1, 0); k = clamp((t - .3) / 2.4); n = int(k * 3); c.rect(960 + 8, 230, 1450, 840, (254, 252, 240)) if k < .75 else None; x, y = (lerp(560, 860, (k * 3) % 1), 440 + n * 110) if k < .75 else (lerp(1010, 1440, (k - .75) * 4), 500); arm(c, 1700, 1250, x + 190, y + 210, TEAL, "fist", .75); put(c, 'pencil', 160, 580, 80, 550, lambda q, a, b: (q.poly([(a, b), (a - 26, b - 70), (a + 26, b - 70)], (240, 214, 170), 6), q.rect(a - 28, b - 360, a + 28, b - 68, (250, 196, 50), 7, r=6)), x + 20, y + 24, 1.0, -32)
go(LS(8, 5) - .3, flat(q13), push(1.0, 1.06), 'fade')
def q14(c, t, s): a = at(s, WF(8, 5, "екі")); yd(c, 1.15, 960, 560, 0, 'morning'); aibek(c, 760, 1130, 1.05, t, face="cool" if t < a else "scared", arms="think" if t < a else "up"); u = max(0, t - a); book_(c, 960 + 900 * u, 700 - 520 * u + 40 * math.sin(u * 9), .6, u * 300 if u else -8); u > 0 and [c.line(spline([((k * 340 + t * 1400) % 2300 - 300, 200 + k * 110), ((k * 340 + t * 1400) % 2300 - 160, 176 + k * 110), ((k * 340 + t * 1400) % 2300 - 20, 210 + k * 110)], 6, False), (240, 250, 255), 7) for k in range(6)]; t < a and label(c, 960, 150, "ӨТЕ АҚЫЛДЫ ШЕШІМ", 56, bg=(40, 130, 80), sc=P_(s, t, WF(8, 5, "ақылды")))
go(WF(8, 5, "Бұл") - .1, flat(q14), push(1.0, 1.08))

# ================================================================ 9. ICE
def run(c, t, z=0, sp=700): scroll(c, hotroad(), t * sp)
def i1(c, t, s): run(c, t); a, b = at(s, WF(9, 1, "Артынан")) - .1, at(s, WF(9, 1, "ит")) - .6; book_(c, 1500 + 40 * math.sin(t * 2), 380 + 70 * math.sin(t * 5), .62, 40 * math.sin(t * 6)); t > a and aibek(c, lerp(-200, 900, clamp((t - a) / .7)), 1010, .85, t, face="scared", walk=t * 14, arms="up"); t > b and dog(c, lerp(-300, 360, clamp((t - b) / .6)), 1010, 1.15, t, run=True)
go(SC[9]['start'], flat(i1), push(1.0, 1.05), 'whip')
PF13 = LE(9, 2) + .15
def i2(c, t, s): run(c, t + 6); dog(c, 330 + 40 * math.sin(t * 3), 1030, 1.3, t, run=True); aibek(c, 1060, 1090, 1.05, t, face="scared", walk=t * 14, look=(-1, 0)); pf(c, s, t, PF13 - .1, 1060, 640, 1.9)
go(LS(9, 2) - .3, flat(i2), shake(push(1.0, 1.08, 900, 540), 3))
def hr(c, z=1.0, cx=960, cy=540, blur=0): B(c, hotroad(), z, cx, cy, blur)
def tongue(c, x, y, t, s=1.0): L = 90 + 40 * math.sin(t * 9); c.line([(x, y), (x + L * s, y + 20 * s)], OUT, 46 * s); c.line([(x, y), (x + L * s, y + 20 * s)], (244, 120, 134), 32 * s)
def i3(c, t, s): hr(c, 1.2, 960, 640); ice(c, 1120, 960, 1.45, .06, 'wow' if t < .4 else 'pain' if int(t * 2.2) % 2 else 'scared', (-1, 0)); t > .55 and (dog(c, 640, 1010, 2.0, t), tongue(c, 880, 680, t)); pf(c, s, t, PF13 + .02, 1120, 760, 1.7)
go(PF13 + .1, flat(i3), push(1.0, 1.1, 960, 640))
def i4(c, t, s): hr(c); dog(c, 700 - 520 * t, 1000, 1.1, t, True, run=True); ice(c, 1150, 1000, 1.05, .12, 'smile', speak=False)
go(LS(9, 4) - .3, flat(i4), push(1.0, 1.06))
def sunf(c, x, y, r, t): [c.poly([(x + math.cos(a + t * .4 - .12) * r * 1.12, y + math.sin(a + t * .4 - .12) * r * 1.12), (x + math.cos(a + t * .4) * r * (1.5 + .1 * math.sin(t * 5 + a * 3)), y + math.sin(a + t * .4) * r * (1.5 + .1 * math.sin(t * 5 + a * 3))), (x + math.cos(a + t * .4 + .12) * r * 1.12, y + math.sin(a + t * .4 + .12) * r * 1.12)], (255, 170, 40), 5) for a in np.linspace(0, 6.28, 14, False)]; c.ell(x, y, r, r, (255, 214, 70), 9); mug(c, x, y, r / 95, 'cool')
def i5(c, t, s): rays(c, t * 5, (255, 176, 90), (255, 196, 116), 640, 400); sunf(c, 640, 420, 230, t); k = P_(s, t, WF(9, 4, "отыз")); k > .02 and (c.rect(1290, 160, 1390, 700, WHITE, 9, r=50), c.rect(1318, 200 + 380 * (1 - clamp((t - at(s, WF(9, 4, "отыз"))) / .8)), 1362, 720, (230, 50, 50), 0, r=20), c.ell(1340, 740, 86, 86, (230, 50, 50), 9), big_text(c, 1620, 420, "+35°", 130, k, fill=(255, 80, 60)))
go(WF(9, 4, "Бірақ") - .1, flat(i5), push(1.0, 1.06), 'zoom')
def i6(c, t, s): hr(c, 1.35, 1100, 640, 1); ice(c, 960, 960, 1.6, .2 + .1 * clamp(t / 3), 'scared', (0, -1), speak=False); lights(c, [(1500, 100, 700, (255, 220, 120), .5)])
go(WF(9, 4, "Ал") - .1, i6, push(1.0, 1.08, 960, 640))
def i7(c, t, s): hr(c, 2.0, 960, 860, 4); u = (t * .9) % 1; c.ell(960, 900, 420 + 40 * t, 60 + 6 * t, (160, 214, 244), 7); y = 60 + 800 * u * u; c.poly(spline([(960, y - 70), (1000, y + 10), (960, y + 50), (920, y + 10)], 8), (130, 200, 240), 7); c.ell(948, y + 8, 9, 14, WHITE); [c.d.arc([v * SS for v in (960 - 300 * w, 900 - 44 * w, 960 + 300 * w, 900 + 44 * w)], 0, 360, fill=(110, 180, 224), width=int(6 * SS)) for w in (u, (u + .5) % 1)]
go(LS(9, 5) - .55, flat(i7), push(1.0, 1.06))
def i8(c, t, s): hr(c, 1.5, 960, 700, 3); m = lerp(.35, .78, clamp(t / s.dur)); ice(c, 960, 860, 1.9, m, 'scared' if int(t) % 2 else 'sad', (math.sin(t * 2), -.6)); [ask(c, x, y, .9 * P_(s, t, WF(9, 6, w)), t + x) for x, y, w in ((330, 330, "Айдос"), (1590, 330, "Айран"))]
go(LS(9, 6) - .4, flat(i8), push(1.0, 1.1, 960, 640))
def i9(c, t, s): rays(c, t * 4, (90, 170, 210), (112, 188, 224)); c.rect(800, 260, 1120, 780, (236, 246, 252), 10, r=30); c.rect(820, 360, 1100, 762, (252, 252, 250), 0, r=20); c.text(960, 560, "АЙРАН", 70, (60, 120, 180), path=FB); [c.ell(860 + k * 50, 372, 16, 12, WHITE, 3) for k in range(5)]; cap(c, 960, 262, 1.2); cross(c, 960, 520, 220, P_(s, t, LS(9, 7) + .15))
go(LS(9, 7) - .35, flat(i9), push(1.0, 1.06), 'flash')
PF14 = LE(9, 8) + .15
def i10(c, t, s): hr(c, 1.6, 960, 760, 3); ice(c, 960, 900, 1.7, .9, 'angry' if t < 1.5 else 'scared', (0, -1)); pf(c, s, t, PF14 - .1, 960, 760, 2)
go(LS(9, 8) - .35, flat(i10), shake(push(1.0, 1.1, 960, 660), 3))
def i11(c, t, s): hr(c); bear(c, 1330, 1010, .8, True, face='wow' if t < .6 else 'smile', speak=False); u = ease(clamp(t / .9)); truck(c, lerp(-500, 560, u), 1010, 1.05, t, move=1 - u + .1); pf(c, s, t, PF14 + .02, 1330, 880, 1.3)
go(PF14 + .1, flat(i11), push(1.0, 1.06))
def i12(c, t, s): hr(c, 1.25, 1100, 600, 2); truck(c, 260, 1080, 1.25, t, move=.1); driver(c, 1050, 1180, 1.1, t, face="smile", arms="think"); bear(c, 1240, 760, .62, True, face='scared', look=(-1, 0), speak=False)
go(LS(9, 9) - .15, i12, push(1.0, 1.1, 1050, 520))
def i13(c, t, s): hr(c, 1.1); u = clamp(t / .45); truck(c, 1240, 1010, 1.35, t, open_=1 if t < .6 else max(0, 1 - (t - .6) / .15), move=.3); u < 1 and bear(c, lerp(300, 860, u), lerp(700, 900, u) - 200 * math.sin(math.pi * u), .7, True, rot=-360 * u, face='scared', speak=False, shadow=False); t > .75 and big_text(c, 560, 330, "ТАРС!", 150, pop(t, .75, .15), fill=WHITE)
go(LE(9, 9) + .12, flat(i13), push(1.0, 1.04))

# ================================================================ 10. TOY SHOP
def ts(c, k=0, z=1.0, cx=960, cy=540, blur=0): B(c, toyshop(k), z, cx, cy, blur)
def x1_(c, t, s): ts(c); bear(c, SHX[4], 500, .5, True, face='scared', look=(math.sin(t * 2), 0), speak=False, shadow=False)
go(SC[10]['start'], x1_, push(1.0, 1.35, 960, 540, 870, 440), 'dip')
def tc(c, night=False, empty=False, z=1.0, cx=960, cy=540, blur=0): B(c, toyclose(night, empty), z, cx, cy, blur, amb('night') if night else None)
def x2(c, t, s): tc(c); bear(c, 820, 808, 1.5, True, face='smile', look=(1, 1), speak=False, tag="4 990 ₸" if on(s, t, WF(10, 1, "бағасы") - .2) else None)
go(WF(10, 1, "Бірақ") - .1, flat(x2), push(1.0, 1.1, 900, 580), 'cut')
def x3(c, t, s): tc(c, z=1.4, cx=900, cy=560, blur=4); bear(c, 960, 960, 2.1, True, face='wow' if t < 2 else 'sad', tag="4 990 ₸")
go(LS(10, 2) - .3, flat(x3), push(1.0, 1.1, 960, 560), 'zoom')
def x4(c, t, s): tc(c); k = at(s, LE(10, 2) + .55); bear(c, 860, 808, 1.5, True, face='sad' if t < k else 'angry', tag="4 990 ₸", sale=pop(t, k, .2)); grab(c, 100, 1200, 640, 740, clamp(t / (k + .01)) if t < k + .15 else max(0, 1 - (t - k - .15) / .4), (120, 90, 180), "palm", .7)
go(LE(10, 2) + .15, flat(x4), push(1.0, 1.08, 860, 580))
def x5(c, t, s): ts(c, 2); bear(c, SHX[4], 500, .5, True, face='sad', speak=False, shadow=False, sale=.8); [f(c, x, 1080, z, t + x, role='x', face="happy") for f, x, z in ((girl, 380, .62), (boy2, 1080, .6))]; relative(c, 660, 1090, .74, t, 0); relative(c, 1420, 1090, .74, t, 1); satushy(c, 1720, 1090, .74, t, role='x') if False else None
go(LS(10, 4) - .3, x5, push(1.0, 1.06), 'whip')
def x6(c, t, s): tc(c, z=1.3, cx=1100, cy=560, blur=3); r = 13 * math.sin(t * 6); bear(c, 960, 900, 1.9, True, rot=r, face='pain' if False else 'angry', speak=False); q = math.radians(r); X, Y = 960 - 84 * 1.9 * math.cos(q) - 268 * 1.9 * math.sin(q), 900 - 268 * 1.9 * math.cos(q) + 84 * 1.9 * math.sin(q); arm(c, 60, 180, X - 60, Y - 30, (120, 80, 170), "fist", .62)
go(WF(10, 4, "Біреуі") - .1, flat(x6), push(1.0, 1.06))
def x7(c, t, s): tc(c, z=1.3, cx=900, cy=560, blur=3); k = abs(math.sin(t * 4)); bear(c, 960, 900 , 1.9, True, face='scared' if k > .5 else 'wow', speak=False); arm(c, 1800, 1180, 1100 - 60 * k, 770, (70, 130, 220), "fist", .62); k > .6 and big_text(c, 560, 330, "ПІП!", 130, 1, fill=WHITE)
go(WF(10, 4, "Біреуі", 1) - .1, flat(x7), push(1.0, 1.06), 'cut')
def x8(c, t, s): ts(c, 2, 1.3, 960, 640, 2); a = at(s, WF(10, 4, "ақыры")) - .1; nurbol(c, 960, 1180, 1.05, t, face="happy", arms="phone", role=None); t < a and (bear(c, 970, 840, .85, True, face='smile' if t < 1.2 else 'sad', rot=4 * math.sin(t * 3), speak=False, shadow=False), [c.ell(960 + d * 90, 760, 24, 24, SKIN, 6) for d in (-1, 1)], label(c, 960, 130, f"{min(10, int(t * 4.4) + 1)} МИНУТ", 60, bg=(70, 120, 200))); t >= a and (dino(c, 960, 850, .85, 5 * math.sin(t * 7)), bear(c, 1480, 1000, .85, True, face='wow', look=(-1, -.4), speak=False))
go(WF(10, 4, "Ал") - .1, flat(x8), push(1.0, 1.08, 1000, 560), 'whip')
def x9(c, t, s): tc(c); dino(c, 1230, 806, 1.1); label(c, 1260, 380, "САТЫЛДЫ", 60, bg=(220, 50, 60), sc=P_(s, t, s.start + .2)); bear(c, 720, 808, 1.5, True, face='wow' if t < 1 else 'sad', look=(1, 0))
go(LS(10, 5) - .3, flat(x9), push(1.0, 1.08, 900, 560), 'zoom')
def x10(c, t, s): tc(c, True); q = on(s, t, WF(10, 6, "Бірақ")); bear(c, 900 + (30 * math.sin(t * 9) if not q else 0), 806, 1.5, True, rot=(12 * math.sin(t * 9) if not q else 0), face='angry' if not q else 'sad', speak=False); q and (c.text(1440, 330, "Мен... А... Ай...", 70, (200, 210, 250), 6, path=FX)); motes(c, t, 10, col=(180, 200, 255))
go(LS(10, 6) - .3, x10, push(1.0, 1.1, 900, 580), 'dip')
def x11(c, t, s): d = int(t * 3.2) % 2; ts(c, 2) if not d else B(c, toynight(2), am=amb('night')); bear(c, SHX[4], 500, .5, True, face='sad', speak=False, shadow=False); n = 3 if on(s, t, WF(10, 6, "Үш")) else 1; c.rect(1300, 560, 1570, 830, WHITE, 8, r=16); c.rect(1300, 560, 1570, 630, (220, 50, 60), 8, r=16); c.text(1435, 596, "КҮН", 46, WHITE, path=FB); c.text(1435, 730, str(n), 150, OUT, path=FB)
go(WF(10, 6, "Бір", 1) - .1, flat(x11), push(1.0, 1.3, 960, 540, 880, 460), 'cut')
def x12(c, t, s): tc(c, True, False, 1.3, 900, 520, 3); g = clamp((t - at(s, WF(10, 6, "қойды"))) / .7); bear(c, 620, 860, 1.5, True, face='sad' if not on(s, t, WF(10, 6, "Сосын")) else 'blank', look=(1, -.6) if g < .5 else (0, 0), speak=False); mem(c, 1350, 400, 'home', 1.2, g); on(s, t, WF(10, 6, "Сосын")) and fog(c, t, 500, 40, 3, .7 * sg(s, t, WF(10, 6, "Сосын"), 1.2))
go(WF(10, 6, "Ол", 1) - .1, flat(x12), push(1.0, 1.1, 900, 520), 'fade')

# ================================================================ 11. THE WHISPER
def tnt(c, z=1.0, cx=960, cy=540, blur=0): B(c, toynight(2), z, cx, cy, blur, amb('night'))
UBX, UBY = 1700, 520
def shelf_night(c, t, rab=True, alive=True, look=(0, 0), bf='blank', bl=(0, 0), sp=True, umb=0): bear(c, SHX[4], 500, .5, True, face=bf, look=bl, shadow=False, speak=sp); rab and rabbit(c, SHX[7], 300, .42, alive, look, speak=sp)
def n1(c, t, s): tnt(c); shelf_night(c, t, True, False, sp=False); umbrella(c, 1740, 520, .55); motes(c, t, 26, col=(200, 214, 255)); on(s, t, WF(11, 1, "сыбырлады")) and [c.text(1300 + k * 40, 200 - k * 34, "...", 60, (210, 220, 255), 5, path=FB) for k in range(2)]
go(SC[11]['start'], flat(n1), push(1.0, 1.12, 960, 480), 'dip')
def n2(c, t, s): tnt(c, 1.6, 1300, 260, 1); bear(c, 520, 980, 1.05, True, face='blank', look=(1, -1), speak=False); rabbit(c, 1330, 640, 1.0, t > .3, (-1, .5)); motes(c, t, 14, col=(200, 214, 255))
go(LS(11, 2) - .4, n2, push(1.0, 1.1, 1060, 440), 'fade')
def nb_(c, t, face, look=(.8, -.6), z=1.7): tc(c, True, True, 1.2, 960, 520); lights(c, [(1200, 200, 700, (170, 190, 255), .3)]); bear(c, 860, 830, z, True, face=face, look=look); motes(c, t, 10, col=(200, 214, 255))
go(LS(11, 3) - .4, flat(lambda c, t, s: (nb_(c, t, 'blank'), ask(c, 1320, 300, P_(s, t, LS(11, 3)), t))), push(1.0, 1.1, 900, 560))
def rb_(c, t, look=(-.6, .4), z=1.6, x=960): tc(c, True, True, 1.2, 960, 520); lights(c, [(1200, 160, 760, (170, 190, 255), .35)]); rabbit(c, x, 820, z, True, look); motes(c, t, 12, col=(200, 214, 255))
def n4(c, t, s): rb_(c, t, x=700); a, b, d = [at(s, WF(11, 4, w)) - .2 for w in ("үйімді", "анамның", "атымды")]; a < t < b and mem(c, 1390, 400, 'home', 1.15 * pop(t, a, .25), clamp((t - a - .8) / 1.0)); b < t < d and (c.rect(1190, 170, 1590, 630, (255, 252, 242), 9, r=14), c.rect(1216, 196, 1564, 560, (180, 200, 226), 5), mama(c, 1390, 860, .62, 0, face="smile", shadow=False, role='x') if False else (c.ell(1390, 380, 120, 120, SKIN, 7), c.d.chord([v * SS for v in (1264, 244, 1516, 440)], 180, 360, fill=(205, 60, 55), outline=OUT, width=int(7 * SS)), [c.line([(1330 + k * 26, 340 + (k % 3) * 40), (1360 + k * 26, 420 - (k % 2) * 40)], SKIN, 40 * clamp((t - b - .3) / 1.0)) for k in range(5)])); t > d and ask(c, 1390, 420, 2.2 * pop(t, d, .25), t)
go(LS(11, 4) - .4, flat(n4), push(1.0, 1.08, 1000, 500))
go(LS(11, 5) - .4, flat(lambda c, t, s: nb_(c, t, 'sad', (.9, -.7), 1.8)), push(1.0, 1.08, 860, 560))
def n6(c, t, s): rb_(c, t, (0, .3), 1.5, 960); k = P_(s, t, LS(11, 6)); big_text(c, 430, 330, "30 ЖЫЛ", 120, k, fill=(200, 214, 255)); c.line([(1500, 60), (1700, 60), (1700, 260)], (150, 160, 200), 3); [c.line([(1700, 60), (1700 - a, 60 + b)], (150, 160, 200), 3) for a, b in ((200, 60), (150, 150), (60, 200))]; [c.d.arc([v * SS for v in (1700 - r, 60 - r, 1700 + r, 60 + r)], 90, 180, fill=(150, 160, 200), width=int(3 * SS)) for r in (70, 120, 170)]
go(LS(11, 6) - .35, flat(n6), push(1.0, 1.1, 960, 520))
def n7(c, t, s): nb_(c, t, 'wow' if t < 2 else 'sad', (0, -1), 1.8); k = max(0, 1 - abs(t - at(s, WF(11, 7, "шым")) - .3) / 1.0); heart(c, 860, 640, 70 + 16 * math.sin(t * 9) * (k > 0), (240, 70, 90)) if k > 0 else None; lights(c, [(860, 640, 420, (255, 150, 120), .5 * k)])
go(LS(11, 7) - .4, flat(n7), push(1.0, 1.12, 860, 580), 'cut')
def warm(c, t): vgrad(c, 0, 1080, (255, 214, 150), (244, 170, 110)); lights(c, [(960, 460, 900, (255, 244, 200), .6)]); c.amb = None
def n8(c, t, s): warm(c, t); arm(c, 1900, 1100, 1080, 640, (130, 70, 160), "palm", 1.0); arm(c, 0, 1100, 760, 700, TEAL, "fist", .72); dim(c, (255, 236, 200), .25)
go(WF(11, 7, "Жылы") - .15, flat(n8), push(1.0, 1.08), 'flash')
def n9(c, t, s): warm(c, t); tcup(c, 960, 700, 4.2, steam=1, t=t); [steam(c, 860 + k * 100, 420, t + k, 3) for k in range(3)]; dim(c, (255, 236, 200), .2)
go(WF(11, 7, "Шайдың") - .1, flat(n9), push(1.0, 1.08), 'fade')
def n10(c, t, s): warm(c, t); mama(c, 960, 1320, 1.45, 0, face="happy", role='x'); g = clamp((t - at(s, WF(11, 7, "Бірақ"))) / 1.6); [c.d.arc([v * SS for v in (960 - 300 - r, 420 - r * .7, 960 + 300 + r, 420 + r * .7)], *q, fill=(226, 90, 80), width=int(9 * SS)) for r in [(t * 200) % 240 + 60] for q in ((330, 390), (150, 210))] if g <= 0 else None; g > 0 and (dim(c, (206, 210, 232), .85 * g), fog(c, t, 300, 40, 3, g))
go(WF(11, 7, "Таныс") - .1, flat(n10), push(1.0, 1.06), 'fade')
def n11(c, t, s): rb_(c, t, (-.8, .2) if not on(s, t, WF(11, 8, "Қорқыныштысы")) else (0, 0), 1.5, 640)
go(LS(11, 8) - .4, n11, push(1.0, 1.16, 960, 520), 'fade')
DOOR = LE(11, 8) + .12
def n12(c, t, s): B(c, corner(), 1.0, am=amb('night')) if False else tnt(c, 1.7, 1500, 420, 2); d = max(0, t - at(s, DOOR)); lights(c, [(300, 540, 900, (255, 236, 180), .75 * clamp(d * 4))]) if d else None; umbrella(c, 1420, 130, 1.35, (7 * math.sin(d * 9) * max(0, 1 - d / 1.6)) if d else 0); rabbit(c, 620, 840, 1.25, d <= 0, (1, 0))
go(WF(11, 8, "Және") - .15, flat(n12), push(1.0, 1.1, 1060, 500))
def n13(c, t, s): tnt(c, 1.5, 1330, 260); rabbit(c, 960, 700, 1.5, False, speak=False); motes(c, t, 14, col=(200, 214, 255)); lights(c, [(200, 540, 900, (255, 236, 180), max(0, .5 - t * .3))])
go(LS(11, 9) - .35, flat(n13), push(1.0, 1.1, 960, 480))
def n14(c, t, s): ts(c, 2, 2.2, SHX[7], 230); c.ell(960, 700, 190, 30, (206, 156, 104), 0); [c.line([(960 + a, 700 + b), (960 + a + 26, 700 + b)], (190, 140, 90), 4) for a, b in ((-230, -10), (200, 12), (-60, 34))]; motes(c, t, 26); big_text(c, 960, 330, "?", 260, P_(s, t, WF(11, 9, "бос")), fill=WHITE); lights(c, [(300, 100, 900, (255, 230, 160), .35)])
go(WF(11, 9, "Ал") - .1, flat(n14), push(1.0, 1.12, 960, 520), 'fade')

# ================================================================ 12. THE SEARCH
def poster(c, x, y, s, rot=0):
    def f(q, x, y): q.rect(x - 150, y - 200, x + 150, y + 200, (255, 252, 240), 7); q.text(x, y - 160, "ІЗДЕЙМІЗ", 50, (220, 40, 50), path=FB); q.rect(x - 110, y - 126, x + 110, y + 110, (180, 216, 236), 5); q.ell(x, y + 10, 80, 80, SKIN, 6); cap0(q, x, y - 24, .74); [q.ell(x + d * 28, y + 8, 9, 10, OUT) for d in (-1, 1)]; q.d.arc([v * SS for v in (x - 24, y + 14, x + 24, y + 48)], 20, 160, fill=OUT, width=int(6 * SS)); q.text(x, y + 152, "АЙБЕК", 52, OUT, path=FB)
    put(c, 'poster', 340, 440, 170, 220, f, x, y, s, rot)
def a1(c, t, s): st(c); [c.rect(x - 9, 560, x + 9, 860, (120, 124, 136), 5) for x in (280, 1640)]; poster(c, 280, 560, .62); poster(c, 1640, 560, .62, 3); movecar(c, t, 1064, .5, 420, 500); d = 1 + int(clamp((t - at(s, WF(12, 1, "үш")) + .6) / .4) * 2.99) if on(s, t, WF(12, 1, "Анасы")) else 1; mama(c, 760 + 60 * t, 880, .78, t, face="sad", walk=t * 6, role='x'); friend(c, 1000 + 60 * t, 880, .74, t, face="sad", walk=t * 6 + 1, role='x'); on(s, t, WF(12, 1, "Анасы")) and label(c, 960, 125, f"{d}-КҮН", 74, bg=(220, 60, 66), sc=1)
go(SC[12]['start'], a1, push(1.0, 1.08, 960, 560), 'dip')
def a2(c, t, s): cl(c, 1.2, 960, 460, 1); tdesk(c, 900, 960, 1500); teach(c, 1120, 1190, 1.1, t, face="surprised", arms="shrug"); mama(c, 520, 1200, 1.0, t, face="think", look=(1, 0), role='x')
go(LS(12, 2) - .3, a2, push(1.0, 1.08, 1000, 500), 'whip')
def a3(c, t, s): hall3(c, 1.3, 960, 460, 2); serik(c, 1120, 1210, 1.12, t, face="cry" if t > 1.6 else "surprised", arms="shrug"); mama(c, 520, 1220, 1.0, t, face="surprised", look=(1, 0), role='x')
go(LS(12, 3) - .3, a3, push(1.0, 1.08, 1000, 500), 'whip')
def a4(c, t, s): hall3(c, 1.6, 600, 440, 4); mama(c, 960, 1290, 1.4, t, face="think" if t > 1.3 else "smile")
go(LS(12, 4) - .3, a4, push(1.0, 1.12, 960, 480))
def a5(c, t, s): B(c, park()); birds_(c, t); [bush(c, x, 960, .7, False) for x in (330, 1480)]; friend(c, 500 + 190 * t, 1020, .85, t, face="scared", walk=t * 11, look=(math.sin(t * 4), 0), role='x'); label(c, 960, 170, "АЙБЕК! ҚАЙДАСЫҢ?", 60, bg=(240, 130, 40), sc=P_(s, t, LS(12, 5) + .4))
go(LS(12, 5) - .3, flat(a5), push(1.0, 1.08, 960, 560), 'fade')
def a6(c, t, s): B(c, park(), 1.2, 960, 600); bush(c, 1400, 1010, 1.35, False); book_(c, 1400, 690, .62, -14 + 3 * math.sin(t * 3)); friend(c, 760, 1130, 1.05, t, face="happy", arms="point"); lights(c, [(1400, 690, 320, (255, 240, 160), .4)])
go(LS(12, 6) - .3, a6, push(1.0, 1.1, 1060, 560))
def a7(c, t, s): c.img.paste((112, 176, 96), (0, 0, *c.img.size)); [c.line([(x, y), (x + 8, y - 30)], (84, 146, 74), 6) for x in range(20, 1920, 90) for y in range(60, 1100, 120)]; book_(c, 960, 500, 1.9, -5); arm(c, 1900, 1240, 1400, 800, None, "palm", .8) if False else None
go(LE(12, 6) + .25, flat(a7), push(1.0, 1.1, 960, 480), 'zoom')
def a8(c, t, s): hr(c, 1.7, 960, 900); c.ell(960, 760, 420, 90, (150, 206, 238), 8); c.ell(860, 740, 150, 26, (216, 242, 255)); b = at(s, WF(12, 7, "Ал")) - .1; label(c, 960, 480, "ЕРІГЕН МҰЗ", 60, bg=(70, 150, 210), sc=pop(t, .4, .25) * (t < b)); u = clamp((t - b) / 1.2); t > b and ([c.poly([(1240 + k * 60, 720 + d * 60 + 0), (1240 + k * 60 + 36, 712 + d * 60), (1240 + k * 60 + 44, 748 + d * 60), (1240 + k * 60 + 8, 756 + d * 60)], (56, 52, 58)) for d in (0, 2.1) for k in range(int(12 * u))], label(c, 1400, 480, "КӨЛІК ІЗІ", 60, bg=(70, 74, 96), sc=pop(t, b + .3, .25)))
go(WF(12, 7, "еріген") - .2, flat(a8), push(1.0, 1.08, 1060, 600))
def tf(c, z=1.0, cx=960, cy=540, blur=0): B(c, toyfront(), z, cx, cy, blur)
def a9(c, t, s): tf(c); [c.poly([(k * 60 - 40, 960 + d), (k * 60, 954 + d), (k * 60 + 8, 980 + d), (k * 60 - 32, 986 + d)], (110, 106, 116)) for d in (0, 66) for k in range(int(26 * clamp(t / 1.0)))]; mama(c, -100 + 560 * min(t, 1.4), 1000, .82, t, face="surprised", walk=t * 10 if t < 1.4 else None, role='x'); friend(c, -330 + 560 * min(t, 1.4), 1020, .78, t, face="surprised", walk=t * 10 if t < 1.4 else None, role='x')
go(WF(12, 7, "Із", 2) - .1, flat(a9), push(1.0, 1.08, 960, 520), 'fade')
def a10(c, t, s): ts(c, 2, 1.2, 860, 560); bear(c, 960, 500, .75, True, face='blank', speak=False, shadow=False) if False else bear(c, 1330, 860, 1.0, True, face='blank', look=(-1, 0), speak=False); kyz(c, 380 + 470 * min(1, t / .8), 1090, .92, t, arms="point" if t > .8 else "up", walk=t * 14 if t < .8 else None)
go(LS(12, 8) - .35, flat(a10), push(1.0, 1.1, 1000, 560), 'whip')

# ================================================================ 13. IN TIME?
def b1(c, t, s): ts(c, 0, 1.15, 960, 480, 1); u = clamp(t / .5); mama(c, lerp(-200, 560, u), 1160, 1.0, t, face="surprised", walk=t * 14 if u < 1 else None, role='x'); friend(c, lerp(-500, 960, u), 1160, 1.0, t, face="happy", arms="point" if u >= 1 else "up", walk=t * 14 if u < 1 else None); cap(c, 1560, 700, 0.01)
go(SC[13]['start'] - .1, flat(b1), push(1.0, 1.08, 960, 520), 'flash')
def b2(c, t, s): tc(c, z=1.3, cx=900, cy=540, blur=3); bear(c, 960, 950, 2.0, True, face='blank'); fog(c, t, 420, 40, 3, .55)
go(LS(13, 2) - .35, flat(b2), push(1.0, 1.12, 960, 560), 'fade')
def b3(c, t, s): ts(c, 0); kyz(c, 960, 1110, .85, t, face="happy", arms="up", role='x'); [bear(c, 960 + 420 * math.cos(t * 5 + k * 1.05), 560 + 230 * math.sin(t * 5 + k * 1.05), .5, me=k == 0 and t > .8, shadow=False, rot=t * 200 + k * 60) for k in range(6)]; label(c, 960, 180, "100 АЮ", 90, bg=(220, 60, 66), sc=P_(s, t, LS(13, 3) + .1))
go(LS(13, 3) - .35, flat(b3), push(1.0, 1.05), 'whip')
def b4(c, t, s): tc(c, empty=True); [bear(c, 150 + k * 325 - 60 * t, 808, 1.12, shadow=False) for k in range(7)]
go(WF(13, 3, "Бәрінің") - .1, flat(b4), push(1.0, 1.1, 960, 600))
def b5(c, t, s): tc(c, empty=True); [(bear(c, x, 808, 1.12, shadow=False, smirk=k == 3), ask(c, x, 400, .8 * pop(t, .1 + .08 * k, .2), t + k)) for k, x in enumerate((240, 600, 960, 1320, 1680))]; big_text(c, 960, 180, "ҚАЙСЫСЫ АЙБЕК?", 120, P_(s, t, WF(13, 3, "Қайсысы")), fill=(255, 226, 60))
go(WF(13, 3, "Қайсысы") - .1, flat(b5), push(1.0, 1.06, 960, 500), 'zoom')
def boxed(c, x, y, s, t, face=None, smirk=False, dy=0, me=False, **kw): giftbox(c, x, y, s); bear(c, x, y - (130 + dy) * s, 1.05 * s, me, smirk, face=face, shadow=False, speak=False, **kw); giftbox(c, x, y, s, True)
def cdesk(c, y=860): c.rect(-20, y, 1940, 1100, (120, 90, 180), 8); c.rect(-20, y - 34, 1940, y + 6, (246, 206, 90), 7)
def b6(c, t, s): ts(c, 0, 1.2, 960, 420, 2); satushy(c, 600, 1160, 1.0, t, face="smile", arms="point"); kyz(c, 1560, 1130, .86, t, face="happy", role='x'); cdesk(c); u = ease(clamp((t - .6) / .9)); boxed(c, 1100, 850, .95, t, None, True, dy=300 * (1 - u))
go(WF(13, 3, "Ал") - .1, flat(b6), push(1.0, 1.08, 1000, 560))
def b7(c, t, s): ts(c, 0, 1.4, 1200, 460, 3); kyz(c, 760, 1200, 1.15, t, face="happy", arms="point"); cdesk(c, 940); boxed(c, 1420, 930, .9, t, None, True)
go(LS(13, 4) - .35, flat(b7), push(1.0, 1.08, 960, 560))
def b8(c, t, s): tc(c, empty=True); [bear(c, 60 + k * 300 - 90 * t, 808, 1.05, shadow=False) for k in range(8)]
go(LS(13, 5) - .5, flat(b8), push(1.0, 1.06, 960, 600), 'cut')
def b9(c, t, s): ts(c, 0, 1.6, 600, 420, 5); mama(c, 960, 1370, 1.6, t, face="sad" if not on(s, t, WF(13, 5, "күлкісін")) else "surprised", look=(1, .3), role='x')
go(WF(13, 5, "Бірақ") - .1, flat(b9), push(1.0, 1.16, 960, 460))
def b10(c, t, s): ts(c, 0, 1.5, 1200, 460, 5); lights(c, [(960, 480, 620, (255, 240, 170), .5)]); cdesk(c, 1010); boxed(c, 960, 1000, 1.75, t, None, True)
go(WF(13, 5, "жүз") - .1, flat(b10), push(1.0, 1.25, 960, 460), 'zoom')
def b11(c, t, s): ts(c, 0, 1.3, 700, 460, 4); lights(c, [(860, 400, 800, (255, 226, 170), .3)]); mama(c, 860, 1260, 1.35, t, face="happy", arms="up")
go(LS(13, 6) - .4, flat(b11), push(1.0, 1.08, 900, 480), 'flash')
PF15 = LE(13, 7) + .3
def b12(c, t, s):
    ts(c, 0, 1.6, 1200, 460, 6); cdesk(c, 1060); T = s.start + t; k = sg(s, t, WF(13, 7, "Бірақ"), 1.5); lights(c, [(960, 420, 800, (255, 220, 150), .55 * k)]); a = LS(13, 7) - .2; giftbox(c, 960, 1050, 2.0); lively = T > a; bear(c, 960, 800, 2.1, False, True, face=('sad' if T > WF(13, 7, "Бірақ") else 'blank') if lively else None, shadow=False, speak=False, look=(-.8, 0) if T > WF(13, 7, "дауысты") else (0, 0)); giftbox(c, 960, 1050, 2.0, True); dim(c, (30, 24, 60), .22 * (1 - k)); T > WF(13, 7, "дауысты") and tears(c, 960, 1190, 1.0, t); pf(c, s, t, PF15 - .1, 960, 520, 2.6)
go(LE(13, 6) + .2, flat(b12), push(1.0, 1.14, 960, 480), 'cut')
def inbox(c, t, face, x=960, y=1010, s=1.0): giftbox(c, x, y, s * 1.05); aibek(c, x, y - 30 * s, .92 * s, t, face=face, pose="sit", shadow=False); giftbox(c, x, y, s * 1.05, True); bow(c, x - 40 * s, y - 690 * s, .8 * s)
def b13(c, t, s): ts(c, 0, 1.15, 960, 460, 2); mama(c, 480, 1140, 1.0, t, face="cry" if False else "happy", arms="up" if t < 1 else "down", role='x'); friend(c, 1460, 1150, .96, t, face="happy", arms="up", role='x'); cdesk(c, 940); inbox(c, t, "surprised" if t < 1 else "smile", 960, 960); pf(c, s, t, PF15 + .02, 960, 560, 2.0); confetti(c, t)
go(PF15 + .1, b13, push(1.0, 1.1, 960, 500), 'flash')
def b14(c, t, s): ts(c, 0, 1.4, 1300, 460, 3); satushy(c, 1180, 1250, 1.2, t, face="surprised" if t < 1.4 else "think", arms="hips" if t < 1.4 else "shrug"); cdesk(c, 1000); inbox(c, t, "cool", 520, 1010, .8); star_x(c, 760, 760, 90, (240, 50, 50), 12, 6); c.text(760, 760, "−50%", 44, (255, 240, 120), path=FB)
go(LS(13, 9) - .4, flat(b14), push(1.0, 1.08, 960, 520))

# ================================================================ 14. HOME
def fam(c, t, af="smile", mf="smile", ff_="smile", m='eve', kettle_=0, mrole='x', frole='erlan', arole='aibek', marm="down", froz=False, **kw):
    kt(c, m); lights(c, [(960, 180, 820, (255, 214, 150), .45)]); t_ = 2.1 if froz else t; mama(c, 1390, 1120, .98, t_, face=mf, role=mrole, arms=marm); aibek(c, 960, 1170, .98, t_, face=af, pose="sit", role=arole); friend(c, 520, 1170, .96, t_, face=ff_, pose="sit", role=frole); table(c, 330, 1180, 900); teapot(c, 760, 882, .8); baursak_pile(c, 640, 882, 8, 20); [tcup(c, x, 850, .8, steam=1, t=t) for x in (450, 1050)]
def e1(c, t, s): fam(c, t, "happy", "happy", "happy"); a, b = at(s, WF(14, 1, "төрт")), at(s, WF(14, 1, "Ал")) - .1; k = pop(t, a, .25); m = t < b + 1.6; label(c, 960, 260, "4 990 ₸" if m else "БАҒА ЖЕТПЕС", 84 if m else 74, bg=(200, 50, 60) if m else (40, 130, 80), sc=k if m else pop(t, b + 1.6, .25)); b < t < b + 1.6 and cross(c, 960, 260, 100, pop(t, b, .2))
go(SC[14]['start'] - .1, flat(e1), push(1.0, 1.08, 960, 600), 'dip')
def e2(c, t, s): kt(c, 'eve', 1.5, 1000, 480, 5); lights(c, [(960, 300, 800, (255, 214, 150), .5)]); mama(c, 1100, 1330, 1.35, t, face="happy", role='x'); aibek(c, 760, 1330, 1.25, t, face="happy"); [heart(c, 930 + 60 * math.sin(t * 2 + k * 2), 330 - ((t * 90 + k * 110) % 330) + 60, 26 + 6 * k, (240, 80, 100)) for k in range(3)]
go(WF(14, 1, "Өйткені") - .1, flat(e2), push(1.0, 1.1, 940, 480), 'fade')
def e3(c, t, s): kt(c, 'eve', 1.3, 800, 480, 3); lights(c, [(960, 200, 800, (255, 214, 150), .45)]); friend(c, 560, 1220, 1.12, t, face="happy", look=(1, 0), role='x'); aibek(c, 1240, 1220, 1.15, t, face="smile", arms="think" if t < 2 else "shrug", look=(-1, 0))
go(LS(14, 2) - .5, e3, push(1.0, 1.08, 960, 500))
def e4(c, t, s): kt(c, 'eve', 1.6, 700, 480, 5); friend(c, 960, 1330, 1.5, t, face="cool", arms="down"); big_text(c, 1510, 440, "7 × 8 = ?", 90, P_(s, t, WF(14, 3, "жеті")), fill=WHITE)
go(LS(14, 3) - .3, flat(e4), push(1.0, 1.08, 1000, 480))
def e5(c, t, s): kt(c, 'eve', 1.6, 1100, 480, 5); aibek(c, 960, 1330, 1.5, t, face="think" if t < 1.4 else "happy", arms="think", look=(-.6, -.8))
go(LS(14, 4) - .4, flat(e5), push(1.0, 1.12, 960, 480))
def e6(c, t, s): ts(c, 2, 1.0); rabbit(c, SHX[7], 300, .42, False, speak=False) if False else None; aibek(c, 760, 1070, .9, t, face="think", arms="point", look=(1, -1)); k = pop(t, .5, .25); k > 0 and (c.ell(SHX[7], 200, 150 * k, 130 * k, None, 9, outline=(255, 90, 80)), ask(c, SHX[7], 220, .9 * k, t))
go(LS(14, 5) - .4, flat(e6), push(1.0, 1.14, 1100, 480), 'fade')
def e7(c, t, s): ts(c, 2, 1.35, 1300, 460, 3); a = at(s, WF(14, 5, "иығын")) - .2; satushy(c, 1100, 1240, 1.2, t, face="think" if t < 3 else "surprised", arms="shrug" if t > a else "hips"); aibek(c, 480, 1240, 1.0, t, face="surprised", look=(1, 0), role='x' if False else 'aibek')
go(WF(14, 5, "Бірақ") - .1, e7, push(1.0, 1.1, 1000, 500), 'cut')
def e8(c, t, s): B(c, myroom(True), 1.25, 1300, 460, 1, amb('night')); lights(c, [(1300, 260, 700, (170, 190, 255), .3)]); aibek(c, 760, 1190, 1.1, t, face="think", arms="think", look=(1, -.5)); k = pop(t, .7, .3); k > 0 and (c.ell(1390, 330, 250 * k, 190 * k, (236, 240, 255), 7), [c.ell(1130 - j * 60, 440 + j * 34, 34 - j * 9, 28 - j * 7, (236, 240, 255), 5) for j in range(3)], rabbit(c, 1390, 490, .62 * k, True, (-1, 0), speak=False))
go(LS(14, 7) - .4, flat(e8), push(1.0, 1.1, 1000, 480), 'dip')
def e9(c, t, s): kt(c, 'eve', 1.4, 960, 480, 4); lights(c, [(960, 200, 800, (255, 214, 150), .45)]); aibek(c, 960, 1270, 1.35, t, face="cool" if t > 1.2 else "think", arms="hips")
go(LS(14, 8) - .35, flat(e9), push(1.0, 1.1, 960, 480), 'fade')
def e10(c, t, s): kt(c, 'eve', 1.7, 620, 560, 3); c.rect(-20, 850, 1940, 1100, (120, 170, 160), 8); c.rect(-20, 820, 1940, 866, (236, 226, 210), 7); cry_ = at(s, LS(14, 9)) - .15; kettle(c, 860, 822, 1.7, t > cry_, t, 'pain' if t < cry_ + .8 else 'scared'); u = clamp(t / (cry_ + .01)); grab(c, 1900, 240, 1130 + (0 if t < cry_ else min(260, (t - cry_) * 900)), 420, ease(u), (130, 70, 160), "palm", .75); t > cry_ and [c.line([(860 + math.cos(a) * 330, 560 + math.sin(a) * 280), (860 + math.cos(a) * 420, 560 + math.sin(a) * 360)], (255, 90, 70), 12) for a in np.linspace(3.3, 6.1, 7)]
go(LE(14, 8) + .2, flat(e10), push(1.0, 1.08, 900, 540), 'cut')
def e11(c, t, s): fam(c, t, "surprised", "surprised", "surprised", froz=True); [c.text(x, y, "!", 110 * pop(t, .1 + k * .08, .2), (255, 90, 70), 9, WHITE, path=FB) for k, (x, y) in enumerate(((520, 250), (960, 230), (1390, 180)))]
go(LE(14, 9) + .12, flat(e11), push(1.0, 1.1, 960, 520), 'cut')

# ================================================================ 15. THE UMBRELLA
def u1(c, t, s): B(c, corner(), am=None); a = at(s, LS(15, 1)) ; e = ease(clamp((t - .05) / .5)); umbrella(c, 1000, 236, 1.05, 0, e, math.sin(t * 1.4) * .7, True); lights(c, [(975, 560, 420, (255, 214, 90), .28 * e)]); motes(c, t, 12, col=(200, 200, 255))
go(SC[15]['start'] - .25, flat(u1), lambda t, s: (lerp(1.0, 1.65, ease(t / s.dur)), lerp(960, 985, ease(t / s.dur)), lerp(540, 520, ease(t / s.dur))), 'dip')
def u2(c, t, s): c.img.paste((0, 0, 0), (0, 0, *c.img.size)); k = clamp(1 - t / .9); k > 0 and (c.poly(spline([(880, 540), (960, 540 - 46 * k), (1040, 540), (960, 540 + 46 * k)], 8), (255, 255, 255)), c.ell(960, 540, 36, 40 * k, (250, 190, 40)), c.ell(960, 540, 10, 38 * k, (10, 8, 16)))
go(LE(15, 1) + .3, flat(u2), still(), 'cut')
def u3(c, t, s): rays(c, t * 3, (30, 60, 130), (40, 76, 156)); umbrella(c, 560, 150, 1.35, 5 * math.sin(t * 2), .9 + .1 * math.sin(t), math.sin(t * 1.5)); big_text(c, 1290, 330, "КӨК ҚОЛШАТЫР", 92, P_(s, t, LS(15, 2)), fill=WHITE); k = P_(s, t, WF(15, 2, "Қай")); big_text(c, 1290, 480, "ҚАЙ ЖЕРДЕ?", 116, k); q = P_(s, t, WF(15, 2, "пікірге")); label(c, 1290, 680, "ПІКІРГЕ ЖАЗ!", 74, bg=(220, 60, 66), sc=q)
go(LS(15, 2) - .3, flat(u3), push(1.0, 1.06), 'fade')
def u4(c, t, s): rays(c, -t * 3, (250, 190, 70), (255, 208, 102)); aibek(c, 520, 1090, 1.08, t, face="smile", arms="point"); k = P_(s, t, WF(15, 2, "«жалғасы»")); c.rect(900, 270, 1780, 560, WHITE, 9, r=34); c.ell(1000, 415, 58, 58, (90, 150, 220), 6); w = "жалғасы"; n = int(clamp((t - at(s, WF(15, 2, "«жалғасы»")) + .1) / .5) * len(w)); c.text(1100, 415, (w[:n] or "Пікір жазу...") if n else "Пікір жазу...", 96 if n else 60, OUT if n else (150, 150, 160), path=FB, anchor='lm'); label(c, 1340, 700, "2-БӨЛІМ КЕРЕК ПЕ?", 70, bg=(220, 60, 66), sc=P_(s, t, WF(15, 2, "Екінші")))
go(WF(15, 2, "Екінші") - .1, flat(u4), push(1.0, 1.05), 'whip')
def s_end(c, t, s):
    rays(c, t * 3, (40, 140, 160), (52, 160, 180)); aibek(c, 430, 1080, 1.1, t, face="happy" if t < 1 else "cool", arms="point"); k = pop(t, .1, .3) * (1 + .03 * math.sin(t * 7)); w, h = 470 * k, 190 * k
    if k > .05: c.rect(1300 - w, 470 - h, 1300 + w, 470 + h, (222, 28, 38), 12, r=44, outline=WHITE); c.text(1300, 405, "АРНАҒА", 120 * k, fill=WHITE, path=FB); c.text(1300, 530, "ЖАЗЫЛ!", 120 * k, fill=WHITE, path=FB)
go(WF(15, 2, "Арнаға") - .1, flat(s_end), push(1.0, 1.03), 'zoom')

SH.sort(key=lambda x: x.start)
for _p, _n in zip(SH, SH[1:]): _p.end = _n.start
SH[-1].end = E.TL['total'] + 3.2
E.TAGS.clear(); E.TIMERS.clear()
