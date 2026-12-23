"""«Егер бүкіл әлем сені ұмытса ше?» — all scenes (16:9), driven by the word timings of the voice."""
from story import *   # noqa
from story import _cv
import world

def P_(s, t, T, d=0.25): return pop(t, at(s, T), d)      # pop-in at an absolute moment
def on(s, t, T): return t >= at(s, T)
def sg(s, t, T, d=0.5): return seg(t, at(s, T), at(s, T) + d)
def sa(T0, T1, fn, cam=None, trans='cut', tdur=0.35): SH.append(Shot(T0, T1, fn, cam=cam, trans=trans, tdur=tdur))
def mid(sc, i): return bounds(sc, i)
SHIFTED = lambda o: (lambda f: f)
CLASS = lambda c, t, x0, y, s, face="smile", walk=None, n=4: [f_(c, x0 + k * 190, y + (k % 2) * 14, s, t + k, face=face, **(dict(walk=walk + k) if walk is not None else {}))
         for k, f_ in enumerate((boy2, lambda *a, **k_: girl(*a, role="cls", **k_), dauren, lambda *a, **k_: erlan(*a, **k_))[:n])]

# ================================================================ 0. HOOK
def s01(c, t, s):
    rays(c, t, (40, 30, 80), (55, 42, 105))
    crowd(c, 60, 640, 1060, 3, 0.62, t, 3, face="think"); crowd(c, 1280, 1860, 1060, 3, 0.62, t, 6, face="think")
    for k, x in enumerate((210, 500, 1430, 1710)): big_text(c, x, 330 + (k % 2) * 60, "?", 150, P_(s, t, WF(0, 1, "әлем") + k * 0.12), fill=WHITE)
    aibek(c, 960, 1050, 1.0, t, face="scared", arms="shrug")
sh(0, 1, s01, cam=push(1.0, 1.12, 960, 480))
def s02(c, t, s):
    if not on(s, t, WF(0, 2, "Мұғалімің") - 0.1):
        use(c, bg_corr()); aibek(c, 720, 1040, 0.95, t, face="sad", arms="shrug"); dauren(c, 1240, 1040, 0.95, t, face="think", arms="think"); big_text(c, 1420, 200, "?", 150, P_(s, t, WF(0, 2, "танымайды")), fill=WHITE)
    elif not on(s, t, WF(0, 2, "Тіпті") - 0.1):
        use(c, bg_classroom()); aibek(c, 700, 1040, 0.92, t, face="sad", arms="up"); saule(c, 1250, 1040, 0.98, t, face="think", arms="shrug"); big_text(c, 1440, 230, "?", 150, P_(s, t, WF(0, 2, "танымайды", 1)), fill=WHITE)
    else:
        use(c, bg_stair()); c.rect(205, 190, 520, 800, (255, 235, 180), 7)
        mama(c, 380, 1010, 0.92, t, face="think", arms="hips"); aibek(c, 1010, 1030, 0.92, t, face="scared", arms="down")
        thought(c, 700, 110, "Балам, сен кімсің?", 46, sc=P_(s, t, WF(0, 2, "«Балам")), tail=(-1, 1))
_a, _b = bounds(0, 2); _m1, _m2 = WF(0, 2, "Мұғалімің") - 0.1, WF(0, 2, "Тіпті") - 0.1
def part(fn, T0): return lambda c, t, s: fn(c, t + (s.start - T0), Shot(T0, s.end, None))
sa(_a, _m1, s02, push(1.0, 1.08)); sa(_m1, _m2, s02, push(1.0, 1.08), 'whip', 0.25); sa(_m2, _b, s02, push(1.0, 1.1, 700, 520), 'whip', 0.25)
def win_shot(face="sad", mum="smile", x=400, dogon=False, cry=False, **kw):
    def f(c, t, s):
        outwin(c, t, lambda q: family_in(q, t, mum=mum, **kw)); aibek(c, x, 1050, 0.92, t, face=face, look=(1, 0))
        if dogon: dog(c, x - 230, 1050, 0.85, t, sit=True, happy=False)
    return f
sh(0, 3, win_shot(mum="happy", dogon=True), cam=push(1.0, 1.1, 1000, 540), trans='dip')
def s04(c, t, s):
    use(c, bg_yard(True, 3)); dim(c, (5, 5, 25), 0.5)
    r = 300; c.ell(960, 440, r, r, (245, 245, 250), 14)
    for k in range(12): a = k * math.pi / 6; c.line([(960 + math.cos(a) * r * 0.82, 470 + math.sin(a) * r * 0.82), (960 + math.cos(a) * r * 0.93, 470 + math.sin(a) * r * 0.93)], OUT, 12)
    m = 58 + clamp(t / s.dur) * 0.8; am = m / 60 * 2 * math.pi - math.pi / 2; ah = (11 + m / 60) / 12 * 2 * math.pi - math.pi / 2; q = int(t) / 60 * 2 * math.pi - math.pi / 2
    c.line([(960, 470), (960 + math.cos(ah) * 160, 470 + math.sin(ah) * 160)], OUT, 22); c.line([(960, 470), (960 + math.cos(am) * 235, 470 + math.sin(am) * 235)], OUT, 14)
    c.line([(960, 470), (960 + math.cos(q) * 250, 470 + math.sin(q) * 250)], RED, 6); c.ell(960, 470, 16, 16, RED, 4)
    big_text(c, 960, 790, "МӘҢГІ", 100, P_(s, t, WF(0, 4, "ешқашан")), fill=(255, 80, 80))
sh(0, 4, s04, cam=push(1.0, 1.15, 960, 480), trans='fade')
def s05(c, t, s):
    outwin(c, t, lambda q: family_in(q, t, mum="happy")); aibek(c, 420, 1210, 1.2, t, face="cry", look=(1, 0))
sh(0, 5, s05, cam=push(1.05, 1.15, 640, 480))
def s06(c, t, s):
    if not on(s, t, WF(0, 6, "Бұған") - 0.1): s05(c, t + 1, s); return
    rays(c, -t * 3, (30, 60, 110), (40, 80, 140)); u = at(s, WF(0, 6, "Бұған")); k = t - u
    r = 210; c.ell(960, 400, r, r, WHITE, 14)
    for j, (L, w, sp) in enumerate(((165, 12, 9.0), (110, 18, 0.9))): a = -math.pi / 2 - k * sp; c.line([(960, 400), (960 + math.cos(a) * L, 400 + math.sin(a) * L)], OUT, w)
    c.poly([(660, 400), (720, 340), (720, 460)], GOLD, 6); c.poly([(600, 400), (660, 340), (660, 460)], GOLD, 6)
    big_text(c, 960, 760, "КЕШЕ ТАҢЕРТЕҢ", 110, P_(s, t, WF(0, 6, "Кешегі")))
_a, _b = bounds(0, 6); _m = WF(0, 6, "Бұған") - 0.1
sa(_a, _m, s06, push(1.15, 1.18, 640, 480)); sa(_m, _b, s06, push(1.0, 1.15), 'flash', 0.4)

# ================================================================ 1. THE WISH
def yard_walk(c, t, fa="cool", fc="smile", walk=True, x=0, arms="down"):
    use(c, bg_yard()); clouds(c, t, 110, 2, x1=600)
    w = t * 7 if walk else None
    CLASS(c, t, 130 + x, 990, 0.62, face=fc, walk=w)
    aibek(c, 1010 + x, 1030, 0.72, t, face=fa, arms=arms, **(dict(walk=w) if walk else {}))
def s11(c, t, s):
    yard_walk(c, t, x=lerp(-160, 60, clamp(t / s.dur)))
    if on(s, t, WF(1, 1, "балконынан")): yard_mum(c, t, arms="down"); star_x(c, BALX - 116, 30, 26 * P_(s, t, WF(1, 1, "балконынан")), RED, 6, 3)
_a, _b = bounds(1, 1); _m = WF(1, 1, "Кенет") - 0.1
def s11b(c, t, s):
    use(c, bg_yard()); yard_mum(c, t, arms="down"); aibek(c, 420, 1030, 0.72, t, face="surprised", look=(1, -1))
sa(_a, _m, s11, push(1.0, 1.1, 860, 600), 'dip', 0.5); sa(_m, _b, s11b, push(1.1, 1.75, 900, 480, 1130, 200))
def s12(c, t, s):
    balcony_shout(c, t, s); big_text(c, 960, 170, "АЙБЕКЖАН!", 130, P_(s, t, LS(1, 2)), fill=GOLD) if not on(s, t, WF(1, 2, "КОТЛЕТІҢДІ")) else big_text(c, 960, 170, "КОТЛЕТІҢДІ ҰМЫТТЫҢ!", 100, P_(s, t, WF(1, 2, "КОТЛЕТІҢДІ")), fill=GOLD)
_s12 = s12
def s12(c, t, s): _s12(c, t, s); world.BUBBLES.clear()
sh(1, 2, s12, cam=shake(push(1.04, 1.1, 960, 500), 5))
def s13(c, t, s):
    use(c, bg_yard()); yard_mum(c, t); T3 = WF(1, 3, "Ерлан")
    if not on(s, t, T3 - 0.1):
        crowd(c, 80, 1840, 1000, 6, 0.55, t, 5, face="surprised"); aibek(c, 960, 1050, 0.72, t, face="scared")
        k = on(s, t, WF(1, 3, "Көгершіндер", 0))
        for j in range(4): pigeon(c, 420 + j * 330 + (60 if j > 1 else 0), 1000 + (j % 2) * 20, 1.15, t, flip=(j > 1) != k)
        if k: [big_text(c, 420 + j * 330 + (60 if j > 1 else 0), 900, "!", 80, P_(s, t, WF(1, 3, "Көгершіндер") + 0.3 + j * 0.08), fill=WHITE) for j in range(4)]
    else:
        aibek(c, 1240, 1040, 0.85, t, face="pain"); dy = abs(math.sin(t * 14)) * 14
        erlan(c, 620, 1060 - dy, 0.95, t, face="happy", pose="sit", arms="up"); big_text(c, 350, 420, "ХА-ХА!", 90, P_(s, t, T3 + 0.4), fill=WHITE)
_a, _b = bounds(1, 3); _m = WF(1, 3, "Ерлан") - 0.1
sa(_a, _m, s13, push(1.0, 1.08, 960, 620)); sa(_m, _b, s13, push(1.05, 1.15, 860, 620), 'whip', 0.25)
def s14(c, t, s):
    use(c, bg_yard()); dy = abs(math.sin(t * 14)) * 10; CLASS(c, t, 1200, 1000, 0.6, face="happy", n=3); aibek(c, 420, 1040, 0.85, t, face="pain", arms="hips"); erlan(c, 860, 1050 - dy, 1.0, t, face="happy", arms="point")
sh(1, 4, s14, cam=push(1.1, 1.2, 860, 560))
def s15(c, t, s):
    if not on(s, t, WF(1, 5, "Кешке") - 0.1):
        use(c, bg_classroom()); n = [x for x in ("Котлет", "Котлет!", "КОТЛЕТ")]
        CLASS(c, t, 1090, 1040, 0.7, face="happy"); aibek(c, 560, 1050, 0.9, t, face="angry", arms="hips")
        label(c, 560, 240, "АЙБЕК", 60, bg=(9, 142, 149)); u = WF(1, 5, "Котлет")
        if on(s, t, WF(1, 5, "емес")): cross(c, 560, 240, 60, P_(s, t, WF(1, 5, "емес")))
        if on(s, t, u): label(c, 1080, 240, "КОТЛЕТ", 74, bg=(150, 88, 45), sc=P_(s, t, u)); cutlet(c, 1340, 240, 1.1)
    else:
        use(c, bg_home()); dim(c, (70, 40, 90), 0.18); aibek(c, lerp(-100, 560, clamp((t - at(s, WF(1, 5, "Кешке") - 0.1)) / 1.6)), 1040, 0.92, t, face="angry", walk=t * 8); mama(c, 1300, 1040, 0.95, t, face="smile")
_a, _b = bounds(1, 5); _m = WF(1, 5, "Кешке") - 0.1
sa(_a, _m, s15, push(1.0, 1.08)); sa(_m, _b, s15, push(1.0, 1.06), 'dip', 0.4)
def evening(c): use(c, bg_home(True)); dim(c, (70, 40, 90), 0.18)
def s16(c, t, s):
    evening(c); mama(c, 1360, 1040, 0.95, t, face="sad" if on(s, t, WF(1, 6, "Бәрі")) else "smile"); aibek(c, 640, 1050, 1.0, t, face="angry", arms="up" if on(s, t, WF(1, 6, "ұмытып")) else "shrug")
    if on(s, t, WF(1, 6, "ұмытып")): star_x(c, 960, 200, 60 * P_(s, t, WF(1, 6, "ұмытып")) * (1 + 0.1 * math.sin(t * 9)), (255, 245, 160), 5, 5)
sh(1, 6, s16, cam=push(1.05, 1.18, 800, 520))
def s17(c, t, s):
    evening(c); m = WF(1, 7, "алдыңа"); q = WF(1, 7, "Бөлмеңе")
    if not on(s, t, q - 0.1):
        mama(c, 1240, 1000, 0.9, t, face="sad", arms="phone" if not on(s, t, m) else "point" if False else "down"); aibek(c, 560, 1100, 0.9, t, face="angry", pose="sit"); table(c, 420, 1560, 800, h=200)
        x = lerp(1180, 720, sg(s, t, m, 0.8)); tcup(c, x, 782, 1.25, (255, 205, 70), True, 1, t); teapot(c, 1440, 740, 1.2)
        if on(s, t, WF(1, 7, "Сен")): cross(c, 720, 640, 44, P_(s, t, WF(1, 7, "ішпейсің")))
    else:
        use(c, bg_bedroom(True)); k = sg(s, t, WF(1, 7, "жабасың"), 0.35)
        if k < 1: c.rect(1540, 300, 1800, 770, (255, 235, 180), 7); c.poly([(1540, 300), (lerp(1420, 1800, k), 300 + 40 * (1 - k)), (lerp(1420, 1800, k), 770 + 40 * (1 - k)), (1540, 770)], (150, 100, 65), 7)
        aibek(c, 1000, 1030, 0.92, t, face="angry", arms="hips"); star_x(c, 1540, 300, 70 * P_(s, t, WF(1, 7, "жабасың") + 0.3), WHITE, 8, 4) if t < at(s, WF(1, 7, "жабасың") + 0.9) else None
_a, _b = bounds(1, 7); _m = WF(1, 7, "Бөлмеңе") - 0.1
sa(_a, _m, s17, push(1.0, 1.12, 900, 640)); sa(_m, _b, s17, push(1.0, 1.05), 'cut')
def bedside(c, t, face, pillow=0.0):
    """Aibek lying in bed (seen from above), a wall and the lit kitchen on the right."""
    use(c, bg_bed_top()); aibek(c, 960, 1130, 1.08, t, face=face, shadow=False); blanket(c, 600)
    if pillow > 0:
        y = lerp(-300, 215, pillow); c.rect(730, y - 90, 1190, y + 130, WHITE, 7, r=60); c.line([(790, y - 10), (850, y + 40)], (205, 210, 225), 7); c.line([(1130, y - 10), (1070, y + 40)], (205, 210, 225), 7)
        for sx in (-1, 1): c.limb((960 + sx * 330, 640), (960 + sx * 215, y + 60), 1.1, 24); c.ell(960 + sx * 215, y + 60, 26, 26, SKIN, 7)
    dim(c, (25, 30, 85), 0.42)
def s18(c, t, s):
    if on(s, t, WF(1, 8, "Анаң") - 0.1) and not on(s, t, WF(1, 8, "Сен") - 0.1):
        evening(c); mama(c, 960, 1040, 0.98, t, face="sleep", arms="phone"); c.rect(560, 800, 1360, 850, (205, 210, 220), 6, r=8); c.rect(580, 850, 1340, 1080, (230, 232, 238), 6)
        c.ell(960, 700, 70, 26, WHITE, 5); [c.ell(760 + k * 60 + math.sin(t * 3 + k) * 8, 790 - (k % 3) * 10, 16, 16, (235, 248, 255), 3) for k in range(8)]; tunes(c, t, 1240, 560)
    else: bedside(c, t, "sad" if not on(s, t, WF(1, 8, "Сен")) else "sleep"); tunes(c, t, 1480, 760)
_a, _b = bounds(1, 8); _m1, _m2 = WF(1, 8, "Анаң") - 0.1, WF(1, 8, "Сен") - 0.1
sa(_a, _m1, s18, push(1.0, 1.06), 'fade'); sa(_m1, _m2, s18, push(1.0, 1.08, 1000, 520)); sa(_m2, LE(1, 8) + 0.1, s18, push(1.05, 1.12))
def s18m(c, t, s): evening(c); mama(c, 960, 1100, 1.1, t, face="sleep"); tunes(c, t, 1300, 640, 6, 420); tunes(c, t + 2, 600, 640, 5, 380)
sa(LE(1, 8) + 0.1, LS(1, 9) - 0.15, s18m, push(1.0, 1.14, 960, 480), 'fade')
def s19(c, t, s):
    k = sg(s, t, WF(1, 9, "жастықпен") - 0.2, 0.35)
    if not on(s, t, WF(1, 9, "Ал") - 0.1): bedside(c, t, "angry", k); return
    vgrad(c, 0, 1080, (10, 12, 40), (30, 30, 80)); rng = random.Random(1)
    for _ in range(90): c.ell(rng.uniform(0, 1920), rng.uniform(0, 1080), 3, 3, WHITE)
    shooting_star(c, t, 1500, 60, 700, 520, sg(s, t, WF(1, 9, "Ал"), 1.3)); big_text(c, 960, 760, "ТІЛЕК ЕСТІЛДІ", 120, P_(s, t, WF(1, 9, "естілді")))
_m = WF(1, 9, "Ал") - 0.1
sa(LS(1, 9) - 0.15, _m, s19, push(1.0, 1.1)); sa(_m, SC[2]['start'], s19, push(1.0, 1.1), 'fade')

# ================================================================ 2. MORNING
def breakfast(c, t, fd="smile", fm="smile", fa="happy", da="down", ma="down", hide=0.0, girl_=True):
    use(c, bg_home()); fam = 1
    if girl_ and hide < 1: aisha(c, 1610, 1000 + hide * 420, 0.7, t, face=fa, pose="sit")
    ake(c, 860, 1010, 0.85, t, face=fd, pose="sit", arms=da); mama(c, 1260, 1010, 0.88, t, face=fm, arms=ma)
def btable(c, t, hide=0.0):
    table(c, 700, 1720, 800, h=220); cups(c, 782, (900, 1160, 1600), 0.95, t); teapot(c, 1400, 745, 1.0); c.ell(1030, 780, 60, 12, WHITE, 4); [baursak(c, 1000 + k * 30, 764 - (k % 2) * 14) for k in range(3)]
def ladle(c, x, y, s=1.0):
    c.line([(x, y), (x + 20 * s, y - 210 * s)], OUT, 22 * s); c.line([(x, y), (x + 20 * s, y - 210 * s)], (190, 195, 210), 12 * s); c.d.chord([v * SS for v in (x - 40 * s, y - 280 * s, x + 80 * s, y - 170 * s)], 0, 180, fill=(190, 195, 210), outline=OUT, width=int(6 * s * SS))
def s21(c, t, s): breakfast(c, t); btable(c, t); aibek(c, lerp(-80, 330, clamp(t / 1.8)), 1050, 0.85, t, face="smile", **(dict(walk=t * 8) if t < 1.8 else {}))
sh(2, 1, s21, cam=push(1.0, 1.05), trans='fade', tdur=0.5)
def s22(c, t, s): breakfast(c, t); btable(c, t); aibek(c, 330, 1050, 0.85, t, face="happy", arms="wave")
sh(2, 2, s22, cam=push(1.1, 1.16, 640, 560))
def s23(c, t, s):
    a, b = WF(2, 3, "Қарындасың"), WF(2, 3, "Анаң"); h = sg(s, t, a + 0.3, 0.4); m = on(s, t, b)
    breakfast(c, t, fd="surprised", fm="angry" if m else "surprised", fa="scared", ma="wave" if m else "down", hide=h); btable(c, t)
    if t < at(s, a): [c.ell(960 + k * 32 + (t * 260) % 90, 640 + ((t * 300 + k * 37) % 120), 9, 12, (165, 95, 50), 3) for k in range(5)]; big_text(c, 620, 330, "ПҰРХ!", 90, P_(s, t, LS(2, 3) + 0.4), fill=WHITE)
    if h > 0.9: c.ell(1590, 905, 20, 16, WHITE, 5); c.ell(1650, 905, 20, 16, WHITE, 5); c.ell(1590, 905, 8, 8, OUT); c.ell(1650, 905, 8, 8, OUT)
    if m: ladle(c, 1260 + (200 + 30 * math.sin(t * 10)) * 0.74, 1010 - 720 * 0.88 - 50, 0.8)
    aibek(c, 330, 1050, 0.85, t, face="surprised")
_a, _b = bounds(2, 3); _m = WF(2, 3, "Қарындасың") - 0.05; _m2 = WF(2, 3, "Анаң") - 0.05
sa(_a, _m, s23, push(1.25, 1.32, 900, 560)); sa(_m, _m2, s23, push(1.25, 1.3, 1400, 680)); sa(_m2, _b, s23, push(1.0, 1.06))
def s24(c, t, s):
    use(c, bg_home()); mama(c, 1140, 1060, 1.02, t, face="think", arms="shrug"); aibek(c, 520, 1060, 0.95, t, face="surprised", look=(1, 0))
sh(2, 4, s24, cam=push(1.05, 1.2, 1060, 480))
def s25(c, t, s): breakfast(c, t, "angry", "think", "scared"); btable(c, t); aibek(c, 360, 1060, 0.92, t, face="smile", arms="think" if on(s, t, WF(2, 5, "Мен")) else "shrug")
sh(2, 5, s25, cam=push(1.12, 1.2, 640, 560))
def s26(c, t, s): use(c, bg_home()); c.rect(1500, 340, 1840, 1000, (235, 240, 245), 8, r=16); c.line([(1500, 580), (1840, 580)], OUT, 7); c.line([(1530, 440), (1530, 540)], OUT, 14); aibek(c, 420, 1060, 0.9, t, face="surprised", arms="up"); ake(c, 1160, 1060, 1.0, t, face="angry", arms="up")
sh(2, 6, s26, cam=push(1.0, 1.08, 1100, 540))
def photo(c, t, k=0.0):
    use(c, bg_photo()); mama(c, 700 - 60, 1010, 0.82, t, shadow=False); aisha(c, 1330, 1010, 0.62, t, shadow=False, face="happy"); ake(c, 1060 - 60, 1030, 0.92, t, face="happy", shadow=False)
    ghost(c, 1 - k, lambda: aibek(c, 1170, 1010, 0.68, t, face="happy", shadow=False))
    if k > 0.3: s = 0.92; c.limb((1000 + 88 * s, 1030 - 510 * s), (1250, 640), s, 24); c.ell(1254, 640, 20, 20, SKIN, 6)
    photo_mask(c)
    if k > 0.6:
        for j in range(16): a = j / 16 * 2 * math.pi + t * 0.4; c.d.arc([v * SS for v in (1090, 360, 1290, 800)], j * 22.5, j * 22.5 + 11, fill=WHITE, width=int(6 * SS))
def s27(c, t, s):
    if not on(s, t, WF(2, 7, "Қабырғадағы") - 0.1): breakfast(c, t, "angry", "angry", "scared", ma="hips"); btable(c, t); aibek(c, 360, 1050, 0.88, t, face="happy" if t < at(s, WF(2, 7, "Олар")) else "surprised"); return
    photo(c, t, sg(s, t, WF(2, 7, "Ортасында"), 1.0))
_a, _b = bounds(2, 7); _m = WF(2, 7, "Қабырғадағы") - 0.1; _m2 = WF(2, 7, "Ортасында") - 0.15
sa(_a, _m, s27, push(1.0, 1.06)); sa(_m, _m2, s27, push(1.0, 1.08), 'zoom'); sa(_m2, _b, s27, push(1.1, 1.3, 1000, 500, 1150, 560))
def one_shoe(c, x, y, s): c.rect(x + 2 * s, y - 34 * s, x + 74 * s, y + 5 * s, SKIN, 6 * s, r=12 * s); [c.line([(x + (62 - k * 10) * s, y - 18 * s), (x + (66 - k * 10) * s, y - 4 * s)], OUT, 3 * s) for k in range(3)]
def s28(c, t, s):
    use(c, bg_stair()); aibek(c, 780, 1040, 0.92, t, face="sad" if t > 1 else "surprised", arms="shrug"); one_shoe(c, 780, 1040, 0.92)
    k = seg(t, at(s, WF(2, 8, "терезеден")), at(s, WF(2, 8, "терезеден")) + 0.9)
    if k > 0: sneaker(c, lerp(1040, 1130, k), lerp(320, 1010, k * k), 0.9, k * 7 if k < 1 else 0)
sh(2, 8, s28, cam=push(1.0, 1.08, 800, 560), trans='whip')
def s29(c, t, s):
    use(c, bg_stair()); c.rect(205, 190, 520, 800, (255, 235, 180), 7); aisha(c, 370, 860, 0.72, t, face="angry", arms="point"); aibek(c, 1050, 1040, 0.95, t, face="surprised", arms="shrug"); one_shoe(c, 1050, 1040, 0.95); sneaker(c, 1300, 1010, 0.9)
sh(2, 9, s29, cam=push(1.05, 1.12, 760, 540))
def s210(c, t, s):
    use(c, bg_yard()); clouds(c, t, 110, 2, x1=600); a = WF(2, 10, "Ақтөс"); k = clamp(t / max(0.3, at(s, a))); near = k >= 1
    aibek(c, 900, 1060, 0.95, t, face="happy" if near else "sad", arms="down"); dog(c, lerp(-150, 640, k), 1050, 1.2, t, run=not near)
    if on(s, t, WF(2, 10, "бетіңді")) and t < at(s, WF(2, 10, "Демек")): heart(c, 760, 300, 46 * P_(s, t, WF(2, 10, "бетіңді")))
    label(c, 1400, 380, "АДАМ: 0", 80, bg=(200, 40, 40), sc=P_(s, t, WF(2, 10, "Адам"))); label(c, 1400, 560, "ИТ: 1", 80, bg=(30, 130, 75), sc=P_(s, t, WF(2, 10, "Ит")))
sh(2, 10, s210, cam=push(1.0, 1.06))
def rule_row(c, x, y, txt, ok, sc):
    if sc <= 0: return
    c.rect(x - 640 * sc, y - 66 * sc, x + 640 * sc, y + 66 * sc, WHITE, 7, r=24 * sc); c.text(x + 50 * sc, y, txt, 46 * sc, fill=OUT, path=FB)
    (tick if ok else cross)(c, x - 560 * sc, y, 34 * sc, 1.0)
def s211(c, t, s):
    rays(c, t, (40, 50, 110), (50, 64, 135)); big_text(c, 960, 130, "ЕРЕЖЕ", 110, P_(s, t, WF(2, 11, "ережені")))
    rule_row(c, 1130, 330, "Біреу атыңды ӨЗІ айтуы керек", True, P_(s, t, WF(2, 11, "Түн"))); rule_row(c, 1130, 510, "Өзің айтып берсең, есепке кірмейді", False, P_(s, t, WF(2, 11, "Сенің", 1) if False else WF(2, 11, "Сенің"), 0.25))
    if on(s, t, WF(2, 11, "Үлгермесең")): label(c, 1130, 700, "00:00 = МӘҢГІ", 74, bg=(200, 40, 40), sc=P_(s, t, WF(2, 11, "Үлгермесең")) * (1 + 0.03 * math.sin(t * 9)))
    aibek(c, 280, 1060, 0.9, t, face="think" if t < 7 else "scared", arms="think")
sh(2, 11, s211, cam=push(1.0, 1.04), trans='zoom')
def s212(c, t, s):
    use(c, bg_jamb()); n = int(clamp((t - 0.3) / 2.2) * 12.99); jamb(c, n); aibek(c, 420, 1070, 1.05, t, face="smile", look=(1, 0))
    if on(s, t, WF(2, 12, "Түстен")): label(c, 1380, 400, "ӘР САҒАТТА −1", 58, bg=(200, 40, 40), sc=P_(s, t, WF(2, 12, "Түстен")))
sh(2, 12, s212, cam=push(1.0, 1.12, 860, 560), trans='fade')

# ================================================================ 3. SCHOOL
def s31(c, t, s):
    use(c, bg_school_out()); k = clamp(t / 3.2); erlan(c, 1340, 1040, 0.92, t, face="cool"); aibek(c, lerp(200, 800, k), 1050, 0.9, t, face="cool" if k < 1 else "pain", **(dict(walk=t * 8) if k < 1 else {}))
sh(3, 1, s31, cam=push(1.0, 1.12, 960, 560), trans='dip')
def s32(c, t, s): use(c, bg_school_out()); erlan(c, 1220, 1060, 1.02, t, face="smile", arms="wave" if t < 1.2 else "point"); aibek(c, 640, 1060, 0.95, t, face="surprised", look=(1, 0))
sh(3, 2, s32, cam=push(1.05, 1.16, 1060, 540))
def s33(c, t, s): rays(c, t, (240, 170, 60), (248, 190, 90)); aibek(c, 560, 1060, 1.0, t, face="surprised"); erlan(c, 1330, 1060, 0.95, t, face="happy", arms="wave"); label(c, 1330, 800, "СЫПАЙЫ ЕРЛАН", 58, bg=(30, 130, 75), sc=P_(s, t, WF(3, 3, "сыпайы"))); label(c, 560, 800, "1-ші РЕТ!", 58, bg=(200, 40, 40), sc=P_(s, t, WF(3, 3, "бірінші")))
sh(3, 3, s33, cam=push(1.0, 1.06))
def journal(c, x, y, s, gone, fives):
    c.rect(x - 430 * s, y - 330 * s, x + 430 * s, y + 330 * s, (120, 50, 60), 8, r=14); c.rect(x - 405 * s, y - 305 * s, x + 405 * s, y + 305 * s, (252, 250, 240), 5)
    c.text(x, y - 255 * s, "СЫНЫП ЖУРНАЛЫ", 44 * s, fill=OUT, path=FB)
    for k, (n, g) in enumerate((("Алия", "5 4 5 5 5"), ("Айбек", "2 2 2 2 2"), ("Дәурен", "4 4 3 5 4"), ("Ерлан", "3 4 4 3 5"))):
        y_ = y + (-160 + k * 118) * s; c.line([(x - 385 * s, y_ + 55 * s), (x + 385 * s, y_ + 55 * s)], (180, 195, 225), 4); o = (1 - gone if n == "Айбек" else 1); o2 = (1 - fives if n == "Айбек" else 1)
        mix = lambda col, o_: tuple(int(lerp((252, 250, 240)[i], col[i], o_)) for i in range(3))
        c.text(x - 365 * s, y_, n, 50 * s, fill=mix(OUT, o), path=FB, anchor="lm"); c.text(x + 365 * s, y_, g, 50 * s, fill=mix(RED if "2" in g else (40, 90, 170), o2), path=FB, anchor="rm")
def s34(c, t, s):
    if not on(s, t, WF(3, 4, "қуаныштан") - 0.5):
        use(c, bg_classroom()); journal(c, 1080, 510, 1.15, sg(s, t, WF(3, 4, "атың"), 0.7), sg(s, t, WF(3, 4, "екілерің"), 0.9)); aibek(c, 300, 1070, 0.95, t, face="sad" if not on(s, t, WF(3, 4, "екілерің")) else "surprised")
        big_text(c, 1080, 462, "5 × «2» = ЖОҚ!", 70, P_(s, t, WF(3, 4, "Бес")), fill=GOLD)
    else:
        rays(c, t, (30, 150, 150), (40, 175, 170)); aibek(c, 960 + math.sin(t * 6) * 70, 1050 - abs(math.sin(t * 12)) * 60, 0.98, t, face="happy", arms="up")
        for k in range(14): star_x(c, (k * 311 + t * 60) % 1920, (k * 173 + t * 320) % 1080, 24, [GOLD, (240, 90, 120), (120, 220, 250)][k % 3], 5, 3)
_a, _b = bounds(3, 4); _m = WF(3, 4, "қуаныштан") - 0.5
sa(_a, _m, s34, push(1.0, 1.08), 'whip'); sa(_m, _b, s34, push(1.0, 1.08), 'flash')
def s35(c, t, s): use(c, bg_board("7 × 8 = ?|x + 15 = 42")); saule(c, 1180, 1060, 1.0, t, face="smile", arms="point"); aibek(c, 560, 1060, 0.92, t, face="happy" if t < 1.4 else "scared")
sh(3, 5, s35, cam=push(1.05, 1.12, 960, 540))
def s36(c, t, s): use(c, bg_board("7 × 8 = ?|x + 15 = 42")); aibek(c, 1000, 1100, 1.08, t, face="sad", arms="shrug"); sweat(c, 1000, 320, 1.0, t)
sh(3, 6, s36, cam=push(1.1, 1.3, 1000, 440))
def s37(c, t, s): use(c, bg_corr()); dauren(c, 1240, 1050, 0.95, t, face="cool"); aibek(c, lerp(200, 740, clamp(t / 1.8)), 1050, 0.95, t, face="smile", **(dict(walk=t * 8) if t < 1.8 else {})); [heart(c, 990, 360, 60 * P_(s, t, WF(3, 7, "жақын")))]
sh(3, 7, s37, cam=push(1.0, 1.06), trans='whip')
def duo(c, t, fa, fd, aa="down", ad="down", x1=700, x2=1230, bg=bg_corr): use(c, bg()); aibek(c, x1, 1050, 0.98, t, face=fa, arms=aa); dauren(c, x2, 1050, 0.98, t, face=fd, arms=ad)
def s38(c, t, s):
    d = on(s, t, WF(3, 8, "қараңғыдан")); duo(c, t, "smile" if not d else "cool", "think" if not d else "scared", "down" if not d else "think")
    if d: dim(c, (0, 0, 20), 0.35 * sg(s, t, WF(3, 8, "қараңғыдан"), 0.5) * (1 - sg(s, t, WF(3, 8, "бірақ"), 0.5)))
sh(3, 8, s38, cam=push(1.05, 1.15))
def s39(c, t, s): duo(c, t, "happy", "surprised" if not on(s, t, WF(3, 9, "Жақсы")) else "happy", "down", "up" if not on(s, t, WF(3, 9, "Жақсы")) else "point" if False else "down")
sh(3, 9, s39, cam=push(1.1, 1.18, 1100, 500))
def s310(c, t, s):
    a, b = WF(3, 10, "бұрылып"), WF(3, 10, "Қайта"); use(c, bg_corr()); aibek(c, 660, 1050, 0.98, t, face="happy" if not on(s, t, b) else "surprised", arms="up" if t < 0.9 else "down")
    dauren(c, 1260, 1050, 0.98, t, face="cool" if not on(s, t, b) else "think", look=(1 if on(s, t, a) and not on(s, t, b) else -1, 0)); c.rect(1500, 830, 1680, 1040, (70, 110, 180), 7, r=26); c.rect(1530, 910, 1650, 1000, (95, 140, 210), 5, r=12)
    if on(s, t, WF(3, 10, "алма")): apple(c, 1366, 790, 1.2)
    if on(s, t, b): big_text(c, 1260, 130, "?", 130, P_(s, t, b + 0.2), fill=WHITE)
sh(3, 10, s310, cam=push(1.0, 1.08, 1060, 540))
def s311(c, t, s): duo(c, t, "scared", "smile", "down", "wave"); 
sh(3, 11, s311, cam=push(1.15, 1.25, 1160, 480))
def s312(c, t, s):
    if t < at(s, WF(3, 12, "Адам") - 0.1): duo(c, t, "sad", "smile"); return
    rays(c, t, (50, 40, 80), (62, 50, 100)); xs = (560, 1360); k = on(s, t, WF(3, 12, "бұрылып")); f = on(s, t, WF(3, 12, "қайтадан"))
    aibek(c, 560, 1060, 0.95, t, face="sad"); relative(c, 1360, 1060, 0.95, t, kind=1, face="think" if f else "cool", look=(1 if k and not f else -1, 0))
    a = "ТАНИДЫ" if not k else "БҰРЫЛДЫ" if not f else "ҰМЫТТЫ"; label(c, 960, 190, a, 80, bg=(30, 130, 75) if a[0] == "Т" else (220, 150, 30) if a[0] == "Б" else (200, 40, 40), sc=1)
_a, _b = bounds(3, 12); _m = WF(3, 12, "Адам") - 0.1
sa(_a, _m, s312, push(1.05, 1.15, 760, 500)); sa(_m, _b, s312, push(1.0, 1.05), 'zoom')
def s313(c, t, s): duo(c, t, "smile", "think", "shrug"); label(c, 960, 160, "2-ші РЕТ", 60, bg=(60, 60, 90), sc=pop(t, 0.2))
sh(3, 13, s313, cam=push(1.0, 1.08), trans='whip')
def s314(c, t, s): duo(c, t, "cool", "scared", "down", "up"); label(c, 960, 160, "2-ші РЕТ", 60, bg=(60, 60, 90))
sh(3, 14, s314, cam=push(1.1, 1.2, 1130, 500))
def s315(c, t, s):
    a, b, d, e, f = [WF(3, 15, w, o) for w, o in (("Екінші", 0), ("Бесінші", 0), ("Он", 0), ("Он", 1), ("Он", 2))]; g = WF(3, 15, "Он", 3); n = 2 if not on(s, t, b) else 5 if not on(s, t, d) else 11
    j = int(t * 3) % 2; eat = on(s, t, g - 0.1); duo(c, t, "sad" if n > 2 else "cool", ("scared" if j else "happy") if not eat else "happy", "down", "up" if j and not eat else "down")
    label(c, 960, 160, f"{n}-ші РЕТ", 76, bg=(200, 40, 40), sc=pop(t, at(s, {2: a, 5: b, 11: d}[n])))
    if eat:
        for k in range(11): apple(c, 1500 + (k % 4) * 80, 1010 - (k // 4) * 62, 1.1 * P_(s, t, g + k * 0.07))
sh(3, 15, s315, cam=push(1.0, 1.05))
MOVES = [WF(3, 16, w, o) for w, o in (("Жұдырық", 0), ("Шынтақ", 0), ("Екі", 0), ("шапалақ", 0), ("сырт", 0))]
def s316(c, t, s):
    if not on(s, t, WF(3, 16, "Ал") - 0.1): duo(c, t, "sad", "cool", "point", "down", 700, 1290); return
    if not on(s, t, MOVES[0] - 0.12):
        use(c, bg_corr()); aibek(c, 660, 1050, 0.98, t, face="surprised", arms="point"); up = on(s, t, WF(3, 16, "өзі"))
        mirror(c, 1340, 1050, 0.98, lambda q, x, y, k: dauren(q, x, y, k, t, face="surprised", arms="point" if up else "down")); star_x(c, 1000, 440, 60 * P_(s, t, WF(3, 16, "өзі") + 0.1), (255, 235, 90), 8, 4) if up else None; return
    use(c, bg_corr()); dim(c, (255, 250, 235), 0.45); j = max(k for k in range(5) if k == 0 or on(s, t, MOVES[k] - 0.12)); shake_step(c, j, clamp((t - at(s, MOVES[j] - 0.12)) / 0.65))
    label(c, 960, 170, ("ЖҰДЫРЫҚ", "ШЫНТАҚ", "ШАПАЛАҚ", "ШАПАЛАҚ ×2", "СЫРТ!")[j], 76, bg=(60, 60, 90), sc=pop(t, at(s, MOVES[j] - 0.05), 0.2))
_a, _b = bounds(3, 16); _c = [_a, WF(3, 16, "Ал") - 0.1] + [m - 0.12 for m in MOVES] + [_b]
for k in range(len(_c) - 1): sa(_c[k], _c[k + 1], s316, push(1.0, 1.08) if k > 1 else push(1.02, 1.12, 980, 500), 'cut' if k < 2 else 'flash', 0.12)
def s317(c, t, s): duo(c, t, "happy", "surprised", "wave", "wave", 720, 1220); label(c, 970, 740, "ҚҰПИЯ АМАНДАСУ", 70, bg=(60, 60, 90), sc=P_(s, t, WF(3, 17, "құпия"))); label(c, 970, 860, "білетіні: 2 адам", 48, bg=(30, 130, 75), sc=P_(s, t, WF(3, 17, "екі-ақ")))
sh(3, 17, s317, cam=push(1.0, 1.06))
def s318(c, t, s): duo(c, t, "happy", "surprised", "down", "phone", 660, 1220)
sh(3, 18, s318, cam=push(1.15, 1.3, 1200, 440))
def s319(c, t, s):
    b = on(s, t, WF(3, 19, "терезеге")); e = on(s, t, WF(3, 19, "Болды")); use(c, bg_corr()); c.rect(1480, 200, 1800, 560, WHITE, 6); c.rect(1500, 220, 1780, 540, (150, 205, 245), 5); c.line([(1640, 220), (1640, 540)], WHITE, 10)
    aibek(c, 640, 1050, 0.98, t, face="sad" if e else "surprised"); dauren(c, 1160, 1050, 0.98, t, face="cool" if e else "think", arms="down" if b else "phone", look=(1, -0.6) if b else (0, 1)); label(c, 1160, 140, "ҰМЫТТЫ", 60, bg=(200, 40, 40), sc=P_(s, t, WF(3, 19, "Ұмытты")))
sh(3, 19, s319, cam=push(1.0, 1.08, 1060, 500))
def s320(c, t, s):
    rays(c, t, (30, 60, 110), (40, 76, 135)); aibek(c, 430, 1060, 0.95, t, face="think", arms="think")
    for x, col, w1, txt, ok, w2 in ((980, (160, 110, 170), "Басы", "БАСЫ: ҰМЫТТЫ", 0, "Басы"), (1500, (60, 140, 120), "Қолы", "ҚОЛЫ: ЖОҚ!", 1, "Қолы")):
        k = P_(s, t, WF(3, 20, w1))
        if k: c.ell(x, 450, 190 * k, 190 * k, WHITE, 9); (brain(c, x, 460, 110 * k, t=t) if not ok else arm(c, x - 100, 560, x + 25, 440, ORG, "fist", 0.72 * k)); label(c, x, 720, txt, 48, bg=(200, 40, 40) if not ok else (30, 130, 75), sc=k)
sh(3, 20, s320, cam=push(1.0, 1.06), trans='zoom')

# ================================================================ 4. A MILLION PEOPLE
def fading(n, T0, d=1.4):
    def f(c, t, s): use(c, bg_jamb()); u = sg(s, t, T0, d); jamb(c, n, 1 - u, hi=n + 1 if 0 < u < 0.5 and int(t * 8) % 2 else None); label(c, 1450, 480, f"ҚАЛДЫ: {n}", 90, bg=(200, 40, 40), sc=P_(s, t, T0 + d * 0.8))
    return f
sh(4, 1, fading(11, WF(4, 1, "өшеді") - 0.4), cam=push(1.0, 1.15, 900, 480), trans='dip')
def s42(c, t, s):
    a, b = WF(4, 2, "Қолыңа") - 0.1, WF(4, 2, "Тортқа") - 0.1
    if not on(s, t, a):
        use(c, bg_street()); c.rect(700, 120, 1900, 800, (185, 100, 85), 7)
        for j in range(9): c.line([(700, 120 + j * 76), (1900, 120 + j * 76)], (160, 82, 70), 4); [c.line([(700 + i * 130 + (65 if j % 2 else 0), 120 + j * 76), (700 + i * 130 + (65 if j % 2 else 0), 196 + j * 76)], (160, 82, 70), 4) for i in range(10)]
        f = sg(s, t, WF(4, 2, "Бор"), 0.9); word = "АЙБЕК"; n = int(clamp(t / 1.5) * 5.99); aibek(c, 520, 1060, 0.98, t, face="smile" if f == 0 else "surprised", arms="point" if f == 0 else "down")
        for k in range(n): c.text(860 + k * 150, 450 + f * f * (420 + k * 40), word[k], 170, fill=tuple(int(lerp(250, 185 if i == 0 else 100, f * 0.6)) for i in range(3)), path=FB)
        if 0 < f < 1: rng = random.Random(3); [c.ell(rng.uniform(820, 1540), lerp(500, 1000, f) + rng.uniform(-70, 70), 8, 8, WHITE) for _ in range(40)]
    elif not on(s, t, b):
        rays(c, t, (230, 200, 160), (238, 212, 176)); f = sg(s, t, WF(4, 2, "Сия"), 1.6); arm(c, 380, 1150, 960, 560, TEALS, "palm", 1.7)
        for k, ch in enumerate("АЙБЕК"): c.text(830 + k * 62 + f * k * 26, 640 - k * 22 + f * f * 420 * (0.6 + k * 0.1), ch, 74 * (1 - f * 0.5), fill=(40, 60, 170), path=FB)
        for k in range(4 if f > 0.2 else 0): c.ell(1170 + k * 36, 400 + ((t * 420 + k * 130) % 620), 12, 19, (40, 60, 170), 3)
    else:
        use(c, bg_shop()); q = on(s, t, WF(4, 2, "Сатушы")); g = sg(s, t, WF(4, 2, "торттың"), 0.6); seller(c, 1400, 1010, 0.85, t, face="smile" if not q else "think", role="sel0"); shop_counter(c) if False else None
        c.rect(300, 860, 1700, 1080, (170, 115, 70), 7, r=8); cake(c, 860, 830, 1.35); c.text(860, 690, "ҚҰТТЫҚТАЙМЫЗ", 56, fill=(120, 40, 60), path=FB)
        if g < 1: c.text(860, 585, "АЙБЕК", 72, fill=tuple(int(lerp((200, 40, 60)[i], (255, 245, 235)[i], g)) for i in range(3)), path=FB)
        else: big_text(c, 860, 575, "?", 100, P_(s, t, WF(4, 2, "Кімді")), fill=WHITE)
_a, _b = bounds(4, 2); _m, _m2 = WF(4, 2, "Қолыңа") - 0.1, WF(4, 2, "Тортқа") - 0.1
sa(_a, _m, s42, push(1.0, 1.06), 'whip'); sa(_m, _m2, s42, push(1.0, 1.08), 'whip'); sa(_m2, _b, s42, push(1.0, 1.12, 900, 580), 'whip')
def shop(c, t, fs="smile", fa="smile", sa_="down", aa="down", paid=0, look=(-1, 0), role="seller"):
    use(c, bg_shop()); seller(c, 1330, 1040, 0.88, t, face=fs, arms=sa_, look=look, role=role); shop_counter(c); aibek(c, 520, 1060, 0.95, t, face=fa, arms=aa)
    for k in range(paid): note(c, 1010 + k * 60, 676 - k * 12, s=0.8)
def s43(c, t, s):
    b = on(s, t, WF(4, 3, "бұрылады")); r = on(s, t, WF(4, 3, "Қайта")); k = sg(s, t, WF(4, 3, "бересің") - 0.3, 0.6)
    shop(c, t, "smile" if not r else "think", "smile" if not r else "surprised", look=(1, 0) if b and not r else (-1, 0), aa="point" if 0 < k < 1 else "down", role="x")
    if k > 0: note(c, lerp(760, 1010, k), lerp(480, 676, k), s=0.8)
    if t < 2.2: thought(c, 900, 260, "Балмұздақ!", 50, sc=pop(t, 0.3), tail=(-1, 1))
sh(4, 3, s43, cam=push(1.0, 1.08), trans='whip')
sh(4, 4, lambda c, t, s: shop(c, t, "happy", "surprised", paid=1), cam=push(1.12, 1.22, 1160, 520))
sh(4, 5, lambda c, t, s: shop(c, t, "smile", "sad", aa="point" if on(s, t, WF(4, 5, "Ақшасын")) else "shrug", paid=1), cam=push(1.1, 1.18, 760, 540))
sh(4, 6, lambda c, t, s: shop(c, t, "think", "surprised", sa_="shrug", paid=1), cam=push(1.25, 1.32, 1200, 500))
def s47(c, t, s):
    b = on(s, t, WF(4, 7, "Сатушы")); shop(c, t, "smile", "angry", look=(1, 0) if b else (-1, 0), paid=1, role="x"); k = seg(t, 0.2, 0.8); note(c, lerp(760, 1070, k), lerp(480, 664, k), s=0.8); big_text(c, 760, 300, "−500 ₸", 90, pop(t, 0.7), fill=(255, 90, 90))
sh(4, 7, s47, cam=push(1.0, 1.06))
sh(4, 8, lambda c, t, s: shop(c, t, "happy", "pain", paid=2), cam=push(1.12, 1.25, 1160, 520))
def s49(c, t, s):
    use(c, bg_street()); m = sg(s, t, WF(4, 9, "Оның") - 0.5, 1.4); aibek(c, 660, 1070, 1.05, t, face="cool" if m < 0.4 else "cry", arms="point"); icecream(c, 1016, 385, 1.3, m)
    label(c, 1440, 520, "1 500 ₸", 120, bg=(200, 40, 40), sc=P_(s, t, WF(4, 9, "Мың"))); label(c, 1440, 700, "ең қымбат балмұздақ", 44, sc=P_(s, t, WF(4, 9, "қымбат")))
sh(4, 9, s49, cam=push(1.0, 1.08, 900, 540), trans='whip')
def square(c, t, fn, crowd_=True): use(c, bg_square()); screen(c, 180, 130, 860, 512, fn); c.rect(480, 530, 510, 800, (60, 60, 70), 5); c.rect(560, 530, 590, 800, (60, 60, 70), 5)
def studio(q, t, role=None): vgrad(q, 0, 1080, (40, 60, 120), (80, 110, 180)); tvhost(q, 960, 1280, 1.15, t) if role is None else None; q.rect(0, 900, 1920, 1080, (200, 40, 50)); q.text(960, 990, "ТІКЕЛЕЙ ЭФИР", 100, path=FB)
def s410(c, t, s):
    if not on(s, t, WF(4, 10, "Алаңда") - 0.1): use(c, bg_jamb()); jamb(c, 7, 0); label(c, 1450, 480, "ҚАЛДЫ: 7", 90, bg=(200, 40, 40), sc=P_(s, t, WF(4, 10, "Жеті"))); return
    square(c, t, lambda q: studio(q, t)); tvhost(c, 1350, 1020, 0.8, t, arms="phone"); tvcam(c, 1740, 1050, 1.0, t, True); k = on(s, t, WF(4, 10, "Миың")); aibek(c, 1000, 1070, 0.9, t, face="surprised" if k else "sad", arms="up" if on(s, t, WF(4, 10, "бүкіл")) else "down")
    if k: star_x(c, 1000, 200, 70 * P_(s, t, WF(4, 10, "Миың")), (255, 235, 90), 8, 5)
_a, _b = bounds(4, 10); _m = WF(4, 10, "Алаңда") - 0.1
sa(_a, _m, s410, push(1.05, 1.15, 900, 560), 'dip'); sa(_m, _b, s410, push(1.0, 1.06))
def s411(c, t, s): k = clamp(t / 1.3); square(c, t, lambda q: studio(q, t)); tvhost(c, 1450, 1020, 0.8, t, face="surprised"); tvcam(c, 1740, 1050, 1.0, t, True); aibek(c, lerp(960, 1200, k), 1070 - math.sin(k * math.pi) * 230, 0.9, t, face="happy", arms="up")
sh(4, 11, s411, cam=push(1.0, 1.1, 1000, 560))
def onair(c, t, face, arms="down", role="aibek", bar_=True):
    vgrad(c, 0, 1080, (70, 110, 170), (150, 185, 220)); use(c, bg_square()); aibek(c, 960, 1240, 1.25, t, face=face, arms=arms, role=role)
    c.rect(130, 790, 470, 860, (220, 30, 40), 6, r=10); c.text(300, 825, "● ТІКЕЛЕЙ" if False else "ТІКЕЛЕЙ ЭФИР", 34, path=FB)
sh(4, 12, lambda c, t, s: onair(c, t, "happy", "wave" if t < 1.4 else "shrug"), cam=push(1.0, 1.1, 960, 480), trans='flash')
def s413(c, t, s):
    a = [WF(4, 13, w) for w in ("Жүз", "Он", "Миллион")]; up = on(s, t, WF(4, 13, "қолыңды"))
    if on(s, t, WF(4, 13, "Бүкіл") - 0.1) and not on(s, t, WF(4, 13, "Сен") - 0.1):
        vgrad(c, 0, 1080, (35, 35, 70), (60, 55, 100))
        for k in range(12): x, y = 60 + (k % 4) * 465, 160 + (k // 4) * 270; c.rect(x, y, x + 400, y + 215, (255, 226, 150), 6, r=6); relative(c, x + 110, y + 370, 0.36, t + k, kind=k % 4, face="happy", role=f"v{k}"); c.rect(x + 250, y + 70, x + 370, y + 145, (40, 90, 160), 6); c.ell(x + 310, y + 105, 20, 20, SKIN, 3); c.rect(x - 60, y + 218, x + 460, y + 480, (45, 43, 82))
        return
    onair(c, t, "happy" if on(s, t, a[0]) else "surprised", "up" if up else "down", role=None); n = 0
    for T, v in zip(a, ("100", "10 000", "1 000 000")):
        if on(s, t, T): n = (T, v)
    if n and not up: label(c, 960, 780, n[1], 130, bg=(30, 130, 75), sc=P_(s, t, n[0]))
    if up: big_text(c, 960, 770, "АТАҚТЫ!", 150, P_(s, t, WF(4, 13, "атақтысың"))); camera_flash(c, t)
_a, _b = bounds(4, 13); _m, _m2 = WF(4, 13, "Бүкіл") - 0.1, WF(4, 13, "Сен") - 0.1
sa(_a, _m, s413, push(1.0, 1.08)); sa(_m, _m2, s413, push(1.0, 1.08), 'zoom'); sa(_m2, _b, s413, push(1.0, 1.1, 960, 480), 'flash')
def s414(c, t, s): vgrad(c, 0, 1080, (40, 60, 120), (80, 110, 180)); tvhost(c, 960, 1240, 1.2, t, face="happy", arms="point"); c.rect(0, 900, 1920, 1080, (200, 40, 50)) if False else None
sh(4, 14, s414, cam=push(1.0, 1.08, 960, 480), trans='whip')
def s415(c, t, s):
    if on(s, t, WF(4, 15, "Санауыш") - 0.1): square(c, t, lambda q: weather(q, t)); aibek(c, 1180, 1070, 0.95, t, face="scared", arms="shrug"); label(c, 1180, 160 + 20, "0", 1, sc=0); big_text(c, 1500, 480, "0", 300, P_(s, t, WF(4, 15, "нөл")), fill=(255, 80, 80)); return
    weather(c, t)
_a, _b = bounds(4, 15); _m = WF(4, 15, "Санауыш") - 0.1
sa(_a, _m, s415, push(1.0, 1.08), 'whip', 0.25); sa(_m, _b, s415, push(1.0, 1.08))
def s416(c, t, s): square(c, t, lambda q: weather(q, t)); crowd(c, 60, 700, 1050, 4, 0.55, t, 9, face="cool"); aibek(c, 1180, 1070, 0.95, t, face="cry"); label(c, 1520, 330, "12 секунд", 74, bg=(60, 60, 90), sc=P_(s, t, WF(4, 16, "он")))
sh(4, 16, s416, cam=push(1.0, 1.12, 1100, 560))
sh(4, 17, lambda c, t, s: (use(c, bg_square()), tvcam(c, 1660, 1040, 0.95, t, True), watchman(c, 1180, 1060, 1.0, t, face="think", arms="point" if t < 2.2 else "shrug", look=(-1, 0)), aibek(c, 600, 1060, 0.95, t, face="sad")), cam=push(1.02, 1.14, 1000, 540))
sh(4, 18, lambda c, t, s: (use(c, bg_square()), dim(c, (30, 30, 80), 0.3), aibek(c, 960, 1140, 1.12, t, face="cry")), cam=push(1.05, 1.25, 960, 440))

# ================================================================ 5. EVENING
@lru_cache(2)
def bg_dusk():
    c = _cv(); use(c, bg_yard()); dim(c, (240, 120, 70), 0.3); return c.img
CH = [WF(5, 1, w, o) for w, o in (("Әкесі", 0), ("Анасы", 0), ("Өзі", 0), ("Төртінші", 0), ("Басына", 0))]
def drawing(c, T, extra=99.0):
    use(c, bg_asphalt()); flowers(c)
    for k, (x, kind) in enumerate(((560, "ake"), (800, "mama"), (1040, "aisha"), (1290, "aibek"))): chalk(c, x, 830, 1.2 if k != 2 else 1.0, kind, clamp((T - CH[k]) / (0.7 if k < 3 else 1.6)))
    chalk_cap(c, 1290, 830, 1.2, clamp((T - CH[4]) / 1.2))
def s51(c, t, s):
    T = s.start + t; b = WF(5, 1, "Айша") - 0.1
    if T < b: use(c, bg_dusk()); aibek(c, lerp(150, 560, clamp(t / 4.5)), 1050, 0.88, t, face="sad", walk=t * 6); dog(c, lerp(-90, 330, clamp(t / 4.5)), 1050, 0.85, t, run=True, happy=False); aisha(c, 1330, 1010, 0.66, t, pose="sit", face="smile"); return
    if T < CH[0] - 0.1: use(c, bg_dusk()); aisha(c, 960, 1060, 0.95, t, pose="sit", face="smile", arms="phone"); c.rect(880, 1010, 940, 1030, (250, 170, 200), 5, r=8); return
    drawing(c, T); i = max([k for k in range(5) if T >= CH[k]] or [0]); x = (560, 800, 1040, 1290, 1290)[i] + math.sin(t * 9) * 50; y = (700, 700, 700, 700, 440)[i] + math.cos(t * 7) * 60; arm(c, x + 420, 1180, x + 60, y + 60, (70, 130, 220), "fist", 0.8); c.line([(x, y), (x + 40, y + 40)], OUT, 34); c.line([(x, y), (x + 40, y + 40)], (250, 240, 250), 22)
_a, _b = bounds(5, 1); _m, _m2 = WF(5, 1, "Айша") - 0.1, CH[0] - 0.1
sa(_a, _m, s51, push(1.0, 1.06), 'dip', 0.5); sa(_m, _m2, s51, push(1.0, 1.1, 960, 620)); sa(_m2, _b, s51, push(1.0, 1.04), 'fade')
def pair(fa, fs, aa="down", as_="down", **kw):
    def f(c, t, s): use(c, bg_dusk()); aibek(c, 700, 1060, 0.95, t, face=fa, arms=aa, look=(1, 0.5)); aisha(c, 1220, 1050, 0.82, t, pose="sit", face=fs, arms=as_, look=(-1, 0))
    return f
sh(5, 2, pair("surprised", "smile", "point"), cam=push(1.12, 1.18, 800, 520))
def s53(c, t, s):
    if on(s, t, WF(5, 3, "Бірақ") - 0.05): drawing(c, 1e6); c.ell(0, 0, 0, 0, None); c.d.ellipse([v * SS for v in (1130, 330, 1470, 880)], outline=GOLD, width=int((9 + 4 * math.sin(t * 8)) * SS)); return
    pair("sad", "think", "down", "shrug")(c, t, s)
_a, _b = bounds(5, 3); _m = WF(5, 3, "Бірақ") - 0.05
sa(_a, _m, s53, push(1.15, 1.2, 1100, 560)); sa(_m, _b, s53, push(1.05, 1.3, 1000, 560, 1240, 590), 'fade')
def s54(c, t, s):
    a, b, d = WF(5, 4, "Айша"), WF(5, 4, "Сол"), WF(5, 4, "Болды"); use(c, bg_dusk()); q = on(s, t, WF(5, 4, "Суретке")) and not on(s, t, WF(5, 4, "Тағы")); fl = on(s, t, b)
    aibek(c, 700, 1060, 0.95, t, face="smile" if not on(s, t, d) else "sad", arms="wave" if not on(s, t, a) else "down"); aisha(c, 1220, 1050, 0.82, t, pose="sit", face="surprised" if on(s, t, a) and not on(s, t, d) else "smile" if not on(s, t, a) else "happy", look=(1, -1) if fl else (0, 1) if q else (-1, 0))
    if on(s, t, WF(5, 4, "Тағы")) and not fl: heart(c, 960, 330, 60 * P_(s, t, WF(5, 4, "Тағы"))); 
    if fl: u = clamp((t - at(s, b)) / 3.0); butterfly(c, lerp(960, 1650, u), 400 - math.sin(u * 9) * 90, 1.5, t)
    label(c, 1220, 230, "ҰМЫТТЫ", 60, bg=(200, 40, 40), sc=P_(s, t, WF(5, 4, "Ұмытты")))
sh(5, 4, s54, cam=push(1.0, 1.1, 960, 560))
def swingset(c, t, face, amp=26, arms="phone", dogface=False, lit=2, dogx=700):
    use(c, bg_yard(True, lit)); dx = math.sin(t * 1.5) * amp; swing(c, 420); aibek(c, 420 + dx, 975, 0.86, t, face=face, pose="sit", arms=arms); swing_seat(c, 420, dx, seat=895, w=150); dog(c, dogx, 1010, 1.05, t, sit=True, happy=dogface, flip=True)
sh(5, 5, lambda c, t, s: swingset(c, t, "sad", arms="down"), cam=push(1.0, 1.2, 960, 540, 640, 620), trans='dip', tdur=0.6)
def s56(c, t, s):
    k = P_(s, t, LS(5, 6) + 0.2); swingset(c, t, "surprised", 4)
    if on(s, t, WF(5, 6, "Анаң") - 0.1) and not on(s, t, WF(5, 6, "Сен") - 0.1): use(c, bg_home(True)); dim(c, (255, 220, 150), 0.25); mama(c, 1100, 1040, 0.98, t, face="smile", arms="phone"); c.rect(560, 830, 1500, 880, (170, 115, 70), 7, r=8); c.rect(600, 880, 1460, 1080, (200, 145, 95), 6); lunchbox(c, 780, 770, 0.9); cutlet(c, 780, 715, 0.8); c.rect(1240, 640, 1440, 832, (70, 110, 180), 7, r=26); return
    lunchbox(c, 1180, 640, 1.35 * max(0.01, k), open_=on(s, t, WF(5, 6, "Кешегі"))); 
    if on(s, t, WF(5, 6, "Кешегі")): cutlet(c, 1180, 565, 1.3 * P_(s, t, WF(5, 6, "Кешегі")))
_a, _b = bounds(5, 6); _m, _m2 = WF(5, 6, "Анаң") - 0.1, WF(5, 6, "Сен") - 0.1
sa(_a, _m, s56, push(1.0, 1.08, 900, 560)); sa(_m, _m2, s56, push(1.0, 1.06), 'fade'); sa(_m2, _b, s56, push(1.1, 1.2, 700, 560), 'fade')
def s57(c, t, s):
    use(c, bg_yard(True, 2)); dim(c, (10, 12, 40), 0.55); c.rect(480, 150, 1440, 820, (253, 248, 225), 9, r=10); c.poly([(1340, 150), (1440, 250), (1340, 250)], (225, 215, 185), 6)
    ink = lambda T: tuple(int(lerp((253, 248, 225)[i], (60, 70, 150)[i], clamp((t - at(s, T)) / 0.5))) for i in range(3))
    x0 = 580; c.text(x0 + 250, 270, ", балам!" if False else ", балам,", 66, fill=ink(WF(5, 7, "«Балам")), anchor="lm", path=FB); c.d.rounded_rectangle([v * SS for v in (x0 - 30, 215, x0 + 235, 325)], radius=14 * SS, outline=RED if on(s, t, WF(5, 7, "Сенің")) and int(t * 4) % 2 else (215, 205, 180), width=int(6 * SS))
    if t < 2.4: c.text(x0 + 100, 270, "Айбек", 66, fill=tuple(int(lerp((60, 70, 150)[i], (253, 248, 225)[i], clamp((t - 0.6) / 1.6))) for i in range(3)), path=FB)
    for k, (tx, w) in enumerate((("тамағыңды іш.", "тамағыңды"), ("Суық болса да,", "Суық"), ("дәмді.", "дәмді»"))): c.text(x0, 410 + k * 105, tx, 66, fill=ink(WF(5, 7, w)), anchor="lm", path=FB)
    heart(c, 1290, 700, 50)
sh(5, 7, s57, cam=push(1.0, 1.08, 960, 500), trans='fade')
def s58(c, t, s):
    a, b, d = WF(5, 8, "Жартысы"), WF(5, 8, "Бұл"), WF(5, 8, "Өйткені"); f = "cry" if on(s, t, d - 0.8) else "smile"; swingset(c, t, f, 3, dogface=on(s, t, a), dogx=720)
    if not on(s, t, a): k = sg(s, t, WF(5, 8, "екіге"), 0.5); cutlet(c, 1180 - 50 * k, 560, 2.0, -1 if k else 0); cutlet(c, 1180 + 50 * k, 560, 2.0, 1) if k else None
    else: cutlet(c, 420 + math.sin(t * 1.5) * 3, 690, 0.62, -1); (cutlet(c, 640, 985, 0.6, 1) if not on(s, t, b) else None)
    if on(s, t, b): big_text(c, 1240, 400, "ЕҢ ДӘМДІ", 96, P_(s, t, WF(5, 8, "ең"))); big_text(c, 1240, 530, "ЕҢ ТҰЗДЫ", 96, P_(s, t, WF(5, 8, "ең", 1)), fill=(150, 210, 255))
_a, _b = bounds(5, 8); _m = WF(5, 8, "Бұл") - 0.1
sa(_a, _m, s58, push(1.0, 1.1, 860, 560)); sa(_m, _b, s58, push(1.0, 1.08, 800, 560))
def s59(c, t, s):
    if on(s, t, WF(5, 9, "Анаң") - 0.1) and not on(s, t, WF(5, 9, "Бүкіл", 1) - 0.1): use(c, bg_yard()); yard_mum(c, t); crowd(c, 80, 1840, 1010, 7, 0.55, t, 5, face="smile"); aibek(c, 960, 1060, 0.72, t, face="scared"); dim(c, (235, 200, 140), 0.32); return
    swingset(c, t, "cry", 5, arms="down"); 
    if on(s, t, WF(5, 9, "бұл")): heart(c, 1010, 470, 110 * P_(s, t, WF(5, 9, "бұл")) * (1 + 0.05 * math.sin(t * 6)))
_a, _b = bounds(5, 9); _m, _m2 = WF(5, 9, "Анаң") - 0.1, WF(5, 9, "Бүкіл", 1) - 0.1
sa(_a, _m, s59, push(1.2, 1.4, 520, 620)); sa(_m, _m2, s59, push(1.0, 1.08), 'fade'); sa(_m2, _b, s59, push(1.05, 1.2, 640, 580), 'fade')
def s510(c, t, s): use(c, bg_yard(True, 2)); k = clamp(t / s.dur); aibek(c, lerp(480, 900, k), 1050, 0.92, t, face="sad", walk=t * 6); dog(c, lerp(230, 650, k), 1050, 1.0, t, run=True)
sh(5, 10, s510, cam=push(1.0, 1.1, 800, 580))

# ================================================================ 6. THE WINDOW
T_D = WF(6, 14, "Дзынь")
def alpha(T):
    a0, a1, a2 = LS(6, 8), LE(6, 9), LE(6, 12)
    if T < a0: return 1.0
    if T >= T_D: return clamp(0.15 + (T - T_D) / 0.8)
    return lerp(1.0, 0.45, clamp((T - a0) / (a1 - a0))) if T < a1 else lerp(0.45, 0.13, clamp((T - a1) / (a2 - a1)))
def wboy(c, t, s, face="sad", x=400, y=1050, k=0.92, dog_=True, **kw):
    if dog_: dog(c, x - 230, 1050, 0.85, t, sit=True, happy=False)
    ghost(c, alpha(s.start + t), lambda: aibek(c, x, y, k, t, face=face, look=(1, 0), **kw))
def s61(c, t, s):
    if on(s, t, WF(6, 1, "Соңғы") - 0.1): use(c, bg_jamb()); jamb(c, 1, 0, hi=1 if int(t * 4) % 2 and on(s, t, WF(6, 1, "Бірінші")) else None); dim(c, (20, 25, 70), 0.3); label(c, 1270, 640, "1 ЖАС", 90, bg=(9, 142, 149), sc=P_(s, t, WF(6, 1, "бір"))); return
    outwin(c, t, lambda q: family_in(q, t, mum="think", dadf="think", girlf="sad")); wboy(c, t, s)
_a, _b = bounds(6, 1); _m = WF(6, 1, "Соңғы") - 0.1
sa(_a, _m, s61, push(1.0, 1.06), 'dip', 0.6); sa(_m, _b, s61, push(1.0, 1.4, 900, 540, 900, 800), 'fade')
@lru_cache(2)
def bg_nightkitchen(boy=False):
    c = _cv(); use(c, bg_home(boy)); c.rect(1306, 176, 1694, 474, (20, 24, 60)); rng = random.Random(5)
    for _ in range(18): c.ell(rng.uniform(1310, 1690), rng.uniform(180, 470), 2, 2, WHITE)
    c.rect(1494, 170, 1506, 480, WHITE, 4); c.rect(1300, 318, 1700, 330, WHITE, 4); 
    for sx, xx in ((-1, 1250), (1, 1750)): c.poly([(xx - 40, 130), (xx + 40, 130), (xx + 40 - sx * 30, 540), (xx - 40 - sx * 10, 540)], (240, 190, 60), 5)
    dim(c, (255, 190, 90), 0.14); return c.img
def tea(c, t, fm="think", fourth=0.0, pour=None, fd="think", fa="sad", ma="down", mx=1160):
    use(c, bg_nightkitchen()); ake(c, 560, 1040, 0.88, t, face=fd, pose="sit"); aisha(c, 1620, 1030, 0.72, t, face=fa, pose="sit"); mama(c, mx, 1030, 0.92, t, face=fm, arms=ma)
    table(c, 380, 1760, 820, h=220); cups(c, 802, (620, 1000, 1600), 1.0, t, fourth, 1340)
    if pour is not None: x = pour; teapot(c, x - 110, 640, 1.15); c.line([(x - 12, 600), (x, 740)], (170, 95, 50), 12)
def s62(c, t, s):
    w = [WF(6, 2, x) for x in ("Әкеңе", "Айшаға", "Өзіне")]; f = WF(6, 2, "төртінші"); p = WF(6, 2, "Оған"); T = s.start + t
    pour = 620 if w[0] <= T < w[1] else 1600 if w[1] <= T < w[2] else 1000 if w[2] <= T < WF(6, 2, "Сосын") else 1340 if T >= p else None
    tea(c, t, "think", fourth=P_(s, t, f), pour=pour)
sh(6, 2, s62, cam=push(1.0, 1.1, 1000, 600), trans='fade')
sh(6, 3, lambda c, t, s: tea(c, t, "smile", 1, fa="surprised"), cam=push(1.2, 1.28, 1420, 620))
def bigcup(c, t, chip_hi=False): vgrad(c, 0, 1080, (250, 226, 180), (236, 200, 146)); c.rect(0, 720, 1920, 1080, (250, 245, 235), 7); ornament_band(c, 0, 1920, 800, 50); tcup(c, 960, 770, 4.6, (255, 205, 70), True, 1, t)
def s64(c, t, s):
    if on(s, t, WF(6, 4, "Ал") - 0.1): tea(c, t, "think", 1, ma="think"); big_text(c, 1380, 250, "?", 130, P_(s, t, WF(6, 4, "білмейді")), fill=WHITE)
    else: bigcup(c, t)
_a, _b = bounds(6, 4); _m = WF(6, 4, "Ал") - 0.1
sa(_a, _m, s64, push(1.0, 1.1), 'fade'); sa(_m, _b, s64, push(1.15, 1.22, 1160, 520))
sh(6, 5, lambda c, t, s: tea(c, t, "sad", 1, ma="phone"), cam=push(1.25, 1.4, 1180, 460))
def s66(c, t, s):
    outwin(c, t, lambda q: family_in(q, t, "sad", "think", "sad", 1)); k = on(s, t, WF(6, 6, "Бірақ")); wboy(c, t, s, "cry" if k else "sad", x=480, arms="down" if k else "wave" if False else "point")
sh(6, 6, s66, cam=push(1.0, 1.12, 860, 540), trans='fade')
def s67(c, t, s):
    a, b = WF(6, 7, "Бір"), WF(6, 7, "Анаң", 1)
    if t < at(s, a - 0.1): tea(c, t, "sad", 1, ma="phone", mx=1300); return
    if on(s, t, WF(6, 7, "Оны") - 0.1) and not on(s, t, b - 0.1):
        use(c, bg_home(True)); dim(c, (255, 225, 160), 0.35); aibek(c, 860, 960, 0.5, t, face="scared", arms="up"); mama(c, 1240, 1040, 0.92, t, face="surprised"); tcup(c, 600, 900, 1.5, (255, 205, 70), True, 0, t, tea=False); star_x(c, 660, 800, 60 * P_(s, t, WF(6, 7, "сындырғансың")), WHITE, 8, 5); label(c, 860, 440, "5 ЖАСТА", 50, bg=(9, 142, 149), sc=P_(s, t, WF(6, 7, "бес"))); return
    if on(s, t, b - 0.1): tea(c, t, "sad", 1, ma="think", mx=1300); return
    bigcup(c, t); k = P_(s, t, WF(6, 7, "кетік")); c.d.ellipse([v * SS for v in (1040, 480, 1230, 660)], outline=RED, width=int(10 * SS * max(0.01, k))) if k else None
_a, _b = bounds(6, 7); _c = [_a, WF(6, 7, "Бір") - 0.1, WF(6, 7, "Оны") - 0.1, WF(6, 7, "Анаң", 1) - 0.1, _b]
for k in range(4): sa(_c[k], _c[k + 1], s67, (push(1.2, 1.3, 1300, 560), push(1.0, 1.25, 960, 540, 1100, 560), push(1.0, 1.06), push(1.25, 1.4, 1300, 460))[k], 'fade')
def s68(c, t, s):
    if t < at(s, WF(6, 8, "Қолыңа") - 0.1): use(c, bg_jamb()); jamb(c, 0, lerp(1, 0.35, clamp(t / 2.2))); dim(c, (20, 25, 70), 0.3); return
    use(c, win_wall().convert('RGB')); c.rect(0, 0, 1920, 1080, (62, 58, 88)); c.img.paste(win_wall().convert('RGB'), (0, 0)); vgrad(c, 0, 1080, (40, 36, 66), (62, 58, 88)); glow(c, 1080, 420, 420, (255, 215, 120), 230); c.ell(1080, 420, 90, 90, (255, 240, 180)); a = lerp(0.95, 0.42, sg(s, t, WF(6, 8, "мөлдір") - 0.6, 1.2)); ghost(c, a, lambda: arm(c, 420, 1250, 960, 600, TEALS, "palm", 1.8))
_a, _b = bounds(6, 8); _m = WF(6, 8, "Қолыңа") - 0.1
sa(_a, _m, s68, push(1.2, 1.6, 900, 700, 880, 860), 'fade'); sa(_m, _b, s68, push(1.0, 1.08), 'fade')
def mumwin(c, t, s, face="think", big=1.0, notes=False, boyface="cry", far=False):
    def fam(q):
        ake(q, 860, 850, 0.6, t, face="think", pose="sit"); aisha(q, 1640, 850, 0.52, t, face="sad", pose="sit"); q.rect(780, 720, 1720, 800, (250, 245, 235), 5); mama(q, 1290 + 130, 1180, 1.12, t, face=face, look=(-1, 0), arms="phone" if face in ("sleep", "cry") else "think")
    outwin(c, t, fam); wboy(c, t, s, boyface, x=470, y=1130, k=1.06, dog_=False)
    if notes: tunes(c, t, 1420, 300, 5, 200)
def s69(c, t, s):
    if on(s, t, WF(6, 9, "Бірақ") - 0.1) and not on(s, t, WF(6, 9, "Сосын") - 0.1):   # what she sees: only her own reflection
        vgrad(c, 0, 1080, (14, 17, 46), (30, 34, 74)); rng = random.Random(2); [c.ell(rng.uniform(0, 1920), rng.uniform(0, 600), 2, 2, WHITE) for _ in range(60)]
        ghost(c, 0.55, lambda: mama(c, 960, 1220, 1.2, t, face="think")); c.line([(300, 900), (620, 120)], (90, 98, 150), 8); c.line([(370, 920), (660, 200)], (90, 98, 150), 5)
        for r_ in ((0, 0, 150, 1080), (1770, 0, 1920, 1080), (0, 0, 1920, 60), (945, 0, 975, 0)): c.rect(*r_, (235, 235, 240), 6)
        return
    mumwin(c, t, s, "sleep" if on(s, t, WF(6, 9, "ыңылдай")) else "think", notes=on(s, t, WF(6, 9, "ыңылдай")))
_a, _b = bounds(6, 9); _m, _m2 = WF(6, 9, "Бірақ") - 0.1, WF(6, 9, "Сосын") - 0.1
sa(_a, _m, s69, push(1.0, 1.08, 1000, 540), 'fade'); sa(_m, _m2, s69, push(1.0, 1.08), 'fade'); sa(_m2, _b, s69, push(1.05, 1.15, 1100, 520), 'fade')
sh(6, 10, lambda c, t, s: mumwin(c, t, s, "sleep", notes=True), cam=push(1.1, 1.3, 1100, 500, 1240, 460))
def s611(c, t, s):
    if on(s, t, WF(6, 11, "Он", 1) - 0.1): use(c, bg_bedroom(True)); dim(c, (255, 210, 150), 0.3); mama(c, 900, 1040, 0.95, t, face="sleep", arms="phone"); c.rect(1080, 760, 1440, 960, (170, 115, 70), 7, r=30); c.ell(1200, 750, 62, 58, SKIN, 6); c.d.chord([v * SS for v in (1134, 672, 1266, 782)], 180, 360, fill=YEL, outline=OUT, width=int(6 * SS)); [c.d.arc([v * SS for v in (1200 + dx - 13, 742, 1200 + dx + 13, 762)], 20, 160, fill=OUT, width=int(5 * SS)) for dx in (-24, 24)]; c.rect(1070, 800, 1450, 960, (120, 190, 230), 7, r=30); c.d.arc([v * SS for v in (1060, 900, 1460, 1040)], 10, 170, fill=OUT, width=int(14 * SS)); tunes(c, t, 1150, 560); label(c, 1260, 300, "12 ЖЫЛ БҰРЫН", 52, bg=(9, 142, 149), sc=pop(t, at(s, WF(6, 11, "Он", 1)))); return
    mumwin(c, t, s, "sleep", notes=True)
_a, _b = bounds(6, 11); _m = WF(6, 11, "Он", 1) - 0.1
sa(_a, _m, s611, push(1.0, 1.08, 900, 520)); sa(_m, _b, s611, push(1.0, 1.08), 'fade')
def s612(c, t, s):
    mumwin(c, t, s, "sleep", boyface="cry"); dim(c, (0, 0, 20), 0.3)
    for w, n in (("Бес", "5"), ("Төрт", "4"), ("Үш", "3")):
        u = t - at(s, WF(6, 12, w))
        if 0 <= u < 0.75: big_text(c, 960, 470, n, 420, pop(u, 0, 0.2), fill=(255, 90, 90))
sh(6, 12, s612, cam=push(1.0, 1.08))
sh(6, 13, lambda c, t, s: mumwin(c, t, s, "sleep" if not on(s, t, WF(6, 13, "Айбегім")) else "cry", notes=False), cam=push(1.2, 1.55, 1200, 460, 1390, 400))
def s613q(c, t, s): mumwin(c, t, s, "surprised"); dim(c, (0, 0, 15), 0.45 * clamp(t / 0.6))
_a, _b = bounds(6, 14); _e = LE(6, 13) + 0.25; SH[-1].end = _e
sa(_e, T_D - 0.05, s613q, push(1.0, 1.05), 'fade')
def s614(c, t, s): mumwin(c, t, s, "surprised", boyface="surprised"); glow(c, 470, 560, 420 * clamp(t / 0.4), (255, 235, 140), 150) if t < 1.4 else None; big_text(c, 470, 130, "1", 170, P_(s, t, WF(6, 14, "бір")), fill=(120, 255, 160))
sa(T_D - 0.05, _b, s614, push(1.0, 1.1, 960, 560), 'flash', 0.5)
def s615(c, t, s):
    use(c, bg_nightkitchen()); k = on(s, t, WF(6, 15, "АЙБЕКЖАН")); mama(c, 960, 1180, 1.15, t, face="surprised" if not k else "happy", arms="down" if not k else "up"); big_text(c, 960, 735, "АЙБЕКЖАН!", 140, P_(s, t, WF(6, 15, "АЙБЕКЖАН"))); world.BUBBLES.clear()
sh(6, 15, s615, cam=shake(push(1.0, 1.12, 960, 460), 4))
def s616(c, t, s):
    use(c, bg_yard(True, min(8, int(t * 1.5)))); aibek(c, 420, 1050, 0.8, t, face="happy" if t > 1 else "surprised", arms="up" if on(s, t, WF(6, 16, "ең")) else "down"); u = t - at(s, WF(6, 16, "Көгершіндер"))
    if u > 0: flock(c, u, 900, 960, 7)
    dog(c, 200, 1050, 0.9, t)
sh(6, 16, s616, cam=push(1.12, 1.0, 1000, 480), trans='flash')
def s617(c, t, s):
    if on(s, t, WF(6, 17, "Жақтаудағы") - 0.1): use(c, bg_jamb()); u = t - at(s, WF(6, 17, "Жақтаудағы")); jamb(c, int(clamp(u / 2.6) * 12.99)); glow(c, 860, 520, 500, (255, 230, 140), 60); return
    use(c, bg_yard(True, 8)); h = WF(6, 17, "құшақтайды")
    if on(s, t, h - 0.1): hug(c, 960, 1050, 0.98, t); heart(c, 960, 130, 50 * P_(s, t, h)); return
    k = clamp(t / 1.5); x = lerp(1640, 1180, k); mama(c, x, 900, 0.85, t, face="cry", arms="up" if k >= 1 else "down", **(dict(walk=t * 9) if k < 1 else {})); odd_shoes(c, x, 900, 0.85); aibek(c, 560, 900, 0.8, t, face="cry")
_a, _b = bounds(6, 17); _q = WF(6, 17, "Анаң") + 0.6; _m, _m2 = WF(6, 17, "құшақтайды") - 0.1, WF(6, 17, "Жақтаудағы") - 0.1
sa(_a, _m, s617, push(1.0, 1.12, 960, 600), 'cut'); sa(_m, _m2, s617, push(1.05, 1.15, 960, 540)); sa(_m2, _b, s617, push(1.0, 1.12, 860, 540), 'fade')
def s618(c, t, s): use(c, bg_nightkitchen(True)); mama(c, 1190, 1040, 0.95, t, face="cry"); aibek(c, 700, 1050, 0.95, t, face="cry" if t < 1.4 else "sad"); table(c, 860, 1040, 760, h=280, cloth=(250, 245, 235)); tcup(c, 950, 742, 1.1, (255, 205, 70), True)
sh(6, 18, s618, cam=push(1.05, 1.12, 860, 540), trans='fade')
sh(6, 19, lambda c, t, s: (use(c, bg_nightkitchen(True)), aibek(c, 640, 1050, 0.95, t, face="smile"), mama(c, 1160, 1050, 1.0, t, face="smile", arms="phone"), tcup(c, 1160, 600, 0.9, (255, 205, 70), True)), cam=push(1.15, 1.22, 1080, 480))
sh(6, 20, lambda c, t, s: (use(c, bg_nightkitchen(True)), mama(c, 1300, 1050, 0.95, t, face="cry" if t > 1 else "smile"), aibek(c, 760, 1090, 1.06, t, face="happy", arms="phone"), tcup(c, 760, 610, 0.95, (255, 205, 70), True)), cam=push(1.05, 1.25, 860, 460))

# ================================================================ 7. THE END
def s71(c, t, s):
    use(c, bg_bedroom(True)); aibek(c, 520, 1060, 0.98, t, face="surprised" if t < 3 else "happy", arms="phone"); x, y = 1230, 500; k = pop(t, 0.2)
    if k < 0.02: return
    c.rect(x - 330 * k, y - 430 * k, x + 330 * k, y + 430 * k, (30, 30, 36), 8, r=50); c.rect(x - 305 * k, y - 405 * k, x + 305 * k, y + 405 * k, (232, 240, 235), 0, r=34); c.text(x, y - 355 * k, "ДӘУРЕН (11)", 46 * k, fill=OUT, path=FB)
    for j in range(6):
        u = P_(s, t, WF(7, 1, "Дәуреннен") + j * 0.28)
        if u: yy = y - 270 + j * 112; c.rect(x - 280, yy - 46 * u, x + 260, yy + 46 * u, (130, 220, 150), 4, r=18); c.text(x - 10, yy - 16, "Қараңғыдан қорқатынымды", 29 * u, fill=OUT, path=FB); c.text(x - 10, yy + 18, "ешкімге айтпа!", 29 * u, fill=OUT, path=FB)
sh(7, 1, s71, cam=push(1.0, 1.06), trans='dip', tdur=0.6)
def s72(c, t, s):
    vgrad(c, 0, 1080, (24, 50, 96), (44, 86, 140)); a, b = sg(s, t, WF(7, 2, "Есімдерді"), 0.5), sg(s, t, WF(7, 2, "қолдың"), 0.5); f = on(s, t, WF(7, 2, "ұмытқанды")); head_map(c, 900, 500, 1.15, a, b)
    if a: c.line([(1010, 400), (1240, 300)], WHITE, 7); label(c, 1450, 290, "ЕСІМДЕР", 60, bg=(70, 150, 235) if not f else (130, 130, 140), sc=P_(s, t, WF(7, 2, "Есімдерді")))
    if b: c.line([(740, 455), (560, 380)], WHITE, 7); label(c, 380, 340, "ҚИМЫЛ", 60, bg=(225, 150, 20), sc=P_(s, t, WF(7, 2, "қолдың")))
    if f: cross(c, 1450, 290, 60, P_(s, t, WF(7, 2, "ұмытқанды")), RED)
    if on(s, t, WF(7, 2, "қолың")): tick(c, 380, 480, 60, P_(s, t, WF(7, 2, "қолың")))
    aibek(c, 1560, 1080, 0.72, t, face="think", arms="think")
sh(7, 2, s72, cam=push(1.0, 1.03), trans='zoom')
def s73(c, t, s):
    if on(s, t, WF(7, 3, "Бесінші") - 0.1): use(c, bg_yard()); yard_mum(c, t, arms="down"); aibek(c, 420, 1030, 0.72, t, face="smile", look=(1, -1))
    else: yard_walk(c, t, fa="smile", x=lerp(-160, 60, clamp(t / s.dur)))
_a, _b = bounds(7, 3); _m = WF(7, 3, "Бесінші") - 0.1
sa(_a, _m, s73, push(1.0, 1.08, 860, 600), 'dip', 0.5); sa(_m, _b, s73, push(1.1, 1.75, 900, 480, 1130, 200))
def s74(c, t, s):
    k = WF(7, 4, "КОТЛЕТІҢДІ"); balcony_shout(c, t, s); big_text(c, 960, 170, "АЙБЕКЖАН!" if not on(s, t, k) else "КОТЛЕТІҢДІ ҰМЫТТЫҢ!", 130 if not on(s, t, k) else 100, P_(s, t, LS(7, 4) if not on(s, t, k) else k))
_s74 = s74
def s74(c, t, s): _s74(c, t, s); world.BUBBLES.clear()
sh(7, 4, s74, cam=shake(push(1.04, 1.1, 960, 500), 5))
def s75(c, t, s): k = on(s, t, WF(7, 5, "Ал") - 0.1); use(c, bg_yard()); CLASS(c, t, 200, 1000, 0.6, face="happy", n=3); erlan(c, 1500, 1050, 0.92, t, face="happy", arms="point" if False else "hips"); aibek(c, 980, 1060, 0.98, t, face="cool" if not k else "happy", look=(1, -1) if k else (0, 0))
sh(7, 5, s75, cam=push(1.0, 1.1, 980, 560))
def s76(c, t, s): use(c, bg_yard()); aibek(c, 760, 1180, 1.2, t, face="happy", arms="up"); big_text(c, 1210, 720, "ЕКЕУІН САЛШЫ!", 96, P_(s, t, WF(7, 6, "ЕКЕУІН"))); world.BUBBLES.clear()
sh(7, 6, s76, cam=shake(push(1.0, 1.1, 860, 480), 4))
def s77(c, t, s):
    a, b = WF(7, 7, "Өз") - 0.1, WF(7, 7, "Сен") - 0.1
    if on(s, t, a) and not on(s, t, b): use(c, bg_balcony()); c.rect(560, 60, 1360, 900, (120, 90, 70), 8); c.rect(590, 90, 1330, 900, (120, 130, 150), 5); balcony_rail(c); dim(c, (60, 70, 100), 0.3); return
    use(c, bg_yard()); g = sg(s, t, WF(7, 7, "ұсынасың") - 0.7, 0.6) if on(s, t, b) else 0; erlan(c, 1260, 1050, 0.98, t, face="sad", arms="down", look=(1, -1) if t < at(s, a) else (-1, 0)); aibek(c, 760, 1050, 0.98, t, face="smile", arms="point" if on(s, t, b) else "down")
    if on(s, t, b): lunchbox(c, 1040, 470, 0.55, open_=False) if False else cutlet(c, lerp(1030, 1060, g), 440, 0.9)
_a, _b = bounds(7, 7); _m, _m2 = WF(7, 7, "Өз") - 0.1, WF(7, 7, "Сен") - 0.1
sa(_a, _m, s77, push(1.05, 1.15, 1160, 540)); sa(_m, _m2, s77, push(1.0, 1.12), 'fade'); sa(_m2, _b, s77, push(1.0, 1.1, 1000, 540), 'fade')
sh(7, 8, lambda c, t, s: (use(c, bg_yard()), aibek(c, 660, 1050, 0.95, t, face="smile"), erlan(c, 1200, 1050, 1.02, t, face="smile", arms="phone"), cutlet(c, 1200, 575, 0.7)), cam=push(1.1, 1.2, 1100, 500))
def s79(c, t, s): use(c, bg_yard()); k = clamp(t / 0.8); aibek(c, 760, 1050, 0.95, t, face="surprised"); dauren(c, lerp(1900, 1220, k), 1050, 0.98, t, face="happy", arms="up", **(dict(walk=t * 11) if k < 1 else {})); 
sh(7, 9, s79, cam=push(1.0, 1.08, 1000, 540))
sh(7, 10, lambda c, t, s: (use(c, bg_yard()), dauren(c, 1240, 1050, 0.98, t, face="scared" if on(s, t, WF(7, 10, "қарызың")) else "smile"), aibek(c, 740, 1050, 1.0, t, face="cool", arms="hips"), label(c, 740, 130, "2 000 ₸ ?", 70, bg=(30, 130, 75), sc=P_(s, t, WF(7, 10, "екі")))), cam=push(1.05, 1.15, 860, 500))
sh(7, 11, lambda c, t, s: (use(c, bg_yard()), dauren(c, 1200, 1060, 1.04, t, face="cool", arms="wave" if t < 0.9 else "shrug"), aibek(c, 640, 1050, 0.95, t, face="angry", arms="hips")), cam=push(1.05, 1.2, 1100, 480))
END = 3.0
def s_cta(c, t, s):
    rays(c, t, (20, 90, 150), (30, 110, 175)); end = t > s.dur - END; aibek(c, 430, 1040, 0.95, t, face="happy", arms="point" if end else "down" if not on(s, t, WF(7, 12, "Арнаға")) else "wave")
    if end:   # the last 3 s: a red «subscribe» sign that Aibek points at
        k = pop(t, s.dur - END + 0.1, 0.3); pul = 1 + 0.04 * math.sin(t * 8)
        if k > 0.02:
            w, h = 760 * k * pul, 150 * k * pul; cx, cy = 1330, 225; c.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, (225, 30, 40), 8, r=h / 2); c.text(cx, cy, "АРНАҒА ЖАЗЫЛ!", 70 * k * pul, fill=WHITE, path=FB)
            for j in range(3): u = ((t * 1.5 + j / 3) % 1.0); x0 = lerp(800, 900, u); c.line([(x0, 445 - (x0 - 752) * 0.383), (x0 + 40, 445 - (x0 + 40 - 752) * 0.383)], WHITE, 6)
        return
    big_text(c, 1240, 170, "СЕНІ КІМ БІРІНШІ", 78, P_(s, t, WF(7, 12, "атыңды")), fill=WHITE); big_text(c, 1240, 270, "ЕСІНЕ АЛАДЫ?", 96, P_(s, t, WF(7, 12, "кім")))
    for k, (f, x) in enumerate(((mama, 900), (ake, 1100), (aisha, 1290), (dauren, 1490))):
        if on(s, t, WF(7, 12, "атыңды") + 0.3 + k * 0.3): f(c, x, 850, 0.52 if f is not aisha else 0.44, t, face="smile")
    if on(s, t, WF(7, 12, "атыңды") + 1.6): dog(c, 1680, 845, 0.85, t, sit=True, flip=True)
    if not on(s, t, WF(7, 12, "Арнаға")): label(c, 1240, 905, "комментке жаз!", 50, bg=(30, 130, 75), sc=P_(s, t, WF(7, 12, "комментке")))
_a, _b = bounds(7, 12); SH.append(Shot(_a, E.TL["total"] + 3.2, s_cta, cam=still(), trans='dip', tdur=0.4))
for _f in (s211, s212, s210, s33, s34, s312, s315, s317, s320, s42, s410, s51, s53, s57, s58, s71, s72, s_cta, s74, s12, s16): _f.flat = True   # keep one camera: the frame is full of text or props
SH.sort(key=lambda x: x.start)

# ================================================================ overlays: clock, people counter, height marks
TM = E.TIMERS; TM.clear()
def tm(a, b, x): TM.append((a, b, x))
tm(LS(0, 3), LE(0, 5) + 0.6, "23:58"); tm(SC[1]['start'], SC[1]['start'] + 3.5, "КЕШЕ, 07:40"); tm(WF(1, 5, "Кешке"), LE(1, 6), "КЕШЕ, 19:00"); tm(SC[2]['start'], SC[2]['start'] + 4, "БҮГІН, 07:00")
tm(SC[3]['start'], SC[3]['start'] + 4, "08:00"); tm(SC[4]['start'], SC[4]['start'] + 4, "13:00"); tm(LS(4, 10), LS(4, 10) + 4, "17:00"); tm(SC[5]['start'], SC[5]['start'] + 4, "19:00"); tm(LS(5, 5), LS(5, 5) + 4, "21:00")
tm(SC[6]['start'], LS(6, 7), "23:58"); _p = [(LS(6, 7), 0), (LS(6, 9), 30), (LS(6, 11), 50), (WF(6, 12, "Бес"), 55), (WF(6, 12, "Төрт"), 56), (WF(6, 12, "Үш"), 57), (LS(6, 13), 58), (LE(6, 13), 59), (T_D, 60)]
for (_t0, v0), (_t1, v1) in zip(_p, _p[1:]):
    for k in range(v1 - v0): tm(_t0 + (_t1 - _t0) * k / (v1 - v0), _t0 + (_t1 - _t0) * (k + 1) / (v1 - v0), f"23:59:{v0 + k:02d}")
tm(T_D, T_D + 2.5, "00:00"); tm(SC[7]['start'] + 0.3, LE(7, 1), "00:20"); tm(LS(7, 3), LS(7, 3) + 3.5, "ЕРТЕҢІНЕ, 07:40")
_e = WF(1, 9, "естілді")
E.COUNT[:] = [(-9, 0), (LS(1, 1), 214), (_e + 0.4, 0), (WF(3, 9, "сендім"), 1), (WF(3, 10, "бұрылып"), 0), (WF(3, 14, "Оны"), 1), (LS(3, 15) + 0.4, 0),
              (WF(4, 13, "Жүз"), 100), (WF(4, 13, "Он"), 10000), (WF(4, 13, "Миллион"), 1000000), (WF(4, 15, "Санауыш"), 0),
              (WF(6, 14, "бір"), 1), (WF(6, 16, "Бес"), 60), (WF(6, 16, "Он"), 214)]
E.COUNT_ON[:] = [(LS(0, 3), LE(0, 5) + 0.6), (WF(1, 9, "Ал"), LS(7, 1) - 0.3)]
E.DOG[0] = WF(2, 10, "Ит")
_o = lambda T, n: (T, n)
E.MARKS[:] = [(-9, 1), (1.0 + SC[1]['start'], 12), (WF(4, 1, "өшеді"), 11), (LS(4, 3), 10), (LS(4, 9), 9), (LS(4, 10) - 1.0, 8), (WF(4, 10, "Жеті"), 7), (LS(4, 17), 6), (WF(5, 1, "Бес"), 5), (LS(5, 4), 4), (WF(5, 5, "Үш"), 3), (LS(5, 9), 2),
              (SC[6]['start'] + 0.2, 1), (LE(6, 13) + 0.6, 0)] + [(WF(6, 17, "Жақтаудағы") + 2.6 * k / 13, k) for k in range(1, 13)]
E.MARKS_ON[:] = [(LS(0, 3), LE(0, 5) + 0.6), (WF(2, 12, "өшеді"), LS(7, 1) - 0.3)]
