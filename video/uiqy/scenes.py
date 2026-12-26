"""«Егер сен ешқашан ұйықтамасаң ше?» — all scenes (16:9), driven by the word timings of the voice."""
from cast import *   # noqa
from cast import _breath, _g, _say
import places as P, world
from PIL import ImageFont

def P_(s, t, T, d=0.25): return pop(t, at(s, T), d)
def on(s, t, T): return t >= at(s, T)
def sg(s, t, T, d=0.5): return seg(t, at(s, T), at(s, T) + d)
def sa(T0, T1, fn, cam=None, trans='cut', tdur=0.35): SH.append(Shot(T0, T1, fn, cam=cam, trans=trans, tdur=tdur))
def cut(sc, i, *parts, a=None, b=None):
    """one voice line -> several shots; part = (word | (word, n) | None, fn, cam, trans)"""
    a0, b0 = bounds(sc, i); a = a0 if a is None else a; b = b0 if b is None else b
    T = [a if p[0] is None else WF(sc, i, *(p[0] if isinstance(p[0], tuple) else (p[0],))) - 0.1 for p in parts] + [b]
    for k, p in enumerate(parts): sa(T[k], T[k + 1], p[1], p[2] if len(p) > 2 and p[2] else push(1.0, 1.08), p[3] if len(p) > 3 else 'cut', 0.5 if len(p) > 3 and p[3] in ('dip', 'fade') else 0.28)
def flash(c, k, col=(255, 255, 255)):
    if k > 0: c.img = Image.blend(c.img, Image.new('RGB', c.img.size, col), min(1, k)); c.d = ImageDraw.Draw(c.img)
def flat(fn): fn.flat = True; return fn      # keep one camera (no automatic extra angles)
def spot(c, x, y, r, a=.5, col=(255, 226, 160)): lights(c, [(x, y, r, col, a)])
def score(c, x, y, tx, k=1.0): k > .02 and (c.rect(x - 430 * k, y - 76 * k, x + 430 * k, y + 76 * k, (20, 24, 34), 8, r=16), c.text(x, y, tx, 84 * k, fill=(255, 190, 50), path=FB))
def phone_in_hand(c, x, y, s): c.rect(x - 34 * s, y - 60 * s, x + 34 * s, y + 60 * s, (40, 44, 56), 5, r=10); c.rect(x - 27 * s, y - 50 * s, x + 27 * s, y + 50 * s, (190, 224, 255), 0, r=5)
def leaves(c, t, n=16, seed=4, col=((232, 150, 50), (206, 96, 44), (240, 196, 80))):
    rng = random.Random(seed)
    for k in range(n): u = (t * rng.uniform(.06, .12) + rng.random()) % 1; x = (rng.uniform(-100, 1900) + u * 500) % 1980 - 30; y = u * 1150 - 40; a = t * 3 + k; q = mul(rng.choice(col), c.amb); c.poly([(x - 13 * math.cos(a), y - 6), (x, y - 11 * math.sin(a) - 3), (x + 13 * math.cos(a), y + 5), (x, y + 9)], q, 2)
def motes(c, t, n=26, seed=2, col=(255, 240, 200), box=(0, 0, 1920, 1000)):
    """dust in the light"""
    rng = random.Random(seed)
    for k in range(n): x = box[0] + (rng.random() * (box[2] - box[0]) + math.sin(t * .4 + k) * 40) % (box[2] - box[0]); y = box[1] + (rng.random() * (box[3] - box[1]) - t * rng.uniform(6, 18)) % (box[3] - box[1]); lights(c, [(x, y, rng.choice([5, 7, 10]), col, .55)])
# places with their light
def yd(c, m, z=1.0, cx=960, cy=540, blur=0): bgz(c, yard(m), z, cx, cy, blur, amb(m)) if z > 1 or blur else bg(c, yard(m), amb(m))
def rf(c, m='night', z=1.0, cx=960, cy=540, blur=0): bgz(c, roof(m), z, cx, cy, blur, amb(m)) if z > 1 or blur else bg(c, roof(m), amb(m))
def ar(c, night=True, z=1.0, cx=960, cy=540, blur=0): bgz(c, myroom(night), z, cx, cy, blur, amb('night') if night else amb('morning')) if z > 1 or blur else bg(c, myroom(night), amb('night') if night else amb('morning'))
def mr(c, m='night', z=1.0, cx=960, cy=540, blur=0): bgz(c, mumroom(m), z, cx, cy, blur, amb(m)) if z > 1 or blur else bg(c, mumroom(m), amb(m))
def hl(c, m='night', ajar=False, z=1.0, cx=960, cy=540, blur=0): bgz(c, hall_(m, ajar), z, cx, cy, blur, amb(m)) if z > 1 or blur else bg(c, hall_(m, ajar), amb(m))
def kt(c, m='day', messy=False, op=False, z=1.0, cx=960, cy=540, blur=0): bgz(c, kitchen(m, messy, op), z, cx, cy, blur, amb(m)) if z > 1 or blur else bg(c, kitchen(m, messy, op), amb(m))
def bk(c, z=1.0, cx=960, cy=540, blur=0): bgz(c, bakery(), z, cx, cy, blur, (255, 236, 212)) if z > 1 or blur else bg(c, bakery(), (255, 236, 212))
def bakefire(c, t): lights(c, [(400, 540, 420, (255, 150, 50), .22 + .08 * math.sin(t * 11) + .05 * math.sin(t * 23))])
def town(c, off, blur=0, m='night'):
    city(c, off, blur); c.amb = amb(m)
    if m == 'dawn': c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (255, 158, 130)), .26); c.d = ImageDraw.Draw(c.img); lights(c, [(960, 420, 900, (255, 190, 120), .35)])
def desk_(c, x, y, w=900): paste(c, tinted(('tb', w), table_(w), c.amb), x - w / 2, y)
def bedlamp(c, x=640, y=480): lights(c, [(x, y, 620, (255, 206, 130), .5)])
def dimroom(c, a=.35): dim(c, (8, 8, 26), a)
RIM = (150, 175, 255)

# ================================================================ 0. HOOK
def s01(c, t, s):
    rf(c); x = -160 + 2300 * clamp((t + .1) / 1.5); cat(c, x, 850, .7, 'run', t * 26, True, 'wide'); aibek(c, 960, 1080, 1.02, t, face="surprised"); big_text(c, 420, 420, "ЕШҚАШАН", 84, P_(s, t, WF(0, 1, "ешқашан")), fill=WHITE); big_text(c, 1500, 420, "ҰЙЫҚТАМАСАҢ?", 64, P_(s, t, WF(0, 1, "ұйықтамасаң"))); world.BUBBLES.clear()
sh(0, 1, flat(s01), cam=push(1.0, 1.1, 960, 480))
def s02a(c, t, s): bg(c, aerial()); fog(c, t, 330, 26, 5, .5)
def roofchase(c, t, s, x0=300, sp=150, face="scared", m='night'):
    rf(c, m, 1.25, 900 + t * 60, 640); x = x0 + t * sp; cat(c, x + 720 + 30 * math.sin(t * 3), 1000, .95, 'run', t * 24, True, 'wide'); aibek(c, x + 120, 1050, .8, t, face=face, arms="up", walk=t * 13)
cut(0, 2, (None, s02a, push(1.0, 1.9, 960, 540, 905, 740), 'fade'), ("Ал", lambda c, t, s: roofchase(c, t, s), push(1.0, 1.06), 'whip'))
def s03a(c, t, s): rf(c, 'night', 1.5, 1300, 420, 5); aibek(c, 960, 1130, 1.1, t, face="sad"); lights(c, [(1200, 300, 500, RIM, .2)])
def s03b(c, t, s): rf(c, 'night'); k = ease(clamp(t / s.dur)); lights(c, [(960, 640, 900, (255, 150, 110), .35 * k)]); cat(c, 1180, 846, .95, 'sit', 0, True, 'sly'); lights(c, [(1180, 700, 200, (255, 230, 150), .2)]); aibek(c, 520, 1060, .82, t, face="scared", look=(1, 0), arms="point")
def s03c(c, t, s): mr(c); sidebed(c, 480, 900, mama, t); zzz(c, 560, 560, t); lights(c, [(1200, 840, 420, RIM, .25)]); motes(c, t, 14, col=RIM)
cut(0, 3, (None, s03a, push(1.0, 1.12, 960, 470), 'cut'), ("Таң", s03b, push(1.0, 1.12, 1060, 560)), ("анаң", s03c, push(1.0, 1.3, 760, 640), 'fade'))
def s04(c, t, s):
    rf(c, 'night', 1.1, 960, 700); c.poly([(1060, 1090), (1100, 846), (1460, 846), (1420, 1090)], (16, 18, 44)); k = clamp(t / s.dur); u = clamp((k - .15) / .6); cat(c, lerp(900, 1660, u), 900 - 250 * math.sin(math.pi * u), .95, 'leap' if 0 < u < 1 else 'sit', 0, True, 'wide', rot=lerp(20, -20, u)); aibek(c, 520 + 60 * k, 1050, .9, t, face="surprised", arms="up")
sh(0, 4, flat(s04), cam=push(1.0, 1.1, 900, 560), trans='whip')
def s05(c, t, s): rays(c, -t * 3, (28, 40, 96), (38, 54, 120)); clock(c, 960, 390, .72, 4.5 - t * 9, 30 - t * 500); big_text(c, 960, 800, "11 КҮН БҰРЫН", 130, P_(s, t, LS(0, 5) + 1.0))
sh(0, 5, flat(s05), cam=push(1.0, 1.08), trans='flash')

# ================================================================ 1. NO NEED FOR IT
def bedroom(c, t, face, lamp_=True, arms="phone", glow_=True, **kw):
    ar(c, True); lamp_ and bedlamp(c, 330, 420); paste(c, tinted(('bs2',), bedside_spr(980, AQ), c.amb), 260, 460); paste(c, tinted(('lp2',), lump_spr(640, AQ, 60), c.amb), 590, 520); aibek(c, 700, 1000, .92, t, face=face, pose="sit", arms=arms, **kw); glow_ and arms == "phone" and (phone_in_hand(c, 700, 722, .7), lights(c, [(700, 640, 330, (150, 200, 255), .5)]))
def s11a(c, t, s): yd(c, 'eve'); leaves(c, t); label(c, 960, 240, "КЕШКІ САҒАТ 10", 74, bg=(40, 60, 130), sc=P_(s, t, WF(1, 1, "Кешкі")))
def game(c, t, lv=7, hud="ДЕҢГЕЙ"):
    vgrad(c, 0, 1080, (70, 170, 235), (180, 230, 250)); off = t * 520; [c.ell((k * 420 - off * .3) % 2300 - 200, 260 + (k % 3) * 50, 110, 40, WHITE) for k in range(6)]; c.rect(0, 800, 1920, 1080, (110, 190, 80)); [c.rect((k * 160 - off) % 2080 - 160, 800, (k * 160 - off) % 2080 - 80, 830, (80, 160, 60)) for k in range(13)]
    for k in range(4):
        x = (k * 620 - off) % 2480 - 200; c.rect(x, 690, x + 90, 800, (200, 120, 70), 6); [c.ell(x + 280 + j * 70, 560 - 60 * math.sin(j * 1.5), 25, 25, (255, 210, 50), 5) for j in range(3)]
    u = (t * 1.2) % 1; aibek(c, 780, 800 - 230 * math.sin(math.pi * u) * (int(t * 1.2) % 2 == 0), .34, t, face="happy", walk=t * 16, role="hero", shadow=False); label(c, 960, 180, f"{hud} {lv}", 74, bg=(220, 60, 70))
def s11b(c, t, s): ar(c, True, 1.4, 500, 500, 7); dimroom(c, .3); device(c, 960, 480, 1240, 700, lambda: game(c, t), 50); [c.ell(960 + d * 640, 610, 62, 84, SKIN, 7) for d in (-1, 1)]
cut(1, 1, (None, s11a, push(1.12, 1.0, 500, 420), 'dip'), ("Ойынның", flat(s11b), push(1.0, 1.06), 'zoom'))
def s12(c, t, s): hl(c, 'eve', True); spot(c, 960, 520, 520, .4); mama(c, 960, 1040, .98, t, face="smile", arms="point")
sh(1, 2, s12, cam=push(1.05, 1.2, 1000, 500))
sh(1, 3, lambda c, t, s: bedroom(c, t, "smile"), cam=push(1.25, 1.38, 700, 600))
def s14a(c, t, s): bedroom(c, t, "cool"); [label(c, 1330, 300 + j * 130, x, 60, bg=(60, 110, 190), sc=P_(s, t, LS(1, 4) + .4 + j * .65)) for j, x in enumerate(("1. «Тағы 5 минут!»", "2. «Тағы 5 минут!»", "3. «Тағы 5 минут!»"))]
def s14b(c, t, s):
    ar(c, True, 1.5, 600, 500, 8); dimroom(c, .35)
    def scr(): vgrad(c, 0, 1080, (250, 250, 253), (226, 232, 246)); c.rect(560, 120, 1360, 230, (60, 110, 200)); c.text(960, 176, "БІЛЕСІҢ БЕ?", 58, WHITE, path=FB); c.text(960, 420, "1/3", 230, fill=(220, 50, 60), path=FB); c.text(960, 600, "өміріңнің үштен бірі", 52, fill=OUT, path=FB); c.text(960, 670, "ұйқыда өтеді", 52, fill=OUT, path=FB); [c.rect(660 + k * 205, 760, 850 + k * 205, 820, (60, 90, 180) if k == 0 else (244, 196, 70), 5, r=14) for k in range(3)]
    device(c, 960, 490, 700, 880, scr, 60)
def s14c(c, t, s):
    k = clamp(t / (s.dur - .4)); mr(c, 'night') if False else None; topbed(c, 'aibek', t, 'sleep', beard=((236, 236, 236) if k > .75 else (150, 140, 130) if k > .5 else False)); zzz(c, 1120, 330, t); label(c, 420, 420, f"{int(lerp(7, 75, k))} жас", 74, bg=(40, 60, 130)); label(c, 1530, 420, f"ұйқы: {int(lerp(2, 25, k))} жыл", 62, bg=(214, 50, 60), sc=P_(s, t, WF(1, 4, "жиырма")))
cut(1, 4, (None, flat(s14a), push(1.0, 1.08, 900, 560)), ("Сосын", lambda c, t, s: bedroom(c, t, "surprised" if t > .8 else "think"), push(1.35, 1.45, 700, 600)), ("Адам", flat(s14b), push(1.0, 1.06), 'zoom'), ("Жетпіс", flat(s14c), push(1.0, 1.1, 960, 480), 'fade'))
def s15(c, t, s): ar(c, True); bedlamp(c, 960, 420); aibek(c, 760, 1060, .98, t, face="surprised" if t < 1.6 else "happy", arms="up" if t < 1.6 else "shrug"); T = WF(1, 5, "Сонша"); [(paste(c, im, x - 60, y - 60 + 8 * math.sin(t * 3 + x)) if False else thing(c, k_, x, y + 8 * math.sin(t * 3 + x), P_(s, t, T + j * .35))) for j, (k_, x, y) in enumerate((("ball", 1290, 330), ("game", 1560, 300), ("moon", 1420, 560)))]
def thing(c, k, x, y, u):
    if u < .05: return
    c.ell(x, y, 110 * u, 110 * u, (250, 250, 255), 6)
    if k == "ball": ball(c, x, y, 62 * u, .1)
    if k == "game": c.rect(x - 70 * u, y - 40 * u, x + 70 * u, y + 40 * u, (70, 80, 110), 6, r=36 * u); c.rect(x - 48 * u, y - 7 * u, x - 16 * u, y + 7 * u, WHITE); c.rect(x - 39 * u, y - 16 * u, x - 25 * u, y + 16 * u, WHITE); c.ell(x + 28 * u, y + 8 * u, 10 * u, 10 * u, (240, 80, 80)); c.ell(x + 48 * u, y - 10 * u, 10 * u, 10 * u, (90, 210, 120))
    if k == "moon": im = scaled(('mn', round(u, 1)), moon_spr(SS), .24 * round(u, 1)); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
sh(1, 5, flat(s15), cam=push(1.0, 1.08, 960, 520))
def s16(c, t, s): ar(c, True); bedlamp(c, 330, 420); lights(c, [(1375, 420, 420, RIM, .4)]); aibek(c, 760, 1050, .92, t, face="think", look=(1, 0)); waves(c, 1375, 480, (t * .7) % 1.2, (230, 236, 255))
sh(1, 6, s16, cam=push(1.0, 1.25, 1160, 500))
def collector(c, t, face="smile", x=880, walk=False, arms="down"): yd(c, 'eve'); cart(c, x + 480, 990, .84); eskishi(c, x, 1010, .84, t, face=face, arms=arms, walk=t * 5 if walk else None); leaves(c, t, 10)
sh(1, 7, flat(lambda c, t, s: collector(c, t, x=lerp(560, 900, ease(clamp(t / 2.2))), walk=t < 2.2)), cam=push(1.0, 1.16, 1100, 640))
sh(1, 8, lambda c, t, s: atwindow(c, t, face="smile" if t > 1.0 else "think", look=(-1, 1) if t > 1 else (0, 0)), cam=push(1.0, 1.15, 960, 520))
cut(1, 9, (None, lambda c, t, s: atwindow(c, t, face="happy", arms="wave"), push(1.1, 1.2, 960, 480)), ("Маған", lambda c, t, s: atwindow(c, t, face="cool"), push(1.3, 1.45, 950, 520)))
def s110a(c, t, s): yd(c, 'eve', 1.6, 1250, 520, 5); eskishi(c, 960, 1180, 1.16, t, face="think", look=(0, -1)); lights(c, [(1240, 200, 700, (255, 220, 140), .3)])
def s110b(c, t, s): yd(c, 'eve', 1.8, 1300, 560, 8); spot(c, 960, 480, 560, .5); k = ease(clamp(t / .5)); bell_(c, 960, lerp(1100, 500, k), 1.3, 14 * math.sin(t * 9) * math.exp(-t)); thumbhand(c, 960, lerp(1260, 700, k))
def thumbhand(c, x, y): c.poly([(x - 90, y + 60), (x + 110, y + 60), (x + 170, y + 520), (x - 130, y + 520)], mul((86, 98, 78), c.amb), 8); c.line([(x - 104, y + 130), (x + 124, y + 130)], mul((230, 180, 40), c.amb), 12); c.ell(x, y + 10, 120, 84, mul(SKIN, c.amb), 8); [c.ell(x - 84 + j * 54, y - 46, 31, 50, mul(SKIN, c.amb), 7) for j in range(4)]
def s110c(c, t, s): yd(c, 'eve'); k = clamp(t / .75); eskishi(c, 1300, 1020, .8, t, face="think", arms="up" if t < .5 else "down"); cart(c, 1640, 1000, .8); x, y = lerp(1200, 300, k), lerp(560, 250, k) - 260 * math.sin(math.pi * k); [spot(c, lerp(1200, 300, k - j * .05), lerp(560, 250, k - j * .05) - 260 * math.sin(math.pi * (k - j * .05)), 60, .5) for j in range(1, 6) if k - j * .05 > 0]; bell_(c, x, y, .5, t * 700)
cut(1, 10, (None, s110a, push(1.0, 1.1, 960, 440)), ("Арбасынан", s110b, push(1.0, 1.1, 960, 540)), ("саған", flat(s110c), push(1.0, 1.05), 'whip'))
def s111a(c, t, s): yd(c, 'eve', 1.5, 1300, 540, 5); eskishi(c, 960, 1130, 1.08, t, face="smile"); lights(c, [(1350, 160, 700, (255, 220, 140), .3)])
def s111b(c, t, s): yd(c, 'eve', 1.7, 1200, 460, 6); eskishi(c, 620, 1150, 1.1, t, face="think"); k = P_(s, t, WF(1, 11, "он") - .05); big_text(c, 1340, 380, "11-ТАҢ", 170, k, fill=(255, 90, 80)); label(c, 1340, 540, "соңғы мерзім", 60, bg=(30, 34, 60), sc=k)
cut(1, 11, (None, s111a, push(1.0, 1.12, 960, 460)), ("Ойың", lambda c, t, s: collector(c, t, "smile", 760, arms="point"), push(1.15, 1.25, 960, 640)), ("Бірақ", flat(s111b), push(1.0, 1.06)))
def s112a(c, t, s): atwindow(c, t, face="happy", arms="phone"); k = ease(clamp(t / .3)); bell_(c, 930, lerp(100, 800, k), .55, 20 * math.sin(t * 16) * math.exp(-t * 1.5)); on(s, t, LS(1, 12) + .3) and waves(c, 930, 800, t - .3)
def s112b(c, t, s): yd(c, 'eve'); fog(c, t, 700, 50, 3, .75); leaves(c, t * 1.6, 24)
cut(1, 12, (None, flat(s112a), push(1.05, 1.2, 940, 620)), ("Төмен", s112b, push(1.25, 1.0, 1300, 700), 'fade'), ("арба", lambda c, t, s: atwindow(c, t, face="surprised", look=(0, 1)), push(1.2, 1.35, 950, 500)))

# ================================================================ 2. THE FIRST NIGHT
def s21a(c, t, s): topbed(c, 'aibek', t, "cool" if not on(s, t, WF(2, 1, "Көзіңді")) else "sleep")
def s21b(c, t, s): topbed(c, 'aibek', t, "surprised", look=(math.sin(t * 2), 0)); clock(c, 330, 300, .42, 0, 40 + t * 3)
def s21c(c, t, s):
    bg(c, meadow(), amb('eve')); n = int(lerp(1, 3400, clamp((t - .2) / (s.dur - .8)) ** 2))
    for j in range(4): u = (t * .55 + j / 4) % 1; x = lerp(-150, 2050, u); d = clamp(1 - abs(x - 1480) / 330); sheepy(c, x, 940 - 210 * math.sin(d * math.pi / 2) ** 1.4, .95, rot=(18 if x < 1480 else -18) * (d if 0 < d < .9 else 0))
    big_text(c, 520, 300, f"{n:,}".replace(",", " "), 150, 1.0); c.text(520, 410, "қой", 70, fill=WHITE, stroke=6, path=FB)
def s21d(c, t, s): bg(c, meadow(), amb('eve')); [sheepy(c, x, y, z, True, f) for x, y, z, f in ((300, 840, .8, 0), (1500, 830, .8, 1), (640, 930, .95, 1), (1250, 950, 1.0, 0), (330, 1050, 1.05, 0))]; aibek(c, 940, 1000, .7, t, face="think", arms="phone", look=(1, 1)); im = scaled(('qs', 1), quilt(AQ), .24); paste(c, im, 1150, 850); [zzz(c, x, y, t + x, .8) for x, y in ((420, 740), (1380, 720), (560, 830))]
cut(2, 1, (None, flat(s21a), push(1.0, 1.12, 960, 420), 'dip'), ("Ештеңе", flat(s21b), push(1.35, 1.5, 960, 340)), ("Қой", flat(s21c), push(1.0, 1.05), 'fade'), ("қойлардың", flat(s21d), push(1.0, 1.12, 960, 700)))
def s22a(c, t, s): ar(c, True); lights(c, [(1375, 420, 560, RIM, .4)]); sidebed_empty(c, 380); aibek(c, 960, 1050, .98, t, face="cool", arms="hips")
def sidebed_empty(c, x, y=930, made=True, col=AQ): paste(c, tinted(('bs2',), bedside_spr(980, AQ), c.amb), x - 40, y - 440); im = tinted(('lp3', made), lump_spr(640, col, 26 if made else 80), c.amb); paste(c, im, x + (250 if made else 330), y - 412)
def s22b(c, t, s): ar(c, True, 1.25, 1250, 420, 3); y = 1000 - 70 * abs(math.sin(t * 3)); lights(c, [(960, 480, 620, (180, 200, 255), .4)]); aibek(c, 960, y, .96, t, face="happy", arms="up"); [star_x(c, 960 + 460 * math.cos(k * 1.05 + t * .6), 480 + 300 * math.sin(k * 1.05 + t * .6), 24 + 9 * math.sin(t * 5 + k), (255, 236, 140), 4, 3) for k in range(6)]
cut(2, 2, (None, s22a, push(1.1, 1.2, 960, 480)), ("Денең", s22b, push(1.0, 1.08)))
cut(2, 3, (None, lambda c, t, s: (ar(c, True, 1.4, 1350, 420, 5), lights(c, [(1300, 400, 560, RIM, .3)]), aibek(c, 960, 1120, 1.1, t, face="surprised")), push(1.0, 1.08, 960, 450)), ("Ура", lambda c, t, s: s22b(c, t + .3, s), push(1.05, 1.0)))
def s24a(c, t, s): ar(c, True); dimroom(c, .3); k = ease(clamp((t - .3) / 1.0)); w = 300 * k; c.rect(130, 160, 470, 850, (60, 50, 60), 8); k > .02 and (c.rect(150, 176, 150 + w, 846, (255, 222, 150)), c.poly([(150, 846), (150 + w, 846), (420 + w * 2.2, 1080), (240, 1080)], (150, 120, 110)), lights(c, [(150 + w / 2, 520, 560, (255, 214, 140), .5 * k)])); door_(c, 150 + w, 176, 450, 846)
def door_(c, x0, y0, x1, y1): c.rect(x0, y0, x1, y1, (96, 66, 58), 6); c.ell(x0 + 26, (y0 + y1) / 2, 11, 11, (220, 190, 120), 3)
def s24b(c, t, s): q = t > .35; topbed(c, 'aibek', t, "sleep" if q else "surprised", cover=.62)
cut(2, 4, (None, flat(s24a), push(1.0, 1.25, 420, 520)), ("Сен", flat(s24b), push(1.3, 1.42, 960, 360)))
def cover_night(c, t, k, mx, face="smile", walk=None, arms="down", kiss=0, who='aibek'):
    ar(c, True); lights(c, [(1375, 420, 500, RIM, .3), (60, 540, 620, (255, 214, 140), .28)]); sidebed(c, 760, 960, aibek, t, 'sleep', col=AQ, cover=lerp(.55, 1, k)); mama(c, mx, 1040, .88, t, face=face, arms=arms, walk=walk)
def s25a(c, t, s): cover_night(c, t, ease(clamp((t - 1.0) / 1.0)), lerp(260, 640, ease(clamp(t / 1.0))), walk=t * 6 if t < 1 else None, arms="point" if t > 1 else "down")
def s25b(c, t, s): topbed(c, 'aibek', t, "sleep" if t < .9 else "cool", look=(-1, 0)); clock(c, 330, 300, .42, 2, 0, t * 6)
def s25c(c, t, s): hl(c, 'night'); lights(c, [(1550, 300, 600, RIM, .2)]); mama(c, lerp(900, 1240, clamp(t / s.dur)), 1040, .92, t, face="sleep" if (t * 1.2) % 2 < .6 else "sad", walk=t * 4.5)
def s25d(c, t, s): ar(c, True); lights(c, [(1375, 420, 520, RIM, .35)]); sidebed_empty(c, 380, 930, False); aibek(c, 860, 960, .92, t, face="happy", pose="sit", arms="up"); label(c, 1380, 860, "02:00 → 07:00  бос уақыт!", 56, bg=(40, 120, 80), sc=P_(s, t, WF(2, 5, "Алда") + .3))
cut(2, 5, (None, flat(s25a), push(1.0, 1.14, 960, 640), 'fade'), ("Сағат", flat(s25b), push(1.15, 1.25, 860, 360)), ("Ол", flat(s25c), push(1.05, 1.18, 1100, 500)), ("Сен", lambda c, t, s: topbed(c, 'aibek', t, "think"), push(1.4, 1.5, 960, 340)), ("Алда", flat(s25d), push(1.0, 1.08, 960, 560)))
def deskscene(c, t, face="think", n=3, m=True, papers=()):
    ar(c, m, 1.2, 1300, 460, 3); lights(c, [(1420, 520, 640, (255, 214, 140), .55)]); aibek(c, 880, 1130, 1.02, t, face=face, arms="phone"); desk_(c, 960, 830, 1700); [c.poly([(1180 + (j % 2) * 8, 800 - j * 26), (1400 + (j % 2) * 8, 800 - j * 26), (1420 + (j % 2) * 8, 826 - j * 26), (1170 + (j % 2) * 8, 826 - j * 26)], [(200, 80, 70), (70, 120, 190), (80, 160, 100), (230, 180, 70), (140, 90, 170)][j % 5], 5) for j in range(n)]; c.poly([(720, 846), (1040, 846), (1070, 900), (690, 900)], (250, 250, 244), 5); [c.line([(730 + j * 4, 862 + j * 12), (1030 - (t * 90 + j * 50) % 90, 862 + j * 12)], (90, 110, 170), 4) for j in range(3)]
    c.line([(1560, 830), (1560, 660), (1500, 560)], INK, 16); c.line([(1560, 830), (1560, 660), (1500, 560)], (70, 110, 150), 9); c.poly([(1430, 590), (1470, 520), (1540, 530), (1550, 610)], (70, 110, 150), 6); c.rect(1500, 820, 1620, 842, (70, 110, 150), 5, r=8); lights(c, [(1480, 620, 260, (255, 236, 170), .7)])
def s26a(c, t, s): deskscene(c, t, "cool", 2 + int(t * 3)); tick(c, 1300, 420, 70, P_(s, t, WF(2, 6, "бітірдің")))
def s26c(c, t, s): kt(c, 'night', False, True); n = min(6, 1 + int(max(0, t) / (s.dur / 6.4))); aibek(c, 760 + 40 * math.sin(n * 2.4), 1050, .9, t, face=("smile", "think", "cool", "think", "sad", "surprised")[n - 1], look=(-1, 0)); lights(c, [(310, 500, 700, (210, 236, 255), .3)]); label(c, 1330, 460, f"{n}-рет", 120, bg=(60, 110, 190))
def s26d(c, t, s):
    use(c, _inside()); c.amb = None; aibek(c, 960, 1240, 1.16, t, face="sad" if t > .9 else "think", look=(0, 0), shadow=False); [c.rect(300, y, 1620, y + 16, (190, 214, 226), 4) for y in (250,)]
    samsa(c, 480, 240, .7) if False else c.rect(420, 110, 540, 246, (250, 250, 250), 6, r=8); c.text(480, 180, "СҮТ", 38, fill=(60, 110, 190), path=FB); c.ell(1400, 200, 48, 46, (210, 60, 50), 6); c.rect(1190, 170, 1300, 246, (246, 220, 120), 6)
@disk
def _inside(): A = base(full([(0, (236, 246, 252)), (1, (176, 206, 224))])); A.box(180, -60, 1740, 1200, ((240, 248, 254), (196, 220, 234)), 40, 6, 40); A.solid([(330, 60), (1590, 60), (1590, 1200), (330, 1200)], ((70, 80, 130), (50, 54, 96)), 8, ow=5); A.glow(960, 60, 700, (240, 250, 255), .7); return rgb(A)
cut(2, 6, (None, s26a, push(1.0, 1.12, 980, 560)), ("Ойынның", flat(lambda c, t, s: (ar(c, True, 1.4, 500, 500, 7), dimroom(c, .3), device(c, 960, 480, 1240, 700, lambda: game(c, t + 3, 7 + min(3, int(t / .8))), 50), [c.ell(960 + d * 640, 610, 62, 84, SKIN, 7) for d in (-1, 1)])), push(1.0, 1.05), 'whip'), ("Тоңазытқышқа", flat(s26c), push(1.0, 1.08)), ("Оның", flat(s26d), push(1.0, 1.1, 960, 500)))
def shout(c, t, s, m='morning'): hl(c, m); lights(c, [(300, 300, 900, (255, 220, 160), .3)]); mama(c, 960, 1050, 1.0, t, face="surprised", arms="up" if t < 1.6 else "point"); [c.d.arc([v * SS for v in (960 - r, 330 - r, 960 + r, 330 + r)], a, a + 50, fill=(255, 240, 200), width=int(9 * SS)) for j in range(3) for a in (-25, 155) for r in (230 + j * 70 + 30 * math.sin(t * 14),)] if t < 1.5 else None
sh(2, 7, flat(shout), cam=shake(push(1.1, 1.2, 960, 480), 3), trans='flash')
def s28(c, t, s, face="happy", arms="down"): ar(c, False); motes(c, t, 18); sidebed_empty(c, 420); aibek(c, 820, 990, .92, t, face=face, pose="sit", arms=arms)
sh(2, 8, s28, cam=push(1.15, 1.25, 860, 600))
def s29a(c, t, s): hl(c, 'morning', False, 1.2, 960, 480, 2); mama(c, 960, 1080, 1.02, t if t < .8 else .8, face="surprised")
def s29c(c, t, s): ar(c, False, 1.2, 700, 480, 3); motes(c, t, 12); aibek(c, 1080, 1110, 1.0, t, face="smile"); mama(c, 640, 1090, 1.06, t, face="think", arms="point", look=(1, 0)); c.ell(925, 455, 24, 22, SKIN, 6) if False else None; k = P_(s, t, WF(2, 9, "Қызуың") - .2); k and label(c, 1480, 330, "36,6° ✓".replace(" ✓", ""), 96, bg=(50, 160, 90), sc=k)
cut(2, 9, (None, s29a, push(1.05, 1.18, 960, 460)), ("Сен", s28, push(1.0, 1.12, 860, 600)), ("Ол", flat(s29c), push(1.05, 1.15, 900, 520)))

# ================================================================ 3. KING OF THE NIGHT
def s31a(c, t, s): town(c, 900); paste(c, scaled(('sv', int(t) % 3), P.light_spr(int(t) % 3), .8), 1480, 850 - 550 * .8); aibek(c, 860, 1040, .74, t, face="cool", arms="hips")
def s31b(c, t, s):
    town(c, 1500 + t * 120); aibek(c, 620, 1050, .86, t, face="happy", walk=t * 7); [(label(c, 1330, 250 + j * 130, w, 70, bg=(40, 66, 140), sc=P_(s, t, WF(3, 1, k)))) for j, (w, k) in enumerate((("КЕЗЕК ЖОҚ", "Кезек"), ("КЕПТЕЛІС ЖОҚ", "кептеліс"), ("«БОЛМАЙДЫ» ЖОҚ", "«болмайды»")))]
cut(3, 1, (None, flat(s31a), push(1.25, 1.0, 860, 620), 'dip'), ("Кезек", flat(s31b), push(1.0, 1.06)))
def pitch(c, t, bell=False): yd(c, 'night'); g = goal_spr(); im = scaled(('gl', 1), tinted('gl', g, (196, 200, 236)), .62); paste(c, im, 1130 - 310, 905 - 310); lights(c, [(1396, 330, 460, (255, 222, 140), .25)])
def s32a(c, t, s): pitch(c, t); cat(c, 1130, 900, .72, 'goal', t * 4); ball(c, 640, 985, 36, .1, 1015); aibek(c, 480, 1040, .86, t, face="cool", arms="hips")
def s32b(c, t, s): pitch(c, t); u = (t / 1.0) % 1; k = clamp(u / .45); d = [-150, 140, -110, 160][int(t) % 4]; cat(c, 1130 + d * k * .8, 900 - 60 * math.sin(math.pi * k), .72, 'goal', t * 6, mood='wide', shadow=False); u < .45 and ball(c, lerp(660, 1130 + d, k), lerp(985, 760, k), 36 - 8 * k, t * 3); u >= .45 and ball(c, lerp(1130 + d, 700, (u - .45) / .55), 760 + 240 * ((u - .45) / .55) ** 2, 30, t * 3); aibek(c, 480, 1040, .86, t, face="surprised" if u > .45 else "angry", walk=1.4 if u < .2 else None)
def s32c(c, t, s): yd(c, 'night', 1.3, 1100, 500, 4); cat(c, 1330, 1020, 1.35, 'sit', 0, False, 'sly'); aibek(c, 540, 1060, .92, t, face="sad"); score(c, 1330, 190, "МЫСЫҚ 14 : 2 СЕН", P_(s, t, WF(3, 2, "Есеп")))
cut(3, 2, (None, flat(s32a), push(1.0, 1.1, 900, 620)), ("Қақпада", flat(s32b), push(1.08, 1.16, 960, 640)), ("Есеп", flat(s32c), push(1.0, 1.06), 'whip'))
def s33a(c, t, s): yd(c, 'night', 1.5, 700, 700, 3); dim(c, (3, 4, 16), .72); b = (t % 2.2) < .12; [(c.ell(960 + d * 58, 560, 30, 26 if not b else 3, (206, 240, 110)), c.ell(960 + d * 58, 560, 9, 22 if not b else 2, INK), lights(c, [(960 + d * 58, 560, 100, (200, 240, 120), .35)])) for d in (-1, 1)]
def s33b(c, t, s): yd(c, 'night', 1.8, 1100, 560, 8); on_ = on(s, t, WF(3, 3, "тағып")); paste(c, catface('sly' if not on_ else 'wide', on_), 460, 90); k = ease(clamp((t - .3) / (at(s, WF(3, 3, "тағып")) - .3))); on_ or bell_(c, lerp(1560, 1010, k), lerp(980, 900, k), .5, 10 * math.sin(t * 8))
def s33c(c, t, s): yd(c, 'night', 1.2, 1050, 640, 2); T = WF(3, 3, "Дың"); cat(c, 1130, 1000, 1.25, 'goal', t * 5, True, 'wide'); waves(c, 1130, 780, clamp((t - at(s, T)) * .9), n=4); aibek(c, 520, 1060, .94, t, face="happy", arms="point"); big_text(c, 1400, 330, "ДЫҢ-ДЫҢ!", 104, P_(s, t, T))
def s33d(c, t, s): yd(c, 'night', 2.0, 1130, 560, 12); dim(c, (6, 8, 30), .35); spot(c, 960, 400, 640, .6); bell_(c, 960, 370, 1.35, 9 * math.sin(t * 5)); label(c, 960, 770, "ЕСІҢДЕ САҚТА!", 88, bg=(206, 40, 46), sc=P_(s, t, WF(3, 3, "Осы")))
cut(3, 3, (None, flat(s33a), push(1.0, 1.2, 960, 560), 'fade'), ("Сен", flat(s33b), push(1.0, 1.08, 960, 560)), ("Дың", flat(s33c), push(1.0, 1.08)), ("Осы", flat(s33d), push(1.0, 1.12, 960, 480)))
def s34a(c, t, s): town(c, 2050 + t * 40); aibek(c, 700, 1040, .72, t, face="think", walk=t * 6, look=(1, 0)); lights(c, [(1500, 800, 520, (255, 200, 110), .4)])
def bakework(c, t, n=6): bk(c); bakefire(c, t); baker(c, 860, 1040, .92, t, face="happy", arms="phone"); desk_(c, 1120, 870, 1300); [(loaf(c, 700 + j * 150, 880, 1.0, j % 2), steam(c, 700 + j * 150, 820, t + j)) for j in range(n)]
def s34b(c, t, s): bakework(c, t); k = clamp((t - .3) / (s.dur - .8)); label(c, 1480, 690, f"{int(800 * k)} НАН", 110, bg=(190, 90, 40), sc=P_(s, t, WF(3, 4, "таң")))
cut(3, 4, (None, flat(s34a), push(1.0, 1.1, 860, 640), 'whip'), ("Наубайшы", flat(s34b), push(1.0, 1.08), 'fade'))
def talk2(c, t, a, b, fa="smile", fb="smile", z=1.15): bk(c, z, 960, 500, 2); lights(c, [(300, 560, 520, (255, 150, 60), .3)]); a and baker(c, 640, 1080, 1.0, t, face=fa); b and aibek(c, 1300, 1080, .9, t, face=fb, look=(-1, 0))
sh(3, 5, lambda c, t, s: talk2(c, t, 1, 1, "smile", "surprised"), cam=push(1.0, 1.1, 860, 500))
sh(3, 6, lambda c, t, s: (bk(c, 1.5, 1400, 460, 5), aibek(c, 960, 1120, 1.08, t, face="think")), cam=push(1.0, 1.05, 960, 460))
sh(3, 7, lambda c, t, s: (bk(c, 1.4, 500, 480, 4), lights(c, [(260, 560, 640, (255, 150, 60), .35)]), baker(c, 960, 1120, 1.08, t, face="smile", arms="phone"), loaf(c, 960, 640, 1.5), steam(c, 960, 560, t)), cam=push(1.0, 1.1, 960, 500))
def s38a(c, t, s): town(c, 700 + t * 30); x = 760; sweeper(c, x, 1030, .84, t, face="smile", arms="point"); [c.ell(x + 250 + j * 24 + 6 * math.sin(t * 30 + j), 520 + (j * .32) ** 2 * 11, 7 + j * .5, 6, (190, 220, 250)) for j in range(26)]; c.line([(x + 170, 560), (x + 262, 514)], INK, 24); c.line([(x + 170, 560), (x + 262, 514)], (90, 130, 170), 14); c.ell(1420, 1040, 260, 16, (110, 130, 190)); lights(c, [(1420, 1030, 260, (255, 210, 130), .25)])
def s38b(c, t, s): town(c, 2300); taxi(c, 1130, 1010, .92, t, .3); taxist(c, 560, 1030, .84, t, face="think", arms="think"); u = (t * .5) % 1; thought(c, 420, 210, "ұшақ... кетіп қалды ма?", 34, P_(s, t, WF(3, 8, "ұшаққа")), tail=(.4, 1))
def s38c(c, t, s): yd(c, 'dawn'); motes(c, t, 16); [loaf(c, 960 + j * 90, 900, .8, j % 2) for j in range(3)]; loaf(c, 1050, 862, .8); taxi(c, 1560, 960, .6, t); sweeper(c, 260, 980, .62, t, face="happy", arms="wave"); baker(c, 560, 990, .64, t, face="happy", arms="wave")
def s38d(c, t, s): yd(c, 'dawn', 1.35, 1000, 460, 3); lights(c, [(1100, 420, 700, (255, 210, 140), .35)]); aibek(c, 960, 1100, 1.04, t, face="smile", arms="phone"); loaf(c, 960, 650, 1.1); steam(c, 960, 580, t)
cut(3, 8, (None, flat(s38a), push(1.0, 1.08), 'whip'), ("Такси", flat(s38b), push(1.0, 1.08, 960, 580), 'whip'), ("Сен", flat(s38c), push(1.08, 1.0), 'fade'), ("Енді", s38d, push(1.0, 1.1, 960, 480)))
def s39a(c, t, s): hl(c, 'night'); aibek(c, lerp(240, 560, ease(clamp(t / 1.4))), 1040, .88, t, face="smile", walk=t * 7 if t < 1.4 else None, look=(1, 0)); zzz(c, 980, 430, t, .9); c.rect(800, 776, 1120, 784, (90, 90, 130))
def s39b(c, t, s): topbed(c, 'aibek', t, "think", cover=.35, look=(-1, 0)); label(c, 400, 300, "1-түн: келді", 52, bg=(50, 150, 90), sc=P_(s, t, LS(3, 9) + 3)) if False else None
def s39c(c, t, s): hl(c, 'night', False, 1.3, 960, 460, 1); zzz(c, 1000, 400, t); aibek(c, 520, 1080, 1.0, t, face="think" if not on(s, t, WF(3, 9, "Бірақ")) else "cool", look=(1, 0))
cut(3, 9, (None, flat(s39a), push(1.0, 1.15, 820, 560), 'fade'), ("Кеше", flat(s39b), push(1.05, 1.2, 960, 420)), ("Сен", s39c, push(1.0, 1.1, 760, 500)))

# ================================================================ 4. SOMETHING IS WRONG
KF = {}
def kor(c, x, y, tx, size, col=(255, 255, 255), a=1.0):
    k = int(size * SS)
    if k < 6: return
    f = KF.setdefault(k, ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', k)); c.d.text((x * SS, y * SS), tx, font=f, fill=col, anchor='mm', stroke_width=int(4 * SS), stroke_fill=(40, 44, 70))
KW = ("안녕", "학교", "친구", "고양이", "사랑", "물", "빵", "꿈", "밤", "하늘", "책", "별")
def s41a(c, t, s): deskscene(c, t, "cool", 5); [kor(c, (180, 420, 660, 1280, 1520, 1760)[j % 6], 170 + (j // 6) * 130 + 8 * math.sin(t * 3 + j), w, 62 * P_(s, t, LS(4, 1) + .9 + j * .2), [(255, 226, 120), (160, 220, 255), (255, 180, 200)][j % 3]) for j, w in enumerate(KW)]; label(c, 1500, 470, f"{int(500 * clamp((t - 1) / 2.6))} сөз", 76, bg=(50, 150, 90), sc=P_(s, t, WF(4, 1, "бес")))
def yardschool(c, t, fa, fd, z=1.0, aarm="down", darm="down", cx=960): (bg(c, school_yard(), None) if z == 1 else bgz(c, school_yard(), z, cx, 480, 3)); aibek(c, 640, 1050, .94, t, face=fa, arms=aarm, look=(1, 0)); dauren(c, 1260, 1050, .92, t, face=fd, arms=darm, look=(-1, 0))
cut(4, 1, (None, flat(s41a), push(1.0, 1.08, 960, 500), 'dip'), ("Таңертең", lambda c, t, s: yardschool(c, t, "cool", "surprised", aarm="hips"), push(1.0, 1.1, 960, 560), 'fade'))
sh(4, 2, lambda c, t, s: yardschool(c, t, "cool", "happy", 1.3), cam=push(1.1, 1.18, 1120, 520))
def s43(c, t, s): bgz(c, school_yard(), 1.6, 700, 420, 6); aibek(c, 960, 1130, 1.08, t, face="think" if t < 2 else "surprised", arms="think", look=(math.sin(t * 3), 0)); [c.text(960 + d * (330 + 40 * j), 260 + j * 170 + 10 * math.sin(t * 4 + j), "?", 130 * P_(s, t, LS(4, 3) + .4 + j * .5 + (d > 0) * .25), fill=(255, 214, 40), stroke=9, path=FB) for d in (-1, 1) for j in range(3)]
sh(4, 3, s43, cam=push(1.0, 1.1, 960, 460))
def s44a(c, t, s): bgz(c, school_yard(), 1.4, 900, 400, 5); aibek(c, 960, 1130, 1.04, t, face="surprised", look=(0, -1), arms="up"); [kor(c, 960 + math.cos(j * .52 + 3.4) * (180 + 620 * u), 330 + math.sin(j * .52 + 3.4) * (120 + 520 * u) - 60 * u, w, 70, [(255, 226, 120), (160, 220, 255), (255, 180, 200)][j % 3]) for j, w in enumerate(KW) for u in (clamp(t / 1.5),)]
def librarian(c, x, y, s, t, face="smile", arms="down", **kw): c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(90, 70, 130), chapan=(120, 84, 150), pants=(60, 50, 80), ornament=False, glasses=True, hair=(230, 226, 236), mustache=(230, 226, 236), **kw)
def s44b(c, t, s): bg(c, brainlib(False)); moonwin(c); u = (t * .8) % 1; librarian(c, 960, 1020, .78, t, face="happy", arms="up"); c.rect(960 - 70, 330 - 20 * math.sin(t * 9) - 60, 960 + 70, 330 - 20 * math.sin(t * 9), (60, 110, 180), 6, r=6); label(c, 960, 130, "ТҮНДЕ: реттеу + бекіту", 60, bg=(90, 50, 110), sc=P_(s, t, WF(4, 4, "реттеп") - .6))
def moonwin(c): lights(c, [(960, 260, 420, (200, 200, 255), .35)])
def s44c(c, t, s): bg(c, brainlib(True)); [c.rect(x - 50, y, x + 50, y + 26, col, 5, r=4) for j, (x, col) in enumerate(((820, (200, 70, 60)), (1000, (60, 110, 180)), (1130, (230, 180, 70)), (900, (70, 150, 90)))) for y in ((-60 + (t * 900 + j * 330) % 1000),)]; librarian(c, 960, 1040, .74, t, face="sleep", pose="sit"); T = .3; k = P_(s, t, s.start + T); k and (c.rect(960 - 330 * k, 200 - 80 * k, 960 + 330 * k, 200 + 90 * k, (252, 248, 232), 7, r=10), c.text(960, 170, "ҰЙҚЫ ЖОҚ,", 62 * k, fill=(200, 50, 60), path=FB), c.text(960, 240, "ЖҰМЫС ЖОҚ", 62 * k, fill=(200, 50, 60), path=FB))
def s44d(c, t, s):
    ar(c, True, 1.4, 600, 460, 8); dimroom(c, .4); k = P_(s, t, s.start + .05); T = WF(4, 4, "баспадың")
    def scr(): vgrad(c, 0, 1080, (250, 250, 253), (228, 232, 244)); c.text(960, 300, "500 сөзді сақтау керек пе?", 62, fill=OUT, path=FB); c.rect(620, 470, 930, 610, (60, 180, 100), 7, r=40); c.text(775, 540, "САҚТАУ", 56, fill=WHITE, path=FB); d = 8 * on(s, t, T); c.rect(990, 470 + d, 1300, 610 + d, (214, 60, 60), 7, r=40); c.text(1145, 540 + d, "ЖОЙЫЛДЫ" if d else "ЖОЮ", 42, fill=WHITE, path=FB)
    device(c, 960, 480, 1000, 640, scr, 40); u = ease(clamp((t - .3) / max(.2, at(s, T) - .3))); x, y = lerp(700, 1150, u), lerp(760, 560, u); c.poly([(x, y), (x, y + 92), (x + 24, y + 70), (x + 42, y + 108), (x + 60, y + 100), (x + 44, y + 62), (x + 74, y + 60)], WHITE, 6)
cut(4, 4, (None, flat(s44a), push(1.0, 1.06), 'whip'), ("Себебі", flat(s44b), push(1.0, 1.08), 'zoom'), ("Сен", flat(s44c), push(1.0, 1.08), 'whip'), ("Бірақ", flat(s44d), push(1.0, 1.05)))
def mark(c, y, tx, col, k=1, dy=0): k > .02 and (c.line([(880, y), (1060, y)], col, 9), label(c, 1060 + 230 * k, y + dy, tx, 44, bg=col, sc=k))
def s45a(c, t, s): bg(c, jamb_(), amb('morning')); motes(c, t, 12); aibek(c, 640, 1040, .92, t, face="cool"); y = 1040 - 846 * .92; c.line([(520, y), (1050, y)], (90, 90, 100), 10); mark(c, y, "АЙБЕК", (9, 142, 149))
def s45b(c, t, s): bg(c, jamb_(), amb('morning')); y0 = 1040 - 846 * .92; k = ease(clamp((t - .2) / .7)); y = y0 + 10 - 58 * k; dauren(c, 640, 1040, .92 * (1 + .062 * k), t, face="happy"); mark(c, y0 + 10, "ДӘУРЕН, бұрын", (170, 130, 90), 1, 26); mark(c, y, "ДӘУРЕН, қазір", (240, 130, 40), P_(s, t, s.start + .5), -26)
def s45c(c, t, s): bgz(c, jamb_(), 1.9, 960, 270, 1, amb('morning')); y = 520; c.line([(610, y), (1310, y)], (9, 142, 149), 26); c.text(1500, y - 60, "0 мм", 130 * P_(s, t, WF(4, 5, "миллиметр") - .1), fill=(255, 80, 80), stroke=11, path=FB); aibek(c, 330, 1330, 1.15, t, face="sad", look=(1, 0), shadow=False)
def s45d(c, t, s):
    dm(c); sidebed(c, 420, 1000, dauren, t, col=(230, 150, 70), w=980); zzz(c, 520, 660, t); label(c, 960, 130, "ӨСУ ГОРМОНЫ", 70, bg=(50, 130, 90), sc=P_(s, t, WF(4, 5, "Өсу"))); k = clamp((t - .4) / (s.dur - 1.2)); pts = [(500 + 920 * u, 560 - 250 * math.exp(-((u - .3) / .11) ** 2) - 90 * math.exp(-((u - .66) / .09) ** 2)) for u in np.linspace(0, 1, 60) if u <= k]; c.line([(500, 566), (1420, 566)], (200, 206, 230), 5); len(pts) > 1 and (c.line(pts, OUT, 19), c.line(pts, (110, 240, 150), 11)); k > .32 and c.text(776, 256, "терең ұйқы", 44, fill=WHITE, stroke=6, path=FB)
def dm(c): mr(c, 'night', 1.3, 1500, 420, 5); dimroom(c, .2)
cut(4, 5, (None, flat(s45a), push(1.0, 1.1, 860, 500), 'dip'), ("Дәурен", flat(s45b), push(1.0, 1.06, 900, 520)), ("Ал", flat(s45c), push(1.0, 1.08)), ("Өсу", flat(s45d), push(1.0, 1.06), 'fade'))
def bubble_(c, x, y, tx, k, tail): thought(c, x, y, tx, 52, k, tail=tail)
def s46a(c, t, s): bg(c, classroom()); saule(c, 1260, 1040, .96, t, face="surprised"); aibek(c, 640, 1060, .92, t, face="sleep" if t % 1.6 < .3 else "smile", look=(1, 0)); bubble_(c, 700, 150, "Мама!", P_(s, t, WF(4, 6, "«мама»")), (-.2, 1)) if False else label(c, 1240, 130, "«МАМА!»", 90, bg=(190, 70, 90), sc=P_(s, t, WF(4, 6, "«мама»")))
def s46b(c, t, s): kt(c, 'morning'); mama(c, 1260, 1040, .96, t, face="surprised"); aibek(c, 640, 1060, .92, t, face="smile", look=(1, 0)); label(c, 1240, 130, "«АПАЙ!»", 90, bg=(130, 70, 160), sc=P_(s, t, WF(4, 6, "«апай»")))
def s46c(c, t, s): bg(c, corr()); aibek(c, 560, 1050, .94, t, face="happy", arms="wave", look=(1, 0)); label(c, 1300, 150, "«РАХМЕТ!»", 90, bg=(60, 110, 180), sc=P_(s, t, WF(4, 6, "«рахмет»")))
cut(4, 6, (None, s46a, push(1.0, 1.1, 960, 540), 'whip'), ("Мамаңа", s46b, push(1.0, 1.1, 960, 540), 'whip'), ("Мұғалімдер", flat(s46c), push(1.0, 1.1, 900, 520), 'whip'))
def schooldesk(c, t, face): bgz(c, classroom(), 1.35, 960, 420, 3); saule(c, 1420, 1080, 1.0, t, face="think", arms="hips"); aibek(c, 600, 1130, .96, t, face=face, arms="phone", look=(0, 1)); desk_(c, 700, 860, 1000); c.poly([(480, 830), (800, 830), (830, 884), (450, 884)], (250, 250, 244), 5); c.text(640, 858, "қєɯɓɐɓ", 38, fill=(80, 100, 170)) if False else None; [c.line([(500 + j * 6, 842 + j * 12), (780, 842 + j * 12)], (110, 130, 190), 4) for j in range(3)]; c.line([(660, 640), (716, 850)], INK, 20); c.line([(660, 640), (716, 850)], (244, 180, 50), 12); c.poly([(652, 640), (668, 636), (654, 606)], (250, 220, 180), 4); c.line([(712, 834), (717, 852)], (240, 110, 130), 13)
sh(4, 7, lambda c, t, s: schooldesk(c, t, "think"), cam=push(1.0, 1.1, 1000, 560)); sh(4, 8, lambda c, t, s: schooldesk(c, t, "cool"), cam=push(1.2, 1.3, 700, 560))
def randy(c, t, face, conf=0):
    def pic():
        vgrad(c, 0, 1080, (190, 190, 190), (120, 120, 120)); c.amb = None; c.aibek(955, 1105, .92, t, face=face, cap=False, shirt=(236, 236, 236), ornament=False, hair=(70, 70, 70), shadow=False)
        if conf: [c.text(955 + math.cos(k * 1.26 + t * 1.6) * 240, 520 + math.sin(k * 1.26 + t * 1.6) * 130, "?", 74, fill=(240, 240, 240), stroke=6, path=FB) for k in range(5)]
    b = [int(v * SS) for v in (655, 335, 1255, 875)]; base_ = c.img.copy(); pic(); g = c.img.crop(b).convert('L').convert('RGB'); g = ImageChops.multiply(g, Image.new('RGB', g.size, (246, 230, 200))); base_.paste(g, (b[0], b[1])); c.img = base_; c.d = ImageDraw.Draw(c.img)
def s49a(c, t, s): use(c, news()); c.amb = None; randy(c, t, "cool")
def s49b(c, t, s): use(c, news()); c.amb = None; randy(c, t, "angry" if not on(s, t, WF(4, 9, "есі")) else "scared", on(s, t, WF(4, 9, "есі")))
def s49c(c, t, s): use(c, news()); dim(c, (30, 10, 14), .55); k = P_(s, t, WF(4, 9, "Мұны") - .05); c.ell(960, 390, 250 * k, 250 * k, (250, 250, 250), 0); c.ell(960, 390, 250 * k, 250 * k, None, 40 * k, (210, 40, 46)); k > .5 and (c.text(960, 390, "264 сағ", 100, fill=OUT, path=FB), c.line([(790, 560), (1130, 220)], (210, 40, 46), 34)); label(c, 960, 770, "ЕШҚАШАН ҚАЙТАЛАМА!", 92, bg=(206, 36, 40), sc=k)
cut(4, 9, (None, flat(s49a), push(1.0, 1.12, 960, 330), 'fade'), ("Рэнди", flat(s49a), push(1.35, 1.5, 955, 620)), ("Ол", flat(s49b), push(1.5, 1.6, 955, 600)), ("Мұны", flat(s49c), push(1.0, 1.05), 'flash'))
def s410a(c, t, s): mr(c, 'morning'); sidebed(c, 480, 900, mama, t); zzz(c, 560, 560, t); T = clamp(t / (s.dur - .2)); clock(c, 1180, 260, .4, 7 + 5 * T, 60 * ((5 * T) % 1)); motes(c, t, 14)
def s410b(c, t, s): kt(c, 'day', True); mama(c, 1080, 1040, .94, t, face="sleep" if t % 1.5 < .8 else "sad", arms="think"); aibek(c, 560, 1060, .88, t, face="think", look=(1, 0)); label(c, 1080, 130, "12:40", 80, bg=(30, 34, 60), sc=P_(s, t, s.start + .1))
cut(4, 10, (None, flat(s410a), push(1.0, 1.12, 860, 600), 'dip'), ("Кеше", flat(s410b), push(1.0, 1.1, 900, 540)), ("Сен", lambda c, t, s: (kt(c, 'day', False, False, 1.4, 700, 480, 4), aibek(c, 960, 1110, 1.05, t, face="cool", arms="shrug")), push(1.0, 1.08, 960, 460)))
def s411a(c, t, s): bgz(c, classroom(), 1.3, 700, 420, 4); aibek(c, 960, 1110, 1.02, t, face="sad", look=(1, 0))
def s411b(c, t, s):
    bg(c, meadow(), None); x = lerp(500, 1080, ease(clamp(t / s.dur))); y = 520 + 40 * math.sin(t * 3); k = int(t * 9) % 6; paste(c, dragon_spr(k), x - 600, y - 430); dauren(c, x + 60, y + 60, .46, t, face="happy", arms="up", pose="sit", shadow=False); saule(c, 1690, 900, .5, t, face="surprised", arms="up"); [c.ell(x + 640 + j * 40 + 10 * math.sin(t * 20 + j), y + 280 - j * 4, 18 + j * 6, 14 + j * 4, [(255, 240, 150), (255, 170, 60), (240, 90, 50)][j % 3]) for j in range(0)]; P.fence if False else None; dimedge(c)
def dimedge(c):
    for r, a in ((0, 0),): pass
    [c.ell(x, y, rx, ry, (240, 240, 255), 0) for x, y, rx, ry in ((40, 60, 190, 90), (260, -10, 210, 80), (1700, 0, 260, 90), (1900, 110, 170, 100), (30, 1040, 230, 90), (300, 1085, 260, 70), (1640, 1080, 280, 80), (1900, 1000, 170, 110), (960, -40, 420, 62))]
def s411c(c, t, s): bg(c, classroom()); [f(c, x, 1040 + 30 * (k % 2), .74, t + k, face="happy", arms="up" if k % 2 else "down") for k, (f, x) in enumerate(((boy2, 330), (girl, 640), (dauren, 960), (nurbol, 1280), (girl, 1600)))]
cut(4, 11, (None, s411a, push(1.0, 1.1, 960, 480)), ("Дәурен", flat(s411b), push(1.0, 1.06), 'fade'), ("Бүкіл", s411c, push(1.0, 1.08), 'whip'))
sh(4, 12, lambda c, t, s: (bgz(c, classroom(), 1.4, 1200, 420, 4), dauren(c, 960, 1110, 1.05, t, face="smile", arms="down")), cam=push(1.0, 1.06, 960, 470))
def s413b(c, t, s): vgrad(c, 0, 1080, (10, 12, 30), (26, 28, 58)); c.rect(500, 170, 1420, 780, (6, 8, 20), 14, r=30, outline=(150, 156, 200)); c.text(960, 440, "ТҮС ЖОҚ", 110 * P_(s, t, WF(4, 13, "түс")), fill=(120, 130, 180), path=FB); c.text(960, 560, "8 түн", 64 * P_(s, t, s.start + .3), fill=(160, 170, 220), path=FB); rng = random.Random(int(t * 15)); [c.line([(520, y), (1400, y)], (20, 24, 48), 3) for y in (rng.uniform(190, 770) for _ in range(14))]; aibek(c, 250, 1060, .8, t, face="sad", look=(1, 0))
def s413c(c, t, s): yd(c, 'night'); lights(c, [(1396, 330, 460, (255, 222, 140), .25)]); aibek(c, 560, 850, .62, t, face="sad", pose="sit"); cat(c, 1300, 960, .7, 'sit', 0, True, 'calm'); leaves(c, t, 8)
cut(4, 13, (None, s411a, push(1.25, 1.35, 960, 430)), ("Сегіз", flat(s413b), push(1.0, 1.05), 'fade'), (("Түн", 1), flat(s413c), push(1.3, 1.0, 620, 680), 'dip'))

# ================================================================ 5. THE QUIET MORNING
def s51(c, t, s, h=7, m=0, face="cool"): kt(c, 'morning', True); motes(c, t, 14); aibek(c, 760, 1050, .9, t, face=face, pose="sit"); desk_(c, 760, 860, 620); clock(c, 1600, 250, .36, h, m, t * 6); cup(c, 900, 868, .9) if False else None
def s51q(c, t, s): hl(c, 'morning'); motes(c, t, 16); lights(c, [(300, 300, 700, (255, 220, 160), .25)])
cut(5, 1, (None, lambda c, t, s: s51(c, t, s), push(1.0, 1.08, 960, 560), 'dip'), ("Сен", lambda c, t, s: s51(c, t, s, 7, 0, "cool"), push(1.35, 1.45, 780, 640)), (("Жеті", 1), flat(lambda c, t, s: (kt(c, 'morning', True, False, 1.5, 1500, 400, 5), clock(c, 960, 470, .95, 7, 10 if not on(s, t, WF(5, 1, "жарым") - .35) else 30, t * 6), label(c, 960, 130, "07:30" if on(s, t, WF(5, 1, "жарым") - .35) else "07:10", 90, bg=(206, 40, 46)))), push(1.0, 1.06)), ("Үй", s51q, push(1.0, 1.25, 960, 500), 'fade'))
def s52a(c, t, s): shout(c, t % 1.6, s); c.img = ImageChops.multiply(c.img, Image.new('RGB', c.img.size, (236, 214, 184))); c.d = ImageDraw.Draw(c.img); dimedge(c); world.BUBBLES.clear()
cut(5, 2, (None, flat(s52a), push(1.05, 1.12, 960, 480), 'fade'), ("Ал", lambda c, t, s: (hl(c, 'morning', False, 1.25, 900, 460, 2), aibek(c, 620, 1090, 1.02, t, face="sad", look=(1, 0))), push(1.0, 1.12, 740, 480), 'fade'))
def s53(c, t, s): hl(c, 'morning', True, 1.1, 960, 520); k = ease(clamp(t / .8)); aibek(c, 960, 1060, .86, t, face="think"); lights(c, [(960, 500, 500, (255, 220, 150), .3)])
sh(5, 3, s53, cam=push(1.1, 1.2, 960, 520))
def s54a(c, t, s): mr(c, 'morning'); sidebed(c, 480, 900, mama, t); zzz(c, 560, 560, t); motes(c, t, 16); aibek(c, 1560, 1050, .88, t, face="surprised", look=(-1, 0))
def s54b(c, t, s): topbed(c, 'mama', t, "dream", 'morning'); sock(c, 960, 700, .62, -14)
def s54c(c, t, s): mr(c, 'morning', 1.3, 700, 560, 2); aibek(c, 1080, 1090, 1.0, t, face="surprised", arms="up"); lay(c, mama, 330, 940, .95, 90, t, face="sleep"); im = quilt(MQ); paste(c, tinted(('q', True), im, c.amb), -200, 990) if False else None
def s54call(c, t, s): mr(c, 'morning'); sidebed(c, 480, 900, mama, t); zzz(c, 560, 560, t); aibek(c, 1290 + 6 * math.sin(t * 20), 1050, .9, t, face="surprised", arms="up"); [waves(c, 1290, 380, (t * 1.1) % 1.2, (255, 255, 255))]
def s54pot(c, t, s): mr(c, 'morning', 1.2, 800, 560, 1); h = abs(math.sin(t * 9)); desk_(c, 1440, 830, 460); paste(c, tinted('pot', pot_spr(), c.amb), 1240, 560); im = scaled(('ladle', 1), ladle_spr(), 1.0, True, int((20 + 30 * h) / 6) * 6); aibek(c, 1090, 1090, .98, t, face="angry", arms="point"); paste(c, im, 1290, 330 + 60 * (1 - h) - 40); h < .3 and star_x(c, 1450, 560, 80, (255, 236, 120), 9, 5); sidebed(c, -120, 1000, mama, t, w=980); zzz(c, 40, 640, t); [big_text(c, 330 + j * 40, 230 + (j % 2) * 100, "ТАҢ!", 90, P_(s, t, s.start + .15 + j * .36) * (t < .15 + j * .36 + .34), fill=WHITE) for j in range(5)]
def domscene(c, t, s, face="cool"): mr(c, 'morning'); sidebed(c, 260, 940, mama, t); zzz(c, 340, 600, t); dauren(c, 1330, 1050, .92, t, face=face, arms="phone", pose="stand"); dombra(c, 1370, 700, .74, 48 + 2 * math.sin(t * 14)); [c.ell(1330 + dx, 645 + dy, 19, 19, SKIN, 6) for dx, dy in ((40 + 10 * math.sin(t * 16), 36),)]; tunes(c, t, 1180, 520, 5, 330, (190, 90, 60)) if 'tunes' in globals() else None
def s54e(c, t, s): mr(c, 'morning', 1.15, 700, 600); k = ease(clamp((t - .3) / .8)); sidebed(c, 480, 960, lambda q, x, y, z, tt, **kw: mama(q, x, y, z, tt, look=(0, 0), **kw), t); u = math.sin(math.pi * k) * 26; big_text(c, 1250, 420, "ҚОРР...", 90, P_(s, t, s.start + .9), fill=WHITE); zzz(c, 560, 600, t)
cut(5, 4, (None, s54a, push(1.0, 1.12, 900, 580), 'fade'), ("Күлімсіреп", flat(s54b), push(1.15, 1.3, 960, 420)), ("Сен", flat(s54call), push(1.0, 1.06)), ("Кастрөлді", flat(s54pot), shake(push(1.0, 1.05), 4)), ("Дәурен", flat(domscene), push(1.0, 1.08, 900, 580)), ("Анаң", flat(s54e), push(1.0, 1.1, 760, 640)))
sh(5, 5, flat(lambda c, t, s: domscene(c, t, s, "think")), cam=push(1.12, 1.25, 1200, 520))
def eveningroom(c, z=1.0, cx=960, cy=540, blur=0): mr(c, 'eve', z, cx, cy, blur); lights(c, [(175, 410, 640, (255, 206, 130), .55)])
def s56a(c, t, s): eveningroom(c); sidebed(c, 480, 900, mama, t); zzz(c, 560, 560, t); aibek(c, 1500, 1040, .84, t, face="sad", pose="sit"); clock(c, 1180, 260, .4, 7 + 2 * clamp(t / 1.5), 0)
def s56b(c, t, s): eveningroom(c, 1.3, 400, 500, 4); aibek(c, 960, 1130, 1.06, t, face="think", arms="phone", look=(0, 1)); k = ease(clamp(t / .5)); nb(c, 960, lerp(1100, 800, k), .5)
def nbtext(c, k, lines=3, rot=0):
    for j, tx in enumerate(PG[:lines]):
        hh, rest = tx.split('  '); y = 236 + j * 186; u = clamp(k - j); c.text(300, y, hh, 50, fill=(190, 60, 70), path=FB, anchor="lm") if u > 0 else None; n = int(len(rest) * u); [c.text(300, y + 58 + q * 52, w, 38, fill=(44, 56, 110), anchor="lm") for q, w in enumerate(c.wrap(rest[:n], 38, 620)) if n]
def s56c(c, t, s): eveningroom(c, 1.6, 300, 600, 8); nb(c, 960, 520, 1.0); c.text(610, 170, "Түнгі жұмыстар", 50, fill=(150, 60, 80), path=FB); c.text(610, 500, "", 40); nbtext(c, clamp(t / s.dur) * .6, 3)
cut(5, 6, (None, flat(s56a), push(1.0, 1.1, 960, 580), 'dip'), ("Сен", flat(s56b), push(1.0, 1.1, 960, 560)), ("Анаң", flat(s56c), push(1.0, 1.06), 'zoom'))
def nbpic(c, t, k, fn, note):
    """the notebook line comes alive in a drawing on the right page"""
    eveningroom(c, 1.6, 300, 600, 8); nb(c, 960, 520, 1.0); nbtext(c, k, 3)
    def pic(): fn(); c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (255, 236, 200)), .16); c.d = ImageDraw.Draw(c.img)
    a = c.amb; small = Canvas((0, 0, 0)); big = c.img; c.img = small.img; c.d = small.d; fn(); pic_ = c.img; c.img = big; c.d = ImageDraw.Draw(c.img); w, h = int(620 * SS), int(560 * SS); q = pic_.crop((int(pic_.width * .5 - pic_.height * .553), 0, int(pic_.width * .5 + pic_.height * .553), pic_.height)).resize((w, h), Image.BICUBIC); q = Image.blend(q, Image.new('RGB', q.size, (255, 236, 200)), .12); c.img.paste(q, (int(1010 * SS), int(220 * SS))); c.rect(1006, 216, 1634, 784, None, 7, r=8, outline=(120, 70, 60)); c.amb = a; world.HEADS.clear(); world.BUBBLES.clear()
def sew(c, t): mr(c, 'night'); lights(c, [(1200, 520, 640, (255, 206, 130), .6)]); mama(c, 960, 1080, 1.02, t, face="think", arms="phone", look=(0, 1)); c.poly([(820, 640), (1100, 640), (1120, 1000), (980, 1000), (960, 780), (940, 1000), (800, 1000)], mul((60, 80, 120), c.amb), 7); u = math.sin(t * 4); c.line([(1000, 660), (1080 + 40 * u, 560 - 30 * u)], (240, 240, 250), 5)
def cook(c, t): kt(c, 'night'); lights(c, [(960, 300, 760, (255, 214, 140), .5)]); mama(c, 960, 1060, 1.0, t, face="sleep" if t % 1.8 < .5 else "smile", arms="phone"); desk_(c, 960, 860, 1000); paste(c, pot_spr(), 750, 590); steam(c, 960, 640, t, 1.6)
def covr(c, t): cover_night(c, t, ease(clamp((t - .4) / 1.0)), 640, arms="point")
K1, K2, K3 = WF(5, 7, "«Түнгі"), WF(5, 7, "Он"), WF(5, 7, "Екі")
def pg(fn, j): return flat(lambda c, t, s: nbpic(c, t, j + clamp(t / (s.dur * .8)), lambda: fn(c, t), ""))
cut(5, 7, (None, pg(sew, 0), push(1.0, 1.04)), (("Он", 1), pg(cook, 1), push(1.02, 1.06, 1100, 520)), (("Екі", 1), pg(covr, 2), push(1.04, 1.1, 1100, 540)))
def s58a(c, t, s): covr(c, t + .5); n = int(1 + t * 2.4); label(c, 1450, 180, f"{min(12 * 365, int(1 + (t * 14) ** 2.6))}-түн", 84, bg=(40, 56, 120))
def s58c(c, t, s): eveningroom(c, 1.4, 500, 480, 6); lights(c, [(700, 300, 700, (255, 206, 130), .25)]); aibek(c, 960, 1120, 1.08, t, face="cry" if on(s, t, WF(5, 8, "Сондықтан")) else "sad", arms="phone", look=(0, 1)); nb(c, 960, 900, .42)
cut(5, 8, (None, flat(s58a), push(1.0, 1.1, 960, 620), 'fade'), ("Сен", flat(lambda c, t, s: topbed(c, 'aibek', t, 'sleep')), push(1.1, 1.2, 960, 420), 'fade'), ("Сондықтан", flat(s58c), push(1.0, 1.1, 960, 520), 'fade'))
def s59(c, t, s): eveningroom(c); sidebed(c, 480, 900, mama, t); zzz(c, 560, 560, t); aibek(c, 1440, 1050, .94, t, face="cry", look=(-1, 0))
sh(5, 9, s59, cam=push(1.15, 1.35, 1180, 580))

# ================================================================ 6. THE BELL
def messyroom(c, z=1.0, cx=960, cy=540, blur=0):
    ar(c, True, z, cx, cy, blur); bedlamp(c, 400, 420)
def s61a(c, t, s): messyroom(c); paste(c, scaled(('bag', 1), bag_spr(), 1.0, False, 168), 1010, 300 + 16 * math.sin(t * 22)); [c.rect(x - 30, y - 20, x + 30, y + 20, col, 5, r=5) for j, (x, col) in enumerate(((1130, (200, 70, 60)), (1210, (60, 110, 180)), (1270, (230, 180, 70)), (1170, (250, 250, 250)))) for y in (min(1000 - j * 12, 700 + ((t + j * .13) * 1000) % 700),)]; aibek(c, 780, 1050, .94, t, face="scared", arms="point")
def s61b(c, t, s): messyroom(c, 1.2, 1200, 520, 2); desk_(c, 960, 800, 1500); rng = random.Random(2); [c.rect(x - 44 + 6 * math.sin(t * 20 + x), 770, x + 44, 800, col, 5, r=4) for x, col in ((420, (200, 70, 60)), (560, (60, 110, 180)), (1360, (70, 150, 90)), (1500, (230, 180, 70)))]; aibek(c, 960 + 90 * math.sin(t * 5), 1100, .98, t, face="scared", look=(math.sin(t * 6), 1), arms="shrug"); desk_(c, 960, 820, 1500)
def s61c(c, t, s): use(c, underbed()); c.amb = amb('night'); aibek(c, 960, 1300, 1.0, t, face="surprised", look=(math.sin(t * 4), 0), shadow=False); lights(c, [(960, 640, 620, (255, 226, 160), .3)]); c.rect(-10, -10, 1930, 230, (40, 72, 130)); c.rect(-10, 220, 1930, 270, (84, 58, 48), 6)
@disk
def underbed(): A = base(full([(0, (16, 14, 26)), (.6, (34, 28, 40)), (1, (70, 50, 46))])); [A.line([(960 + (i * 150 - 960) * .5, 620), (960 + (i * 150 - 960) * 1.6, 1080)], (46, 34, 34), 3) for i in range(-6, 20)]; A.ball(330, 860, 74, 74, (190, 80, 70), 4, 26); A.solid(spline([(1420, 900), (1440, 820), (1520, 816), (1640, 860), (1660, 900)]), (190, 190, 210), 12, ow=4); [A.ell(x, y, 26, 12, (90, 86, 100)) for x, y in ((600, 900), (1260, 960), (700, 1000))]; return rgb(A)
def s61d(c, t, s): messyroom(c); k = clamp((t - .3) * .8 % 1.3); waves(c, 1375, 600, k, n=4); aibek(c, 700, 1050, .92, t, face="surprised", look=(1, 0))
cut(6, 1, (None, flat(s61a), push(1.0, 1.08, 960, 560), 'dip'), ("Үстелде", flat(s61b), push(1.0, 1.05), 'whip'), ("Кереует", flat(s61c), push(1.0, 1.08)), ("Сосын", flat(s61d), push(1.0, 1.2, 1100, 520)))
sh(6, 2, lambda c, t, s: atwindow(c, t, 'night', face="surprised", look=(1, 1)), cam=push(1.15, 1.25, 940, 480))
def s63b(c, t, s): s04(c, t * 1.2, s) if t < 0 else None; rf(c, 'night', 1.1, 960, 700); c.poly([(860, 1090), (900, 846), (1200, 846), (1160, 1090)], (16, 18, 44)); u = clamp(t / 1.1); cat(c, lerp(760, 1560, u), 900 - 240 * math.sin(math.pi * u), .95, 'leap' if u < 1 else 'sit', 0, True, 'wide' if u < 1 else 'sly', rot=lerp(20, -20, u) if u < 1 else 0); v = clamp((t - .9) / 1.1); aibek(c, lerp(420, 1330, v), 1040 - 260 * math.sin(math.pi * v), .84, t, face="scared", arms="up", walk=t * 12 if v < 1 else None)
def s63c(c, t, s): rf(c, 'night', 1.25, 1000, 660); T = clamp((t - .5) / .9); aibek(c, 860, 1030 + 900 * T ** 2, .92, t, face="scared", arms="up") if T <= 0 else c.aibek_rot(900 + 260 * T, 640 + 700 * T ** 2, .92, -70 * T, t, face="scared", arms="up"); c.rect(-10, 1000, 1930, 1090, (70, 66, 90), 6); cat(c, 1500, 1000, .9, 'sit', 0, True, 'sly')
cut(6, 3, (None, lambda c, t, s: roofchase(c, t + .6, s, 200), push(1.0, 1.08), 'whip'), ("Мысық", flat(s63b), push(1.0, 1.06)), ("Бірақ", flat(s63c), push(1.05, 1.0)))
def s64a(c, t, s): bgz(c, yard('night'), 1.15, 960, 440 + t * 260, 2, amb('night')); rope(c, 300); [cloth(c, x, 312 + 20 * math.sin(math.pi * x / 1920), w, h, col, t, x) for x, w, h, col in ((140, 200, 250, (250, 250, 250)), (430, 130, 170, (240, 200, 90)), (1290, 220, 270, (130, 190, 230)), (1590, 150, 180, (240, 240, 245)))]; k = clamp(t / 1.5); flowerdress(c, 960, 900 + 260 * k ** 2 - 160, .7, t, "scared", 26 * math.sin(t * 7))
def s64b(c, t, s): yd(c, 'night'); lights(c, [(1396, 330, 460, (255, 222, 140), .25)]); k = clamp(t / .35); b = math.exp(-max(0, t - .35) * 5) * math.sin(t * 26) * 14; k >= 1 and leafburst(c, t - .35, 960, 720); flowerdress(c, 960, lerp(300, 1010, k), .7, t, "surprised" if t > .35 else "scared"); leafcart(c, 960, 1020 + b, 1.0); sweeper(c, 1560, 1040, .84, t, face="surprised")
def leafburst(c, u, x, y):
    rng = random.Random(7)
    for k in range(50): a = rng.uniform(-2.9, -.25); v = rng.uniform(300, 900); X, Y = x + math.cos(a) * v * u, y + math.sin(a) * v * u + 620 * u * u; q = mul(rng.choice([(232, 150, 50), (206, 96, 44), (240, 196, 80)]), c.amb); r = t_ = u * 9 + k; c.poly([(X - 17 * math.cos(r), Y - 7), (X, Y - 14 * math.sin(r) - 4), (X + 17 * math.cos(r), Y + 6), (X, Y + 11)], q, 2) if Y < 1060 else None
cut(6, 4, (None, flat(s64a), push(1.0, 1.05), 'cut'), ("жапырақ", flat(s64b), push(1.0, 1.08, 1060, 620)))
def s65(c, t, s): yd(c, 'night', 1.3, 1350, 560, 3); flowerdress(c, 480, 1130, .8, t, "surprised") if False else aibek(c, 520, 1130, .86, t, face="surprised", look=(1, 0)); leafcart(c, 520, 1080, .9); sweeper(c, 1280, 1070, 1.0, t, face="surprised", arms="point")
sh(6, 5, s65, cam=push(1.0, 1.14, 1060, 540))
def s66(c, t, s): bk(c, 1.15, 900, 500, 1); bakefire(c, t); baker(c, 1010, 1070, 1.02, t, face="surprised", arms="shrug"); aibek(c, 420, 1080, .9, t, face="scared", look=(1, 0)); u = clamp((t - at(s, WF(6, 6, "алып"))) / .8); on(s, t, WF(6, 6, "алып")) and u < 1 and (cat(c, lerp(1250, 2050, u), 1020, .9, 'run', t * 26, True, 'wide'), samsa(c, lerp(1250, 2050, u) + 170, 900, .4))
sh(6, 6, flat(s66), cam=push(1.0, 1.12, 960, 520), trans='whip')
def s67(c, t, s):
    use(c, carin()); c.amb = (240, 230, 226); off = (t * 700) % 640; [lights(c, [(x - off + 640 * k, 210, 90, (255, 210, 130), .5)]) for k in range(4) for x in (100,)]; cat(c, 1420, 900, 1.15, 'sit', 0, True, 'happy', shadow=False); samsa(c, 1420, 905, .5); c.rect(1080, 760, 1930, 1090, (96, 60, 56), 8, r=50) if False else None; taxist(c, 640, 1210, 1.16, t, face="surprised" if t < 1.6 else "scared", shadow=False, look=(1, 0)); c.d.ellipse([v * SS for v in (330, 830, 950, 1330)], outline=(30, 28, 34), width=int(34 * SS)); [c.ell(x, 890, 40, 44, SKIN, 7) for x in (420, 860)]
@disk
def carin(): A = base(full([(0, (20, 22, 56)), (.5, (60, 52, 96)), (1, (60, 52, 96))])); [A.box(x, 420 - h, x + 150, 560, (40, 44, 80), 0, 2) for x, h in ((60, 160), (260, 90), (460, 200), (700, 120), (930, 180), (1200, 100), (1420, 210), (1640, 140))]; [A.box(x, y, x + 20, y + 26, (255, 214, 120), 0, 0) for x, y in ((90, 300), (160, 340), (500, 270), (560, 330), (980, 290), (1460, 260), (1520, 330), (1700, 330))]; A.solid([(-20, 560), (1940, 560), (1940, 1100), (-20, 1100)], ((92, 58, 54), (54, 34, 36)), 20, ow=6); A.solid(spline([(1130, 1100), (1130, 640), (1220, 590), (1640, 590), (1730, 640), (1730, 1100)]), ((126, 80, 70), (84, 50, 48)), 40, ow=6); [A.solid([(x - 34, -20), (x + 34, -20), (x + 24, 570), (x - 24, 570)], (70, 66, 76), 9, ow=5) for x in (1040, 40, 1900)]; A.box(-20, -40, 1940, 90, (70, 66, 76), 16, 5); return rgb(A)
sh(6, 7, flat(s67), cam=push(1.0, 1.1, 900, 560), trans='whip')
def s68a(c, t, s): town(c, 500 + t * 900, 5); taxi(c, 1430 + 30 * math.sin(t * 2), 930, .62, t, 1.0); cat(c, 1400 + 30 * math.sin(t * 2), 748, .42, 'sit', 0, True, 'sly', shadow=False); biker(c, 880 + 24 * math.sin(t * 2.6), 1010, .72, t, baker, "scared"); aibek(c, 330, 960, .56, t, face="angry", arms="point"); leafcart(c, 330, 1030, .66); sweeper(c, 60, 1040, .62, t, face="scared", walk=t * 14); smoke(c, 1190, 930, t, 6, .5)
def s68b(c, t, s): rf(c, 'night'); k = ease(clamp(t / s.dur)); im = roof('dawn'); c.img = Image.blend(c.img, im, k * .85); c.d = ImageDraw.Draw(c.img)
def s68c(c, t, s): yd(c, 'dawn' if False else 'fog', 1.25, 900, 640, 2); u = ease(clamp(t / .7)); samsa(c, 1180, lerp(700, 1010, u), .62); steam(c, 1180, 920, t, .8); aibek(c, 640, 1060, .9, t, face="think", arms="point" if t < .9 else "down", look=(1, 1))
def keeper_pose(c, t, s, m='fog'): yd(c, m); lights(c, [(960, 540, 800, (255, 190, 140), .25)]); g = scaled(('gl', 1), tinted('gl', goal_spr(), (210, 214, 236)), .8); paste(c, g, 520 - 400, 960 - 400); aibek(c, 520 + 30 * math.sin(t * 4), 1010, .84, t, face="angry", arms="shrug", look=(1, 0)); samsa(c, 900, 890, .45); cat(c, 1560, 990, .82, 'sit', 0, True, 'wide'); label(c, 1560, 560, "...", 70, bg=(30, 34, 60), sc=0) 
cut(6, 8, (None, flat(s68a), shake(push(1.0, 1.05), 3), 'whip'), ("Аспанның", flat(s68b), push(1.0, 1.12, 960, 480), 'fade'), ("Сен", flat(s68c), push(1.05, 1.15, 960, 640)), ("қақпашыдай", flat(keeper_pose), push(1.0, 1.08, 960, 620)))
def s69a(c, t, s):
    yd(c, 'fog', 1.15, 960, 520, 3); lights(c, [(960, 520, 900, (255, 180, 130), .3)]); k = clamp(t / s.dur); u = ease(k); x = lerp(1560, 1010, u); y = 860 - 330 * math.sin(math.pi * min(.62, u * .62) / 1.24); cat(c, x, y + 120, 1.1, 'leap', 0, True, 'wide', True, rot=-10, shadow=False); v = clamp((t - at(s, WF(6, 9, "Сен") )) / (s.dur - at(s, WF(6, 9, "Сен")) + .01)); c.aibek_rot(lerp(330, 640, v), lerp(700, 540, v), .92, -lerp(0, 46, v), t, face="surprised", arms="up")
    [c.line([(rx, ry), (rx + 180, ry)], (240, 240, 250), 4) for rx, ry in ((200 + 300 * j, 200 + 97 * (j * 3 % 7)) for j in range(6))]
def s69b(c, t, s): yd(c, 'dawn', 1.2, 960, 560, 3); aibek(c, 960, 1040, .92, t, face="happy", pose="sit", arms="phone"); cat(c, 975, 830, .94, 'held', 0, True, 'calm', shadow=False); score(c, 960, 125, "МЫСЫҚ 14 : 3 СЕН", P_(s, t, WF(6, 9, "Есеп")))
def s69c(c, t, s): yd(c, 'dawn', 1.9, 960, 560, 12); flash(c, .55 * math.exp(-t * 1.4), (255, 246, 220)); waves(c, 960, 480, t * .75, (255, 236, 160), 4, 900); bell_(c, 960, 480, 1.8, 24 * math.sin(t * 7) * math.exp(-t * .8)); big_text(c, 960, 870, "ДЫҢ", 170, P_(s, t, s.start + .05))
_e = LE(6, 9); _DING = _e - .1
cut(6, 9, (None, flat(s69a), push(1.0, 1.1, 860, 540), 'cut'), ("Есеп", flat(s69b), push(1.05, 1.15, 960, 540), 'flash'), b=_DING)
_T7 = bounds(7, 1)[0]
sa(_DING, LS(7, 1) - .0, flat(s69c), push(1.0, 1.08, 960, 500), 'flash')

# ================================================================ 7. THE JUNK COLLECTOR
def foggy(c, t, z=1.0, cx=960, cy=540, blur=0, a=.8): yd(c, 'fog', z, cx, cy, blur)
def fogover(c, t, a=.65): fog(c, t, 720, 26, 5, a)
def two(c, t, fa="think", fe="smile", ax=620, ex=1130, aarm="down", earm="down", held=True, z=1.0):
    foggy(c, t, z, 1000, 560, 0 if z == 1 else 2); cart(c, ex + 430, 1000, .86, True); eskishi(c, ex, 1030, .9, t, face=fe, arms=earm, look=(-1, 0)); aibek(c, ax, 1040, .86, t, face=fa, arms=aarm, look=(1, 0)); held and cat(c, ax - 250, 1050, .72, 'sit', 0, True, 'calm'); fogover(c, t, .5)
def eclose(c, t, face="smile", arms="down"): foggy(c, t, 1.5, 1300, 520, 6); im = scaled(('cartb', 1), cart_spr(True).filter(ImageFilter.GaussianBlur(5 * SS)), 1.2); paste(c, im, 1500 - 672, 1130 - 816); eskishi(c, 860, 1140, 1.1, t, face=face, arms=arms, look=(-1, 0)); fogover(c, t, .35); lights(c, [(1450, 520, 640, (200, 200, 255), .25)])
def aclose(c, t, face="think", arms="down", **kw): foggy(c, t, 1.5, 600, 520, 6); aibek(c, 960, 1130, 1.06, t, face=face, arms=arms, look=(1, 0), **kw); lights(c, [(1700, 560, 800, (200, 200, 255), .3)]); fogover(c, t, .35)
sa(LS(7, 1), bounds(7, 1)[1], flat(lambda c, t, s: two(c, t, "surprised")), push(1.0, 1.12, 960, 600), 'fade')
cut(7, 2, (None, lambda c, t, s: aclose(c, t, "sad"), push(1.0, 1.06, 960, 460)), ("Оны", lambda c, t, s: aclose(c, t, "sad", "shrug"), push(1.1, 1.18, 960, 470)))
cut(7, 3, (None, lambda c, t, s: eclose(c, t), push(1.0, 1.1, 880, 460)), ("Бұл", flat(lambda c, t, s: (bg(c, aerial()), fog(c, t, 330, 26, 5, .5), eskishi_ghost(c, t))), push(1.0, 1.35, 905, 700), 'fade'), ("аз", lambda c, t, s: eclose(c, t, "sad"), push(1.15, 1.25, 880, 460), 'fade'))
def eskishi_ghost(c, t): label(c, 960, 170, "ең аз ұйықтайтын адам", 60, bg=(40, 50, 110), sc=pop(t, .5)); c.line([(960, 226), (912, 640)], (255, 230, 150), 5)
def s74a(c, t, s): aclose(c, t, "sad")
def s74b(c, t, s): mr(c, 'dawn'); sidebed(c, 480, 900, mama, t, 'dream'); lights(c, [(1510, 360, 620, (255, 220, 160), .3)]); motes(c, t, 14); label(c, 1300, 760, "ОЯНАДЫ", 72, bg=(50, 150, 90), sc=P_(s, t, WF(7, 4, "оянады")))
cut(7, 4, (None, s74a, push(1.0, 1.1, 960, 460)), ("Ұйқыңды", flat(s74b), push(1.0, 1.1, 860, 600), 'fade'), ("Бірақ", flat(lambda c, t, s: (s25c(c, t, s), clock(c, 440, 300, .42, 2, 0, t * 6), label(c, 440, 560, "02:00", 70, bg=(206, 40, 46)))), push(1.0, 1.1, 900, 540), 'fade'))
cut(7, 5, (None, flat(lambda c, t, s: two(c, t, "sad", "think")), push(1.12, 1.2, 820, 600)), ("Ал", lambda c, t, s: aclose(c, t, "cool", "point"), push(1.0, 1.1, 960, 460)))
sh(7, 6, lambda c, t, s: eclose(c, t, "surprised"), cam=push(1.1, 1.16, 880, 450))
def s77i(c, t, s): two(c, t, "smile", "smile", z=1.1); [label(c, 1520, 150 + j * 104, w, 54, bg=(40, 120, 90), sc=P_(s, t, WF(7, 7, k))) for j, (w, k) in enumerate((("ыдыс — мен", "Ыдысты"), ("сөмке — мен", "Сөмкемді")))]
cut(7, 7, (None, flat(s77i), push(1.0, 1.06, 900, 560)), ("Сонда", lambda c, t, s: aclose(c, t, "smile", "shrug"), push(1.0, 1.12, 960, 460)))
def s78b(c, t, s): foggy(c, t, 1.8, 1100, 560, 10); dim(c, (20, 22, 50), .25); k = ease(clamp(t / .7)); lights(c, [(960, 480, 700, FCOL[0], .5 + .1 * math.sin(t * 3))]); y = lerp(760, 520, k); [c.ell(960 + d * 96, y + 200, 66, 90, SKIN, 8) for d in (-1, 1)]; flask(c, 960, y, .85, 0, 3 * math.sin(t * 2)); [c.ell(960 + d * 84, y + 214 + j * 34, 42, 20, SKIN, 6) for d in (-1, 1) for j in range(3)]; motes(c, t, 20, col=(180, 220, 255), box=(500, 100, 1420, 900))
def s78c(c, t, s): foggy(c, t, 1.5, 600, 520, 6); aibek(c, 960, 1130, 1.06, t, face="happy", arms="phone"); flask(c, 960, 700, .3, 0); lights(c, [(960, 640, 560, FCOL[0], .5)]); fogover(c, t, .35)
cut(7, 8, (None, lambda c, t, s: eclose(c, t, "happy"), push(1.0, 1.1, 880, 460)), ("Арбасынан", flat(s78b), push(1.0, 1.08, 960, 520), 'fade'), ("Жып", s78c, push(1.0, 1.1, 960, 500)))

# ================================================================ 8. THE MORNING
def s81a(c, t, s, k=0): mr(c, 'dawn'); motes(c, t, 16); sidebed(c, 480, 900, mama, t, cover=lerp(.45, 1, k)); aibek(c, lerp(1750, 1330, ease(clamp(t / 1.2))) if k == 0 else 1330, 1040, .9, t, face="smile", walk=t * 6 if t < 1.2 and k == 0 else None, look=(-1, 0))
def s81b(c, t, s): mr(c, 'dawn', 1.0); k = ease(clamp((t - .3) / 1.3)); sidebed(c, 480, 900, mama, t, 'sleep' if k < 1 else 'dream', cover=lerp(.45, 1, k)); motes(c, t, 16); aibek(c, 1250, 1040, .92, t, face="smile", arms="down" if k >= 1 else "shrug", look=(-1, 0))
def s81c(c, t, s): topbed(c, 'mama', t, "sleep", 'dawn', cover=1.0)
cut(8, 1, (None, flat(s81a), push(1.0, 1.1, 900, 600), 'dip'), ("Сен", flat(s81b), push(1.1, 1.2, 860, 640)) if False else (("Сен", 1), flat(s81b), push(1.1, 1.22, 860, 640)), ("Дәл", flat(lambda c, t, s: covr(c, t + .6)), push(1.05, 1.12, 960, 620), 'fade'))
FALL = LE(8, 2) + .15
def s82(c, t, s):
    ar(c, False); im = Image.new('RGB', c.img.size, (255, 206, 170)); c.img = Image.blend(c.img, im, .14); c.d = ImageDraw.Draw(c.img); c.amb = amb('dawn'); motes(c, t, 18); k = ease(clamp((t - at(s, FALL)) / .7))
    if k <= 0: sidebed_empty(c, 420); aibek(c, 860, 990, .9, t, face="smile" if not on(s, t, WF(8, 2, "Бір")) else ("sleep" if t % 1.0 < .7 else "cool"), pose="sit")
    elif k < 1: sidebed_empty(c, 420); lay(c, lambda q, x, y, z, tt, **kw: aibek(q, x, y, z, tt, **kw), lerp(860, 800, k), lerp(700, 664, k), .86, 90 * k, t, face="sleep")
    else: sidebed(c, 420, 930, aibek, t, 'dream', col=AQ, cover=0, s=.86); zzz(c, 500, 560, t); 
cut(8, 2, (None, flat(s82), push(1.0, 1.15, 840, 600), 'fade'), b=FALL + 1.25)
def s82d(c, t, s): bg(c, meadow(), None); [sheepy(c, x, y - 22 * abs(math.sin(t * 7 + j)), z, False, f) for j, (x, y, z, f) in enumerate(((250, 860, .85, 0), (620, 850, .85, 0), (1240, 860, .85, 1), (1620, 850, .85, 1), (420, 1000, 1.05, 0), (1480, 1010, 1.05, 1)))]; dimedge(c); c.amb = None; lay(c, aibek, 960, 640 + 14 * math.sin(t * 2), .72, 90, t, face="dream"); [star_x(c, 300 + k * 260, 260 + 60 * math.sin(k * 2 + t * 3), 20, (255, 236, 140), 4, 3) for k in range(6)]; big_text(c, 960, 210, "ҰЙЫҚТАДЫ!", 110, P_(s, t, s.start + .15))
_b83 = LS(8, 3) - .06
sa(FALL + 1.25, _b83, flat(s82d), push(1.0, 1.05), 'fade', .3)
def s83(c, t, s): shout(c, t, s, 'day')
sa(_b83, bounds(8, 3)[1], flat(s83), shake(push(1.1, 1.2, 960, 480), 4), 'flash')
def wake(c, t, face, arms="down", z=1.0): (ar(c, False) if z == 1 else ar(c, False, z, 1000, 460, 4)); c.amb = None; motes(c, t, 18)
cut(8, 4, (None, lambda c, t, s: (topbed(c, 'aibek', t, "sleep" if t < .3 else "happy", 'morning')), push(1.15, 1.35, 960, 380)))
def s85(c, t, s): wake(c, t, ""); sidebed_empty(c, 420, 930, False); aibek(c, 860, 990, .94, t, face="happy", pose="sit", arms="up")
sh(8, 5, s85, cam=push(1.05, 1.18, 880, 560))
def s86a(c, t, s): wake(c, t, "", z=1.2); mama(c, 700, 1080, 1.0, t, face="surprised", arms="point"); aibek(c, 1250, 1090, .94, t, face="happy", look=(-1, 0))
def s86b(c, t, s): kt(c, 'day'); motes(c, t, 10); [c.ell(620 + j * 60, 470, 10, 10, (255, 255, 255)) for j in range(0)]; mama(c, 760, 1050, .98, t, face="surprised", arms="up", look=(1, 0)); [star_x(c, 960 + j * 150, 500 + 30 * (j % 2), 24 + 8 * math.sin(t * 6 + j), (255, 250, 200), 4, 3) for j in range(5)]
cut(8, 6, (None, s86a, push(1.0, 1.1, 900, 520)), ("Ал", s86b, push(1.0, 1.1, 860, 540), 'whip'))
def s87a(c, t, s): topbed(c, 'aibek', t, "smile" if t < 1.2 else "sleep"); clock(c, 330, 300, .42, 10, 0, t * 6)
def s87b(c, t, s): kt(c, 'eve'); lights(c, [(1000, 200, 800, (255, 220, 150), .4)]); aibek(c, 1020, 1050, .92, t, face="smile", arms="phone"); c.ell(1020, 640, 74, 74, (252, 252, 252), 6); c.ell(1020, 640, 46, 46, (232, 238, 244), 3); [c.ell(1020 + 80 * math.cos(j + t * 2), 640 + 60 * math.sin(j * 2 + t * 2), 12, 12, (230, 244, 255), 3) for j in range(7)]
def s87c(c, t, s): messyroom(c); aibek(c, 820, 1050, .92, t, face="happy", arms="point"); paste(c, tinted('bag', bag_spr(), c.amb), 990, 480); tick(c, 1440, 420, 60, pop(t, .5))
def s87d(c, t, s): mr(c, 'night'); lights(c, [(1510, 360, 460, RIM, .3)]); sidebed(c, 480, 900, mama, t, 'dream'); zzz(c, 560, 560, t); clock(c, 1180, 260, .4, 2, 0, t * 6)
cut(8, 7, (None, flat(s87a), push(1.05, 1.15, 860, 400), 'fade'), ("Бірақ", s87b, push(1.0, 1.1, 1000, 540)), ("сөмкеңді", s87c, push(1.0, 1.1, 960, 560)), (("Ал", 1), flat(s87d), push(1.0, 1.12, 820, 580), 'fade'))
def s88a(c, t, s): vgrad(c, 0, 1080, (24, 30, 80), (74, 70, 140)); moonl(c); aibek(c, 520, 1060, .96, t, face="smile", arms="point"); big_text(c, 1290, 380, "9+ САҒАТ", 170, P_(s, t, WF(8, 8, "тоғыз"))); label(c, 1290, 540, "6–12 жас: күніне 9–12 сағат ұйқы", 46, bg=(40, 60, 140), sc=P_(s, t, WF(8, 8, "сағаттан")))
@disk
def _sky(): A = base(full([(0, (16, 20, 62)), (1, (92, 80, 150))])); stars(A, 260, 900); moon(A, 1640, 170, .24); P.clouds_real(A, 500, 1060, 4, .5, (190, 180, 230), .45); return rgb(A)
def moonl(c): use(c, _sky()); c.amb = (214, 214, 240)
def s88b(c, t, s):
    moonl(c); items = (("ӨСЕСІҢ", "өсесің"), ("ЕСТЕ САҚТАЙСЫҢ", "есте"), ("ТҮС КӨРЕСІҢ", "түс"))
    for j, (w, k) in enumerate(items):
        u = P_(s, t, WF(8, 8, k) - .05); x = 400 + j * 560
        if u < .05: continue
        c.rect(x - 245 * u, 460 - 290 * u, x + 245 * u, 460 + 300 * u, (244, 244, 252), 8, r=36); c.text(x, 700, w, 40 * u, fill=OUT, path=FB)
        if u < .9: continue
        if j == 0: c.rect(x + 130, 210, x + 160, 640, (230, 200, 150), 4); [c.line([(x + 130, 630 - q * 40), (x + 150, 630 - q * 40)], OUT, 3) for q in range(10)]; aibek(c, x - 40, 640, .4 + .07 * ease(clamp((t - at(s, WF(8, 8, k))) / 1.2)), t, face="happy", role="mini")
        if j == 1: brain(c, x, 420, 120, t=t); lights(c, [(x, 420, 200, (255, 240, 160), .4)])
        if j == 2: paste(c, scaled(('dr', int(t * 6) % 6), dragon_spr(int(t * 6) % 6), .36), x - 216, 300); dauren(c, x + 14, 480, .17, t, face="happy", pose="sit", shadow=False)
cut(8, 8, (None, flat(s88a), push(1.0, 1.05), 'fade'), ("Сол", flat(s88b), push(1.0, 1.04), 'whip'), ("Ал", flat(lambda c, t, s: covr(c, t + .2)), push(1.0, 1.15, 960, 640), 'fade'))
def s89(c, t, s): yd(c, 'eve'); cat(c, 760, 960, .8, 'goal', t * 3, True, 'happy'); g = scaled(('gl', 1), tinted('gl', goal_spr(), (216, 206, 230)), .55); x = lerp(1700, 1420, clamp(t / s.dur)); cart(c, x + 330, 980, .6); eskishi(c, x, 990, .6, t, face="smile", walk=t * 5); leaves(c, t, 12)
sh(8, 9, flat(s89), cam=push(1.0, 1.12, 1200, 640), trans='dip')
sh(8, 10, flat(lambda c, t, s: atwindow(c, t, 'eve', dauren, face="happy", arms="up")), cam=push(1.05, 1.15, 950, 480))
def s811(c, t, s): yd(c, 'eve', 1.3, 700, 520, 4); aibek(c, 960, 1100, 1.06, t, face="scared", arms="up"); big_text(c, 960, 740, "ЖО-О-ОҚ!", 140, P_(s, t, WF(8, 11, "ЖО")) * (1 + .03 * math.sin(t * 30)), fill=(255, 90, 80))
sh(8, 11, flat(s811), cam=shake(push(1.0, 1.2, 960, 460), 5), trans='zoom')
def s812a(c, t, s): rf(c, 'dawn', 1.15, 1100, 520, 2); aibek(c, 560, 1060, .96, t, face="smile", arms="point"); cat(c, 200, 1050, .7, 'sit', 0, True, 'happy'); big_text(c, 1290, 250, "ТҮНІ БОЙЫ", 100, P_(s, t, WF(8, 12, "түні")), fill=WHITE); big_text(c, 1290, 370, "НЕ ІСТЕР ЕДІҢ?", 100, P_(s, t, WF(8, 12, "бірінші"))); label(c, 1290, 520, "комментке жаз!", 64, bg=(30, 130, 75), sc=P_(s, t, WF(8, 12, "Комментке"))); world.BUBBLES.clear()
def s812b(c, t, s): rf(c, 'dawn', 1.15, 1100, 520, 2); aibek(c, 560, 1060, .96, t, face="happy", arms="point"); cat(c, 200, 1050, .7, 'sit', 0, True, 'happy'); label(c, 1290, 330, "арнаға жазыл!", 90, bg=(214, 36, 44), sc=P_(s, t, s.start + .1)); label(c, 1290, 520, "бүгін ерте ұйықта!", 72, bg=(50, 70, 150), sc=P_(s, t, WF(8, 12, "бүгін"))); world.BUBBLES.clear()
_a, _ = bounds(8, 12); _m = WF(8, 12, "Арнаға") - .1; sa(_a, _m, flat(s812a), push(1.0, 1.04), 'fade'); sa(_m, E.TL['total'] + .15, flat(s812b), push(1.0, 1.04))
def s_end(c, t, s):
    rf(c, 'dawn', 1.15, 1100, 520, 3); aibek(c, 520, 1070, 1.0, t, face="happy", arms="point"); k = pop(t, .15, .3) * (1 + .03 * math.sin(t * 6)); w, h = 470 * k, 170 * k
    if k > .05: c.rect(1300 - w, 470 - h, 1300 + w, 470 + h, (222, 28, 38), 12, r=44, outline=WHITE); c.text(1300, 425, "АРНАҒА", 120 * k, fill=WHITE, path=FB); c.text(1300, 550, "ЖАЗЫЛ!", 120 * k, fill=WHITE, path=FB)
sa(E.TL['total'] + .15, E.TL['total'] + 3.2, flat(s_end), still(), 'zoom')

SH.sort(key=lambda x: x.start)
for _p, _n in zip(SH, SH[1:]): _p.end = _n.start
# ================================================================ counter over the head, clock pills
NT = E.TAGS; NT.clear()
_fl = [(bounds(5, 8)[0], WF(5, 8, "Сондықтан") - .1), (WF(8, 1, "Дәл") - .1, bounds(8, 2)[0])]     # flashbacks: no counter
NT += [(0, LE(0, 4) + .4, 11), (LS(2, 1) + .2, SC[3]['start'], 1), (SC[3]['start'], SC[4]['start'], 3), (SC[4]['start'], WF(4, 5, "Сегізінші") - .1, 5), (WF(4, 5, "Сегізінші") - .1, SC[5]['start'], 8), (SC[5]['start'], _fl[0][0], 11), (_fl[0][1], _fl[1][0], 11), (_fl[1][1], FALL + .5, 11)]
TM = E.TIMERS; TM.clear()
def tm(a, b, x): TM.append((a, b, x))
tm(LS(0, 2), LE(0, 4) + .3, "ТАҢҒЫ 04:30"); tm(WF(1, 1, "Он"), WF(1, 1, "Ойынның"), "11 КҮН БҰРЫН"); tm(WF(2, 5, "Ол"), WF(2, 5, "Сен") - .1, "02:00"); tm(LS(6, 3), WF(6, 8, "Аспанның"), "ТАҢҒЫ 04:30"); tm(WF(6, 8, "Аспанның"), WF(6, 9, "Есеп") - .1, "ТАҢ АТЫП КЕЛЕДІ!"); tm(LS(8, 1), WF(8, 1, "Дәл") - .1, "ТАҢ")
