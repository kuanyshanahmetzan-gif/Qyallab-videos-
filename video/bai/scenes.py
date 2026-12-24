"""«Егер сен байдың баласы болсаң ше?» — all scenes (16:9), driven by the word timings of the voice."""
from props import *   # noqa
import places as P, world

def P_(s, t, T, d=0.25): return pop(t, at(s, T), d)      # pop-in at an absolute moment
def on(s, t, T): return t >= at(s, T)
def sg(s, t, T, d=0.5): return seg(t, at(s, T), at(s, T) + d)
def sa(T0, T1, fn, cam=None, trans='cut', tdur=0.35): SH.append(Shot(T0, T1, fn, cam=cam, trans=trans, tdur=tdur))
def cut(sc, i, *parts):
    """one voice line -> several shots; part = (word | (word, n) | None, fn, cam, trans)"""
    a, b = bounds(sc, i); T = [a if p[0] is None else WF(sc, i, *(p[0] if isinstance(p[0], tuple) else (p[0],))) - 0.1 for p in parts] + [b]
    for k, p in enumerate(parts): sa(T[k], T[k + 1], p[1], p[2] if len(p) > 2 else push(1.0, 1.08), p[3] if len(p) > 3 else 'cut', 0.45 if len(p) > 3 and p[3] in ('dip', 'fade') else 0.28)
def bg(c, im, amb=None): use(c, im); c.amb = amb
def flash(c, k, col=(255, 255, 255)):
    if k > 0: c.img = Image.blend(c.img, Image.new('RGB', c.img.size, col), min(1, k)); c.d = ImageDraw.Draw(c.img)
def dzing(c, s, t, T, x, y):
    """gold burst with «ДЗЫНЬ!»"""
    k = P_(s, t, T)
    if k > 0: star_x(c, x, y, 150 * k * (1 + .05 * math.sin(t * 14)), (255, 224, 90), 12, 6); big_text(c, x, y, "ДЗЫНЬ!", 74, k, fill=(214, 40, 40), stroke=8)
def spot(c, x, y, r, a=.7): lights(c, [(x, y, r, (255, 236, 180), a)])
def pilot(c, x, y, s, t, flip=False, face="happy"):
    """Aibek behind the helicopter's middle window"""
    f = -1 if flip else 1; q = [(x + f * a * s, y + b * s) for a, b in ((20, -98), (92, -94), (98, 14), (24, 14))]; tmp = Canvas((150, 190, 214)); tmp.aibek(x + f * 58 * s, y + 262 * s, .42 * s, t, face=face, shadow=False); m = Image.new('L', c.img.size, 0); ImageDraw.Draw(m).polygon([(a * SS, b * SS) for a, b in q], fill=255); c.img.paste(tmp.img, (0, 0), m); c.line(q + q[:1], INK, 5 * s); c.line([(q[0][0] + f * 14 * s, q[0][1] + 20 * s), (q[0][0] + f * 8 * s, q[0][1] + 84 * s)], (240, 250, 255), 9 * s)
def hel(c, x, y, s, t, flip=False, on=True, tilt=0.0, face="happy"): heli(c, x, y, s, t, flip, on, tilt); tilt or pilot(c, x, y, s, t, flip, face)
def dust(c, x, y, t, s=1.0): smoke(c, x + 60, y, t, 7, s, 1, (196, 186, 168), .4, 60); smoke(c, x - 60, y, t + .4, 7, s, -1, (196, 186, 168), .4, 60)
SCH = lambda: stadium('school'); GOALBG = lambda: stadium('school', 960); PRO = lambda: stadium('pro')
def chase(c, t, face="scared", chefs=True, x=1130, v=900, ap=True, blur=5, s=.66, off0=0, gap=0):
    city(c, off0 + t * v, blur); c.amb = NIGHT_L; bob = 0
    if chefs: chefs_run(c, t, 500 + gap, 4)
    rider(c, x, 1010, s, t, t * 1.9, 0, 'happy' if int(t) % 3 == 2 else 'calm', face, ap=ap)
    speedlines(c, t, (200, 206, 240), 12) if False else None

# ================================================================ 0. HOOK
def s01(c, t, s):
    bg(c, palace()); hel(c, lerp(150, 430, ease(t / s.dur)), 370 + math.sin(t * 2) * 10, .62, t); giraffe(c, 1470, 1050, .62, mood='chew' if int(t * 4) % 2 else 'calm'); butler(c, 520, 1030, .7, t, arms="wave"); coin_rain(c, t, 12)
    aibek(c, 1000, 1060, .98, t, face="cool", arms="hips"); big_text(c, 960, 120, "БАЙДЫҢ БАЛАСЫ?!", 120, P_(s, t, WF(0, 1, "байдың"))); world.BUBBLES.clear()
sh(0, 1, s01, cam=push(1.0, 1.1, 960, 520))
def s02a(c, t, s): city(c, t * 30); clock(c, 960, 500, 1.05, 11, 50, int(t * 1.0) + 20)
def s02c(c, t, s): chase(c, t + 2, gap=lerp(-700, 40, clamp(t / .9)), x=1200)
cut(0, 2, (None, s02a, push(1.0, 1.12), 'whip'), ("Сен", lambda c, t, s: chase(c, t, chefs=False, x=lerp(700, 1050, ease(t / s.dur))), push(1.0, 1.08), 'whip'), ("Артыңнан", s02c, shake(push(1.03, 1.08), 5)))
def s03a(c, t, s): bg(c, corridor(True), NIGHT_L); clock(c, 960, 480, 1.05, 11, 50 + 10 * ease(t / s.dur), t * 60)
def s03b(c, t, s):
    bg(c, corridor(True), NIGHT_L); k = clamp(t / (s.dur - .5)); door(c, 960, 704, .92, 1 - .1 * int(k * 10)); ghost(c, 1 - k, lambda: bai(c, 960, 700, .5, t, face="sad", arms="wave", shadow=False)); aibek(c, 960, 1210, .92, t, face="sad") if False else None; aibek(c, 520, 1050, .86, t, face="cry", arms="point")
cut(0, 3, (None, s03a, push(1.0, 1.15), 'dip'), ("әкеңнің", s03b, push(1.0, 1.15, 900, 480)))
def s04(c, t, s): chase(c, t + 5, face="scared", chefs=True, gap=-60)
sh(0, 4, s04, cam=shake(push(1.5, 1.7, 1180, 420), 6))
def s05a(c, t, s): rays(c, -t * 3, (30, 60, 110), (40, 80, 140)); clock(c, 960, 480, 1.0, 11 - t * 9, 50 - t * 500, None)
def s05b(c, t, s): vgrad(c, 0, 1080, (24, 26, 44), (52, 46, 70)); spot(c, 960, 520, 700, .8); c.soft_shadow(960, 762, 430, 40, 150); boot(c, 960, 560 + math.sin(t * 3) * 8, 1.75)
cut(0, 5, (None, s05a, push(1.0, 1.12), 'flash'), (("Бәрі",), s05b, push(1.0, 1.15), 'zoom'))

# ================================================================ 1. THE DEAL
def s11a(c, t, s):
    bg(c, SCH()); u = WF(1, 1, "Сенің"); [player(c, x, 860, .5, t + k, k=k, face="smile", walk=t * 6 + k) for k, x in enumerate((1100 + t * 40, 1270 + t * 40, 1440 + t * 40))]; aibek(c, 560, 1040, .92, t, face="smile", arms="hips"); ball(c, 760, 1000, 42, .1, 1040)
def s11b(c, t, s):
    bg(c, school_yard()); k = ease(clamp(t / 1.6)); x = lerp(-500, 900, k); T1 = at(s, WF(1, 1, "жөтеліп")); T2 = at(s, WF(1, 1, "атылып")); T3 = at(s, WF(1, 1, "өшіп")); sm = t < T3; smoke(c, x - 420, 930, t, 10, 1.1, -1, a=.75 if sm else .3); lada(c, x, 1000, 1.02, shake_=1.0 if sm else 0, t=t)
    for j, T in enumerate((T1, T1 + .3)): t < T + 1.0 and big_text(c, 520 + j * 130, 380 - j * 80, "КХЕ!", 90, pop(t, T), fill=WHITE)
    for j in range(3): T = T2 + j * .24; t >= T and t < T + .5 and (star_x(c, x - 470 - j * 30, 860 - j * 46, 100 * pop(t, T, .1), (255, 190, 60), 9, 5), big_text(c, x - 470 - j * 30, 860 - j * 46, "ПАҚ!", 48, pop(t, T, .1), fill=(200, 40, 30), stroke=5))
    aibek(c, 1660, 1040, .86, t, face="surprised" if t < T3 else "think")
cut(1, 1, (None, s11a, push(1.0, 1.1, 760, 560), 'dip'), (("Әкең",), s11b, push(1.0, 1.08, 860, 640), 'whip'))
def s12(c, t, s):
    bg(c, SCH()); k = P_(s, t, WF(1, 2, "Мә"), .4); ake(c, 1240, 1050, .98, t, face="happy" if k else "sad", arms="point" if False else ("phone" if k else "shrug")); aibek(c, 620, 1050, .92, t, face="smile" if k else "think")
    if k: [boot(c, 1240 + dx * k, 620 - 26 * abs(dx) / 80, .5 * k) for dx in (-80, 80)]
sh(1, 2, s12, cam=push(1.0, 1.12, 960, 540))
def s13(c, t, s):
    bg(c, SCH()); aibek(c, 400, 1060, .98, t, face="think", look=(1, 0)); spot(c, 1200, 560, 520, .55); boot(c, 1200, 600, 1.5); label(c, 1020, 260, "керегі: 36", 56, bg=(60, 110, 180), sc=P_(s, t, LS(1, 3))); label(c, 1400, 260, "бутса: 37", 56, bg=(214, 50, 50), sc=P_(s, t, WF(1, 3, "бір")))
sh(1, 3, s13, cam=push(1.0, 1.08, 1000, 540))
sh(1, 4, lambda c, t, s: (bg(c, SCH()), aibek(c, 560, 1060, .9, t, face="sad"), ake(c, 1200, 1050, 1.0, t, face="happy", arms="shrug"), boot(c, 620, 990, .5)), cam=push(1.08, 1.2, 1060, 480))
def s15(c, t, s):
    bg(c, SCH()); erlan(c, 960, 1050, 1.0, t, face="cool"); [drone(c, 960 + sx * (420 + 30 * math.sin(t * 2 + sx)), 330 + 40 * math.sin(t * 3 + sx), .95 * P_(s, t, LS(1, 5) + (.2 if sx < 0 else WF(1, 5, "Екеуін") - LS(1, 5))), t) for sx in (-1, 1) if P_(s, t, LS(1, 5) + (.2 if sx < 0 else WF(1, 5, "Екеуін") - LS(1, 5))) > .1]; world.BUBBLES.clear()
sh(1, 5, s15, cam=push(1.0, 1.1, 960, 500), trans='whip')
def s16a(c, t, s): bg(c, SCH()); a = t * 3.2; aibek(c, 960, 1080, .96, t, face="surprised", look=(math.cos(a) * .8, -1)); drone(c, 960 + math.cos(a) * 560, 250 + math.sin(a) * 90, 1.0 + .2 * math.sin(a), t); [c.line([(960 + math.cos(a - .3 - j * .12) * 560, 250 + math.sin(a - .3 - j * .12) * 90), (960 + math.cos(a - .36 - j * .12) * 560, 250 + math.sin(a - .36 - j * .12) * 90)], WHITE, 5) for j in range(4)]
def s16b(c, t, s): bg(c, SCH()); dim(c, (40, 40, 60), .35); spot(c, 960, 560, 640, .4); palms(c, 960, 960, 1.2)
cut(1, 6, (None, s16a, push(1.0, 1.06)), (("Сен",), s16b, push(1.0, 1.14)), ("Сосын", lambda c, t, s: (bg(c, SCH()), ake(c, 1330, 1040, .82, t, face="smile"), aibek(c, 780, 1060, 1.0, t, face="think", look=(-1, 0))), push(1.1, 1.25, 780, 460)))
sh(1, 7, lambda c, t, s: (bg(c, SCH()), ake(c, 1320, 1040, .82, t, face="smile" if t < 1.2 else "sad"), aibek(c, 740, 1070, 1.04, t, face="angry", arms="shrug")), cam=push(1.05, 1.25, 860, 480))
def sunset(c): bg(c, SCH(), EVE); dim(c, (255, 140, 70), .2)
def s18a(c, t, s): sunset(c); aibek(c, 420, 1050, .82, t, face="sad"); ake(c, 1150, 1050, 1.0, t, face="sad", arms="down")
def s18b(c, t, s): sunset(c); dim(c, (30, 24, 40), .4); palms(c, 960, 980, 1.2); x = 960 + math.sin(t * 5) * 190; rag(c, x, 520 + math.cos(t * 5) * 26, 1.05, math.sin(t * 5) * 14)
cut(1, 8, (None, s18a, push(1.05, 1.3, 1150, 440), 'fade'), ("Тек", s18b, push(1.0, 1.12)))
def rm_night(c): bg(c, myroom(True), NIGHT_L)
def bedbox(c, x, y, w=760, col=((60, 120, 190), (36, 78, 140)), amb=None):
    im = tinted(('bed', w), bed_spr(w, col), amb); paste(c, im, x - w / 2 - 20, y - 240)
@disk
def bed_spr(w, col): A = Art(w + 40, 330, SS, 20, 0); A.box(0, 10, 34, 300, (164, 108, 66), 8, 4); A.box(w - 30, 70, w, 300, (164, 108, 66), 8, 4); A.box(20, 140, w - 20, 262, (250, 248, 240), 10, 4, 14); A.solid(spline([(40, 128), (120, 96), (210, 112), (216, 160), (50, 164)]), (252, 252, 250), 14, ow=4); A.solid(spline([(210, 130), (w * .6, 118), (w - 40, 134), (w - 26, 236), (w * .6, 246), (206, 240)]), col, 24, ow=4); return A.img
def s19a(c, t, s): rm_night(c); u = WF(1, 9, "хабарлама"); bedbox(c, 620, 900, 900, amb=NIGHT_L); aibek(c, 640, 1010, .92, t, face="surprised" if on(s, t, u) else "sad", pose="sit", arms="phone" if on(s, t, u) else "down"); on(s, t, u) and (lights(c, [(640, 560, 300, (150, 200, 255), .6)]), phone_glow(c, 640, 590, .8))
def phone_glow(c, x, y, s): c.rect(x - 34 * s, y - 60 * s, x + 34 * s, y + 60 * s, (40, 44, 56), 5, r=10); c.rect(x - 27 * s, y - 50 * s, x + 27 * s, y + 50 * s, (190, 224, 255), 0, r=5)
def s19b(c, t, s):
    rm_night(c); dim(c, (8, 8, 24), .4)
    def scr():
        vgrad(c, 0, 1080, (32, 40, 92), (90, 50, 130)); c.text(960, 150, "23:41", 90, WHITE); k = P_(s, t, WF(1, 9, "«Бай"))
        if k > .02: c.rect(700, 270, 1220, 640, (252, 250, 244), 6, r=36); c.text(960, 350, "БАЙ ӘКЕ", 92, fill=(200, 150, 30), path=FB); c.text(960, 450, "Бір күн", 62, fill=OUT, path=FB); label(c, 960, 550, "ТЕГІН!", 80, bg=(214, 40, 50), sc=P_(s, t, WF(1, 9, "тегін")) * (1 + .05 * math.sin(t * 10)))
        c.rect(740, 740, 1180, 850, (60, 180, 100), 5, r=50); c.text(960, 795, "ТОЛЫҒЫРАҚ", 50, WHITE)
    device(c, 960, 500, 580, 920, scr, 70)
@disk
def pages_spr(): A = Art(760, 2700, SS, 380, 10); A.box(-340, 0, 340, 2680, ((252, 250, 242), (236, 232, 220)), 10, 4); A.text(0, 90, "КЕЛІСІМШАРТ", 76, INK); rng = random.Random(1); [A.box(-300, 180 + k * 34, -300 + (rng.uniform(420, 600) if k % 7 != 6 else 200), 192 + k * 34, (176, 176, 184), 0, 0) for k in range(73)]; return A.img
def s19c(c, t, s): rm_night(c); dim(c, (8, 8, 24), .4); u = clamp(t / s.dur); paste(c, pages_spr(), 1000 - 380, 130 - 1600 * u ** 1.7); aibek(c, 330, 1060, .95, t, face="surprised", look=(1, 0), arms="shrug"); label(c, 1560, 330, f"{int(lerp(1, 214, u ** .8))} / 214 бет", 72, bg=(214, 50, 50), sc=P_(s, t, WF(1, 9, "Астында")))
def s19d(c, t, s): rm_night(c); aibek(c, 960, 1060, 1.02, t, face="sleep" if int(t * 2) % 3 == 1 else "cool", arms="phone"); phone_glow(c, 960, 560, 1.0); lights(c, [(960, 540, 340, (150, 200, 255), .5)])
def s19e(c, t, s):
    rm_night(c); dim(c, (8, 8, 24), .4); T = WF(1, 9, "басасың"); d = on(s, t, T); k = ease(clamp((t - at(s, T) + .5) / .5)); device(c, 960, 500, 1000, 760, lambda: (vgrad(c, 0, 1080, (250, 250, 252), (228, 232, 240)), c.text(960, 270, "214 бетті оқып шықтыңыз ба?", 52, OUT), c.rect(620, 470 + 10 * d, 1300, 650 + 10 * d, (40, 170, 90) if not d else (30, 130, 66), 7, r=60), c.text(960, 560 + 10 * d, "КЕЛІСЕМІН", 92, WHITE)), 40)
    [c.ell(960, 560, r * (t - at(s, T)) * 900, r * (t - at(s, T)) * 700, None, 6, WHITE) for r in (.6, 1)] if d and t - at(s, T) < .5 else None; finger(c, 1500, 1200, lerp(1420, 1010, k), lerp(980, 640, k), SKIN, 74) if False else thumb_press(c, lerp(1500, 1000, k), lerp(1250, 610, k))
def thumb_press(c, x, y): im = scaled('point', point_spr(), 1.0); paste(c, im, x - 60, y - 20)
@disk
def point_spr(): A = Art(620, 720, SS, 60, 20); A.solid(tube([(300, 470), (470, 660)], [100, 110]), (9, 142, 149), 26, ow=6); A.solid(spline([(150, 250), (260, 200), (380, 300), (420, 430), (330, 520), (210, 470), (130, 370)]), SKN, 30, ow=6); A.solid(tube([(20, 20), (110, 150), (220, 290)], [36, 40, 50]), SKN, 14, ow=6); A.solid(spline([(130, 200), (230, 220), (330, 320), (300, 440), (190, 420), (140, 320)]), SKN, 20, ow=0); [A.solid(tube([(190 + j * 34, 300 + j * 52), (130 + j * 44, 330 + j * 50)], [33, 30]), SKN, 11, ow=5) for j in range(3)]; A.solid(spline([(2, 8), (22, -12), (44, 14), (30, 40)]), (252, 222, 196), 4, ow=2); return A.img
cut(1, 9, (None, s19a, push(1.0, 1.12, 700, 560), 'dip'), ("«Бай", s19b, push(1.0, 1.06), 'zoom'), ("Астында", s19c), ("Сен", s19d, push(1.05, 1.2, 960, 460)), ("Оқымай", s19e, push(1.0, 1.08)))

# ================================================================ 2. THE PALACE
def bigbed_(c): bg(c, palace_bed()); paste(c, bigbed(), 80, 470)
def s21a(c, t, s): bigbed_(c); lights(c, [(245, 330, 520, (255, 244, 200), .5), (1565, 330, 520, (255, 244, 200), .5)]); aibek(c, 960, 850, .44, t, face="sleep" if t < .8 else "surprised", pose="sit", arms="up" if .8 < t < 1.8 else "down")
def s21b(c, t, s): bigbed_(c); k = clamp(t / s.dur); aibek(c, lerp(960, 1500, k), 800, .3, t, face="think", walk=t * 11); [c.ell(980 + j * 34, 806, 7, 3, (120, 20, 34)) for j in range(int(k * 16))]; label(c, 960, 1000 - 830, "0:00".replace("0:00", f"{int(k * 4)}:{int(k * 240) % 60:02d}"), 80, bg=(214, 50, 50), sc=P_(s, t, WF(2, 1, "төрт")))
cut(2, 1, (None, s21a, push(1.0, 1.1, 960, 560), 'dip'), ("шетіне", s21b, push(1.1, 1.0)), (("Төсектің",), lambda c, t, s: (bigbed_(c), aibek(c, 1130, 850, .5, t, face="surprised", pose="sit", look=(1, 0)), butler(c, 1560, 1060, 1.0, t, face="smile")), push(1.05, 1.2, 1480, 500)))
def s22(c, t, s): bigbed_(c); aibek(c, 560, 900, .7, t, face="surprised" if on(s, t, WF(2, 2, "Дәретханаға")) else "smile", pose="sit", look=(1, 0)); butler(c, 1240, 1060, 1.02, t); label(c, 500, 190, "ДӘРЕТХАНА → 2 км", 60, bg=(60, 110, 180), sc=P_(s, t, WF(2, 2, "Дәретханаға"))); world.BUBBLES.clear()
sh(2, 2, s22, cam=push(1.0, 1.12, 1020, 520))
def s23a(c, t, s): bg(c, palace()); fountain(c, 960, 960, t); big_text(c, 960, 745, f"{int(140 * ease(clamp(t / 1.2)))} БӨЛМЕ", 150, P_(s, t, LS(2, 3) + .1))
def fountain(c, x, y, t): pass
def hall(c, amb=None): bg(c, palace_hall(), amb)
def s23b(c, t, s): hall(c); [chef(c, 110 + k * 155 - 240 * (1 - ease(clamp(t / 1.4))), 830, .5, t + k, k=k, arms="phone", tray=True, walk=(t * 9 + k) if t < 1.4 else None) for k in range(12)]; [chef(c, 60 + k * 230 - 300 * (1 - ease(clamp(t / 1.4))), 1060, .66, t + k, k=k + 1, arms="phone", tray=True, walk=(t * 9 + k) if t < 1.4 else None) for k in range(9)]; label(c, 960, 160, "40 АСПАЗ", 90, bg=(214, 50, 50), sc=P_(s, t, WF(2, 3, "қырық")))
@disk
def toast_spr(): A = Art(360, 260, SS, 180, 130); A.solid(spline([(-130, 90), (-140, -30), (-120, -96), (0, -100), (120, -96), (140, -30), (130, 90)]), (206, 146, 84), 14, ow=5); A.solid(spline([(-106, 70), (-114, -24), (-96, -72), (0, -76), (96, -72), (114, -24), (106, 70)]), (248, 216, 156), 12, ow=0); return A.img
def s23c(c, t, s): hall(c); chef(c, 620, 1050, .98, t, face="think", k=1, arms="phone"); clap = on(s, t, WF(2, 3, "қол")); chef(c, 1300, 1050, .98, t, face="happy", k=0, arms="up" if clap else "down"); chef_table(c); paste(c, toast_spr(), 640 - 180, 620); k = 60 * math.sin(t * 6); c.poly([(560 + k, 660), (700 + k, 640), (716 + k, 690), (572 + k, 708)], (255, 232, 120), 4) if True else None; c.line([(700 + k, 670), (900 + k, 610)], INK, 34); c.line([(700 + k, 670), (900 + k, 610)], (190, 196, 206), 22); clap and [big_text(c, 1100 + j * 200, 210 + (j % 2) * 60, "ШАП!", 66, P_(s, t, WF(2, 3, "қол") + j * .25), fill=WHITE) for j in range(3)]
def chef_table(c): paste(c, cloth_spr(), 260, 790)
@disk
def cloth_spr(): A = Art(1400, 330, SS); A.solid([(0, 10), (1390, 10), (1390, 330)] + [(1390 - k * 58, 330) for k in range(1, 24)] + [(0, 330)], ((252, 250, 244), (222, 216, 206)), 14, ow=4); [A.line([(x, 60), (x + 12, 330)], (206, 200, 190), 4) for x in range(60, 1390, 110)]; A.box(0, 0, 1390, 44, (226, 178, 74), 6, 3); return A.img
cut(2, 3, (None, s23a, push(1.0, 1.12, 960, 420), 'dip'), ("Таңғы", s23b, push(1.0, 1.08), 'whip'), ("Біреуі", s23c, push(1.05, 1.15)))
def s24a(c, t, s): hall(c); u = on(s, t, WF(2, 4, "Аузыңды")); aibek(c, 700, 1060, 1.02, t, face="surprised" if u else "think"); butler(c, 1420, 1060, .98, t, arms="point", role="b2") if False else chef(c, 1400, 1060, .98, t, k=2, arms="down"); x = 790 + (math.sin(t * 16) * 26 if u else 120); brush(c, x + 150, 470, 1.0, 180) if False else brush_l(c, x, 482); 
def brush_l(c, x, y): im = scaled(('brushL', 1), brush_spr(), 1.05, True); paste(c, im, x - 80, y - 60); c.line([(x + 500, y + 10), (1322, 560)], INK, 32); c.line([(x + 500, y + 10), (1322, 560)], SKIN, 20); c.ell(x + 500, y + 10, 26, 26, SKIN, 6)
def s24b(c, t, s): hall(c); dim(c, (30, 30, 50), .3); k = P_(s, t, WF(2, 4, "«жақсы»") - .1, .35); aibek(c, 520, 1060, .98, t, face="cool"); k > .02 and thumb(c, 1250, 860, 1.5 * k)
def s24c(c, t, s): hall(c); aibek(c, 520, 1060, .95, t, face="surprised", look=(1, 0)); butler(c, 1420, 1060, .98, t, face="cool"); k = P_(s, t, LS(2, 4) + (WF(2, 4, "біреу", 1) - LS(2, 4)), .3); k > .02 and thumb(c, 1010, 800, 1.1 * k, (44, 44, 54))
cut(2, 4, (None, s24a, push(1.0, 1.1, 860, 520), 'whip'), ("Бас", s24b), ("Оны", s24c, push(1.0, 1.1, 1000, 520)))
sh(2, 5, lambda c, t, s: (hall(c), aibek(c, 960, 1000, .62, t, face="sad", arms="shrug")), cam=push(1.0, 1.35, 960, 640))
def tabl(c, t, inner, face="sad", x=960):
    hall(c); dim(c, (24, 24, 44), .35); device(c, x, 480, 1180, 760, inner)
def dadscr(c, t, talk=True): bg(c, office()); bai(c, 960, 1190, 1.12, t, face="smile")
@disk
def office(): A = room((96, 78, 70), (76, 60, 56), (60, 40, 32), (44, 30, 26), 800, 0, 30); A.box(420, 120, 1500, 640, (40, 32, 34), 8, 4); A.solid([(440, 140), (1480, 140), (1480, 620), (440, 620)], ((120, 176, 220), (232, 220, 200)), 0, ow=0); rng = random.Random(2); [A.box(x, 620 - h, x + 80, 618, (110, 130, 160), 3, 2) for x, h in ((450 + i * 86, rng.uniform(80, 300)) for i in range(12))]; [A.box(x, 130, x + 12, 630, (40, 32, 34), 2, 0) for x in (770, 1130)]; return rgb(A)
def s26a(c, t, s): hall(c); k = ease(clamp(t / .6)); butler(c, 1340, 1060, 1.0, t, arms="phone", role=None); aibek(c, 660, 1060, .96, t, face="smile", look=(1, 0)); device(c, lerp(1340, 1000, k), 640, 260, 170, lambda: c.rect(0, 0, 1920, 1080, (150, 200, 240)), 16)
def s26b(c, t, s): tabl(c, t, lambda: dadscr(c, t)); on(s, t, WF(2, 6, "қолы")) and (label(c, 960, 780, "қолы: тап-таза", 56, bg=(40, 150, 90), sc=P_(s, t, WF(2, 6, "қолы"))))
cut(2, 6, (None, s26a), ("Экранда", s26b, push(1.0, 1.12)))
sh(2, 7, lambda c, t, s: tabl(c, t, lambda: dadscr(c, t)), cam=push(1.12, 1.24, 960, 470))
sh(2, 8, lambda c, t, s: (tabl(c, t, lambda: (c.rect(0, 0, 1920, 1080, (12, 14, 20)), ghost(c, .35, lambda: aibek(c, 960, 1100, 1.0, t, face="sad", shadow=False)), c.rect(330, 478 - 170 * max(0, .15 - t) * 6, 1590, 482 + 170 * max(0, .15 - t) * 6, (220, 235, 255)) if t < .25 else None))), cam=push(1.05, 1.0))
def s29(c, t, s): hall(c); aibek(c, 560, 1060, .92, t, face="sad"); butler(c, 1240, 1060, 1.0, t, face="smile"); k = P_(s, t, WF(2, 9, "автоматты")); label(c, 620, 170, "АВТОМАТТЫ ХАБАРЛАМА", 54, bg=(120, 120, 134), sc=k); label(c, 620, 280, "«Сені жақсы көремін» № 4 812", 40, bg=(214, 90, 110), sc=k)
sh(2, 9, s29, cam=push(1.0, 1.1, 960, 520))
def s210a(c, t, s): vgrad(c, 0, 1080, (30, 26, 46), (70, 50, 40)); spot(c, 960, 500, 800, .7); card(c, 960, 500 + math.sin(t * 2.4) * 10, 1.7 * pop(t, .05, .4), 6 * math.sin(t * 1.6)); on(s, t, WF(2, 10, "Шегі")) and big_text(c, 960, 170, "ШЕГІ ЖОҚ: ∞", 110, P_(s, t, WF(2, 10, "Шегі")))
def s210b(c, t, s): hall(c); coin_rain(c, t, 22); aibek(c, 960, 1060, 1.02, t, face="happy", arms="up"); T = WF(2, 10, "Дзынь"); card(c, 1260, 330, .5, -12); dzing(c, s, t, T, 480, 330); flash(c, .8 - (t - at(s, T)) * 3) if on(s, t, T) else None
cut(2, 10, (None, s210a, push(1.0, 1.1), 'zoom'), ("Дзынь", s210b, push(1.0, 1.1)))
def s211(c, t, s): vgrad(c, 0, 1080, (16, 14, 30), (44, 30, 40)); spot(c, 960, 460, 700, .45 + .1 * math.sin(t * 5)); card(c, 960, 460, 1.5, 3 * math.sin(t * 1.3)); label(c, 960, 820, "БАҒАСЫ: ???", 80, bg=(120, 24, 30), sc=P_(s, t, WF(2, 11, "бағасын"))); on(s, t, WF(2, 11, "тегін")) and (clock(c, 1560, 300, .42, 9, t * 20, t * 60))
sh(2, 11, s211, cam=push(1.0, 1.15, 960, 480), trans='fade')

# ================================================================ 3. DZING
def s31a(c, t, s): bg(c, school_yard()); k = ease(clamp(t / (s.dur - .3))); y = lerp(150, 470, k); hel(c, lerp(300, 960, k), y, 1.0, t); dust(c, 960, 960, t, 1.3) if k > .5 else None; dzing(c, s, t, LS(3, 1), 1560, 250) if t < 1.3 else None; [boy2, dauren][0](c, 1560, 1040, .7, t, face="surprised")
def s31b(c, t, s):
    bg(c, street_day()); k = ease(clamp(t / 1.6)); x = lerp(480, 1440, k); y = 560 - math.sin(k * math.pi) * 330; label(c, 480, 720, "ҮЙ", 64, bg=(200, 150, 40)); label(c, 1440, 720, "МЕКТЕП", 64, bg=(62, 104, 170)); c.line([(560, 860), (1360, 860)], WHITE, 8); [c.poly([(a, 860), (a + d * 30, 840), (a + d * 30, 880)], WHITE, 3) for a, d in ((560, 1), (1360, -1))]; label(c, 960, 720, "18 қадам", 60, bg=(214, 50, 50), sc=P_(s, t, WF(3, 1, "арғы"))); hel(c, x, y, .55, t)
cut(3, 1, (None, s31a, push(1.0, 1.08), 'flash'), (("Мектеп", 1), s31b, push(1.0, 1.06), 'whip'))
def s32a(c, t, s):
    bg(c, school_yard()); hel(c, 1330, lerp(330, 560, ease(t / 1.6)), .95, t); dust(c, 1330, 960, t, 1.5); T = at(s, WF(3, 2, "ұшып")); k = clamp((t - T) / 1.3)
    (bald if k > 0 else director)(c, 560, 1050, .95, t, face="scared" if k > 0 else "pain", arms="up" if k > 0 else "down")
    if k > 0: wig(c, lerp(560, -80, k), 300 - math.sin(k * 2.6) * 220, .95, k * 540)
def s32b(c, t, s): bg(c, school_yard()); T = WF(3, 2, "Оған"); d = on(s, t, T); (director if d else bald)(c, 1100, 1060, 1.0, t, "happy" if d else "sad", "up" if d else "down"); d and wig(c, 1100, 1060 - 770, 1.05, 0, (236, 186, 60)); aibek(c, 540, 1060, .92, t, face="cool", arms="point" if d else "down"); d and (card(c, 810, 480, .32, 8), dzing(c, s, t, T, 1480, 340), coin_rain(c, t, 10))
cut(3, 2, (None, s32a, shake(push(1.0, 1.08, 800, 540), 4)), (("Директор", 1), s32b, push(1.0, 1.1)))
def cls(c, txt=(), col=(246, 246, 236)): bg(c, classroom()); [c.text(960, 230 + k * 110, x, 100, fill=col, path=FB) for k, x in enumerate(txt)]
sh(3, 3, lambda c, t, s: (cls(c, ("7 × 8 = ?",)), saule(c, 1360, 1060, 1.0, t, face="smile"), aibek(c, 520, 1060, .9, t, face="think")), cam=push(1.0, 1.1, 1000, 500), trans='whip')
sh(3, 4, lambda c, t, s: (cls(c, ("",)), c.text(1160, 280, "7 × 8 = 40...", 92, fill=(246, 246, 236), path=FB), aibek(c, 520, 1060, 1.05, t, face="think", arms="shrug")), cam=push(1.05, 1.15, 860, 480))
def s35(c, t, s): cls(c, ("7 × 8 = 40...",)); T = WF(3, 5, "Бес"); T2 = WF(3, 5, "алты"); saule(c, 1340, 1060, 1.0, t, face="happy", arms="up"); aibek(c, 480, 1060, .9, t, face="cool", arms="hips"); on(s, t, T) and (big_text(c, 910, 440, "5", 230, P_(s, t, T), fill=(255, 90, 80)) if not on(s, t, T2) else big_text(c, 910, 440, "6", 270, P_(s, t, T2)))
sh(3, 5, s35, cam=push(1.0, 1.1, 1000, 500))
def s36a(c, t, s): bg(c, school_yard()); k = clamp(t / s.dur); aibek(c, lerp(700, 1200, k), 1050, .9, t, face="cool", walk=t * 7); x = lerp(260, 760, k); erlan(c, x, 1060, .95, t, face="pain", arms="bags", walk=t * 7); [bag(c, x + sx * 142, 760, .9 + .1 * sx) for sx in (-1, 1)]
@disk
def bag_spr(): A = Art(260, 320, SS, 130, 60); A.line([(math.cos(a) * 46, math.sin(a) * 46) for a in np.linspace(math.pi, 2 * math.pi, 14)], INK, 20); A.line([(math.cos(a) * 46, math.sin(a) * 46) for a in np.linspace(math.pi, 2 * math.pi, 14)], (40, 90, 140), 11); A.solid(spline([(-90, 20), (0, -10), (90, 20), (104, 200), (0, 224), (-104, 200)]), ((62, 126, 196), (34, 80, 140)), 26, ow=5); A.box(-66, 104, 66, 190, (52, 110, 176), 10, 4, 14); A.line([(-50, 124), (50, 124)], (240, 200, 80), 6); return A.img
def bag(c, x, y, s): paste(c, scaled(('bag', s), bag_spr(), s), x - 130 * s, y - 60 * s)
def goalside(c, t, bow=0): bg(c, GOALBG()); erlan(c, 1330, 740 + 0, .44, t, face="smile", arms="point" if False else "shrug")
cut(3, 6, (None, s36a), ("Футболда", lambda c, t, s: (goalside(c, t), aibek(c, 560, 1070, .92, t, face="surprised"), ball(c, 760, 1010, 44, .1, 1052)), push(1.0, 1.2, 1050, 560), 'whip'))
sh(3, 7, lambda c, t, s: (bg(c, GOALBG()), erlan(c, 1240, 1060, .98, t, face="happy", arms="shrug"), aibek(c, 560, 1060, .9, t, face="cool"), ball(c, 760, 1010, 44, .1, 1052)), cam=push(1.05, 1.15, 1100, 500))
def shot(c, t, x0=780, y0=1000, x1=960, y1=600, d=.5):
    k = clamp(t / d); ball(c, lerp(x0, x1, k), lerp(y0, y1, k) - math.sin(k * math.pi) * 90, lerp(44, 20, k), t * 2 if k < 1 else .3)
def s38a(c, t, s): goalside(c, t); [ball(c, 760 + k * 48 + (k % 3) * 9, 672 - (k // 9) * 34, 19, k * .13) for k in range(min(9, int(t * 9)))]; aibek(c, 560, 1070, .92, t, face="happy", arms="shrug"); shot(c, (t * 2.2) % 1 / 1.2, x1=860 + 200 * (int(t * 2.2) % 2)); score(c, 960, 130, f"{min(47, int(t * 27))} : 0", P_(s, t, LS(3, 8)))
def score(c, x, y, tx, k=1.0): k > .02 and (c.rect(x - 250 * k, y - 80 * k, x + 250 * k, y + 80 * k, (20, 24, 34), 8, r=16), c.text(x, y, tx, 110 * k, fill=(255, 190, 50), path=FB))
def s38b(c, t, s): bg(c, SCH()); audience(c, t, 900, 2, 2, "happy", clap=1.0); aibek(c, 960, 1080, 1.0, t, face="happy" if not on(s, t, WF(3, 8, "Бір")) else "sad")
def s38c(c, t, s): bg(c, GOALBG()); aibek(c, 960, 1060, 1.0, t, face="sleep" if t > 1 else "think"); [ball(c, 300 + k * 74 + (800 if k > 5 else 0), 1000 - (k % 3) * 30, 40, k * .1, 1040 - (k % 3) * 30) for k in range(12)]; score(c, 1560, 160, "47 : 0")
cut(3, 8, (None, s38a, push(1.0, 1.08), 'whip'), ("Бәрі", lambda c, t, s: s38b(c, t, s)), (("Бір",), s38c, push(1.05, 1.2, 960, 460)), ("Тек", lambda c, t, s: (bg(c, GOALBG()), aibek(c, 620, 1060, .92, t, face="think", look=(1, 0)), dauren(c, lerp(1800, 1240, ease(clamp(t / 1.0))), 1060, .96, t, face="think", walk=t * 9 if t < 1 else None)), push(1.0, 1.08, 1000, 540)))
def s39(c, t, s): bg(c, GOALBG()); aibek(c, 600, 1060, .94, t, face="surprised" if on(s, t, WF(3, 9, "жирафың")) else "cool", arms="hips"); dauren(c, 1240, 1060, 1.0, t, face="cool", arms="hips")
sh(3, 9, s39, cam=push(1.04, 1.18, 1080, 480))
def b1(c, t, s): bg(c, GOALBG()); aibek(c, 960, 1070, 1.05, t, face="cool", arms="hips"); card(c, 1330, 420, .5, 10) if t > .6 else None
def b2(c, t, s): bg(c, park()); T = WF(3, 10, "Жираф"); k = pop(t, .35, .35); k > .05 and giraffe(c, 1240, 1050, .68 * k if k < .98 else .68, mood='chew' if int(t * 5) % 2 else 'calm'); aibek(c, 520, 1050, .84, t, face="surprised" if k > .3 else "happy", look=(1, -1)); dzing(c, s, t, WF(3, 10, "Дзынь"), 520, 170) if t < 1.1 else None
def b3(c, t, s): bg(c, PRO()); [player(c, 300 + k * 260 + (190 if k > 1 else 0), 1000 + (k % 2) * 30, .82, t + k, k=k, face="happy", arms="wave" if k % 2 else "down") for k in range(5)]; aibek(c, 900, 1070, .92, t, face="cool", arms="hips"); dzing(c, s, t, WF(3, 10, "Дзынь", 1), 960, 190) if t < 1.1 else None; label(c, 960, 190, "«АЙБЕК» ФУТБОЛ КЛУБЫ", 66, bg=(30, 50, 110), sc=pop(t, 1.1))
def b4(c, t, s): bg(c, moon_plot()); dzing(c, s, t, WF(3, 10, "Дзынь", 2), 430, 200) if t < 1.2 else None; y = 960 - abs(math.sin(t * 2.2)) * 90; aibek(c, 1240, y, .62, t, face="happy", arms="up", shadow=False); helmet(c, 1240, y, .62); c.soft_shadow(1240, 965, 70, 12, 110)
def b5(c, t, s): bg(c, moon_plot()); [(f(c, x, 1000, .78, t, face="happy", arms="think"), helmet(c, x, 1000, .78), cone(c, x + 45, 585, .62)) for f, x in ((aibek, 470), (dauren, 1230))]; on(s, t, WF(3, 10, "жеп")) and c.text(850, 330, "ням-ням", 60, WHITE)
cut(3, 10, (None, b1, push(1.05, 1.15, 1000, 480)), ("Дзынь", b2, push(1.0, 1.06), 'flash'), (("Дзынь", 1), b3, push(1.0, 1.06), 'flash'), (("Дзынь", 2), b4, push(1.0, 1.06), 'flash'), ("Ең", b5, push(1.0, 1.08)))
sh(3, 11, lambda c, t, s: (bg(c, park(True), EVE), giraffe(c, 1560, 1050, .62), aibek(c, 520, 1060, .9, t, face="surprised"), dauren(c, 960 if not on(s, t, WF(3, 11, "Мен")) else lerp(960, 1200, clamp(t - at(s, WF(3, 11, "Мен")))), 1060, .96, t, face="happy", arms="wave" if on(s, t, WF(3, 11, "Мен")) else "down")), cam=push(1.0, 1.1, 900, 520), trans='fade')
def s312a(c, t, s): bg(c, park(True), EVE); giraffe(c, 1360, 1050, .66); aibek(c, 560, 1060, .9, t, face="sad", look=(-1, 0)); k = clamp(t / 1.5); dauren(c, lerp(400, -160, k), 960, .6, t, face="happy", walk=t * 14)
def s312b(c, t, s): bg(c, park(True), EVE); giraffe_face(c, 960, 430, 1.05 + .03 * math.sin(t * 2), 'closed' if .9 < t < 1.05 else 'calm')
def s312c(c, t, s): bg(c, park(True), EVE); aibek(c, 960, 1240, 1.45, t, face="think" if t < .8 else "cool")
def s312d(c, t, s): bg(c, park(True), EVE); giraffe(c, 1300, 1050, .66, mood='chew' if int(t * 3) % 2 else 'calm'); aibek(c, 600, 1060, .86, t, face="think"); k = clamp((t - .6) / 1.8); c.ell(lerp(-80, 2000, k), 860 - abs(math.sin(k * 14)) * 60, 60, 60, None, 6, (176, 140, 80)); [c.text(960 + j * 60, 260, "•", 90 * P_(s, t, WF(3, 12, "Әңгіме") + .5 + j * .5) + 1, WHITE) for j in (-1, 0, 1) if P_(s, t, WF(3, 12, "Әңгіме") + .5 + j * .5 + .5) > .1]
cut(3, 12, (None, s312a, push(1.0, 1.06)), (("Жираф", 1), s312b, push(1.0, 1.08)), (("Сен", 1), s312c, push(1.0, 1.08)), ("Әңгіме", s312d, push(1.0, 1.05)))

# ================================================================ 4. THE LAST PAGE
def s41a(c, t, s): bg(c, palace(True), NIGHT_L); lights(c, [(960, 640, 420, (255, 210, 120), .3)])
def film(c, t): vgrad(c, 0, 1080, (120, 190, 240), (210, 236, 250)); giraffe(c, 1040, 700, .42, t * 1.5); c.rect(0, 510, 1920, 560, (110, 160, 80)); wig(c, 760 + math.sin(t * 3) * 60, 200, .7, t * 200)
def s41b(c, t, s): bg(c, cinema()); inside(c, (322, 72, 1598, 538), lambda: film(c, t)); label(c, 960, 610, "200 ОРЫНДЫҚ", 60, bg=(214, 50, 50), sc=P_(s, t, WF(4, 1, "екі")) if t < 2.6 else 0)
def s41c(c, t, s):
    vgrad(c, 0, 1080, (30, 18, 32), (14, 8, 16)); lights(c, [(960, -100, 1100, (170, 200, 255), .32 + .06 * math.sin(t * 9))]); [paste(c, scaled(('row', j), seat_row(), .62 + j * .14), 960 - 960 * (.62 + j * .14) + (60 if j % 2 else 0), 270 + j * 128) for j in range(4)]; L = on(s, t, WF(4, 1, "күлкіңе") - .1); c.amb = (206, 206, 240); aibek(c, 960, 1130, .8, t, face="sad" if on(s, t, WF(4, 1, "ешкім")) else "happy" if L else "think", pose="sit"); big_text(c, 1330, 330, "ХА-ХА!", 90, P_(s, t, WF(4, 1, "күлкіңе")), fill=WHITE) if L and not on(s, t, WF(4, 1, "ешкім")) else None
cut(4, 1, (None, s41a, push(1.0, 1.1), 'dip'), (("Үйде",), s41b, push(1.0, 1.08)), ("Сен", s41c, push(1.0, 1.15, 960, 620)))
def s42a(c, t, s): bg(c, myroom(True), NIGHT_L); aibek(c, 930, 1050, .92, t, face="think", arms="think", look=(1, 0)); [c.line([(1130 + j * 34 + 12 * math.cos(a), 330 + 60 * (j + 1) * .5 * math.sin(a)) for a in np.linspace(-1, 1, 8)], (255, 240, 180), 6) for j in range(3) if int(t * 3) % 4 > j]; dim(c, (255, 200, 130), .1)
def s42b(c, t, s): bg(c, garage(True), (255, 236, 214)); k = ease(clamp(t / 1.2)); smoke(c, lerp(-700, 760, k) - 420, 900, t, 9, 1.0, a=.6); lada(c, lerp(-700, 760, k), 990, 1.05, shake_=1, t=t); on(s, t, WF(4, 2, "келді") - .3) and ake(c, 1500, 1050, .9, t, face="happy", arms="wave"); dim(c, (255, 200, 130), .1)
def s42c(c, t, s): bg(c, palace_hall(), DARK_L); dim(c, (10, 14, 50), .55); lights(c, [(960, 330, 560, (170, 190, 255), .4)]); aibek(c, 960, 1040, .74, t, face="sad", arms="think")
cut(4, 2, (None, s42a, push(1.0, 1.1, 1100, 500), 'fade'), ("«Жигули»", s42b, push(1.0, 1.06)), ("Бұл", s42c, push(1.0, 1.2, 960, 600), 'fade'))
def cor(c, locks=0, op=0.0, ds=.92): bg(c, corridor(True), COR_L); door(c, 960, 704, ds, op, locks)
def secdesk(c, t, face="cool", x=1330, arms="down"): sec(c, x, 1040, .86, t, face=face, arms=arms); bottom_desk(c, x - 270, x + 270, 760)
def s43a(c, t, s): cor(c); k = clamp(t / s.dur); aibek(c, 960, lerp(1080, 900, k), lerp(.95, .55, k), t, face="think", walk=t * 8)
cut(4, 3, (None, s43a), ("Дәліздің", lambda c, t, s: (cor(c), aibek(c, 640, 1060, .5, t, face="surprised")), push(1.5, 1.0, 960, 330)), ("Алдында", lambda c, t, s: (cor(c), aibek(c, 560, 1060, .82, t, face="think", look=(1, 0)), secdesk(c, t, "think")), push(1.0, 1.1, 1100, 540)))
def s44(c, t, s):
    cor(c); aibek(c, 420, 1060, .84, t, face="sad" if on(s, t, WF(4, 4, "екі")) else "smile", look=(1, 0)); secdesk(c, t, "smile"); T = WF(4, 4, "екі"); k = P_(s, t, T)
    if k > .02: c.rect(820 - 150 * k, 330 - 170 * k, 820 + 150 * k, 330 + 170 * k, WHITE, 6, r=12); c.rect(820 - 150 * k, 330 - 170 * k, 820 + 150 * k, 330 - 90 * k, (214, 50, 50), 6, r=12); c.text(820, 330 - 130 * k, "СЕЙСЕНБІ", 46 * k, WHITE); c.text(820, 385, "2041", 110 * k, fill=OUT, path=FB)
sh(4, 4, s44, cam=push(1.0, 1.1, 1050, 540))
def s45a(c, t, s): cor(c); aibek(c, 560, 1060, .92, t, face="cool", arms="point"); card(c, 900, 470, .55, 6 * math.sin(t * 3)); spot(c, 900, 470, 260, .5); secdesk(c, t, "think", 1450); label(c, 560, 190, "1 САҒАТ САТЫП АЛАМЫН!", 60, bg=(200, 150, 40), sc=P_(s, t, WF(4, 5, "Бір")))
def s45b(c, t, s): vgrad(c, 0, 1080, (40, 8, 14), (90, 14, 20)); r = on(s, t, WF(4, 5, "қып-қызыл") - .1); lights(c, [(960, 520, 760, (255, 70, 50) if r else (255, 220, 120), .5 + .25 * math.sin(t * 12))]); card(c, 960, 520, 1.7, 4 * math.sin(t * (30 if r else 2)), r)
cut(4, 5, (None, s45a, push(1.0, 1.1, 900, 520)), (("Карта", 1), s45b, push(1.0, 1.12), 'zoom'))
def s46(c, t, s): cor(c); aibek(c, 480, 1060, .88, t, face="surprised"); secdesk(c, t, "think", arms="down"); T = WF(4, 6, "сатылмайды"); k = P_(s, t, T); k > .02 and (c.rect(960 - 430 * k, 250 - 80 * k, 960 + 430 * k, 250 + 80 * k, (214, 36, 44), 10, r=18), c.text(960, 250, "САТЫЛМАЙДЫ", 100 * k, WHITE)); world.BUBBLES.clear()
sh(4, 6, s46, cam=push(1.05, 1.15, 1100, 520))
def s47a(c, t, s): cor(c); aibek(c, 960, 1060, 1.0, t, face="surprised", arms="hips"); [chek(c, 960 + (k - 2.5) * 210 * min(1, t * 1.6), 860 - 430 * math.sin(min(1, t * 1.1 + k * .05) * 1.9) * (1 if k % 2 else .7), .3, -2, 30 * math.sin(t * 2 + k)) for k in range(6)]
def s47b(c, t, s): cor(c); dim(c, (8, 8, 26), .5); chek(c, 1160, 520, 1.5, 0, 2 * math.sin(t * 2)); aibek(c, 430, 1080, .95, t, face="scared", look=(1, 0)); on(s, t, WF(4, 7, "теңгемен")) and (c.text(690, 300, "₸", 190, fill=GOLD, path=FB), cross(c, 690, 300, 90, P_(s, t, WF(4, 7, "жазылмаған"))))
cut(4, 7, (None, s47a), ("Бағасы", s47b, push(1.0, 1.1, 1060, 520)))
def item(i):
    def f(c, t, s):
        vgrad(c, 0, 1080, (22, 22, 46), (52, 34, 60)); spot(c, 620, 560, 620, .5); y = lerp(1300, 530, ease(clamp(t / .3))); chek(c, 1400, y, 1.5, i, 2 * math.sin(t * 2.4))
        if i == 0: heli(c, 640, 560, .95, t)
        elif i == 1: ball(c, 620, 470, 160 - 40, t * .4) if False else (ball(c, 620, 560, 120, t * .3), [player(c, 620 + sx * 330, 980, .72, t, k=k, face="smile") for k, sx in enumerate((-1, 1))])
        elif i == 2: paste(c, moon_spr(SS), 620 - 300, 260)
        elif i == 3: giraffe(c, 540, 1050, .68, mood='chew' if int(t * 5) % 2 else 'calm')
        else: cone(c, 620, 620, 2.0)
    return f
_w = ("Тікұшақ", "Футбол", "Айдағы", "Жираф", "Балмұздақ"); cut(4, 8, *[(None if k == 0 else w, item(k), push(1.0, 1.06), 'cut' if k == 0 else 'whip') for k, w in enumerate(_w)])
def s49a(c, t, s): cor(c); dim(c, (8, 8, 26), .55); k = ease(clamp(t / 1.2)); chek(c, 960, lerp(700, 330, k), 1.45, -1)
def s49b(c, t, s): cor(c); dim(c, (8, 8, 26), .55); chek(c, 960, -60, 1.45, -1); k = P_(s, t, WF(4, 9, "қалған")); c.rect(560, 560, 1360, 830, (252, 250, 242), 7, r=12); c.text(960, 620, "ӘКЕҢНІҢ САҒАН ҚАЛҒАН УАҚЫТЫ", 35, OUT); big_text(c, 960, 736, "0", 190 * (1 + .04 * math.sin(t * 8)), P_(s, t, WF(4, 9, "нөл")), fill=(220, 36, 44), stroke=6); aibek(c, 240, 1080, .82, t, face="scared", look=(1, 0))
cut(4, 9, (None, s49a, push(1.0, 1.05)), ("«Әкеңіздің", s49b, push(1.0, 1.12, 960, 640)))
@disk
def lastpage_spr(): A = Art(960, 1000, SS, 480, 20); A.shadow([(-440, 0), (440, 0), (440, 960), (-440, 960)], 14, .5, 8, 14); A.box(-440, 0, 440, 960, ((253, 251, 243), (236, 232, 220)), 12, 5); A.text(300, 60, "214-бет", 44, (150, 60, 60)); rng = random.Random(6); [A.box(-380, 130 + k * 40, -380 + rng.uniform(600, 760), 144 + k * 40, (184, 184, 190), 0, 0) for k in range(9)]; [A.text(0, 640 + k * 20, x, 14, INK) for k, x in enumerate(("Төлем әкеңіздің уақытымен алынады.", "Түн ортасынан кейін қайтарылмайды."))]; return A.img
def s410a(c, t, s): cor(c); dim(c, (8, 8, 26), .5); u = clamp(t / 1.0); paste(c, pages_spr(), 960 - 380, 100 - 1800 * u) if u < 1 else paste(c, lastpage_spr(), 480, 60); aibek(c, 250, 1080, .85, t, face="think", look=(1, 0)); label(c, 1600, 260, f"{int(214 * u)} / 214", 70, bg=(214, 50, 50))
def s410b(c, t, s):
    cor(c); dim(c, (8, 8, 26), .5); paste(c, lastpage_spr(), 480, 60 - 240); k = ease(clamp(t / .7)); x, y = lerp(1700, 960, k), lerp(1000, 480, k); r = 400; c.line([(x + 290, y + 280), (x + 560, y + 560)], INK, 74); c.line([(x + 290, y + 280), (x + 560, y + 560)], (130, 78, 46), 54); c.ell(x, y, r, r, (252, 252, 248), 0); c.ell(x, y, r, r, None, 34, INK); c.ell(x, y, r - 7, r - 7, None, 22, (222, 176, 72))
    if k > .95: a = P_(s, t, WF(4, 10, "«Төлем")); b = P_(s, t, WF(4, 10, "Түн")); [c.text(x, y - 170 + j * 74, q, 52 * a + 1, fill=OUT, path=FB) for j, q in enumerate(("Төлем әкеңіздің", "уақытымен алынады."))] if a > .05 else None; [c.text(x, y + 40 + j * 74, q, 49 * b + 1, fill=(214, 36, 44), path=FB) for j, q in enumerate(("Түн ортасынан кейін", "қайтарылмайды."))] if b > .05 else None
cut(4, 10, (None, s410a), ("Ең", s410b, push(1.0, 1.05)))
sh(4, 11, lambda c, t, s: (cor(c), dim(c, (10, 10, 40), .35), aibek(c, 960, 1080, 1.05, t, face="cry" if t > 1 else "sad")), cam=push(1.05, 1.3, 960, 440), trans='fade')
def s412(c, t, s): cor(c); aibek(c, 560, 1060, .92, t, face="surprised" if not on(s, t, WF(4, 12, "Сізде")) else "scared", look=(1, 0)); butler(c, 1260, 1060, 1.0, t, face="think"); k = P_(s, t, WF(4, 12, "Сізде")); k > .05 and clock(c, 900, 300, .5 * k, 8, 0, t * 6)
sh(4, 12, s412, cam=push(1.0, 1.1, 1000, 520))

# ================================================================ 5. GIVING IT ALL BACK
def back(c, s, t, T, txt, x=1500, y=170): label(c, x, y, txt, 66, bg=(36, 150, 86), sc=P_(s, t, T))
def s51a(c, t, s): cor(c); aibek(c, 960, 1070, .98, t, face="scared", walk=t * 15); [chek(c, 960 + sx * (260 + 40 * math.sin(t * 5 + sx)), 420 + 60 * math.sin(t * 4 + sx * 2), .3, -2, 20 * sx) for sx in (-1, 1)]
def s51b(c, t, s): bg(c, palace(True), NIGHT_L); k = ease(clamp(t / (s.dur))) ** 2; heli(c, lerp(900, 1750, k), lerp(520, 150, k), .9, t, tilt=6); aibek(c, 420, 1050, .86, t, face="smile", arms="wave"); back(c, s, t, WF(5, 1, "Үш"), "+ 3 ЖЫЛ", 560)
def s51c(c, t, s): bg(c, PRO()); [player(c, 760 + k * 300, 1040 + (k % 2) * 20, .88, t + k, k=k, face="cry", arms="wave" if k % 2 == 0 else "down") for k in range(4)]; [tears(c, 760 + k * 300, 500 + (k % 2) * 20, .88, t + k * .3) for k in range(4)]; aibek(c, 330, 1060, .9, t, face="sad", arms="wave"); back(c, s, t, WF(5, 1, "Клубты") + .5, "+ 9 ЖЫЛ", 400)
def s51d(c, t, s): c.img = space_bg().copy(); c.d = ImageDraw.Draw(c.img); paste(c, moon_spr(SS), 1180 - 300, 200); c.amb = NIGHT_L; aibek(c, 420, 1080, .95, t, face="think" if t < 1.5 else "cool", arms="shrug", look=(1, -1), shadow=False); back(c, s, t, WF(5, 1, "оңай"), "+ 5 ЖЫЛ", 1180, 120)
cut(5, 1, (None, s51a, shake(push(1.0, 1.1), 6), 'whip'), ("Тікұшақты", s51b, push(1.0, 1.04), 'whip'), ("Клубты", s51c, push(1.0, 1.06), 'whip'), ("Айды", s51d, push(1.0, 1.08), 'whip'))
_sh = [WF(5, 2, "Шырт", k) for k in range(3)]
def s52(c, t, s):
    n = sum(on(s, t, T) for T in _sh); cor(c, 0); y0 = 704
    for i in range(5):
        y = y0 + (-545 + i * 104) * .92; T = at(s, _sh[i]) if i < 3 else 1e9
        if t < T: paste(c, scaled('lock', lock_spr(), .57), 960 - 37, y - 41)
        else: k = t - T; k < .9 and (paste(c, scaled('lock', lock_spr(), .57, False, int(-k * 300 / 12) * 12), 960 - 37 + k * 260, y - 41 + k * k * 900 - k * 200), big_text(c, 1240, y, "ШЫРТ!", 64, pop(k, 0, .15), fill=WHITE))
sh(5, 2, s52, cam=push(1.0, 1.7, 960, 330), trans='fade')
def s53a(c, t, s): bg(c, palace(True), NIGHT_L); (sx, sy), (hx, hy) = giraffe(c, 1100, 1040, .68, mood='chew' if int(t * 6) % 2 else 'calm'); u = clamp((t - at(s, WF(5, 3, "чегін"))) / .9); aibek(c, 420, 1050, .86, t, face="surprised" if u > 0 else "think", look=(1, -1)); 0 < u < 1 and chek(c, hx + 150, hy + 90, .26 * (1 - u * .8), 3, 20); u >= 1 and big_text(c, 1660, 190, "ҚЫРТ-ҚЫРТ", 60, pop(t, at(s, WF(5, 3, "чегін")) + .9), fill=WHITE)
def s53b(c, t, s): bg(c, palace(True), NIGHT_L); aibek(c, 960, 1050, .8, t, face="sad", arms="shrug"); [(label(c, x, 230, w, 60, bg=(60, 64, 90), sc=P_(s, t, WF(5, 3, v))), cross(c, x, 230, 60, P_(s, t, WF(5, 3, v) + .35))) for x, w, v in ((420, "ТІКҰШАҚ", "Тікұшақ"), (1500, "КӨЛІК", "көлік"))]; label(c, 960, 880 - 700 + 160, "ДҮКЕН → 9 км", 64, bg=(214, 50, 50), sc=P_(s, t, WF(5, 3, "Дүкен")))
def s53c(c, t, s): bg(c, palace(True), NIGHT_L); rider(c, 900, 1040, .68, t, None, 0, 'calm', "scared", "down")
cut(5, 3, (None, s53a, push(1.0, 1.08, 1000, 520), 'whip'), ("Тікұшақ", s53b), ("Амал", s53c, push(1.0, 1.15, 960, 440)))
def winbox(c, t, arms="up"):
    """a lit window of the house with Dauren leaning out"""
    c.rect(1330, 170, 1800, 640, (92, 84, 108), 0); c.rect(1360, 200, 1770, 620, (255, 224, 150), 12, r=4); inside(c, (1366, 206, 1764, 614), lambda: (setattr(c, 'amb', None), dauren(c, 1560, 1010, .88, t, face="happy", arms="think"), setattr(c, 'amb', NIGHT_L), apple(c, 1604, 480, 2.0))); c.rect(1330, 616, 1800, 650, (140, 132, 150), 6)
def s54(c, t, s): city(c, 0); c.amb = NIGHT_L; on(s, t, WF(5, 4, "Дәурен") - .1) and winbox(c, t); rider(c, 620, 1020, .66, t, None, 0, 'closed' if int(t * 1.2) % 3 == 2 else 'calm', "angry" if not on(s, t, WF(5, 4, "Дәурен")) else "surprised", "hips" if not on(s, t, WF(5, 4, "Дәурен")) else "wave")
sh(5, 4, s54, cam=push(1.0, 1.08, 900, 500), trans='dip')
sh(5, 5, lambda c, t, s: (city(c, 0), setattr(c, 'amb', NIGHT_L), rider(c, 620, 1020, .66, t, None, 0, 'calm', "think", "down"), winbox(c, t)), cam=push(1.35, 1.5, 1500, 420))
def s56a(c, t, s): city(c, 0); c.amb = NIGHT_L; rider(c, 760, 1020, .66, t, None, 0, 'calm', "cool", ap=t > .6)
def s56b(c, t, s): city(c, 0, 0); c.amb = NIGHT_L; giraffe_face(c, 800, 460, 1.05, 'calm'); d = math.sin(t * 5) * 16; c.line([(1330 + d * .2, -20), (1330 + d, 330)], WHITE, 5); apple(c, 1330 + d, 430, 2.6)
def s56c(c, t, s): T = at(s, WF(5, 6, "ракета")); u = max(0, t - T); city(c, u * u * 700 if u < 1 else 700 + (u - 1) * 1400, min(6, int(u * 6))); c.amb = NIGHT_L; x = 700 + (500 * ease(clamp(u / 1.1))); u > 0 and dust(c, 640 - u * 500, 1010, t, 1.2); rider(c, x, 1010, .66, t, (t * 2.4) if u > 0 else None, 0, 'happy' if u else 'calm', "scared" if u else "surprised", ap=True); u > 0 and big_text(c, 380, 220, "ВЖ-Ж-ЖУХ!", 90, pop(u, 0), fill=WHITE)
cut(5, 6, (None, s56a, push(1.0, 1.1, 900, 440)), (("Жираф",), s56b, push(1.0, 1.1)), ("Сосын", s56c, push(1.0, 1.05)))
def s57(c, t, s, k0=0):
    bg(c, palace(True), NIGHT_L); lights(c, [(960, 620, 460, (255, 214, 130), .5)])
    for j in range(16): u = clamp((t + k0) * .45 - j * .055, 0, 1.15); u > 0 and chef(c, 960 + ((j * 37) % 11 - 5) * lerp(8, 170, u), lerp(720, 1100, u), lerp(.2, .82, u), t + j, k=j, arms="phone", tray=True, face="happy", walk=t * 13 + j, role=None)
sh(5, 7, s57, cam=push(1.0, 1.05), trans='whip')
def s58(c, t, s): bg(c, palace(True), NIGHT_L); lights(c, [(960, 620, 460, (255, 214, 130), .5)]); [chef(c, 180 + k * 225, 860, .56, t + k, k=k, arms="phone", tray=True, walk=t * 13 + k, face="scared") for k in range(8)]; [chef(c, 330 + k * 420, 1090, .92, t + k, k=k, arms="phone", tray=True, walk=t * 13 + k, face="scared", role="kids" if k == 1 else None) for k in range(4)]
sh(5, 8, s58, cam=shake(push(1.0, 1.08, 960, 560), 4))
def s59(c, t, s):
    R = at(s, WF(5, 9, "Қызыл")); r = t - R; off = lambda u: u * 900; stop = off(R) + 330
    if r < 0: o = off(t); ph = t * 1.9; bl = 5
    else: k = clamp(r / .8); o = off(R) + 330 * (1 - (1 - k) ** 2); ph = None if k > .85 else t * 1.6; bl = 5 * (1 - k)
    go = t > at(s, WF(5, 9, "екен")) - .1
    city(c, o, bl); c.amb = NIGHT_L; g = [stop + 1500 - 900 * n for n in range(5)]
    [paste(c, light_spr((0 if r > -.8 and not go else 2) if n == 0 else 2), X - o - 55, 850 - 550) for n, X in enumerate(g) if -200 < X - o < 2100]
    chefs_run(c, t, 560 if r < 0 else lerp(560, 470, clamp(r / .8)), 4) if r < 0 else [chef(c, 470 - k * 150, 1010 + (k % 3) * 16 - 16, .42, t + k, k=k, arms="phone", tray=True, face="surprised") for k in range(4)]
    rider(c, 1010, 1010, .66, t, ph, 0, 'closed' if r > 1.0 and int(t * 2) % 5 == 0 else 'calm', "scared" if r < 0 else "surprised", ap=True)
sh(5, 9, s59, cam=push(1.0, 1.04), trans='dip')
def shop_(c, t, face="cool", mood='calm', gx=1700, arms="down", ch=None, nk=40):
    bg(c, shop()); giraffe(c, gx, 1070, .72, neck=nk, mood=mood, flip=True); seller(c, 760, 1080, .92, t, face=face, arms=arms); bottom_desk(c, 480, 1240, 760); aibek(c, 250, 1070, .8, t, face="scared" if ch is None else "surprised")
sh(5, 10, lambda c, t, s: (shop_(c, t, "think", arms="hips"), world.BUBBLES.clear()), cam=push(1.0, 1.12, 800, 520), trans='dip')
_ap = WF(5, 11, "АПШУ")
def s511(c, t, s):
    a = at(s, WF(5, 11, "Көзін")); b = at(s, _ap); u = t - b; mood = 'wrinkle' if t < a else 'closed' if u < 0 else 'sneeze' if u < .7 else 'happy'; sway = 0 if u > 0 else 8 * int(clamp((t - at(s, WF(5, 11, "Ап", 0))) / (b - at(s, WF(5, 11, "Ап", 0)))) * 3) if t > at(s, WF(5, 11, "Ап", 0)) else 0
    shop_(c, t, "surprised" if u < 0 else "pain", mood, nk=40 - sway if u < 0 else 44, ch=1); k = clamp(u / .28)
    if u > 0: u < .6 and spit(c, 1190, 330, clamp(u / .4)); x, y = lerp(1190, 760, k), lerp(330, 372, k); chek(c, x, y, .24, 3, 0 if k >= 1 else 360 * k); u < .9 and big_text(c, 1180, 200 - 60, "АПШУ!", 130, pop(u, 0, .15), fill=WHITE)
    for j in range(2):
        T = at(s, WF(5, 11, "Ап", j)); T <= t < T + .55 and big_text(c, 1000 + j * 170, 250, "АП...", 70, pop(t, T, .15), fill=WHITE)
_a, _b = bounds(5, 11); sa(_a, _ap - .5, s511, push(1.1, 1.5, 1150, 380)); sa(_ap - .5, _b, (lambda c, t, s: s511(c, t, s)), shake(push(1.05, 1.1, 960, 480), 3))
def s512(c, t, s): shop_(c, t, "pain" if not on(s, t, WF(5, 12, "Яғни")) else "smile", 'happy', ch=1); chek(c, 760, 380, .24, 3); back(c, s, t, WF(5, 12, "қабылданды"), "+ 8 АЙ", 330, 180); world.BUBBLES.clear()
sh(5, 12, s512, cam=push(1.05, 1.2, 800, 460))

# ================================================================ 6. THE DOOR
def s61b(c, t, s): cor(c, 0); T = at(s, WF(6, 1, "ашылмайды")); d = math.sin(t * 40) * 7 if 0 < t - T + .4 < .9 else 0; paste(c, scaled('lock', lock_spr(), .9), 960 - 58 + d, 330); aibek(c, 960, 1060, .74, t, face="scared", arms="up")
cut(6, 1, (None, lambda c, t, s: (bg(c, corridor(True), NIGHT_L), clock(c, 960, 490, 1.05, 11, 57, t * 6)), push(1.0, 1.12), 'dip'), ("Сен", s61b, push(1.25, 1.0, 960, 420)))
def s62(c, t, s): cor(c, 0); paste(c, scaled('lock', lock_spr(), .9), 960 - 58, 330); aibek(c, 520, 1060, .92, t, face="surprised", look=(1, 0)); butler(c, 1340, 1060, 1.0, t, face="sad"); k = P_(s, t, WF(6, 2, "Балмұздақ")); k > .05 and (cone(c, 900, 340, .95 * k), label(c, 900, 560, "12 МИНУТ", 56, bg=(214, 50, 50), sc=k))
sh(6, 2, s62, cam=push(1.0, 1.12, 960, 520))
def s63a(c, t, s): bg(c, corridor(True), NIGHT_L); dim(c, (30, 0, 10), .3); lights(c, [(960, 490, 720, (255, 70, 60), .3 + .2 * math.sin(t * 8))]); clock(c, 960, 490, 1.05, 11, 59, t * 6)
def s63b(c, t, s): cor(c, 0); aibek(c, 960, 1060, 1.0, t, face="scared", arms="hips"); on(s, t, WF(6, 3, "Бос")) and [c.poly([(960 + sx * 58, 700), (960 + sx * 118, 712), (960 + sx * 104, 792), (960 + sx * 62, 770)], (236, 232, 222), 6) for sx in (-1, 1)]
def s63c(c, t, s): cor(c, 0); aibek(c, 560, 1060, .95, t, face="angry", arms="point"); k = clamp((t - .35) / .9); card(c, lerp(840, 1960, k), 470 - math.sin(k * 2.4) * 260 + k * 420, .45, -k * 700)
def s63d(c, t, s): cor(c, 0); u = on(s, t, WF(6, 3, "түсінесің") - .1); u and lights(c, [(960, 440, 620, (255, 230, 150), .6 * P_(s, t, WF(6, 3, "түсінесің") - .1))]); aibek(c, 960, 1070, 1.02, t, face="surprised" if u else "sad")
cut(6, 3, (None, s63a, push(1.0, 1.1), 'zoom'), ("Сен", s63b, push(1.1, 1.25, 960, 620)), ("Картаны", s63c), ("Сосын", s63d, push(1.05, 1.35, 960, 440)))
sh(6, 4, lambda c, t, s: (cor(c, 0), paste(c, scaled('lock', lock_spr(), .9), 902, 330), butler(c, 1420, 1060, .92, t, face="surprised"), aibek(c, 700, 1070, 1.02, t, face="sad" if t < 1.6 else "smile", arms="down"), (clock(c, 1070, 300, .36 * P_(s, t, WF(6, 4, "Он")), 12, 12, t * 60) if P_(s, t, WF(6, 4, "Он")) > .1 else None)), cam=push(1.0, 1.2, 800, 480))
sh(6, 5, lambda c, t, s: (cor(c, 0), aibek(c, 480, 1060, .88, t, face="sad", look=(1, 0)), butler(c, 1160, 1070, 1.04, t, face="think")), cam=push(1.1, 1.22, 1080, 470))
sh(6, 6, lambda c, t, s: (cor(c, 0), butler(c, 1400, 1060, .88, t, face="surprised"), aibek(c, 820, 1080, 1.06, t, face="smile")), cam=push(1.25, 1.35, 820, 430))
def s67(c, t, s):
    cor(c, 0); off = on(s, t, WF(6, 7, "шешеді") - .1); w = on(s, t, WF(6, 7, "Көзін")); butler(c, 960, 1080, 1.08, t, face="cry" if off else "sad", glasses=not off, arms="think" if w else "down", role=None)
    if off: x, y = (850, 800) if not w else (842, 806); [c.ell(x + k * 42, y, 24, 24, (220, 235, 250), 6) for k in (0, 1.35)]; c.line([(x + 22, y), (x + 34, y)], OUT, 6)
    w and rag(c, 1020 + 6 * math.sin(t * 9), 330 + 40, .28)
sh(6, 7, s67, cam=push(1.05, 1.3, 960, 440))
sh(6, 8, lambda c, t, s: (cor(c, 0), aibek(c, 520, 1060, .9, t, face="smile", look=(1, 0)), butler(c, 1200, 1070, 1.04, t, face="smile" if t > 1.8 else "sad", glasses=t > .2)), cam=push(1.08, 1.2, 1080, 470))
def s69a(c, t, s): k = ease(clamp((t - .2) / 1.6)); cor(c, 0, int(k * 10) / 10); lights(c, [(960, 420, 900, (255, 240, 190), .75 * k)]); aibek(c, 960, 1060, .74, t, face="surprised")
def thr(c, t): bg(c, corridor(True), COR_L); door(c, 960, 704, .92, 1); [ (ghost(c, .0, lambda: None)) for _ in ()]
def s69b(c, t, s): thr(c, t); lights(c, [(960, 420, 800, (255, 240, 190), .6)]); [(label(c, x, 250, w, 70, bg=(200, 150, 40), sc=P_(s, t, WF(6, 9, v))), cross(c, x, 250, 70, P_(s, t, WF(6, 9, v) + .3))) for x, w, v in ((440, "АЛТЫН", "алтын"), (1480, "ТАҚ", "тақ"))]; aibek(c, 960, 1060, .74, t, face="think")
def small(c, t, face="sad", x=960, talk=True, g=True):
    bg(c, smallroom(), (255, 240, 220)); c.rect(x - 90, 640, x + 90, 940, (150, 98, 60), 7, r=10); bai(c, x, 1010, .92, t, face=face, pose="sit"); 
    if g: paste(c, table_spr(), 660, 860); gift(c, 960, 880, .62)
@disk
def table_spr(): A = Art(610, 230, SS, 5, 5); A.box(30, 30, 56, 220, (128, 82, 50), 5, 4); A.box(544, 30, 570, 220, (128, 82, 50), 5, 4); A.box(0, 0, 600, 40, ((186, 128, 80), (150, 98, 60)), 8, 4, 6); return A.img
def s69c(c, t, s): small(c, t); on(s, t, WF(6, 9, "өлшем") - .3) and label(c, 960, 930 + 0, "№ 35", 50, bg=(60, 110, 180), sc=P_(s, t, WF(6, 9, "өлшем") - .3))
cut(6, 9, (None, s69a, push(1.0, 1.1, 960, 480), 'dip'), ("Ар", s69b, push(1.05, 1.15, 960, 460)), ("Кішкентай", lambda c, t, s: small(c, t), push(1.0, 1.12)), ("Алдында", s69c, push(1.15, 1.45, 960, 700)))
sh(6, 10, lambda c, t, s: (small(c, t, "sad" if not on(s, t, WF(6, 10, "қашан")) else "smile"),), cam=push(1.05, 1.3, 960, 560))
_dz = WF(6, 11, "Дзынь")
def hug_(c, x, y, s, t, f, face="cry"):
    f(c, x - 70 * s, y, s, t, face=face, shadow=True); aibek(c, x + 95 * s, y + 14 * s, .86 * s, t, face="smile" if face != "cry" else "cry"); col = (44, 54, 92) if f is bai else SKIN
    a, b, d = (x + 10 * s, y - 515 * s), (x + 120 * s, y - 405 * s), (x + 178 * s, y - 440 * s); c.line([a, b, d], OUT, 35 * s); c.line([a, b, d], col, 22 * s); c.ell(*d, 21 * s, 21 * s, SKIN, 6 * s)
def s611a(c, t, s): bg(c, smallroom(), (255, 240, 220)); k = ease(clamp(t / .9)); lights(c, [(960, 420, 700, (255, 226, 160), .4)]); (bai(c, 900, 1050, 1.0, t, face="smile", arms="shrug"), aibek(c, lerp(1600, 1060, k), 1064, .86, t, face="cry", arms="up", walk=t * 14)) if k < 1 else hug_(c, 960, 1050, 1.0, t, bai)
def s611b(c, t, s): bg(c, corridor(True), NIGHT_L); lights(c, [(960, 490, 800, (255, 226, 140), .6)]); clock(c, 960, 490, 1.05, 12, 0, 0); flash(c, (t - at(s, _dz)) * 1.2) if on(s, t, _dz) else None
cut(6, 11, (None, s611a, push(1.0, 1.2, 960, 480)), ("Сағат", s611b, push(1.0, 1.15)))

# ================================================================ 7. TWELVE MINUTES
def s71a(c, t, s): bg(c, myroom()); lights(c, [(1375, 380, 620, (255, 244, 200), .5)]); bedbox(c, 620, 900, 900); T = at(s, WF(7, 1, "аунасаң")); k = clamp((t - T) / .7)
def s71(c, t, s): s71a(c, t, s); T = at(s, WF(7, 1, "аунасаң")); k = ease(clamp((t - T) / .8)); aibek(c, 560, 1000, .86, t, face="sleep" if t < .6 else "surprised", pose="sit") if k <= 0 else c.aibek_rot(lerp(560, 1080, k), lerp(720, 760, k) - 150 * math.sin(k * math.pi), .8, -360 * k, t, face="surprised") if k < 1 else (aibek(c, 1160, 1060, .86, t, face="happy", pose="sit"), big_text(c, 1160, 260, "ТҮП!", 90, pop(t, T + .8), fill=WHITE) if t < T + 1.6 else None)
def s71c(c, t, s): bg(c, garage()); ake(c, 1560, 1050, .92, t, face="think", arms="hips"); smoke(c, 400, 900, t, 10, 1.1, -1, a=.7); lada(c, 820, 1000, 1.1, shake_=1, t=t); [big_text(c, 330 + j * 120, 330 - j * 60, "КХЕ!", 80, P_(s, t, WF(7, 1, "жөтеліп") + j * .35), fill=WHITE) for j in range(2)]
cut(7, 1, (None, s71, push(1.0, 1.06, 800, 580), 'flash'), ("Гараждан", s71c, push(1.0, 1.08), 'whip'))
sh(7, 2, lambda c, t, s: (bg(c, garage()), lada(c, 1000, 940, .92), ake(c, 1320, 1060, .98, t, face="surprised" if t < 1.6 else "happy"), aibek(c, 640, 1060, .92, t, face="smile")), cam=push(1.05, 1.15, 900, 500))
def bubbles(c, t, x0, x1, y0, y1, n=22):
    rng = random.Random(3)
    for j in range(n): u = (t * .4 + rng.random()) % 1; r = rng.uniform(8, 26); x = rng.uniform(x0, x1) + math.sin(t * 2 + j) * 14; y = lerp(y1, y0, u); c.ell(x, y, r, r, None, 3, (236, 248, 255)); c.ell(x - r * .3, y - r * .35, r * .2, r * .2, WHITE)
def foam(c, x, y, s, t): [c.ell(x + (k - 4) * 40 * s, y + math.sin(k * 2.2) * 14 * s, 34 * s, 26 * s, (248, 252, 255), 3, (200, 216, 232)) for k in range(9)]
def wash(c, t, fa="happy", fd="happy"): bg(c, garage()); lada(c, 960, 960, 1.15, wet=True); m = math.sin(t * 6) * 60; foam(c, 830, 730, 1.0, t); foam(c, 1230, 780, .8, t); ake(c, 1500, 1060, .96, t, face=fd, arms="wave" if False else "think"); aibek(c, 420, 1060, .9, t, face=fa, arms="point"); rag(c, 670 + m, 610, .34, m * .3); rag(c, 1350 - m * .7, 700, .34, -m * .3); bubbles(c, t, 380, 1560, 160, 760)
def s73b(c, t, s): wash(c, t); k = clamp(t / (s.dur - .3)); clock(c, 960, 270, .5, 10 + 2 * k, 12 + 108 * k); 
def s73c(c, t, s): bg(c, garage()); dim(c, (30, 26, 30), .35); spot(c, 960, 560, 700, .4); k = on(s, t, WF(7, 3, "Дәл")); palms(c, 560 if k else 960, 980, .86 if k else 1.2, (9, 142, 149)); k and palms(c, 1400, 980, 1.0)
cut(7, 3, (None, lambda c, t, s: wash(c, t), push(1.0, 1.08)), ("Он", s73b, push(1.0, 1.05)), ("Қолың", s73c, push(1.0, 1.1)))
def s74a(c, t, s): bg(c, garage()); radio(c, 560, 540, 1.6, t); [tune(c, t, 700, 300)]; d = on(s, t, WF(7, 4, "Әкең")); e = on(s, t, WF(7, 4, "Сен")); dy = abs(math.sin(t * 6)) * 22; lada(c, 1180, 900, .8, wet=True); ake(c, 1360, 1060 - (dy if d else 0), .98, t, face="happy" if d else "smile", arms="up" if d and not e else "point" if d else "down"); aibek(c, 860, 1066 - (dy if e else 0), .9, t + .4, face="happy" if e else "smile", arms="up" if e else "down")
def tune(c, t, x, y): tunes(c, t, x, y, 6, 300)
def s74b(c, t, s): vgrad(c, 0, 1080, (30, 24, 40), (60, 44, 40)); w = 900; paste(c, scaled('mini1', cinema().convert('RGBA'), .44), 60, 250); paste(c, scaled('mini2', garage().convert('RGBA'), .44), 1015, 250); c.rect(60, 250, 905, 725, None, 8, outline=(120, 120, 130)); c.rect(1015, 250, 1860, 725, None, 8, outline=GOLD); aibek(c, 482, 730, .3, t, face="sad"); lada(c, 1500, 690, .46, wet=True); ake(c, 1300, 716, .44, t, face="happy", arms="up", role=None); aibek(c, 1160, 718, .4, t, face="happy", arms="up", role=None); cross(c, 482, 480, 90, P_(s, t, WF(7, 4, "кинотеатрдан") + .2)); heart(c, 1437, 200 - 20, 60 * P_(s, t, WF(7, 4, "қызығырақ")) * (1 + .08 * math.sin(t * 8)) + .1)
cut(7, 4, (None, s74a, push(1.0, 1.08)), ("Екі", s74b, push(1.0, 1.04)))
def sitcar(c, t, fa, fd, aa="down", ad="down"): bg(c, garage()); lada(c, 960, 900, 1.05, wet=True); [c.ell(x, 958, 100, 24, (44, 44, 50), 5) for x in (700, 1200)]; [c.rect(x - 100, 958, x + 100, 1010, (40, 40, 46), 5, r=20) for x in (700, 1200)]; aibek(c, 700, 1066, .92, t, face=fa, pose="sit", arms=aa); ake(c, 1200, 1066, 1.02, t, face=fd, pose="sit", arms=ad)
sh(7, 5, lambda c, t, s: sitcar(c, t, "think", "smile"), cam=push(1.05, 1.2, 800, 600), trans='fade')
sh(7, 6, lambda c, t, s: sitcar(c, t, "surprised" if not on(s, t, WF(7, 6, "жарасып")) else "smile", "happy", ad="down"), cam=push(1.12, 1.24, 1140, 600))
def s77a(c, t, s):
    bg(c, garage()); dim(c, (40, 26, 20), .45); spot(c, 960, 560, 760, .55); boot(c, 960, 640, 1.5); a = P_(s, t, WF(7, 7, "қағазда") - .2); b = P_(s, t, WF(7, 7, "Екіншісі")); q = P_(s, t, WF(7, 7, "уақыты"))
    a > .02 and tag(c, 480, 270, "8 000 ₸", (250, 246, 232), a); b > .02 and tag(c, 1430, 270, "2 КҮН" if q > .5 else "?", (255, 214, 60), b)
def tag(c, x, y, tx, col, k): w = 210 * k; h = 86 * k; c.line([(x + (w if x < 960 else -w), y + 20), (960 + (-150 if x < 960 else 150), 520)], (90, 70, 60), 6); c.poly([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], col, 7); c.text(x, y, tx, 84 * k, fill=OUT, path=FB)
def s77b(c, t, s): sitcar(c, t, "smile", "smile"); lights(c, [(960, 420, 800, (255, 214, 140), .12)])
cut(7, 7, (None, s77a, push(1.0, 1.08), 'fade'), (("Екіншісін",), s77b, push(1.15, 1.3, 950, 600), 'fade'))
def s78a(c, t, s): bg(c, SCH()); u = on(s, t, WF(7, 8, "әкең") - .1); ake(c, 1200, 1050, .95, t, face="happy", arms="up" if u else "wave"); aibek(c, 560, 1050, .9, t, face="happy", arms="wave"); c.rect(1010, 860, 1390, 890, (176, 120, 74), 6) if False else None; label(c, 1200, 160, "БІРІНШІ!", 66, bg=(36, 150, 86), sc=P_(s, t, WF(7, 8, "бірінші")))
def pitch(c, t, face="think"): bg(c, GOALBG()); [player(c, x, 850, .5, t + k, k=k + 1, face="scared") for k, x in enumerate((250, 1680))]
def s78b(c, t, s): pitch(c, t); keeper(c, 960, 735, .42, t, arms="up", face="angry"); score(c, 960, 110, "1 : 1", 1); label(c, 1480, 110, "89:51", 64, bg=(214, 50, 50)); aibek(c, 560, 1070, .95, t, face="think"); ball(c, 740, 1020, 44, .1, 1062); boot(c, 500, 1050, .28); boot(c, 610, 1050, .28)
_kick = WF(7, 8, "тебесің")
def s78c(c, t, s):
    pitch(c, t); T = at(s, _kick); u = t - T; Tk = at(s, WF(7, 8, "ұстайды")) - .3; k = clamp(u / 1.3); caught = k >= 1
    keeper(c, 960, 735, .42, t, arms="phone" if u > .9 else "up", face="surprised" if u > .4 else "angry"); aibek(c, 520, 1070, .95, t, face="angry" if u < 0 else "surprised", arms="down" if u < .1 else "up")
    if u < 0: ball(c, 740, 1020, 44, .1, 1062); boot(c, 580, 1050, .28)
    else:
        kb = clamp(u / 1.1); ball(c, lerp(740, 1150, kb), lerp(1020, 520, kb) - math.sin(kb * 3.1) * 120, lerp(44, 20, kb), t * 2); boot(c, lerp(580, 965, k), lerp(1040, 545, k) - math.sin(k * 3.1) * 230, lerp(.55, .2, k) * (1.25 if .2 < k < .7 else 1), 0 if k >= 1 else k * 720)
def s78d(c, t, s): bg(c, GOALBG()); k = clamp(t / .4); keeper(c, 960, 735 + 0, .42, t, arms="phone", face="cool" if t < 1.4 else "scared"); boot(c, 965, 545, .22); ball(c, 1150, lerp(520, 676, ease(clamp(t / .6))), 21, .3)
def s78e(c, t, s): bg(c, GOALBG()); [c.line([(1150 + math.cos(a) * 60, 660 + math.sin(a) * 60), (1150 + math.cos(a) * 90, 660 + math.sin(a) * 90)], (255, 230, 80), 7) for a in np.linspace(0, 6.28, 12, False)]; keeper(c, 960, 735, .42, t, arms="phone", face="scared"); boot(c, 965, 545, .22); ball(c, 1150, 668, 24, .3)
cut(7, 8, (None, s78a, push(1.0, 1.08), 'dip'), ("Соңғы", s78b, push(1.0, 1.08)), (("Сен",), s78c, push(1.0, 1.05)), ("Қақпашы", s78d, push(1.7, 2.0, 1000, 580)), ("Ал", s78e, push(2.0, 2.3, 1100, 610)))
def s79(c, t, s): bg(c, SCH()); audience(c, t, 880, 1, 4, "happy", clap=1.0); coin = None; confetti(c, t); dy = abs(math.sin(t * 9)) * 34; ake(c, 960, 1080 - dy, 1.12, t, face="happy", arms="up"); world.BUBBLES.clear(); big_text(c, 960, 130, "ГО-О-ОЛ!", 170, P_(s, t, LS(7, 9)) * (1 + .04 * math.sin(t * 20))) if not on(s, t, WF(7, 9, "Айттым")) else big_text(c, 960, 130, "ӨСЕСІҢ ДЕДІМ ҒОЙ!", 100, P_(s, t, WF(7, 9, "Айттым")))
def confetti(c, t):
    rng = random.Random(5)
    for k in range(60): x = rng.uniform(0, 1920) + math.sin(t * 3 + k) * 20; y = (rng.uniform(0, 1100) + t * rng.uniform(200, 380)) % 1100; w = 12 * abs(math.cos(t * 6 + k)) + 3; c.rect(x - w, y - 8, x + w, y + 8, [(240, 70, 70), (255, 210, 60), (70, 160, 230), (90, 200, 120)][k % 4])
sh(7, 9, s79, cam=shake(push(1.0, 1.12, 960, 480), 5), trans='flash')
def s710a(c, t, s): bg(c, SCH()); confetti(c, t); aibek_hug = hug_(c, 960, 1060, 1.02, t, ake, "happy")
def win_g(c, mood, y=430, s=.72): inside(c, P.MW, lambda: giraffe_face(c, 1375, y, s, mood))
def s710b(c, t, s): bg(c, myroom(True), NIGHT_L); k = ease(clamp((t - at(s, WF(7, 10, "біреу"))) / .5)); win_g(c, 'calm', lerp(1100, 430, k)); aibek(c, 560, 1050, .92, t, face="surprised" if k > .1 else "smile", look=(1, 0)); [big_text(c, 1010 - j * 20, 180 + j * 100, "ТЫҚ!", 60, P_(s, t, WF(7, 10, "қағады") + j * .22), fill=WHITE) for j in range(2)]
def s710c(c, t, s):
    city(c, 200); giraffe_face(c, 960, 330, 1.12, 'closed' if 1.8 < t < 2 else 'calm'); k = P_(s, t, WF(7, 10, "қағаз") - .3)
    if k > .02: c.line([(800, 640), (760, 700)], (120, 90, 60), 8); c.line([(1120, 640), (1160, 700)], (120, 90, 60), 8); c.rect(960 - 400 * k, 790 - 120 * k, 960 + 400 * k, 790 + 120 * k, (252, 248, 236), 7, r=10); c.text(960, 735, "Тегін күн аяқталды.", 50 * k, fill=OUT, path=FB); c.text(960, 800, "Жирафты қайтару", 50 * k, fill=(214, 36, 44), path=FB); c.text(960, 862, "МҮМКІН ЕМЕС", 56 * k, fill=(214, 36, 44), path=FB)
cut(7, 10, (None, s710a, push(1.05, 1.2, 1000, 480)), ("Кешке", s710b, push(1.0, 1.1, 1100, 500), 'dip'), (("Жираф",), s710c, push(1.0, 1.06)))
def s711(c, t, s): bg(c, myroom(True), NIGHT_L); win_g(c, 'happy'); aibek(c, 760, 1060, .9, t, face="scared", look=(-1, 0)); mama(c, 330, 1060, .98, t, face="angry", arms="hips"); world.BUBBLES.clear(); big_text(c, 700, 130, "АЙБЕКЖАН!", 130, P_(s, t, LS(7, 11)), fill=GOLD)
sh(7, 11, s711, cam=shake(push(1.05, 1.1, 800, 500), 6))
sh(7, 12, lambda c, t, s: (bg(c, myroom(True), NIGHT_L), win_g(c, 'chew' if False else 'happy'), mama(c, 300, 1060, .94, t, face="angry", arms="hips"), aibek(c, 830, 1066, 1.0, t, face="scared", arms="shrug")), cam=push(1.0, 1.12, 900, 500))
END = 3.0
def s_cta(c, t, s):
    end = t > s.dur - END; use(c, park(not end)) if False else use(c, SCH()); dim(c, (20, 60, 120), .25); c.amb = None; aibek(c, 430, 1040, .95, t, face="happy", arms="point" if end else "down" if not on(s, t, WF(7, 13, "Арнаға")) else "wave")
    if end:   # the last 3 s: a red «subscribe» sign that Aibek points at
        k = pop(t, s.dur - END + .1, .3); pul = 1 + .04 * math.sin(t * 8)
        if k > .02:
            w, h = 760 * k * pul, 150 * k * pul; cx, cy = 1330, 225; c.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, (225, 30, 40), 8, r=h / 2); c.text(cx, cy, "АРНАҒА ЖАЗЫЛ!", 70 * k * pul, fill=WHITE, path=FB)
            for j in range(3): u = ((t * 1.5 + j / 3) % 1.0); x0 = lerp(800, 900, u); c.line([(x0, 445 - (x0 - 752) * .383), (x0 + 40, 445 - (x0 + 40 - 752) * .383)], WHITE, 6)
        return
    if not on(s, t, WF(7, 13, "Арнаға")):
        lada(c, 1300, 940, .72); ake(c, 1300, 1050, .62, t, face="happy", arms="wave"); big_text(c, 1240, 170, "ӘКЕҢНІҢ 1 БОС КҮНІ:", 76, P_(s, t, WF(7, 13, "әкеңнің")), fill=WHITE); big_text(c, 1240, 285, "НЕ ІСТЕР ЕДІҢДЕР?", 90, P_(s, t, WF(7, 13, "екеуің"))); label(c, 1240, 400, "комментке жаз!", 56, bg=(30, 130, 75), sc=P_(s, t, WF(7, 13, "Комментке")))
    else: label(c, 1240, 230, "жазылу = 1 секунд", 70, bg=(225, 30, 40), sc=P_(s, t, WF(7, 13, "бар")))
_a, _b = bounds(7, 13); SH.append(Shot(_a, E.TL["total"] + 3.2, s_cta, cam=still(), trans='dip', tdur=0.4))
for _f in (s_cta, s52, s57, s59, s511, s610 if False else s79): _f.flat = True
SH.sort(key=lambda x: x.start)
for _p, _n in zip(SH, SH[1:]): _p.end = _n.start
for _s in SH:
    if not getattr(_s.fn, 'flat', False) and any(getattr(_s.fn, '__name__', '') == n for n in ('s02c', 's11b', 's19c', 's21b', 's31b', 's32a', 's410a', 's410b', 's51b', 's56c', 's69a', 's71', 's73b', 's74b', 's77a', 's78c', 's710c', 's44', 's211', 's22', 's78b')): _s.fn.flat = True   # keep one camera: the frame is full of text or props

# ================================================================ clock pills
TM = E.TIMERS; TM.clear()
def tm(a, b, x): TM.append((a, b, x))
tm(WF(0, 2, "Сен"), LE(0, 3), "23:50"); tm(SC[1]['start'], SC[1]['start'] + 3.2, "КЕШЕ, 17:00"); tm(LS(1, 9), LS(1, 9) + 2.6, "КЕШЕ, 23:41"); tm(SC[2]['start'], SC[2]['start'] + 3, "БҮГІН, 08:00"); tm(LS(3, 11), LS(3, 11) + 3, "18:00"); tm(SC[4]['start'], SC[4]['start'] + 3, "19:30"); tm(WF(4, 12, "Сізде"), LE(4, 12) + .4, "20:00")
tm(LS(5, 3), LS(5, 3) + 3, "23:10"); tm(LS(5, 6), LE(5, 6), "23:30"); tm(WF(5, 9, "Он"), LE(5, 9), "23:50"); tm(LS(5, 10), LE(5, 12), "23:55"); tm(WF(6, 1, "Сен"), LE(6, 2), "23:57"); tm(WF(6, 3, "Сен"), LE(6, 8), "23:59"); tm(_dz, _dz + 1, "00:00"); tm(WF(7, 10, "Кешке"), LE(7, 10), "21:00")
