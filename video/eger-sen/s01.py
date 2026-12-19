"""Scenes 0 (hook) and 1 (turbo morning)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import engine as E
from engine import Shot, push, still, shake
from world import *   # noqa

def L(sc, i):
    for l in E.LINES:
        if l['scene'] == sc and l['idx'] == i:
            return l['start'], l['end']
SH = []


# ============================== 0. HOOK =====================================
def s0_hook(c, t, s):
    use(c, bg_bedroom())
    bed(c, 180, 720, 900)
    clouds(c, t, 300, 2, x0=160, x1=520, speed=20)
    aibek(c, 960, 960, 0.95, t, face="happy", arms="up")
    k = pop(t, 0.75, 0.35)
    if k:
        big_text(c, 1480, 330, "IQ 300", 150, k, fill=(255, 214, 40))
        for a in range(8):
            ang = a / 8 * 2 * math.pi + t
            c.ell(1480 + math.cos(ang) * 300 * k, 330 + math.sin(ang) * 130 * k, 10, 10, (255, 240, 120))
SH.append(Shot(0.0, 2.82, s0_hook, cam=push(1.0, 1.1, 960, 520, 960, 480)))

def s0_wake(c, t, s):
    use(c, bg_bed_top())
    T = s.start + t
    face = "sleep" if T < 5.4 else "surprised"
    aibek(c, 960, 727, 0.75, t, face=face, arms="down")
    blanket(c, 420)
    alarm_clock(c, 1530, 230, 0.9, t, ring=3.4 < T < 5.6)
    if T >= 5.5:
        eye_glow(c, 960, 727, 0.75, t)
    ov = Image.new('RGB', c.img.size, (30, 40, 90))
    c.img = Image.blend(c.img, ov, 0.35 * (1 - seg(T, 5.6, 6.6))); c.d = ImageDraw.Draw(c.img)
SH.append(Shot(2.82, 7.06, s0_wake, cam=push(1.0, 1.7, 960, 420, 960, 230), trans='flash', tdur=0.35))

def s0_iq(c, t, s):
    rays(c, t, (20, 40, 110), (30, 60, 140))
    aibek(c, 640, 1420, 1.35, t, face="cool")
    eye_glow(c, 640, 1420, 1.35, t)
    T = s.start + t
    big_text(c, 1360, 300, "IQ", 120, pop(T, 7.4, 0.3), fill=WHITE)
    big_text(c, 1360, 560, "300", 300, pop(T, 8.75, 0.35))
SH.append(Shot(7.06, 9.72, s0_iq, cam=push(1.12, 1.0), trans='zoom'))

def s0_compare(c, t, s):
    rays(c, t, (90, 50, 140), (105, 62, 160))
    T = s.start + t
    k1 = seg(T, 10.7, 11.6); k2 = seg(T, 14.1, 15.3)
    prof(c, 330, 900, 0.62, t, face="smile", variant=1)
    label(c, 330, 300, "Эйнштейн", 36)
    bar(c, 560, 860, 200, 560, 160 / 300, (120, 170, 240), "", "~160", k1)
    bar(c, 1160, 860, 200, 560, 1.0, (255, 120, 60), "", "300", k2)
    aibek(c, 1580, 900, 0.62, t, face="cool" if T < 15.0 else "happy", arms="down" if T < 15.0 else "up")
    label(c, 1580, 300, "СЕН", 36, bg=(200, 50, 50))
    big_text(c, 960, 140, "× 2", 130, pop(T, 15.0, 0.3), fill=(255, 90, 90))
SH.append(Shot(9.72, 16.18, s0_compare, cam=push(1.0, 1.05), trans='whip'))

def s0_exam(c, t, s):
    use(c, bg_classroom())
    T = s.start + t
    for k, ln in enumerate(["∫ x² dx", "a² + b² = c²", "sin 30° = ½"]):
        c.text(960, 220 + k * 100, ln, 60, fill=(235, 235, 220))
    c.rect(560, 560, 1360, 1080, (250, 250, 245), 7, r=8)
    c.text(960, 620, "ҰБТ — ЖАУАП ПАРАҒЫ", 40, fill=OUT, path=FB)
    for i in range(10):
        for j in range(4):
            x, y = 660 + j * 180, 690 + i * 36
            c.ell(x, y, 13, 13, WHITE, 3)
            if (i + j) % 4 == 0 or (i * 3 + j) % 5 == 0:
                c.ell(x, y, 9, 9, OUT)
    k = pop(T, 17.9, 0.3)
    if k:
        c.rect(960 - 260 * k, 840 - 90 * k, 960 + 260 * k, 840 + 90 * k, (255, 240, 240), 8 * k, r=20, outline=RED)
        c.text(960, 840, "140 / 140", 100 * k, fill=RED, path=FB)
SH.append(Shot(16.18, 19.5, s0_exam, cam=push(1.0, 1.18, 960, 620, 960, 760), trans='flash'))

def s0_board(c, t, s):
    use(c, bg_hall_lecture())
    T = s.start + t
    for k, ln in enumerate(["Риман: Re(s) = ½", "∑ 1/n^s", "ДӘЛЕЛДЕНДІ!"]):
        if T > 19.7 + k * 0.6:
            c.text(700 + k * 120, 200 + k * 120, ln, 70, fill=(240, 240, 220))
    label(c, 1450, 150, "160 жыл шешілмеген", 34, bg=(200, 50, 50))
    aibek(c, 1250, 960, 0.62, t, face="cool", arms="point")
    for k, x in enumerate([260, 560, 1640]):
        prof(c, x, 1080 + (k % 2) * 20, 0.58, t + k, face="surprised", variant=k)
SH.append(Shot(19.5, 22.5, s0_board, cam=push(1.0, 1.08), trans='whip'))

def s0_tv(c, t, s):
    use(c, bg_living())
    def inner(x, y, w, h):
        vgrad(c, y - h / 2, y + h / 2, (40, 90, 160), (80, 140, 210), x - w / 2, x + w / 2, 10)
        aibek(c, x, y + h / 2 + 140, 0.55, t, face="cool")
        c.rect(x - w / 2, y + h / 2 - 80, x + w / 2, y + h / 2, RED)
        c.text(x, y + h / 2 - 40, "ЖАҢАЛЫҚ: IQ 300 БАЛА!", 40, fill=WHITE, path=FB)
    tv(c, 1050, 420, 900, 520, inner)
    camera_flash(c, t, 2)
SH.append(Shot(22.5, 24.62, s0_tv, cam=push(1.0, 1.1, 1050, 460), trans='cut'))

def s0_van(c, t, s):
    use(c, bg_night_street())
    x = lerp(-400, 900, ease(t / 1.6))
    van(c, x, 900, 1.0, True, t=t)
SH.append(Shot(24.62, 26.82, s0_van, cam=still(1.0), trans='dip', tdur=0.3))

def s0_space(c, t, s):
    use(c, bg_space())
    earth(c, 1520, 820, 330)
    k = t / 3.7
    asteroid(c, lerp(260, 900, k), lerp(140, 470, k), 95, t)
SH.append(Shot(26.82, 30.52, s0_space, cam=shake(push(1.0, 1.12, 1100, 560), 5), trans='flash'))

def s0_fate(c, t, s):
    rays(c, t, (90, 10, 20), (120, 20, 30))
    T = s.start + t
    aibek(c, 960, 1460, 1.45, t, face="think")
    big_text(c, 960, 140, "8 000 000 000 адам", 80, pop(T, 31.4, 0.3), fill=WHITE)
    big_text(c, 960, 260, "= 2 сөз", 80, pop(T, 33.0, 0.3))
SH.append(Shot(30.52, 34.62, s0_fate, cam=push(1.0, 1.08, 960, 560, 960, 500), trans='zoom'))

def s0_title(c, t, s):
    rays(c, t, (20, 40, 110), (30, 60, 140))
    k = pop(s.start + t, 34.62, 0.35)
    big_text(c, 960, 420, "ЕГЕР СЕН ӨТЕ", 120, k, fill=WHITE)
    big_text(c, 960, 570, "АҚЫЛДЫ БОЛСАҢ ШЕ?", 120, k)
    for a in range(12):
        ang = a / 12 * 2 * math.pi + t
        c.ell(960 + math.cos(ang) * 760 * k, 500 + math.sin(ang) * 300 * k, 12, 12, (255, 240, 120))
SH.append(Shot(34.62, 36.2, s0_title, cam=push(1.0, 1.06), trans='flash', subs=False))


# ============================== 1. TURBO MORNING ============================
a, b = L(1, 1)
def s1_bed(c, t, s):
    use(c, bg_bed_top())
    aibek(c, 960, 727, 0.75, t, face="think", look=(0, -1))
    blanket(c, 420)
    alarm_clock(c, 1530, 230, 0.9, t, ring=False)
SH.append(Shot(36.2, 39.6, s1_bed, cam=push(1.25, 1.45, 960, 300, 960, 260), trans='fade', tdur=0.5))

def s1_ceiling(c, t, s):
    use(c, bg_ceiling())
    T = s.start + t
    rng = random.Random(1)
    for k in range(14):
        x = rng.uniform(100, 1800); y = (rng.uniform(0, 1080) - t * 25 * rng.uniform(0.5, 1.5)) % 1080
        c.text(x, y, rng.choice(["π", "√", "∑", "°", "x²", "∆", "≈"]), rng.uniform(40, 70), fill=(120, 170, 230))
    for (tt, x, y, txt) in [(40.3, 560, 330, "1987 ж. салынған"), (42.5, 1380, 420, "қисаю: 2,3°"),
                            (44.4, 900, 800, "жөндеу ≈ 450 000 ₸")]:
        label(c, x, y, txt, 44, bg=(40, 80, 150), sc=pop(T, tt, 0.3))
    if T > 42.5:
        c.d.arc([v * SS for v in (1250, 470, 1350, 570)], 180, 230, fill=RED, width=int(6 * SS))
SH.append(Shot(39.6, 46.37, s1_ceiling, cam=push(1.05, 1.0, 900, 560, 1000, 520), trans='zoom'))

def s1_hall(c, t, s):
    use(c, bg_hall())
    x = lerp(350, 820, t / 2.6)
    mama(c, x, 980 - abs(math.sin(t * 8)) * 10, 0.85, t, face="smile", arms="hips")
    c.bubble(x + 260, 230, "Айбек! Тұр!", 46, tail=(-1, 1))
SH.append(Shot(46.37, 48.91, s1_hall, cam=push(1.0, 1.06), trans='whip'))

def s1_whisper(c, t, s):
    use(c, bg_bed_top())
    aibek(c, 960, 727, 0.75, t, face="cool", look=(1, 0))
    blanket(c, 420)
    T = s.start + t
    for k in range(4):
        if T > 49.6 + k * 0.7:
            x = 1720 - k * 0.0; y = 980 - k * 220
            c.ell(x, y, 22, 34, (90, 70, 60)); c.ell(x - 10, y - 46, 9, 9, (90, 70, 60))
    label(c, 1500, 980, "қадам: 1,2 м/с", 32, sc=pop(T, 50.4, 0.3))
SH.append(Shot(48.91, 53.0, s1_whisper, cam=push(1.3, 1.5, 960, 330, 1000, 300), trans='fade'))

COUNT = [(53.1, "7"), (54.4, "6"), (55.2, "5"), (56.0, "4"), (56.2, "3"), (56.35, "2"), (56.48, "1")]
def s1_split(c, t, s):
    T = s.start + t
    L_ = Canvas((0, 0, 0), size=(960, 1080))
    L_.img = bg_bedroom().crop((int(300 * SS), 0, int(1260 * SS), int(1080 * SS))).copy(); L_.d = ImageDraw.Draw(L_.img)
    k = seg(T, 53.2, 56.3)
    bed(L_, 40, 560, 900)
    L_.rect(70, 650, 530, 720, (60, 120, 190), 6, r=10)   # neatly folded blanket
    aibek(L_, lerp(300, 720, k), 960, 0.7, t, face="cool", arms="hips" if k > 0.5 else "down")
    speedlines(L_, t, (255, 255, 255), 16, 480, 540)
    R_ = Canvas((0, 0, 0), size=(960, 1080))
    R_.img = bg_hall().crop((int(960 * SS), 0, int(1920 * SS), int(1080 * SS))).copy(); R_.d = ImageDraw.Draw(R_.img)
    mama(R_, lerp(80, 520, seg(T, 53.0, 56.6)), 980 - abs(math.sin(t * 8)) * 10, 0.8, t)
    c.img.paste(L_.img, (0, 0)); c.img.paste(R_.img, (int(960 * SS), 0)); c.d = ImageDraw.Draw(c.img)
    c.rect(952, 0, 968, 1080, WHITE)
    cur = None
    for tt, n in COUNT:
        if T >= tt: cur = (tt, n)
    if cur:
        big_text(c, 960, 480, cur[1], 260, pop(T, cur[0], 0.18), fill=(255, 214, 40))
SH.append(Shot(53.0, 56.59, s1_split, cam=still(), trans='whip'))

def s1_door(c, t, s):
    use(c, bg_bedroom())
    c.rect(1540, 300, 1800, 770, (60, 45, 40), 6)
    c.poly([(1800, 300), (1880, 250), (1880, 820), (1800, 770)], (175, 120, 75), 6)
    bed(c, 180, 720, 900)
    c.rect(210, 650, 690, 720, (60, 120, 190), 6, r=10)
    T = s.start + t
    mama(c, 1670, 960, 0.8, t, face="surprised")
    if T > 57.0:
        c.bubble(1670, 210, "?!", 60)
    aibek(c, 980, 960, 0.85, t, face="cool", arms="hips")
SH.append(Shot(56.59, 59.53, s1_door, cam=push(1.0, 1.04, 1200, 540), trans='flash', tdur=0.25))

def s1_reply(c, t, s):
    s1_door(c, t + 3, s)
SH.append(Shot(59.53, 62.56, s1_reply, cam=push(1.55, 1.7, 980, 380, 980, 360)))

def kitchen_base(c, t, gface="smile", aface="smile", pour=False):
    use(c, bg_kitchen())
    aibek(c, 640, 1000, 0.78, t, face=aface, pose="sit")
    aje(c, 1300, 1000, 0.78, t, face=gface, pose="sit", arms="phone" if pour else "down")
    table(c, 380, 1560, 800)
    if pour:
        teapot(c, 1180, 640, 1.0)
        c.line([(1262, 606), (1250, 700), (1246, 770)], (150, 90, 50), 8)
    else:
        teapot(c, 1180, 740, 0.9)
    cup(c, 1240, 790, 1.0, 1.0, t); cup(c, 760, 790, 1.0, 1.0, t)
    baursak_pile(c, 960, 790, 14, 20)

def s1_aje(c, t, s):
    kitchen_base(c, t, pour=True)
SH.append(Shot(62.56, 67.87, s1_aje, cam=push(1.0, 1.35, 960, 540, 1250, 460), trans='whip'))

def s1_jaksy(c, t, s):
    kitchen_base(c, t + 5)
SH.append(Shot(67.87, 68.86, s1_jaksy, cam=still(1.7, 640, 420)))

def s1_baursak(c, t, s):
    use(c, bg_kitchen())
    T = s.start + t
    mama(c, 1450, 1030, 0.9, t, face="surprised" if T > 71.2 else "smile")
    table(c, 200, 1720, 820, legs=False)
    n = 14 if T < 71.4 else max(0, int(14 - (T - 71.4) * 9))
    baursak_pile(c, 780, 810, n, 34)
    label(c, 460, 220, "Әдетте: 2 бауырсақ", 44)
    label(c, 460, 340, "Бүгін: 14!", 60, bg=(200, 50, 50), sc=pop(T, 70.9, 0.3))
    aibek(c, 330, 1000, 0.75, t, face="happy", pose="sit")
    table(c, 200, 1720, 820, legs=False)
    baursak_pile(c, 780, 810, n, 34)
SH.append(Shot(68.86, 72.76, s1_baursak, cam=push(1.0, 1.08), trans='whip'))

def s1_energy(c, t, s):
    rays(c, t, (240, 120, 140), (250, 140, 160))
    T = s.start + t
    brain(c, 960, 380, 150)
    k1 = seg(T, 75.5, 76.5); k2 = seg(T, 77.6, 78.8)
    bar(c, 520, 920, 200, 300, 0.1, (120, 170, 240), "салмағы", "2%", k1)
    bar(c, 1200, 920, 200, 300, 1.0, (255, 200, 40), "энергиясы", "20%", k2)
SH.append(Shot(72.76, 80.5, s1_energy, cam=push(1.0, 1.05), trans='zoom'))

def s1_turbo(c, t, s):
    rays(c, t * 4, (180, 30, 30), (210, 50, 40))
    T = s.start + t
    cx, cy, R = 960, 760, 420
    c.d.arc([v * SS for v in (cx - R, cy - R, cx + R, cy + R)], 180, 360, fill=WHITE, width=int(60 * SS))
    c.d.arc([v * SS for v in (cx - R, cy - R, cx + R, cy + R)], 300, 360, fill=(255, 214, 40), width=int(60 * SS))
    ang = math.pi + math.pi * (0.15 + 0.83 * ease(t / 1.5)) + 0.03 * math.sin(t * 50)
    c.line([(cx, cy), (cx + math.cos(ang) * (R - 60), cy + math.sin(ang) * (R - 60))], OUT, 22)
    c.ell(cx, cy, 40, 40, OUT)
    big_text(c, cx, cy + 150, "ТУРБО", 140, pop(T, 81.6, 0.3), fill=(255, 214, 40))
    brain(c, cx, cy - 170, 90)
    for sx in (-1, 1):
        flame(c, cx + sx * 140, cy - 160, 0.6, t, up=False)
SH.append(Shot(80.5, 86.06, s1_turbo, cam=shake(push(1.0, 1.06, 960, 600), 3), trans='flash'))

def s1_myth(c, t, s):
    rays(c, t, (60, 60, 80), (75, 75, 100))
    T = s.start + t
    brain(c, 960, 520, 230, (200, 200, 210))
    c.d.chord([v * SS for v in (960 - 287, 520 - 230, 960 + 287, 520 + 230)], 160, 200, fill=(245, 150, 170))
    big_text(c, 960, 160, "10%", 150, pop(T, 86.5, 0.3), fill=WHITE)
    k = pop(T, 89.7, 0.25)
    if k:
        c.line([(560, 220), (1360, 860)], RED, 40 * k); c.line([(1360, 220), (560, 860)], RED, 40 * k)
        big_text(c, 960, 900, "МИФ", 170, k, fill=RED)
SH.append(Shot(86.06, 91.2, s1_myth, cam=push(1.0, 1.08), trans='whip'))

def s1_rocket(c, t, s):
    use(c, bg_space(2))
    T = s.start + t
    y = 560 - (0 if T < 94.7 else (T - 94.7) ** 2 * 120)
    if T < 94.7:
        rays(c, t, (240, 120, 140), (250, 140, 160))
        big_text(c, 960, 150, "100%", 150, pop(T, 91.5, 0.3), fill=WHITE)
    else:
        speedlines(c, t, (255, 255, 255), 50)
    if T > 94.3:
        flame(c, 960, y + 170, 1.6, t, up=True)
        c.poly([(860, y + 60), (800, y + 200), (900, y + 150)], RED, 6)
        c.poly([(1060, y + 60), (1120, y + 200), (1020, y + 150)], RED, 6)
    brain(c, 960, y, 180)
    if T > 94.3:
        c.poly([(900, y - 150), (960, y - 280), (1020, y - 150)], (240, 240, 250), 6)
SH.append(Shot(91.2, 97.42, s1_rocket, cam=push(1.0, 1.05), trans='flash'))

def s1_read(c, t, s):
    use(c, bg_living())
    T = s.start + t
    c.rect(1380, 260, 1820, 760, (150, 100, 60), 6)
    done = int(clamp((T - 99.5) / 5.2) * 12)
    for k in range(12):
        if k >= done:
            c.rect(1400 + k * 34, 500, 1430 + k * 34, 740, [(160, 40, 50), (40, 80, 150)][k % 2], 3)
            c.text(1415 + k * 34, 700, str(k + 1), 18, fill=(250, 230, 160), path=FB)
    for k in range(done):
        book(c, 820 + (k % 2) * 6, 900 - k * 24, 220, 40, [(160, 40, 50), (40, 80, 150)][k % 2])
    aibek(c, 560, 1000, 0.8, t, face="cool", pose="sit", arms="phone")
    book(c, 560, 560, 90, 110, open_=True)
    rng = random.Random(2)
    for k in range(10):
        ph = (t * 1.5 + k / 10) % 1
        page(c, 560 + ph * rng.uniform(300, 700), 560 - ph * rng.uniform(100, 400), ph * 8 + k, 0.8)
    cup(c, 1080, 880, 1.3, max(0, 1 - t / 7), t)
    c.rect(960, 900, 1250, 920, (150, 100, 60), 4)
    label(c, 960, 140, "Қарапайым адам: 200–250 сөз/мин", 38, sc=pop(T, 97.8, 0.3))
    label(c, 960, 240, "Сен: 25 000 сөз/мин", 52, bg=(200, 50, 50), sc=pop(T, 101.6, 0.3))
    label(c, 1600, 200, f"{done} / 12 том", 40, bg=(40, 120, 80), sc=1.0 if T > 99.5 else 0)
SH.append(Shot(97.42, 105.9, s1_read, cam=push(1.0, 1.06), trans='whip'))

def s1_847(c, t, s):
    use(c, bg_living())
    T = s.start + t
    aibek(c, 700, 1000, 0.85, t, face="cool", arms="phone")
    mama(c, 1300, 1000, 0.85, t, face="smile" if T < 108.0 else "think", arms="down")
    book(c, 700, 600, 150, 190, open_=True)
    c.text(630, 540, "847-бет", 26, fill=OUT, path=FB)
    if T > 107.0:
        c.d.ellipse([v * SS for v in (740, 560, 850, 640)], outline=RED, width=int(7 * SS))
        c.text(795, 600, "қате", 22, fill=RED, path=FB)
SH.append(Shot(105.9, 111.66, s1_847, cam=push(1.0, 1.12, 960, 540, 900, 500), trans='zoom'))

SHOTS = SH
