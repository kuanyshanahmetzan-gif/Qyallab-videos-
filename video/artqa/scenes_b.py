"""scenes 7-11: nine Aibeks, eight helpers, the mutiny, Tuesday again and again, the worst moment"""
from scenes_a import *   # noqa
from scenes_a import _bz
def splitline(c, x=960): c.line([(x + 40, 0), (x - 40, 1080)], WHITE, 14)
def stairs(c, z=1.0, cx=960, cy=540, blur=0): B(c, bg_stair(), z, cx, cy, blur)

# ================================================================ 7. NINE AIBEKS
SH_ = dict(ashu='surprised', ekilik='surprised', uyal='surprised', tatti='surprised', mult='surprised')
def f1(c, t, s): room9(c, t, 'eve', main='surprised', mx=1190, arms='up' if t < .9 else 'down'); u = clamp(t / .35); u < 1 and (c.rect(0, 0, 960 * (1 - u), 1080, (112, 74, 84), 10), c.rect(1920 - 960 * (1 - u), 0, 1920, 1080, (112, 74, 84), 10)); 0 < t < 1.8 and tpl(c, 960, 130, "БҰЛ СЕНІҢ КІНӘҢ!", 104, P_(s, t, LS(7, 1)), (255, 120, 100))
go(SC[7]['start'], flat(f1), shake(push(1.0, 1.05), 6), 'flash')
def one(who, z, cx, cy, face=None, x=960, s_=1.35, arms=None, look=(0, 0), extra=None):
    def f(c, t, s): B9(c, 'eve', z, cx, cy, 5); ab(c, x, 1300, s_, t, who, face=face, arms=arms, look=look); extra and extra(c, t, s)
    return f
def f2x(c, t, s): curtain(c, 1010 + 60 * clamp(t / .4), 1980, -20, 1120); on(s, t, WF(7, 2, "апа")) and label(c, 400, 760, "1-ҚАТЕ: «АПА»", 70, bg=(226, 60, 66), sc=P_(s, t, WF(7, 2, "апа")))
go(LS(7, 2) - .3, flat(one('uyal', 1.5, 1400, 420, 'sad', 900, extra=f2x)), push(1.0, 1.08, 960, 500), 'whip')
def f3x(c, t, s): label(c, 430, 330, "2-ҚАТЕ: «КӨП»", 74, bg=(226, 60, 66), sc=P_(s, t, WF(7, 3, "көп")))
def f3(c, t, s): c.img.paste((66, 40, 32), (0, 0, *c.img.size)); [c.poly([(x, -20), (x + 190, -20), (x + 220, 820), (x - 30, 820)], k, 8) for x, k in ((120, (70, 110, 170)), (430, (220, 190, 120)), (1300, (190, 90, 90)), (1620, (120, 90, 150)))]; ab(c, 960, 1300, 1.35, t, 'ekilik', arms='shrug'); f3x(c, t, s)
go(LS(7, 3) - .25, flat(f3), push(1.0, 1.08, 960, 500))
def f4(c, t, s): B9(c, 'eve', 1.8, 1500, 640, 4); c.rect(0, 0, 1920, 170, (196, 140, 92), 9); [c.rect(x, 160, x + 70, 1090, (156, 110, 72), 8) for x in (110, 1740)]; ab(c, 960, 1330, 1.2, t, 'mult'); label(c, 1480, 420, "3-ҚАТЕ: ТЕРЕЗЕ", 70, bg=(226, 60, 66), sc=P_(s, t, WF(7, 4, "директор")))
go(LS(7, 4) - .25, flat(f4), push(1.0, 1.08, 960, 520))
def f5(c, t, s): B9(c, 'eve', 1.6, 500, 400, 5); [ab(c, x, 1230, 1.05, t + k, 'tatti', face='happy' if k != 1 else None, say='tatti' if k == 1 else 'x') for k, x in enumerate((430, 960, 1490))]
go(LS(7, 5) - .35, flat(f5), push(1.0, 1.07, 960, 500), 'zoom')
def f6(c, t, s): B9(c, 'eve', 1.5, 700, 440, 5); ab(c, 1240, 1270, 1.25, t, 'ashu', arms='hips', look=(-1, 0)); aibek(c, 520, 1270, 1.2, t, face="surprised" if t > 1 else "cool", look=(1, 0))
go(LS(7, 6) - .3, flat(f6), push(1.0, 1.07, 900, 500))
def f6b(c, t, s): rayz(c, t * 6, (150, 24, 40), (176, 36, 54)); ab(c, 960, 1290, 1.4, t, 'ashu', arms='point'); label(c, 1430, 800, "4-ҚАТЕ: ЖАМАН СӨЗ", 50, bg=(30, 30, 40), sc=P_(s, t, WF(7, 6, "айтқан")))
go(WF(7, 6, "Ал") - .1, flat(f6b), shake(push(1.0, 1.12, 960, 460), 4), 'zoom')
def f7(c, t, s):
    rayz(c, t * 4, (34, 50, 110), (44, 64, 132)); a = at(s, WF(7, 7, "артта")); btn(c, 960, 330, .75, None, 1 if .5 < (t % 2) < .66 else 0, t=t, warm=1)
    if t < a: aibek(c, 960, 1180, .75, t, face="cool"); k = P_(s, t, WF(7, 7, "өшірмейді")); label(c, 400, 420, "ҚАТЕ", 110, bg=(226, 60, 66), sc=1); k > .02 and tpl(c, 1540, 420, "ӨШПЕЙДІ!", 100, k)
    else: u = ease((t - a) / .9); aibek(c, 960 + 460 * u, 1090, .82, t, face="cool", walk=t * 9 if u < 1 else None); ab(c, 960 - 460 * u, 1090, .82, t, 'uyal', look=(1, 0)); u > .6 and (label(c, 1420, 300, "КЕТТІ", 66, bg=(40, 140, 90), sc=pop(t, a + .7, .2)), label(c, 500, 300, "ҚАЛДЫ", 66, bg=(226, 60, 66), sc=pop(t, a + .85, .2)))
go(LS(7, 7) - .3, flat(f7), push(1.0, 1.04), 'whip')
def f7b(c, t, s): rayz(c, t * 4, (34, 50, 110), (44, 64, 132)); n = min(7, 1 + int(max(0, t - .15) / .3)); [ab(c, 240 + k * 240, 1010, .56 * pop(t, .15 + k * .3, .2) + .001, t, w) for k, w in enumerate(('uyal', 'ekilik', 'mult', 'tatti', 'tatti', 'tatti', 'ashu')) if t > .16 + k * .3]; btn(c, 960, 260, .7, n + 1, 1 if (t - .15) % .3 < .1 and t < 2.2 else 0, t=t, warm=1)
go(WF(7, 7, "Әр") - .15, flat(f7b), push(1.0, 1.04), 'zoom')
def f8(c, t, s): room9(c, t, 'eve', main='happy' if on(s, t, WF(7, 8, "дұрыс")) else 'think', arms='shrug' if on(s, t, WF(7, 8, "дұрыс")) else 'down'); label(c, 1420, 180, "8 = 8", 100, bg=(40, 140, 90), sc=P_(s, t, WF(7, 8, "Бәрі"))); on(s, t, WF(7, 8, "Мұнда")) and [(c.ell(x, y, 36, 36, (40, 140, 90), 5, outline=WHITE), c.text(x, y, str(j + 1), 44, WHITE, path=FB)) for j, (x, y) in enumerate(HD9) if t > at(s, WF(7, 8, "Мұнда")) + j * .1]
go(LS(7, 8) - .3, flat(f8), push(1.0, 1.05, 1000, 540), 'fade')
def f9(c, t, s): rayz(c, t * 3, (18, 20, 30), (26, 30, 42)); k = on(s, t, WF(7, 9, "есептегіште")); tpl(c, 960, 200, "ДҰРЫС ЕМЕС!", 130, 1 if not k else 0, (255, 120, 100)); btn(c, 960, 480 if not k else 380, 1.1, 8 if not k else 1, t=t, warm=1); k and (vhs(c, t, .8, False) if t < at(s, WF(7, 9, "есептегіште")) + .8 else None, tpl(c, 960, 860, "БАСЫНДА-АҚ «1»", 100, P_(s, t, WF(7, 9, "бір"))))
go(LS(7, 9) - .25, flat(f9), push(1.0, 1.06), 'flash')
def f9b(c, t, s): rayz(c, t * 3, (60, 24, 90), (76, 34, 112)); c.text(960, 330, "8 − 1 = 7", 230 * max(.01, P_(s, t, s.start + .25)), WHITE, stroke=16, path=FB); label(c, 560, 640, "БАСТЫ: 7 РЕТ", 88, bg=(40, 140, 90), sc=P_(s, t, WF(7, 9, "жеті"))); label(c, 1380, 640, "АРТЫҚ АЙБЕК: 8", 88, bg=(226, 60, 66), sc=P_(s, t, WF(7, 9, "артық"))); ask(c, 960, 860, P_(s, t, WF(7, 9, "сегіз")) * 1.1, t)
go(WF(7, 9, "Демек") - .1, flat(f9b), push(1.0, 1.08), 'zoom')
def f10(c, t, s): room9(c, t, 'eve', main='surprised', sil=True, faces=dict(ashu='surprised', ekilik='surprised', uyal='surprised'))
go(LE(7, 9) + .1, flat(f10), push(1.0, 2.6, 960, 540, 380, 900), 'cut')
def f11(c, t, s): underbed(c, t, 'sad', light=.4, look=(1, 0)); lay(c, aibek, 1560, 330, 1.0, 180, t, face="scared" if t < 1 else "surprised")
go(LS(7, 10) - .15, flat(f11), push(1.0, 1.06), 'whip')
def f12(c, t, s): underbed(c, t, 'sad', light=.2); steam_ = None; dark(c, .12)
go(LS(7, 11) - .35, flat(f12), push(1.08, 1.34, 960, 540))

# ================================================================ 8. EIGHT HELPERS
def g1(c, t, s): room9(c, t, 'eve', main=None); q = at(s, WF(8, 1, "көмекші")); aibek(c, 1190, 1040, .92, t, face="think" if t < at(s, WF(8, 1, "емес")) else "happy", arms="think" if t < at(s, WF(8, 1, "емес")) else "up"); tpl(c, 1020, 130, "8 КӨМЕКШІ!", 104, P_(s, t, WF(8, 1, "көмекші")))
go(SC[8]['start'] - .1, flat(g1), push(1.0, 1.12, 1100, 560), 'fade')
def g2(c, t, s): rayz(c, t * 6, (40, 140, 90), (52, 160, 106)); aibek(c, 420, 1100, 1.05, t, face="cool", arms="point"); c.rect(900, 160, 1700, 900, (255, 253, 244), 9, r=20); c.text(1300, 240, "ЖОСПАР", 90, (226, 60, 66), path=FB); [c.text(960, 380 + k * 125, q, 58, OUT, path=FX, anchor='lm') for k, q in enumerate(("1. Үй жұмысы", "2. Нан", "3. Ыдыс", "4. Көрші"))]
go(LS(8, 2) - .3, flat(g2), push(1.0, 1.06), 'whip')
def ticket(c, t, tx): label(c, 960, 140, tx, 72, bg=(40, 140, 90), sc=pop(t, .1, .2))
def g3(c, t, s): B9(c, 'eve', 1.4, 500, 460, 4); ab(c, 960, 1190, 1.1, t, 'ekilik', face='happy', arms='down', look=(0, 1)); tablew(c, 420, 1500, 880); nb(c, 960, 860, .42); ticket(c, t, "ЕКІЛІК: ҮЙ ЖҰМЫСЫ")
go(WF(8, 2, "Екілік") - .1, flat(g3), push(1.0, 1.06))
def g4(c, t, s): yd(c, m='eve'); X = 500 + 420 * t; ab(c, X, 1040, .95, t, 'mult', face='happy', arms='up', walk=t * 11); loaf(c, X, 250, 1.6); ticket(c, t, "МҮЛТ: НАН")
go(WF(8, 2, "Мүлт") - .1, flat(g4), push(1.0, 1.05), 'whip')
def dishes(c, x, y, s=1.0, n=6): [c.ell(x, y - k * 26 * s, 120 * s, 26 * s, (250, 250, 250), 6 * s) or c.ell(x, y - k * 26 * s - 3 * s, 80 * s, 14 * s, (226, 232, 240)) for k in range(n)]
def g5(c, t, s): kw(c, t); [ab(c, x, 1010, .82, t + k, 'tatti', arms='up', say='x') for k, x in enumerate((700, 1010, 1320))]; dishes(c, 330, 900, 1.0, 9); dishes(c, 1660, 900, 1.0, 7); ticket(c, t, "ТӘТТІЛЕР: ЫДЫС")
go(WF(8, 2, "Үш") - .1, flat(g5), push(1.0, 1.05))
def g6(c, t, s): stairs(c); ab(c, 700, 1030, .95, t, 'ashu', arms='hips'); label(c, 1330, 420, "СЫПАЙЫ...", 84, sc=P_(s, t, WF(8, 2, "сыпайы"))); ticket(c, t, "АШУШАҢ: КӨРШІ")
go(WF(8, 2, "Ашушаң") - .1, flat(g6), push(1.0, 1.08, 800, 540), 'whip')
def g7(c, t, s): rayz(c, t * 6, (34, 50, 110), (44, 64, 132)); clock(c, 960, 390, .68, 7 + t * .1, t * 7); tpl(c, 960, 810, "10 МИНУТТАН КЕЙІН", 100, P_(s, t, LS(8, 3)))
go(LS(8, 3) - .3, flat(g7), push(1.0, 1.06), 'zoom')
def g8(c, t, s):
    c.img.paste((196, 146, 96), (0, 0, *c.img.size)); c.rect(330, 40, 1590, 1130, (254, 252, 244), 8); [c.line([(350, y), (1570, y)], (186, 206, 232), 3) for y in range(130, 1100, 90)]; q = ("2 + 2", "7 × 8", "9 − 4", "6 × 6", "100 : 5", "3 × 9", "8 + 7", "12 : 3", "5 × 5", "1 + 1")
    for k in range(10): x = 420 + (k // 5) * 610; y = 175 + (k % 5) * 160; c.text(x, y, q[k] + " =", 66, OUT, path=FX, anchor='lm'); t > .35 + k * .16 and c.text(x + 300, y, "көп", 72 * pop(t, .35 + k * .16, .15), (40, 80, 170), path=FX, anchor='lm')
    c.text(960, 540, "2", 520 * P_(s, t, WF(8, 3, "көп") + .1), (226, 36, 46), path=FB) if on(s, t, WF(8, 3, "көп") + .11) else None
go(WF(8, 3, "Дәптерде") - .1, flat(g8), push(1.0, 1.06, 960, 500), 'cut')
def g9(c, t, s): B(c, houses('eve')); k = at(s, WF(8, 3, "терезесіне")); u = clamp((t - .15) / max(.3, k + .1 - .15)); ab(c, 420, 1080, .8, t, 'mult', face='happy' if u < 1 else 'surprised', arms='up' if u > .2 else 'down'); loaf(c, 480 + 800 * u, 460 - 160 * u - 180 * math.sin(math.pi * u), 1.0); u >= 1 and (bang(c, 1280, 300, 150, 1.4 - min(1, (t - k)) * .7), shards(c, 1280, 420, clamp((t - k) / .7), 1.0, False), tpl(c, 1400, 700, "ДЗЫҢ!", 130, pop(t, k + .1, .2)))
go(WF(8, 3, "Нан") - .1, flat(g9), push(1.0, 1.05), 'whip')
def g10(c, t, s): kw(c, t, 1.4, 1000, 450, 3); q = on(s, t, WF(8, 3, "Жалап")); [ab(c, x, 1220, 1.05, t + k, 'tatti', say='x', face='happy' if not q else 'surprised') for k, x in enumerate((430, 960, 1490))]; [(c.ell(x, 640 + 14 * math.sin(t * 9 + x), 150, 150, (252, 252, 252), 8), c.ell(x, 640 + 14 * math.sin(t * 9 + x), 100, 100, (232, 238, 246), 4)) for x in (430, 960, 1490)]; [star_x(c, x + 80, 560, 40 * abs(math.sin(t * 5 + x)), WHITE, 4, 4) for x in (430, 960, 1490)]; tpl(c, 960, 150, "ЖАЛАП ШЫҚТЫ!", 116, P_(s, t, WF(8, 3, "Жалап")))
go(WF(8, 3, "Ыдыс") - .1, flat(g10), push(1.0, 1.06))
def g11(c, t, s): stairs(c, 1.25, 700, 560, 0); korshi_(c, 660, 1130, 1.08, t, face="surprised", arms="hips"); ab(c, 1330, 1130, .98, t, 'ashu', look=(-1, 0)); loaf(c, 660, 340, 1.0) if t < .0 else None
go(LS(8, 4) - .3, flat(g11), shake(push(1.0, 1.08, 900, 480), 4), 'cut')
def g12(c, t, s): B(c, kitchen('eve', False, True), 1.0); c.amb = (240, 226, 226); on_ = t < at(s, WF(8, 5, "қорқып")); aibek(c, 1180, 1050, .95, t, face="think", arms="think", look=(-1, 0)); [c.line([(150 + a, 200 + b), (100 + a * 1.2, 150 + b)], (255, 226, 80), 12) for a, b in ((0, 0), (300, 0), (0, 260))] if on_ else None
def fridge(c, t, face='scared', talk=True, light=1):
    c.img.paste((214, 232, 246), (0, 0, *c.img.size)); [c.rect(-10, y, 1930, y + 26, (240, 248, 255), 6) for y in (300, 700)] if False else None; c.rect(0, 0, 1920, 1080, (196, 222, 244)); c.rect(140, 30, 1780, 1050, (228, 242, 252), 12, r=40); [c.line([(150, y), (1770, y)], (170, 196, 220), 14) for y in (350, 760)]; lights(c, [(960, 60, 700, (255, 255, 236), .6)])
    pan_(c, 400, 346, 1.0); jar(c, 1500, 346, 1.0); jar(c, 1660, 346, .9); [c.ell(330 + k * 90, 722, 38, 44, (250, 246, 230), 5) for k in range(3)]; c.rect(1430, 610, 1700, 754, (250, 206, 90), 7, r=10); c.text(1565, 684, "МАЙ", 60, OUT, path=FB)
    ab(c, 960, 1300, 1.25, t, 'uyal', face=face, arms='hips' if face != 'scared' else 'phone', shadow=False); [c.line([(960 + d * (190 + 8 * math.sin(t * 40)), 330 + k * 60), (960 + d * 230, 330 + k * 60)], (120, 170, 230), 8) for d in (-1, 1) for k in range(3)]
def g12a(c, t, s): stairs(c, 1.5, 300, 520, 4) if False else B9(c, 'eve', 1.4, 1300, 460, 4); ab(c, 960, 1240, 1.15, t, 'uyal', face='scared', arms='up'); waves(c, 300, 260, (t * 1.6) % 1, (255, 226, 80), 3, 260); tpl(c, 470, 260, "ДЗЫҢ-ДЗЫҢ!", 78, pop(t, .15, .2)); t > 1.4 and None
go(LS(8, 5) - .3, flat(g12a), shake(push(1.0, 1.06), 5), 'whip')
def g12b(c, t, s): fridge(c, t, 'scared' if not on(s, t, WF(8, 5, "Ол")) else 'smile')
go(WF(8, 5, "тоңазытқышқа") - .1, flat(g12b), push(1.0, 1.12, 960, 520), 'cut')
def g13(c, t, s): kw(c, t, 1.3, 900, 460, 3); aibek(c, 960, 1260, 1.28, t, face="scared", arms="up"); [c.line([(960 + a * 330, 330 + b * 140), (960 + a * 470, 330 + b * 200)], (255, 90, 80), 16) for a, b in ((-1, -.8), (1, -.8), (-1.1, .5), (1.1, .5))]
go(LS(8, 6) - .3, flat(g13), shake(push(1.0, 1.08, 960, 460), 6), 'zoom')
def g14(c, t, s): fridge(c, t, 'sad'); on(s, t, LE(8, 7) + .2) and tpl(c, 420, 540, "ЛОГИКА!", 100, P_(s, t, LE(8, 7) + .2))
go(LS(8, 7) - .3, flat(g14), push(1.0, 1.12, 960, 480), 'cut')

# ================================================================ 9. THE MUTINY
def i1(c, t, s): rayz(c, t * 3, (120, 30, 40), (142, 40, 52)); c.poly([(1000, 0), (1920, 0), (1920, 1080), (920, 1080)], (30, 60, 120)); splitline(c); ab(c, 480, 1240, 1.2, t, 'ashu', arms='point'); aibek(c, 1450, 1240, 1.2, t, face="surprised" if t > 1 else "cool", look=(-1, 0)); label(c, 480, 180, "НАҒЫЗ?", 70, sc=P_(s, t, WF(9, 1, "нағыз"))); label(c, 1450, 180, "НАҒЫЗ?", 70, sc=P_(s, t, WF(9, 1, "мен")))
go(SC[9]['start'], flat(i1), push(1.0, 1.05), 'whip')
def i2(c, t, s): B9(c, 'eve', 1.5, 1300, 440, 5); aibek(c, 960, 1280, 1.32, t, face="cool", arms="hips"); heart(c, 1420, 330, 100 * P_(s, t, WF(9, 2, "апам")), crack=0) if on(s, t, WF(9, 2, "апам")) else None
go(LS(9, 2) - .25, flat(i2), push(1.0, 1.08, 960, 480))
def i3(c, t, s): B9(c, 'eve', 1.5, 700, 440, 5); ab(c, 960, 1280, 1.32, t, 'ashu', arms='down', face='sad' if on(s, t, WF(9, 3, "Бірақ")) else None); [ab(c, x, 1090, .7, t, w, face='sad', arms='down', say='x') for x, w in ((330, 'ekilik'), (1600, 'uyal'))]
go(LS(9, 3) - .25, flat(i3), push(1.0, 1.1, 960, 470))
def i4(c, t, s): room9(c, 0.0, 'eve', main='sad', faces=dict(ashu='sad', ekilik='sad', uyal='sad', tatti='sad', mult='sad')); dark(c, .35); c.text(960, 140, "." * (1 + int(t * 2) % 3), 190, (200, 210, 255), path=FB)
go(LS(9, 4) - .3, flat(i4), push(1.0, 1.06), 'fade')
def i5(c, t, s): rayz(c, t * 8, (150, 24, 40), (176, 36, 54)); btn(c, 960, 290 + 8 * math.sin(t * 5), .7, 8, t=t, warm=1); [ab(c, x, 1180, .95, t + k, w, arms='up', face=None if w == 'ashu' else 'happy', say=w if w == 'ashu' else 'x') for k, (x, w) in enumerate(((230, 'ekilik'), (600, 'mult'), (960, 'ashu'), (1320, 'uyal'), (1690, 'tatti')))]
go(LS(9, 5) - .3, flat(i5), shake(push(1.0, 1.08), 5), 'flash')
def i6(c, t, s): B9(c, 'eve', 1.4, 1200, 440, 4); aibek(c, 960, 1240, 1.2, t, face="scared", arms="shrug"); btn(c, 1290, 640, .4, 8, t=t, warm=1); [ab(c, x, 1150, .8, t, w, arms='up', say='x') for x, w in ((230, 'ashu'), (1700, 'ekilik'))]
go(LS(9, 6) - .2, flat(i6), push(1.0, 1.08, 1000, 500))
def i7(c, t, s): kw(c, t, 1.5, 700, 440, 5) if False else B9(c, 'eve', 1.6, 500, 420, 5); ab(c, 960, 1300, 1.35, t, 'tatti', face='smile'); on(s, t, WF(9, 7, "жеті")) and tpl(c, 1470, 330, "×7", 190, P_(s, t, WF(9, 7, "жеті")))
go(LS(9, 7) - .3, flat(i7), push(1.0, 1.08, 960, 480))
def i8(c, t, s): q = at(s, WF(9, 8, "Табылғаны")); B9(c, 'eve', 1.5, 1200, 420, 5); aibek(c, 960, 1290, 1.35, t, face="surprised" if t < 1.2 else "think", look=(math.sin(t * 5), 0)); [c.ell(1330 + k * 74, 330, 22, 22, WHITE, 5) for k in range(int(t * 3) % 4)]
go(LS(9, 8) - .3, flat(i8), push(1.0, 1.1, 960, 470))
GANG = (('ashu', 0), ('ekilik', 1), ('mult', 2), ('tatti', 3), ('uyal', 4), ('tatti', 5))
def gang(c, t, x, y, s, gap, d=1): [ab(c, x - d * k * gap, y + 10 * (k % 2), s, t + k * .2, w, arms='up', walk=t * 15 + k, say='x') for w, k in reversed(GANG)]
def i9a(c, t, s): c.img.paste((214, 190, 150), (0, 0, *c.img.size)); [c.line([(0, y), (1920, y)], (196, 170, 128), 6) for y in (880,)]; c.rect(0, 880, 1920, 1080, (150, 104, 70)); [boot(c, x, 940 - 60 * abs(math.sin(t * 14 + p)), 1.5, 20 * math.sin(t * 14 + p), (250, 250, 250)) for x, p in ((760, 0), (1080, 1.57))]; [c.line([(980 + a, 200 if False else 0), (1000 + a * 1.2, 800)], NAVY, 120) for a in ()] ; [c.line([(x, 300 + k * 150), (x + 260, 300 + k * 150)], WHITE, 9) for k, x in enumerate((120, 40, 200, 90))]
def i9b(c, t, s): hal(c); X = 300 + 900 * t; aibek(c, X + 250, 1040, .85, t, face="scared", arms="up", walk=t * 16); btn(c, X + 415, 390, .2, None); gang(c, t, X - 160, 1040, .68, 230); [c.line([(x, 260 + k * 170), (x + 240, 260 + k * 170)], WHITE, 7) for k, x in enumerate((200, 90, 300, 160))]
go(WF(9, 8, "Табылғаны") - .1, flat(i9b), push(1.0, 1.04), 'whip')
def i10(c, t, s): stairs(c); u = t / 1.3; [ab(c, 1500 - 300 * (t * 1.7 - k * .45), 1010 - 300 * clamp(1 - (t * 1.7 - k * .45) / 1.5), .6, t + k, w, arms='up', walk=t * 15 + k, say='x', face='scared' if w == 'aibek' else None) for k, (w, _) in reversed(list(enumerate([('aibek', 0)] + list(GANG[:4])))) if t * 1.7 - k * .45 > -.2]
go(LE(9, 8) - .35, flat(i10), push(1.0, 1.04), 'cut')
def i11(c, t, s): yd(c, m='eve'); X = 1500 - 700 * t; aibek(c, X - 250, 1050, .85, t, face="scared", arms="up", walk=t * 16); btn(c, X - 420, 400, .2, None); gang(c, t, X + 160, 1050, .68, 230, -1)
go(LE(9, 8) + 1.15, flat(i11), push(1.0, 1.04), 'whip')
def flyb(c, t, x0, y0, x1, y1, u, h=260, s=.42): x = lerp(x0, x1, u); y = lerp(y0, y1, u) - h * math.sin(math.pi * u); [btn(c, lerp(x0, x1, max(0, u - q)), lerp(y0, y1, max(0, u - q)) - h * math.sin(math.pi * max(0, u - q)), s * .6, None) for q in ()]; btn(c, x, y, s, None, rot=t * 380, t=t, warm=1)
def i12(c, t, s): B9(c, 'eve'); wardrobe(c, 560, 860, 420, 600, 0); u = clamp(t / 1.5); flyb(c, t, 180, 520, 1500, 420, u, 340); [ab(c, x, 1120, .62, t + k, w, arms='up', face='surprised', say='x', look=(u * 2 - 1, -1)) for k, (x, w) in enumerate(((330, 'ashu'), (760, 'ekilik'), (1180, 'aibek'), (1580, 'tatti')))]
go(LS(9, 9) - .35, flat(i12), push(1.0, 1.05), 'whip')
def i13(c, t, s): B9(c, 'eve', 1.3, 1100, 400, 3); sw = 14 * math.sin(t * 7) * clamp(1 - t / 2.5); c.line([(960, -10), (960 + sw * 6, 330)], OUT, 11); c.poly([(960 + sw * 6 - 70, 320), (960 + sw * 6 + 70, 320), (960 + sw * 6 + 230, 520), (960 + sw * 6 - 230, 520)], (250, 206, 90), 9); lights(c, [(960 + sw * 6, 560, 420, (255, 236, 160), .7)]); u = clamp(t / 1.5); flyb(c, t, 960 if u > .3 else 300, 250, 1700, 900, clamp((t - .4) / 1.1), 200, .5) if t > .4 else btn(c, lerp(200, 960, t / .4), lerp(500, 270, t / .4), .5, None, rot=t * 380); .38 < t < .7 and bang(c, 960, 290, 130)
go(WF(9, 9, "Шамнан") - .1, flat(i13), push(1.0, 1.05), 'cut')
def i14(c, t, s): B9(c, 'eve', 1.6, 1300, 620, 4); cat(c, 960, 1030, 2.4, 'sit', 0, mood='calm' if t < .5 else 'sly') ; k = clamp(t / .35); btn(c, 960, lerp(-80, 300, k ** 2) - 14 * abs(math.sin(t * 6)) * (1 - clamp(t)), .42, None, t=t, warm=1); t > .5 and ask(c, 1380, 330, pop(t, .5, .2), t)
go(WF(9, 9, "Мысықтың") - .1, flat(i14), push(1.0, 1.08, 960, 560))
def i15(c, t, s): B9(c, 'eve', 1.3, 960, 420, 4); dark(c, .25, (20, 10, 60)); ab(c, 960, 1230, 1.15, t, 'mult', face='surprised' if t < 1.4 else 'happy', arms='up'); y = -60 + 190 * clamp(t / 2.4); btn(c, 960, y, .5, None, rot=t * 60, t=t, warm=1); [ab(c, x, 1130, .72, t, w, face='surprised', arms='down', say='x', look=(1 if x < 900 else -1, -1)) for x, w in ((300, 'ashu'), (1620, 'aibek'))]
go(WF(9, 9, "Енді") - .1, flat(i15), push(1.0, 1.1, 960, 440), 'fade')
def i16(c, t, s): rayz(c, t * 2, (30, 20, 70), (40, 28, 90)); [ab(c, x, 1240 + 30 * abs(k - 2), 1.0, t * .3 + k, w, face='surprised', arms='down', say='x', look=(0, -1)) for k, (x, w) in enumerate(((200, 'tatti'), (560, 'ekilik'), (960, 'mult'), (1360, 'ashu'), (1720, 'aibek')))]; btn(c, 960, lerp(120, 300, clamp(t / max(.5, s.end - s.start))), .5, None, rot=t * 50, t=t, warm=1)
go(WF(9, 9, "Ал") - .1, flat(i16), push(1.0, 1.15, 960, 560), 'zoom')
def i17(c, t, s): B9(c, 'eve', 1.6, 960, 700, 3); u = clamp(t / .9); [c.line([(960 + d * 90, 1100), (960 + d * 60, 560 - 40 * u)], SKIN, 60) for d in ()]; y = lerp(-140, 760, u ** 2); btn(c, 960, y, .8, 8, rot=20 * (1 - u), t=t, warm=1); [palm_(c, 960 + d * 420, 560, .6) for d in (-1, 1)]; u >= 1 and tpl(c, 960, 200, "ӨТІП КЕТТІ!", 100, pop(t, .9, .2))
go(LE(9, 9) - .75, flat(i17), push(1.0, 1.06), 'cut')
go(PR[9] - .13, pressshot(9), push(1.0, 1.05), 'cut')

# ================================================================ 10. TUESDAY, TUESDAY, TUESDAY
def sunup(c, t, k, m='morning'):
    """the sun shoots up in the window; k 0..1"""
    B9(c, m); y = lerp(760, 170, ease(k)); lights(c, [(1380, y, 420, (255, 226, 130), .8)]); c.ell(1380, y, 86, 86, (255, 214, 70), 8) if y < 560 else None
def loopm(n, hands=None):
    """one more Tuesday morning; every time it is shorter and there are more Aibeks"""
    def f(c, t, s): sunup(c, t, t / .7); calendar(c, 700, 420, .95, flip=clamp(1 - t / .4)); [mini(c, x, 1060, .42, k, t) for k, x in enumerate(range(90, 640, 130)[:n])]; mama(c, 1640, 1080, .98, t, face="surprised", arms="hips"); aibek(c, 1080, 1070, .9, t, face="surprised" if n < 2 else "scared", arms="down", look=(1, 0))
    return f
go(SC[10]['start'] - .2, flat(loopm(1)), push(1.0, 1.06, 1000, 560), 'flash')
def j2(c, t, s): kt(c, 'morning', 1.4, 1100, 480, 4) if False else B9(c, 'morning', 1.5, 1300, 440, 5); aibek(c, 960, 1290, 1.35, t, face="surprised", arms="shrug"); btn(c, 1560, 380, .5, 9, t=t, warm=1)
go(LS(10, 2) - .25, flat(j2), push(1.0, 1.08, 960, 480))
def grab_(who, n):
    def f(c, t, s): B9(c, 'morning', 1.5, 700, 440, 5); ab(c, 800, 1260, 1.25, t, who, arms='point', face=None if who == 'ashu' else 'happy'); btn(c, 1360, 620, .6, n, t=t, warm=1)
    return f
go(LS(10, 3) - .2, flat(grab_('ashu', 9)), shake(push(1.0, 1.1, 1000, 520), 4), 'whip')
go(PR[10] - .13, pressshot(10), push(1.0, 1.05), 'cut')
go(PR[10] + .5, flat(loopm(3)), push(1.0, 1.06, 1000, 560), 'flash')
go(LS(10, 5) - .15, flat(grab_('ekilik', 10)), shake(push(1.0, 1.1, 1000, 520), 4), 'whip')
go(PR[11] - .13, pressshot(11), push(1.0, 1.05), 'cut')
go(PR[11] + .4, flat(loopm(5)), push(1.0, 1.05, 1000, 560), 'flash')
def j7(c, t, s):
    rayz(c, t * 10, (240, 150, 50), (250, 172, 72)); P = [WF(10, 7, "Сейсенбі", 0), WF(10, 7, "сейсенбі", 1), WF(10, 7, "сейсенбі", 2)]; [calendar(c, 420 + k * 540, 520, 1.4 * P_(s, t, P[k]) + .001) for k in range(3)]; k = on(s, t, WF(10, 7, "күтпеген")); not on(s, t, P[2]) and k and ask(c, 1500, 520, 1.6, t)
go(LS(10, 7) - .2, flat(j7), push(1.0, 1.05), 'zoom')
def j8(c, t, s): a = t * 3.4; d = .5 + .5 * math.sin(a); B(c, houses('morning')); dark(c, .62 * (1 - d), (10, 10, 50)); X = 960 - 900 * math.cos(a); Y = 620 - 520 * math.sin(a); lights(c, [(X, Y, 420, (255, 226, 130), .7)]) if math.sin(a) > 0 else None; math.sin(a) > 0 and c.ell(X, Y, 90, 90, (255, 214, 70), 9); aibek(c, 960, 1070, .8, t, face="surprised", look=(-math.cos(a), -math.sin(a)))
go(WF(10, 7, "Күн") - .1, flat(j8), push(1.0, 1.05), 'whip')
def j9(c, t, s): B(c, houses('morning'), 1.6, 900, 400, 3); c.rect(0, 860, 1920, 1080, (150, 100, 66), 9); [c.rect(x, 700, x + 60, 1080, (170, 116, 76), 7) for x in range(40, 1920, 170)]; rooster(c, 900, 830, 1.9, t, on(s, t, WF(10, 7, "қарлығып"))); label(c, 1480, 260, "КУ-КА..." if not on(s, t, WF(10, 7, "қарлығып")) else "КХ... КХ...", 92, OUT, WHITE, sc=P_(s, t, s.start + .3))
go(WF(10, 7, "Әтеш") - .1, flat(j9), push(1.0, 1.08, 960, 560))
def j10(c, t, s): T = s.start + t; n = 30 if T >= WF(10, 8, "Отыз") else 12; n = 50 if T >= WF(10, 8, "Елу") else n; n = 70 if T >= WF(10, 8, "Жетпіс") else n; yd(c); r = {12: 2, 30: 3, 50: 5, 70: 6}[n]; crowd100(c, t, 760 - r * 14, 1060, .30 if r > 3 else .42, .55, r, hop=16); tpl(c, 960, 190, str(n) if n > 12 else "+1 +1 +1", 230 if n > 12 else 120, pop(T, {12: s.start + .3, 30: WF(10, 8, "Отыз"), 50: WF(10, 8, "Елу"), 70: WF(10, 8, "Жетпіс")}[n], .2))
go(LS(10, 8) - .3, flat(j10), push(1.0, 1.07), 'flash')
def stop_(c, x, y): c.rect(x - 9, y - 520, x + 9, y, (110, 116, 130), 6); c.rect(x - 150, y - 640, x + 150, y - 510, (50, 110, 200), 8, r=16); c.text(x, y - 575, "АЯЛДАМА", 50, WHITE, path=FB)
def j11(c, t, s): B(c, street_day()); stop_(c, 1550, 830); [mini(c, x, 850 + (k % 2) * 40, .5, k * 5 + 1, t, hop=6) for k, x in enumerate(range(130, 1500, 150))]; movecar(c, t, 1010, .5, 700)
go(WF(10, 8, "Аялдамада") - .1, flat(j11), push(1.0, 1.05), 'whip')
def j12(c, t, s): scroll(c, street_day(), t * 600); r = on(s, t, WF(10, 8, "үстінде")); y = 1000 + 6 * math.sin(t * 13); bus(c, 960, y, 1.15 if not r else 1.0); r and [mini(c, 560 + k * 160, y - 400, .42, k * 3 + 4, t, 'happy', 'up', hop=20) for k in range(6)]; tpl(c, 960, 130, "ҮСТІНДЕ ДЕ!", 100, P_(s, t, WF(10, 8, "үстінде")) if r else 0)
go(WF(10, 8, "Автобуста") - .1, flat(j12), push(1.0, 1.05), 'cut')
def busin(c, t, y=1010, s=.72, face=None, arms=None, xs=(120, 420, 720, 1500, 1790)):
    B(c, bg_bus_in()); [mini(c, x, y - 90, s * .8, k * 4 + 2, t, face, arms) for k, x in enumerate(range(60, 1920, 190))]
def j13(c, t, s): busin(c, t); driver(c, 1360, 1120, 1.0, t, face="think", arms="hips"); aibek(c, 760, 1120, .98, t, face="cool" if t > 1.0 else "surprised", look=(1, 0), arms="down")
go(LS(10, 9) - .3, flat(j13), push(1.0, 1.06, 1060, 520))
def j14(c, t, s): busin(c, t); driver(c, 1560, 1140, 1.0, t, face="surprised"); aibek(c, 900, 1150, 1.05, t, face="cool", arms="point" if False else "shrug"); tpl(c, 420, 230, "← ОЛ!", 120, P_(s, t, WF(10, 10, "бала")))
go(LS(10, 10) - .2, flat(j14), push(1.0, 1.06, 960, 520))
def j15(c, t, s):
    """everybody points at the one behind"""
    scroll(c, bg_bus_in(), 900 * ease(t / 6) + 60 * t); off = 900 * ease(t / 6) + 60 * t
    for k in range(18): x = 1750 - k * 230 + off; -200 < x < 2100 and lay_flip(c, x, 1060, .8, k, t, clamp((t - .15 - k * .32) / .2))
def lay_flip(c, x, y, s, k, t, u):
    def fn(q, X, Y): h = len(world.HEADS), len(world.BUBBLES), len(world.FRAME_CHARS); T = Q.STATE.get('T', 0); r = Q.STATE.get('role'); Q.STATE.update(T=0, role=None); ab(q, X, Y, .8, .3, 'aibek', face='cool' if u > .5 else 'smile', arms='point' if u > .5 else 'down', shadow=False); Q.STATE.update(T=T, role=r); del world.HEADS[h[0]:], world.BUBBLES[h[1]:], world.FRAME_CHARS[h[2]:]
    put(c, ('lf', u > .5), 640, 760, 320, 720, fn, x, y + math.sin(t * 13 + k) * 3, s / .8, flip=True)
go(LS(10, 11) - .3, flat(j15), push(1.0, 1.03), 'whip')
def j16(c, t, s): busin(c, t); a = on(s, t, WF(10, 11, "ең")); aibek(c, 560, 1120, 1.02, t, face="cool", arms="shrug" if not a else "point"); label(c, 560, 130, "№ 40", 80, bg=(50, 110, 200), sc=pop(t, .1, .2)); aibek(c, 1480, 1120, 1.02, t, face="surprised" if a else "cool", role='x'); label(c, 1480, 130, "№ 1", 80, bg=(226, 60, 66), sc=P_(s, t, WF(10, 11, "ең")))
go(WF(10, 11, "Қырқыншы") - .1, flat(j16), push(1.0, 1.06), 'cut')
def klass40(c, t, hands=0, hop=0):
    cl(c); tea(c, 1560, 880, .74, t, face="surprised" if hands else "think", arms="phone" if not hands else "up" if False else "down")
    for r in range(3):
        for k in range(9 - r): x = 130 + (k + .5 * (r % 2)) * (1660 / (8 - r)); y = 880 + r * 100; x < 1990 and (mini(c, x, y + 60, .42 + r * .06, k * 3 + r, t, 'happy' if hands else None, 'up' if hands else 'down', plain=True, hop=hop), desk(c, x, y + 30, 170))
def j17(c, t, s): klass40(c, t)
go(LS(10, 12) - .3, flat(j17), push(1.0, 1.05), 'whip')
def j18(c, t, s): klass40(c, t, 1, 26); [tpl(c, x, y, "МЕН!", 120, pop(t, .25 + k * .46, .15)) for k, (x, y) in enumerate(((330, 420), (760, 300), (1150, 460), (560, 600)))]
go(LS(10, 13) - .2, flat(j18), shake(push(1.0, 1.05), 7), 'cut')
def j19(c, t, s): cl(c, 1.6, 1400, 420, 4); tea(c, 960, 1300, 1.38, t, face="sad", arms="down"); on(s, t, LE(10, 14)) and label(c, 1470, 330, "ДЕМАЛЫСТА", 72, bg=(40, 140, 90), sc=P_(s, t, LE(10, 14)))
go(LS(10, 14) - .3, flat(j19), push(1.0, 1.12, 960, 460))
def j20(c, t, s): q = on(s, t, WF(10, 15, "тоқсан")); rayz(c, t * 14, (110, 14, 24), (136, 20, 30)); btn(c, 960, 500, 1.2, 99 if q else 98 - max(0, 3 - int(t * 2)), t=t, hot=.4 + .6 * clamp(t / 3), warm=1); q and tpl(c, 400, 330, "99!", 190, P_(s, t, WF(10, 15, "тоқсан")), (255, 110, 90))
go(LS(10, 15) - .3, flat(j20), shake(push(1.0, 1.12, 960, 500), 8), 'flash')
def j21(c, t, s): yd(c, m='eve') if False else B9(c, 'eve'); crowd100(c, t, 760, 1060, .36, .58, 4, gap=(960, 230), hop=14); ab(c, 960, 1060, .92, t, 'unsiz', face='sad', arms='phone')
go(WF(10, 15, "Сол") - .1, flat(j21), push(1.0, 1.4, 960, 560), 'fade')
def j22(c, t, s): rayz(c, t * 4, (30, 34, 90), (40, 46, 112)); ab(c, 960, 1310, 1.4, t, 'unsiz', face='scared', arms='up'); [c.line([(960 + a * 420, 300 + b * 160), (960 + a * 600, 300 + b * 240)], WHITE, 18) for a, b in ((-1, -.6), (1, -.6), (-1.1, .8), (1.1, .8))]; tpl(c, 960, 830, "100 = МӘҢГІ СЕЙСЕНБІ", 84, P_(s, t, WF(10, 16, "ешқашан")), (255, 110, 90))
go(LS(10, 16) - .2, flat(j22), shake(push(1.0, 1.12, 960, 440), 9), 'flash')
def j23(c, t, s): B9(c, 'eve'); crowd100(c, 0, 760, 1060, .36, .58, 4, face='surprised', gap=(960, 260)); vhs(c, 0, 0) ; c.img = tint(c.img, (190, 200, 230)); c.d = ImageDraw.Draw(c.img); btn(c, 960, 960, .34, None, warm=1, t=t); on(s, t, WF(10, 17, "Айбек")) and None
go(LS(10, 17) - .3, flat(j23), push(1.0, 1.1, 960, 620), 'cut')
def j24(c, t, s): B9(c, 'eve', 1.7, 1000, 500, 7); palm_(c, 960, 640, 1.0); btn(c, 960, 500, .85, 99, t=t, hot=.35, warm=1); tpl(c, 960, 130, "ТАҒЫ БІР БАССАҢ...", 96, P_(s, t, WF(10, 17, "Тағы")), (255, 110, 90))
go(WF(10, 17, "Айбек") - .1, flat(j24), push(1.0, 1.12, 960, 520))

# ================================================================ 11. THE WORST MOMENT
def dway(c, t, op=1.0, face="surprised", arms="down", crowd=True, cface='surprised', mum=True, aib=None, z=1):
    """the room from inside: the door stands open and mother is there"""
    B(c, hall_('eve', op > .5)); c.amb = amb('eve'); lights(c, [(960, 500, 560, (255, 226, 150), .5)]) if op > .5 else None
    mum and mama(c, 960, 800, .62, t, face=face, arms=arms)
    if 0 < op <= .5 or op > .5 and op < 1: k = op; x0 = 762; x1 = 762 + 396 * (1 - k); x1 - x0 > 4 and c.poly([(x0, 238), (x1, 238 - 26 * k), (x1, 836 + 40 * k), (x0, 836)], mul((150, 96, 60), c.amb), 9)
    if crowd:
        for d in (-1, 1):
            for r in range(4):
                for k in range(3): x = 960 + d * (330 + k * 210 + r * 34); mini(c, x, 830 + r * 84, .42 + r * .07, k * 4 + r * 3 + (d > 0), t, cface, 'down')
    if aib: aibek(c, 960, 1300, .95, t, face=aib, arms="down")
def k1(c, t, s): dway(c, t); op = clamp(t / .5); op < 1 and c.poly([(772, 242), (772 + 376 * (1 - op), 242 - 20 * op), (772 + 376 * (1 - op), 830 + 20 * op), (772, 830)], mul((150, 96, 60), c.amb), 9)
go(SC[11]['start'] - .15, flat(k1), push(1.0, 1.12, 960, 560), 'cut')
def k2(c, t, s): B(c, hall_('eve', True), 1.7, 960, 480, 5); lights(c, [(960, 420, 800, (255, 226, 150), .5)]); mama(c, 960, 1290, 1.35, t, face="surprised" if t < 1.2 else "sad", look=(math.sin(t * 3), 0)); tpl(c, 420, 300, "?", 200, P_(s, t, WF(11, 1, "менікісің")) , WHITE)
go(WF(11, 1, "Қайсың") - .1, flat(k2), push(1.0, 1.08, 960, 460))
def k3(c, t, s): kk = [LS(11, 2), WF(11, 2, "Қорқып"), WF(11, 2, "Ұялып")]; T = s.start + t; n = sum(T >= q - .05 for q in kk) or 1; f = ("sad", "scared", "sad")[n - 1]; B9(c, 'eve', 1.6, 1200, 420, 7); dark(c, .15 + .12 * n, (20, 14, 50)); ab(c, 960, 1300, 1.38, t, 'aibek', face=f, blush=1 if n == 3 else None); label(c, 420, 330 + 0, ("ШАРШАДЫ", "ҚОРҚТЫ", "ҰЯЛДЫ")[n - 1], 90, bg=((90, 110, 160), (110, 70, 150), (220, 80, 90))[n - 1], sc=pop(T, kk[n - 1], .2))
go(LS(11, 2) - .3, flat(k3), push(1.0, 1.12, 960, 470))
def k4(c, t, s): c.img.paste((24, 18, 50), (0, 0, *c.img.size)); j = 5 * clamp(t / 3); aibek(c, 700 + j * math.sin(t * 40), 1280, 1.3, t, face="sad", look=(1, 0)); mama(c, 1480, 1130, .8, t, face="sad"); lights(c, [(1480, 700, 500, (255, 214, 140), .4), (700, 500, 500, (200, 90, 100), .3)])
go(WF(11, 2, "Мұндайда") - .1, flat(k4), push(1.0, 1.1, 960, 520), 'fade')
def k5(c, t, s): rayz(c, t * 10, (130, 16, 30), (156, 24, 40)); aibek(c, 960, 1330, 1.48, t, face="scared" if t < .0 else "cry", arms="down"); [c.line([(960 + a * 440, 330 + b * 160), (960 + a * 640, 330 + b * 250)], WHITE, 20) for a, b in ((-1, -.7), (1, -.7), (-1.1, .7), (1.1, .7))]
go(LS(11, 3) - .1, flat(k5), shake(push(1.0, 1.16, 960, 440), 12), 'flash')
def k6(c, t, s): dway(c, 0, face="sad", cface='sad'); dark(c, .38, (10, 10, 40))
go(LE(11, 3) + .12, flat(k6), push(1.0, 1.05, 960, 540), 'cut')
def k6b(c, t, s): c.img.paste((26, 22, 52), (0, 0, *c.img.size)); [mini(c, 200 + k * 380, 1500, 1.15, (3, 2, 11, 6, 8)[k], 0, 'sad', 'down') for k in range(5)]; dark(c, .3)
go(LS(11, 4) - .2, flat(k6b), push(1.04, 1.1, 960, 520), 'fade')
def k7(c, t, s): B(c, hall_('eve', True), 1.7, 960, 480, 6); lights(c, [(960, 420, 800, (255, 226, 150), .4)]); q = at(s, WF(11, 5, "изеді")); n = 16 * math.sin(clamp((t - q + .3) / .9) * math.pi * 2) if t > q - .3 else 0; mama(c, 960, 1290 + n, 1.35, t, face="sad", look=(0, clamp(t / 2))); t > 1.2 and tears(c, 960, 395 + n, 1.1, t)
go(LS(11, 5) - .6, flat(k7), push(1.0, 1.1, 960, 440), 'fade')
def k8(c, t, s):
    u = ease((t - .2) / 2.0); B(c, hall_('eve', u < .97)); c.amb = amb('eve'); u < .97 and (lights(c, [(960, 500, 560 * (1 - u) + 80, (255, 226, 150), .5)]), mama(c, 960, 800, .62, t, face="sad", look=(0, 1)), c.poly([(772, 242), (772 + 376 * u, 242 - 22 * (1 - u)), (772 + 376 * u, 830 + 24 * (1 - u)), (772, 830)], mul((150, 96, 60), c.amb), 9)); dark(c, .32 * u, (10, 10, 40)); u >= .97 and lights(c, [(960, 836, 230, (255, 214, 130), .5)]); aibek(c, 560, 1160, .95, t, face="sad", look=(1, 0))
go(WF(11, 5, "Сосын") - .1, flat(k8), push(1.0, 1.08, 960, 540))
def k9(c, t, s): c.img.paste((18, 14, 36), (0, 0, *c.img.size)); lights(c, [(960, 300, 700, (120, 130, 220), .25)]); aibek(c, 960, 1330, 1.42, t, face="cry", look=(0, .5)); tears(c, 960, 350, 1.2, t)
go(LS(11, 6) - .5, flat(k9), push(1.0, 1.1, 960, 440), 'fade')
def k10(c, t, s): c.img.paste((22, 14, 34), (0, 0, *c.img.size)); palm_(c, 960, 640, 1.05); btn(c, 960, 500, .9, 99, t=t, hot=.25, warm=1); 
go(WF(11, 6, "алақанында") - .15, flat(k10), push(1.0, 1.12, 960, 520))
def k11(c, t, s): rayz(c, t * 3, (60, 14, 26), (76, 20, 34)); btn(c, 960, 540, .9, 99, t=t, warm=1); tpl(c, 960, 170, "СЕН БОЛСАҢ...", 110, P_(s, t, LS(11, 6)) if on(s, t, WF(11, 6, "Сен")) else 0, WHITE); label(c, 380, 540, "БАСАМЫН", 80, bg=(226, 60, 66), sc=P_(s, t, WF(11, 6, "басар"))); label(c, 1540, 540, "БАСПАЙМЫН", 80, bg=(40, 140, 90), sc=P_(s, t, WF(11, 6, "ма")))
go(WF(11, 6, "Сен") - .1, flat(k11), push(1.0, 1.06), 'zoom')
