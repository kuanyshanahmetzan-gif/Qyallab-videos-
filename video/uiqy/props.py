"""Characters, props and small helpers of «Егер сен байдың баласы болсаң ше?»."""
from story import *   # noqa
from story import _cv, _g, _say
from places import *   # noqa
import world
NIGHT_L = (188, 192, 236); EVE = (255, 222, 204); DARK_L = (150, 152, 205); COR_L = (232, 222, 228)

# ================================================================ characters
def _breath(x, s, kw): return 0 if kw.get('walk') is not None or kw.get('pose') == 'sit' else math.sin(Q.STATE.get('T', 0) * 2.3 + x * .013) * 3.5 * s
def bai(c, x, y, s, t=0, face="smile", arms="down", **kw): c.aibek(x, y, s, t, face=face, arms=_g("bai", arms), cap=False, shirt=(250, 250, 250), chapan=(44, 54, 92), pants=(36, 42, 70), tie=True, suit=True, ornament=False, hair=(40, 32, 28), mustache=(55, 40, 32), talk=_say(c, "bai", x, y, s, kw.get("pose", "stand")), **kw)
def butler(c, x, y, s, t=0, face="smile", arms="down", glasses=True, role="butler", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(250, 250, 250), chapan=(44, 44, 54), pants=(34, 34, 44), tie=True, suit=True, ornament=False, glasses=glasses, hair=(196, 196, 202), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
def sec(c, x, y, s, t=0, face="cool", arms="down", **kw): c.aibek(x, y, s, t, face=face, arms=_g("sec", arms), cap=False, dress=(74, 84, 116), ornament=False, hair=(96, 50, 34), long_hair=True, glasses=True, talk=_say(c, "sec", x, y, s, kw.get("pose", "stand")), **kw)
def keeper(c, x, y, s, t=0, face="smile", arms="down", **kw): c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(70, 190, 110), pants=(40, 60, 50), ornament=False, hair=(60, 40, 28), talk=_say(c, "keep", x, y, s), **kw)
def player(c, x, y, s, t=0, face="smile", arms="down", k=0, **kw): c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(236, 190, 40), pants=(30, 50, 110), ornament=False, hair=[(40, 30, 25), (110, 70, 40), (20, 20, 20), (150, 110, 60)][k % 4], talk=_say(c, f"pl{k}", x, y, s), **kw)
@disk
def toque_spr():
    A = Art(280, 240, SS, 140, 210); [A.ball(x, y, r, r * .85, (252, 252, 250), 4, 16) for x, y, r in ((-62, -112, 52), (62, -112, 52), (0, -140, 62))]; A.solid([(-84, -100), (84, -100), (88, 0), (-88, 0)], (250, 250, 248), 10, ow=0); A.line([(-86, -80), (-90, 0), (90, 0), (86, -80)], INK, 4); [A.line([(x, -70), (x, -34)], (206, 206, 212), 3) for x in (-50, -18, 18, 50)]; A.box(-90, -30, 90, 0, (252, 252, 252), 5, 4); return A.img
def tinted(key, im, amb):
    if not amb: return im
    k = ('tint', key, amb)
    if k not in _rs: q = ImageChops.multiply(im.convert('RGB'), Image.new('RGB', im.size, amb)).convert('RGBA'); q.putalpha(im.getchannel('A')); _rs[k] = q
    return _rs[k]
from art import _rs
def chef(c, x, y, s, t=0, face="happy", arms="down", tray=False, k=0, role=None, **kw):
    c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(248, 248, 246), pants=(70, 74, 90), ornament=False, hair=[(60, 40, 30), (30, 26, 26), (120, 80, 50)][k % 3], mustache=((50, 36, 30) if k % 3 == 1 else None), talk=_say(c, role or f"chef{k}", x, y, s, kw.get("pose", "stand")), **kw)
    im = scaled(('toque', round(s, 2), c.amb), tinted('toque', toque_spr(), c.amb), s); yy = y - 752 * s + _breath(x, s, kw) + (150 * s if kw.get('pose') == 'sit' else 0); paste(c, im, x - 140 * s, yy - 210 * s)
    if tray: cloche(c, x, y - 440 * s, s * .9)
@disk
def cloche_spr(): A = Art(400, 240, SS, 200, 200); A.solid([(math.cos(a) * 140, -14 + math.sin(a) * 124) for a in np.linspace(math.pi, 2 * math.pi, 30)], (214, 220, 230), 30, ow=4, lit=.7); A.ball(0, -146, 15, 15, (230, 190, 90), 3); A.solid(spline([(-185, -16), (185, -16), (160, 14), (-160, 14)]), (222, 226, 234), 7, ow=4); return A.img
def cloche(c, x, y, s): paste(c, scaled(('cloche', round(s, 2), c.amb), tinted('cloche', cloche_spr(), c.amb), s), x - 200 * s, y - 200 * s)
def bald(c, x, y, s, t, face, arms, **kw): c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(70, 80, 100), tie=True, ornament=False, hair=(246, 197, 154), pants=(50, 55, 70), talk=0, **kw); c.ell(x - 36 * s, y - 772 * s, 22 * s, 9 * s, (255, 236, 214))
@disk
def wig_spr(col): A = Art(300, 170, SS, 150, 130); A.solid(spline([(-122, 10), (-128, -50), (-80, -104), (0, -118), (80, -104), (128, -50), (122, 10), (92, -34), (40, -52), (-20, -46), (-86, -26)]), col, 20, ow=5); [A.line(spline([(x, -96), (x + 16, -76), (x + 12, -54)], 5, False), tuple(int(v * .75) for v in col), 4) for x in (-70, -34, 4, 44)]; return A.img
def wig(c, x, y, s, rot=0, col=(110, 78, 52)): im = scaled(('wig', col, round(s, 2)), wig_spr(col), s, False, int(rot / 10) * 10); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)

# ================================================================ things
@disk
def boot_spr(col):
    A = Art(520, 330, SS, 260, 260); d = tuple(int(v * .55) for v in col)
    [A.solid([(x - 17, 16), (x + 17, 16), (x + 11, 46), (x - 11, 46)], (54, 54, 62), 4, ow=3) for x in (-168, -112, 40, 100, 158)]; A.solid(spline([(-206, 14), (-204, -8), (0, -6), (214, -14), (232, 4), (212, 24), (0, 26), (-190, 28)]), (240, 240, 244), 6, ow=4)
    A.solid(spline([(-206, 6), (-212, -70), (-190, -150), (-130, -176), (-66, -158), (-24, -112), (60, -84), (160, -66), (222, -34), (226, 4), (100, 10), (-80, 10)]), col, 28, ow=5, lit=.5); A.solid(spline([(-196, -146), (-130, -184), (-60, -160), (-90, -138), (-140, -138)]), d, 7, ow=4); A.solid(spline([(-70, -156), (-22, -118), (20, -94), (-10, -88), (-60, -112), (-92, -138)]), (250, 250, 250), 7, ow=3)
    [A.line([(-66 + j * 25, -142 + j * 14), (-90 + j * 25, -112 + j * 14)], (250, 250, 250), 8) for j in range(4)]; [A.solid([(-150 + j * 44, 4), (-126 + j * 44, 4), (-86 + j * 40, -78 + j * 6), (-108 + j * 40, -80 + j * 6)], (250, 250, 250), 3, ow=2.5) for j in range(3)]; return A.img
def boot(c, x, y, s=1.0, rot=0, col=(214, 44, 44), flip=False): im = scaled(('boot', col, round(s, 2)), boot_spr(col), s, flip, int(rot / 6) * 6); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
@disk
def gift_spr(): A = Art(440, 300, SS, 220, 270); A.solid(spline([(-180, 0), (-196, -110), (-120, -190), (-20, -150), (110, -110), (190, -70), (186, 0)], 8), ((106, 170, 220), (62, 120, 180)), 26, ow=5); [A.line([(x, -8), (x + 22, -90)], (150, 200, 236), 4) for x in (-140, -70, 60, 130)]; A.solid([(-40, 0), (-8, 0), (-30, -168), (-62, -176)], (230, 60, 70), 5, ow=3); [A.solid(spline([(-46, -170), (-46 + a * 84, -238), (-46 + a * 96, -176)]), (230, 60, 70), 9, ow=4) for a in (-1, 1)]; A.ball(-46, -176, 18, 16, (240, 90, 96), 3.5); return A.img
def gift(c, x, y, s=1.0): paste(c, scaled(('gift', s), gift_spr(), s), x - 220 * s, y - 270 * s)
@disk
def drone_spr(): A = Art(460, 200, SS, 230, 110); [A.solid(tube([(0, -10), (sx * 110, -28), (sx * 180, -34)], [15, 9, 8]), (70, 76, 90), 5, ow=3.5) for sx in (-1, 1)]; [A.box(sx * 180 - 15, -62, sx * 180 + 15, -22, (92, 98, 112), 5, 3, 5) for sx in (-1, 1)]; [A.solid(tube([(sx * 34, 12), (sx * 56, 58)], [5, 5]), (70, 76, 90), 2, ow=3) for sx in (-1, 1)]; A.solid(spline([(-74, 0), (-54, -36), (0, -46), (54, -36), (74, 0), (46, 24), (-46, 24)]), (240, 242, 246), 14, ow=4); A.ball(0, 24, 20, 18, (40, 44, 56), 3.5); A.ell(-5, 19, 6, 5, (130, 180, 230)); A.ell(-46, 0, 6, 6, (255, 70, 60)); A.ell(46, 0, 6, 6, (80, 230, 110)); return A.img
def drone(c, x, y, s, t):
    paste(c, scaled(('drone', s), drone_spr(), s), x - 230 * s, y - 110 * s)
    for sx in (-1, 1): w = abs(math.cos(t * 41 + sx)) * 74 + 8; g = _disc(int(82 * s * SS), int(9 * s * SS)); paste(c, g, x + sx * 180 * s - 82 * s, y - 73 * s); c.line([(x + sx * 180 * s - w * s, y - 64 * s), (x + sx * 180 * s + w * s, y - 64 * s)], (60, 64, 76), 4 * s)
@lru_cache(None)
def _disc(rx, ry): im = Image.new('RGBA', (2 * rx, 2 * ry + 2), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse((0, 0, 2 * rx - 1, 2 * ry), fill=(90, 96, 112, 80)); return im
@disk
def card_spr(red): A = Art(560, 360, SS, 280, 180); A.box(-260, -160, 260, 160, ((255, 224, 120), (196, 136, 34)) if not red else ((255, 90, 80), (170, 14, 24)), 14, 5, 30, lit=.6); A.box(-214, -56, -136, 6, ((236, 236, 240), (170, 174, 186)), 6, 3, 8); A.line([(-214, -25), (-136, -25)], INK, 2.5); A.line([(-175, -56), (-175, 6)], INK, 2.5); A.text(110, -104, "ШЕКСІЗ" if not red else "ҚАТЕ!", 60, INK if not red else (255, 255, 255)); A.text(-20, 58, "•••• •••• •••• ∞", 40, INK if not red else (255, 235, 230)); A.text(-140, 116, "АЙБЕК", 36, INK if not red else (255, 235, 230)); A.flat([(60, -160), (130, -160), (-10, 160), (-80, 160)], (255, 255, 255, 46)) if False else None; return A.img
def card(c, x, y, s=1.0, rot=0, red=False): im = scaled(('card', red, round(s, 2)), card_spr(red), s, False, int(round(rot / 3) * 3)); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
ITEMS = (("ТІКҰШАҚ", "3 ЖЫЛ"), ("ФУТБОЛ КЛУБЫ", "9 ЖЫЛ"), ("АЙДАҒЫ ЖЕР", "5 ЖЫЛ"), ("ЖИРАФ", "8 АЙ"), ("БАЛМҰЗДАҚ", "12 МИНУТ"))
@disk
def chek_spr(i):
    """receipt; i = item index, -1 = the whole list, -2 = blank small one"""
    H_ = 760 if i == -1 else 520; W_ = 560 if i == -1 else 440; A = Art(W_ + 40, H_ + 60, SS, W_ / 2 + 20, 20); z = [(W_ / 2 - k * W_ / 14, H_ + (14 if k % 2 else -8)) for k in range(15)]; A.shadow([(-W_ / 2, 0), (W_ / 2, 0), (W_ / 2, H_), (-W_ / 2, H_)], 8, .4, 6, 8); A.solid([(-W_ / 2, 0), (W_ / 2, 0)] + z, ((253, 252, 246), (238, 236, 226)), 12, ow=4, tex=None); A.text(0, 54, "ЧЕК", 60, INK); [A.line([(x, 100), (x + 12, 100)], (120, 120, 126), 3) for x in range(int(-W_ / 2) + 24, int(W_ / 2) - 24, 22)]; rng = random.Random(i + 5)
    if i >= 0: A.text(0, 168, ITEMS[i][0], 38 if len(ITEMS[i][0]) > 9 else 54, INK); A.text(0, 236, "бағасы:", 34, (110, 110, 118)); A.text(0, 306, ITEMS[i][1], 78 if len(ITEMS[i][1]) < 8 else 62, (206, 40, 40)); A.text(0, 368, "әкеңнің уақыты", 34, (110, 110, 118))
    elif i == -1: [(A.text(-W_ / 2 + 30 + 118, 150 + k * 74, a, 27, INK), A.text(W_ / 2 - 100, 150 + k * 74, b, 30, (206, 40, 40)), A.line([(-W_ / 2 + 28, 186 + k * 74), (W_ / 2 - 28, 186 + k * 74)], (206, 204, 196), 2.5)) for k, (a, b) in enumerate(ITEMS)]
    else: [A.box(-W_ / 2 + 40, 140 + k * 50, -W_ / 2 + 40 + rng.uniform(150, 340), 158 + k * 50, (170, 170, 176), 0, 0) for k in range(4)]
    y = H_ - 110 if i != -1 else H_ - 60
    if i != -1: x = -150; [None for _ in ()]
    if i != -1:
        while x < 150: w = rng.choice([4, 6, 9, 12]); A.box(x, y, x + w, y + 64, INK, 0, 0); x += w + rng.choice([5, 8])
    return A.img
def chek(c, x, y, s=1.0, i=-2, rot=0): im = scaled(('chek', i, round(s, 2)), chek_spr(i), s, False, int(round(rot / 4) * 4)); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
@disk
def clock_spr():
    A = Art(860, 860, SS, 430, 430); A.ball(0, 0, 400, 400, (222, 176, 72), 6, 40); A.ball(0, 0, 352, 352, (252, 248, 236), 5, 26)
    for k in range(60): a = k * math.pi / 30; r0 = 300 if k % 5 == 0 else 322; A.line([(math.cos(a) * r0, math.sin(a) * r0), (math.cos(a) * 338, math.sin(a) * 338)], INK, 11 if k % 5 == 0 else 4)
    [A.text(math.cos(k * math.pi / 6 - math.pi / 2) * 252, math.sin(k * math.pi / 6 - math.pi / 2) * 252, str(k), 58, INK) for k in range(1, 13)]; return A.img
def clock(c, x, y, s, h, m, sec_=None):
    paste(c, scaled(('clock', round(s, 2)), clock_spr(), s), x - 430 * s, y - 430 * s); hd = lambda a, L, w, col=INK, b=-40: c.line([(x + math.cos(a) * b * s, y + math.sin(a) * b * s), (x + math.cos(a) * L * s, y + math.sin(a) * L * s)], col, w * s); q = math.pi / 2
    hd((h % 12 + m / 60) * math.pi / 6 - q, 190, 24); hd(m * math.pi / 30 - q, 290, 15)
    if sec_ is not None: hd(sec_ * math.pi / 30 - q, 310, 6, (214, 40, 40), -70)
    c.ell(x, y, 20 * s, 20 * s, (214, 40, 40), 4 * s)
@disk
def device_spr(w, h, r=36): A = Art(w + 80, h + 80, SS, w / 2 + 40, h / 2 + 40); A.shadow([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], 14, .5, 6, 12); A.box(-w / 2 - 22, -h / 2 - 22, w / 2 + 22, h / 2 + 22, ((66, 70, 82), (24, 26, 34)), 10, 5, r); A.box(-w / 2, -h / 2, w / 2, h / 2, (10, 12, 18), 0, 2, r * .5); return A.img
def device(c, x, y, w, h, fn=None, r=36):
    paste(c, device_spr(w, h, r), x - w / 2 - 40, y - h / 2 - 40)
    if fn: inside(c, (x - w / 2 + 3, y - h / 2 + 3, x + w / 2 - 3, y + h / 2 - 3), fn)
def inside(c, box, fn):
    """draw fn() but keep only what falls inside the box"""
    base = c.img.copy(); fn(); b = [int(v * SS) for v in box]; b = [max(0, b[0]), max(0, b[1]), min(c.img.width, b[2]), min(c.img.height, b[3])]; reg = c.img.crop(b); base.paste(reg, (b[0], b[1])); c.img = base; c.d = ImageDraw.Draw(c.img)
SKN = (244, 196, 152)
@disk
def thumb_spr(col):
    A = Art(420, 520, SS, 210, 420); A.solid(tube([(0, 90), (0, -20)], [62, 62]), col, 18, ow=5); A.solid(spline([(-84, -30), (-92, -150), (-40, -196), (40, -196), (92, -150), (88, -30), (40, 6), (-46, 6)]), SKN, 26, ow=5); A.solid(tube([(-58, -150), (-66, -230), (-52, -314)], [38, 32, 29]), SKN, 12, ow=5); A.solid(spline([(-90, -96), (-86, -182), (-30, -190), (-20, -120), (-40, -84)]), SKN, 12, ow=0); [A.solid(tube([(2, -170 + j * 44), (70, -170 + j * 44)], [23, 22]), SKN, 9, ow=4) for j in range(4)]; return A.img
def thumb(c, x, y, s=1.0, col=(9, 142, 149), flip=False): paste(c, scaled(('thumb', col, round(s, 2)), thumb_spr(col), s, flip), x - 210 * s, y - 420 * s)
@disk
def palms_spr(col, dirty):
    """two open hands seen from above, fingers up"""
    A = Art(1100, 760, SS, 550, 640); rng = random.Random(2)
    for sx in (-1, 1):
        X = lambda p: [(sx * (190 + a), b) for a, b in p]; A.solid(X([(-86, 120), (86, 120), (78, -60), (-78, -60)]), col, 30, ow=6); A.solid(X([(-72, 10), (72, 10), (70, -90), (-70, -90)]), SKN, 22, ow=0); A.line(X([(-72, -20), (-72, -90)]), INK, 6)
        for a, b, L, r in ((-74, -290, 170, 30), (-18, -308, 210, 32), (40, -300, 190, 31), (92, -272, 140, 27)): A.solid(tube(X([(a * .92, b + 60), (a, b), (a * 1.12, b - L)]), [r + 2, r, r - 5]), SKN, 13, ow=6); A.line(X([(a * 1.03 - r * .5, b - L * .45), (a * 1.03 + r * .5, b - L * .45)]), (206, 150, 112), 4)
        A.solid(tube(X([(-76, -150), (-140, -210), (-176, -290)]), [42, 34, 28]), SKN, 14, ow=6); A.solid(spline(X([(-104, -100), (-114, -250), (-60, -310), (60, -308), (118, -270), (112, -110), (60, -60), (-60, -60)])), SKN, 34, ow=0); A.line(spline(X([(-104, -110), (-60, -58), (60, -58), (112, -110), (120, -262)]), 8, False), INK, 6); [A.line(spline(X(q), 8, False), (206, 150, 112), 5) for q in ([(-90, -210), (-20, -180), (30, -90)], [(100, -230), (20, -246), (-60, -230)], [(104, -180), (30, -196), (-30, -160)])]
        if dirty:
            for _ in range(26): a, b = rng.uniform(-100, 100), rng.uniform(-480, -80); r = rng.uniform(8, 26); lay = Art(1100, 760, SS, 550, 640); lay.ell(sx * (190 + a), b, r, r * rng.uniform(.4, .9), (44, 38, 36, 150)); lay.img.putalpha(ImageChops.multiply(lay.img.getchannel('A').filter(ImageFilter.GaussianBlur(3 * SS)), A.img.getchannel('A'))); A.img.alpha_composite(lay.img)
    return A.img
def palms(c, x, y, s=1.0, col=(80, 110, 160), dirty=True): paste(c, scaled(('palms', col, dirty, s), palms_spr(col, dirty), s), x - 550 * s, y - 640 * s)
@disk
def rag_spr(): A = Art(560, 360, SS, 280, 180); A.solid(spline([(-230, -80), (-120, -140), (0, -96), (130, -146), (236, -70), (210, 40), (240, 120), (90, 96), (-30, 144), (-140, 90), (-236, 116), (-206, 10)]), (226, 214, 190), 26, ow=6); [A.line(spline(q, 8, False), (176, 160, 134), 4) for q in ([(-160, -90), (-90, 0), (-120, 80)], [(20, -80), (50, 10), (10, 110)], [(150, -100), (120, 0), (170, 80)])]; [A.ell(x, y, r, r * .6, (70, 60, 56, 150)) for x, y, r in ((-70, -40, 36), (90, 30, 44), (-20, 70, 26), (160, -30, 22))]; return A.img
def rag(c, x, y, s=1.0, rot=0): im = scaled(('rag', s), rag_spr(), s, False, int(rot / 4) * 4); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
@disk
def cone_spr(): A = Art(200, 340, SS, 100, 250); A.solid([(-48, -40), (48, -40), (4, 80), (-4, 80)], (222, 160, 88), 10, ow=4); [A.line([(-40 + k * 22, -36), (-8 + k * 9, 40)], (176, 116, 56), 3) for k in range(4)]; [A.ball(x, y, 46, 42, col, 4, 16) for x, y, col in ((-26, -66, (255, 236, 200)), (28, -68, (240, 150, 170)), (0, -116, (150, 100, 70)))]; return A.img
def cone(c, x, y, s=1.0): paste(c, scaled(('cone', s), cone_spr(), s), x - 100 * s, y - 250 * s)
@disk
def brush_spr(): A = Art(560, 140, SS, 280, 70); A.solid(tube([(-250, 10), (0, 4), (190, 0)], [16, 13, 12]), (70, 150, 220), 7, ow=4); A.solid(tube([(170, 0), (260, 0)], [16, 16]), (240, 244, 250), 6, ow=4); [A.box(168 + k * 16, -48, 182 + k * 16, -10, (250, 252, 255), 3, 2) for k in range(6)]; A.solid(spline([(170, -50), (200, -74), (236, -62), (266, -50), (220, -42)]), (150, 220, 210), 8, ow=3); return A.img
def brush(c, x, y, s=1.0, rot=0): im = scaled(('brush', s), brush_spr(), s, False, int(rot)); paste(c, im, x - im.width / SS / 2, y - im.height / SS / 2)
def bottom_desk(c, x0, x1, y, col=(120, 74, 44)): paste(c, places._desk(int(x1 - x0), col), x0, y)
import places
def helmet(c, x, y, s):
    """glass space helmet over a head (feet at x, y)"""
    hy = y - 690 * s; k = ('helm', round(s, 2))
    if k not in _rs: r = 190 * s; A = Art(2 * r + 12, 2 * r + 12, SS, r + 6, r + 6); A.ell(0, 0, r, r, (190, 224, 255, 50)); A.d.ellipse([6 * SS, 6 * SS, (2 * r + 6) * SS, (2 * r + 6) * SS], outline=(238, 244, 255, 255), width=int(9 * s * SS)); A.line([(math.cos(a) * r * .8, math.sin(a) * r * .8) for a in np.linspace(3.5, 4.5, 14)], (255, 255, 255, 220), 14 * s); _rs[k] = A.img
    paste(c, _rs[k], x - 190 * s - 6, hy - 20 * s - 190 * s - 6); c.rect(x - 90 * s, hy + 130 * s, x + 90 * s, hy + 160 * s, (226, 230, 238), 5 * s, r=12 * s)
def spit(c, x, y, k, d=-1):
    """sneeze spray"""
    rng = random.Random(4)
    for j in range(26): a = rng.uniform(-.45, .45); L = rng.uniform(80, 520) * k; r = rng.uniform(5, 15) * (1.2 - k * .6); c.ell(x + d * math.cos(a) * L, y + math.sin(a) * L + 60 * k * k, r, r, (222, 240, 250), 2.5)
def rider(c, x, y, s, t, phase=None, neck=0, mood='calm', face="scared", arms="down", ap=False, a=None, sw=0, **kw):
    """Aibek on the giraffe's back, with the apple on a stick when ap"""
    (sx, sy), (hx, hy) = giraffe(c, x, y, s, phase, neck, mood); a = a or .62 * s; aibek(c, sx, sy + 112 * a, a, t, face=face, arms="point" if ap else arms, pose="sit", **kw)
    if ap: h = (sx + 339 * a, sy + (112 - 476) * a); e = (hx + 340 * s, hy - 170 * s + math.sin(t * 9) * 6); c.line([h, e], INK, 15 * s); c.line([h, e], (170, 116, 66), 8 * s); d = math.sin(t * 7) * 18 * s; c.line([e, (e[0] + d, e[1] + 150 * s)], (240, 240, 240), 3.5 * s); apple(c, e[0] + d, e[1] + 190 * s, 1.1 * s)
    return hx, hy
def chefs_run(c, t, x0, n=5, y=1020, s=.42, gap=150, face="happy"):
    for k in range(n): chef(c, x0 - k * gap + math.sin(t * 5 + k) * 14, y + (k % 3) * 16 - 16, s, t + k, face=face, arms="phone", tray=True, k=k, walk=t * 13 + k, role="kids" if k == 0 else None)

@disk
def apple_spr(): A = Art(240, 260, SS, 120, 140); A.solid(tube([(2, -60), (8, -96), (22, -118)], [7, 6, 6]), (104, 68, 40), 3, ow=4); A.solid(spline([(14, -92), (46, -124), (88, -118), (60, -86)]), (96, 176, 70), 9, ow=4); A.solid(spline([(0, -70), (46, -84), (92, -48), (90, 24), (48, 82), (0, 74), (-48, 82), (-90, 24), (-92, -48), (-46, -84)]), ((232, 60, 48), (176, 22, 30)), 30, ow=5, lit=.7); A.ell(-46, -34, 15, 24, (255, 210, 196, 150)); return A.img
def apple(c, x, y, s=1.0): paste(c, scaled(('apple', round(s, 2)), apple_spr(), s * .36), x - 120 * s * .36, y - 140 * s * .36)
