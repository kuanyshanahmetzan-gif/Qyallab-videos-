"""New characters and things: the ginger cat, the junk collector and his cart, baker, sweeper, taxi driver, sheep, bottles, bell..."""
from night import *   # noqa
import world
from props import _breath, _g, _say
# ================================================================ people (fixed recipes)
def eskishi(c, x, y, s, t=0, face="smile", arms="down", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g("eskishi", arms), cap=False, shirt=(196, 184, 156), chapan=(86, 98, 78), pants=(74, 66, 60), ornament=False, hair=(206, 206, 204), beard=(222, 222, 220), mustache=(222, 222, 220), hat="bucket", talk=_say(c, "eskishi", x, y, s, kw.get("pose", "stand")), **kw)
def baker(c, x, y, s, t=0, face="smile", arms="down", **kw):
    chef(c, x, y, s, t, face=face, arms=_g("baker", arms), k=1, role="baker", **kw)
    if kw.get('walk') is None and arms != "hips": q = y + _breath(x, s, kw); c.poly([(x - 50 * s, q - 470 * s), (x + 50 * s, q - 470 * s), (x + 64 * s, q - 200 * s), (x - 64 * s, q - 200 * s)], mul((226, 214, 196), c.amb), 5 * s); c.line([(x - 50 * s, q - 468 * s), (x - 34 * s, q - 566 * s)], mul((206, 190, 168), c.amb), 9 * s); c.line([(x + 50 * s, q - 468 * s), (x + 34 * s, q - 566 * s)], mul((206, 190, 168), c.amb), 9 * s); arms == "phone" and [c.ell(x + d * 40 * s, q - 460 * s, 20 * s, 20 * s, mul(SKIN, c.amb), 6 * s) for d in (-1, 1)]
def mul(col, am): return tuple(int(a * b / 255) for a, b in zip(col, am)) if am else col
@disk
def flatcap_spr(col): A = Art(340, 160, SS, 170, 110); A.solid(spline([(-118, 6), (-128, -40), (-70, -84), (10, -92), (90, -76), (132, -36), (124, 4)]), col, 18, ow=5); A.solid(spline([(-10, 0), (60, -22), (150, -14), (158, 6), (90, 18), (0, 14)]), tuple(int(v * .7) for v in col), 6, ow=5); A.line([(-70, -70), (-20, 0)], tuple(int(v * .7) for v in col), 4); A.line([(60, -84), (40, -10)], tuple(int(v * .7) for v in col), 4); return A.img
def flatcap(c, x, y, s, col, kw): yy = y - 742 * s + _breath(x, s, kw) + (150 * s if kw.get('pose') == 'sit' else 0); paste(c, scaled(('fc', col, round(s, 2), c.amb), tinted(('fc', col), flatcap_spr(col), c.amb), s), x - 170 * s, yy - 110 * s)
def sweeper(c, x, y, s, t=0, face="smile", arms="down", broom=False, **kw):
    c.aibek(x, y, s, t, face=face, arms=_g("sweeper", arms), cap=False, shirt=(196, 224, 52), pants=(52, 74, 62), ornament=False, hair=(120, 116, 112), mustache=(120, 116, 112), talk=_say(c, "sweeper", x, y, s, kw.get("pose", "stand")), **kw); flatcap(c, x, y, s, (62, 84, 104), kw)
    q = y + _breath(x, s, kw) + (150 * s if kw.get('pose') == 'sit' else 0)
    if arms not in ("phone", "think"): [c.line([(x - 66 * s, q + yy * s), (x + 66 * s, q + yy * s)], mul((240, 244, 246), c.amb), 13 * s) for yy in (-430, -366)]
def taxist(c, x, y, s, t=0, face="smile", arms="down", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g("taxi", arms), cap=False, shirt=(150, 66, 58), pants=(60, 62, 74), ornament=False, hair=(34, 30, 30), glasses=True, talk=_say(c, "taxi", x, y, s, kw.get("pose", "stand")), **kw); flatcap(c, x, y, s, (92, 84, 76), kw)
# ================================================================ the ginger cat
GI, GD, CR = ((246, 170, 74), (214, 122, 40)), (188, 96, 30), (255, 240, 214)
def _chead(A, x, y, r, mood='calm', look=0):
    for sx in (-1, 1): A.solid([(x + sx * r * .92, y - r * .28), (x + sx * r * .84, y - r * 1.36), (x + sx * r * .16, y - r * .82)], GI, 6, ow=4); A.flat([(x + sx * r * .78, y - r * .5), (x + sx * r * .76, y - r * 1.08), (x + sx * r * .38, y - r * .76)], (244, 170, 160))
    A.ball(x, y, r * 1.12, r * .94, GI, 4.5, r * .5); [A.solid([(x + d * r * .3 - r * .07, y - r * .88 + abs(d) * r * .08), (x + d * r * .3 + r * .07, y - r * .88 + abs(d) * r * .08), (x + d * r * .22, y - r * .42)], GD, 0, ow=0) for d in (-1, 0, 1)]; [A.line([(x + sx * r * 1.02, y + k * r * .2 + r * .02), (x + sx * r * .72, y + k * r * .13 + r * .06)], GD, r * .08) for sx in (-1, 1) for k in (0, 1)]
    A.ell(x - r * .25, y + r * .4, r * .34, r * .27, CR); A.ell(x + r * .25, y + r * .4, r * .34, r * .27, CR)
    for sx in (-1, 1):
        X, Y = x + sx * r * .45, y - r * .06
        if mood == 'happy': A.line(spline([(X - r * .22, Y + r * .06), (X, Y - r * .14), (X + r * .22, Y + r * .06)], 6, False), INK, r * .09)
        else:
            A.ell(X, Y, r * .27, r * (.3 if mood == 'wide' else .24), (196, 226, 96), max(2, r * .06)); A.ell(X + look * r * .1, Y, r * (.2 if mood == 'wide' else .08), r * .2, INK); A.ell(X + r * .07, Y - r * .09, r * .05, r * .05, (255, 255, 255))
            if mood == 'sly': A.solid([(X + math.cos(a) * r * .29, Y - r * .05 + math.sin(a) * r * .27) for a in np.linspace(math.pi, 2 * math.pi, 14)], (238, 158, 64), 0, ow=0); A.line([(X - r * .29, Y - r * .05), (X + r * .29, Y - r * .05)], INK, r * .08)
        [A.line([(x + sx * r * .4, y + r * (.34 + k * .1)), (x + sx * r * 1.36, y + r * (.2 + k * .2))], (255, 255, 255), max(1.4, r * .03)) for k in range(3)]
    A.solid([(x - r * .12, y + r * .16), (x + r * .12, y + r * .16), (x, y + r * .3)], (226, 110, 110), 0, ow=2); A.line(spline([(x - r * .26, y + r * .44), (x - r * .1, y + r * .52), (x, y + r * .34), (x + r * .1, y + r * .52), (x + r * .26, y + r * .44)], 5, False), INK, r * .06)
def _bell(A, x, y, r):
    A.solid(spline([(x - r * .3, y - r), (x + r * .3, y - r), (x + r * .66, y - r * .1), (x + r, y + r * .62), (x - r, y + r * .62), (x - r * .66, y - r * .1)], 8), ((255, 222, 96), (208, 140, 30)), r * .35, ow=max(2, r * .1), lit=.7); A.box(x - r * 1.08, y + r * .54, x + r * 1.08, y + r * .78, (232, 172, 50), r * .1, max(1.6, r * .08), r * .1); A.ball(x, y + r * .96, r * .2, r * .2, (150, 96, 24), max(1.6, r * .07)); A.ell(x - r * .3, y - r * .2, r * .1, r * .34, (255, 250, 210))
def _collar(A, x, y, w, bell): A.line(spline([(x - w, y - 6), (x, y + 10), (x + w, y - 6)], 6, False), INK, 17); A.line(spline([(x - w, y - 6), (x, y + 10), (x + w, y - 6)], 6, False), (206, 44, 54), 11); bell and _bell(A, x, y + 32, 19)
def _leg(A, x0, y0, x1, y1, w=15): A.solid(tube([(x0, y0), ((x0 + x1) / 2 + 5, (y0 + y1) / 2), (x1, y1)], [w + 4, w, w - 3]), GI, 7, ow=4); A.ball(x1 + 6, y1 + 2, w + 3, w - 4, CR, 3.5)
@disk
def cat_spr(pose='sit', k=0, bell=False, mood='calm'):
    """faces right; feet at (0, 0). poses: run (k 0..7), sit, goal, leap, held"""
    A = Art(520, 420, SS, 260, 360); ph = k / 8 * 2 * math.pi
    if pose in ('run', 'leap'):
        st = math.sin(ph) if pose == 'run' else 1.25; yb = -96 - (10 * math.cos(ph * 2) if pose == 'run' else 0); A.solid(tube([(-96, yb - 10), (-168, yb - 34 - 14 * st), (-226, yb - 74 + 22 * st)], [16, 13, 11]), GI, 7, ow=4); A.solid(tube([(-206, yb - 62 + 16 * st), (-226, yb - 74 + 22 * st)], [12, 11]), GD, 4, ow=0)
        _leg(A, -78, yb + 14, -78 - 74 * st, -8 - 20 * abs(st)); _leg(A, 70, yb + 14, 70 + 78 * st, -8 - 20 * abs(st)); A.solid(spline([(-118, yb), (-90, yb - 44), (0, yb - 40 - 8 * st), (90, yb - 46), (122, yb - 8), (84, yb + 34), (0, yb + 24 + 8 * st), (-86, yb + 38)]), GI, 24, ow=4.5); [A.line(spline([(x, yb - 38), (x + 8, yb - 18), (x + 2, yb)], 5, False), GD, 10) for x in (-70, -34, 2, 38)]
        _leg(A, -62, yb + 22, -62 - 50 * st + 8, -4 - 12 * abs(st)); _leg(A, 84, yb + 20, 84 + 52 * st - 6, -4 - 12 * abs(st)); _collar(A, 122, yb - 6, 34, bell); _chead(A, 142, yb - 62, 50, mood, .8)
    elif pose == 'sit':
        A.solid(tube([(60, -16), (130, -14), (168, -56), (140, -96)], [15, 14, 12, 9]), GI, 6, ow=4); A.solid(spline([(-70, 0), (-86, -56), (-58, -130), (-30, -176), (30, -176), (58, -130), (86, -56), (70, 0)]), GI, 30, ow=4.5); A.solid(spline([(-34, -20), (-36, -90), (0, -156), (36, -90), (34, -20)]), CR, 14, ow=0); [A.line([(sx * 80, y), (sx * 48, y + 6)], GD, 9) for sx in (-1, 1) for y in (-84, -60)]
        [_leg(A, sx * 24, -80, sx * 26 - 6, -8, 14) for sx in (-1, 1)]; _collar(A, 0, -172, 36, bell); _chead(A, 0, -226, 58, mood)
    elif pose == 'goal':
        w = 1 if k % 2 else -1; A.solid(tube([(40, -50), (110, -40), (150, -90 + 20 * w)], [15, 13, 11]), GI, 6, ow=4); [_leg(A, sx * 30, -60, sx * 46 - 6, -8, 16) for sx in (-1, 1)]; A.solid(spline([(-52, -40), (-60, -110), (-40, -190), (40, -190), (60, -110), (52, -40)]), GI, 26, ow=4.5); A.solid(spline([(-30, -50), (-34, -110), (0, -170), (34, -110), (30, -50)]), CR, 12, ow=0)
        for sx in (-1, 1): A.solid(tube([(sx * 44, -166), (sx * 100, -190), (sx * 150, -218 + 14 * w * sx)], [18, 15, 14]), GI, 7, ow=4); A.ball(sx * 156, -222 + 14 * w * sx, 22, 20, CR, 4)
        _collar(A, 0, -190, 34, bell); _chead(A, 0, -246, 58, mood)
    elif pose == 'held':   # carried in the arms: body curled, head up
        A.solid(tube([(70, -30), (120, 20), (110, 70)], [15, 12, 10]), GI, 6, ow=4); A.solid(spline([(-90, -30), (-70, -90), (0, -104), (76, -84), (92, -30), (50, 6), (-50, 6)]), GI, 26, ow=4.5); [A.line([(x, -92), (x + 6, -60)], GD, 10) for x in (0, 30, 58)]; [A.ball(x, -8, 18, 15, CR, 3.5) for x in (-60, -20)]; _collar(A, -56, -92, 34, bell); _chead(A, -58, -146, 54, mood)
    return A.img
def cat(c, x, y, s=1.0, pose='sit', k=0, bell=False, mood='calm', flip=False, rot=0, shadow=True, a=1.0):
    k = int(k) % 8; shadow and c.soft_shadow(x, y + 2, 120 * s, 15 * s, 95); im = tinted(('cat', pose, k, bell, mood), cat_spr(pose, k, bell, mood), c.amb); q = scaled(('cat', pose, k, bell, mood, round(s, 2), c.amb), im, s, flip, int(rot / 6) * 6)
    if rot: paste(c, q, x - q.width / SS / 2, y - 150 * s - q.height / SS / 2, a)
    else: paste(c, q, x - (260 if not flip else 260) * s, y - 360 * s, a)
@disk
def catface(mood='sly', bell=True): A = Art(1000, 900, SS, 500, 470); A.solid(spline([(-260, 430), (-230, 200), (0, 150), (230, 200), (260, 430)]), GI, 60, ow=8); _chead(A, 0, 0, 230, mood); A.line(spline([(-190, 232), (0, 290), (190, 232)], 8, False), INK, 44); A.line(spline([(-190, 232), (0, 290), (190, 232)], 8, False), (206, 44, 54), 32); bell and _bell(A, 0, 356, 62); return A.img
# ================================================================ sheep, bell, cart, bottles
@disk
def sheep_spr(sleep=False, up=False):
    A = Art(360, 330, SS, 180, 290); rng = random.Random(3); y0 = -96 if not sleep else -56; W1, W2 = ((255, 253, 246), (226, 218, 214)), (70, 60, 66)
    if not sleep: [A.solid(tube([(x, -60), (x, -8)], [11, 10]), W2, 4, ow=3.5) for x in (-60, -30, 40, 68)]
    [A.ball(x, y, r, r * .88, W1, 3.5, 14) for x, y, r in ((-76, y0 + 6, 46), (74, y0 + 8, 44), (-40, y0 - 34, 46), (36, y0 - 34, 46), (0, y0 + 24, 52))]; A.ell(0, y0 - 6, 70, 40, (252, 249, 242)); [A.line(spline([(x - 9, y), (x, y - 9), (x + 9, y), (x, y + 6)], 4, False), (214, 206, 206), 3) for x, y in ((rng.uniform(-90, 80), y0 + rng.uniform(-52, 36)) for _ in range(12))]
    hx, hy = 104, y0 - 24 + (24 if sleep else 0); [A.solid(spline([(hx + sx * 26, hy - 16), (hx + sx * 58, hy - 8), (hx + sx * 50, hy + 8), (hx + sx * 26, hy + 2)]), W2, 4, ow=3.5) for sx in (-1, 1)]; A.ball(hx, hy, 34, 42, (92, 80, 86), 4, 14); [A.ball(hx + d, hy - 38, 19, 16, W1, 3) for d in (-16, 2, 18)]
    for sx in (-1, 1):
        if sleep: A.line(spline([(hx + sx * 14 - 8, hy - 4), (hx + sx * 14, hy + 3), (hx + sx * 14 + 8, hy - 4)], 4, False), (250, 250, 250), 3.5)
        else: A.ell(hx + sx * 14, hy - 5, 9, 10, (255, 255, 255)); A.ell(hx + sx * 14 + 2, hy - 4, 4, 5, INK)
    A.line(spline([(hx - 10, hy + 22), (hx, hy + 27), (hx + 10, hy + 22)], 4, False), (240, 200, 200), 3); return A.img
def sheepy(c, x, y, s=1.0, sleep=False, flip=False, rot=0): c.soft_shadow(x, y, 110 * s, 14 * s, 80); im = tinted(('sh', sleep), sheep_spr(sleep), c.amb); q = scaled(('sh', sleep, round(s, 2), c.amb), im, s, flip, int(rot / 5) * 5); paste(c, q, x - q.width / SS / 2, y - 290 * s - (q.height / SS - 330 * s) / 2)
@disk
def bell_spr(): A = Art(420, 420, SS, 210, 220); _bell(A, 0, 0, 130); A.line([(math.cos(a) * 26, -150 + math.sin(a) * 26) for a in np.linspace(0, 6.3, 20)], INK, 18); A.line([(math.cos(a) * 26, -150 + math.sin(a) * 26) for a in np.linspace(0, 6.3, 20)], (236, 180, 60), 11); return A.img
def bell_(c, x, y, s=1.0, rot=0): im = scaled(('bell', round(s, 2)), bell_spr(), s, False, int(rot / 5) * 5); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
def waves(c, x, y, k, col=(255, 230, 130), n=3, r=420):
    for j in range(n):
        u = k * 1.4 - j * .2
        if 0 < u < 1: c.d.ellipse([v * SS for v in (x - r * u, y - r * u * .8, x + r * u, y + r * u * .8)], outline=tuple(int(v * (1 - u * .4)) for v in col), width=max(1, int(10 * (1 - u) * SS)))
FCOL = [(120, 200, 255), (190, 150, 255), (255, 170, 210), (150, 240, 190), (255, 214, 120), (255, 150, 120)]
def _flask(A, x, y, s, col, glow=.6):
    A.glow(x, y - 60 * s, 130 * s, col, glow); q = spline([(x - 16 * s, y - 118 * s), (x - 16 * s, y - 92 * s), (x - 46 * s, y - 60 * s), (x - 44 * s, y - 8 * s), (x, y), (x + 44 * s, y - 8 * s), (x + 46 * s, y - 60 * s), (x + 16 * s, y - 92 * s), (x + 16 * s, y - 118 * s)]); A.solid(q, (tuple(min(255, v + 60) for v in col), col), 14 * s, ow=max(2, 3.5 * s), lit=.7, dark=.25); A.box(x - 18 * s, y - 138 * s, x + 18 * s, y - 112 * s, (190, 146, 96), 4 * s, max(1.6, 3 * s), 4 * s); A.ell(x - 24 * s, y - 52 * s, 5 * s, 20 * s, (255, 255, 255)); [A.ell(x + a * s, y + b * s, 3.4 * s, 3.4 * s, (255, 255, 255)) for a, b in ((6, -40), (20, -60), (-6, -24), (14, -20), (0, -70))]
@disk
def flask_spr(i): A = Art(700, 760, SS, 350, 560); _flask(A, 0, 0, 3.0, FCOL[i], .7); return A.img
def flask(c, x, y, s=1.0, i=0, rot=0): im = scaled(('fl', i, round(s, 2)), flask_spr(i), s, False, int(rot / 4) * 4); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
@disk
def cart_spr(bottles=False):
    """the junk collector's two-wheeled cart; handles to the left"""
    A = Art(1060, 760, SS, 560, 680); wd = (150, 100, 62); A.solid(tube([(-520, -236), (-300, -214), (-200, -206)], [11, 12, 12]), wd, 5, ow=4); A.solid(tube([(-310, -210), (-318, -4)], [9, 9]), wd, 4, ow=4)
    if not bottles:
        A.box(-150, -520, 30, -250, (120, 78, 50), 10, 4); [A.box(-138, -508 + j * 84, 18, -432 + j * 84, (150, 100, 64), 5, 2.5) for j in range(3)]; A.solid(spline([(60, -260), (40, -340), (72, -420), (66, -450), (130, -450), (124, -420), (156, -340), (136, -260)]), ((250, 210, 110), (196, 130, 40)), 24, ow=4, lit=.7); A.box(64, -486, 132, -452, (220, 160, 60), 6, 3); A.solid(tube([(150, -330), (190, -330), (196, -300)], [8, 8, 7]), (220, 160, 60), 4, ow=3)
        A.box(190, -380, 380, -258, (110, 60, 50), 9, 4, 14); A.ball(240, -318, 40, 40, (60, 40, 40), 3); [A.ell(340, -340 + j * 24, 10, 8, (230, 200, 140)) for j in range(3)]; A.ball(-60, -580, 56, 56, (246, 240, 222), 5, 10); A.line([(-60, -580), (-60, -616)], INK, 5); A.line([(-60, -580), (-34, -566)], INK, 5); [A.ell(-60 + math.cos(a) * 44, -580 + math.sin(a) * 44, 3, 3, INK) for a in np.linspace(0, 6.28, 13)]; A.solid(tube([(290, -384), (250, -560), (330, -620)], [30, 30, 28]), (170, 60, 70), 12, ow=4); A.line([(252, -480), (300, -494)], (240, 200, 110), 9); A.line([(262, -540), (314, -560)], (240, 200, 110), 9)
        A.solid([(-280, -260), (-262, -400), (-180, -400), (-168, -260)], (90, 120, 140), 10, ow=4); A.line(spline([(-262, -400), (-222, -450), (-180, -400)], 6, False), INK, 7)
    else:
        A.glow(40, -420, 460, (190, 190, 255), .5); A.box(-280, -424, 380, -404, wd, 5, 3); A.box(-280, -600, -262, -240, wd, 5, 3); A.box(362, -600, 380, -240, wd, 5, 3); [_flask(A, -222 + j * 78, -426, 1.05, FCOL[(j * 2 + 1) % 6], .35) for j in range(8)]; [_flask(A, -222 + j * 78, -256, 1.0, FCOL[(j + 2) % 6], .35) for j in range(8)]
    A.box(-300, -260, 400, -140, wd, 12, 5); [A.line([(-296, y), (396, y)], (110, 70, 44), 4) for y in (-220, -180)]; [A.box(x, -266, x + 16, -134, (104, 100, 104), 4, 2.5) for x in (-250, 40, 340)]
    if bottles: A.line([(-300, -300), (-330, -330)], INK, 4)
    x = 60; A.line([(x + math.cos(a) * 128, -132 + math.sin(a) * 128) for a in np.linspace(0, 6.4, 60)], INK, 30); A.line([(x + math.cos(a) * 128, -132 + math.sin(a) * 128) for a in np.linspace(0, 6.4, 60)], (126, 82, 52), 20); [A.line([(x, -132), (x + math.cos(a) * 122, -132 + math.sin(a) * 122)], (126, 82, 52), 9) for a in np.linspace(0, 6.28, 11)]; A.ball(x, -132, 24, 24, (110, 106, 112), 4)
    if not bottles: A.line([(-300, -250), (-300, -330)], (90, 90, 96), 6); A.box(-324, -330, -276, -262, (60, 58, 66), 5, 3, 6); A.box(-316, -320, -284, -272, (255, 230, 150), 3, 1.5); A.glow(-300, -296, 150, (255, 214, 120), .6)
    return A.img
def cart(c, x, y, s=1.0, bottles=False): c.soft_shadow(x + 20 * s, y, 380 * s, 22 * s, 110); paste(c, scaled(('cart', bottles, round(s, 2), None if bottles else c.amb), cart_spr(bottles) if bottles else tinted('cart', cart_spr(False), c.amb), s), x - 560 * s, y - 680 * s)
@disk
def leafcart_spr():
    A = Art(900, 520, SS, 450, 460); rng = random.Random(5); [A.solid(spline([(x - r, y), (x, y - r * .55), (x + r, y), (x, y + r * .55)]), rng.choice([(232, 150, 50), (206, 96, 44), (240, 196, 80), (170, 120, 50), (150, 150, 60)]), 4, ow=2) for x, y, r in sorted(((rng.uniform(-300, 300), -250 - 110 * math.sqrt(max(0, 1 - (rng.uniform(-1, 1)) ** 2)) * rng.random(), rng.uniform(22, 36)) for _ in range(150)), key=lambda q: q[1])]
    A.solid([(-350, -260), (350, -260), (300, -90), (-300, -90)], ((250, 140, 50), (206, 94, 26)), 22, ow=5); A.line([(-330, -210), (330, -210)], (250, 250, 250), 12); A.text(0, -150, "ТАЗА ҚАЛА", 50, (255, 255, 255)); A.solid(tube([(340, -250), (430, -330)], [9, 9]), (90, 94, 104), 4, ow=3.5)
    for x in (-200, 200): A.ball(x, -56, 56, 56, (44, 44, 50), 5, 14); A.ball(x, -56, 26, 26, (180, 184, 192), 3)
    return A.img
def leafcart(c, x, y, s=1.0, flip=False): c.soft_shadow(x, y, 340 * s, 18 * s, 110); paste(c, scaled(('leaf', round(s, 2), c.amb), tinted('leaf', leafcart_spr(), c.amb), s, flip), x - 450 * s, y - 460 * s)
@disk
def bike_spr():
    A = Art(760, 520, SS, 380, 470); fr = (60, 120, 170)
    for x in (-190, 190): A.line([(x + math.cos(a) * 108, -112 + math.sin(a) * 108) for a in np.linspace(0, 6.4, 50)], INK, 18); [A.line([(x, -112), (x + math.cos(a) * 100, -112 + math.sin(a) * 100)], (176, 180, 190), 2.6) for a in np.linspace(0, 6.28, 15)]; A.ball(x, -112, 13, 13, (150, 154, 164), 3)
    for q in ([(-190, -112), (-60, -290), (130, -290), (0, -112), (-190, -112)], [(-60, -290), (0, -112)], [(130, -290), (190, -112)], [(130, -290), (120, -350), (176, -372)]): A.line(q, INK, 19); A.line(q, fr, 11)
    A.solid(spline([(-110, -306), (-20, -306), (-24, -286), (-96, -284)]), (70, 50, 44), 5, ow=3.5); [bread(A, x, -330, .55, 0) for x in (190, 250)]; A.solid([(150, -350), (300, -350), (280, -240), (170, -240)], (206, 160, 100), 10, ow=4); [A.line([(156, y), (292, y)], (160, 116, 66), 4) for y in (-324, -296, -268)]; return A.img
def biker(c, x, y, s, t, fn, face="scared"):
    c.soft_shadow(x, y, 300 * s, 16 * s, 100); fn(c, x - 50 * s, y - 40 * s + math.sin(t * 12) * 3, s * .84, t, face=face, pose="sit", arms="phone", shadow=False); paste(c, scaled(('bike', round(s, 2), c.amb), tinted('bike', bike_spr(), c.amb), s), x - 380 * s, y - 470 * s + math.sin(t * 12) * 3)
@disk
def taxi_spr(): 
    A = Art(1000, 480, SS, 500, 420); A.img = P.lada_spr(SS, False, True).copy(); A.d = ImageDraw.Draw(A.img); [A.box(-190 + i * 24, -150 + (i % 2) * 11, -166 + i * 24, -139 + (i % 2) * 11, (30, 30, 36), 0, 0) for i in range(16)]; A.box(-70, -368, 60, -324, (255, 244, 180), 7, 4, 8); A.text(-5, -346, "ТАКСИ", 30, INK); return A.img
def taxi(c, x, y, s=1.0, t=0, shake_=0.0, flip=False, inside=None):
    dy = math.sin(t * 40) * 4 * s * shake_; c.soft_shadow(x, y - 2, 400 * s, 20 * s, 120); im = tinted('taxi', taxi_spr(), c.amb); paste(c, scaled(('taxi', round(s, 2), c.amb), im, s, flip), x - 500 * s, y - 420 * s + dy)
    if inside: inside(x, y + dy)
    if c.amb: lights(c, [(x + (400 if not flip else -400) * s, y - 160 * s, 150 * s, (255, 240, 190), .8), (x, y - 346 * s, 120 * s, (255, 230, 130), .4)])
@disk
def samsa_spr(): A = Art(300, 220, SS, 150, 170); A.solid(spline([(-110, 0), (0, -140), (110, 0), (0, 16)], 12), ((244, 190, 106), (196, 122, 52)), 26, ow=5); [A.ell(x, y, 5, 4, (255, 244, 214)) for x, y in ((-40, -40), (0, -70), (30, -30), (-10, -20), (50, -14), (10, -100))]; A.line(spline([(-90, -4), (0, 4), (90, -4)], 5, False), (170, 100, 44), 5); return A.img
def samsa(c, x, y, s=1.0): paste(c, scaled(('samsa', round(s, 2)), samsa_spr(), s), x - 150 * s, y - 170 * s)
@disk
def bread_spr(k=0): A = Art(200, 130, SS, 100, 105); bread(A, 0, 0, 1.0, k); return A.img
def loaf(c, x, y, s=1.0, k=0): paste(c, scaled(('loaf', k, round(s, 2)), bread_spr(k), s), x - 100 * s, y - 105 * s)
def steam(c, x, y, t, s=1.0): smoke(c, x, y, t * .6, 4, .5 * s, .1, (240, 240, 245), .35, 190)
@disk
def pot_spr(): A = Art(420, 330, SS, 210, 270); A.solid(spline([(-150, -200), (150, -200), (146, -40), (110, 0), (-110, 0), (-146, -40)]), ((226, 70, 60), (160, 36, 36)), 28, ow=6); [A.solid(tube([(sx * 148, -160), (sx * 190, -160), (sx * 186, -116), (sx * 148, -110)], [10, 10, 10, 9]), (60, 56, 62), 4, ow=4) for sx in (-1, 1)]; A.ell(0, -202, 152, 26, (70, 60, 66), 6); [A.ball(x, -110, 16, 16, (250, 240, 230), 0, 4) for x in (-70, 0, 70)]; return A.img
@disk
def ladle_spr(): A = Art(420, 160, SS, 60, 80); A.solid(tube([(0, 0), (260, 0)], [11, 11]), (190, 194, 204), 5, ow=5); A.ball(300, 6, 48, 36, (200, 204, 214), 5, 14); return A.img
@disk
def dombra_spr():
    A = Art(260, 900, SS, 130, 640); A.solid(tube([(0, -160), (0, -600)], [15, 11]), (120, 74, 44), 6, ow=5); A.box(-22, -640, 22, -590, (120, 74, 44), 5, 4, 8); [A.box(sx * 30 - 12, -628, sx * 30 + 12, -616, (220, 190, 130), 3, 2.5) for sx in (-1, 1)]; [A.line([(-15, -200 - k * 40), (15, -200 - k * 40)], (230, 210, 170), 3) for k in range(9)]; A.solid(spline([(0, -190), (60, -120), (104, 0), (84, 130), (0, 200), (-84, 130), (-104, 0), (-60, -120)]), ((214, 150, 84), (160, 96, 46)), 30, ow=6); A.ball(0, 10, 13, 13, (50, 34, 28), 3); A.solid(spline([(-46, 120), (0, 90), (46, 120), (0, 146)]), (120, 70, 40), 4, ow=2.5); [A.line([(d, -610), (d, 124)], (250, 246, 230), 2.4) for d in (-6, 6)]; return A.img
def dombra(c, x, y, s=1.0, rot=0): im = scaled(('dom', round(s, 2), c.amb), tinted('dom', dombra_spr(), c.amb), s, False, int(rot / 3) * 3); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
@disk
def sock_spr(): A = Art(360, 420, SS, 150, 60); A.solid(spline([(-60, 0), (60, 0), (58, 150), (90, 210), (170, 240), (170, 300), (60, 320), (-40, 270), (-56, 160)]), ((230, 90, 90), (190, 56, 66)), 24, ow=6); [A.line([(-56, y), (56, y)], (250, 244, 230), 12) for y in (30, 70, 110)]; A.line(spline([(150, 300), (190, 340), (120, 350)], 6, False), (190, 56, 66), 6); [A.line([(-90, -40 + d), (100, 24 - d)], (210, 214, 224), 9) for d in (0, 50)]; return A.img
def sock(c, x, y, s=1.0, rot=0): im = scaled(('sock', round(s, 2), c.amb), tinted('sock', sock_spr(), c.amb), s, False, rot); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
# ================================================================ mother's notebook
PG = ("23:00  Айбектің шалбарын тігу", "00:00  Ертеңгі тамағын дайындау", "02:00  Көрпесін жабу. Тағы ашып тастайды")
@disk
def nb_spr(lines=True):
    A = Art(1500, 940, SS, 750, 470); A.shadow([(-690, -400), (690, -400), (690, 420), (-690, 420)], 22, .5, 8, 14); A.box(-700, -410, 700, 425, (150, 60, 80), 14, 6, 20); A.box(-680, -396, -4, 408, ((254, 250, 236), (240, 232, 208)), 18, 3); A.box(4, -396, 680, 408, ((254, 250, 236), (240, 232, 208)), 18, 3); [A.line([(x0, -300 + j * 62), (x0 + 620, -300 + j * 62)], (186, 204, 226), 2.4) for x0 in (-656, 34) for j in range(11)]; [A.ell(0, -360 + j * 80, 14, 9, (170, 174, 184), 3) for j in range(10)]; return A.img
def nb(c, x, y, s=1.0, rot=0): im = scaled(('nb', round(s, 2)), nb_spr(), s, False, rot); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
# ================================================================ staging helpers
def bgz(c, im, z=1.0, cx=960, cy=540, blur=0, amb=None):
    """another angle of the same place: crop, enlarge and (for close-ups) soften the background like a camera lens"""
    k = ('bgz', id(im), round(z, 2), int(cx), int(cy), blur)
    if k not in _bz:
        if len(_bz) > 24: _bz.clear()
        w, h = im.width / z, im.height / z; x0 = min(max(cx * SS - w / 2, 0), im.width - w); y0 = min(max(cy * SS - h / 2, 0), im.height - h); q = im.convert('RGB').resize(im.size, Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)); _bz[k] = q.filter(ImageFilter.GaussianBlur(blur * SS)) if blur else q
    use(c, _bz[k]); c.amb = amb
_bz = {}
def lay(c, fn, x, y, s, ang=90, t=0, **kw):
    """a character lying down: rotated drawing; (x, y) = middle of the body"""
    n, b = len(world.HEADS), len(world.BUBBLES); tmp = Canvas((0, 0, 0, 0), size=(1000, 1000), mode="RGBA"); tmp.amb = None; fn(tmp, 500, 500 + 430 * s, s, t, shadow=False, **kw); im = tmp.img.rotate(ang, resample=Image.BICUBIC); im = tinted_live(im, c.amb); c.img.paste(im, (int((x - 500) * SS), int((y - 500) * SS)), im); hx, hy = x - math.sin(math.radians(ang)) * 260 * s, y - math.cos(math.radians(ang)) * 260 * s - 150 * s
    for k in range(n, len(world.HEADS)): _, _, q, r = world.HEADS[k]; world.HEADS[k] = (hx, hy, q, r)
    for k in range(b, len(world.BUBBLES)): _, _, x1, x2 = world.BUBBLES[k]; world.BUBBLES[k] = (hx, hy, x1, x2)
def tinted_live(im, am):
    if not am: return im
    q = ImageChops.multiply(im.convert('RGB'), Image.new('RGB', im.size, am)).convert('RGBA'); q.putalpha(im.getchannel('A')); return q
MQ, AQ = (196, 92, 132), (58, 112, 186)     # mother's pink quilt, Aibek's blue one
def topbed(c, who, t, face, m='night', cover=1.0, dx=0, drop=0, tagless=False, **kw):
    """close view from above; cover 0..1 = how far the blanket is pulled up"""
    mum = who == 'mama'; bg(c, bedtop(who, m), amb(m)); f = mama if mum else aibek; br = math.sin(t * 1.7) * 5
    f(c, 960 + dx, 1010, 1.04, t, face=face, shadow=False, **kw); q = quilt(MQ if mum else AQ); paste(c, tinted(('q', mum), q, c.amb), 960 - 570 + drop * .4, lerp(1000, 474, cover) - br * .6 + drop - 30)
def sidebed(c, x, y, fn, t, face='sleep', w=980, col=None, cover=1.0, s=.78, **kw):
    """whole bed from the side with somebody in it; head on the left"""
    col = col or MQ; paste(c, tinted(('bs', w, col), bedside_spr(w, col), c.amb), x - 40, y - 440); lay(c, fn, x + 400 * s / .78, y - 236, s, 90, t, face=face, **kw)
    if cover > 0: im = tinted(('lp', col), lump_spr(640, col), c.amb); br = 1 + .012 * math.sin(t * 1.8); q = im if cover > .98 else im.crop((int(im.width * (1 - cover)), 0, im.width, im.height)); X = x + 300 + (0 if cover > .98 else 700 * (1 - cover)); paste(c, q, X - 30, y - 232 - 190 + (1 - br) * 100)
def zzz(c, x, y, t, s=1.0):
    for j in range(3): u = (t * .35 + j / 3) % 1; c.text(x + u * 90 * s + math.sin(u * 6) * 12, y - u * 170 * s, "Z", (26 + 44 * u) * s, fill=(230, 236, 255), stroke=5 * s, sfill=(60, 70, 120), path=FB)
def bg(c, im, am=None): use(c, im); c.amb = am

# ================================================================ more things for the scenes
@disk
def wallwin(m='eve'):
    """outside wall with one open window (transparent hole 640..1280 x 250..800)"""
    A = Art(1920, 1080, SS); w = tn((218, 200, 172), m); A.solid([(-20, -20), (1940, -20), (1940, 1100), (-20, 1100)], (w, tuple(int(v * .84) for v in w)), 0, ow=0); texture(A, [(0, 0), (1920, 0), (1920, 1080), (0, 1080)], tuple(int(v * .9) for v in w), tuple(min(255, int(v * 1.08)) for v in w), 60, 5, .6); s = tuple(int(v * .7) for v in w)
    [A.line([(0, y), (1920, y)], s, 7) for y in (90, 960)]; [A.line([(x, 0), (x, 1080)], s, 6) for x in (330, 1590)]
    for x in (-150, 1750): A.box(x, 230, x + 320, 780, tn((240, 238, 230), m), 6, 4); A.solid([(x + 18, 250), (x + 302, 250), (x + 302, 760), (x + 18, 760)], (tn((120, 150, 180), m), tn((70, 92, 124), m)), 5, ow=2); A.line([(x + 160, 250), (x + 160, 760)], tn((240, 238, 230), m), 12)
    fr = tn((246, 244, 236), m); A.box(600, 210, 1320, 840, fr, 10, 5); A.d.rectangle([v * SS for v in (640, 250, 1280, 800)], fill=(0, 0, 0, 0)); A.line([(640, 250), (1280, 250), (1280, 800), (640, 800), (640, 250)], INK, 4)
    for x0, x1 in ((640, 520), (1280, 1400)): A.solid([(x0, 250), (x1, 280), (x1, 830), (x0, 800)], fr, 6, ow=4); d = 1 if x1 > x0 else -1; A.solid([(x0 + d * 16, 276), (x1 - d * 16, 302), (x1 - d * 16, 800), (x0 + d * 16, 776)], (tn((170, 196, 220), m), tn((110, 136, 170), m)), 4, ow=2.5)
    A.box(570, 800, 1350, 850, fr, 8, 4); A.solid([(1150, 800), (1140, 724), (1250, 724), (1240, 800)], tn((190, 96, 60), m), 9, ow=4); rng = random.Random(4); [A.solid(spline([(1195 + math.cos(a) * 20, 724 - 20), (1195 + math.cos(a) * r, 700 - abs(math.sin(a)) * r), (1195 + math.cos(a) * 34, 716)]), tn((86, 160, 80), m), 5, ow=2.5) for a, r in ((rng.uniform(3.3, 6.1), rng.uniform(50, 90)) for _ in range(9))]; [A.ball(1195 + dx, 640 + dy, 15, 13, tn((236, 90, 110), m), 2.5) for dx, dy in ((-30, 16), (10, -8), (44, 20))]
    if m != 'day': A.glow(960, 520, 620, (255, 214, 130), .3)
    return A.img
def atwindow(c, t, m='eve', fn=None, inside_=True, **kw):
    """Aibek leaning out of his lit window"""
    use(c, room_warm()); c.amb = None; (fn or aibek)(c, 930, 1290, 1.12, t, shadow=False, **kw); paste(c, wallwin(m), 0, 0); [c.ell(930 + d * 170, 806, 30, 22, SKIN, 7) for d in (-1, 1)] if kw.get('arms', 'down') == 'down' else None
@disk
def room_warm(): A = room((255, 236, 190), (246, 214, 156), (170, 120, 80), (130, 90, 60), 980, 0, 81); A.box(560, 260, 780, 520, (40, 120, 70), 6, 4); A.text(670, 300, "ФУТБОЛ", 34, (255, 230, 90)); A.ball(670, 420, 56, 56, (246, 246, 248), 4, 20); A.glow(960, 200, 900, (255, 240, 190), .5); return rgb(A)
@disk
def dragon_spr(k=0):
    A = Art(1200, 760, SS, 600, 430); G = ((110, 200, 130), (40, 130, 90)); f = math.sin(k / 6 * 2 * math.pi)
    [(A.solid(spline([(110 + d, -20), (70 + d, -150 - 40 * f), (-20 + d, -300 - 90 * f), (-190 + d, -390 - 110 * f)], 8, False) + spline([(-190 + d, -390 - 110 * f), (-230 + d, -270 - 70 * f), (-300 + d, -230 - 50 * f)], 6, False) + spline([(-300 + d, -230 - 50 * f), (-220 + d, -170 - 30 * f), (-190 + d, -110)], 6, False) + spline([(-190 + d, -110), (-90 + d, -80), (-40 + d, 0)], 6, False), (((250, 176, 96), (206, 96, 60)) if d == 0 else ((206, 120, 76), (160, 70, 56))), 24, ow=5), [A.line([(70 + d, -60), (x + d, y - q * f)], (190, 84, 56), 4) for x, y, q in ((-180, -370, 105), (-290, -228, 50), (-185, -112, 0))]) for d in (110, -30)]; A.solid(tube([(420, -120), (300, -10), (120, 20), (-100, 10), (-300, 70), (-450, -10), (-540, -110)], [50, 66, 84, 78, 50, 26, 10]), G, 40, ow=6); A.solid([(-520, -90), (-590, -170), (-500, -160)], (250, 170, 90), 6, ow=4)
    [A.solid([(x - 20, y), (x + 4, y - 52), (x + 28, y + 2)], (250, 190, 80), 6, ow=4) for x, y in ((-240, 6), (-150, -56), (-60, -66), (200, -60), (290, -90))]; [A.solid(tube([(x, 70), (x + 16, 130), (x + 40, 140)], [24, 18, 14]), G, 9, ow=5) for x in (-120, 170)]
    A.solid(spline([(380, -190), (430, -240), (510, -230), (590, -170), (580, -110), (470, -90), (380, -110)]), G, 26, ow=6); [A.solid([(x, -226), (x - 40, -300), (x + 26, -236)], (250, 240, 210), 6, ow=4) for x in (420, 456)]; A.ell(490, -184, 21, 21, (255, 250, 220), 4); A.ell(496, -182, 9, 12, INK); A.ell(572, -160, 6, 5, INK); A.line(spline([(570, -124), (520, -112), (460, -124)], 6, False), INK, 6); return A.img
@disk
def bag_spr(): A = Art(420, 460, SS, 210, 420); A.solid(spline([(-130, 0), (-146, -200), (-100, -320), (100, -320), (146, -200), (130, 0)]), ((70, 120, 200), (40, 76, 140)), 34, ow=6); A.solid(tube([(-40, -326), (0, -372), (40, -326)], [10, 10, 10]), (40, 76, 140), 4, ow=5); A.box(-96, -170, 96, -30, (90, 146, 220), 12, 5, 18); A.line([(-96, -126), (96, -126)], INK, 5); A.line(spline([(-120, -230), (0, -262), (120, -230)], 6, False), INK, 6); return A.img
def flowerdress(c, x, y, s, t, face="scared", rot=0):
    """Aibek tangled in a big flowery dress from the washing line (over his own clothes)"""
    tmp = Canvas((0, 0, 0, 0), size=(1100, 1100), mode="RGBA"); tmp.amb = None; tmp.aibek(550, 1000, s, t, face=face, arms="up", shadow=False); q = lambda a, b: (550 + a * s, 1000 + b * s); P0 = [(-34, -574), (34, -574), (80, -540), (96, -470), (74, -440), (150, -130)] + [(150 - j * 37.5, -130 + (22 if j % 2 else 0)) for j in range(1, 9)] + [(-74, -440), (-96, -470), (-80, -540)]; tmp.poly([q(*v) for v in P0], (240, 150, 180), 7 * s); rng = random.Random(3)
    for a, b in ((-50, -500), (30, -480), (-10, -410), (50, -380), (-60, -340), (10, -310), (80, -270), (-90, -220), (-20, -220), (50, -190), (110, -160)): [tmp.ell(*q(a + math.cos(j * 1.256) * 13, b + math.sin(j * 1.256) * 13), 9 * s, 9 * s, (255, 250, 240)) for j in range(5)]; tmp.ell(*q(a, b), 7 * s, 7 * s, (250, 200, 60))
    im = tinted_live(tmp.img.rotate(rot, resample=Image.BICUBIC), c.amb); c.img.paste(im, (int((x - 550) * SS), int((y - 1000 * 1 + 0) * SS)), im); world.HEADS.append((x, y - 845 * s, s, 'aibek'))
def cloth(c, x, y, w, h, col, t, k=0): sw = math.sin(t * 2.2 + k) * 14; am = c.amb; c.poly([(x, y), (x + w, y), (x + w + sw, y + h * .5), (x + w + sw * 1.6, y + h), (x + w * .5 + sw * 1.4, y + h + 10), (x + sw * 1.6, y + h), (x + sw, y + h * .5)], mul(col, am), 5); [c.line([(x + w * f, y + 8), (x + w * f + sw, y + h * .55), (x + w * f + sw * 1.5, y + h - 6)], mul(tuple(int(v * .84) for v in col), am), 4) for f in (.3, .62)]; [c.rect(x + q - 5, y - 14, x + q + 5, y + 16, mul((230, 200, 140), am), 3) for q in (12, w - 12)]
def rope(c, y=430, x0=0, x1=1920): c.line([(x0 + (x1 - x0) * u / 12, y + 34 * math.sin(math.pi * u / 12)) for u in range(13)], mul((220, 216, 206), c.amb), 5)
