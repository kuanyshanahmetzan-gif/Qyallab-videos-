"""Shot list for «Егер 24 сағат бойы бәрі саған бағынса ше?» — script v2 (stories/24-sagat-v2.md), 16:9."""
import math, random
from world import *
from shots import (L_kitchen, L_bedroom, L_street, L_road_side, L_bus_inside, L_shop_in, L_shop_out, L_classroom,
                   classroom_kids, L_schoolyard, L_corner, L_erlan_room, L_square, billboard_content, L_avenue, L_hill,
                   L_door, L_rays, L_tv_room, push, hold, CLK)

E = ease
def sg(t, a, b): return seg(t, a, b)

S_CUR = None
SHOTS = []
def shot(id, lines=(), pre=0.4, post=0.6, dur=None, bg=None, fg=None, cam=None, tag=None, clock=None, cnt=None,
         trans='cut', look=None, hud=True, sub=True, sfx=(), gap=0.35, alt=None, bgs=None, bgsel=None):
    SHOTS.append(dict(id=id, lines=list(lines), pre=pre, post=post, dur=dur, bg=bg, fg=fg, cam=cam, tag=tag,
                      clock=clock, cnt=cnt, trans=trans, look=look, hud=hud, sub=sub, sfx=list(sfx), gap=gap, alt=alt,
                      bgs=bgs, bgsel=bgsel))

def CNT(base, steps):
    """counter that steps up after the end of given lines: steps = [(line_id, value), ...]."""
    def f(t):
        v = base
        for lid, val in steps:
            if t > S_CUR.L(lid)[1] - 0.1: v = val
        return v
    return f

def FIX(s): return lambda t: s

def DOWN(sec, step=1.0, t0=0.0, floor=0):
    """countdown clock in seconds near midnight: 00:00:SS."""
    def f(t):
        v = max(floor, sec - int(max(0, t - t0) / step))
        return "00:00:%02d" % v
    return f

def SP(S, *ids):
    v = S.sp(ids[0])
    for i in ids:
        v = S.sp(i)
        if v: return v
    return v

# ---------------------------------------------------------------- new locations and props
def L_square_night(c, billboard_on=True, ad=False):
    sky(c, 'night')
    for i in range(40):
        r = random.Random(i)
        star(c, r.uniform(0, W), r.uniform(20, 380), r.uniform(2, 5), (255, 250, 220), 0)
    skyline(c, 560, (30, 35, 70), win=(255, 220, 120))
    building(c, 30, 720, 380, 440, (70, 75, 110), 7, lit=True, sign="ӘКІМДІК", sign_col=(40, 90, 160))
    building(c, 1510, 720, 380, 470, (80, 85, 120), 8, lit=True)
    c.rect(0, 720, W, H, (95, 95, 115))
    for x in range(0, W, 120):
        c.line([(x, 720), (x - 200, H)], (85, 85, 105), 3)
    for y in range(760, H, 60):
        c.line([(0, y), (W, y)], (85, 85, 105), 2)
    lamp(c, 470, 740, on=True); lamp(c, 1450, 740, on=True)
    if billboard_on:
        billboard(c, 1100, 160, 520, 260, billboard_content(c, 'ad' if ad else 'aibek'))
        glow(c, 1360, 290, 360, (120, 170, 255), 50)

def night_crowd(c, t, seed=5, gap=(760, 1160), rows=((800, 0.34), (860, 0.4), (930, 0.46), (1010, 0.52)), known=False, gold=False,
                spread=0.0, face='sad'):
    rnd = random.Random(seed)
    for row, (y, s) in enumerate(rows):
        n = 12 - row * 2
        for k in range(n):
            x0 = 60 + k * (1800 / max(1, n - 1)) + rnd.uniform(-25, 25)
            if gap[0] < x0 < gap[1] and row >= 1:
                continue
            x = x0 + (x0 - 960) * spread
            pedestrian(c, x, y + rnd.uniform(-6, 6), s, t * 0.3, rnd.randint(0, 999), face=face, obey=gold)
    if known:
        for who, x, kw in (('saule', 330, {}), ('aje', 520, {}), ('erlan', 1420, {}), ('dana', 1600, {}), ('mama', 1240, {})):
            char(c, who, x, 1040, 0.5, t, face='sad', **kw)

def bag_with_tag(c, x, y, s=1.0, tag_text=True):
    c.rect(x - 70 * s, y - 120 * s, x + 70 * s, y, (190, 150, 100), 5 * s, r=12 * s)
    c.d.arc([v * SSv for v in (x - 40 * s, y - 175 * s, x + 40 * s, y - 85 * s)], 180, 360, fill=OUT, width=int(7 * s * SSv))
    c.rect(x - 52 * s, y - 165 * s, x - 22 * s, y - 112 * s, (200, 60, 60), 3 * s, r=6 * s)     # thermos
    c.rect(x - 8 * s, y - 140 * s, x + 50 * s, y - 112 * s, (230, 190, 120), 3 * s, r=4 * s)    # baursak box
    if tag_text:
        c.line([(x + 30 * s, y - 165 * s), (x + 80 * s, y - 135 * s)], OUT, 3 * s)
        c.rect(x + 60 * s, y - 140 * s, x + 170 * s, y - 100 * s, (255, 252, 235), 3 * s, r=4 * s)
        c.text(x + 115 * s, y - 120 * s, "Нұрланға", 17 * s, fill=(40, 60, 160), path=FB)

def hospital(c, x, yg, w=560, h=520):
    c.rect(x, yg - h, x + w, yg, (235, 240, 245), 5)
    c.rect(x + w / 2 - 50, yg - h + 40, x + w / 2 + 50, yg - h + 140, (220, 50, 50), 0)
    c.rect(x + w / 2 - 50, yg - h + 40, x + w / 2 + 50, yg - h + 140, (255, 255, 255), 0)
    c.rect(x + w / 2 - 14, yg - h + 55, x + w / 2 + 14, yg - h + 125, (220, 50, 50))
    c.rect(x + w / 2 - 36, yg - h + 76, x + w / 2 + 36, yg - h + 104, (220, 50, 50))
    c.rect(x + 40, yg - h + 160, x + w - 40, yg - h + 210, (40, 120, 200), 4, r=6)
    c.text(x + w / 2, yg - h + 185, "АУРУХАНА", 32, path=FB)
    for r in range(2):
        for k in range(4):
            wx = x + 40 + k * (w - 80) / 4
            c.rect(wx + 10, yg - h + 240 + r * 120, wx + (w - 80) / 4 - 10, yg - h + 330 + r * 120, (170, 215, 240), 4)
    c.rect(x + w / 2 - 60, yg - 140, x + w / 2 + 60, yg, (150, 200, 230), 5)

def L_hospital_stop(c, kind='day'):
    sky(c, kind)
    if kind == 'day': sun(c, 1650, 150, 60)
    mountains(c, 560, (140, 170, 205) if kind == 'day' else (150, 110, 140))
    skyline(c, 640, (150, 175, 205) if kind == 'day' else (110, 90, 130), win=None if kind == 'day' else (255, 220, 120))
    hospital(c, 1200, 800)
    building(c, 60, 800, 420, 480, (235, 200, 160) if kind == 'day' else (150, 120, 110), 3, lit=kind != 'day')
    sidewalk(c, 800, 870); road(c, 870, 1080)
    c.rect(560, 560, 572, 860, (80, 90, 100), 3)
    c.rect(480, 510, 660, 570, (40, 120, 200), 4, r=8)
    c.text(570, 540, "АУРУХАНА", 26, path=FB)
    c.rect(640, 660, 1000, 680, (60, 70, 80), 3)
    c.rect(650, 680, 660, 860, (60, 70, 80)); c.rect(980, 680, 990, 860, (60, 70, 80))
    c.rect(660, 680, 980, 860, (200, 230, 245) if kind == 'day' else (150, 160, 190))
    bench(c, 820, 860)
    lamp(c, 1100, 870, on=kind != 'day')

def abacus(c, x, y, s=1.0):
    c.rect(x - 110 * s, y - 80 * s, x + 110 * s, y + 80 * s, (150, 95, 50), 6 * s, r=8 * s)
    c.rect(x - 92 * s, y - 62 * s, x + 92 * s, y + 62 * s, (240, 225, 190))
    for r in range(5):
        yy = y - 48 * s + r * 24 * s
        c.line([(x - 92 * s, yy), (x + 92 * s, yy)], (120, 90, 60), 3 * s)
        for k in range(6):
            c.ell(x - 70 * s + k * 18 * s + (40 * s if k > 2 else 0), yy, 8 * s, 9 * s, [(200, 60, 50), (240, 200, 60)][k % 2], 2 * s)
    c.line([(x + 110 * s, y - 60 * s), (x + 140 * s, y + 20 * s)], (200, 60, 50), 4 * s)
    for k in range(4):
        c.line([(x + 140 * s, y + 20 * s), (x + 130 * s + k * 8 * s, y + 60 * s)], (200, 60, 50), 3 * s)

def photo_frame(c, x, y, s=1.0):
    c.rect(x - 130 * s, y - 100 * s, x + 130 * s, y + 100 * s, (150, 100, 60), 8 * s, r=4 * s)
    c.rect(x - 110 * s, y - 80 * s, x + 110 * s, y + 80 * s, (225, 205, 165))
    # young couple cutting a ribbon
    for dx, hair in ((-45, (40, 30, 25)), (45, (30, 25, 20))):
        c.ell(x + dx * s, y - 25 * s, 18 * s, 18 * s, (230, 190, 150), 2 * s)
        c.d.chord([v * SSv for v in (x + (dx - 18) * s, y - 45 * s, x + (dx + 18) * s, y - 20 * s)], 180, 360, fill=hair)
        c.rect(x + (dx - 22) * s, y - 6 * s, x + (dx + 22) * s, y + 60 * s, (170, 140, 110) if dx < 0 else (110, 120, 150), 2 * s)
    c.line([(x - 100 * s, y + 20 * s), (x + 100 * s, y + 20 * s)], (220, 50, 50), 5 * s)
    c.text(x, y + 72 * s, "1998", 16 * s, fill=(110, 80, 50), path=FB)

def money_box(c, x, y, s=1.0):
    c.rect(x - 90 * s, y - 110 * s, x + 90 * s, y, (240, 200, 90), 5 * s, r=8 * s)
    c.rect(x - 30 * s, y - 112 * s, x + 30 * s, y - 100 * s, OUT)
    c.text(x, y - 60 * s, "ПРИСТАВКАҒА", 20 * s, fill=(150, 60, 30), path=FB)

def note_card(c, lines, k=1.0, y=520, col=(255, 248, 200)):
    if k <= 0.01: return
    w, h = 980 * k, (150 + 110 * len(lines)) * k
    c.rect(W / 2 - w / 2 + 12, y - h / 2 + 14, W / 2 + w / 2 + 12, y + h / 2 + 14, (0, 0, 0), 0, r=10)
    c.rect(W / 2 - w / 2, y - h / 2, W / 2 + w / 2, y + h / 2, col, 6, r=10)
    for i in range(int(h / 60)):
        yy = y - h / 2 + 50 + i * 60
        if yy < y + h / 2 - 20:
            c.line([(W / 2 - w / 2 + 40, yy), (W / 2 + w / 2 - 40, yy)], (200, 210, 235), 2)
    if k > 0.8:
        y0 = y - (len(lines) - 1) * 55
        for i, ln in enumerate(lines):
            c.text(W / 2, y0 + i * 110, ln, 66, fill=(90, 60, 180) if '♥' not in ln else (220, 60, 80), path=FB)

def crown(c, x, y, s=1.0):
    c.poly([(x - 70 * s, y), (x - 80 * s, y - 70 * s), (x - 40 * s, y - 30 * s), (x, y - 90 * s), (x + 40 * s, y - 30 * s),
            (x + 80 * s, y - 70 * s), (x + 70 * s, y)], (250, 200, 40), 5 * s)
    for dx in (-40, 0, 40):
        c.ell(x + dx * s, y - 14 * s, 9 * s, 9 * s, (220, 50, 60), 2 * s)

def gold_wave(c, k, cx=960, cy=540, n=3, col=(255, 215, 90)):
    for i in range(n):
        r = (k * 1.4 - i * 0.18) * 1500
        if 0 < r < 2400:
            c.ell(cx, cy, r, r * 0.62, None, 10, outline=col)
            glow(c, cx, cy, r * 0.3, col, 25)

def monitor(c, x, y, t, w=360, h=220):
    c.rect(x, y, x + w, y + h, (30, 35, 40), 6, r=10)
    c.rect(x + 14, y + 14, x + w - 14, y + h - 14, (10, 20, 15))
    pts = []
    for i in range(60):
        px = x + 20 + i * (w - 40) / 59
        ph = (i / 59 * 3 + t * 1.5) % 1.0
        py = y + h / 2
        if 0.45 < ph < 0.5: py -= 70
        elif 0.5 < ph < 0.55: py += 40
        pts.append((px, py))
    c.line(pts, (60, 240, 120), 4)
    c.text(x + w - 60, y + 40, "%d" % (118 + int(t * 3) % 9), 32, fill=(60, 240, 120), path=FB)

def L_amb_inside(c):
    c.rect(0, 0, W, H, (225, 235, 240))
    c.rect(0, 0, W, 120, (200, 215, 225))
    for x in range(100, W, 300):
        c.rect(x, 20, x + 160, 90, (250, 250, 230), 3, r=8)
    c.rect(0, 860, W, H, (150, 160, 170))
    c.rect(1500, 140, 1900, 520, (190, 205, 215), 5)        # cabinet
    for r in range(3):
        c.line([(1500, 140 + r * 126), (1900, 140 + r * 126)], OUT, 4)
    c.rect(300, 700, 1300, 760, (240, 240, 245), 5, r=20)     # stretcher
    c.rect(340, 760, 360, 860, (120, 120, 130)); c.rect(1240, 760, 1260, 860, (120, 120, 130))

def L_river(c):
    sky(c, 'day'); sun(c, 1500, 160, 60); clouds(c, 0, 140, 4, seed=12)
    mountains(c, 520, (150, 170, 190), snow=True, seed=7)
    c.rect(0, 600, W, 760, (120, 160, 90), 0)
    c.rect(0, 760, W, 900, (110, 170, 210), 5)
    for k in range(8):
        c.line([(100 + k * 230, 800 + (k % 2) * 40), (200 + k * 230, 800 + (k % 2) * 40)], (220, 240, 250), 4)
    c.rect(0, 900, W, H, (150, 180, 100))
    for k, x in enumerate((180, 420, 1700)):
        tree(c, x, 640, 0.9, 0, seed=k + 3)
    # small village houses far
    for k in range(4):
        x = 700 + k * 180
        c.rect(x, 560, x + 120, 620, (230, 215, 190), 3)
        c.poly([(x - 10, 560), (x + 60, 520), (x + 130, 560)], (170, 80, 60), 3)

def L_dana_porch(c):
    sky(c, 'night')
    c.rect(0, 140, W, 900, (205, 185, 160), 5)
    ornament_band(c, 0, W, 170)
    c.rect(1180, 360, 1520, 900, (120, 80, 60), 6, r=10)
    c.ell(1480, 640, 12, 12, (250, 210, 80), 3)
    for x in (180, 640):
        c.rect(x, 330, x + 320, 600, (255, 220, 120), 6)
        c.line([(x + 160, 330), (x + 160, 600)], OUT, 5)
    c.rect(0, 900, W, H, (170, 160, 150))
    lamp(c, 1650, 900, on=True)
    bench(c, 560, 900, 1.5)

def L_hall(c):
    wall(c, (235, 215, 185), (170, 120, 85))
    c.rect(1350, 200, 1650, 880, (150, 100, 70), 6, r=8)     # front door
    c.ell(1610, 560, 12, 12, (250, 210, 80), 3)
    c.rect(200, 360, 520, 620, (40, 40, 50), 6, r=8)          # tv off
    c.rect(1000, 250, 1200, 420, (210, 235, 250), 5)          # mirror
    c.rect(560, 700, 900, 880, (130, 90, 60), 5)              # shoe cabinet

def L_city_window(c, billboard_lit=True):
    c.rect(0, 0, W, H, (240, 220, 190))
    c.rect(300, 120, 1620, 840, (20, 25, 60), 10)
    sk = 120
    c.rect(310, 130, 1610, 830, (25, 30, 70))
    for i in range(30):
        r = random.Random(i + 50)
        star(c, r.uniform(330, 1590), r.uniform(150, 420), r.uniform(2, 4), (255, 250, 220), 0)
    skyline(c, 700, (40, 45, 90), win=(255, 220, 120))
    c.rect(0, 0, 300, H, (240, 220, 190)); c.rect(1620, 0, W, H, (240, 220, 190))
    c.rect(0, 840, W, H, (240, 220, 190))
    c.rect(300, 120, 1620, 840, None, 10)
    c.line([(960, 120), (960, 840)], OUT, 10)
    if billboard_lit:
        c.rect(1120, 470, 1320, 570, (90, 180, 230), 4)
        glow(c, 1220, 520, 200, (120, 170, 255), 90)
        c.text(1220, 520, "АЙБЕК", 30, fill=(255, 220, 40), stroke=2, path=FB)
    c.rect(280, 840, 1640, 880, (200, 170, 140), 5)

def L_black(c): c.rect(0, 0, W, H, (8, 8, 14))

def panel_bg(fn):
    return fn

# ================================================================= 1. COLD OPEN (00:00:10, counter 23)
def fg_1_1(c, t, T, S):
    fountain(c, 960, 860, 0, frozen=False, s=0.8)
    night_crowd(c, t, seed=5)
    char(c, 'aibek', 960, 900, 0.46, t, watch=True, face='surprised', sweat=True)
    glow(c, 960 + 106 * 0.46, 900 - 240 * 0.46, 50, (255, 210, 90), 90)
shot('1.1', [0], pre=1.2, post=0.8, bg=lambda c: L_square_night(c), fg=fg_1_1,
     cam=lambda t, T: (lerp(1.0, 1.22, E(t / T)), 960, lerp(420, 640, E(t / T))),
     clock=FIX("00:00:10"), cnt=23, look='cold', trans='fade', sfx=[('heartbeat', 0, 6), ('tick', 0, 6)])

def fg_1_2(c, t, T, S):
    c.rect(0, 0, W, H, (20, 24, 50))
    glow(c, 960, 500, 600, (80, 70, 120), 120)
    char(c, 'aibek', 700, 1950, 2.0, t, face='surprised', sweat=True)
    magic_watch(c, 1450, 560, 170, t, num="00:00:10")
shot('1.2', [], dur=3.0, fg=fg_1_2, cam=lambda t, T: (lerp(1.25, 1.0, E(t / T)), lerp(1400, 960, E(t / T)), 560), clock=FIX("00:00:10"), cnt=23,
     sfx=[('tick', 0, 3), ('heartbeat', 0, 3)])

# flash-forward montage: 4 grey frames with gold sparks
def ff_amb(c):
    L_avenue(c)
    for lane, y in enumerate([800, 920, 1060]):
        for k in range(7):
            x = 100 + k * 290 + lane * 60
            if lane == 1 and k == 3: ambulance(c, x, y, 1.0, 0)
            else: car(c, x, y, CAR_COLS[(k + lane) % 6], 1.0)
def ff_mama(c):
    L_kitchen(c, 'sunset')
    char(c, 'mama', 980, 900, 0.7, 0, pose='sit', face='sad', tears=True, ring=True)
    table(c, 980, 880)
def ff_erlan(c):
    L_erlan_room(c)
    tv(c, 760, 300, 400, 230, lambda x, y, w, h: (c.rect(x, y, x + w, y + h, (50, 150, 70)),
                                                   c.text(x + w / 2, y + h / 2, "20 : 0", 70, fill=(255, 214, 40), stroke=4, path=FB)))
    char(c, 'erlan', 960, 940, 0.66, 0, pose='sit', face='sad', tears=True, ring=True)
def ff_dana(c):
    L_corner(c)
    char(c, 'dana', 960, 980, 0.8, 0, face='sad', ring=True)
FF = [ff_amb, ff_mama, ff_erlan, ff_dana]
def fg_1_3(c, t, T, S):
    rnd = random.Random(int(t * 8))
    for i in range(26):
        x = rnd.uniform(0, W); y = rnd.uniform(0, H)
        if x < 120 or x > W - 120 or y < 100 or y > H - 100:
            star(c, x, y, rnd.uniform(6, 14), (255, 215, 90), t)
shot('1.3', [1], pre=0.6, post=0.8, fg=fg_1_3, bgs=FF, bgsel=lambda t, T: min(3, int(t / (T / 4))), cam=push(1.02, 1.1),
     clock=FIX("00:00:10"), cnt=23, look='desat', trans='flash',
     sfx=[('heartbeat', 0, 0.5), ('heartbeat', 1.7, 0.5), ('heartbeat', 3.4, 0.5), ('heartbeat', 5.1, 0.5)])

def fg_1_4(c, t, T, S):
    gold = sg(t, 0, T)
    c.rect(0, 0, W, H, mix((25, 28, 60), (120, 90, 30), gold))
    glow(c, 960, 520, 700, (255, 200, 80), int(40 + 100 * gold))
    char(c, 'aibek', 960, 1950, 2.0, t, face='surprised', sweat=True, talk=S.sp(2), tears=t > 2.5)
shot('1.4', [2], pre=0.5, post=1.6, fg=fg_1_4,
     cam=lambda t, T: (1.05 + 0.08 * E(t / T), 960 + math.sin(t * 0.8) * 30, 450), clock=DOWN(9, 1.0, 0.5, 7), cnt=23,
     sfx=[('tick', 0, 4.5), ('heartbeat', 0, 4.5)])

def fg_1_5(c, t, T, S):
    c.rect(0, 0, W, H, (5, 5, 10))
    if t > 1.2:
        L_rays(c, (40, 30, 90), (55, 42, 115))
        title_card(c, "ЕГЕР 24 САҒАТ БОЙЫ", pop(t, 1.3, 0.35), 380, 110, (255, 214, 40))
        title_card(c, "БӘРІ САҒАН БАҒЫНСА ШЕ?", pop(t, 1.6, 0.35), 520, 110)
        magic_watch(c, 960, 760, 70 * pop(t, 2.0, 0.3) + 1, t)
    if t > 2.6:
        tag(c, "24 САҒАТ БҰРЫН", 760, 960, pop(t, 2.6, 0.3))
shot('1.5', [], dur=5.0, fg=fg_1_5, cam=hold(1.0), hud=False, sfx=[('tick', 0, 0.3), ('boom', 1.2, 1.5), ('pop', 2.6, 1)])

# ================================================================= 2. NOBODY LISTENS (no timer yet)
NAG = ["Ыдысты жу!", "Сабағың қайда?", "Түн ортасы болды!", "Телефоныңды қой!"]
def fg_2_1(c, t, T, S):
    char(c, 'aibek', 600, 900, 0.62, t, pose='sit', arms='phone', phone=True, face='sad', talk=S.sp(4))
    char(c, 'mama', 1350 + math.sin(t * 0.8) * 60, 900, 0.64, t, talk=S.sp(3), arms='hips' if S.sp(3) else 'down', face='smile')
    a, b = S.L(3)
    # each sentence becomes a paper sheet that lands on Aibek's head and piles up
    for i, p in enumerate(NAG):
        tt = a + i * (b - a) / 4
        if t > tt:
            k = sg(t, tt, tt + 0.6)
            x = lerp(1250, 600, k); y = lerp(300, 380 - i * 46, k)
            c.rect(x - 170, y - 24, x + 170, y + 24, (255, 252, 235), 4, r=4)
            c.text(x, y, p, 30, fill=(40, 60, 160), path=FB)
shot('2.1', [3, 4, 5], pre=0.4, post=0.6, bg=lambda c: L_kitchen(c, 'night'), fg=fg_2_1, cam=push(1.0, 1.06, 880, 520),
     tag="24 САҒАТ БҰРЫН · 23:30", trans='fade', sfx=[('steps', 0, 1)])

def fg_2_2(c, t, T, S):
    c.rect(0, 0, W, H, (40, 70, 110))
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (50, 150, 70))
        c.line([(x + w / 2, y), (x + w / 2, y + h)], (240, 240, 240), 4)
        c.ell(x + w / 2, y + h / 2, 70, 70, None, 4, outline=(240, 240, 240))
        c.rect(x + w / 2 - 190, y + 20, x + w / 2 + 190, y + 100, (20, 20, 30), 0, r=12)
        c.text(x + w / 2, y + 60, "АЙБЕК 0 : 15 ЕРЛАН", 32, fill=(255, 214, 40), path=FB)
        bx = x + w / 2 + math.sin(t * 5) * 200; by = y + h / 2 + math.cos(t * 4) * 100
        c.ell(bx, by, 18, 18, (255, 255, 255), 3)
    phone_big(c, 960, 540, 1100, 620, scr)
shot('2.2', [6], pre=0.4, post=1.4, fg=fg_2_2, cam=push(1.05, 1.0), sfx=[('wahwah', 'L6+0.2', 1.6)])

def fg_2_3(c, t, T, S):
    # top shot: Aibek lying on the bed, staring at the ceiling
    c.rect(0, 0, W, H, (150, 175, 210))
    c.rect(360, 160, 1560, 920, (90, 120, 190), 8, r=30)
    c.rect(420, 220, 760, 420, (250, 250, 250), 5, r=40)
    c.rect(800, 300, 1500, 860, (240, 200, 120), 5, r=20)
    c.aibek_rot(1000, 560, 0.62, 90, t, face='sad')
    c.rect(450, 240, 560, 300, (30, 30, 36), 3, r=10)
shot('2.3', [7], pre=0.6, post=2.0, fg=fg_2_3, cam=lambda t, T: (1.0 + 0.12 * E(t / T), 700, 420), look='cold', sfx=[('wind', 0, 7)])

def fg_2_4(c, t, T, S):
    x = lerp(1900, 1350, sg(t, 0.4, 1.6))
    char(c, 'ata', x, 900, 0.64, t, talk=S.sp(8), arms='wave' if t < 1.8 else 'down')
    char(c, 'aibek', 650, 900, 0.62, t, face='surprised' if t < 2 else 'smile')
shot('2.4', [8], pre=1.7, post=0.4, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_4, cam=hold(1.0), sfx=[('knock', 0.1, 1)])

def fg_2_4b(c, t, T, S):
    c.rect(0, 0, W, H, (60, 40, 30))
    k = sg(t, 0.2, 1.4)
    glow(c, 960, 540, 520, (255, 200, 90), int(90 * k))
    # cloth unwrapping
    c.poly([(520, 660), (1400, 660), (1320, 800), (600, 800)], (170, 60, 50), 6)
    for i in range(4):
        a = (1 - k) * 0.9
        cx, cy = 960, 600
        dx = [-1, 1, -1, 1][i]; dy = [-1, -1, 1, 1][i]
        c.poly([(cx, cy), (cx + dx * (180 + 200 * k), cy + dy * 60 * (1 - k) - 120 * a), (cx + dx * 120, cy + dy * 140 * k)], (190, 80, 60), 4)
    magic_watch(c, 960, 560, 115, t, glow_on=k > 0.4)
    for i in range(10):
        a = t * 1.5 + i
        star(c, 960 + math.cos(a) * (220 + i * 15), 540 + math.sin(a * 1.3) * 190, 10 + (i % 3) * 4, (255, 230, 120), t)
shot('2.4b', [9], pre=1.0, post=0.4, fg=fg_2_4b, cam=push(1.0, 1.15), sfx=[('magic', 0.6, 1.2)])

def fg_2_4c(c, t, T, S):
    char(c, 'aibek', 700, 960, 0.75, t, face='think' if S.sp(10) else 'surprised', talk=S.sp(10), watch=False)
    char(c, 'ata', 1250, 960, 0.75, t, talk=S.sp(11), arms='down')
    magic_watch(c, 1250 - 106 * 0.75, 960 - 262 * 0.75 - 20, 34, t)
shot('2.4c', [10, 11], pre=0.3, post=0.3, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_4c, cam=push(1.05, 1.12, 960, 520))

RULES = ["1. Тек анық айтылған бұйрық", "2. Адамға да, қалаға да, жаңбырға да", "3. Жаңа бұйрыққа дейін күшінде",
         "4. Соңғы бұйрық — мәңгілік"]
def rule_paper(c, i, k, x, y):
    if k <= 0.01: return
    text = RULES[i]
    w = (c.tw(text, 46, FB) + 110) * k; h = 104 * k
    red = i == 3
    c.rect(x - w / 2 + 8, y - h / 2 + 10, x + w / 2 + 8, y + h / 2 + 10, (0, 0, 0), 0, r=8)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (255, 225, 220) if red else (250, 238, 205), 6, r=8)
    c.rect(x - w / 2 + 10, y - h / 2 + 10, x + w / 2 - 10, y + h / 2 - 10, None, 3, outline=(220, 60, 50) if red else (210, 160, 50))
    if k > 0.6:
        c.text(x, y + 2, text, 46 * k, fill=(170, 30, 30) if red else (120, 70, 20), path=FB)
def fg_2_5(c, t, T, S):
    c.rect(0, 0, W, H, (40, 32, 52))
    glow(c, 380, 560, 520, (140, 100, 60), 110)
    char(c, 'ata', 380, 1950, 2.0, t, talk=SP(S, 12, 13, 14, 15))
    for i, lid in enumerate((12, 13, 14, 15)):
        a = S.L(lid)[0] + 0.5
        if t > a:
            rule_paper(c, i, pop(t, a, 0.35), 1250, 250 + i * 170)
    if t > S.L(15)[0] + 0.5:
        glow(c, 1250, 760, 420, (255, 60, 40), int(60 + 40 * math.sin(t * 5)))
shot('2.5', [12, 13, 14, 15], pre=0.3, post=0.6, fg=fg_2_5, cam=push(1.0, 1.04, 1000, 540),
     sfx=[('stamp', 'L12+0.5', 1), ('stamp', 'L13+0.5', 1), ('stamp', 'L14+0.5', 1), ('boom', 'L15+0.5', 1)])

def fg_2_5b(c, t, T, S):
    char(c, 'aibek', 700, 960, 0.75, t, face='happy' if S.sp(16) else 'think', talk=S.sp(16), arms='up' if S.sp(16) else 'down',
         watch=True)
    char(c, 'ata', 1250, 960, 0.75, t, talk=S.sp(17), arms='down')
shot('2.5b', [16, 17], pre=0.3, post=0.8, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_5b, cam=push(1.0, 1.08))

def fg_2_6(c, t, T, S):
    wake = 2.2
    wall_clock(c, 1720, 560, 23 if t < wake else 0, 59 if t < wake else 0, 80)
    c.rect(1600, 670, 1840, 720, (30, 30, 40), 3, r=10)
    c.text(1720, 695, "23:59:59" if t < wake else "00:00:00", 30, fill=(255, 214, 40), path=FB)
    k = sg(t, wake, wake + 1.5)
    char(c, 'aibek', 760, 900, 0.68, t, face='surprised' if t > wake else 'cool', arms='up' if k > 0.3 else 'down', watch=True)
    if k > 0:
        gold_wave(c, k, 820, 560)
    if t > wake + 0.6:
        big_timer(c, "24:00:00", pop(t, wake + 0.6, 0.3), y=230)
shot('2.6', [18], pre=4.4, post=0.8, bg=lambda c: L_bedroom(c, 'night'), fg=fg_2_6, cam=push(1.0, 1.1, 900, 540),
     clock=lambda t: None if t < 2.8 else "24:00:00", cnt=lambda t: None if t < 2.8 else 0,
     sfx=[('tick', 0, 2.2), ('boom', 2.2, 1.5), ('magic', 2.3, 1), ('tick', 3.2, 6)])

# ================================================================= 3. FIRST COMMANDS (07:00, 17:00:00)
def fg_3_1(c, t, T, S):
    stop = S.L(19)[1]
    c.rect(0, 0, W, H, (200, 225, 245))
    window(c, 1300, 120, 460, 360, 'morning', curtain=(80, 120, 200))
    c.rect(0, 760, W, H, (150, 105, 70), 5)       # bedside table top (table-level shot)
    ring = t < stop
    alarm_clock(c, 1250, 620, 1.7, t, ringing=ring)
    if t > stop:
        obey_fx(c, 1250, 620 + 690 * 0.25, 0.25, t)  # little gold flash on the clock
        c.line([(1250, 620), (1250 - 10, 640)], OUT, 6)
    char(c, 'aibek', 460, 1250, 1.2, t, pose='sit', face='sleep' if t < S.L(20)[0] else 'surprised', talk=SP(S, 19, 20), watch=True)
shot('3.1', [19, 20], pre=1.4, post=0.6, fg=fg_3_1, cam=push(1.0, 1.06), tag="07:00 · ҮЙ", clock=CLK("17:00:00"), cnt=CNT(0, [(19, 1)]),
     trans='fade', sfx=[('alarm', 0, 'L19+1.0'), ('obey', 'L19+1.0', 1), ('dombra', 'L20', 4)])

def fg_3_2(c, t, T, S):
    yes = S.L(22)[1]
    char(c, 'aibek', 600, 900, 0.62, t, pose='sit', watch=True, face='surprised' if yes < t < S.L(24)[0] else ('happy' if t > S.L(24)[0] else 'think'),
         talk=SP(S, 22, 24), arms='point' if S.sp(22) else ('up' if S.sp(24) else 'down'))
    serve = sg(t, S.L(24)[1], S.L(24)[1] + 1.0)
    mx = lerp(1300, 900, serve) if serve > 0 else 1300
    char(c, 'mama', mx, 900, 0.64, t, talk=SP(S, 21, 23), arms='hips' if S.sp(21) else 'down',
         obey=(yes < t < yes + 0.8) or (S.L(24)[1] < t < S.L(24)[1] + 0.8))
    if serve > 0:
        icecream_bowl(c, mx - 90 if serve < 1 else 700, 640 if serve < 1 else 650, 0.7)
shot('3.2', [21, 22, 23, 24], pre=0.4, post=1.4, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_3_2, cam=push(1.0, 1.05), tag="07:10 · АС ҮЙ",
     clock=CLK("16:50:00"), cnt=CNT(1, [(22, 2), (24, 3)]), sfx=[('magic', 'L22', 1), ('magic', 'L24', 1)])

def fg_3_3(c, t, T, S):
    a = S.L(26)[1]
    char(c, 'aibek', 650, 900, 0.62, t, pose='sit', watch=True, face='sad' if S.sp(26) else 'think', talk=S.sp(26),
         arms='point' if S.sp(26) else 'down')
    icecream_bowl(c, 760, 650, 0.7, 3)
    silenced = t > a
    char(c, 'mama', 1050, 900, 0.64, t, pose='sit', talk=S.sp(25), obey=a < t < a + 0.8, ring=t > a + 0.8,
         face='surprised' if a + 0.6 < t < a + 1.8 else ('sad' if silenced else 'think'),
         arms='think' if S.sp(25) else 'down')
    if a + 0.6 < t < a + 1.8:
        bubble(c, 1240, 330, "...", 60, (-1, 1), pop(t, a + 0.6, 0.3))
shot('3.3', [25, 26, 27], pre=0.3, post=1.0, gap=0.6, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_3_3,
     cam=lambda t, T: (lerp(1.0, 1.3, sg(t, S_CUR.L(26)[1] + 0.6, S_CUR.L(26)[1] + 1.6)), lerp(860, 1050, sg(t, S_CUR.L(26)[1] + 0.6, S_CUR.L(26)[1] + 1.6)), 480),
     clock=CLK("16:45:00"), cnt=CNT(3, [(26, 4)]), sfx=[('magic', 'L26', 1)])

def fg_3_4(c, t, T, S):
    char(c, 'aibek', 520, 900, 0.62, t, watch=True, face='happy' if t > S.L(28)[1] else 'cool', talk=S.sp(28),
         arms='point' if S.sp(28) else ('up' if t > S.L(28)[1] + 1 else 'down'))
    dancing = t > S.L(28)[1]
    cat(c, 1350, 900, 1.3, t, 'dance' if dancing else 'sit', -1)
    if dancing:
        for i in range(4):
            a = t * 2 + i * 1.6
            c.text(1350 + math.cos(a) * 260, 520 + math.sin(a * 1.4) * 120, "♪", 60, fill=(255, 214, 40), stroke=4, path=FB)
shot('3.4', [28, 29], pre=0.3, post=1.0, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_3_4, cam=push(1.0, 1.04),
     clock=CLK("16:40:00"), cnt=CNT(4, [(28, 5)]), sfx=[('magic', 'L28', 1), ('dance', 'L28+0.3', 6), ('laugh', 'L28+1.0', 2)])

# ================================================================= 4. RAIN & BUS (08:30, 15:30:00)
RAIN = [(random.Random(i).uniform(0, W), random.Random(i * 7).uniform(0, H)) for i in range(220)]
def fg_4_1(c, t, T, S):
    a = S.L(30)[1]
    frozen_t = a + 0.2
    sunny = sg(t, a + 1.6, a + 3.0)
    if sunny > 0:
        c.img.paste(Image.blend(c.img, S.alt_bg(), sunny), (0, 0)); c.d = ImageDraw.Draw(c.img)
    for i in range(3):
        pedestrian(c, 200 + i * 560, 860, 0.5, t, 30 + i, walk=1 if t < frozen_t else 0,
                   face='surprised' if t > a + 1.2 else 'smile', arms='up' if sunny > 0.4 else 'down')
    pride = t > S.L(31)[0]
    char(c, 'aibek', 980, 860, 0.62, t, watch=True, face='cool' if pride or t < a else 'surprised', talk=SP(S, 30, 31),
         arms='point' if S.sp(30) else ('hips' if pride else 'down'))
    if sunny < 0.95:
        for i, (rx, ry) in enumerate(RAIN):
            if t < frozen_t:
                y = (ry + t * 1400) % H; x = rx - (t * 200) % 120
                c.line([(x, y), (x - 8, y + 34)], (200, 220, 245), 3)
            else:
                up = max(0, t - (a + 0.9)) * 1800
                y = (ry + frozen_t * 1400) % H - up; x = rx - (frozen_t * 200) % 120
                if y > -20:
                    c.ell(x, y, 5, 7, (210, 230, 250), 2, outline=(140, 170, 210))
    if t > a + 1.6:
        glow(c, 1650, 160, 300 * sunny, (255, 230, 140), 140)
shot('4.1', [30, 31], pre=1.2, post=0.8, gap=1.8, bg=lambda c: L_street(c, 'gray'), fg=fg_4_1, cam=push(1.0, 1.08, 960, 520),
     tag="08:30 · КӨШЕ", clock=CLK("15:30:00"), cnt=CNT(5, [(30, 6)]), trans='whip',
     sfx=[('rain', 0, 'L30+0.2'), ('freeze', 'L30+0.2', 1), ('magic', 'L30+0.1', 1), ('choir', 'L30+1.6', 1.5)], alt=lambda c: L_street(c, 'day'))

def fg_4_2(c, t, T, S):
    k = sg(t, 0, 1.2)
    bx = lerp(2500, 1450, E(k))
    char(c, 'aibek', 900, 860, 0.6, t, watch=True, talk=S.sp(32), arms='point' if S.sp(32) else 'down', face='cool')
    bus(c, bx, 1050, 0.95, t, label="24")
    c.rect(bx - 380, 1050 - 238, bx + 120, 1050 - 202, (30, 30, 40), 3, r=6)
    c.text(bx - 130, 1050 - 220, "№24 · ОРТАЛЫҚ — АУРУХАНА", 22, fill=(255, 200, 60), path=FB)
    dx, dy = bx + 360, 1050 - 150
    c.ell(dx, dy, 24, 24, (230, 190, 150), 3)
    c.d.chord([v * SSv for v in (dx - 26, dy - 30, dx + 26, dy - 2)], 180, 360, fill=(110, 140, 90))
    if S.L(32)[1] < t < S.L(32)[1] + 0.9:
        for x in (-8, 8):
            glow(c, dx + x, dy - 2, 16, (255, 210, 60), 200); star(c, dx + x, dy - 2, 7, (255, 225, 80), t * 3)
    if S.sp(33):
        bubble(c, dx - 40, dy - 170, "Құп болады!", 34, (1, 1), 1.0)
shot('4.2', [32, 33], pre=1.3, post=0.6, bg=lambda c: L_street(c, 'day', stop=True), fg=fg_4_2, cam=push(1.0, 1.06, 1100, 560),
     tag="08:40 · АЯЛДАМА", clock=CLK("15:20:00"), cnt=CNT(6, [(32, 7)]), sfx=[('bus', 0, 2), ('magic', 'L32', 1)])

def fg_4_3(c, t, T, S):
    for k in range(4):
        x = 80 + k * 470 - (t * 1400) % 470
        c.rect(x + 40, 160, x + 340, 440, (150, 190, 220))
        c.rect(x + 120, 300, x + 132, 440, (80, 90, 100), 2)
        c.rect(x + 80, 270, x + 172, 310, (40, 120, 200), 2, r=4)
    pedestrian(c, 1350, 900, 0.62, t, 71, face='surprised' if S.sp(34) else 'sad', arms='shrug' if S.sp(34) else 'down', talk=S.sp(34))
    char(c, 'aibek', 600, 900, 0.62, t, watch=True, pose='sit', face='cool', arms='phone', phone=True)
    pedestrian(c, 960, 900, 0.58, t, 72, pose='sit')
shot('4.3', [34], pre=0.5, post=0.6, bg=L_bus_inside, fg=fg_4_3, cam=push(1.0, 1.05), clock=CLK("15:10:00"), cnt=7, trans='whip',
     sfx=[('engine', 0, 5), ('whoosh', 0.4, 1)])

def fg_4_4(c, t, T, S):
    pass_t = 3.2
    bx = lerp(-700, 2700, sg(t, pass_t, pass_t + 1.6))
    aje_x = 820
    arm = 'wave' if pass_t - 1 < t < pass_t + 1.8 else ('phone' if t > pass_t + 2.6 else 'down')
    char(c, 'aje', aje_x, 862, 0.58, t, face='surprised' if pass_t < t < pass_t + 2 else 'sad', arms=arm, talk=t > pass_t + 2.8 and math.sin(t * 3) > 0)
    bag_with_tag(c, aje_x - 190, 862, 0.95)
    bag_with_tag(c, aje_x + 170, 862, 0.75, tag_text=False)
    # scarf flutter after the bus
    if pass_t + 0.8 < t < pass_t + 3:
        f = math.sin(t * 14) * 18
        c.poly([(aje_x + 40, 862 - 600 * 0.58), (aje_x + 120 + f, 862 - 560 * 0.58), (aje_x + 60, 862 - 520 * 0.58)], (200, 70, 80), 3)
    if -700 < bx < 2700:
        bus(c, bx, 1060, 1.0, t, label="24")
shot('4.4', [35], pre=6.2, post=0.8, bg=lambda c: L_hospital_stop(c, 'day'), fg=fg_4_4, cam=push(1.0, 1.1, 820, 560),
     clock=CLK("15:00:00"), cnt=7, sfx=[('bus', 2.4, 2.4), ('whoosh', 3.4, 1), ('wind', 4.0, 2.0)])

# ================================================================= 5. EVERYTHING FREE (10:00, 14:00:00)
def fg_5_0(c, t, T, S):
    x = lerp(300, 820, sg(t, 0, 2.2))
    char(c, 'aibek', x, 880, 0.56, t, watch=True, face='cool')
shot('5.0', [], dur=2.6, bg=L_shop_out, fg=fg_5_0, cam=push(1.0, 1.06, 960, 520), tag="10:00 · ДҮКЕН", clock=CLK("14:00:00"), cnt=7,
     trans='whip', sfx=[('steps', 0, 2)])

def fg_5_0b(c, t, T, S):
    c.rect(0, 0, W, H, (245, 230, 200))
    c.rect(0, 700, W, H, (160, 110, 70), 5)
    photo_frame(c, 620, 420, 1.6 if t < 1.6 else 1.6)
    abacus(c, 1340, 600, 1.6)
shot('5.0b', [], dur=3.2, fg=fg_5_0b, cam=lambda t, T: (1.3, lerp(620, 1340, sg(t, 1.2, 2.2)), 480), clock=CLK("13:59:50"), cnt=7,
     look='warm', sfx=[('doorbell', 0.1, 1)])

def fg_5_1(c, t, T, S):
    obey_t = S.L(37)[1]
    char(c, 'saule', 1600, 900, 0.62, t, talk=SP(S, 36, 38), obey=obey_t < t < obey_t + 0.9, ring=t > obey_t + 0.9)
    char(c, 'aibek', 900, 900, 0.62, t, watch=True, talk=S.sp(37), arms='bags' if t > S.L(38)[1] else ('point' if S.sp(37) else 'down'))
    if t > S.L(38)[1]:
        candy_bag(c, 900 - 93, 650, 0.8); candy_bag(c, 900 + 93, 650, 0.8)
shot('5.1', [36, 37, 38], pre=0.4, post=0.8, bg=lambda c: L_shop_in(c), fg=fg_5_1, cam=push(1.0, 1.06), clock=CLK("13:59:00"),
     cnt=CNT(7, [(37, 8)]), sfx=[('magic', 'L37', 1)])

def fg_5_2(c, t, T, S):
    a = S.L(39)[1]
    char(c, 'aibek', 760, 900, 0.6, t, watch=True, arms='up' if S.sp(39) else 'bags', talk=S.sp(39), face='happy')
    k = sg(t, a, a + 3.0)
    rnd = random.Random(5)
    for i in range(16):
        st = rnd.uniform(0, 1)
        x = lerp(-200 + rnd.uniform(-300, 0), 700, sg(k, st * 0.5, st * 0.5 + 0.4))
        if t > a and x < 690:
            pedestrian(c, x, 900 + rnd.uniform(0, 120), rnd.uniform(0.42, 0.5), t * 2, 200 + i, walk=1, obey=t < a + 0.8, ring=False,
                       face='happy', arms='up')
    # wall clock spinning (shop window)
    wall_clock(c, 1640, 300, int(t * 8) % 12, int(t * 90) % 60, 60)
shot('5.2', [39], pre=0.3, post=3.4, bg=lambda c: L_shop_out(c), fg=fg_5_2, cam=push(1.0, 1.04), clock=CLK("13:50:00"),
     cnt=CNT(8, [(39, 9)]), sfx=[('magic', 'L39', 1), ('crowd', 'L39+0.4', 3.0), ('coins', 'L39+0.8', 1), ('coins', 'L39+1.8', 1)])

def fg_5_3(c, t, T, S):
    char(c, 'saule', 1500, 900, 0.62, t, face='sad', ring=True, arms='hips')
    abacus(c, 1500, 900 - 330 * 0.62, 0.55)
shot('5.3', [], dur=5.0, bg=lambda c: L_shop_in(c, empty=True), fg=fg_5_3, cam=push(1.0, 1.22, 1450, 420),
     clock=CLK("13:20:00"), cnt=9, look='warm', trans='fade', sfx=[('tick', 0, 5)])

def fg_5_4(c, t, T, S):
    char(c, 'saule', 1500, 900, 0.62, t, face='sad', tears=t > 0.8, ring=True)
    turn = t > 1.0
    char(c, 'aibek', 500, 940, 0.68, t, watch=True, arms='bags', face='sad' if 1.2 < t < 2.6 else 'cool', flip=not turn)
    candy_bag(c, 500 - 100, 680, 0.8)
    if t > 3.0:
        k = sg(t, 3.0, 3.8)
        c.rect(0, 0, W * k * 0.35, H, (255, 255, 255), 0)
shot('5.4', [], dur=4.0, bg=lambda c: L_shop_in(c, empty=True), fg=fg_5_4, cam=push(1.0, 1.08, 900, 520),
     clock=CLK("13:15:00"), cnt=9, look='warm', sfx=[('doorbell', 3.2, 1)])

# ================================================================= 6. SCHOOL (11:30, 12:30:00)
def fg_6_1(c, t, T, S):
    a = S.L(40)[1]
    if t > a:
        c.rect(470, 130, 1450, 490, (45, 85, 65))
        if t > a + 0.4:
            c.text(960, 310, "5", 260 * pop(t, a + 0.4, 0.3) + 1, fill=(255, 214, 40), path=FB)
    char(c, 'teacher', 1600, 900, 0.62, t, obey=a < t < a + 0.9, ring=t > a + 0.9, arms='point' if t > a else 'down')
    cheer = sg(t, a + 1.0, a + 1.5)
    classroom_kids(c, t, cheer)
    jump = abs(math.sin(t * 7)) * 80 * cheer
    x = lerp(200, 900, sg(t, 0, 1.6))
    char(c, 'aibek', x, 1020 - jump, 0.58, t, watch=True, arms='up' if cheer > 0 else ('point' if SP(S, 40, 41) else 'down'),
         talk=SP(S, 40, 41), face='happy' if cheer > 0 else 'cool')
shot('6.1', [40, 41], pre=1.6, post=0.8, gap=1.2, bg=lambda c: L_classroom(c), fg=fg_6_1, cam=push(1.0, 1.04), tag="11:30 · МЕКТЕП",
     clock=CLK("12:30:00"), cnt=CNT(9, [(40, 11), (41, 12)]), trans='whip',
     sfx=[('schoolbell', 0, 1.2), ('magic', 'L40', 1), ('cheer', 'L40+1.0', 2.5), ('magic', 'L41', 1), ('schoolbell', 'L41+0.2', 1.5)])

def fg_6_2(c, t, T, S):
    for i in range(10):
        x = 200 + i * 170 + math.sin(t * 2 + i) * 30
        pedestrian(c, x, 980 + (i % 2) * 50, 0.45, t * 1.5, 300 + i, face='happy', arms='up' if math.sin(t * 6 + i) > 0 else 'down')
    by = 820 - abs(math.sin(t * 3)) * 30
    pedestrian(c, 900, by + 220, 0.5, t, 311, face='happy', arms='up')
    pedestrian(c, 1020, by + 220, 0.5, t, 312, face='happy', arms='up')
    char(c, 'aibek', 960, by, 0.55, t, watch=True, arms='wave', face='cool')
    if int(t * 2) % 2 == 0:
        bubble(c, 520, 300, "Ай-бек!", 54, (1, 1), 1.0)
    else:
        bubble(c, 1400, 300, "Ай-бек!", 54, (-1, 1), 1.0)
shot('6.2', [], dur=4.4, bg=L_schoolyard, fg=fg_6_2, cam=lambda t, T: (1.08, 960, 560 + 40 * E(t / T)), clock=CLK("12:00:00"), cnt=12,
     sfx=[('cheer', 0, 4.4)])

def fg_6_3(c, t, T, S):
    a = S.L(44)[1]
    blank = t > a
    char(c, 'dana', 1250, 920, 0.62, t, pose='sit', talk=SP(S, 43, 45), obey=a < t < a + 0.9, ring=t > a + 0.9,
         face='cool' if blank else 'smile')
    if not blank:
        c.rect(1180, 690, 1280, 750, (230, 230, 240), 3)
    char(c, 'aibek', 700, 920, 0.64, t, watch=True, talk=SP(S, 42, 44),
         face='surprised' if S.L(43)[1] < t < S.L(44)[0] else ('cool' if not blank else 'think'),
         arms='hips' if S.sp(42) else ('point' if S.sp(44) else 'down'))
shot('6.3', [42, 43, 44, 45], pre=0.4, post=0.6, gap=0.6, bg=L_corner, fg=fg_6_3, cam=push(1.0, 1.12, 960, 560),
     clock=CLK("11:50:00"), cnt=CNT(12, [(44, 13)]), sfx=[('magic', 'L44', 1)])

def fg_6_4(c, t, T, S):
    c.rect(0, 0, W, H, (175, 210, 160))
    if t < S.L(46)[1] + 0.4:
        char(c, 'aibek', 960, 1950, 2.0, t, face='sad', talk=S.sp(46))
    else:
        char(c, 'dana', 960, 1950, 2.0, t, face='sad', ring=True)
shot('6.4', [46, 47], pre=0.8, post=0.8, gap=0.8, fg=fg_6_4, cam=push(1.0, 1.08, 960, 420), clock=CLK("11:45:00"), cnt=13,
     sfx=[('wind', 0, 6)])

# ================================================================= 7. ERLAN (13:00, 11:00:00)
def fg_7_1(c, t, T, S):
    char(c, 'erlan', 1250, 900, 0.62, t, talk=S.sp(48), arms='up' if S.sp(48) else 'down', obey=S.L(49)[1] < t < S.L(49)[1] + 0.9,
         face='happy' if S.sp(48) else 'smile')
    char(c, 'aibek', 700, 900, 0.62, t, watch=True, talk=S.sp(49), face='cool')
    tv(c, 760, 360, 400, 220, lambda x, y, w, h: c.rect(x, y, x + w, y + h, (50, 150, 70)))
    c.rect(1100, 520, 1260, 580, (240, 240, 245), 4, r=10)
    c.text(1180, 550, "NEW", 24, fill=(220, 50, 50), path=FB)
shot('7.1', [48, 49], pre=0.5, post=0.6, bg=L_erlan_room, fg=fg_7_1, cam=push(1.0, 1.06), tag="13:00 · ЕРЛАННЫҢ ҮЙІ",
     clock=CLK("11:00:00"), cnt=CNT(13, [(49, 14)]), trans='fade', sfx=[('magic', 'L49', 1)])

def fg_7_2(c, t, T, S):
    seq = [1, 5, 12, 20]
    i = min(3, int(t / 1.1))
    if t < 4.4 or (t // 1.6) % 2 == 0:
        def scr(x, y, w, h):
            c.rect(x, y, x + w, y + h, (50, 150, 70))
            c.line([(x + w / 2, y), (x + w / 2, y + h)], (240, 240, 240), 4)
            c.text(x + w / 2, y + h / 2, "%d : 0" % seq[i], 220, fill=(255, 214, 40), stroke=10, path=FB)
        tv(c, 260, 80, 1400, 760, scr)
    else:
        c.rect(0, 0, W, H, (200, 190, 235))
        char(c, 'erlan', 1250, 1500, 1.4, t, face='sad', ring=True, talk=S.sp(50), arms='phone')
        char(c, 'aibek', 600, 1500, 1.4, t, face='cool' if t < S.L(51)[1] else 'think', talk=S.sp(51), arms='phone')
shot('7.2', [50, 51], pre=4.6, post=0.6, fg=fg_7_2, bg=lambda c: c.rect(0, 0, W, H, (30, 30, 40)), cam=push(1.0, 1.04),
     clock=CLK("10:40:00"), cnt=14, sfx=[('goal', 0.1, 1), ('goal', 1.2, 1), ('goal', 2.3, 1), ('goal_slow', 3.4, 1)])

def fg_7_3(c, t, T, S):
    c.rect(0, 0, W, H, (200, 190, 235))
    a = S.L(53)[1]
    fake = t > a
    char(c, 'erlan', 960, 1950, 2.0, t, talk=SP(S, 52, 54), face='happy' if fake else 'sad', tears=fake, ring=True,
         obey=a < t < a + 0.9)
shot('7.3', [52, 53, 54], pre=0.6, post=0.8, gap=0.4, fg=fg_7_3, cam=hold(1.08, 960, 420), clock=CLK("10:35:00"),
     cnt=CNT(14, [(53, 16)]), sfx=[('magic', 'L53', 1)])

def fg_7_4(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (50, 150, 70))
        c.text(x + w / 2, y + h / 2, "20 : 0", 70, fill=(255, 214, 40), stroke=4, path=FB)
    tv(c, 760, 300, 400, 230, scr)
    char(c, 'erlan', 960, 940, 0.66, t, pose='sit', face='happy', tears=True, ring=True)
shot('7.4', [], dur=5.0, bg=L_erlan_room, fg=fg_7_4, cam=push(1.0, 1.1, 960, 560), clock=CLK("10:30:00"), cnt=16, look='cold',
     sfx=[('stop', 0, 1), ('speedup', 0.6, 4.2)])

# ================================================================= 8. CITY KING (15:00, 09:00:00)
def fg_8_1(c, t, T, S):
    fountain(c, 960, 900, t)
    flag(c, 1700, 720, t)
    a56 = S.L(56)[1]
    billboard(c, 1220, 180, 460, 230, billboard_content(c, 'aibek' if t > a56 + 0.4 else 'ad'))
    if a56 < t < a56 + 1.2:
        for i in range(12):
            star(c, 1450 + math.cos(i) * 260 * sg(t, a56, a56 + 1.2), 295 + math.sin(i) * 140, 14, (255, 220, 90), t)
    clap = S.L(55)[1] < t < S.L(56)[0] + 0.5
    follow = t > S.L(57)[1]
    for i in range(14):
        x = 120 + i * 130
        if 700 < x < 1220: continue
        y = 900 + (i % 3) * 60
        pedestrian(c, x + (math.sin(t * 2 + i) * 10 if follow else 0), y, 0.45, t, 400 + i,
                   obey=(S.L(55)[1] < t < S.L(55)[1] + 0.8) or (S.L(57)[1] < t < S.L(57)[1] + 0.8),
                   ring=follow, arms='up' if clap and math.sin(t * 12 + i) > 0 else 'down', face='happy' if clap else 'smile', walk=1 if follow else 0)
    for i in range(5):
        px = (200 + i * 380 + t * 60) % W
        pigeon(c, px, 300 + i * 40 + math.sin(t * 3 + i) * 30, 1.0, t, fly=clap)
    char(c, 'aibek', 960, 830, 0.55, t, watch=True, talk=SP(S, 55, 56, 57), arms='up' if S.sp(55) else ('point' if SP(S, 56, 57) else 'hips'),
         face='cool')
shot('8.1', [55, 56, 57], pre=0.5, post=1.0, gap=1.0, bg=L_square, fg=fg_8_1, cam=push(1.0, 1.06), tag="15:00 · ҚАЛА ОРТАЛЫҒЫ",
     clock=CLK("09:00:00"), cnt=CNT(16, [(55, 17), (56, 18), (57, 19)]), trans='flash',
     sfx=[('magic', 'L55', 1), ('applause', 'L55+0.3', 1.8), ('magic', 'L56+0.2', 1), ('magic', 'L57', 1), ('steps', 'L57+0.3', 1.5)])

def fg_8_2(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (30, 60, 120))
        char(c, 'anchor', x + w * 0.3, y + h + 520, 1.25, t, talk=S.sp(58))
        c.rect(x + w * 0.55, y + 60, x + w - 60, y + h - 160, (90, 180, 230), 4)
        char(c, 'aibek', x + w * 0.73, y + h - 160, 0.35, 0, face='cool', arms='up')
        c.rect(x, y + h - 120, x + w, y + h - 40, (200, 40, 40))
        c.text(x + w / 2, y + h - 80, "ШҰҒЫЛ ЖАҢАЛЫҚ: ҚАЛА БІР БАЛАҒА БАҒЫНЫП ЖҮР", 34, path=FB)
    # shop window frame
    c.rect(0, 0, W, H, (180, 160, 140))
    tv(c, 260, 80, 1400, 820, scr, live=True)
    c.rect(0, 0, W, 40, (120, 90, 70)); c.rect(0, H - 60, W, H, (120, 90, 70))
shot('8.2', [58], pre=0.4, post=0.5, fg=fg_8_2, cam=push(1.0, 1.05), clock=CLK("08:50:00"), cnt=19, sfx=[('news', 0, 1)])

def fg_8_3(c, t, T, S):
    shake = math.sin(t * 40) * 6 * sg(t, 0, 2.0)
    for i in range(16):
        ang = i / 16 * 2 * math.pi + t * 0.4
        r = 520 - min(1, t / 2) * 160
        x = 960 + math.cos(ang) * r + shake; y = 1000 + math.sin(ang) * 80
        pedestrian(c, x, y, 0.5, t * 2, 500 + i, arms='phone' if i % 2 else 'up', face='happy', ring=True, walk=1)
    char(c, 'aibek', 960, 960, 0.56, t, watch=True, face='sad' if not S.sp(59) else 'surprised', talk=S.sp(59),
         arms='up' if S.sp(59) else 'shrug')
    for i in range(6):
        if math.sin(t * 7 + i * 2) > 0.6:
            star(c, 300 + i * 260, 300 + (i % 2) * 120, 50, (255, 255, 255), 0)
shot('8.3', [59], pre=2.6, post=0.2, bg=L_square, fg=fg_8_3, cam=lambda t, T: (1.0 + 0.15 * E(t / T), 960 + math.sin(t * 2) * 60, 540),
     clock=CLK("08:45:00"), cnt=CNT(19, [(59, 20)]),
     sfx=[('crowd', 0, 2.8), ('cars', 0, 2.8), ('honk', 0.6, 1), ('honk', 1.5, 1), ('heartbeat', 0, 2.8), ('freeze', 'L59-0.1', 1)])

def fg_8_4(c, t, T, S):
    fountain(c, 960, 900, 0, frozen=True)
    flag(c, 1700, 720, 0.5)
    billboard(c, 1220, 180, 460, 230, billboard_content(c, 'aibek'))
    for i in range(14):
        x = 120 + i * 130
        if 760 < x < 1160: continue
        pedestrian(c, x, 900 + (i % 3) * 60, 0.45, 0.3 * i, 400 + i, walk=1, obey=True, face='surprised')
    for i in range(5):
        pigeon(c, 200 + i * 380, 300 + i * 40, 1.0, 0.2, fly=True)
    for k in range(5):
        car(c, 300 + k * 320, 1060, CAR_COLS[k % 6], 0.9)
    char(c, 'aibek', 960, 830, 0.55, t, watch=True, face='happy' if t < 2.4 else 'think', arms='hips')
shot('8.4', [], dur=4.6, bg=L_square, fg=fg_8_4, cam=lambda t, T: (1.15 - 0.1 * E(t / T), 960 + math.sin(t / T * math.pi) * 200, 520),
     clock=FIX("08:44:00"), cnt=20, look='desat', sfx=[('siren', 2.6, 2.0)])

def fg_8_5a(c, t, T, S):
    for lane, y in enumerate([800, 920, 1060]):
        for k in range(7):
            x = 100 + k * 290 + lane * 60
            if lane == 1 and k == 3: ambulance(c, x, y, 1.0, t)
            else: car(c, x, y, CAR_COLS[(k + lane) % 6], 1.0)
    for i in range(6):
        pedestrian(c, 150 + i * 330, 700, 0.35, 0, 600 + i, obey=True)
shot('8.5a', [], dur=3.2, bg=L_avenue, fg=fg_8_5a, cam=push(1.15, 1.0, 1000, 700), clock=FIX("08:44:00"), cnt=20, look='cold',
     sfx=[('siren', 0, 3.2), ('honk', 1.0, 1)])

def fg_8_5b(c, t, T, S):
    sh = math.sin(t * 30) * 2
    # patient on the stretcher with oxygen mask
    c.ell(520, 670 + sh, 60, 52, (230, 190, 150), 4)
    c.d.chord([v * SSv for v in (470, 615 + sh, 570, 660 + sh)], 180, 360, fill=(220, 220, 220))
    c.ell(560, 690 + sh, 30, 22, (190, 230, 240), 3)
    c.rect(580, 660 + sh, 1260, 720 + sh, (170, 200, 230), 4, r=14)
    char(c, 'medic', 800, 900, 0.62, t, talk=S.sp(60), arms='point', face='surprised')
    monitor(c, 1080, 160, t)
    char(c, 'amb_driver', 1650, 900, 0.5, t, face='sad', arms='up' if math.sin(t * 4) > 0 else 'down')
    if t > S.L(61)[0]:
        k = pop(t, S.L(61)[0], 0.3)
        r = 160 * k + 1
        c.ell(1420, 680, r, r, (40, 40, 50), 8)
        c.ell(1420, 680, r * 0.86, r * 0.86, (250, 250, 250), 4)
        a = t * 2 * math.pi / 2
        c.line([(1420, 680), (1420 + math.sin(a) * r * 0.75, 680 - math.cos(a) * r * 0.75)], (220, 50, 50), 5)
shot('8.5b', [60, 61], pre=0.4, post=0.8, gap=0.6, bg=L_amb_inside, fg=fg_8_5b, cam=lambda t, T: (1.04 + 0.02 * math.sin(t * 9), 960, 540),
     clock=FIX("08:44:00"), cnt=20, look='cold', sfx=[('siren', 0, 'L61+5'), ('heartbeat', 0, 'L61+5'), ('tick', 'L61', 4)])

def fg_sub(c, t, T, S):
    """mid-video subscribe reminder at the cliffhanger."""
    c.rays((200, 40, 50), (225, 70, 70), cx=960, cy=540, n=22, rot=t * 0.35)
    title_card(c, "Тоқта! Ең қызығы алда...", pop(t, 0.2), 150, 70, (255, 255, 255))
    title_card(c, "Арнаға ЖАЗЫЛ!", pop(t, 0.8), 270, 104, (255, 214, 40))
    char(c, 'aibek', 380, 1010, 0.72, t, face='happy' if t > 2.6 else 'smile', arms='point' if t < 2.4 else 'wave', flip=False)
    # subscribe button
    k = pop(t, 1.2, 0.3)
    if k > 0:
        done = t > 2.6
        press = 0.94 if 2.45 < t < 2.65 else 1.0
        bw, bh = 300 * k * press, 70 * k * press
        col = (110, 110, 120) if done else (230, 30, 40)
        c.rect(1130 - bw, 560 - bh, 1130 + bw, 560 + bh, col, 6, r=int(40 * k))
        if k > 0.7:
            c.text(1130, 563, "ЖАЗЫЛДЫҢ ✓" if done else "ЖАЗЫЛУ", int(64 * k * press), path=FB)
        # bell
        if t > 3.0:
            kb = pop(t, 3.0, 0.3)
            ang = math.sin(t * 22) * 0.35 * max(0, 1 - (t - 3.3) / 1.2) if t > 3.3 else 0
            bx, by = 1560, 560
            c.ell(bx, by, 85 * kb, 85 * kb, (255, 255, 255), 6)
            sx = math.sin(ang); cx_ = math.cos(ang)
            def R(x, y): return (bx + (x * cx_ - y * sx) * kb, by + (x * sx + y * cx_) * kb)
            c.poly([R(-38, 25), R(-30, -15), R(-18, -38), R(0, -45), R(18, -38), R(30, -15), R(38, 25)], (255, 200, 30), 5)
            c.rect(bx - 46 * kb, by + 22 * kb, bx + 46 * kb, by + 34 * kb, (255, 200, 30), 5, r=6)
            c.ell(*R(0, 44), 10 * kb, 10 * kb, (255, 200, 30), 5)
            if t > 3.3: c.text(1560, 700, "қоңыраушаны да бас", 34, path=FB)
    # cursor
    if 1.4 < t < 4.6:
        if t < 2.45: cx, cy = lerp(1700, 1150, E(clamp((t - 1.4) / 1.0))), lerp(950, 590, E(clamp((t - 1.4) / 1.0)))
        elif t < 3.0: cx, cy = 1150, 590
        else: cx, cy = lerp(1150, 1580, E(clamp((t - 3.0) / 0.4))), lerp(590, 590, 1)
        sc = 0.85 if (2.45 < t < 2.65 or 3.45 < t < 3.62) else 1.0
        c.poly([(cx, cy), (cx, cy + 70 * sc), (cx + 18 * sc, cy + 54 * sc), (cx + 32 * sc, cy + 84 * sc), (cx + 44 * sc, cy + 78 * sc),
                (cx + 30 * sc, cy + 50 * sc), (cx + 52 * sc, cy + 48 * sc)], (255, 255, 255), 5)
    if t > 4.0: c.text(1250, 830, "Жаңа бөлімдерді өткізіп алма!", int(58 * pop(t, 4.0)), stroke=6, path=FB)
shot('8.5c', [], dur=6.5, fg=fg_sub, cam=hold(1.0), hud=False, trans='flash',
     sfx=[('pop', 0.2, 1), ('pop', 0.8, 1), ('pop', 1.2, 1), ('knock', 2.5, 0.1), ('obey', 2.6, 1), ('bell', 3.0, 2), ('pop', 4.0, 1)])

def fg_8_6(c, t, T, S):
    c.rect(0, 0, W, H, (60, 80, 120))
    glow(c, 960, 500, 700, (255, 210, 90), int(120 * sg(t, S.L(62)[1] - 0.2, S.L(62)[1] + 0.6)))
    char(c, 'aibek', 960, 1950, 2.0, t, face='surprised', sweat=True, tears=True, talk=S.sp(62))
shot('8.6', [62], pre=0.3, post=0.3, fg=fg_8_6, cam=push(1.0, 1.08, 960, 430), clock=CLK("08:43:30"), cnt=CNT(20, [(62, 22)]),
     sfx=[('magic', 'L62', 1)])

def fg_8_6b(c, t, T, S):
    k = sg(t, 0.2, 1.4)
    gold_wave(c, sg(t, 0, 1.2), 960, 600)
    for lane, y in enumerate([800, 920, 1060]):
        for kk in range(7):
            x = 100 + kk * 290 + lane * 60
            if lane == 1 and kk == 3: continue
            dy = 0
            if lane == 1: dy = -110 * k if kk % 2 else 140 * k
            car(c, x, y + dy, CAR_COLS[(kk + lane) % 6], 1.0)
    ambulance(c, 970 + sg(t, 1.2, 3.2) * 1400, 920, 1.0, t)
    for i in range(5):
        pigeon(c, 200 + i * 380 + t * 300, 300 - t * 60 + i * 30, 1.0, t, fly=True)
shot('8.6b', [], dur=3.8, bg=L_avenue, fg=fg_8_6b, cam=push(1.0, 1.05), clock=CLK("08:43:20"), cnt=22,
     sfx=[('cars', 0.1, 1.5), ('siren_pass', 1.2, 2.6)])

def fg_8_7(c, t, T, S):
    a = S.L(63)[1]
    spread = sg(t, a, a + 2.5)
    for i in range(12):
        x0 = 150 + i * 150
        if 820 < x0 < 1100: continue
        x = x0 + (x0 - 960) * spread * 2
        pedestrian(c, x, 1000, 0.5, t, 700 + i, ring=t < a, obey=a < t < a + 0.8, walk=1 if spread > 0 else 0)
    char(c, 'aibek', 960, 1020, 0.56, t, watch=True, face='sad', talk=S.sp(63), sweat=t < a + 1)
shot('8.7', [63, 64], pre=0.4, post=1.4, gap=2.4, bg=lambda c: (L_square(c), billboard(c, 600, 60, 720, 380, billboard_content(c, 'aibek'))),
     fg=fg_8_7, cam=lambda t, T: (1.0 + 0.06 * E(t / T), 960, 520), clock=CLK("08:40:00"), cnt=CNT(22, [(63, 23)]),
     sfx=[('magic', 'L63', 1), ('steps', 'L63+0.4', 2)])

# ================================================================= 9. SILENT MOTHER (17:00, 07:00:00) — no narrator
def fg_9_1(c, t, T, S):
    x = lerp(1500, 1100, sg(t, 0, 1.4))
    char(c, 'aibek', x, 900, 0.62, t, watch=True, talk=S.sp(65), arms='wave' if S.sp(65) else 'down', face='smile' if t < S.L(65)[1] + 0.8 else 'think')
shot('9.1', [65], pre=1.2, post=2.0, bg=L_hall, fg=fg_9_1, cam=push(1.0, 1.06), tag="17:00 · ҮЙ", clock=CLK("07:00:00"), cnt=23,
     trans='fade', look='warm', sfx=[('steps', 0, 1.2)])

def fg_9_2(c, t, T, S):
    char(c, 'mama', 1150, 900, 0.64, t, pose='sit', face='smile', tears=True, ring=True, arms='think' if t > S.L(66)[1] + 0.5 else 'down')
    c.ell(980, 650, 90, 26, (250, 250, 250), 4)
    for i in range(3):
        c.line([(950 + i * 30, 620 - (t * 30 + i * 20) % 60), (960 + i * 30, 590 - (t * 30 + i * 20) % 60)], (230, 230, 230), 4)
    char(c, 'aibek', 600, 900, 0.62, t, watch=True, face='think', talk=S.sp(66))
shot('9.2', [66], pre=0.8, post=1.8, bg=lambda c: L_kitchen(c, 'sunset'), fg=fg_9_2, cam=push(1.0, 1.1, 1000, 520),
     clock=CLK("06:58:00"), cnt=23, look='warm')

def fg_9_2b(c, t, T, S):
    c.rect(0, 0, W, H, (170, 115, 70))
    note_card(c, ["Тамағыңды іш, балам.", "Шаршаған шығарсың. ♥"], pop(t, 0.3, 0.4))
shot('9.2b', [], dur=4.2, fg=fg_9_2b, cam=push(1.0, 1.08), clock=CLK("06:57:00"), cnt=23, look='warm')

def fg_9_3(c, t, T, S):
    char(c, 'aibek', 650, 900, 0.62, t, pose='sit', face='sad', talk=S.sp('r26'), arms='point')
    char(c, 'mama', 1050, 900, 0.64, t, pose='sit', face='think', obey=True)
shot('9.3', ['r26'], pre=0.3, post=0.4, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_9_3, cam=push(1.1, 1.18), look='bw', trans='flash',
     hud=False, sfx=[('flashback', 0, 1)])

def fg_9_4(c, t, T, S):
    a = S.L(67)[1]
    hug = sg(t, a + 0.3, a + 1.4)
    char(c, 'mama', lerp(1300, 1060, hug), 900, 0.66, t, face='sad', tears=t > a, ring=True)
    char(c, 'aibek', lerp(700, 900, hug), 900, 0.64, t, watch=True, talk=S.sp(67), tears=True, face='sad',
         arms='hips' if hug > 0.8 else 'down')
shot('9.4', [67], pre=0.6, post=5.2, bg=lambda c: L_kitchen(c, 'sunset'), fg=fg_9_4,
     cam=lambda t, T: (lerp(1.18, 1.0, sg(t, T - 2.4, T)), 980, lerp(480, 540, sg(t, T - 2.4, T))),
     clock=CLK("06:55:00"), cnt=23, look='warm', sfx=[('dombra', 'L67+4.0', 3)])

def fg_9_5(c, t, T, S):
    c.rect(0, 0, W, H, (170, 115, 70))
    note_card(c, ["Атаң төбеде", "сені күтіп отыр."], pop(t, 0.3, 0.4))
shot('9.5', [], dur=3.4, fg=fg_9_5, cam=push(1.0, 1.06), clock=CLK("06:50:00"), cnt=23, look='warm')

# ================================================================= 10. HILL (19:00, 05:00:00)
def fg_10_1(c, t, T, S):
    char(c, 'ata', 620, 880, 0.6, t, pose='sit', talk=S.sp(68))
    x = lerp(1500, 980, sg(t, 0, 1.6))
    sit = t > 1.6
    char(c, 'aibek', x, 900 if sit else 880, 0.6, t, watch=True, pose='sit' if sit else 'stand', face='sad', talk=S.sp(69))
    for i in range(4):
        pigeon(c, (300 + i * 400 + t * 40) % W, 250 + i * 30, 0.6, t, fly=True)
shot('10.1', [68, 69], pre=1.8, post=0.6, bg=L_hill, fg=fg_10_1, cam=push(1.0, 1.06, 800, 560), tag="19:00 · ТӨБЕ", clock=CLK("05:00:00"),
     cnt=23, trans='fade', sfx=[('wind', 0, 3)])

def fg_10_2(c, t, T, S):
    c.rect(0, 0, W, H, (240, 150, 100))
    glow(c, 1300, 600, 600, (255, 220, 150), 140)
    if SP(S, 71, 73) or (S.L(71)[0] < t < S.L(72)[0]) or t > S.L(73)[0]:
        char(c, 'ata', 960, 1950, 2.0, t, talk=SP(S, 71, 73))
    else:
        char(c, 'aibek', 960, 1950, 2.0, t, talk=SP(S, 70, 72), face='think')
shot('10.2', [70, 71, 72, 73], pre=0.3, post=0.6, fg=fg_10_2, cam=push(1.0, 1.06, 960, 440), clock=CLK("04:58:00"), cnt=23, look='warm')

def fg_10_3(c, t, T, S):
    leave = sg(t, 1.0, T)
    char(c, 'young_ata', 760, 920, 0.62, t, face='sad', talk=False)
    char(c, 'friend', lerp(1250, 1700, leave), 920, 0.62, t, face='sad', flip=True)
shot('10.3', [74, 75, 76], pre=0.6, post=0.8, gap=1.4, bg=L_river, fg=fg_10_3, cam=push(1.0, 1.06), look='sepia', trans='fade',
     clock=CLK("04:56:00"), cnt=23, sfx=[('flashback', 0, 1), ('wind', 1, 6)])

def fg_10_3b(c, t, T, S):
    c.rect(0, 0, W, H, (200, 190, 235) if t < 1.0 else (175, 210, 160))
    if t < 1.0:
        char(c, 'erlan', 960, 1950, 2.0, t, face='happy', tears=True, ring=True)
    else:
        char(c, 'dana', 960, 1950, 2.0, t, face='cool', ring=True)
shot('10.3b', [], dur=2.0, fg=fg_10_3b, cam=push(1.05, 1.15, 960, 420), look='desat', trans='flash', clock=CLK("04:55:00"), cnt=23,
     sfx=[('heartbeat', 0, 0.5), ('heartbeat', 1.0, 0.5)])

def fg_10_4(c, t, T, S):
    stand = t > S.L(79)[1] + 0.2
    char(c, 'ata', 620, 880, 0.6, t, pose='sit', talk=SP(S, 77, 78, 79))
    char(c, 'aibek', 980, 880 if stand else 900, 0.6, t, watch=True, pose='stand' if stand else 'sit', face='cool' if stand else 'sad',
         talk=S.sp(80), arms='hips' if stand else 'down')
shot('10.4', [77, 78, 79, 80], pre=0.3, post=2.0, gap=0.6, bg=L_hill, fg=fg_10_4, cam=push(1.0, 1.1, 820, 540), clock=CLK("04:54:00"),
     cnt=lambda t: '23g' if t > S_CUR.L(80)[1] else 23, sfx=[('rise', 'L80+0.2', 2.5), ('music_up', 'L80+0.6', 1.5)])

# ================================================================= 11. FIXING WITHOUT COMMANDS (counter grey 23)
def fg_11_1(c, t, T, S):
    char(c, 'saule', 1600, 900, 0.62, t, face='sad', ring=True)
    give = sg(t, S.L(81)[0], S.L(81)[0] + 1.0)
    char(c, 'aibek', lerp(700, 1000, give), 900, 0.6, t, watch=True, talk=SP(S, 81, 83), face='sad', arms='bags' if give < 1 else 'down')
    if give >= 1:
        candy_bag(c, 1330, 640, 0.8); money_box(c, 1180, 640, 0.9)
    if t > S.L(81)[1]:
        x = lerp(-200, 380, sg(t, S.L(81)[1], S.L(81)[1] + 1.2))
        char(c, 'aigul', x, 900, 0.6, t, talk=S.sp(82), face='surprised' if t < S.L(83)[1] else 'smile',
             arms='phone' if t > S.L(83)[1] + 0.3 else 'down')
shot('11.1', [81, 82, 83], pre=0.5, post=1.4, bg=lambda c: L_shop_in(c, empty=True), fg=fg_11_1, cam=push(1.0, 1.05), tag="19:30 · ДҮКЕН",
     clock=CLK("04:30:00"), cnt='23g', trans='whip', look='warm', sfx=[('doorbell', 0, 1), ('doorbell', 'L81+0.8', 1), ('ring', 'L83+0.5', 1.2)])

def fg_11_1b(c, t, T, S):
    k = sg(t, 0.3, T - 0.6)
    char(c, 'saule', 1600, 900, 0.62, t, face='happy' if k > 0.6 else 'surprised')
    for i in range(5):
        x = lerp(-250, 300 + i * 230, sg(t, 0.2 + i * 0.5, 1.4 + i * 0.5))
        pedestrian(c, x, 900, 0.5, t, 720 + i, walk=1, arms='bags' if i % 2 else 'down', face='smile')
        if i % 2 == 0 and x > -100:
            c.rect(x - 50, 620, x + 50, 690, (230, 210, 150) if i == 0 else (200, 60, 50), 4, r=6)
            c.text(x, 655, "ҰН" if i == 0 else "АЛМА", 22, path=FB)
    char(c, 'aibek', 1050 + math.sin(t * 3) * 80, 900, 0.6, t, watch=True, arms='bags', face='smile')
    c.rect(1050 + math.sin(t * 3) * 80 - 60, 620, 1050 + math.sin(t * 3) * 80 + 60, 700, (200, 160, 110), 4, r=6)
shot('11.1b', [], dur=5.0, bgs=[lambda c: L_shop_in(c, empty=True), lambda c: L_shop_in(c, empty=False)],
     bgsel=lambda t, T: 0 if t < 2.6 else 1, fg=fg_11_1b, cam=push(1.0, 1.04), clock=CLK("04:10:00"), cnt='23g', look='warm',
     sfx=[('music_up', 0, 5), ('steps', 0.2, 3)])

def fg_11_1c(c, t, T, S):
    char(c, 'saule', 1250, 900, 0.66, t, face='happy', tears=True, talk=S.sp(84))
    abacus(c, 1250, 900 - 360 * 0.66, 0.5)
    char(c, 'aibek', 700, 900, 0.62, t, watch=True, face='smile', talk=S.sp(85))
shot('11.1c', [84, 85], pre=0.6, post=0.8, bg=lambda c: L_shop_in(c), fg=fg_11_1c, cam=push(1.0, 1.08), clock=CLK("04:00:00"), cnt='23g',
     look='warm')

def fg_11_2a(c, t, T, S):
    c.rect(0, 0, W, H, (120, 100, 130))
    bag_with_tag(c, 760, 900, 3.0)
shot('11.2a', [], dur=2.4, fg=fg_11_2a, cam=push(1.05, 1.2, 1100, 560), tag="20:30 · АЯЛДАМА", clock=CLK("03:30:00"), cnt='23g',
     trans='fade', look='warm', sfx=[('flashback', 0.6, 1)])

def fg_11_2(c, t, T, S):
    char(c, 'aje', 820, 862, 0.56, t, pose='sit', face='sad', talk=S.sp(87))
    bag_with_tag(c, 620, 862, 0.7); bag_with_tag(c, 1000, 862, 0.7, tag_text=False)
    x = lerp(1600, 1220, sg(t, 0, 1.2))
    lift = t > S.L(88)[1] + 0.3
    char(c, 'aibek', x, 862, 0.6, t, watch=True, talk=SP(S, 86, 88), face='sad', arms='bags' if lift else ('phone' if S.sp(88) else 'down'))
shot('11.2', [86, 87, 88], pre=1.2, post=1.0, bg=lambda c: L_hospital_stop(c, 'dusk'), fg=fg_11_2, cam=push(1.0, 1.08, 960, 560),
     clock=CLK("03:29:00"), cnt='23g', look='warm')

def fg_11_2b(c, t, T, S):
    run = lerp(-150, 1100, sg(t, 0, T - 1.6))
    char(c, 'aje', run - 260, 900, 0.56, t * 1.6, face='smile', arms='down')
    char(c, 'aibek', run, 900, 0.6, t * 1.6, watch=True, arms='bags', face='sad', sweat=True)
    bag_with_tag(c, run - 100, 760, 0.55); bag_with_tag(c, run + 100, 760, 0.55, tag_text=False)
    if t > T - 2.0:
        k = sg(t, T - 2.0, T - 1.2)
        char(c, 'nurlan', 1640, 470, 0.3, t, arms='wave', face='happy')
        c.rect(1550, 260, 1730, 480, None, 6, outline=(255, 255, 255))
        big_timer(c, "20:55", k * 0.5, y=160)
shot('11.2b', [], dur=6.0, bg=lambda c: (L_hospital_stop(c, 'dusk')), fg=fg_11_2b, cam=push(1.0, 1.06), clock=CLK("03:20:00"), cnt='23g',
     look='warm', sfx=[('steps', 0, 4), ('music_up', 2, 4)])

def fg_11_2c(c, t, T, S):
    char(c, 'aje', 1100, 900, 0.66, t, face='happy', tears=True, talk=S.sp(89))
    char(c, 'aibek', 700, 900, 0.62, t, watch=True, face='smile')
shot('11.2c', [89], pre=0.4, post=1.0, bg=lambda c: L_hospital_stop(c, 'dusk'), fg=fg_11_2c, cam=push(1.05, 1.15, 900, 520),
     clock=CLK("03:05:00"), cnt='23g', look='warm')

def fg_11_3(c, t, T, S):
    char(c, 'erlan', 1250, 900, 0.64, t, face='happy', ring=True, tears=t > S.L(92)[1], talk=S.sp(91))
    char(c, 'aibek', 650, 900, 0.62, t, watch=True, face='sad', talk=SP(S, 90, 92))
shot('11.3', [90, 91, 92], pre=0.6, post=1.6, gap=0.6, bg=lambda c: L_door(c, (200, 190, 235), 'night'), fg=fg_11_3, cam=push(1.0, 1.08),
     tag="21:30 · ЕРЛАННЫҢ ҮЙІ", clock=CLK("02:30:00"), cnt='23g', trans='fade', sfx=[('knock', 0.1, 1)])

def fg_11_4(c, t, T, S):
    char(c, 'dana', 560, 900, 0.6, t, pose='sit', face='cool' if t < S.L(94)[1] + 1 else 'smile', ring=True, talk=S.sp(94))
    char(c, 'aibek', 1100, 900, 0.62, t, watch=True, face='sad', talk=S.sp(93))
shot('11.4', [93, 94], pre=0.6, post=2.0, bg=L_dana_porch, fg=fg_11_4, cam=push(1.0, 1.06, 860, 540), tag="22:15 · ДАНАНЫҢ ҮЙІНІҢ АЛДЫ",
     clock=CLK("01:45:00"), cnt='23g', trans='fade')

def fg_11_5(c, t, T, S):
    char(c, 'aibek', 760, 900, 0.62, t, watch=True, face='smile', arms='bags' if t < 2.4 else 'down', talk=S.sp(95))
    if t < 2.4:
        for i in range(3):
            c.ell(700 + i * 40, 600 - (t * 60 + i * 30) % 80, 12, 12, None, 3, outline=(200, 230, 250))
    char(c, 'mama', 1500, 900, 0.64, t, face='smile', ring=True, arms='hips')
shot('11.5', [95], pre=2.6, post=0.6, bg=lambda c: L_kitchen(c, 'night'), fg=fg_11_5, cam=push(1.0, 1.06), tag="23:00 · ҮЙ",
     clock=CLK("01:00:00"), cnt='23g', trans='fade', look='warm')

def fg_11_5b(c, t, T, S):
    char(c, 'aibek', 960, 1300, 1.3, t, watch=True, face='think', arms='down')
shot('11.5b', [96], pre=0.6, post=1.0, bg=lambda c: L_city_window(c), fg=fg_11_5b, cam=push(1.0, 1.08, 1200, 500), clock=CLK("00:58:00"),
     cnt='23g', look='cold')

# ================================================================= 12. LAST COMMAND (23:50)
def fg_12_1(c, t, T, S):
    fountain(c, 960, 860, t, s=0.8)
    night_crowd(c, t, seed=9, known=True)
    walk = sg(t, 0, 2.0)
    char(c, 'ata', lerp(200, 740, walk), 980, 0.5, t, talk=S.sp(97))
    char(c, 'aibek', lerp(320, 880, walk), 980, 0.48, t, watch=True, face='surprised')
shot('12.1', [97], pre=2.4, post=0.8, bg=lambda c: L_square_night(c), fg=fg_12_1, cam=push(1.0, 1.08, 900, 600), tag="23:50 · АЛАҢ",
     clock=CLK("00:10:00"), cnt='23g', trans='fade', sfx=[('murmur', 0, 6)])

def fg_12_2(c, t, T, S):
    c.rect(0, 0, W, H, (18, 24, 60))
    glow(c, 1200, 600, 700, (60, 80, 160), 120)
    c.ell(1250, 760, 640, 230, (150, 150, 170), 8)
    c.ell(1250, 760, 590, 195, (40, 80, 150), 5)
    k = sg(t, 0.4, 1.8)
    if k > 0:
        tmp = Canvas((0, 0, 0, 0), size=(W, H), mode="RGBA")
        s_ = 0.62
        fx, fy = 1250, 1060
        tmp.aibek(fx, fy, s_, t, face='happy', shirt=(30, 110, 120))
        hx, hy = head_pos(fx, fy, s_)
        crown(tmp, hx, fy - 800 * s_, 1.0)
        for x in (-38, 38):
            glow(tmp, hx + x * s_, hy - 8 * s_, 34, (255, 210, 60), 240)
            tmp.ell(hx + x * s_, hy - 8 * s_, 10, 10, (255, 235, 130))
        mask = Image.new('L', tmp.img.size, 0)
        ImageDraw.Draw(mask).ellipse([v * SSv for v in (1250 - 585, 760 - 560, 1250 + 585, 760 + 190)], fill=255)
        from PIL import ImageChops
        al = ImageChops.multiply(tmp.img.getchannel('A'), mask).point(lambda v: int(v * 0.85 * k))
        tmp.img.putalpha(al)
        c.img.paste(tmp.img, (0, 0), tmp.img)
        c.d = ImageDraw.Draw(c.img)
    for kk in range(5):
        y = 640 + kk * 50
        c.line([(760 + kk * 20, y + math.sin(t * 2 + kk) * 6), (1740 - kk * 20, y + math.sin(t * 2 + kk + 1) * 6)], (110, 150, 210), 3)
    char(c, 'aibek', 420, 1000, 0.72, t, watch=True, face='think' if t < S.L(98)[1] else 'sad')
shot('12.2', [98], pre=1.4, post=1.6, fg=fg_12_2, cam=push(1.0, 1.1, 1000, 600), tag="23:59", clock=CLK("00:01:00"), cnt='23g', look='cold',
     sfx=[('choir_dark', 0, 11), ('tick', 0, 11)])

def fg_12_3(c, t, T, S):
    gold = sg(t, 0, T)
    c.rect(0, 0, W, H, mix((25, 28, 60), (120, 90, 30), gold))
    glow(c, 960, 520, 700, (255, 200, 80), int(40 + 100 * gold))
    char(c, 'aibek', 960, 1950, 2.0, t, face='surprised', sweat=True, talk=S.sp(99))
shot('12.3', [99], pre=0.5, post=0.6, fg=fg_12_3, cam=lambda t, T: (1.05 + 0.08 * E(t / T), 960, 450), clock=DOWN(10, 1.2, 0.3, 9),
     cnt='23g', sfx=[('tick', 0, 4), ('heartbeat', 0, 4)])

MEM = ['saule', 'aje', 'score', 'dana', 'amb', 'note', 'ata']
def fg_12_4(c, t, T, S):
    i = min(len(MEM) - 1, int(t / (T / len(MEM))))
    m = MEM[i]
    c.rect(0, 0, W, H, (230, 225, 215))
    if m == 'saule':
        char(c, 'saule', 960, 1950, 2.0, t, face='sad', tears=True)
    elif m == 'aje':
        char(c, 'aje', 960, 1950, 2.0, t, face='sad')
    elif m == 'score':
        c.rect(0, 0, W, H, (50, 150, 70)); c.text(960, 540, "20 : 0", 260, fill=(255, 214, 40), stroke=10, path=FB)
    elif m == 'dana':
        char(c, 'dana', 960, 1950, 2.0, t, face='cool', ring=True)
        bubble(c, 1450, 250, "Иә, Айбек.", 54, (-1, 1), 1.0)
    elif m == 'amb':
        ambulance(c, 960, 800, 2.4, t)
    elif m == 'note':
        note_card(c, ["Тамағыңды іш, балам."], 1.0)
    else:
        char(c, 'ata', 960, 1950, 2.0, t)
        bubble(c, 1450, 220, "Досың ба, әлде бағынушың ба?", 44, (-1, 1), 1.0, maxw=600)
shot('12.4', [], dur=4.4, fg=fg_12_4, cam=push(1.0, 1.06), look='desat', trans='flash', clock=DOWN(9, 1.0, 0, 5), cnt='23g',
     sfx=[('heartbeat', 0, 4.4), ('tick', 0, 4.4)])

def fg_12_5(c, t, T, S):
    c.rect(0, 0, W, H, (30, 40, 80))
    char(c, 'aibek', 900, 1950, 2.0, t, face='sleep' if t < 1.6 else 'cool')
    k = sg(t, 0.2, 1.0)
    hx, hy = lerp(1700, 1300, k), 760
    c.ell(hx, hy, 90, 60, (230, 190, 150), 6)
    c.rect(hx + 40, hy - 40, hx + 420, hy + 40, (40, 120, 70), 6, r=20)
shot('12.5', [], dur=2.8, fg=fg_12_5, cam=push(1.0, 1.06, 1000, 560), clock=FIX("00:00:04"), cnt='23g', look='warm',
     sfx=[('heartbeat', 0, 1.4)])

def fg_12_6(c, t, T, S):
    up = sg(t, 0, 1.0)
    char(c, 'aibek', 960, 1180, 0.85, t, watch=True, arms='up' if up > 0.5 else 'down', face='cool', talk=S.sp(100))
    if t > S.L(100)[1]:
        gold_wave(c, sg(t, S.L(100)[1], S.L(100)[1] + 1.4), 960 - 185 * 0.85, 1180 - 850 * 0.85)
shot('12.6', [100], pre=1.2, post=1.0, bg=lambda c: (L_square_night(c, billboard_on=True)), fg=fg_12_6,
     cam=lambda t, T: (1.0 + 0.05 * E(t / T), 960, 600), clock=DOWN(3, 1.4, 0, 1), cnt=CNT('23g', [(100, 24)]),
     sfx=[('magic', 'L100', 1.2), ('boom', 'L100+0.2', 1)])

def fg_12_7(c, t, T, S):
    # top view of the city: golden wave washes everything, watch turns to dust
    k = sg(t, 0.3, 2.6)
    gold_wave(c, k, 960, 540, n=4)
    if t > 2.6:
        rnd = random.Random(1)
        for i in range(90):
            a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(150, 700)
            r = (t - 2.6) * v
            c.ell(960 + math.cos(a) * r, 540 + math.sin(a) * r - (t - 2.6) * 120, 6, 6, (240, 190, 70))
    else:
        magic_watch(c, 960, 540, 120, t)
shot('12.7', [], dur=6.2, bgs=[lambda c: L_square_night(c), lambda c: L_square_night(c, ad=True)], bgsel=lambda t, T: 0 if t < 2.0 else 1, fg=fg_12_7, cam=push(1.2, 1.0),
     clock=lambda t: "00:00:00" if t < 2.6 else None, cnt=lambda t: 24 if t < 2.6 else None, hud=True,
     sfx=[('tick', 0, 0.3), ('bell', 0.3, 2), ('boom', 4.4, 1.6)])

def fg_12_8(c, t, T, S):
    a = S.L(104)[1]
    hug = sg(t, a + 0.2, a + 1.2)
    night_crowd(c, t, seed=13, rows=((800, 0.34), (860, 0.4)), face='smile')
    mx = lerp(lerp(1500, 1300, sg(t, 0, 1.2)), 1060, hug)
    char(c, 'mama', mx, 980, 0.62, t,
         talk=SP(S, 101, 103), face='happy', tears=True)
    char(c, 'aibek', lerp(700, 880, hug), 980, 0.6, t, face='happy', tears=True, talk=SP(S, 102, 104), arms='hips' if hug > 0.8 else 'down')
shot('12.8', [101, 102, 103, 104], pre=1.4, post=1.8, bg=lambda c: L_square_night(c, ad=True), fg=fg_12_8, cam=push(1.0, 1.12, 960, 560),
     hud=True, clock=None, cnt=None, look='warm', sfx=[('dombra', 'L104+0.2', 3)])

def fg_12_9(c, t, T, S):
    char(c, 'erlan', 1200, 980, 0.62, t, face='happy', talk=S.sp(105), arms='point' if t < 1.2 else 'down')
    char(c, 'aibek', 760, 980, 0.6, t, face='happy')
shot('12.9', [105], pre=0.8, post=0.6, bg=lambda c: L_square_night(c, ad=True), fg=fg_12_9, cam=push(1.05, 1.12, 960, 560), hud=True,
     clock=None, cnt=None, look='warm')

def fg_12_10(c, t, T, S):
    c.rect(0, 0, W, H, (60, 70, 120))
    glow(c, 960, 500, 600, (255, 220, 150), 70)
    char(c, 'dana', 960, 1950, 2.0, t, face='smile', talk=S.sp(106))
shot('12.10', [106], pre=0.4, post=1.2, fg=fg_12_10, cam=push(1.0, 1.06, 960, 440), hud=True, clock=None, cnt=None, look='warm')

def fg_12_11(c, t, T, S):
    night_crowd(c, t, seed=21, spread=sg(t, 0, T) * 0.3, face='happy')
    char(c, 'ata', 840, 1010, 0.52, t)
    char(c, 'aibek', 960, 1010, 0.5, t, face='happy')
    char(c, 'mama', 1080, 1010, 0.52, t, face='happy')
shot('12.11', [107], pre=0.6, post=1.6, bg=lambda c: L_square_night(c, ad=True), fg=fg_12_11,
     cam=lambda t, T: (lerp(1.2, 1.0, E(t / T)), 960, lerp(760, 480, E(t / T))), hud=True, clock=None, cnt=None,
     sfx=[('murmur', 0, 8)])

# ================================================================= 13. EPILOGUE
def fg_13_1(c, t, T, S):
    char(c, 'aibek', 760, 900, 0.62, t, face='happy', arms='bags')
    for i in range(3):
        c.ell(700 + i * 40, 600 - (t * 60 + i * 30) % 80, 12, 12, None, 3, outline=(200, 230, 250))
    char(c, 'mama', 1400, 900, 0.64, t, face='happy', arms='point' if t > 2 else 'down')
shot('13.1', [], dur=4.4, bg=lambda c: L_kitchen(c, 'morning'), fg=fg_13_1, cam=push(1.0, 1.05), tag="КЕЛЕСІ КҮН · 08:00", hud=True,
     clock=None, cnt=None, trans='fade', look='warm', sfx=[('dombra', 0, 4.4)])

def fg_13_2(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (50, 150, 70))
        c.text(x + w / 2, y + h / 2, "0 : 1", 80, fill=(255, 214, 40), stroke=5, path=FB)
    tv(c, 760, 300, 400, 220, scr)
    jump = abs(math.sin(t * 7)) * 90
    char(c, 'erlan', 1250, 900 - jump, 0.62, t, arms='up', face='happy')
    char(c, 'aibek', 700, 900, 0.62, t, face='happy', talk=S.sp(108), arms='down')
shot('13.2', [108], pre=1.2, post=1.0, bg=L_erlan_room, fg=fg_13_2, cam=push(1.0, 1.05), hud=True, clock=None, cnt=None, trans='whip',
     sfx=[('goal', 0.2, 1), ('cheer', 0.4, 1.5)])

def fg_13_3(c, t, T, S):
    def scr(x, y, w, h):
        c.rect(x, y, x + w, y + h, (30, 60, 120))
        char(c, 'anchor', x + w * 0.5, y + h + 480, 1.2, t, talk=S.sp(109))
        c.rect(x, y + h - 110, x + w, y + h - 40, (200, 40, 40))
        c.text(x + w / 2, y + h - 75, "КӨРШІ ҚАЛАДА ОҒАШ ОҚИҒА", 34, path=FB)
    tv(c, 560, 120, 800, 520, scr, live=True)
    look = t > S.L(109)[1]
    char(c, 'ata', 1560, 1060, 0.6, t, talk=S.sp(110), flip=look)
    char(c, 'aibek', 340, 1060, 0.6, t, face='surprised' if look else 'smile')
shot('13.3', [109, 110], pre=0.4, post=0.6, gap=0.8, bg=L_tv_room, fg=fg_13_3, cam=push(1.0, 1.06), hud=True, clock=None, cnt=None,
     sfx=[('news', 0, 1)])

def fg_13_4(c, t, T, S):
    char(c, 'aibek', 960, 1300, 1.3, t, face='cool', talk=S.sp(111))
    if t > S.L(112)[0]:
        glow(c, 1400, 380, 160, (255, 210, 90), int(120 * sg(t, S.L(112)[0], S.L(112)[0] + 2)))
shot('13.4', [111, 112], pre=0.5, post=1.2, bg=lambda c: L_city_window(c, billboard_lit=False), fg=fg_13_4, cam=push(1.0, 1.08, 960, 460),
     hud=True, clock=None, cnt=None, sfx=[('magic', 'L112+1.5', 1.5), ('choir_dark', 'L112+2.5', 3)])

def fg_cta(c, t, T, S):
    c.rays((220, 60, 60), (240, 90, 80), cx=960, cy=540, n=20, rot=t * 0.4)
    title_card(c, "Сен 24 сағат бойы не бұйырар едің?", pop(t, 0.3), 200, 76, (255, 255, 255))
    title_card(c, "КОММЕНТКЕ ЖАЗ!", pop(t, 1.2), 340, 100, (255, 214, 40))
    char(c, 'aibek', 960, 1120, 0.55, t, face='happy', arms='wave', talk=S.sp(113))
    if t > S.L(114)[0]:
        k = pop(t, S.L(114)[0], 0.3)
        c.rect(1380, 820 - 50 * k, 1380 + 420 * k, 820 + 50 * k, (220, 40, 40), 5, r=40)
        if k > 0.7:
            c.text(1590, 822, "ЖАЗЫЛУ", 46, path=FB)
shot('CTA', [113, 114], pre=0.3, post=1.6, fg=fg_cta, cam=hold(1.0), hud=True, clock=None, cnt=None, trans='flash',
     sfx=[('pop', 0.3, 1), ('pop', 1.2, 1), ('pop', 'L114', 1)])

# ---------------------------------------------------------------- music moods
MOODS = {'1': 'tension', '2': 'warm', '3': 'playful', '4': 'playful', '5': 'playful', '6': 'playful', '7': 'playful',
         '8': 'tension', '9': 'warm', '10': 'warm', '11': 'upbeat', '12': 'tension', '13': 'warm', 'CTA': 'upbeat'}
SILENT = {'8.5c', '1.5', '2.3', '5.3', '5.4', '6.4', '7.3', '7.4', '8.4', '8.5b', '9.1', '9.2', '9.2b', '9.3', '9.4', '12.3', '12.4', '12.5',
          '12.6', '12.7', '12.8', '10.3', '10.3b'}

# location ambience (quiet beds under each shot; see render.ambience)
_AMB_SCENE = {'1': 'night_out', '2': 'room_night', '3': 'room_day', '4': 'street', '5': 'room_day', '6': 'room_day',
              '7': 'room_day', '8': 'city', '9': 'room_day', '10': 'nature', '11': 'room', '12': 'night_out', '13': 'room_day'}
_AMB_SHOT = {'8.5c': None, '1.5': None, 'CTA': None, '6.2': 'day_out', '6.3': 'day_out', '7.2': None, '8.5b': 'room', '10.3': 'river',
             '11.2': 'street_eve', '11.2b': 'street_eve', '11.2c': 'street_eve', '11.3': 'night_out', '11.4': 'night_out',
             '11.5': 'room_night', '11.5b': 'room_night', '13.3': 'room', '4.3': 'room'}
def amb_for(i):
    if i in _AMB_SHOT: return _AMB_SHOT[i]
    for k in sorted(_AMB_SHOT, key=len, reverse=True):
        if i.startswith(k) and not i[len(k):len(k) + 1].isdigit(): return _AMB_SHOT[k]
    return _AMB_SCENE.get(i.split('.')[0])
