"""Shot list for «Егер 24 сағат бойы бәрі саған бағынса ше?» (16:9)."""
import math, random
from world import *

E = ease
def sg(t, a, b): return seg(t, a, b)
def wob(t, f=1.0, a=1.0): return math.sin(t * f) * a

# ---------------------------------------------------------------- locations (static backgrounds)
def L_night_street(c, crowd=True, seed=11):
    sky(c, 'night')
    skyline(c, 600, (30, 35, 70), win=(255, 220, 120))
    building(c, 60, 820, 420, 640, (90, 85, 120), 1, lit=True)
    building(c, 520, 820, 520, 560, (120, 95, 110), 2, lit=True)   # Aibek's house
    building(c, 1100, 820, 380, 680, (85, 100, 130), 3, lit=True)
    building(c, 1520, 820, 400, 600, (110, 90, 100), 4, lit=True)
    c.rect(560, 160, 1720, 820, None)
    sidewalk(c, 820, 880); road(c, 880, 1080, dash=True)
    lamp(c, 480, 880, on=True); lamp(c, 1480, 880, on=True)
    # clock tower
    c.rect(1800, 180, 1900, 820, (130, 120, 140), 5)
    c.ell(1850, 260, 42, 42, (250, 245, 220), 5)
    c.line([(1850, 260), (1850, 228)], OUT, 4); c.line([(1850, 260), (1846, 232)], OUT, 4)
    c.rect(0, 0, W, H, None)
    if crowd:
        rnd = random.Random(seed)
        for row, (y, s) in enumerate([(870, 0.34), (930, 0.4), (1000, 0.48), (1080, 0.56)]):
            n = 11 - row
            for k in range(n):
                x = 80 + k * (1760 / max(1, n - 1)) + rnd.uniform(-30, 30)
                if row >= 2 and 760 < x < 1160:
                    continue
                pedestrian(c, x, y + rnd.uniform(-8, 8), s, 0, rnd.randint(0, 999), face='cool')
                obey_fx(c, x, y, s, 0)

def L_kitchen(c, view='night', note=False):
    wall(c, (250, 225, 180), (190, 140, 100))
    window(c, 200, 170, 380, 300, view)
    kitchen_set(c); fridge(c, 930, 880, note); table(c, 650, 880)
    wall_clock(c, 820, 140, 21 if view == 'night' else (7 if view == 'morning' else 17), 0)

def L_bedroom(c, view='night'):
    wall(c, (180, 210, 235), (170, 120, 85))
    window(c, 1250, 170, 400, 320, view, curtain=(80, 120, 200))
    bed(c, 120, 900, 620); desk(c, 1450, 900)
    poster(c, 820, 150, 180, 240, (230, 120, 60), "ФУТБОЛ")
    poster(c, 1050, 200, 150, 190, (90, 160, 120))

def L_street(c, kind='day', stop=False, seed=1):
    sky(c, kind)
    if kind != 'gray':
        sun(c, 1650, 160, 60)
    mountains(c, 560, (140, 170, 205) if kind != 'gray' else (130, 140, 155))
    skyline(c, 640, (150, 175, 205) if kind != 'gray' else (140, 150, 165))
    building(c, 30, 780, 360, 520, (235, 200, 160), seed, sign="НАН")
    shop(c, 420, 780, 380, 330, (250, 235, 210), "ДӘРІХАНА", (60, 170, 100), (40, 140, 90))
    building(c, 840, 780, 420, 600, (200, 215, 235), seed + 1)
    tree(c, 1320, 790, 1.0, 0, seed=seed)
    building(c, 1420, 780, 440, 480, (240, 190, 170), seed + 2, sign="ДӘМХАНА")
    sidewalk(c, 780, 860); road(c, 878, 1080)
    lamp(c, 1290, 860)
    if stop:
        c.rect(300, 600, 312, 860, (80, 90, 100), 3)
        c.rect(250, 560, 362, 620, (40, 120, 200), 4, r=8)
        c.text(306, 590, "АЯЛДАМА", 20, path=FB)
        c.rect(380, 680, 700, 700, (60, 70, 80), 3)
        c.rect(390, 700, 400, 860, (60, 70, 80)); c.rect(680, 700, 690, 860, (60, 70, 80))
        c.rect(400, 700, 680, 860, (200, 230, 245))
        bench(c, 540, 860)

def L_road_side(c, kind='day', seed=3):
    """long side street for moving bus montage (background only)."""
    sky(c, kind); sun(c, 300, 150, 55)
    clouds(c, 0, 150, 4, seed=seed)
    skyline(c, 700, (160, 185, 210))
    for k, x in enumerate(range(-50, W, 330)):
        building(c, x, 800, 300, 420 + (k % 3) * 70, [(235, 200, 160), (200, 215, 235), (240, 190, 170), (210, 230, 200)][k % 4], seed + k, balconies=k % 2 == 0)
    sidewalk(c, 800, 870); road(c, 870, 1080)

def L_bus_inside(c):
    c.rect(0, 0, W, H, (235, 225, 200))
    for k in range(4):
        x = 80 + k * 470
        c.rect(x, 140, x + 380, 470, (40, 50, 60), 6, r=20)
    c.rect(0, 0, W, 90, (200, 190, 170))
    for x in range(120, W, 260):
        c.line([(x, 0), (x, 120)], (120, 120, 130), 6)
        c.ell(x, 140, 22, 30, None, 6, outline=(120, 120, 130))
    c.rect(0, 820, W, H, (110, 110, 120))
    for k in range(5):
        x = 60 + k * 400
        c.rect(x, 640, x + 260, 760, (60, 120, 170), 5, r=14)
        c.rect(x, 500, x + 60, 760, (60, 120, 170), 5, r=14)
    c.rect(0, 880, W, 900, (240, 200, 60))

def L_shop_in(c, empty=False):
    wall(c, (240, 235, 215), (200, 190, 170), pattern=False)
    shelves(c, 60, 880, 600, 620, empty, 1)
    shelves(c, 700, 880, 520, 620, empty, 2)
    counter_desk(c, 1360, 880, 460)
    c.rect(1420, 180, 1800, 420, (250, 250, 245), 5)
    c.text(1610, 230, "САУЛЕ ДҮКЕНІ", 34, fill=(40, 90, 160), path=FB)
    # old photo
    c.rect(1500, 270, 1720, 400, (230, 210, 170), 4)
    c.rect(1515, 285, 1705, 385, (200, 180, 150))
    c.text(1610, 370, "1998", 22, fill=(120, 90, 60), path=FB)

def L_shop_out(c):
    sky(c, 'day'); sun(c, 1700, 130, 50); clouds(c, 0, 140, 4, seed=4)
    mountains(c, 560); skyline(c, 640)
    building(c, 40, 800, 400, 560, (200, 215, 235), 4)
    shop(c, 520, 800, 760, 420, (250, 235, 210), "САУЛЕ ДҮКЕНІ", (230, 70, 60), (40, 90, 160))
    c.rect(560, 470, 760, 500, (255, 255, 255), 3, r=6)
    c.text(660, 485, "1998 жылдан бері", 18, fill=(40, 40, 40), path=FB)
    building(c, 1340, 800, 420, 500, (240, 190, 170), 5)
    sidewalk(c, 800, 880); road(c, 880, 1080)

def L_school_out(c):
    sky(c, 'day'); sun(c, 250, 140, 55); clouds(c, 0, 130, 4, seed=6)
    mountains(c, 560); skyline(c, 620)
    c.rect(300, 340, 1620, 800, (240, 215, 170), 5)
    c.rect(280, 320, 1640, 350, (180, 80, 60), 5)
    ornament_band(c, 305, 1615, 372)
    c.rect(760, 240, 1160, 330, (180, 80, 60), 5, r=6)
    c.text(960, 285, "№ 24 МЕКТЕП", 42, path=FB)
    for r in range(2):
        for k in range(8):
            x = 360 + k * 160
            if 860 < x < 1060 and r == 1: continue
            c.rect(x, 420 + r * 170, x + 90, 520 + r * 170, (150, 205, 235), 4)
    c.rect(880, 620, 1040, 800, (120, 80, 60), 5, r=8)
    flag(c, 1760, 800, 0, 1.0)
    tree(c, 200, 810, 1.1, 0, seed=2)
    c.rect(0, 800, W, H, (110, 180, 90))
    c.rect(700, 800, 1220, H, (205, 198, 186))

def L_classroom(c, board="БАҚЫЛАУ ЖҰМЫСЫ"):
    wall(c, (215, 235, 215), (190, 150, 110), pattern=False)
    blackboard(c, 460, 120, 1000, 380, board, 70)
    window(c, 60, 160, 300, 380, 'day', curtain=None)
    window(c, 1580, 160, 300, 380, 'day', curtain=None)
    c.rect(1500, 560, 1580, 600, (250, 250, 250), 3)

def classroom_kids(c, t, cheer=0.0, seed=3):
    rnd = random.Random(seed)
    for row, (y, s) in enumerate([(930, 0.42), (1080, 0.52)]):
        for k in range(5):
            x = 230 + k * 370 + row * 60
            if row == 1 and 700 < x < 1100: continue
            jump = abs(math.sin(t * 9 + k + row)) * 40 * cheer
            pedestrian(c, x, y - jump, s, t, rnd.randint(0, 999), face='happy' if cheer > 0.3 else 'smile',
                       arms='up' if cheer > 0.3 else 'down')
            school_desk(c, x, y + 30, s * 1.4)

def L_schoolyard(c):
    sky(c, 'day'); sun(c, 1700, 120, 50); clouds(c, 0, 130, 4, seed=8)
    mountains(c, 520); skyline(c, 600)
    c.rect(200, 400, 1700, 700, (240, 215, 170), 5)
    c.rect(180, 380, 1720, 410, (180, 80, 60), 5)
    for k in range(9):
        c.rect(260 + k * 160, 450, 340 + k * 160, 540, (150, 205, 235), 4)
    c.rect(0, 700, W, H, (100, 175, 85))
    c.line([(0, 760), (W, 760)], (240, 240, 240), 6)
    c.ell(960, 900, 160, 50, None, 6, outline=(240, 240, 240))
    for x in (120, 1800):
        c.rect(x - 8, 700, x + 8, 900, (240, 240, 240), 3)
        c.rect(x - 8, 700, x + (100 if x < 960 else -100), 716, (240, 240, 240), 3)

def L_corner(c):
    sky(c, 'day'); clouds(c, 0, 150, 3, seed=9)
    c.rect(0, 380, W, 760, (240, 215, 170), 5)
    for k in range(8):
        c.rect(120 + k * 230, 450, 230 + k * 230, 580, (150, 205, 235), 4)
    c.rect(0, 760, W, H, (100, 175, 85))
    tree(c, 1450, 820, 1.4, 0, seed=5)
    bench(c, 1150, 860, 1.6)

def L_erlan_room(c):
    wall(c, (200, 190, 235), (150, 110, 80))
    poster(c, 120, 120, 200, 270, (220, 80, 80), "GAME")
    poster(c, 1650, 140, 180, 250, (60, 160, 200), "⚽")
    c.rect(560, 580, 1360, 640, (120, 85, 60), 5)
    c.rect(600, 640, 640, 880, (100, 70, 50)); c.rect(1280, 640, 1320, 880, (100, 70, 50))
    c.rect(1100, 520, 1260, 580, (40, 40, 50), 4, r=10)
    c.rect(220, 700, 520, 880, (220, 120, 80), 5, r=30)
    c.rect(1500, 700, 1800, 880, (220, 120, 80), 5, r=30)

def L_square(c, frozen=False):
    sky(c, 'day'); sun(c, 1650, 120, 55)
    mountains(c, 520, (140, 170, 205)); skyline(c, 600)
    building(c, 40, 700, 380, 420, (240, 220, 190), 7, sign="ӘКІМДІК", sign_col=(40, 90, 160))
    building(c, 1500, 700, 380, 460, (200, 215, 235), 8)
    c.rect(0, 700, W, H, (215, 205, 190))
    for x in range(0, W, 120):
        c.line([(x, 700), (x - 200, H)], (195, 185, 170), 3)
    for y in range(740, H, 60):
        c.line([(0, y), (W, y)], (195, 185, 170), 2)
    tree(c, 470, 720, 1.0, 0, seed=1); tree(c, 1440, 720, 1.0, 0, seed=2)

def billboard_content(c, kind):
    def f(x, y, w, h):
        if kind == 'ad':
            c.rect(x, y, x + w, y + h, (250, 230, 90))
            c.text(x + w / 2, y + h / 2, "ШЫРЫН 🍹 50 ₸", 40, fill=(200, 60, 40), path=FB)
        else:
            c.rect(x, y, x + w, y + h, (90, 180, 230))
            char(c, 'aibek', x + w * 0.3, y + h + 200, 0.42, 0, face='cool')
            c.text(x + w * 0.68, y + h * 0.45, "АЙБЕК", 54, fill=(255, 220, 40), stroke=4, path=FB)
            c.text(x + w * 0.68, y + h * 0.72, "ПАТША!", 40, fill=(255, 255, 255), stroke=4, path=FB)
    return f

def L_avenue(c):
    sky(c, 'day'); sun(c, 300, 140, 50)
    skyline(c, 620, (150, 175, 205))
    for k, x in enumerate(range(-60, W, 360)):
        building(c, x, 640, 330, 380 + (k % 3) * 60, [(235, 200, 160), (200, 215, 235), (240, 190, 170)][k % 3], 20 + k)
    sidewalk(c, 640, 700)
    c.rect(0, 700, W, H, (85, 88, 96))
    for y in (800, 920):
        for x in range(-40, W, 120):
            c.rect(x, y - 3, x + 60, y + 3, (245, 240, 220))

def L_hill(c):
    sky(c, 'sunset')
    sun(c, 1300, 560, 110, (255, 220, 150))
    mountains(c, 640, (170, 110, 130), snow=False, seed=4)
    skyline(c, 760, (120, 80, 110), win=(255, 220, 120))
    c.poly([(0, 760), (300, 700), (700, 720), (1100, 800), (1500, 860), (W, 900), (W, H), (0, H)], (110, 140, 80), 5)
    c.poly([(0, 820), (500, 760), (900, 800), (W, 980), (W, H), (0, H)], (90, 125, 65))
    c.rect(560, 780, 760, 830, (150, 140, 130), 5, r=20)

def L_door(c, col=(240, 200, 160), sky_kind='dusk', window_lit=True):
    sky(c, sky_kind)
    c.rect(0, 120, W, 900, col, 5)
    ornament_band(c, 0, W, 150)
    c.rect(760, 380, 1160, 900, (130, 85, 60), 6, r=10)
    c.ell(1110, 640, 14, 14, (250, 210, 80), 3)
    c.rect(720, 340, 1200, 380, dark(col, 0.7), 5)
    for x in (200, 1400):
        c.rect(x, 330, x + 320, 600, (255, 220, 120) if window_lit else (150, 205, 235), 6)
        c.line([(x + 160, 330), (x + 160, 600)], OUT, 5)
    c.rect(0, 900, W, H, (190, 180, 170))
    lamp(c, 640, 900, on=sky_kind in ('dusk', 'night'))

def L_rays(c, c1=(40, 30, 90), c2=(60, 45, 120)):
    c.rays(c1, c2, cx=W / 2, cy=H / 2, n=22)

def L_tv_room(c):
    wall(c, (245, 220, 190), (180, 135, 95))
    c.rect(560, 760, 1360, 880, (120, 85, 60), 5)

# ---------------------------------------------------------------- shot list
SHOTS = []
def shot(id, lines=(), pre=0.4, post=0.6, dur=None, bg=None, fg=None, cam=None, tag=None, clock=None, cnt=None,
         trans='cut', look=None, hud=True, sub=True, sfx=(), gap=0.35, alt=None):
    SHOTS.append(dict(id=id, lines=list(lines), pre=pre, post=post, dur=dur, bg=bg, fg=fg, cam=cam, tag=tag,
                      clock=clock, cnt=cnt, trans=trans, look=look, hud=hud, sub=sub, sfx=list(sfx), gap=gap, alt=alt))

def push(z0=1.0, z1=1.08, cx=W / 2, cy=H / 2, cx1=None, cy1=None):
    def f(t, T):
        k = E(t / max(T, 0.01))
        return (lerp(z0, z1, k), lerp(cx, cx1 if cx1 is not None else cx, k), lerp(cy, cy1 if cy1 is not None else cy, k))
    return f

def hold(z, cx=W / 2, cy=H / 2):
    return lambda t, T: (z, cx, cy)

# ===== 1. COLD OPEN
def fg_1_1(c, t, T, S):
    char(c, 'aibek', 960, 1000, 0.6, t, watch=True, face='surprised', sweat=True)
shot('1.1', [0, 1], pre=1.2, post=0.3, bg=lambda c: L_night_street(c), fg=fg_1_1, cam=push(1.0, 1.18, 960, 620),
     clock=lambda t: "00:00:%02d" % max(0, 12 - int(t)), cnt=47, sfx=[('heartbeat', 0, 8), ('tick', 0, 8)])

def fg_1_2(c, t, T, S):
    c.rect(0, 0, W, H, (20, 24, 50))
    glow(c, 960, 500, 600, (60, 70, 140), 120)
    char(c, 'aibek', 760, 1900, 2.0, t, face='surprised', sweat=True, talk=S.sp(3))
    k = sg(t, 0.3, 1.0)
    if k > 0:
        x = lerp(2200, 1500, k)
        magic_watch(c, x, 560, 150, t, num="00:00:%02d" % max(0, 10 - int(t)))
shot('1.2', [2, 3], pre=0.3, post=0.6, fg=fg_1_2, cam=push(1.0, 1.06), clock=lambda t: "00:00:%02d" % max(0, 10 - int(t)), cnt=47,
     sfx=[('tick', 0, 6)])

def fg_1_3(c, t, T, S):
    L_rays(c)
    r = t * 2.5
    for k in range(18):
        a = r + k * math.pi / 9
        c.line([(960 + math.cos(a) * 200, 540 + math.sin(a) * 200), (960 + math.cos(a) * 1300, 540 + math.sin(a) * 1300)], (90, 70, 160), 10)
    k = pop(t, 0.2, 0.35)
    title_card(c, "ЕГЕР 24 САҒАТ БОЙЫ", k, 380, 110, (255, 214, 40))
    title_card(c, "БӘРІ САҒАН БАҒЫНСА ШЕ?", pop(t, 0.5, 0.35), 520, 110)
    char(c, 'aibek', 960, 1180, 0.5 * pop(t, 0.8, 0.3) if t > 0.8 else 0.001, t, watch=True, arms='up', face='happy') if t > 0.8 else None
    if t > S.L(4)[0] + 0.2:
        rule_card(c, "24 САҒАТ БҰРЫН", pop(t, S.L(4)[0] + 0.2, 0.3), y=820)
shot('1.3', [4], pre=1.8, post=1.0, fg=fg_1_3, trans='flash', hud=False, sfx=[('rewind', 0, 1.0), ('boom', 0.25, 1), ('pop', 0.55, 1)])

# ===== 2. NOBODY LISTENS
def fg_2_1(c, t, T, S):
    char(c, 'aibek', 640, 900, 0.62, t, pose='sit', arms='phone', phone=True, face='sad')
    walk = 1500 + math.sin(t * 0.8) * 120
    char(c, 'mama', walk, 900, 0.64, t, talk=S.sp(5), arms='hips' if S.sp(5) else 'down', face='smile')
    phrases = ["Ыдысты жу!", "Сабағың?", "Телефонды қой!", "Шашың неге ұзын?"]
    a, b = S.L(5)
    for i, p in enumerate(phrases):
        tt = a + i * (b - a) / 4
        if t > tt:
            bubble(c, 1050 + (i % 2) * 300, 240 + i * 110, p, 38, (1 if i % 2 == 0 else -1, 1), pop(t, tt, 0.25))
shot('2.1', [5, 6, 7], pre=0.5, bg=lambda c: L_kitchen(c, 'night'), fg=fg_2_1, cam=push(1.0, 1.05), tag="КЕШЕ · 21:00", hud=True, trans='fade')

def fg_2_2(c, t, T, S):
    c.rect(0, 0, W, H, (40, 70, 110))
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (50, 150, 70))
        c.line([(x + w / 2, y), (x + w / 2, y + h)], (240, 240, 240), 4)
        c.ell(x + w / 2, y + h / 2, 70, 70, None, 4, outline=(240, 240, 240))
        sc = min(15, int(t * 4))
        c.rect(x + w / 2 - 170, y + 20, x + w / 2 + 170, y + 100, (20, 20, 30), 0, r=12)
        c.text(x + w / 2, y + 60, "АЙБЕК 0 : %d ЕРЛАН" % sc, 32, fill=(255, 214, 40), path=FB)
        bx = x + w / 2 + math.sin(t * 5) * 200; by = y + h / 2 + math.cos(t * 4) * 100
        c.ell(bx, by, 18, 18, (255, 255, 255), 3)
        if S.sp(8):
            c.text(x + w / 2, y + h - 80, "ГОЛ!", 80, fill=(255, 255, 255), stroke=6, path=FB)
    phone_big(c, 960, 540, 1100, 620, scr)
    if t > S.L(9)[0] + 2.5:
        k = sg(t, S.L(9)[0] + 2.5, S.L(9)[0] + 3.0)
        c.rect(0, 0, W, H, None)
shot('2.2', [8, 9], pre=0.6, fg=fg_2_2, cam=push(1.05, 1.0), tag="КЕШЕ · 21:30", sfx=[('wahwah', 0.6, 1)])

def fg_2_3(c, t, T, S):
    char(c, 'aibek', 700, 840, 0.62, t, face='sad', talk=S.sp(10))
    bubble(c, 1150, 300, "Бір күн... бәрі мені тыңдаса ғой!", 38, (-1, 1), pop(t, S.L(10)[0], 0.3), 460)
shot('2.3', [10, 11], pre=0.5, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_3, cam=push(1.0, 1.1, 800, 560), tag="КЕШЕ · 23:00", sfx=[('wind', 0, 6)])

def fg_2_4(c, t, T, S):
    x = lerp(1900, 1350, sg(t, 0, 1.2))
    char(c, 'ata', x, 900, 0.64, t, talk=S.sp(12), arms='wave' if t < 1.5 else 'down')
    char(c, 'aibek', 650, 900, 0.62, t, face='surprised' if t < 2 else 'smile')
shot('2.4', [12], pre=1.2, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_4, cam=hold(1.0), tag="КЕШЕ · 23:40", sfx=[('knock', 0.1, 1)])

def fg_2_4b(c, t, T, S):
    c.rect(0, 0, W, H, (60, 40, 30))
    glow(c, 960, 540, 500, (255, 200, 90), 90 * sg(t, 0.3, 1.5))
    k = sg(t, 0.2, 1.2)
    c.d.chord([v * SSv for v in (560, 360, 1360, 900)], 180, 360, fill=(170, 60, 50), outline=OUT, width=6)
    c.poly([(560, 630), (1360, 630), (1300, 760), (620, 760)], (170, 60, 50), 6)
    for i in range(3):
        c.poly([(560 + k * 300 + i * 40, 630), (760 + i * 40, 630 - 200 * (1 - k)), (900, 630)], (190, 80, 60))
    magic_watch(c, 960, 560, 110, t, glow_on=k > 0.5)
    for i in range(10):
        a = t * 1.5 + i
        star(c, 960 + math.cos(a) * (200 + i * 15), 540 + math.sin(a * 1.3) * 180, 10 + (i % 3) * 4, (255, 230, 120), t)
shot('2.4b', [13], pre=0.8, fg=fg_2_4b, cam=push(1.0, 1.15), tag="ЕСКІ САҒАТ", sfx=[('magic', 0.3, 1)])

def fg_2_4c(c, t, T, S):
    char(c, 'aibek', 700, 960, 0.75, t, face='think' if S.sp(14) else 'surprised', talk=S.sp(14))
    char(c, 'ata', 1250, 960, 0.75, t, talk=S.sp(16), arms='down')
shot('2.4c', [14, 15, 16], pre=0.3, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_4c, cam=push(1.05, 1.12, 960, 520))

def fg_2_5(c, t, T, S):
    c.rect(0, 0, W, H, (35, 30, 50))
    glow(c, 430, 540, 500, (120, 90, 60), 110)
    char(c, 'ata', 430, 1950, 2.1, t, talk=S.sp(17) or S.sp(18))
    if t > S.L(17)[0] + 0.6:
        rule_card(c, "1-ЕРЕЖЕ: 24 САҒАТ", pop(t, S.L(17)[0] + 0.6), y=330 if t > S.L(18)[0] else 540, x=1300)
    if t > S.L(18)[0] + 0.6:
        rule_card(c, "2-ЕРЕЖЕ: СОҢҒЫ СӨЗ — МӘҢГІ", pop(t, S.L(18)[0] + 0.6), y=560, x=1300)
shot('2.5', [17, 18], pre=0.3, post=1.0, fg=fg_2_5, cam=push(1.0, 1.05), sfx=[('stamp', 'L17+0.6', 1), ('stamp', 'L18+0.6', 1)])

def fg_2_5b(c, t, T, S):
    char(c, 'aibek', 700, 960, 0.75, t, face='happy' if S.sp(19) else 'smile', talk=S.sp(19), arms='up' if S.sp(19) else 'down')
    char(c, 'ata', 1250, 960, 0.75, t, talk=S.sp(20), arms='down')
shot('2.5b', [19, 20], pre=0.2, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_5b, cam=push(1.0, 1.06))

def fg_2_6(c, t, T, S):
    wall_clock(c, 1500, 200, 0, 0, 80)
    k = sg(t, 0.5, 1.5)
    char(c, 'aibek', 760, 900, 0.68, t, face='cool', arms='point', watch=k > 0.5)
    if k > 0.5:
        glow(c, 960, 500, 600 * k, (255, 210, 90), 60)
    if t > 1.6:
        big_timer(c, "24:00:00" if t < 2.6 else "23:59:%02d" % (59 - int(t - 2.6) % 60), pop(t, 1.6, 0.3), y=260)
shot('2.6', [21], pre=3.2, post=1.0, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_6, cam=push(1.0, 1.1, 900, 540),
     clock=lambda t: "24:00:00" if t < 2.6 else "23:59:%02d" % (59 - int(t - 2.6)), cnt=0, tag="00:00 · ТҮН", sfx=[('bell', 0.2, 1), ('magic', 1.5, 1)])

# ===== 3. 07:00 FIRST COMMANDS
def CLK(base):
    h, m, s_ = [int(v) for v in base.split(':')]
    tot = h * 3600 + m * 60 + s_
    def f(t):
        v = max(0, tot - int(t)); return "%02d:%02d:%02d" % (v // 3600, v // 60 % 60, v % 60)
    return f

def fg_3_1(c, t, T, S):
    char(c, 'aibek', 520, 880, 0.55, t, pose='sit', face='sleep' if t < S.L(24)[0] else 'surprised', watch=True,
         arms='point' if S.sp(22) else 'down', talk=S.sp(22) or S.sp(24))
    a, _ = S.L(22)
    stop = a + 1.2
    ring = t < stop
    if t < stop + 0.5:
        alarm_clock(c, 1500, 680, 1.0, t, ringing=ring)
    else:
        k = sg(t, stop + 0.5, stop + 1.5)
        alarm_clock(c, 1500 + k * 120, 680 + k * 180, 1.0 - k * 0.4, t)
    if t > stop:
        c.rect(1350, 860, 1750, 900, (250, 250, 250), 4, r=20)
shot('3.1', [22, 23, 24], pre=1.2, bg=lambda c: L_bedroom(c, 'morning'), fg=fg_3_1, cam=push(1.0, 1.06), tag="07:00 · ҮЙ",
     clock=CLK("17:00:00"), cnt=lambda t: 1, trans='fade', sfx=[('alarm', 0, 'L22+1.2'), ('ding', 'L22+1.2', 1)])

def fg_3_2(c, t, T, S):
    char(c, 'aibek', 600, 920, 0.66, t, watch=True, face='think' if S.sp(26) else 'cool', talk=S.sp(26))
    char(c, 'mama', 1300, 920, 0.66, t, talk=S.sp(25) or S.sp(27), arms='hips' if t < S.L(26)[1] else 'down',
         obey=t > S.L(26)[1], face='smile')
shot('3.2', [25, 26], pre=0.3, post=0.2, bg=lambda c: L_bedroom(c, 'morning'), fg=fg_3_2, cam=push(1.0, 1.05),
     tag="07:01 · ҮЙ", clock=CLK("16:59:00"), cnt=1)

def fg_3_2b(c, t, T, S):
    c.rect(0, 0, W, H, (250, 225, 180))
    char(c, 'mama', 960, 1900, 2.0, t, obey=True, talk=S.sp(27), face='smile')
shot('3.2b', [27], pre=0.6, post=0.3, fg=fg_3_2b, cam=push(1.0, 1.12, 960, 400), clock=CLK("16:58:50"), cnt=2,
     sfx=[('obey', 0.2, 1), ('ding', 0.4, 1)])

def fg_3_2c(c, t, T, S):
    c.rays((120, 190, 240), (150, 210, 250), cx=960, cy=540, n=20, rot=t)
    char(c, 'aibek', 960, 1900, 2.0, t, face='surprised', watch=False)
shot('3.2c', [], dur=1.3, fg=fg_3_2c, cam=push(1.0, 1.3, 960, 420), trans='zoom', clock=CLK("16:58:45"), cnt=2, sfx=[('whoop', 0, 1)])

def fg_3_3(c, t, T, S):
    char(c, 'aibek', 600, 900, 0.62, t, pose='sit', watch=True, face='happy' if t > S.L(29)[0] else 'cool', talk=S.sp(28),
         arms='up' if S.sp(28) else 'down')
    k = sg(t, S.L(28)[1], S.L(28)[1] + 1)
    mx = lerp(1500, 900, k)
    char(c, 'mama', mx, 900, 0.64, t, obey=True, arms='bags' if k < 1 else 'down')
    if k > 0:
        icecream_bowl(c, mx - 80 if k < 1 else 700, 640 if k < 1 else 650, 0.7)
shot('3.3', [28, 29], pre=0.3, post=0.4, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_3_3, cam=push(1.0, 1.05), tag="07:15 · АС ҮЙ",
     clock=CLK("16:45:00"), cnt=lambda t: 3)

def fg_3_4(c, t, T, S):
    char(c, 'aibek', 600, 900, 0.62, t, pose='sit', watch=True, face='sad' if S.sp(31) else 'cool', talk=S.sp(31), arms='point' if S.sp(31) else 'down')
    icecream_bowl(c, 700, 650, 0.7, 3)
    char(c, 'mama', 1000, 900, 0.64, t, talk=S.sp(30), obey=t > S.L(31)[1], face='sad' if t > S.L(31)[1] else 'smile')
    if t > S.L(31)[1] + 0.3:
        bubble(c, 1180, 330, "...", 60, (-1, 1), pop(t, S.L(31)[1] + 0.3))
shot('3.4', [30, 31, 32], pre=0.2, post=0.6, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_3_4, cam=push(1.0, 1.1, 820, 520),
     clock=CLK("16:43:00"), cnt=lambda t: 3 if t < S_CUR.L(31)[1] else 4, look='desat_end')

def fg_3_5(c, t, T, S):
    char(c, 'aibek', 520, 900, 0.62, t, watch=True, face='happy' if t > S.L(33)[1] else 'cool', talk=S.sp(33) or S.sp(34),
         arms='point' if S.sp(33) else ('up' if S.sp(34) else 'down'))
    dancing = t > S.L(33)[1]
    cat(c, 1350, 900, 1.3, t, 'dance' if dancing else 'sit', -1)
    if dancing:
        for i in range(4):
            a = t * 2 + i * 1.6
            c.text(1350 + math.cos(a) * 260, 520 + math.sin(a * 1.4) * 120, "♪", 60, fill=(255, 214, 40), stroke=4, path=FB)
shot('3.5', [33, 34, 35], pre=0.3, post=0.8, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_3_5, cam=push(1.0, 1.04),
     clock=CLK("16:40:00"), cnt=lambda t: 4 if t < S_CUR.L(33)[1] else 5, sfx=[('dance', 'L33+0.3', 6)])

# ===== 4. STREET, RAIN, BUS
RAIN = [(random.Random(i).uniform(0, W), random.Random(i * 7).uniform(0, H)) for i in range(220)]

def fg_4_1(c, t, T, S):
    a = S.L(36)[1]
    frozen_t = a + 0.2
    sunny = sg(t, a + 1.6, a + 3.0)
    if sunny > 0:
        c.img.paste(Image.blend(c.img, S.alt_bg(), sunny), (0, 0)); c.d = ImageDraw.Draw(c.img)
    for i in range(3):
        pedestrian(c, 200 + i * 520, 860, 0.5, t, 30 + i, walk=1 if t < frozen_t else 0,
                   face='surprised' if t > a + 1.2 else 'smile', arms='up' if sunny > 0.4 else 'down')
    char(c, 'aibek', 980, 860, 0.62, t, watch=True, face='cool' if t < a else 'surprised', talk=S.sp(36) or S.sp(38),
         arms='point' if S.sp(36) else 'down')
    # rain
    if sunny < 0.9:
        for i, (rx, ry) in enumerate(RAIN):
            if t < frozen_t:
                y = (ry + t * 1400) % H; x = rx - (t * 200) % 120
            else:
                y = (ry + frozen_t * 1400) % H; x = rx - (frozen_t * 200) % 120
            alpha = 1 - sunny * 1.2
            if alpha <= 0: break
            if t < frozen_t:
                c.line([(x, y), (x - 8, y + 34)], (200, 220, 245), 3)
            else:
                c.ell(x, y, 5, 7, (210, 230, 250), 2, outline=(140, 170, 210))
    if t > a + 1.6:
        k = sg(t, a + 1.6, a + 3)
        glow(c, 1650, 160, 300 * k, (255, 230, 140), 140)
shot('4.1', [36, 37, 38], pre=1.2, post=0.6, bg=lambda c: L_street(c, 'gray'), fg=fg_4_1, cam=push(1.0, 1.08, 960, 520),
     tag="08:30 · КӨШЕ", clock=CLK("15:30:00"), cnt=lambda t: 5 if t < S_CUR.L(36)[1] else 6, trans='whip',
     sfx=[('rain', 0, 'L36+0.2'), ('freeze', 'L36+0.2', 1), ('choir', 'L36+1.6', 1)], alt=lambda c: L_street(c, 'day'))

def fg_4_2(c, t, T, S):
    k = sg(t, 0, 1.2)
    char(c, 'aibek', 900, 860, 0.6, t, watch=True, talk=S.sp(39), arms='point' if S.sp(39) else 'down')
    bus(c, lerp(2500, 1450, E(k)), 1050, 0.95, t)
    if t > S.L(39)[1]:
        bx = lerp(2500, 1450, E(k)) + 380 * 0.95
        glow(c, bx, 1050 - 155 * 0.95, 60, (255, 210, 60), 160); star(c, bx, 1050 - 155 * 0.95, 18, (255, 225, 80), t * 3)
    pedestrian(c, 450, 860, 0.5, t, 41); pedestrian(c, 600, 860, 0.48, t, 42)
shot('4.2', [39, 40], pre=1.2, post=0.4, bg=lambda c: L_street(c, 'day', stop=True), fg=fg_4_2, cam=push(1.0, 1.05),
     tag="08:40 · АЯЛДАМА", clock=CLK("15:20:00"), cnt=lambda t: 6 if t < S_CUR.L(40)[0] else 7, sfx=[('bus', 0, 2), ('obey', 'L40', 1)])

def fg_4_3(c, t, T, S):
    off = (t * 2600) % (W + 600)
    # stops pass by
    for k, kind in enumerate(['people', 'man', 'aje']):
        x = 2200 + k * 1100 - t * 1300
        if -400 < x < 2400:
            c.rect(x, 600, x + 12, 860, (80, 90, 100), 3)
            c.rect(x - 50, 560, x + 62, 620, (40, 120, 200), 4, r=8)
            if kind == 'people':
                for i in range(3):
                    pedestrian(c, x + 80 + i * 90, 860, 0.42, t, 50 + i, arms='wave')
            elif kind == 'man':
                pedestrian(c, x + 120 + max(0, t - 0.8) * 200, 860, 0.45, t, 61, arms='up', walk=1, face='surprised')
            else:
                char(c, 'aje', x + 120, 860, 0.48, t, arms='bags', face='sad')
    bus(c, 760, 1060, 0.95, t)
    for i in range(6):
        c.line([(60 + i * 30, 900 + i * 25), (260 + i * 30, 900 + i * 25)], (240, 240, 240), 4)
shot('4.3', [], dur=4.6, bg=lambda c: L_road_side(c), fg=fg_4_3, cam=hold(1.0), tag="09:00", clock=CLK("15:00:00"), cnt=7,
     sfx=[('whoosh', 0.8, 1), ('honk', 1.6, 1), ('whoosh', 2.4, 1), ('whoosh', 3.4, 1)], trans='whip')

def fg_4_4(c, t, T, S):
    sh = math.sin(t * 30) * 3
    for k in range(4):
        x = 80 + k * 470 - (t * 900) % 470
        c.rect(x + 40, 210 + sh, x + 220, 300 + sh, (235, 225, 200))
    pedestrian(c, 1400, 900, 0.62, t, 71, face='surprised' if S.sp(41) else 'sad', arms='shrug' if S.sp(41) else 'down', talk=S.sp(41))
    char(c, 'aibek', 620, 900, 0.62, t, watch=True, pose='sit', face='cool', arms='shrug' if t > S.L(41)[1] else 'down')
    pedestrian(c, 1000, 900, 0.58, t, 72, pose='sit')
shot('4.4', [41, 42, 43], pre=0.3, post=0.5, bg=L_bus_inside, fg=fg_4_4, cam=push(1.0, 1.05), tag="АВТОБУС ІШІ", clock=CLK("14:45:00"), cnt=7,
     sfx=[('engine', 0, 9)])

# ===== 5. SHOP
def fg_5_1(c, t, T, S):
    char(c, 'saule', 1600, 900, 0.62, t, talk=S.sp(44) or S.sp(46), obey=t > S.L(45)[1])
    char(c, 'aibek', 900, 900, 0.62, t, watch=True, talk=S.sp(45), arms='bags' if t > S.L(46)[1] else 'down')
    if t > S.L(46)[1]:
        candy_bag(c, 900 - 150 * 0.62 + 0, 900 - 250, 0.8); candy_bag(c, 900 + 150 * 0.62, 900 - 250, 0.8)
shot('5.1', [44, 45, 46], pre=0.6, post=1.4, bg=lambda c: L_shop_in(c), fg=fg_5_1, cam=push(1.0, 1.06), tag="10:00 · ДҮКЕН",
     clock=CLK("14:00:00"), cnt=lambda t: 7 if t < S_CUR.L(46)[0] else 8, trans='fade', sfx=[('doorbell', 0, 1), ('obey', 'L46', 1)])

def fg_5_2(c, t, T, S):
    a = S.L(47)[1]
    char(c, 'aibek', 760, 900, 0.6, t, watch=True, arms='up' if S.sp(47) else 'bags', talk=S.sp(47), face='happy')
    k = sg(t, a, a + 3.5)
    rnd = random.Random(5)
    for i in range(16):
        st = rnd.uniform(0, 1)
        x = lerp(-200 + rnd.uniform(-300, 0), 700, sg(k, st * 0.5, st * 0.5 + 0.4))
        if t > a and x < 690:
            pedestrian(c, x, 900 + rnd.uniform(0, 120), rnd.uniform(0.42, 0.5), t * 2, 200 + i, walk=1, obey=True,
                       face='happy', arms='up')
shot('5.2', [47], pre=0.3, post=3.8, bg=lambda c: L_shop_out(c), fg=fg_5_2, cam=push(1.0, 1.04), tag="10:05", clock=CLK("13:55:00"),
     cnt=lambda t: 8 if t < S_CUR.L(47)[0] else 9, sfx=[('crowd', 'L47+0.5', 3.5), ('speedup', 'L47+0.5', 3.3)])

def fg_5_3(c, t, T, S):
    char(c, 'saule', 1100, 920, 0.66, t, face='sad', tears=t > 1.5)
shot('5.3', [48, 49], pre=1.2, post=0.6, bg=lambda c: L_shop_in(c, empty=True), fg=fg_5_3, cam=push(1.0, 1.25, 1400, 420),
     tag="10:10", clock=CLK("13:50:00"), cnt=9, look='warm', trans='fade')

def fg_5_4(c, t, T, S):
    c.rect(0, 0, W, H, (180, 210, 235))
    char(c, 'aibek', 960, 1950, 2.0, t, face='think' if t < 1.6 else 'cool', watch=False)
shot('5.4', [], dur=2.6, bg=lambda c: L_street(c, 'day'), fg=fg_5_4, cam=push(1.05, 1.15, 960, 420), clock=CLK("13:49:00"), cnt=9)

# ===== 6. SCHOOL
def fg_6_1(c, t, T, S):
    x = lerp(300, 820, sg(t, 0, 2.5))
    char(c, 'aibek', x, 980, 0.6, t, watch=True, talk=S.sp(50), face='cool')
shot('6.1', [50, 51], pre=0.3, post=0.4, bg=L_school_out, fg=fg_6_1, cam=push(1.0, 1.06), tag="11:30 · МЕКТЕП", clock=CLK("12:30:00"), cnt=9,
     trans='whip', sfx=[('schoolbell', 0, 2)])

def fg_6_2(c, t, T, S):
    a = S.L(52)[1]
    if t > a + 0.3:
        k = sg(t, a + 0.3, a + 1.2)
        c.rect(470, 130, 1450, 490, (45, 85, 65))
        c.text(960, 310, "5", 260 * pop(t, a + 0.4, 0.3) if t > a + 0.4 else 1, fill=(255, 214, 40), path=FB)
    char(c, 'teacher', 1600, 900, 0.62, t, talk=False, obey=t > a, arms='point' if t > a else 'down')
    cheer = sg(t, a + 1.0, a + 1.5)
    classroom_kids(c, t, cheer)
    jump = abs(math.sin(t * 7)) * 120 * cheer
    char(c, 'aibek', 900, 1020 - jump, 0.58, t, watch=True, arms='up' if S.sp(52) or cheer > 0 else 'down', talk=S.sp(52),
         face='happy' if cheer > 0 else 'cool')
shot('6.2', [52, 53], pre=0.6, post=0.8, bg=lambda c: L_classroom(c), fg=fg_6_2, cam=push(1.0, 1.04), tag="11:35 · СЫНЫП", clock=CLK("12:25:00"),
     cnt=lambda t: 9 if t < S_CUR.L(52)[0] else 11, sfx=[('obey', 'L52+0.6', 1), ('cheer', 'L52+1.0', 3)])

def fg_6_3(c, t, T, S):
    rnd = random.Random(9)
    for i in range(8):
        x = 200 + i * 220 + math.sin(t * 2 + i) * 90
        pedestrian(c, x, 900 + (i % 2) * 70, 0.45, t * 1.5, 300 + i, walk=1, face='happy')
    bx = 960 + math.sin(t * 2.3) * 500; by = 940 - abs(math.sin(t * 4)) * 200
    c.ell(bx, by, 22, 22, (255, 255, 255), 4)
    char(c, 'aibek', 960, 1040, 0.6, t, watch=True, arms='up', face='happy', talk=S.sp(54))
shot('6.3', [54, 55], pre=0.3, post=0.6, bg=L_schoolyard, fg=fg_6_3, cam=push(1.0, 1.08), tag="12:00 · ҮЗІЛІС", clock=CLK("12:00:00"),
     cnt=lambda t: 11 if t < S_CUR.L(54)[1] else 12, sfx=[('schoolbell', 'L54', 3), ('whistle', 'L55', 1)])

def fg_6_4(c, t, T, S):
    a = S.L(57)[1]
    blank = t > a
    char(c, 'dana', 1150, 920, 0.62, t, pose='sit', talk=S.sp(56) or S.sp(58), obey=blank,
         face='smile' if not blank else 'cool' if False else 'smile')
    char(c, 'aibek', 650, 920, 0.64, t, watch=True, talk=S.sp(57) or S.sp(59),
         face='sad' if t > S.L(59)[0] - 0.4 else ('cool' if not S.sp(57) else 'cool'), arms='point' if S.sp(57) else 'down')
    if not blank:
        c.rect(1060, 590, 1150, 650, (230, 230, 240), 3)
shot('6.4', [56, 57, 58, 59, 60], pre=0.3, post=0.6, bg=L_corner, fg=fg_6_4, cam=push(1.0, 1.12, 900, 560), tag="12:20 · МЕКТЕП АУЛАСЫ",
     clock=CLK("11:40:00"), cnt=lambda t: 12 if t < S_CUR.L(57)[0] else 13, sfx=[('obey', 'L57+0.3', 1), ('wind', 'L58', 4)])

# ===== 7. ERLAN
def fg_7_1(c, t, T, S):
    char(c, 'erlan', 1250, 900, 0.62, t, talk=S.sp(61), arms='up' if S.sp(61) else 'down', obey=t > S.L(63)[1], face='happy' if S.sp(61) else 'smile')
    char(c, 'aibek', 700, 900, 0.62, t, watch=True, talk=S.sp(63), face='cool')
    tv(c, 760, 360, 400, 220, lambda x, y, w, h: c.rect(x, y, x + w, y + h, (50, 150, 70)))
shot('7.1', [61, 62, 63], pre=0.6, post=0.3, bg=L_erlan_room, fg=fg_7_1, cam=push(1.0, 1.06), tag="13:00 · ЕРЛАННЫҢ ҮЙІ", clock=CLK("11:00:00"),
     cnt=lambda t: 13 if t < S_CUR.L(63)[0] else 14, trans='fade')

def fg_7_2(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (50, 150, 70))
        c.line([(x + w / 2, y), (x + w / 2, y + h)], (240, 240, 240), 4)
        scores = [1, 5, 12, 20]
        sc = scores[min(3, int(t / 0.9))]
        c.text(x + w / 2, y + h / 2, "%d : 0" % sc, 220, fill=(255, 214, 40), stroke=10, path=FB)
    tv(c, 260, 80, 1400, 760, scr)
shot('7.2', [64, 65], pre=3.4, post=0.4, fg=fg_7_2, bg=lambda c: c.rect(0, 0, W, H, (30, 30, 40)), cam=push(1.0, 1.04),
     clock=CLK("10:40:00"), cnt=14, sfx=[('goal', 0.1, 1), ('goal', 1.0, 1), ('goal', 1.9, 1), ('goal_slow', 2.8, 1)])

def fg_7_3(c, t, T, S):
    c.rect(0, 0, W, H, (200, 190, 235))
    char(c, 'erlan', 960, 1950, 2.0, t, talk=S.sp(66), face='sad', tears=True, obey=True)
shot('7.3', [66], pre=0.6, post=0.5, fg=fg_7_3, cam=push(1.0, 1.1, 960, 420), clock=CLK("10:35:00"), cnt=14)

def fg_7_4(c, t, T, S):
    char(c, 'aibek', 500, 900, 0.62, t, watch=True, talk=S.sp(67), face='sad', flip=True)
    char(c, 'erlan', 1300, 900, 0.62, t, talk=S.sp(68), obey=True, face='smile')
    if t > S.L(69)[0]:
        rule_card(c, "3-ЕРЕЖЕ: СЕЗІМГЕ БҰЙРЫҚ ЖҮРМЕЙДІ", pop(t, S.L(69)[0], 0.3), hand=True, y=300)
shot('7.4', [67, 68, 69], pre=0.4, post=1.2, bg=L_erlan_room, fg=fg_7_4, cam=push(1.0, 1.06), clock=CLK("10:30:00"),
     cnt=lambda t: 14 if t < S_CUR.L(67)[1] else 15, sfx=[('obey', 'L68', 1), ('stamp', 'L69', 1)])

# ===== 8. CITY KING
def fg_8_1(c, t, T, S):
    fountain(c, 960, 900, t)
    flag(c, 1700, 720, t)
    a72 = S.L(72)[1]; a73 = S.L(73)[1]
    billboard(c, 1220, 180, 460, 230, billboard_content(c, 'aibek' if t > a73 else 'ad'))
    rnd = random.Random(3)
    clap = t > S.L(71)[1]
    for i in range(14):
        x = 120 + i * 130 + rnd.uniform(-20, 20)
        if 700 < x < 1220: continue
        y = 900 + (i % 3) * 60
        tt = t + i
        pedestrian(c, x, y, 0.45, t, 400 + i, obey=clap, arms='up' if clap and math.sin(t * 12 + i) > 0 else 'down', face='happy' if clap else 'smile')
    for i in range(5):
        px = (200 + i * 380 + t * 60) % W
        pigeon(c, px, 300 + i * 40 + math.sin(t * 3 + i) * 30, 1.0, t, fly=clap)
    char(c, 'aibek', 960, 830, 0.55, t, watch=True, talk=S.sp(71) or S.sp(72) or S.sp(73), arms='up' if S.sp(71) else 'point', face='cool')
shot('8.1', [70, 71, 72, 73], pre=0.4, post=0.8, bg=L_square, fg=fg_8_1, cam=push(1.0, 1.06), tag="15:00 · ОРТАЛЫҚ АЛАҢ", clock=CLK("09:00:00"),
     cnt=lambda t: 15 + (t > S_CUR.L(71)[1]) + (t > S_CUR.L(72)[1]) + (t > S_CUR.L(73)[1]), trans='flash',
     sfx=[('applause', 'L71+0.3', 3), ('obey', 'L72+0.2', 1), ('ding', 'L73+0.2', 1)])

def fg_8_2(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (30, 60, 120))
        c.rect(x, y + h - 120, x + w, y + h - 40, (200, 40, 40))
        c.text(x + w / 2, y + h - 80, "ШҰҒЫЛ ЖАҢАЛЫҚ: БҮКІЛ ҚАЛА БІР БАЛАҒА БАҒЫНАДЫ", 34, path=FB)
        char(c, 'anchor', x + w * 0.3, y + h + 520, 1.25, t, talk=S.sp(74))
        c.rect(x + w * 0.55, y + 60, x + w - 60, y + h - 160, (90, 180, 230), 4)
        char(c, 'aibek', x + w * 0.73, y + h - 160, 0.35, 0, face='cool', arms='up')
    tv(c, 260, 80, 1400, 820, scr, live=True)
shot('8.2', [74, 75], pre=0.4, post=0.4, bg=lambda c: L_tv_room(c), fg=fg_8_2, cam=push(1.0, 1.05), clock=CLK("08:50:00"), cnt=18,
     sfx=[('news', 0, 1)])

def fg_8_3(c, t, T, S):
    rnd = random.Random(8)
    shake = math.sin(t * 40) * 6
    for i in range(16):
        ang = i / 16 * 2 * math.pi
        r = 520 - min(1, t / 2) * 160
        x = 960 + math.cos(ang) * r + shake; y = 1000 + math.sin(ang) * 80
        pedestrian(c, x, y, 0.5, t * 2, 500 + i, arms='phone' if i % 2 else 'up', face='happy')
    char(c, 'aibek', 960, 960, 0.56, t, watch=True, face='sad' if not S.sp(76) else 'surprised', talk=S.sp(76), arms='up' if S.sp(76) else 'shrug')
    for i in range(6):
        if math.sin(t * 7 + i * 2) > 0.6:
            star(c, 300 + i * 260, 300 + (i % 2) * 120, 50, (255, 255, 255), 0)
shot('8.3', [76], pre=2.2, post=0.2, bg=L_square, fg=fg_8_3, cam=push(1.0, 1.15), clock=CLK("08:59:20"), cnt=18,
     sfx=[('crowd', 0, 2.4), ('heartbeat', 0, 2.4), ('flash', 0.3, 2)])

def fg_8_4(c, t, T, S):
    fountain(c, 960, 900, 0, frozen=True)
    flag(c, 1700, 720, 0.5)
    rnd = random.Random(3)
    for i in range(14):
        x = 120 + i * 130
        if 760 < x < 1160: continue
        pedestrian(c, x, 900 + (i % 3) * 60, 0.45, 0.3 * i, 400 + i, walk=1, obey=True, face='surprised')
    for i in range(5):
        pigeon(c, 200 + i * 380, 300 + i * 40, 1.0, 0.2, fly=True)
    char(c, 'aibek', 960, 830, 0.55, t, watch=True, face='surprised', sweat=True)
shot('8.4', [], dur=3.4, bg=L_square, fg=fg_8_4, cam=lambda t, T: (1.15 - 0.1 * E(t / T), 960 + math.sin(t / T * math.pi) * 200, 520),
     clock=lambda t: "08:58:57", cnt=19, look='cold', trans='flash', sfx=[('freeze', 0, 1), ('tick', 0.5, 3)])

def fg_8_5(c, t, T, S):
    for lane, y in enumerate([800, 920, 1060]):
        for k in range(7):
            x = 100 + k * 290 + lane * 60
            if lane == 1 and k == 3:
                ambulance(c, x, y, 1.0, t)
            else:
                car(c, x, y, CAR_COLS[(k + lane) % 6], 1.0)
    for i in range(6):
        pedestrian(c, 150 + i * 330, 700, 0.35, 0, 600 + i, obey=True)
    if t > 1.2:
        big_timer(c, "08:58:41", pop(t, 1.2, 0.3), alarm=True)
shot('8.5', [77], pre=1.6, post=0.6, bg=L_avenue, fg=fg_8_5, cam=push(1.15, 1.0, 1000, 700), clock=lambda t: "08:58:41", cnt=19, look='cold',
     sfx=[('siren', 0, 6), ('heartbeat', 0, 6)])

def fg_8_6(c, t, T, S):
    a = S.L(78)[1]
    k = sg(t, a - 0.5, a + 1.2)
    for lane, y in enumerate([800, 920, 1060]):
        for kk in range(7):
            x = 100 + kk * 290 + lane * 60
            if lane == 1 and kk == 3:
                continue
            dy = 0
            if lane == 1:
                dy = -110 * k if kk % 2 else 140 * k
            car(c, x, y + dy, CAR_COLS[(kk + lane) % 6], 1.0)
    amb_x = 970 + sg(t, a + 0.6, a + 2.2) * 1400
    ambulance(c, amb_x, 920, 1.0, t)
    char(c, 'aibek', 300 if t < a + 2.0 else 300, 720 if t < a + 2.2 else 760, 0.45, t, watch=True,
         arms='up' if S.sp(78) else 'down', face='sad' if t > a + 2 else 'surprised', talk=S.sp(78) or S.sp(79),
         pose='sit' if t > a + 2.2 else 'stand', sweat=True)
shot('8.6', [78, 79, 80], pre=0.2, post=0.8, bg=L_avenue, fg=fg_8_6, cam=push(1.0, 1.05), clock=CLK("08:58:30"), cnt=20,
     sfx=[('obey', 'L78', 1), ('siren_pass', 'L78+0.6', 3), ('cars', 'L78-0.3', 2)])

# ===== 9. SILENT MOTHER
def fg_9_1(c, t, T, S):
    char(c, 'mama', 1450, 900, 0.64, t, face='smile' if t < S.L(82)[0] else 'sad', arms='down')
    x = lerp(300, 750, sg(t, 0, 1.5))
    char(c, 'aibek', x, 900, 0.62, t, watch=True, talk=S.sp(81) or S.sp(82), arms='wave' if S.sp(81) else 'down',
         face='smile' if t < S.L(82)[0] else 'think')
    if S.L(82)[1] < t:
        bubble(c, 1600, 300, "...", 60, (-1, 1), pop(t, S.L(82)[1], 0.3))
shot('9.1', [81, 82, 83], pre=0.6, post=0.4, bg=lambda c: L_kitchen(c, 'sunset'), fg=fg_9_1, cam=push(1.0, 1.06), tag="17:00 · ҮЙ",
     clock=CLK("07:00:00"), cnt=20, trans='fade', look='warm')

def fg_9_2(c, t, T, S):
    char(c, 'aibek', 600, 900, 0.62, t, pose='sit', face='sad', talk=S.sp('r31'), arms='point')
    char(c, 'mama', 1000, 900, 0.64, t, face='sad', obey=True)
shot('9.2', ['r31'], pre=0.4, post=0.5, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_9_2, cam=push(1.1, 1.18), look='bw', trans='flash',
     hud=False, sfx=[('flashback', 0, 1)])

def fg_9_3(c, t, T, S):
    c.rect(0, 0, W, H, (235, 240, 245))
    c.line([(0, 200), (W, 200)], OUT, 6)
    c.rect(560, 260, 1360, 900, (255, 240, 150), 6)
    c.text(960, 420, "Тамағыңды іш, балам.", 64, fill=(90, 60, 180), path=FB)
    c.text(960, 540, "Шаршаған шығарсың.", 64, fill=(90, 60, 180), path=FB)
    c.text(960, 700, "♥", 120, fill=(220, 60, 80), path=FB)
shot('9.3', [84], pre=1.6, post=0.4, fg=fg_9_3, cam=push(1.0, 1.1), clock=CLK("06:58:00"), cnt=20, look='warm')

def fg_9_4(c, t, T, S):
    a = S.L(86)[1]
    hug = sg(t, a + 0.3, a + 1.2)
    char(c, 'mama', lerp(1300, 1060, hug), 900, 0.66, t, talk=S.sp(86), face='sad' if t < a else 'smile', arms='down', obey=t < S.L(85)[1])
    char(c, 'aibek', lerp(700, 900, hug), 900, 0.64, t, watch=True, talk=S.sp(85), tears=t > S.L(86)[0],
         face='sad' if t < a + 0.6 else 'happy', arms='up' if S.sp(85) else ('hips' if hug > 0.8 else 'down'))
    if hug > 0.9:
        for i in range(5):
            c.text(980 + math.cos(t + i) * 200, 300 - ((t * 40 + i * 50) % 200), "♥", 50, fill=(230, 70, 90), path=FB)
shot('9.4', [85, 86], pre=0.3, post=2.4, bg=lambda c: L_kitchen(c, 'sunset', note=True), fg=fg_9_4, cam=push(1.0, 1.12, 980, 520),
     clock=CLK("06:55:00"), cnt=lambda t: 20 if t < S_CUR.L(85)[0] else 21, look='warm', sfx=[('dombra', 'L86+0.4', 6)])

# ===== 10. HILL WITH GRANDPA
def fg_10_1(c, t, T, S):
    char(c, 'ata', 600, 880, 0.6, t, pose='sit', talk=S.sp(87) or S.sp(89))
    char(c, 'aibek', 980, 900, 0.6, t, watch=True, pose='sit', face='sad', talk=S.sp(88))
    for i in range(4):
        pigeon(c, (300 + i * 400 + t * 40) % W, 250 + i * 30, 0.6, t, fly=True)
shot('10.1', [87, 88, 89], pre=1.0, post=0.4, bg=L_hill, fg=fg_10_1, cam=push(1.0, 1.06, 800, 560), tag="19:00 · ТӨБЕ", clock=CLK("05:00:00"), cnt=21,
     trans='fade', sfx=[('dombra', 0, 8)])

def fg_10_2(c, t, T, S):
    c.rect(0, 0, W, H, (240, 150, 100))
    glow(c, 1300, 600, 600, (255, 220, 150), 140)
    char(c, 'ata', 820, 1950, 2.0, t, talk=S.sp(90) or S.sp(91) or S.sp(92))
    if t > S.L(91)[0] + 0.5:
        rule_card(c, "САҒАТ ТЕК АЙТЫЛҒАН СӨЗДІ ЕСТИДІ", pop(t, S.L(91)[0] + 0.5), y=200)
shot('10.2', [90, 91, 92], pre=0.3, post=0.5, fg=fg_10_2, cam=push(1.0, 1.06), clock=CLK("04:58:00"), cnt=21, sfx=[('magic', 'L91+0.5', 1)])

def fg_10_3(c, t, T, S):
    c.img.paste(S.alt_bg(), (0, 0)); c.d = ImageDraw.Draw(c.img)
    char(c, 'aibek', 960, 1040, 0.9, t, watch=True, face='cool', arms='hips', talk=S.sp(93))
shot('10.3', [93], pre=0.8, post=1.6, bg=L_hill, alt=L_hill, fg=fg_10_3, cam=lambda t, T: (1.0 + 0.1 * E(t / T), 960, 620 - 60 * E(t / T)),
     clock=CLK("04:56:00"), cnt=21, sfx=[('rise', 0.2, 3)])

# ===== 11. FIXING WITHOUT WORDS
def fg_11_0(c, t, T, S):
    run = t * 900 % (W + 400) - 200
    char(c, 'aibek', run, 860, 0.56, t * 2, watch=True, arms='up', face='cool')
shot('11.0', [94], pre=0.3, post=0.3, bg=lambda c: L_street(c, 'sunset'), fg=fg_11_0, cam=hold(1.0), tag="19:30", clock=CLK("04:30:00"), cnt=21,
     trans='whip', sfx=[('music_up', 0, 1)])

def fg_11_1(c, t, T, S):
    k = sg(t, 1.0, 5.0)
    if k < 0.3:
        L_shop_in(c, empty=True)
    else:
        L_shop_in(c, empty=k < 0.6)
    char(c, 'saule', 1600, 900, 0.62, t, face='happy' if k > 0.5 else 'sad', tears=k > 0.5)
    char(c, 'aibek', 800, 900, 0.6, t, watch=True, arms='bags' if k < 0.25 else 'down', face='smile')
    for i in range(4):
        x = lerp(-200, 1000 + i * 130, sg(t, 1.5 + i * 0.7, 3.0 + i * 0.7))
        pedestrian(c, x, 900, 0.5, t, 700 + i, walk=1, arms='bags' if i % 2 else 'down', face='smile')
    paper(c, 400, 300, 560, 180, "СӘУЛЕ АПАЙДЫҢ ДҮКЕНІНЕ КӨМЕКТЕСЕЙІК!", 36)
shot('11.1', [95], pre=0.4, post=3.0, fg=fg_11_1, cam=push(1.0, 1.05), clock=CLK("04:10:00"), cnt=21, look='warm', trans='whip', sfx=[('doorbell', 1.5, 1), ('coins', 2.5, 1)])

def fg_11_2(c, t, T, S):
    x = lerp(300, 1100, sg(t, 0, 4.5))
    char(c, 'aibek', x, 900, 0.58, t, watch=True, arms='bags', face='smile')
    for sx in (-1, 1):
        c.rect(x + sx * 150 * 0.58 - 40 * 0.58, 900 - 400 * 0.58 + 10, x + sx * 150 * 0.58 + 40 * 0.58, 900 - 290 * 0.58, (200, 170, 120), 3)
    char(c, 'aje', x + 230, 900, 0.56, t, face='happy' if t > 3 else 'smile')
shot('11.2', [], dur=5.0, bg=lambda c: L_street(c, 'sunset', stop=True), fg=fg_11_2, cam=push(1.0, 1.05), tag="20:40", clock=CLK("03:20:00"), cnt=21,
     trans='whip', sfx=[('steps', 0, 4)])

def fg_11_3(c, t, T, S):
    char(c, 'teacher', 1250, 900, 0.62, t, face='happy' if t > 2.6 else 'smile', arms='down')
    char(c, 'aibek', 600, 980, 0.62, t, watch=True, arms='phone', face='smile')
    paper(c, 960, 200, 620, 200, "Апай, бақылауды ертең жазайық. Шын бағамды алғым келеді.", 30)
shot('11.3', [], dur=4.6, bg=lambda c: L_door(c, (210, 225, 200)), fg=fg_11_3, cam=push(1.0, 1.06), tag="21:30", clock=CLK("02:30:00"), cnt=21,
     trans='whip', sfx=[('knock', 0.2, 1)])

def fg_11_4(c, t, T, S):
    char(c, 'aibek', 600, 1000, 0.66, t, watch=True, arms='up', face='sad' if t < S.L(96)[1] else 'happy')
    paper(c, 600, 300, 460, 170, "Кешір. Сен шынымен не ойлайсың?", 32)
    char(c, 'dana', 1300, 760, 0.5, t, talk=S.sp(96), face='smile')
    c.rect(1150, 330, 1450, 600, None, 8, outline=(250, 250, 250))
shot('11.4', [96, 97], pre=1.4, post=0.6, bg=lambda c: L_door(c, (235, 205, 175), 'night'), fg=fg_11_4, cam=push(1.0, 1.06), tag="22:20",
     clock=CLK("01:40:00"), cnt=21, trans='whip')

def fg_11_5(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (50, 150, 70))
        sc = ["1 : 0", "2 : 2", "3 : 5"][min(2, int(t / 1.1))]
        c.text(x + w / 2, y + h / 2, sc, 80, fill=(255, 214, 40), stroke=5, path=FB)
    tv(c, 760, 300, 400, 220, scr)
    pillow = sg(t, S.L(98)[1], S.L(98)[1] + 1.5)
    char(c, 'aibek', 700, 900, 0.62, t, watch=True, arms='up' if pillow > 0 else 'phone', face='happy', talk=S.sp(98))
    char(c, 'erlan', 1250, 900, 0.62, t, arms='up' if t > 2.2 else 'phone', face='happy')
    if pillow > 0:
        c.rect(900 + math.sin(t * 8) * 120, 600, 1000 + math.sin(t * 8) * 120, 670, (250, 250, 250), 4, r=20)
shot('11.5', [98, 99], pre=3.4, post=1.0, bg=L_erlan_room, fg=fg_11_5, cam=push(1.0, 1.05), tag="23:30", clock=CLK("00:30:00"), cnt=21,
     trans='whip', sfx=[('goal', 0.3, 1), ('goal', 1.4, 1), ('goal', 2.5, 1), ('laugh', 'L98', 2)])

def fg_11_6(c, t, T, S):
    run = lerp(-200, 1300, sg(t, 0, 2.0))
    char(c, 'aibek', run, 1000, 0.6, t * 2, watch=True, arms='up', face='cool' if t < 2 else 'surprised')
shot('11.6', [], dur=2.6, bg=lambda c: L_night_street(c, crowd=False), fg=fg_11_6, cam=push(1.0, 1.05), tag="23:58", clock=CLK("00:02:00"), cnt=21,
     sfx=[('steps', 0, 2), ('stop', 2.0, 1)])

# ===== 12. LAST WORD
def fg_12_1(c, t, T, S):
    char(c, 'aibek', 960, 1000, 0.6, t, watch=True, face='surprised', sweat=True)
shot('12.1', [100, 101], pre=0.8, post=0.4, bg=lambda c: L_night_street(c), fg=fg_12_1, cam=push(1.15, 1.0, 960, 620), tag="23:59",
     clock=CLK("00:01:00"), cnt=21, look='cold', sfx=[('heartbeat', 0, 8), ('tick', 0, 8)])

def fg_12_2(c, t, T, S):
    wall(c, (90, 80, 110), (70, 60, 70), pattern=False)
    c.rect(1000, 120, 1800, 820, (15, 20, 45), 8)
    glow(c, 1400, 470, 380, (130, 40, 60), 120)
    char(c, 'aibek', 1400, 900, 0.68, t, watch=True, face='cool', arms='hips', talk=S.sp(102))
    c.poly([(1330, 330), (1350, 270), (1375, 315), (1400, 260), (1425, 315), (1450, 270), (1470, 330)], (250, 200, 40), 5)
    char(c, 'aibek', 520, 940, 0.7, t, watch=True, face='sad', sweat=True)
    char(c, 'mama', 120, 940, 0.62, t, face='sad')
shot('12.2', [102], pre=0.4, post=0.4, fg=fg_12_2, cam=push(1.0, 1.08, 1100, 520), clock=CLK("00:00:40"), cnt=21, look='cold',
     sfx=[('choir_dark', 0, 6), ('tick', 0, 6)])

def fg_12_3(c, t, T, S):
    c.rect(0, 0, W, H, (20, 24, 50))
    char(c, 'aibek', 960, 1950, 2.0, t, face='think', sweat=True)
    faces = ['mama', 'erlan', 'dana', 'saule']
    i = min(3, int(t / 0.6))
    for j in range(i + 1):
        x = 300 + j * 440
        glow(c, x, 220, 120, (255, 220, 140), 80)
        char(c, faces[j], x, 220 + 700 * 0.32, 0.32, t, face='smile')
shot('12.3', [], dur=2.8, fg=fg_12_3, cam=push(1.0, 1.15, 960, 450), clock=CLK("00:00:15"), cnt=21, sfx=[('heartbeat', 0, 3)])

def fg_12_4(c, t, T, S):
    char(c, 'aibek', 960, 980, 0.75, t, watch=True, arms='up', face='cool', talk=S.sp(103))
    if S.sp(103):
        for k in range(3):
            r = ((t * 500) + k * 250) % 800
            c.ell(960, 600, r, r * 0.6, None, 6, outline=(255, 220, 120))
shot('12.4', [103], pre=0.3, post=0.2, bg=lambda c: L_night_street(c), fg=fg_12_4, cam=push(1.0, 1.1), clock=CLK("00:00:05"), cnt=22,
     sfx=[('magic', 'L103', 1)])

def fg_12_5(c, t, T, S):
    a = S.L(104)
    jump = sg(t, 0, 0.5)
    char(c, 'aibek', 960, 1000, 0.7, t, watch=True, face='surprised', arms='phone' if t > a[1] - 0.1 else 'up', talk=S.sp(104), sweat=True)
    cx = lerp(1700, 960, jump); cy = lerp(600, 1000 - 830 * 0.7 + 10, jump) - math.sin(jump * math.pi) * 200
    cat(c, cx, cy, 0.7, t, 'sit')
    if t > a[1]:
        c.rect(920, 1000 - 650 * 0.7, 1000, 1000 - 590 * 0.7, (246, 197, 154), 4)
        bubble(c, 1250, 380, "Мияу?", 46, (-1, 1), pop(t, a[1] + 0.2))
    rem = max(0, 3 - int(max(0, t - a[1])))
    if t > a[1]:
        big_timer(c, "00:00:0%d" % rem, 0.8, alarm=True, y=180)
shot('12.5', [104], pre=0.6, post=3.2, bg=lambda c: L_night_street(c), fg=fg_12_5, cam=push(1.0, 1.2, 960, 520),
     clock=lambda t: "00:00:0%d" % max(0, 3 - int(max(0, t - S_CUR.L(104)[1]))), cnt=22, look='cold', sfx=[('meow', 0.1, 1), ('heartbeat', 'L104+0.3', 3)])

def fg_12_6(c, t, T, S):
    k = sg(t, 0, 0.3)
    c.rect(0, 0, W, H, (255, 255, 255))
    if t > 0.3:
        magic_watch(c, 960, 540, 140, t)
        rnd = random.Random(1)
        for i in range(80):
            a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(200, 900)
            r = (t - 0.3) * v
            c.ell(960 + math.cos(a) * r, 540 + math.sin(a) * r + (t - 0.3) ** 2 * 300, 6, 6, (230, 180, 60))
shot('12.6', [], dur=2.0, fg=fg_12_6, cam=hold(1.0), clock=lambda t: "00:00:00", cnt=22, trans='flash', sfx=[('boom', 0.05, 1)])

def fg_12_7(c, t, T, S):
    rnd = random.Random(11)
    for i in range(14):
        x0 = 120 + i * 130
        x = x0 + (x0 - 960) * sg(t, 1.0, 4.0) * 1.5
        pedestrian(c, x, 900 + (i % 3) * 60, 0.48, t, 800 + i, walk=1 if t > 1 else 0, face='surprised' if t < 1.5 else 'smile',
                   talk=False)
    pedestrian(c, 500, 1000, 0.6, t, 901, face='surprised', arms='shrug')
    pedestrian(c, 1400, 1000, 0.6, t, 902, face='smile')
    char(c, 'aibek', 960, 1000, 0.6, t, face='happy')
shot('12.7', [105, 106], pre=0.8, post=0.6, bg=lambda c: L_night_street(c, crowd=False), fg=fg_12_7, cam=push(1.0, 1.05), tag="00:00 · ТҮН",
     hud=True, clock=None, cnt=None, sfx=[('murmur', 0, 4)])

def fg_12_8(c, t, T, S):
    a = S.L(108)[0]
    hug = sg(t, a, a + 1.0)
    char(c, 'mama', lerp(1250, 1050, hug), 920, 0.66, t, talk=S.sp(107) or S.sp(110), arms='hips' if t < a else 'down',
         face='smile' if t > S.L(110)[1] else ('surprised' if S.sp(110) else 'smile'))
    char(c, 'aibek', lerp(700, 880, hug), 920, 0.64, t, talk=S.sp(109) or S.sp(111), face='happy', arms='down')
shot('12.8', [107, 108, 109, 110, 111], pre=0.3, post=2.0, bg=lambda c: L_kitchen(c, 'night'), fg=fg_12_8, cam=push(1.0, 1.12, 960, 500), hud=True,
     clock=None, cnt=None, look='warm', trans='fade', sfx=[('dombra', 'L108', 8)])

# ===== 13. MORNING + TWIST
def fg_13_1(c, t, T, S):
    char(c, 'aibek', 600, 900, 0.62, t, pose='sit', face='happy', talk=S.sp(112))
    char(c, 'mama', 1100, 900, 0.64, t, talk=t < S.L(112)[0], face='smile' if t < S.L(112)[1] else 'happy')
    dance = S.L(112)[1] + 0.8 < t < S.L(112)[1] + 2.4
    cat(c, 1600, 880, 1.0, t, 'dance' if dance else 'sit', -1)
shot('13.1', [112], pre=3.0, post=2.8, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_13_1, cam=push(1.0, 1.05), tag="КЕЛЕСІ КҮН · 07:00", hud=True,
     clock=None, cnt=None, trans='fade', sfx=[('alarm', 0, 0.8), ('dance', 'L112+0.8', 1.6)])

def fg_13_2(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (30, 60, 120))
        c.rect(x, y + h - 110, x + w, y + h - 40, (200, 40, 40))
        c.text(x + w / 2, y + h - 75, "КӨРШІ ҚАЛАДА ОҒАШ ОҚИҒА", 34, path=FB)
        char(c, 'anchor', x + w * 0.5, y + h + 480, 1.2, t, talk=S.sp(113))
    tv(c, 560, 120, 800, 520, scr, live=True)
    char(c, 'aibek', 1500, 1060, 0.6, t, face='surprised' if t > 2 else 'smile', arms='down')
shot('13.2', [113], pre=0.3, post=0.6, bg=L_tv_room, fg=fg_13_2, cam=push(1.0, 1.08), hud=True, clock=None, cnt=None, sfx=[('news', 0, 1)])

def fg_13_3(c, t, T, S):
    c.rect(0, 0, W, H, (250, 225, 180))
    c.rect(0, 700, W, H, (170, 115, 70))
    c.d.chord([v * SSv for v in (560, 600, 1360, 820)], 0, 180, fill=(170, 60, 50), outline=OUT, width=6)
    char(c, 'aibek', 960, 1950, 2.0, t, face='surprised', arms='phone', phone=True)
shot('13.3', [114], pre=0.8, post=0.5, fg=fg_13_3, cam=push(1.0, 1.08), hud=True, clock=None, cnt=None, sfx=[('ring', 0, 1)])

def fg_13_4(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (15, 20, 40))
        sky_ = Canvas((0, 0, 0), size=(int(w), int(h)))
        c.rect(x, y + h * 0.6, x + w, y + h, (40, 40, 60))
        # silhouette boy from behind
        bx, by = x + w / 2, y + h - 20
        c.ell(bx, by - 360, 80, 80, (10, 10, 15))
        c.rect(bx - 60, by - 290, bx + 60, by - 100, (10, 10, 15), 0, r=20)
        c.rect(bx - 50, by - 110, bx + 50, by, (10, 10, 15))
        c.line([(bx + 60, by - 270), (bx + 140, by - 200)], (10, 10, 15), 26)
        glow(c, bx + 145, by - 195, 90, (255, 210, 90), 160)
        c.ell(bx + 145, by - 195, 18, 18, (255, 220, 120))
        if t > 1.0:
            c.text(x + w / 2, y + 90, "24:00:00", 90, fill=(255, 214, 40), stroke=5, path=FB)
    tv(c, 260, 80, 1400, 820, scr, live=True)
shot('13.4', [], dur=3.4, bg=lambda c: c.rect(0, 0, W, H, (30, 30, 40)), fg=fg_13_4, cam=push(1.0, 1.2, 960, 420), hud=True, clock=None, cnt=None,
     sfx=[('magic', 0.9, 1), ('tick', 0, 3)])

def fg_13_5(c, t, T, S):
    c.rays((40, 30, 90), (60, 45, 120), cx=960, cy=540, n=20, rot=t * 0.3)
    char(c, 'aibek', 960, 1950, 2.0, t, face='cool', talk=S.sp(115))
shot('13.5', [115, 116], pre=0.4, post=0.8, fg=fg_13_5, cam=push(1.0, 1.1, 960, 450), hud=True, clock=None, cnt=None, sfx=[('boom', 'L115+1.2', 1)])

def fg_cta(c, t, T, S):
    c.rays((220, 60, 60), (240, 90, 80), cx=960, cy=540, n=20, rot=t * 0.4)
    title_card(c, "Сен 24 сағат бойы не бұйырар едің?", pop(t, 0.2), 230, 80, (255, 255, 255))
    title_card(c, "КОММЕНТКЕ ЖАЗ!", pop(t, 1.0), 380, 100, (255, 214, 40))
    char(c, 'aibek', 960, 1140, 0.55, t, face='happy', arms='wave', watch=False)
    if t > 3:
        rule_card(c, "2-БӨЛІМ — ЖАҚЫНДА!", pop(t, 3), y=560)
shot('CTA', [117], pre=0.3, post=1.6, fg=fg_cta, cam=hold(1.0), hud=True, clock=None, cnt=None, trans='flash', sfx=[('pop', 0.2, 1), ('pop', 1.0, 1), ('pop', 3.0, 1)])

S_CUR = None
