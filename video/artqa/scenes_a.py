"""«Егер өміріңді артқа қайтара алсаң ше?», part 1: scenes 1-6 (16:9), driven by the word timings of the voice.
go(T, fn, cam, trans) starts a shot at T; it lasts until the next one."""
from marks import *   # noqa
from cast import _bz
from places import stadium, street_day, school_yard, classroom, myroom, park

def go(T, fn, cam=None, trans='cut'): SH.append(Shot(T, T + 1, fn, cam=cam or push(1.0, 1.08), trans=trans, tdur=.5 if trans in ('dip', 'fade') else .28))
def P_(s, t, T, d=.25): return pop(t, at(s, T), d)
def on(s, t, T): return t >= at(s, T)
def sg(s, t, T, d=.5): return seg(t, at(s, T), at(s, T) + d)
def flat(fn): fn.flat = True; return fn
def flash(c, k, col=(255, 255, 255)):
    if k > 0: c.img = Image.blend(c.img, Image.new('RGB', c.img.size, col), min(1, k)); c.d = ImageDraw.Draw(c.img)
def B(c, im, z=1.0, cx=960, cy=540, blur=0, am=None): bgz(c, im, z, cx, cy, blur, am) if z > 1 or blur else bg(c, im, am)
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
def ask(c, x, y, s, t=0, tx='?'): s > .02 and c.text(x, y + math.sin(t * 5) * 12, tx, 130 * s, fill=(255, 220, 60), stroke=12 * s, path=FB)
def class_kids(c, t, y=1090, s=.5, face="happy", arms="down", n=6, x0=200, dx=300, erlan=None):
    """erlan = the place where he sits; None keeps it for a line of his own"""
    for k in range(n):
        x = x0 + k * dx; f = (girl, boy2, friend, nurbol, boy2, girl)[k % 6]
        if f is friend and erlan is False: desk(c, x, y - 60, 230); continue
        f(c, x, y, s, t + k * .3, face=face, arms=arms, pose="sit", role='x'); desk(c, x, y - 60, 230)
def desk_(c, x, y, w=900): paste(c, tinted(('tb', w), table_(w), c.amb), x - w / 2, y)
def cl(c, z=1.0, cx=960, cy=540, blur=0, tx=None):
    B(c, classroom(), z, cx, cy, blur)
    if tx and z == 1: [c.text(960, 230 + k * 110, q, 66 if k == 0 else 56, (240, 246, 236) if k == 0 else (250, 226, 130), path=FX) for k, q in enumerate(tx)]
def kt(c, m='morning', z=1.0, cx=960, cy=540, blur=0): B(c, kitchen(m), z, cx, cy, blur, amb(m) if m != 'day' else None)
def yd(c, z=1.0, cx=960, cy=540, blur=0, m='day'): B(c, yard(m), z, cx, cy, blur, amb(m) if m != 'day' else None)
def bench(c, x, y, s=1.0): [c.rect(x + d * 150 * s - 10 * s, y - 60 * s, x + d * 150 * s + 10 * s, y, (90, 92, 104), 4 * s) for d in (-1, 1)]; c.rect(x - 200 * s, y - 78 * s, x + 200 * s, y - 54 * s, mul((190, 130, 80), c.amb), 5 * s, r=6 * s)
def tea(c, *a, **k): agai(c, *a, role='teacher', **k)
def rayz(c, t, a, b): rays(c, t, a, b)
def dark(c, k, col=(16, 12, 34)): dim(c, col, k) if k > 0 else None
def fade_in(t, d=.5): return clamp(t / d)
def tpl(c, x, y, s, size, k=1.0, fill=(255, 226, 70)): big_text(c, x, y, s, size, k, fill=fill)
def bang(c, x, y, r, k=1.0): star_x(c, x, y, r * k, (255, 226, 80), 10, 8)

# ================================================================ presses of the button
PR = {2: LE(3, 6) + .3, 3: LE(4, 2) + .2, 4: LE(4, 6) + .15, 5: WF(4, 9, "басты", 0) + .05, 6: WF(4, 9, "басты", 1) + .05, 7: WF(4, 9, "басты", 2) + .05, 8: LE(5, 4) + .2, 9: SC[10]['start'] - .75, 10: LE(10, 3) + .2, 11: LE(10, 5) + .15}
def pressshot(n, hold=.42):
    """close-up: thumb on the button, the counter jumps"""
    def f(c, t, s):
        rayz(c, t * 20, (120, 18, 34), (146, 26, 42)); k = clamp(t / .13); d = t > .13 and t < .34; btn(c, 960, 520, 1.25, n - 1 if t < .13 else n, 1 if d else 0, t=t, warm=1); finger_(c, 960, 500 + (20 if d else 0), min(1, k) if t < .34 else 1 - clamp((t - .34) / .2), 1.0); click(c, 960, 520, t - .13, 1.0)
    return flat(f)

# ================================================================ 1. HOOK
B1 = WF(1, 1, "артқа") + .1
def cupk(c, t, u, vh, press):
    """u: 0 the cup stands on the edge, .5 it hits the floor, 1 scattered"""
    kt(c, 'day'); tablew(c, 700, 1980, 600, 330); btn(c, 1450, 566, .22, None)
    fall = clamp(u / .45); br = clamp((u - .45) / .4); x = 760 - 130 * fall; y = 520 + 370 * fall ** 2
    if br <= 0: put(c, 'cupx', 260, 200, 130, 110, lambda q, a, b: tcup(q, a, b, 1.2), x, y, 1.0, 150 * fall)
    else: shards(c, 630, 900, br)
    aibek(c, 1160, 1230, 1.12, t, face="surprised" if u > .1 and not vh else "cool", arms="up" if u > .15 and not vh else "point" if press else "down", look=(-1, .6), shadow=False); tablew(c, 700, 1980, 600, 330) if False else None
def h0(c, t, s):
    T = s.start + t
    if T < B1: cupk(c, t, clamp((t - .12) / 1.0), False, False); .55 < t < .85 and bang(c, 630, 880, 200, 1 - (t - .55) / .5)
    else: u = clamp((T - B1) / .75); cupk(c, t, 1 - ease(u), True, True); vhs(c, t, 1, u < 1); click(c, 1450, 560, T - B1 + .05, .35)
go(0, flat(h0), shake(push(1.0, 1.04), 4), 'cut')
def h0b(c, t, s): rayz(c, -t * 26, (34, 24, 84), (48, 36, 112)); clock(c, 960, 470, .92, 6 - t * 5, 60 - t * 900); aibek(c, 330, 1090, .95, t, face="happy", arms="up"); btn(c, 1580, 640, .75, None, t=t, warm=1); tpl(c, 960, 190, "АРТҚА ҚАЙТАРА", 120, P_(s, t, s.start + .02)); tpl(c, 960, 840, "АЛСАҢ ШЕ?", 170, P_(s, t, WF(1, 1, "алсаң")), WHITE)
go(WF(1, 1, "қайтара") + .1, flat(h0b), push(1.0, 1.08), 'flash')
def h1(c, t, s):
    k = [WF(1, 1, "ұятты"), WF(1, 1, "жаман"), WF(1, 1, "ренжіген")]; e = [WF(1, 1, "жоқ", j) - .02 for j in range(3)]; T = s.start + t; n = sum(T >= q - .1 for q in k)
    C = [((60, 20, 40), (80, 28, 52)), ((170, 60, 80), (190, 76, 96)), ((40, 90, 170), (54, 108, 190)), ((40, 130, 100), (54, 148, 116))][n]; rayz(c, t * 10, *C)
    if n == 0: btn(c, 960, 520, 1.3, None, 1 if .35 < t < .55 else 0, t=t, warm=1); finger_(c, 960, 500, clamp(t / .35)); click(c, 960, 520, t - .35)
    else:
        z = T >= e[n - 1]; u = T - e[n - 1]
        if n == 1: ab(c, 960, 1130, 1.0, t, 'uyal' if not z else 'aibek', face='sad' if not z else 'cool'); [(f(c, x, 1010, .62, t, face="happy", arms="point" if x < 900 else "up", role='x')) for f, x in ((girl, 300), (boy2, 560), (friend, 1380), (kyz, 1640))] if not z else confetti(c, t)
        elif n == 2: paper(c, 960, 500, 620, 760, 6, 0); c.text(960, 430, "5" if z else "2", 420 * (1 + .3 * max(0, 1 - u / .2) if z else 1), (40, 160, 80) if z else (226, 36, 46), path=FB)
        else: erl(c, 1220, 1110, .98, t, face="happy" if z else "sad", arms="up" if z else "down", role='x'); aibek(c, 700, 1110, .98, t, face="happy" if z else "sad", arms="up" if z else "down"); heart(c, 960, 380, 90 * (1 if z else .9), crack=0 if z else 1.0)
        z and (poof(c, 960, 520, u, 2.0), flash(c, .6 - u * 3))
        tpl(c, 960, 130, ("ҰЯТТЫ СӘТ", "ЖАМАН БАҒА", "РЕНЖІГЕН ДОС")[n - 1], 96, P_(s, t, k[n - 1]) if not z else 0); z and tpl(c, 960, 130, "ЖОҚ!", 130, pop(T, e[n - 1], .2), (140, 255, 160))
go(WF(1, 1, "бір") - .15, flat(h1), push(1.0, 1.05), 'zoom')
def h2(c, t, s): B9(c, 'eve', 1.6, 1200, 420, 4); aibek(c, 860, 1290, 1.35, t, face="cool", arms="point"); btn(c, 1310, 470 + 10 * math.sin(t * 3), .72, 8, t=t, warm=1)
go(LS(1, 2) - .15, flat(h2), push(1.0, 1.1, 1000, 500), 'whip')
def h3(c, t, s): room9(c, t, 'eve', main='think', arms='down'); tpl(c, 960, 120, "НЕШЕ АЙБЕК БАР?", 100, P_(s, t, WF(1, 2, "неше")))
go(WF(1, 2, "Ал") - .1, flat(h3), push(1.0, 1.04), 'zoom')
HD9 = [(130, 470), (285, 470), (440, 470), (640, 330), (790, 345), (1190, 270), (1690, 310), (1640, 730)]
def h4(c, t, s):
    room9(c, t, 'eve', main='surprised', sil=on(s, t, WF(1, 3, "Төсектің")))
    for j, (x, y) in enumerate(HD9): k = pop(t, .1 + j * .07, .18); k > .02 and (c.ell(x, y, 40 * k, 40 * k, (226, 40, 50), 6, outline=WHITE), c.text(x, y, str(j + 1), 48 * k, WHITE, path=FB))
go(LS(1, 3) - .3, flat(h4), push(1.0, 1.05, 1000, 540), 'cut')
def underbed(c, t, face, talk=False, light=0.0, **kw):
    """Aibek with the cup lying in the dark under the bed"""
    c.img.paste((22, 16, 34), (0, 0, *c.img.size)); c.amb = tuple(int(v) for v in (150 + 90 * light, 146 + 90 * light, 200 + 40 * light)); c.rect(0, 0, 1920, 190, mul((120, 78, 50), c.amb), 9); [c.line([(x, 0), (x + 30, 186)], mul((90, 56, 36), c.amb), 8) for x in range(80, 1920, 260)]; c.rect(0, 900, 1920, 1080, mul((150, 100, 66), c.amb), 0); [c.ell(x, 890 + q, 40, 20, mul((130, 126, 140), c.amb), 4) for x, q in ((240, 0), (1660, 14))]; boot(c, 1500, 950, .5) if False else ball(c, 1640, 850, 50, .4)
    ab(c, 960, 1390, 1.35, t, 'unsiz', face=face, cup_=False, arms='down', shadow=False, **kw); c.ell(690, 905, 34, 34, mul(SKIN, c.amb), 7); tcup(c, 760, 870, 1.0, steam=0); lights(c, [(960, 760, 900, (190, 180, 255), .16 + .2 * light)])
def h5(c, t, s): underbed(c, t, 'sad'); dark(c, .8 * (1 - clamp((t - .35) / .5))); t < 1.0 and eyes(c, 960, 455, 1.36, t + 1); k = P_(s, t, WF(1, 3, "Тоғыз")); k > .02 and (c.ell(1330, 330, 130 * k, 130 * k, (226, 40, 50), 12, outline=WHITE), c.text(1330, 330, "9", 170 * k, WHITE, path=FB))
go(WF(1, 3, "астына") - .05, flat(h5), push(1.0, 1.12, 960, 520), 'whip')
def h6(c, t, s): rayz(c, t * 8, (150, 24, 40), (176, 36, 54)); [ab(c, x, 1230 + 30 * abs(j - 3), .92, t + j, w, face='surprised' if w not in ('ashu',) else None, arms='point' if w != 'unsiz' else 'phone') for j, (x, w) in enumerate(((180, 'tatti'), (430, 'mult'), (700, 'ekilik'), (960, 'ashu'), (1220, 'uyal'), (1480, 'tatti'), (1740, 'tatti')))]
go(LS(1, 4) - .1, flat(h6), shake(push(1.0, 1.16, 960, 480), 8), 'flash')
def h7(c, t, s): rayz(c, -t * 9, (28, 60, 120), (38, 80, 150)); clock(c, 960, 410, .8, 19 - t * 4, 60 - t * 700); tpl(c, 1140, 830, "10 САҒАТ БҰРЫН", 112, P_(s, t, LS(1, 5) + .1)); aibek(c, 330, 1080, .85, t, face="cool") if on(s, t, WF(1, 5, "жалғыз")) else None; vhs(c, t, .5, False)
go(LS(1, 5) - .25, flat(h7), push(1.0, 1.08), 'zoom')

# ================================================================ 2. THE COOKIE TIN
def a1(c, t, s):
    B9(c, 'morning'); beam_ = lights(c, [(1380, 300, 700, (255, 226, 150), .4)]); calendar(c, 700, 420, .95, flip=clamp(1 - t / .7)); g = .5 < t < 1.75
    lowbed(c, 40, 1010, 560, t, who=lambda q: g and (eyes(q, 420, 940, .66, 1.0, .5), tcup(q, 530, 962, .34))); aibek(c, 330, 880, .62, t, face="sleep" if t < 1.0 else "surprised", pose="sit", arms="up" if t > .9 and t < 2 else "down", shadow=False); t < 1.0 and zzz(c, 420, 400, t, .8)
    x = 1960 - 420 * clamp((t - .7) / .5); t > .7 and mama(c, x, 1080, .98, t, face="surprised", arms="hips"); label(c, 700, 200, "СЕЙСЕНБІ, ТАҢ", 44, bg=(226, 60, 66), sc=P_(s, t, s.start + .4))
go(SC[2]['start'], flat(a1), push(1.0, 1.06, 1000, 560), 'dip')
def a2(c, t, s): kt(c, 'morning', 1.3, 1100, 480, 3); mama(c, 760, 1220, 1.12, t, face="think"); aibek(c, 1300, 1220, 1.05, t, face="sleep" if (t % 2) < .4 else "sad", look=(-1, 0)); [c.ell(760, 700 + k * 74, 13, 13, WHITE, 5) for k in (0, 1, 3)]; c.d.ellipse([v * SS for v in (722, 810, 798, 886)], outline=(255, 226, 70), width=int(9 * SS)); c.line([(752, 838), (764, 862)], WHITE, 4)
go(WF(2, 1, "Көйлегімнің") - .05, flat(a2), push(1.0, 1.1, 860, 560), 'whip')
def a3(c, t, s): rayz(c, t * 5, (44, 110, 190), (58, 130, 208)); q = on(s, t, WF(2, 2, "Ішінде")); k = sg(s, t, WF(2, 2, "бар") + .1, .4); tin(c, 960, 900, 1.75, q, .55 * k if q else 0); tpl(c, 960, 170, "ӘР ҮЙДЕ БАР!", 116, P_(s, t, WF(2, 2, "печеньенің")) * (not q)); q and tpl(c, 960, 170, "ПЕЧЕНЬЕ БАР МА?", 100, P_(s, t, WF(2, 2, "Ішінде"))); q and k < 1 and [c.ell(560 + j * 200, 420 + 20 * math.sin(t * 4 + j), 70, 66, (222, 166, 90), 7) or [c.ell(560 + j * 200 + a, 420 + b + 20 * math.sin(t * 4 + j), 9, 9, (110, 66, 40)) for a, b in ((-24, -20), (20, -8), (-6, 24))] for j in range(5)]
go(LS(2, 2) - .2, flat(a3), push(1.0, 1.08), 'zoom')
def a4(c, t, s): intin(c); [label(c, x, y, tx, 58, bg=(226, 60, 66), sc=P_(s, t, WF(2, 2, w))) for x, y, tx, w in ((700, 760, "ИНЕ", "ине"), (420, 560, "ЖІП", "жіп"), (1200, 420, "ТҮЙМЕЛЕР", "түймелер"))]; on(s, t, WF(2, 2, "Ішінде", 1)) or tpl(c, 960, 480, "ЖОҚ!", 230, P_(s, t, WF(2, 2, "жоқ") - .1), WHITE)
go(WF(2, 2, "Әрине") - .05, flat(a4), push(1.0, 1.08), 'flash')
def a5(c, t, s): kt(c, 'morning', 1.5, 900, 480, 4); tablew(c, 200, 1720, 860); aibek(c, 960, 1330, 1.35, t, face="sad" if not on(s, t, WF(2, 3, "алданамын")) else "cry", look=(-.6, .7), shadow=False); tablew(c, 200, 1720, 900, 260); tin(c, 560, 890, 1.0, True); tinlid(c, 1400, 860, .9); label(c, 1400, 330, "10 ЖЫЛ", 84, bg=(226, 60, 66), sc=P_(s, t, LS(2, 3) + .2)); on(s, t, WF(2, 3, "Он", 1)) and label(c, 1400, 480, "0 ПЕЧЕНЬЕ", 70, sc=P_(s, t, WF(2, 3, "Он", 1)))
go(LS(2, 3) - .2, flat(a5), push(1.0, 1.1, 960, 500))
def a6(c, t, s): intin(c, 5); k = sg(s, t, WF(2, 4, "біреуі") - .2, .5); btn(c, 1060, 590, .55 + .55 * sg(s, t, WF(2, 4, "Үлкен"), .3), None, rot=-14, t=t, warm=k); k and not on(s, t, WF(2, 4, "Үлкен")) and tpl(c, 1060, 250, "БӨТЕН", 110, P_(s, t, WF(2, 4, "бөтен"))); on(s, t, WF(2, 4, "Қызыл")) and star_x(c, 1240, 380, 60 * abs(math.sin(t * 5)), WHITE, 4, 4)
go(LS(2, 4) - .3, flat(a6), push(1.0, 1.18, 1040, 570), 'zoom')
def a7(c, t, s): kt(c, 'morning', 2.0, 900, 400, 8); j = sg(s, t, WF(2, 4, "Астында") - .1, .45); palm_(c, 960, 620, 1.05); btn(c, 960, 560 - 60 * j, .8 + .35 * j, 1 if j else None, t=t, warm=1); j < .1 and [c.line(spline([(x, 330), (x + 24, 270), (x - 14, 220), (x + 14, 160)], 8, False), (255, 150, 110), 13) for x in (760, 960, 1160)]
go(WF(2, 4, "Қолға") - .1, flat(a7), push(1.0, 1.06, 960, 520))
def a8(c, t, s): rayz(c, t * 3, (18, 20, 30), (26, 30, 42)); c.rect(560, 240, 1360, 830, (66, 70, 84), 14, r=70); c.rect(640, 320, 1280, 750, (14, 22, 16), 9, r=36); k = P_(s, t, WF(2, 4, "бір")); c.text(960, 530, "1", 400 * max(.001, k), (128, 255, 150), path=FB) if k > .02 else None; on(s, t, LS(2, 5)) and tpl(c, 960, 160, "ОСЫ БІРДІ ЕСІҢДЕ САҚТА!", 84, P_(s, t, LS(2, 5) + .1)); lights(c, [(960, 480, 700, (90, 255, 130), .14)])
go(WF(2, 4, "Онда") - .1, flat(a8), push(1.0, 1.05, 960, 440), 'cut')
def a9(c, t, s): kt(c, 'morning'); mama(c, 1400, 1050, 1.0, t, face="happy"); q = WF(2, 5, "Кейін") - .15; k = clamp((t - at(s, WF(2, 5, "мән"))) / .6); aibek(c, 640, 1060, 1.0, t, face="cool" if t < at(s, q) else "sad", arms="shrug" if k < .5 else "down"); y = lerp(560, 760, k); k < 1 and btn(c, 850 - 130 * k, y, .26 * (1 - .5 * k), None); c.ell(1310, 640, 16, 16, WHITE, 5) if k > .5 else None; e = clamp((t - at(s, q)) / .4); dark(c, .55 * e, (40, 10, 40)); e and tpl(c, 960, 190, "КЕЙІН ӨКІНЕДІ...", 96, pop(t, at(s, q) + .1, .2), (255, 110, 100))
go(WF(2, 5, "Айбек") - .1, flat(a9), push(1.0, 1.08, 760, 560), 'zoom')

# ================================================================ 3. «АПА!»
WINB = (52, 156, 312, 548)
def klass(c, t, k=0, face="think", stand=False, tf="think", ta="hips", mface="cool", ghostly=False, erlan=None, board=("ТАҚТАҒА КІМ ШЫҒАДЫ?",), marms="down", **kw):
    cl(c, tx=board)
    if ghostly: x = -60 + 260 * clamp(ghostly); thru(c, WINB, lambda q: ab(q, x, 650, .5, t, 'unsiz', walk=t * 7))
    tea(c, 1500, 960, .82, t, face=tf, arms=ta); class_kids(c, t, 1100, .46, face, n=6, x0=170, dx=316, erlan=erlan)
    if stand: aibek(c, 960, 1080, .74, t, face=mface, arms=marms, **kw)
def b1(c, t, s): klass(c, t, ghostly=t / 2.6 if t < 3 else 0); aibek(c, 960, 1130, .56, t, face="sleep" if t < 1 else "surprised", pose="sit"); desk(c, 960, 1010, 260)
go(SC[3]['start'], flat(b1), push(1.0, 1.05, 900, 540), 'whip')
def b2(c, t, s): cl(c, 1.5, 700, 420, 4); q = at(s, LE(3, 2)) + .15; aibek(c, 960, 1290, 1.4, t, face="cool" if t < q else "surprised", arms="up" if t < .7 else "down"); t > q and [c.line([(960 + a * 330, 470 + b * 230), (960 + a * 450, 470 + b * 300)], (255, 90, 80), 16) for a, b in ((-1, -.7), (1, -.7), (-1.1, .4), (1.1, .4))]; t > q and tpl(c, 1480, 300, "АПА?!", 150, pop(t, q + .15, .2), (255, 110, 100))
go(LS(3, 2) - .3, flat(b2), push(1.0, 1.12, 960, 480))
def b3(c, t, s): klass(c, 0, face="surprised", stand=True, tf="surprised", ta="down", mface="scared", board=()); dark(c, .45); lights(c, [(960, 620, 420, (255, 246, 210), .5)]); tpl(c, 960, 200, "ТЫНЫШТЫҚ", 110, P_(s, t, LS(3, 3)) * (not on(s, t, WF(3, 3, "Бүкіл"))), (200, 210, 255))
go(LS(3, 3) - .2, flat(b3), push(1.0, 1.12, 960, 600), 'cut')
def b4(c, t, s): B(c, classroom(), 3.6, 180, 340, 0); k = on(s, t, WF(3, 3, "көгершін", 0) + .3); pigeon(c, 960, 760, 4.2, t, not k); k and (c.ell(1160, 610, 30, 30, WHITE, 6), c.ell(1166, 610, 13, 13, OUT), tpl(c, 1400, 380, "?!", 200, P_(s, t, WF(3, 3, "көгершін") + .4), (255, 226, 70)))
go(WF(3, 3, "Тіпті") - .1, flat(b4), push(1.0, 1.12, 1000, 560), 'whip')
def b5(c, t, s): cl(c, 1.6, 1400, 420, 4); tea(c, 960, 1330, 1.45, t, face="think", arms="hips"); k = P_(s, t, WF(3, 4, "мұртым")); label(c, 1450, 520, "← МҰРТ", 70, bg=(226, 60, 66), sc=k)
go(LS(3, 4) - .3, flat(b5), push(1.0, 1.3, 960, 420))
def fallen(c, x, y, t, u, s=.62):
    """Erlan rolls off the desk; u 0..1"""
    lay(c, friend, x + 120 * u, lerp(y - 280, y, ease(u)), s, -100 * u, t, face="happy", arms="up", role='x'); u >= 1 and [star_x(c, x + 120 + 260 * math.cos(t * 3 + j), y - 120 + 60 * math.sin(t * 3 + j), 24, (255, 226, 80), 5, 3) for j in (0, 2, 4)]
def b6(c, t, s): klass(c, t, face="happy", stand=True, tf="think", mface="scared", board=(), erlan=False); [tpl(c, 330 + k * 430, 210 + (k % 2) * 130, "ХА-ХА!", 86, P_(s, t, LS(3, 5) + k * .12)) for k in range(4)]; u = clamp((t - at(s, WF(3, 5, "Ерлан")) + .1) / .5); fallen(c, 780, 950, t, u) if u > 0 else (friend(c, 802, 1100, .46, t, face="happy", pose="sit", role='x'), desk(c, 802, 1040, 230))
go(LS(3, 5) - .2, flat(b6), shake(push(1.0, 1.08, 860, 600), 5), 'flash')
def b7(c, t, s): B(c, classroom(), 1.7, 960, 300, 7); dark(c, .5, (60, 10, 30)); ab(c, 960, 1300 + 20 * t, 1.35, t, 'uyal', face="sad", blush=1.0 + .15 * math.sin(t * 6)); [c.line([(960 + a * 700, 60 + b * 100), (960 + a * 420, 200 + b * 90)], (255, 226, 80), 16) for a, b in ((-1, 0), (1, 0), (-1.1, 4), (1.1, 4))]; [tpl(c, x, y, "ХА-ХА", 70 + 14 * math.sin(t * 9 + x), 1, (255, 190, 190)) for x, y in ((260, 300), (1660, 260), (240, 740), (1690, 700))]
go(WF(3, 5, "Мұндай") - .1, flat(b7), push(1.0, 1.14, 960, 480), 'zoom')
def b8(c, t, s): B(c, classroom(), 1.8, 960, 300, 8); q = at(s, WF(3, 6, "қайтарсам")); ab(c, 700, 1310, 1.4, t, 'uyal', say='aibek', face="sad" if t < q else "surprised", arms="down", look=(.6, .6)); k = clamp((t - q + .5) / .5); btn(c, 1330, 640 - 60 * k, .3 + .5 * k, 1, t=t, warm=1) if k > 0 else None; k > .8 and tpl(c, 1330, 230, "?", 150, 1)
go(LS(3, 6) - .3, flat(b8), push(1.0, 1.1, 960, 520))
go(PR[2] - .13, pressshot(2), push(1.0, 1.05), 'cut')
go(PR[2] + .42, rewind(LE(3, 5), LS(3, 1) + .3, SH, LS(3, 7) - .3 - PR[2] - .42), still(), 'flash')
def b9(c, t, s): klass(c, t); aibek(c, 960, 1130, .56, t, face="surprised", pose="sit"); desk(c, 960, 1010, 260); t < .5 and flash(c, .7 - t * 1.4)
go(LS(3, 7) - .3, flat(b9), push(1.0, 1.06, 1200, 520))
def b10(c, t, s): cl(c, 1.5, 700, 420, 4); q = at(s, WF(3, 8, "ағай")); aibek(c, 960, 1290, 1.4, t, face="think" if t < q else "happy", arms="think" if t < q else "up"); t > q and tpl(c, 1480, 300, "АҒАЙ!", 150, pop(t, q, .2), (140, 255, 160)); t < q and [c.ell(1240 + k * 70, 330, 20, 20, WHITE, 5) for k in range(int(t * 4) % 4)]
go(LS(3, 8) - .25, flat(b10), push(1.0, 1.1, 960, 480))
def b11(c, t, s): klass(c, t, face="smile", stand=True, tf="smile", ta="down", mface="cool", board=()); k = P_(s, t, WF(3, 9, "Ерлан")); label(c, 600, 690, "ЕРЛАН: ОРНЫНДА", 40, bg=(40, 140, 90), sc=k * (not on(s, t, WF(3, 9, "Бәрі"))))
go(LS(3, 9) - .3, flat(b11), push(1.0, 1.08, 860, 640))
def b12(c, t, s): rayz(c, t * 4, (60, 50, 130), (74, 64, 150)); q = WF(3, 9, "Айбектен"); [(f(c, x, 1010, .7, t, face="smile", role='x'), c.text(x, 300, "...", 90, (190, 190, 230), path=FB)) for f, x in ((girl, 260), (boy2, 560), (friend, 1360), (kyz, 1660))]; tea(c, 960, 960, .78, t, face="smile") if not on(s, t, q) else aibek(c, 960, 1180, 1.12, t, face="happy", arms="up"); tpl(c, 960, 150, "БӘРІ ҰМЫТТЫ", 110, P_(s, t, WF(3, 9, "Бәрі")) * (not on(s, t, q))); on(s, t, q) and btn(c, 1240, 330, .4, 2, t=t, warm=1)
go(WF(3, 9, "Бәрі") - .1, flat(b12), push(1.0, 1.06), 'whip')
def b13(c, t, s): rayz(c, t * 3, (18, 20, 30), (26, 30, 42)); btn(c, 960, 430, 1.25, 1 if not on(s, t, WF(3, 10, "екі")) else 2, t=t, warm=1); click(c, 960, 740, t - at(s, WF(3, 10, "екі")), .3) if False else None
go(LS(3, 10) - .25, flat(b13), push(1.0, 1.15, 960, 620))
def sclos(c, t, x, y, w, h, op=.25, big=1.0):
    wardrobe(c, x, y, w, h, op, lambda q: (ab(q, x, y + 20, h / 900, t, 'uyal', face="cry"), dark(q, .25)), (120, 140, 160))
def b14(c, t, s): B(c, classroom()); sclos(c, t, 1560, 900, 330, 600, .3); [c.text(1560 + 90 * math.sin(k * 2 + t), 240 - 20 * k, "♪" if False else "хны-ы...", 44, (190, 214, 255), 6, path=FB) for k in range(1)]; [waves(c, 1560, 560, (t * .8) % 1, (170, 200, 255), 2, 240)]; q = at(s, WF(3, 10, "Айбек")); aibek(c, 500 + 330 * max(0, t - q) , 1040, .86, t, face="happy", walk=t * 8, look=(-.4, 0)); btn(c, 640 + 330 * max(0, t - q), 700, .16, None)
go(WF(3, 10, "Ал") - .1, flat(b14), push(1.0, 1.1, 1180, 540), 'fade')
def b15(c, t, s): c.img.paste((52, 34, 30), (0, 0, *c.img.size)); ab(c, 960, 1480, 1.5, t, 'uyal', face="cry", look=(0, .2)); tears(c, 960, 500, 1.2, t); dark(c, .25); o = 330 - 30 * math.sin(t); c.rect(-10, -10, 960 - o, 1090, (120, 140, 160), 10); c.rect(960 + o, -10, 1930, 1090, (120, 140, 160), 10); [c.ell(960 + d * (o + 60), 560, 18, 30, (240, 206, 110), 6) for d in (-1, 1)]; tpl(c, 330, 330, "БҰЛ КІМ?", 90, P_(s, t, WF(3, 10, "Сен")), WHITE)
go(WF(3, 10, "Сен") - .15, flat(b15), push(1.0, 1.14, 960, 500), 'zoom')

# ================================================================ 4. EVERYTHING IS POSSIBLE
def c1(c, t, s): rayz(c, t * 5, (250, 170, 50), (255, 192, 82)); aibek(c, 430, 1090, 1.05, t, face="cool", arms="point"); btn(c, 1500, 330, .7, 2, t=t, warm=1); tpl(c, 1180, 680, "СЕН ҚАЙ СӘТТІ", 92, P_(s, t, WF(4, 1, "қай")), WHITE); tpl(c, 1180, 800, "ҚАЙТАРАР ЕДІҢ?", 92, P_(s, t, WF(4, 1, "қайтарар")), WHITE)
go(SC[4]['start'], flat(c1), push(1.0, 1.06), 'whip')
def c2(c, t, s): scroll(c, bg_corr(), t * 700); aibek(c, 960, 1040, .95, t, face="scared", arms="up", walk=t * 15); [c.line([(x, 300 + k * 160), (x + 220, 300 + k * 160)], WHITE, 7) for k, x in enumerate((200, 90, 260, 140))]; clock(c, 1600, 240, .34, 9, t * 200)
go(WF(4, 1, "Айбектің") - .1, flat(c2), push(1.0, 1.06), 'cut')
def page_(c, t, ans="?", col=(40, 80, 170), mark=None, mk=1.0, who="Айбек"):
    c.img.paste((196, 146, 96), (0, 0, *c.img.size)); [c.line([(0, y), (1920, y + 40)], (176, 126, 80), 5) for y in range(40, 1100, 110)]; c.rect(330, 50, 1590, 1130, (254, 252, 244), 8); [c.line([(350, y), (1570, y)], (186, 206, 232), 3) for y in range(210, 1100, 90)]
    c.text(960, 130, f"Бақылау жұмысы. {who}", 56, (40, 80, 170), path=FX); c.text(860, 440, "7 × 8 =", 150, OUT, path=FX); c.text(1290, 440, ans, 150, col, path=FX)
    if mark and mk > .02: X = 960; c.text(X, 720, mark, 330 * mk, (226, 36, 46) if mark == "2" else (40, 160, 80), path=FB); c.d.ellipse([v * SS for v in (X - 190 * mk, 720 - 190 * mk, X + 190 * mk, 720 + 190 * mk)], outline=(226, 36, 46) if mark == "2" else (40, 160, 80), width=int(12 * SS))
def c3(c, t, s): page_(c, t, "?"); put(c, 'pen', 160, 580, 80, 550, pen0, 1390 + 6 * math.sin(t * 14), 480 + 9 * math.sin(t * 14), .5, -140); arm(c, 1850, 1200, 1530 + 6 * math.sin(t * 14), 650 + 9 * math.sin(t * 14), TEAL, "fist", .7)
go(WF(4, 1, "Келесі") - .1, flat(c3), push(1.0, 1.1, 1000, 460), 'zoom')
def c4(c, t, s): cl(c, 1.4, 1200, 440, 3); tea(c, 1330, 1240, 1.25, t, face="think", arms="point"); aibek(c, 620, 1260, 1.12, t, face="sad", look=(1, 0)); tpl(c, 960, 260, "2", 300, P_(s, t, LS(4, 2)), (226, 36, 46))
go(LS(4, 2) - .3, flat(c4), push(1.0, 1.06, 1000, 520), 'cut')
def c5(c, t, s): page_(c, t, "көп", (40, 80, 170), "2", P_(s, t, s.start + .5)); on(s, t, WF(4, 2, "«көп»")) and c.d.ellipse([v * SS for v in (1120, 330, 1460, 560)], outline=(226, 36, 46), width=int(12 * SS))
go(WF(4, 2, "Жеті") - .1, flat(c5), push(1.0, 1.12, 1060, 480))
go(PR[3] - .13, pressshot(3), push(1.0, 1.05), 'cut')
go(PR[3] + .38, rewind(LE(4, 2) - .4, WF(4, 1, "Келесі") + .3, SH, LS(4, 3) - .1 - PR[3] - .38), still(), 'flash')
def c6(c, t, s): cl(c, 1.4, 700, 440, 3); aibek(c, 700, 1230, 1.2, t, face="happy", arms="up"); tpl(c, 1380, 440, "56!", 260, P_(s, t, LS(4, 3)), (140, 255, 160))
go(LS(4, 3) - .1, flat(c6), push(1.0, 1.08, 900, 500), 'cut')
def c7(c, t, s): cl(c, 1.4, 1200, 440, 3); tea(c, 1300, 1240, 1.25, t, face="surprised" if t < 1.2 else "think", arms="up" if t < 1.1 else "down"); aibek(c, 600, 1260, 1.1, t, face="cool", look=(1, 0)); tpl(c, 960, 260, "5", 320, P_(s, t, LS(4, 4)), (90, 230, 120)); on(s, t, WF(4, 4, "ауырып")) and thermo(c, 330, 420, 1.0, "36.6°")
go(LS(4, 4) - .25, flat(c7), push(1.0, 1.08, 1060, 500))
K1 = WF(4, 5, "тепті")
def c8(c, t, s): B(c, stadium('school', 0)); goal_ = c.poly([(200, 700), (200, 420), (560, 420), (560, 700)], None, 0) if False else None; k = at(s, K1); u = clamp((t - k) / 1.0); x = 260 + 560 * clamp((t - .9) / max(.2, k - .9)); birds_(c, t); [f(c, xx, 760, .36, t, face="happy" if t < k else "surprised", arms="up", role='x') for f, xx in ((girl, 260), (boy2, 420), (kyz, 1700))]; friend(c, 1180, 850, .5, t, face="think", arms="up", role='x'); aibek(c, x, 980, .74, t, face="cool" if t < k + .2 else "surprised", walk=t * 14 if .9 < t < k else 1.6 if t < k + .3 else None, arms="down" if t < k + .3 else "up"); ball(c, 900 + 560 * u, 940 - 730 * math.sin(u * math.pi / 2) , 44 * (1 - .55 * u), t * 12 if u else 0); 0 < t - k < .3 and bang(c, 880, 930, 110)
go(WF(4, 5, "Үзілісте") - .15, flat(c8), push(1.0, 1.06), 'whip')
def dwin(c, t, broken=True, face="think", arms="hips", hair=True, z=1.0):
    """the director behind his office window"""
    c.img.paste((226, 196, 148), (0, 0, *c.img.size)); [c.line([(0, y), (1920, y)], (206, 176, 130), 5) for y in range(60, 1080, 120)]; c.amb = None; c.rect(420, 90, 1500, 900, (250, 248, 240), 10); c.rect(470, 140, 1450, 850, (96, 74, 66), 7); [c.rect(1130 + k * 44, 220 - (k % 3) * 14, 1168 + k * 44, 380, q, 4) for k, q in enumerate(((190, 60, 60), (60, 110, 180), (90, 160, 90), (230, 180, 70), (130, 90, 170)))]; c.rect(1110, 380, 1400, 398, (150, 100, 60), 5)
    def f(q):
        world.director(q, 960, 1420, 1.3, t, face=face, arms=arms, role='director', shadow=False)
        if hair: [q.line([(960 + a * 46, 390), (960 + a * 78 + 6 * math.sin(t * 9 + a), 260 + abs(a) * 26)], (70, 62, 60), 13) for a in (-2.4, -1.6, -.8, 0, .8, 1.6, 2.4)]
    thru(c, (470, 140, 1450, 850), f); c.rect(400, 850, 1520, 900, (250, 248, 240), 8)
    if broken: rng = random.Random(2); [c.poly([(470 + (980 if e else 0), 140 + k * 142), (470 + (980 if e else 0), 140 + (k + 1) * 142), (470 + (980 - rng.uniform(120, 260) if e else rng.uniform(120, 260)), 200 + k * 142)], (206, 234, 246), 5) for k in range(5) for e in (0, 1)]; [c.poly([(470 + k * 196, 140), (666 + k * 196, 140), (560 + k * 196, 140 + rng.uniform(70, 190))], (206, 234, 246), 5) for k in range(5)]
    else: [c.line([(x, 140), (x, 850)], (250, 248, 240), 22) for x in (690, 1230)]; [c.line([(x, 330), (x + 150, 180)], WHITE, 12) for x in (540, 1240)]
def c9(c, t, s):
    if t < .55: B(c, stadium('school', 0), 3.2, 1530, 190, 0); u = t / .4; ball(c, lerp(500, 960, min(1, u)), lerp(1200, 520, min(1, u)), 90, t * 14); u > .9 and (bang(c, 960, 520, 330, 1.2 - u * .3), shards(c, 960, 560, clamp((t - .36) * 4), 1.6))
    else: dwin(c, t, True, "surprised" if not on(s, t, LS(4, 6)) else "think", "up" if on(s, t, LS(4, 6)) else "down"); ball(c, 1240, 700, 80, .4)
go(LE(4, 5) - .5, flat(c9), shake(push(1.0, 1.08, 960, 460), 5), 'cut')
go(PR[4] - .13, pressshot(4), push(1.0, 1.05), 'cut')
go(PR[4] + .4, rewind(LE(4, 6) - .1, WF(4, 5, "Айбек") + .1, SH, LS(4, 7) + .15 - PR[4] - .4), still(), 'flash')
def c10(c, t, s): B(c, stadium('school', 0), 1.3, 900, 560, 2); aibek(c, 760, 1200, 1.15, t, face="cool", arms="shrug"); btn(c, 1330, 520, .6, 4, t=t, warm=1); tpl(c, 1330, 210, "ЖАУАП ЖОҚ!", 84, P_(s, t, WF(4, 7, "қажеті")), WHITE)
go(LS(4, 7) + .15, flat(c10), push(1.0, 1.08, 960, 500))
def c11(c, t, s): B(c, stadium('school', 960)); k = at(s, WF(4, 8, "тепті")); g = at(s, WF(4, 8, "Гол")) - .08; u = clamp((t - k) / max(.2, g - k)); friend(c, 960, 700, .42, t, face="scared" if u else "think", arms="up", role='x'); aibek(c, 560, 1010, .8, t, face="happy" if t > g else "cool", arms="up" if t > g else "down", walk=t * 14 if t < k else None); ball(c, 720 + 300 * u, 960 - 380 * u - 80 * math.sin(math.pi * u), 44 * (1 - .4 * u), t * 12); t > g and (tpl(c, 1420, 480, "ГОЛ!", 230, pop(t, g, .2)), confetti(c, t - g))
go(LS(4, 8) - .25, flat(c11), push(1.0, 1.08, 860, 560), 'whip')
def c12(c, t, s): dwin(c, t, False, "happy", "wave", False); k = WF(4, 8, "Директор"); label(c, 960, 190, "ТЕРЕЗЕ: БҮТІН", 60, bg=(40, 140, 90), sc=P_(s, t, WF(4, 8, "Терезе"))); label(c, 960, 300, "ДИРЕКТОР: БҮТІН", 60, bg=(40, 140, 90), sc=P_(s, t, k))
go(WF(4, 8, "Терезе") - .1, flat(c12), push(1.0, 1.05), 'cut')
def stall(c, x, y, s=1.0):
    c.rect(x - 230 * s, y - 330 * s, x + 230 * s, y, (120, 200, 230), 8 * s, r=16 * s); c.rect(x - 230 * s, y - 330 * s, x + 230 * s, y - 280 * s, WHITE, 7 * s, r=10 * s); c.text(x, y - 160 * s, "БАЛМҰЗДАҚ", 52 * s, WHITE, path=FB); [c.line([(x + d * 200 * s, y - 330 * s), (x + d * 200 * s, y - 900 * s)], (190, 196, 206), 12 * s) for d in (-1, 1)]; [c.poly([(x - 280 * s + k * 80 * s, y - 900 * s), (x - 200 * s + k * 80 * s, y - 900 * s), (x - 200 * s + k * 80 * s, y - 820 * s), (x - 280 * s + k * 80 * s, y - 820 * s)], (236, 80, 90) if k % 2 else WHITE, 6 * s) for k in range(7)]; icecream(c, x + 110 * s, y - 330 * s, .7 * s); icecream(c, x + 30 * s, y - 330 * s, .7 * s)
    [c.ell(x + d * 150 * s, y + 10 * s, 50 * s, 50 * s, (60, 62, 72), 8 * s) for d in (-1, 1)]
def c13(c, t, s):
    """one ice cream, four times: at every press one more sweet-toothed Aibek stays in the background"""
    T = s.start + t; pr = [PR[5], PR[6], PR[7]]; n = sum(T >= p for p in pr); st = ([s.start + .5] + [p + .25 for p in pr])[n]; en = ([WF(4, 9, "бітті", 0), WF(4, 9, "бітті", 1), PR[7] - .1, s.end + .4])[n]; B(c, park()); satushy(c, 1500, 880, .66, t, face="smile", role=None); stall(c, 1500, 960, .8)
    [ab(c, x, 800, .34, t + k, 'tatti', face="surprised") for k, x in enumerate((180, 330, 90)) if n > k]; e = clamp((T - st) / max(.2, en - st)); done = e >= 1; aibek(c, 860, 1080, .98, t, face="happy" if not done else "sad", arms="down")
    done or put(c, 'icebig', 220, 300, 110, 220, lambda q, a, b: icecream(q, a, b, 1.2), 1010, 700, 1.0 * (1 - .75 * e) + .1); [c.ell(860 + a, 420 + b, 12, 10, (255, 246, 240), 3) for a, b in ((-46, 32), (44, 28), (-20, 58))] if e > .5 else None
    btn(c, 300, 330, .62, 4 + n, 1 if any(0 < T - p < .16 for p in pr) else 0, t=t, warm=1); [(click(c, 300, 330, T - p, .5), flash(c, .55 - (T - p) * 2.4) if T >= p else None, vhs(c, t, 1, True) if 0 <= T - p < .26 else None) for p in pr]
go(LS(4, 9) - .3, flat(c13), push(1.0, 1.05, 860, 560), 'zoom')
def c14(c, t, s): rayz(c, t * 7, (240, 110, 140), (250, 134, 160)); aibek(c, 960, 1170, .98, t, face="happy", arms="up"); [icecream(c, x, 620 + 16 * math.sin(t * 4 + k), 1.5 * P_(s, t, LS(4, 10) + .3 + k * .16) + .01) for k, x in enumerate((230, 480, 1440, 1690))]; on(s, t, WF(4, 10, "Ақшаны")) and label(c, 960, 140, "АҚША: 1 РЕТ!", 90, bg=(40, 140, 90), sc=P_(s, t, WF(4, 10, "Ақшаны"))); on(s, t, WF(4, 10, "Ақшаны")) or label(c, 960, 140, "ЖЕДІМ: 4 РЕТ!", 90, bg=(226, 60, 66), sc=P_(s, t, WF(4, 10, "төрт")))
go(LS(4, 10) - .25, flat(c14), push(1.0, 1.08), 'flash')
def c15(c, t, s): B(c, classroom(), 2.0, 960, 270, 0); c.text(960, 330, "1 × 4 = 1", 210, (240, 246, 236), path=FX); aibek(c, 330, 1240, 1.1, t, face="cool", arms="point"); tea(c, 1600, 1250, 1.05, t, face="surprised")
go(LS(4, 11) - .2, flat(c15), push(1.0, 1.06), 'cut')
def crown_(c, x, y, s): c.poly([(x - 100 * s, y), (x - 116 * s, y - 100 * s), (x - 52 * s, y - 50 * s), (x, y - 126 * s), (x + 52 * s, y - 50 * s), (x + 116 * s, y - 100 * s), (x + 100 * s, y)], (255, 206, 60), 8 * s); [c.ell(x + d * 110 * s, y - 104 * s, 14 * s, 14 * s, RD, 5 * s) for d in (-1, 1)]; c.ell(x, y - 130 * s, 16 * s, 16 * s, (90, 160, 240), 5 * s)
def c16(c, t, s): rayz(c, t * 4, (90, 60, 170), (110, 78, 192)); btn(c, 380, 430, .85, 7, t=t, warm=1); aibek(c, 1160, 1150, 1.15, t, face="cool", arms="hips"); k = P_(s, t, WF(4, 11, "данышпан")); k > .02 and (crown_(c, 1160, 205 - 200 * (1 - min(1, k)), 1.05 * k), tpl(c, 1160, 820, "ДАНЫШПАН", 100, k)); q = WF(4, 11, "Тағы"); on(s, t, q) and (label(c, 1620, 330, f"01:{59 - int((t - at(s, q)) * 12) % 60:02d}", 100, bg=(200, 40, 50), sc=P_(s, t, q)))
go(WF(4, 11, "Есептегіш") - .1, flat(c16), push(1.0, 1.08), 'whip')

# ================================================================ 5. ERLAN'S HAIR
def far_silent(c, t, x=610, y=790, s=.33): ab(c, x, y, s, t, 'unsiz', pose='sit', look=(1, 0))
def d1(c, t, s): yd(c); birds_(c, t); far_silent(c, t); k = 1 - clamp((t - at(s, WF(5, 1, "Шашымды")) + .15) / .3); aibek(c, 860, 1070, .92, t, face="smile", look=(1, 0)); erl(c, 1330, 1070, .92, t, face="happy", capk=k, arms="up" if .02 < k < 1 else "down"); k <= .02 and [star_x(c, 1330 + a * 200, 420 + b * 70, 26 * abs(math.sin(t * 4 + a)), (255, 236, 120), 4, 3) for a, b in ((-1, 0), (1, 1), (.8, -1))]
go(SC[5]['start'], flat(d1), push(1.0, 1.07, 1060, 580), 'whip')
def mower(c, x, y, s, t): c.line([(x + 60 * s, y - 60 * s), (x + 260 * s, y - 330 * s)], OUT, 26 * s); c.line([(x + 60 * s, y - 60 * s), (x + 260 * s, y - 330 * s)], (190, 196, 206), 14 * s); c.rect(x - 160 * s, y - 130 * s, x + 120 * s, y - 30 * s, (226, 60, 50), 8 * s, r=20 * s); c.rect(x - 70 * s, y - 190 * s, x + 40 * s, y - 124 * s, (70, 74, 86), 7 * s, r=12 * s); [c.ell(x + d * s, y - 30 * s, 44 * s, 44 * s, (50, 52, 60), 8 * s) for d in (-120, 90)]; [c.line([(x - 180 * s - 30 * (j % 3), y - 40 * s - j * 14), (x - 240 * s - 50 * ((t * 5 + j) % 1), y - 90 * s - j * 26)], (90, 190, 90), 9 * s) for j in range(6)]
def d2(c, t, s): yd(c, 1.4, 700, 560, 4); aibek(c, 700, 1240, 1.22, t, face="happy", arms="shrug"); k = P_(s, t, WF(5, 2, "газон")); k > .02 and (c.ell(1400, 430, 380 * k, 260 * k, WHITE, 8), [c.ell(1060 - j * 60, 640 + j * 46, 40 - j * 11, 32 - j * 9, WHITE, 6) for j in range(3)], mower(c, 1380, 590, .95 * k, t))
go(LS(5, 2) - .25, flat(d2), push(1.0, 1.08, 980, 520))
def d3(c, t, s): yd(c, 1.5, 1100, 500, 5); q = at(s, WF(5, 3, "Ерлан")); erl(c, 960, 1290, 1.35, t, face="smile" if t < q else "sad", capk=0, role='x'); t > q and heart(c, 1390, 400, 80 * pop(t, q, .2), crack=1.0); t < q and tpl(c, 480, 330, "ХА...", 100, 1, (255, 220, 220))
go(LS(5, 3) - .3, flat(d3), push(1.0, 1.14, 960, 480))
def d4(c, t, s): yd(c); far_silent(c, t); q = at(s, WF(5, 3, "үндемей")); k = clamp((t - .3) / .4); u = max(0, t - q); aibek(c, 620, 1070, .95, t, face="surprised", look=(1, 0)); erl(c, 1160 + 260 * u, 1040 - 40 * u, .9 - .06 * u, t, face="sad", capk=k, walk=t * 6 if u else None, look=(1, 0), role='x'); dark(c, .2)
go(WF(5, 3, "Ол") - .1, flat(d4), push(1.0, 1.06, 1000, 560))
def d5(c, t, s):
    c.img.paste((40, 90, 150), (0, 0, *c.img.size)); w = int(960 * SS); rayz(c, t * 3, (40, 90, 150), (52, 106, 168)); c.rect(960, 0, 1920, 1080, (150, 26, 42), 0); c.line([(960, 0), (960, 1080)], WHITE, 14); aibek(c, 330, 1080, .85, t, face="sad", arms="shrug"); erl(c, 660, 1080, .85, t, face="sad", role='x'); tpl(c, 480, 150, "КЕШІРІМ", 100, P_(s, t, LS(5, 4)), WHITE); label(c, 480, 290, "30 СЕКУНД", 62, sc=P_(s, t, WF(5, 4, "жарты"))); k = P_(s, t, WF(5, 4, "Түймені")); k > .02 and (btn(c, 1440, 560, .95 * k, 7, t=t, warm=1), tpl(c, 1440, 150, "ТҮЙМЕ", 100, k, WHITE), label(c, 1440, 290, "1 СЕКУНД", 62, sc=P_(s, t, WF(5, 4, "секунд")))); on(s, t, WF(5, 4, "Айбек")) and tick(c, 1720, 230, 90, P_(s, t, WF(5, 4, "секундты")))
go(LS(5, 4) - .25, flat(d5), push(1.0, 1.05), 'zoom')
go(PR[8] - .13, pressshot(8), push(1.0, 1.05), 'cut')
go(PR[8] + .4, rewind(LE(5, 3), LS(5, 1), SH, LS(5, 5) - .15 - PR[8] - .4), still(), 'flash')
go(LS(5, 5) - .15, flat(lambda c, t, s: (d1(c, t, s), flash(c, .5 - t * 1.5))), push(1.0, 1.07, 1160, 580), 'cut')
def d6(c, t, s): yd(c, 1.4, 700, 560, 4); aibek(c, 760, 1240, 1.22, t, face="happy", arms="up"); thumb(c, 1400, 760, 1.5 * P_(s, t, LS(5, 6) + .1) + .01); tpl(c, 1400, 230, "КЕРЕМЕТ!", 110, P_(s, t, LS(5, 6)))
go(LS(5, 6) - .25, flat(d6), push(1.0, 1.08, 960, 520))
def d7(c, t, s): yd(c, 1.3, 1000, 520, 3); erl(c, 1130, 1200, 1.12, t, face="happy", capk=0, arms="shrug" if t < 1.2 else "point"); aibek(c, 640, 1200, 1.12, t, face="smile" if not on(s, t, WF(5, 7, "нағыз")) else "sad", look=(1, 0)); on(s, t, WF(5, 7, "нағыз")) and heart(c, 890, 330, 90 * P_(s, t, WF(5, 7, "нағыз")))
go(LS(5, 7) - .25, flat(d7), push(1.0, 1.08, 960, 500))
def d8(c, t, s): yd(c, m='eve'); far_silent(c, t); erl(c, 1300 + 130 * t, 1010, .8, t, face="happy", arms="wave", walk=t * 7, role='x'); aibek(c, 930, 1070, .95, t, face="think", arms="think")
go(LS(5, 8) - .3, flat(d8), push(1.0, 1.06, 860, 560), 'fade')
def d9(c, t, s): yd(c, 1.5, 700, 520, 4, 'eve'); aibek(c, 960, 1290, 1.35, t, face="sad", arms="hips", look=(0, .8)); [c.d.arc([v * SS for v in (960 - r, 880 - r * .6, 960 + r, 880 + r * .6)], 20 + t * 60 + r, 300 + t * 60 + r, fill=(255, 226, 120), width=int(9 * SS)) for r in (60, 100, 140)]; ask(c, 1330, 380, P_(s, t, WF(5, 8, "неге")) * 1.2, t)
go(WF(5, 8, "Ал") - .1, flat(d9), push(1.0, 1.12, 960, 560))
def d10(c, t, s): yd(c, m='eve'); c.amb = amb('eve'); ab(c, 1330, 850, .6, t, 'ashu', arms='down', look=(-1, 0)); c.poly([(1370, 990), (1390, 100), (1640, 100), (1660, 990)], mul((120, 80, 52), c.amb), 9); aibek(c, 560, 1090, .95, t, face="cool" if t > 1 else "think", arms="phone"); btn(c, 560, 640, .24, None); btn(c, 330, 330, .6, 8, t=t, warm=1); [c.line([(1440 + k * 60, 200), (1430 + k * 60, 900)], mul((90, 58, 40), c.amb), 6) for k in range(3)]
go(WF(5, 8, "Есептегіште") - .15, flat(d10), push(1.0, 1.12, 900, 560), 'cut')

# ================================================================ 6. HIS OWN VOICE
def shoes(c, x, y, s=1.0): c.poly(spline([(x - 60 * s, y - 70 * s), (x - 10 * s, y - 74 * s), (x + 20 * s, y - 40 * s), (x + 84 * s, y - 26 * s), (x + 90 * s, y), (x - 62 * s, y)], 6), (250, 250, 250), 7 * s); c.line([(x - 60 * s, y - 14 * s), (x + 88 * s, y - 14 * s)], (190, 196, 206), 7 * s); [c.line([(x + a * s, y - 62 * s + a * .4 * s), (x + (a + 18) * s, y - 48 * s + a * .4 * s)], (150, 156, 170), 5 * s) for a in (2, 16)]
def e0(c, t, s):
    B(c, hall_('eve'), 1.6, 1240, 720, 0, amb('eve')); c.amb = (255, 240, 220); n = 8; [(shoes(c, 230 + k * 195, 880, .85), shoes(c, 296 + k * 195, 900, .85)) for k in range(n)]; aibek(c, 300 + 260 * t, 1040, 1.0, t, face="smile", walk=t * 6, arms="down") if False else None; ask(c, 960, 420, pop(t, .5, .25) * 1.3, t); label(c, 960, 640, "8 ЖҰП?", 80, bg=(226, 60, 66), sc=pop(t, .7, .2))
go(LE(5, 8) + .25, flat(e0), push(1.0, 1.08, 760, 640), 'dip')
def e1(c, t, s): kt(c, 'eve', 1.0); c.amb = (240, 226, 226); tablew(c, 640, 1500, 860); mama(c, 1250, 1060, 1.0, t, face="surprised" if t < 1 else "smile", arms="down"); aibek(c, 620, 1070, .98, t, face="surprised" if on(s, t, LS(6, 1) + 1) else "smile", look=(1, 0))
go(LS(6, 1) - .15, flat(e1), push(1.0, 1.07, 940, 560), 'cut')
def e2(c, t, s): kt(c, 'eve', 1.5, 700, 440, 4); c.amb = (240, 226, 226); aibek(c, 960, 1290, 1.35, t, face="surprised", arms="shrug"); ask(c, 1420, 330, 1.2, t)
go(LS(6, 2) - .2, flat(e2), push(1.0, 1.1, 960, 480))
def bowl(c, x, y, s): c.poly(spline([(x - 130 * s, y - 80 * s), (x + 130 * s, y - 80 * s), (x + 70 * s, y), (x - 70 * s, y)], 6), (250, 248, 240), 7 * s); c.ell(x, y - 80 * s, 130 * s, 28 * s, (226, 206, 170), 7 * s)
def e3(c, t, s): kt(c, 'eve', 1.4, 1100, 460, 3); c.amb = (240, 226, 226); mama(c, 1200, 1250, 1.25, t, face="think" if t < 1.6 else "smile", arms="hips"); [bowl(c, 480, 800 - k * 64, 1.0 * P_(s, t, LS(6, 3) + .1 + k * .2) + .01) for k in range(3)]; icecream(c, 480, 470, 1.4 * P_(s, t, WF(6, 3, "балмұздақ")) + .01)
go(LS(6, 3) - .2, flat(e3), push(1.0, 1.06, 960, 500))
def hal(c, z=1.0, cx=960, cy=540, ajar=False): B(c, hall_('eve', ajar), z, cx, cy, 0, amb('eve')); c.amb = (236, 222, 230)
def e4(c, t, s): hal(c); q = at(s, WF(6, 4, "Сол")); aibek(c, 420, 1040, .95, t, face="happy" if t < q else "surprised", arms="shrug" if t < q else "down", look=(1, 0) if t > q else (0, 0)); t > q and (waves(c, 960, 480, (t * .9) % 1, (255, 220, 120), 3, 330), lights(c, [(960, 776, 260, (255, 214, 120), .8)])); [shoes(c, 1330 + k * 62, 812 + (k % 2) * 14, .34) for k in range(8)]
go(LS(6, 4) - .25, flat(e4), push(1.0, 1.08, 860, 540))
def e5(c, t, s): hal(c, 1.7, 960, 470); aibek(c, 420, 1300, 1.3, t, face="scared", look=(1, 0), arms="down"); tpl(c, 1120, 210, "ӨЗ ДАУЫСЫ?!", 100, P_(s, t, WF(6, 4, "өз"))); lights(c, [(960, 880, 420, (255, 214, 120), .6)])
go(WF(6, 4, "Айбектің") - .1, flat(e5), push(1.0, 1.12, 900, 520), 'zoom')
def e6(c, t, s): hal(c, 1.5, 960, 480); j = 6 * math.sin(t * 40) * (t < 1.4); c.rect(700 + j, 60, 1220 + j, 860, (100, 70, 90), 9) if False else None; lights(c, [(960, 846, 420, (255, 214, 120), .8)]); says(c, 960, 380, .5, 'ekilik'); [c.line([(690 + d * 0 + (540 if d else 0), 300 + k * 160), (640 + (640 if d else 0), 270 + k * 160)], (255, 226, 80), 12) for d in (0, 1) for k in range(3)] if t < 1.4 else None
go(LS(6, 5) - .2, flat(e6), shake(push(1.0, 1.08, 960, 480), 7), 'cut')
def e7(c, t, s): hal(c); q = at(s, WF(6, 6, "Тұтқаны")); x = 420 + 330 * clamp(t / max(.5, q)); aibek(c, x, 1050, .95, t, face="scared", walk=t * 4 if t < q else None, look=(1, 0)); lights(c, [(960, 776, 300, (255, 214, 120), .7)])
go(LS(6, 6) - .3, flat(e7), push(1.0, 1.12, 880, 560))
def e8(c, t, s): c.img.paste((112, 74, 84), (0, 0, *c.img.size)); c.amb = None; [c.rect(x, 60, x + 640, 1100, (128, 86, 92), 12, r=10) for x in (120, 860)]; c.ell(1280, 560, 74, 74, (236, 200, 110), 10); c.ell(1262, 540, 22, 18, (255, 240, 190)); arm(c, 1950, 1150, 1330, 610 + 3 * math.sin(t * 30), TEAL, "fist", 1.0)
go(WF(6, 6, "Тұтқаны") - .1, flat(e8), push(1.0, 1.1, 1200, 560))
def e9(c, t, s):
    c.img.paste((60, 40, 56), (0, 0, *c.img.size)); c.amb = None; lights(c, [(960, 1000, 900, (255, 200, 100), .7)]); c.rect(300, -20, 1620, 880, (96, 62, 72), 12); c.rect(280, 880, 1640, 930, (255, 220, 130), 0); [c.rect(420 + k * 150 + 30 * math.sin(t * 2 + k), 884, 490 + k * 150 + 30 * math.sin(t * 2 + k), 926, (70, 44, 40), 0) for k in range(8)]
    for k, (x, y, tx) in enumerate(((520, 240, "Шш-ш!"), (1020, 180, "Келе жатыр!"), (1380, 420, "Жылжы!"), (700, 520, "Кім есікте?"), (1150, 660, "Өзі ғой!"))): label(c, x, y, tx, 58, fill=OUT, bg=WHITE, sc=P_(s, t, s.start + .1 + k * .35))
go(WF(6, 6, "Есіктің") - .1, flat(e9), push(1.0, 1.08, 960, 520), 'zoom')
