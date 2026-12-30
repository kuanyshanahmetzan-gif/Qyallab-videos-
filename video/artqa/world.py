"""World kit for «Егер сен өте ақылды болсаң ше?» (16:9). Coordinates in 1920x1080 units."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
from qlab import *   # noqa

WHITE = (255, 255, 255)
RED = (220, 50, 50)


# ---------------------------------------------------------------- characters
import qlab as Q

def _short(txt):
    for sep in ('?', '!', '.'):
        i = txt.find(sep)
        if 8 < i < 60:
            return txt[:i + 1]
    w = txt.split()
    return ' '.join(w[:7]) + ('...' if len(w) > 7 else '')

def _say(c, role, x, y, s, pose="stand"):
    """returns mouth openness for `role`; queues a cloud with its words above the head."""
    st = Q.STATE
    FRAME_CHARS.append((x, y, s, role))
    HEADS.append((x, y - (845 - (150 if pose == "sit" else 0)) * s, s, role))
    if role is None or (st["role"] != role and not (st["role"] == "both" and role in ("aibek", "dad"))):
        return 0.0
    top = y - (845 - (150 if pose == "sit" else 0)) * s
    if st.get("bubble", True):
        BUBBLES.append((x, top, _short(st["text"]), st["t0"]))
    return st["talk"]

BUBBLES = []
KEEP = []            # things no cloud may cover
TAGR = []            # rectangles of the night counters drawn this frame
OVR = {}            # role -> balance set by the scene this frame
FROZEN = []         # x of characters frozen this frame (their balance shows 0 ₸)
HEADS = []          # (x, head_top_y, scale, role): where the balance tags go
FRAME_CHARS = []    # (x, feet_y, scale, role) of every character drawn this frame (used by vertical reframing)
DRAWN_BUBBLES = []  # (head_x, bubble_x, bubble_w) of clouds drawn this frame
VWIN = None         # (x0, x1) visible world window when rendering 9:16 parts; clouds are kept inside it
VIEW = [0, 0, 1920, 1080]   # world window seen by the camera this frame (set by the engine)
BUSY = []                   # screen rectangles taken by overlays (logo, clock, counter, subtitles)
def _ov(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
def draw_bubbles(c):
    """speech clouds: above the head or beside it, wherever they cover no face, no overlay and stay in view."""
    DRAWN_BUBBLES.clear()
    T = Q.STATE["T"]; vx0, vy0, vx1, vy1 = VIEW
    if VWIN is not None: vx0, vx1 = max(vx0, VWIN[0]), min(vx1, VWIN[1])
    z = (VIEW[2] - VIEW[0]) / 1920
    busy = [(VIEW[0] + r[0] * z, VIEW[1] + r[1] * z, VIEW[0] + r[2] * z, VIEW[1] + r[3] * z) for r in BUSY] + list(TAGR) + list(KEEP)
    heads = [(hx - 135 * s, top - 5, hx + 135 * s, top + 285 * s) for hx, top, s, _ in HEADS]
    for x, top, txt, t0 in BUBBLES:
        k = pop(T, t0 + 0.15, 0.3)
        if k <= 0: continue
        size = 34; mw = min(500, (vx1 - vx0) - 150)
        hs = next((s for hx, tp, s, _ in HEADS if abs(hx - x) < 2 and abs(tp - top) < 2), 1.0)
        best = None
        for m in (mw, 330):
            lines = c.wrap(txt, size, m); bw = max(c.tw(l, size) for l in lines) + 90; bh = len(lines) * size * 1.25 + 60
            hw, hh = bw * 0.45 + bh * 0.38 + 8, bh * 0.8 + 8; side = hw + 150 * hs
            for n, (px, py) in enumerate(((x, top - 50 - hh), (x - side * 0.7, top - 40 - hh), (x + side * 0.7, top - 40 - hh), (x - side, top + 60 * hs), (x + side, top + 60 * hs),
                                          (x - side, top + 330 * hs), (x + side, top + 330 * hs))):
                qx = clamp(px, vx0 + hw + 10, max(vx0 + hw + 10, vx1 - hw - 10)); qy = clamp(py, vy0 + hh + 10, vy1 - hh - 10); r = (qx - hw, qy - hh, qx + hw, qy + hh)
                cost = sum(_ov(r, h) for h in heads) * 3 + sum(_ov(r, q) for q in busy) * 3 + n * 400 + (900 if m == 330 else 0) + math.hypot(qx - x, qy - top) * 4
                if best is None or cost < best[0]: best = (cost, qx, qy, m, bw, bh)
        _, bx, by, m, bw, bh = best
        DRAWN_BUBBLES.append((x, bx, bw))
        above = by < top - 20
        tl = (clamp((x - bx) / (bw * 0.35 + 30), -1, 1), 1) if above else ((1 if x > bx else -1) * (bw * 0.45 + bh * 0.38 + 16) / (bw * 0.35), 0.35)
        thought(c, bx, by, txt, size, maxw=m + 20, sc=k, tail=tl)
    BUBBLES.clear()

def _g(role, arms):
    """talking gestures: a speaker with hanging arms moves them while speaking."""
    st = Q.STATE
    if role and st.get("role") == role and arms == "down":
        return ("down", "shrug", "down", "point")[int((st["T"] - st["t0"]) / 1.4) % 4]
    return arms

def aibek(c, x, y, s, t=0, role="aibek", **kw):
    kw["arms"] = _g(role, kw.get("arms", "down"))
    c.aibek(x, y, s, t, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def _ch(role):
    return role

def mama(c, x, y, s, t=0, face="smile", arms="down", role="mama", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), scarf=True, dress=(130, 70, 160), ornament=False,
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def aje(c, x, y, s, t=0, face="smile", arms="down", role="aje", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), scarf=((240, 240, 235), (110, 130, 200)), dress=(50, 105, 85),
            ornament=False, glasses=True, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def dauren(c, x, y, s, t=0, face="smile", arms="down", role="dauren", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(240, 130, 40), ornament=False, hair=(90, 60, 40),
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def girl(c, x, y, s, t=0, face="smile", arms="down", role="girl", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, dress=(70, 130, 220), ornament=False, hair=(60, 35, 25),
            long_hair=True, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def boy2(c, x, y, s, t=0, face="smile", arms="down", role="boy2", **kw):   # another classmate
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(120, 80, 170), ornament=False, hair=(30, 25, 25),
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def saule(c, x, y, s, t=0, face="smile", arms="down", role="saule", **kw):   # maths teacher
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, dress=(190, 70, 90), ornament=False, hair=(40, 30, 30),
            long_hair=True, glasses=True, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def director(c, x, y, s, t=0, face="smile", arms="down", role="director", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(70, 80, 100), tie=True, ornament=False,
            hair=(150, 150, 150), pants=(50, 55, 70), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def komissia(c, x, y, s, t=0, face="think", arms="down", role="komissia", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(245, 245, 245), tie=True, glasses=True,
            ornament=False, hair=(40, 40, 40), pants=(40, 40, 50), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def prof(c, x, y, s, t=0, face="surprised", arms="down", variant=0, role=None, **kw):
    hair = [(220, 220, 220), (120, 90, 60), (90, 90, 90)][variant % 3]
    shirt = [(150, 110, 80), (90, 110, 140), (120, 130, 90)][variant % 3]
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=shirt, ornament=False, hair=hair, glasses=True,
            beard=(hair if variant != 1 else False), pants=(70, 65, 60),
            talk=_say(c, role or f"prof{variant % 3}", x, y, s, kw.get("pose", "stand")), **kw)

def einstein(c, x, y, s, t=0, face="smile", arms="down", **kw):
    w = (238, 238, 238)
    c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(150, 150, 165), pants=(70, 70, 80), ornament=False,
            hair=w, wild_hair=w, mustache=w, **kw)

def thug(c, x, y, s, t=0, face="think", arms="down", variant=0, role=None, **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(30, 30, 36), pants=(25, 25, 30), ornament=False,
            hair=(20, 20, 20), glasses=True, beard=((40, 35, 35) if variant else False),
            talk=_say(c, role or f"thug{variant}", x, y, s, kw.get("pose", "stand")), **kw)

def suit(c, x, y, s, t=0, face="smile", arms="down", col=(40, 50, 80), hair=(50, 40, 30), role=None, **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=col, tie=True, ornament=False, hair=hair,
            pants=(35, 40, 55), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def relative(c, x, y, s, t=0, kind=0, face="smile", arms="down", role=None, **kw):
    k = kind % 4
    tk = _say(c, role or f"rel{k}", x, y, s, kw.get("pose", "stand"))
    role = role or f"rel{k}"
    if k == 0:   # апай
        c.aibek(x, y, s, t, face=face, arms=_g(role, arms), scarf=((60, 150, 120), (255, 255, 255)), dress=(220, 120, 60), ornament=False, talk=tk, **kw)
    elif k == 1:   # ағай
        c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(90, 140, 200), ornament=False, hair=(40, 30, 25), talk=tk, **kw)
    elif k == 2:   # жеңгей
        c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, dress=(230, 90, 140), ornament=False, hair=(30, 20, 20), long_hair=True, talk=tk, **kw)
    else:   # нағашы
        c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(110, 70, 50), ornament=False, hair=(110, 110, 110),
                hat="skullcap", talk=tk, **kw)


# ---------------------------------------------------------------- props
def glow(c, x, y, r, col, a=110):
    """soft radial glow (alpha composited)."""
    lay = Image.new('RGBA', c.img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(8, 0, -1):
        rr = r * k / 8
        d.ellipse([(x - rr) * SS, (y - rr) * SS, (x + rr) * SS, (y + rr) * SS], fill=col + (int(a / 8),))
    c.img.paste(lay, (0, 0), lay); c.d = ImageDraw.Draw(c.img)

def eye_glow(c, fx, fy, s, t, col=(80, 200, 255)):
    hy = fy - 690 * s
    for x in (-40, 40):
        glow(c, fx + x * s, hy - 6 * s, 60 * s * (1 + 0.1 * math.sin(t * 12)), col, 160)
        c.ell(fx + x * s, hy - 6 * s, 10 * s, 10 * s, (170, 235, 255))

def table(c, x0, x1, y, cloth=(250, 245, 235), legs=True, h=180):
    if legs:
        for x in (x0 + 40, x1 - 40):
            c.rect(x - 12, y, x + 12, y + h, (150, 100, 60), 5)
    c.rect(x0 - 10, y - 18, x1 + 10, y + 30, cloth, 6, r=8)
    # ornament band on tablecloth
    for i in range(int((x1 - x0) / 60)):
        xx = x0 + 30 + i * 60
        c.poly([(xx - 14, y + 8), (xx, y - 4), (xx + 14, y + 8), (xx, y + 20)], (200, 70, 60))

def teapot(c, x, y, s=1.0, col=(240, 240, 250), pour=0.0):
    c.ell(x, y, 55 * s, 45 * s, col, 5)
    for k in range(5):
        c.ell(x - 30 * s + k * 15 * s, y, 5 * s, 5 * s, (60, 120, 200))
    c.line([(x + 50 * s, y - 5 * s), (x + 85 * s, y - 35 * s)], OUT, 18 * s)
    c.line([(x + 50 * s, y - 5 * s), (x + 85 * s, y - 35 * s)], col, 10 * s)
    c.d.arc([v * SS for v in (x - 85 * s, y - 30 * s, x - 35 * s, y + 25 * s)], 90, 270, fill=OUT, width=int(8 * s * SS))
    c.ell(x, y - 48 * s, 26 * s, 8 * s, col, 4)
    c.ell(x, y - 58 * s, 7 * s, 7 * s, col, 4)

def cup(c, x, y, s=1.0, steam=0.0, t=0):
    c.poly([(x - 30 * s, y - 30 * s), (x + 30 * s, y - 30 * s), (x + 22 * s, y + 10 * s), (x - 22 * s, y + 10 * s)], (255, 255, 255), 4)
    c.ell(x, y - 30 * s, 30 * s, 7 * s, (170, 90, 50), 3)
    c.poly([(x - 12 * s, y - 20 * s), (x + 12 * s, y - 20 * s), (x + 8 * s, y), (x - 8 * s, y)], (60, 120, 200))
    if steam > 0:
        for k in range(3):
            pts = [(x - 15 * s + k * 15 * s + 8 * s * math.sin(t * 3 + j * 0.8 + k), y - 45 * s - j * 14 * s) for j in range(6)]
            c.line(pts, (255, 255, 255, ), 4 * s * steam)

def baursak(c, x, y, r=18):
    c.ell(x, y, r, r * 0.85, (225, 160, 70), 3)
    c.ell(x - r * 0.25, y - r * 0.25, r * 0.35, r * 0.25, (245, 200, 120))

def baursak_pile(c, x, y, n, r=20):
    """pile of n baursaks centred at x, bottom y."""
    rng = random.Random(4)
    pos = []
    row, k = 0, 0
    per = [6, 5, 4, 3, 2, 1, 1]
    for row, m in enumerate(per):
        for j in range(m):
            pos.append((x + (j - (m - 1) / 2) * r * 1.8 + rng.uniform(-3, 3), y - r - row * r * 1.45))
    c.ell(x, y + 4, r * 6.5, r * 1.3, (240, 240, 245), 5)
    for p in pos[:n]:
        baursak(c, p[0], p[1], r)

def book(c, x, y, w=120, h=160, col=(160, 40, 50), open_=False, title=""):
    if open_:
        c.poly([(x - w, y - h / 2), (x, y - h / 2 + 12), (x, y + h / 2 + 12), (x - w, y + h / 2)], (250, 248, 240), 4)
        c.poly([(x + w, y - h / 2), (x, y - h / 2 + 12), (x, y + h / 2 + 12), (x + w, y + h / 2)], (250, 248, 240), 4)
        for k in range(7):
            yy = y - h / 2 + 30 + k * (h - 50) / 7
            c.line([(x - w + 18, yy), (x - 18, yy + 6)], (180, 180, 190), 3)
            c.line([(x + 18, yy + 6), (x + w - 18, yy)], (180, 180, 190), 3)
    else:
        c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, 5, r=6)
        c.rect(x - w / 2 + 10, y - h / 2 + 18, x + w / 2 - 10, y - h / 2 + 30, (240, 200, 60))
        if title:
            c.text(x, y, title, h * 0.2, fill=(250, 230, 160), path=FB)

def page(c, x, y, ang, s=1.0):
    pts = [(-40, -55), (40, -55), (40, 55), (-40, 55)]
    ca, sa = math.cos(ang), math.sin(ang)
    c.poly([(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts], (252, 250, 242), 3)

def brain(c, x, y, r=120, col=(245, 150, 170), t=0):
    c.ell(x, y, r * 1.25, r, col, 7)
    c.line([(x, y - r * 0.95), (x + 6, y - r * 0.4), (x - 6, y + r * 0.2), (x, y + r * 0.9)], (200, 90, 120), 6)
    for k, (dx, dy) in enumerate([(-0.7, -0.4), (-0.6, 0.3), (0.6, -0.35), (0.65, 0.3), (-0.25, -0.65), (0.3, 0.65)]):
        cx, cy = x + dx * r, y + dy * r
        c.d.arc([v * SS for v in (cx - r * 0.3, cy - r * 0.2, cx + r * 0.3, cy + r * 0.2)], 200 + k * 20, 340 + k * 20,
                fill=(200, 90, 120), width=int(6 * SS))

def flame(c, x, y, s, t, up=True):
    k = 1 + 0.15 * math.sin(t * 40)
    d = 1 if up else -1
    c.poly([(x - 30 * s, y), (x, y + d * 120 * s * k), (x + 30 * s, y)], (255, 140, 30))
    c.poly([(x - 16 * s, y), (x, y + d * 70 * s * k), (x + 16 * s, y)], (255, 230, 90))

def alarm_clock(c, x, y, s, t, ring=True):
    j = math.sin(t * 60) * 5 if ring else 0
    x += j
    for sx in (-1, 1):
        c.ell(x + sx * 34 * s, y - 52 * s, 18 * s, 18 * s, (230, 60, 60), 4)
    c.ell(x, y, 55 * s, 55 * s, (230, 60, 60), 5)
    c.ell(x, y, 42 * s, 42 * s, WHITE, 4)
    c.line([(x, y), (x, y - 28 * s)], OUT, 5 * s); c.line([(x, y), (x + 20 * s, y)], OUT, 5 * s)
    if ring:
        for sx in (-1, 1):
            for k in range(3):
                r = (70 + k * 20) * s
                c.d.arc([v * SS for v in (x - r, y - r, x + r, y + r)], (-40 if sx > 0 else 140), (40 if sx > 0 else 220),
                        fill=OUT, width=int(5 * SS))

def van(c, x, y, s=1.0, lights=True, plate="777 QYL 02", t=0):
    """black van, x = centre, y = ground; faces right."""
    c.poly([(x - 300 * s, y - 40 * s), (x - 300 * s, y - 250 * s), (x + 130 * s, y - 250 * s), (x + 230 * s, y - 150 * s),
            (x + 300 * s, y - 130 * s), (x + 300 * s, y - 40 * s)], (35, 35, 42), 7)
    c.poly([(x + 140 * s, y - 230 * s), (x + 215 * s, y - 155 * s), (x + 140 * s, y - 155 * s)], (90, 110, 140), 5)
    c.rect(x - 280 * s, y - 230 * s, x + 110 * s, y - 160 * s, (60, 60, 75), 5, r=6)
    for wx in (-190, 190):
        c.ell(x + wx * s, y - 35 * s, 52 * s, 52 * s, (20, 20, 25), 6)
        c.ell(x + wx * s, y - 35 * s, 22 * s, 22 * s, (130, 130, 140), 4)
    c.rect(x + 270 * s, y - 120 * s, x + 300 * s, y - 95 * s, (255, 240, 170) if lights else (120, 120, 120), 4)
    c.rect(x + 60 * s, y - 92 * s, x + 190 * s, y - 62 * s, WHITE, 4, r=4)
    c.text(x + 125 * s, y - 77 * s, plate, 18 * s, fill=OUT, path=FB)
    if lights:
        lay = Image.new('RGBA', c.img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.polygon([((x + 300 * s) * SS, (y - 118 * s) * SS), ((x + 900 * s) * SS, (y - 260 * s) * SS),
                   ((x + 900 * s) * SS, (y + 60 * s) * SS), ((x + 300 * s) * SS, (y - 98 * s) * SS)], fill=(255, 240, 170, 70))
        c.img.paste(lay, (0, 0), lay); c.d = ImageDraw.Draw(c.img)

def tv(c, x, y, w, h, inner):
    c.rect(x - w / 2 - 22, y - h / 2 - 22, x + w / 2 + 22, y + h / 2 + 22, (30, 30, 35), 7, r=18)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, (120, 180, 230))
    inner(x, y, w, h)
    c.rect(x - 40, y + h / 2 + 22, x + 40, y + h / 2 + 60, (30, 30, 35), 5)
    c.rect(x - 140, y + h / 2 + 56, x + 140, y + h / 2 + 72, (30, 30, 35), 5, r=6)

def camera_flash(c, t, seed=1, n=6):
    rng = random.Random(seed + int(t * 6))
    for _ in range(n):
        if rng.random() < 0.5:
            x, y = rng.uniform(100, 1820), rng.uniform(80, 700)
            glow(c, x, y, rng.uniform(60, 140), (255, 255, 255), 220)

def speedlines(c, t, col=(255, 255, 255), n=40, cx=960, cy=540, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi); r0 = 450 + ((t * 900 + rng.uniform(0, 800)) % 900)
        c.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * (r0 + 160), cy + math.sin(a) * (r0 + 160))], col, 6)

def bar(c, x, y, w, h, frac, col, label, val, t=1.0):
    c.rect(x, y - h, x + w, y, (255, 255, 255), 5, r=12)
    hh = h * frac * t
    if hh > 6:
        c.rect(x, y - hh, x + w, y, col, 5, r=12)
    c.text(x + w / 2, y + 45, label, 40, fill=WHITE, stroke=6, path=FB)
    if t > 0.3:
        c.text(x + w / 2, y - hh - 50, val, 64, fill=(255, 214, 40), stroke=8, path=FB)

def big_text(c, x, y, s, size, sc=1.0, fill=(255, 214, 40), stroke=None, path=None):
    if sc <= 0.02: return
    c.text(x, y, s, size * sc, fill=fill, stroke=(stroke if stroke is not None else size * 0.1) * sc, path=path or FB)

def label(c, x, y, s, size=34, fill=(255, 255, 255), bg=(30, 30, 40), sc=1.0):
    if sc <= 0.02: return
    size *= sc
    w = c.tw(s, size, FB) + 40 * sc
    c.rect(x - w / 2, y - size * 0.85, x + w / 2, y + size * 0.85, bg, 5, r=size * 0.6)
    c.text(x, y, s, size, fill=fill, path=FB)

def thought(c, x, y, s, size=38, sc=1.0, tail=(-1, 1), maxw=520):
    """cloud-shaped thought bubble."""
    if sc <= 0.02: return
    size *= sc
    lines = c.wrap(s, size, maxw * sc)
    wmax = max(c.tw(l, size) for l in lines)
    bw, bh = wmax + 90 * sc, len(lines) * size * 1.25 + 60 * sc
    for k in range(10):
        a = k / 10 * 2 * math.pi
        c.ell(x + math.cos(a) * bw * 0.45, y + math.sin(a) * bh * 0.42, bh * 0.38, bh * 0.38, WHITE, 5)
    c.ell(x, y, bw * 0.52, bh * 0.52, WHITE)
    for k in range(10):
        a = k / 10 * 2 * math.pi
        c.ell(x + math.cos(a) * bw * 0.45, y + math.sin(a) * bh * 0.42, bh * 0.38 - 5, bh * 0.38 - 5, WHITE)
    c.ell(x, y, bw * 0.5, bh * 0.5, WHITE)
    for k, r in enumerate((16, 11, 7)):
        c.ell(x + tail[0] * (bw * 0.35 + k * 30) * sc, y + tail[1] * (bh * 0.55 + k * 28) * sc, r * sc, r * sc, WHITE, 4)
    for i, ln in enumerate(lines):
        c.text(x, y - (len(lines) - 1) * size * 0.62 + i * size * 1.25, ln, size, fill=OUT)


# ---------------------------------------------------------------- backgrounds (cached at SS resolution)
def _cv(bg=(0, 0, 0)):
    return Canvas(bg)

def use(c, img):
    c.img = img.copy(); c.d = ImageDraw.Draw(c.img)

def vgrad(c, y0, y1, c0, c1, x0=0, x1=1920, steps=40):
    for k in range(steps):
        a = k / steps
        col = tuple(int(lerp(c0[i], c1[i], a)) for i in range(3))
        c.rect(x0, y0 + (y1 - y0) * a, x1, y0 + (y1 - y0) * (k + 1) / steps + 1, col)

def clouds(c, t, y=160, n=4, seed=2, speed=12, col=(255, 255, 255), x0=0, x1=1920):
    rng = random.Random(seed)
    for k in range(n):
        span = x1 - x0 + 400
        x = x0 - 200 + (rng.uniform(0, span) + t * speed * rng.uniform(0.6, 1.4)) % span
        yy = y + rng.uniform(-60, 60); s = rng.uniform(0.7, 1.3)
        for dx, dy, r in [(-50, 10, 40), (0, -10, 55), (55, 8, 42), (100, 18, 30)]:
            c.ell(x + dx * s, yy + dy * s, r * s, r * s * 0.85, col)

def ornament_band(c, x0, x1, y, h=30, col=(200, 60, 50), bg=(240, 200, 80)):
    c.rect(x0, y, x1, y + h, bg)
    n = int((x1 - x0) / (h * 1.6))
    for i in range(n):
        x = x0 + (i + 0.5) * (x1 - x0) / n
        c.poly([(x - h * 0.5, y + h * 0.5), (x, y + 4), (x + h * 0.5, y + h * 0.5), (x, y + h - 4)], col)

def window(c, x0, y0, x1, y1, sky=((120, 190, 240), (200, 230, 250)), t=0, curtains=(200, 70, 70), night=False):
    c.rect(x0 - 16, y0 - 16, x1 + 16, y1 + 16, (250, 250, 250), 6)
    vgrad(c, y0, y1, sky[0], sky[1], x0, x1, 12)
    if night:
        rng = random.Random(5)
        for _ in range(20):
            c.ell(rng.uniform(x0, x1), rng.uniform(y0, y1), 2, 2, WHITE)
    else:
        # far buildings
        rng = random.Random(9)
        x = x0
        while x < x1:
            w = rng.uniform(40, 80); h = rng.uniform(60, 160)
            c.rect(x, y1 - h, min(x1, x + w), y1, (170, 190, 215))
            x += w + 6
    c.rect((x0 + x1) / 2 - 6, y0, (x0 + x1) / 2 + 6, y1, (250, 250, 250), 4)
    c.rect(x0, (y0 + y1) / 2 - 6, x1, (y0 + y1) / 2 + 6, (250, 250, 250), 4)
    if curtains:
        for sx, xx in ((-1, x0 - 50), (1, x1 + 50)):
            c.poly([(xx - 40, y0 - 40), (xx + 40, y0 - 40), (xx + 40 - sx * 30, y1 + 60), (xx - 40 - sx * 10, y1 + 60)], curtains, 5)
        c.rect(x0 - 110, y0 - 52, x1 + 110, y0 - 36, (150, 100, 60), 4, r=6)

@lru_cache(None)
def bg_bedroom(dim=False):
    c = _cv()
    vgrad(c, 0, 760, (252, 236, 205), (244, 222, 185))
    ornament_band(c, 0, 1920, 120, 26, (60, 140, 150), (250, 215, 120))
    c.rect(0, 760, 1920, 1080, (196, 140, 92))
    for k in range(12):
        c.line([(k * 170, 760), (k * 170 - 60, 1080)], (170, 118, 75), 4)
    c.rect(0, 750, 1920, 768, (230, 210, 180), 4)
    window(c, 160, 220, 520, 560)
    # poster: rocket + stars
    c.rect(640, 230, 860, 470, (40, 60, 110), 6, r=6)
    for (x, y) in [(680, 270), (820, 300), (700, 420), (830, 430)]:
        c.ell(x, y, 5, 5, WHITE)
    c.poly([(750, 270), (790, 350), (790, 420), (710, 420), (710, 350)], (240, 240, 250), 5)
    c.ell(750, 360, 16, 16, (90, 170, 230), 4)
    c.poly([(710, 400), (685, 440), (710, 430)], RED, 4); c.poly([(790, 400), (815, 440), (790, 430)], RED, 4)
    # bookshelf right
    c.rect(1180, 260, 1420, 700, (150, 100, 60), 6)
    for k in range(3):
        y = 400 + k * 140
        c.rect(1180, y - 8, 1420, y + 6, (120, 80, 45), 4)
        rng = random.Random(k)
        x = 1196
        while x < 1390:
            w = rng.uniform(18, 30); h = rng.uniform(80, 120)
            c.rect(x, y - 8 - h, x + w, y - 8, rng.choice([(200, 70, 60), (60, 120, 190), (240, 190, 50), (70, 160, 100)]), 3)
            x += w + 3
    # door right
    c.rect(1540, 300, 1800, 770, (175, 120, 75), 7, r=6)
    c.rect(1570, 330, 1770, 520, (190, 135, 88), 5, r=6); c.rect(1570, 550, 1770, 740, (190, 135, 88), 5, r=6)
    c.ell(1590, 540, 14, 14, (240, 200, 60), 4)
    # rug
    c.ell(960, 980, 420, 70, (200, 70, 60), 6); c.ell(960, 980, 340, 52, (240, 190, 60))
    c.ell(960, 980, 260, 38, (200, 70, 60))
    if dim:
        ov = Image.new('RGB', c.img.size, (30, 40, 90))
        c.img = Image.blend(c.img, ov, 0.42); c.d = ImageDraw.Draw(c.img)
    return c.img

def bed(c, x0, x1, y, blanket=(60, 120, 190), cover=0.0):
    """side view bed: frame, mattress, pillow; floor at y."""
    c.rect(x0, y - 300, x0 + 40, y, (150, 100, 60), 6, r=6)
    c.rect(x1 - 40, y - 200, x1, y, (150, 100, 60), 6, r=6)
    c.rect(x0 + 30, y - 190, x1 - 30, y - 90, (170, 115, 70), 6)
    c.rect(x0 + 30, y - 250, x1 - 30, y - 180, (245, 245, 250), 6, r=14)
    c.rect(x0 + 50, y - 300, x0 + 230, y - 240, WHITE, 6, r=26)

@lru_cache(None)
def bg_bed_top():
    """top-down view of Aibek's bed (camera on the ceiling)."""
    c = _cv((196, 140, 92))
    for k in range(14):
        c.rect(k * 150, 0, k * 150 + 6, 1080, (170, 118, 75))
    c.rect(560, -20, 1360, 1100, (150, 100, 60), 8, r=20)
    c.rect(590, 10, 1330, 1100, (245, 245, 250), 6, r=16)
    c.rect(700, 60, 1220, 330, WHITE, 6, r=60)
    c.rect(1420, 120, 1640, 340, (150, 100, 60), 7, r=10)   # nightstand
    return c.img

def blanket(c, y0, x0=590, x1=1330, col=(60, 120, 190)):
    c.rect(x0 - 10, y0, x1 + 10, 1110, col, 7, r=30)
    c.line([(x0 + 10, y0 + 40), (x1 - 10, y0 + 40)], (240, 240, 250), 18)
    for i in range(6):
        for j in range(3):
            x, y = x0 + 80 + i * 120, y0 + 140 + j * 150
            c.poly([(x - 30, y), (x, y - 30), (x + 30, y), (x, y + 30)], (240, 190, 60))

@lru_cache(None)
def bg_ceiling():
    c = _cv((236, 232, 222))
    rng = random.Random(7)
    for k in range(5):
        x, y = rng.uniform(300, 1600), rng.uniform(200, 800)
        pts = [(x, y)]
        for _ in range(9):
            x += rng.uniform(-60, 60); y += rng.uniform(-30, 50); pts.append((x, y))
        c.line(pts, (150, 140, 130), 5)
        for _ in range(2):
            p = pts[rng.randrange(len(pts))]
            c.line([p, (p[0] + rng.uniform(-80, 80), p[1] + rng.uniform(-60, 60))], (160, 150, 140), 3)
    c.ell(960, 540, 90, 90, (250, 245, 220), 6)
    c.ell(960, 540, 60, 60, (255, 250, 200))
    return c.img

@lru_cache(None)
def bg_hall():
    c = _cv()
    vgrad(c, 0, 800, (232, 222, 200), (220, 205, 180))
    c.rect(0, 800, 1920, 1080, (160, 110, 70))
    c.poly([(300, 1080), (700, 800), (1220, 800), (1620, 1080)], (180, 50, 50), 6)
    for k in range(5):
        y = 830 + k * 55
        c.line([(lerp(700, 300, (y - 800) / 280) + 30, y), (lerp(1220, 1620, (y - 800) / 280) - 30, y)], (240, 190, 60), 5)
    for x, col in [(300, (90, 140, 200)), (520, (220, 160, 60)), (1380, (120, 170, 110))]:
        c.rect(x, 300, x + 150, 470, (150, 100, 60), 6)
        c.rect(x + 14, 314, x + 136, 456, col)
    c.rect(1620, 260, 1880, 800, (175, 120, 75), 7, r=6)
    c.ell(1650, 540, 14, 14, (240, 200, 60), 4)
    c.rect(1660, 330, 1840, 380, WHITE, 4, r=8)
    c.text(1750, 355, "АЙБЕК", 28, fill=OUT, path=FB)
    return c.img

@lru_cache(None)
def bg_kitchen():
    c = _cv()
    vgrad(c, 0, 760, (215, 238, 232), (200, 228, 220))
    for i in range(0, 1920, 80):
        for j in range(0, 760, 80):
            c.rect(i, j, i + 80, j + 80, None or (215, 238, 232), 0)
            c.line([(i, j), (i + 80, j)], (190, 215, 208), 2); c.line([(i, j), (i, j + 80)], (190, 215, 208), 2)
    c.rect(0, 760, 1920, 1080, (210, 170, 120))
    window(c, 1300, 170, 1700, 480, curtains=(240, 190, 60))
    # cupboard + shelf with plates
    c.rect(120, 150, 620, 420, (240, 240, 235), 6, r=8)
    c.line([(370, 150), (370, 420)], OUT, 5)
    c.ell(345, 290, 8, 8, OUT); c.ell(395, 290, 8, 8, OUT)
    c.rect(700, 300, 1100, 316, (150, 100, 60), 4)
    for k in range(4):
        c.ell(760 + k * 95, 262, 40, 40, (250, 250, 255), 5); c.ell(760 + k * 95, 262, 22, 22, (60, 120, 200))
    ornament_band(c, 0, 1920, 600, 24, (200, 60, 50), (250, 215, 120))
    return c.img

@lru_cache(None)
def bg_space(seed=1):
    c = _cv((8, 10, 28))
    rng = random.Random(seed)
    for _ in range(260):
        r = rng.choice([1.2, 1.6, 2.2, 3])
        c.ell(rng.uniform(0, 1920), rng.uniform(0, 1080), r, r, (255, 255, 255))
    lay = Image.new('RGBA', c.img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(10, 0, -1):
        d.ellipse([(300 - k * 60) * SS, (200 - k * 30) * SS, (300 + k * 60) * SS, (200 + k * 30) * SS], fill=(120, 60, 180, 10))
    c.img.paste(lay, (0, 0), lay)
    return c.img

def earth(c, x, y, r):
    c.ell(x, y, r * 1.06, r * 1.06, (110, 170, 255))
    c.ell(x, y, r, r, (40, 110, 210), 5)
    for dx, dy, rx, ry in [(-0.35, -0.3, 0.3, 0.22), (0.2, 0.1, 0.35, 0.25), (-0.1, 0.5, 0.2, 0.12), (0.5, -0.45, 0.15, 0.1)]:
        c.ell(x + dx * r, y + dy * r, rx * r, ry * r, (70, 170, 90))

def asteroid(c, x, y, r, t=0, fire=True):
    if fire:
        for k in range(6, 0, -1):
            col = (255, 120 + k * 18, 40)
            c.poly([(x - r * 0.7, y - r * 0.5), (x - r * (2.2 + k * 0.5) + 10 * math.sin(t * 30 + k), y - r * (1.5 + k * 0.35)),
                    (x + r * 0.5, y - r * 0.8)], col)
    pts = []
    rng = random.Random(3)
    for k in range(12):
        a = k / 12 * 2 * math.pi + t * 0.3
        rr = r * rng.uniform(0.82, 1.05)
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    c.poly(pts, (120, 105, 95), 6)
    for dx, dy, cr in [(-0.3, -0.2, 0.22), (0.35, 0.25, 0.18), (0.05, 0.45, 0.12)]:
        c.ell(x + dx * r, y + dy * r, cr * r, cr * r, (95, 82, 75), 4)

@lru_cache(None)
def bg_night_street():
    c = _cv()
    vgrad(c, 0, 700, (15, 20, 50), (45, 50, 95))
    rng = random.Random(11)
    for _ in range(60):
        c.ell(rng.uniform(0, 1920), rng.uniform(0, 400), 1.6, 1.6, WHITE)
    c.ell(1600, 160, 60, 60, (250, 245, 210))
    # panel buildings with lit windows
    for bx, bw, bh in [(0, 420, 560), (460, 360, 480), (1300, 520, 600)]:
        c.rect(bx, 700 - bh, bx + bw, 700, (55, 60, 85), 6)
        for i in range(int(bw / 70)):
            for j in range(int(bh / 80)):
                lit = rng.random() < 0.35
                c.rect(bx + 20 + i * 70, 700 - bh + 25 + j * 80, bx + 60 + i * 70, 700 - bh + 75 + j * 80,
                       (255, 220, 120) if lit else (35, 40, 60))
        ornament_band(c, bx, bx + bw, 700 - bh + 6, 14, (120, 60, 60), (90, 80, 110))
    c.rect(0, 700, 1920, 780, (70, 70, 80))
    c.rect(0, 780, 1920, 1080, (40, 40, 48))
    for k in range(8):
        c.rect(k * 260, 920, k * 260 + 140, 934, (200, 200, 120))
    # lamp
    c.rect(950, 380, 962, 780, (60, 60, 70), 4)
    c.ell(990, 380, 40, 18, (255, 240, 180), 4)
    return c.img

@lru_cache(None)
def bg_rays(c1=(40, 110, 190), c2=(55, 130, 210)):
    c = _cv(c1)
    c.rays(c1, c2, 960, 540, 20)
    return c.img

def rays(c, t, c1=(40, 110, 190), c2=(55, 130, 210), cx=960, cy=540):
    c.d.rectangle([0, 0, c.img.size[0], c.img.size[1]], fill=c1)
    R = 2400; n = 20; rot = t * 0.15
    for i in range(n):
        a0 = rot + i * 2 * math.pi / n; a1 = a0 + math.pi / n
        c.poly([(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R), (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], c2)

@lru_cache(None)
def bg_classroom():
    c = _cv()
    vgrad(c, 0, 760, (240, 236, 220), (228, 222, 200))
    c.rect(0, 760, 1920, 1080, (180, 130, 85))
    c.rect(360, 120, 1560, 520, (50, 90, 70), 10, r=8)
    c.rect(340, 520, 1580, 540, (150, 100, 60), 4)
    window(c, 40, 180, 260, 520, curtains=None)
    window(c, 1660, 180, 1880, 520, curtains=None)
    ornament_band(c, 0, 1920, 60, 22, (60, 140, 150), (250, 215, 120))
    return c.img

def desk(c, x, y, w=260):
    c.rect(x - w / 2, y - 18, x + w / 2, y + 12, (200, 150, 95), 5, r=4)
    c.rect(x - w / 2 + 20, y + 12, x - w / 2 + 36, y + 170, (110, 110, 120), 4)
    c.rect(x + w / 2 - 36, y + 12, x + w / 2 - 20, y + 170, (110, 110, 120), 4)

@lru_cache(None)
def bg_hall_lecture():
    c = _cv()
    vgrad(c, 0, 1080, (60, 50, 70), (110, 90, 100))
    c.rect(220, 90, 1700, 560, (40, 75, 60), 12, r=8)
    for k in range(4):
        c.rect(0, 700 + k * 100, 1920, 720 + k * 100, (90, 60, 45), 3)
    return c.img

@lru_cache(None)
def bg_living():
    c = _cv()
    vgrad(c, 0, 760, (238, 225, 245), (225, 210, 235))
    ornament_band(c, 0, 1920, 110, 26, (150, 60, 120), (250, 215, 120))
    c.rect(0, 760, 1920, 1080, (170, 120, 80))
    c.rect(100, 600, 560, 800, (150, 60, 70), 6, r=30)   # sofa
    c.rect(100, 540, 560, 640, (170, 75, 85), 6, r=30)
    return c.img


# ---------------------------------------------------------------- «ауырмасаң» cast
def nurbol(c, x, y, s, t=0, face="smile", arms="down", role="nurbol", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(70, 165, 95), ornament=False, hair=(35, 28, 25),
            talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def erlan(c, x, y, s, t=0, face="cool", arms="hips", role="erlan", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(200, 45, 45), pants=(40, 40, 45), ornament=False,
            hair=(20, 18, 18), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def gulnar(c, x, y, s, t=0, face="smile", arms="down", role="gulnar", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, dress=(240, 242, 248), ornament=False, hair=(50, 32, 25),
            long_hair=True, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
    if kw.get("pose", "stand") != "sit":
        c.rect(x + 22 * s, y - 520 * s, x + 62 * s, y - 480 * s, (255, 255, 255), 3 * s)
        c.rect(x + 37 * s, y - 515 * s, x + 47 * s, y - 485 * s, RED); c.rect(x + 27 * s, y - 505 * s, x + 57 * s, y - 495 * s, RED)

def host(c, x, y, s, t=0, face="smile", arms="down", role="host", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(150, 40, 70), tie=True, ornament=False, hair=(30, 25, 25),
            pants=(30, 30, 40), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def coach(c, x, y, s, t=0, face="think", arms="hips", role="coach", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(45, 45, 50), pants=(60, 60, 70), ornament=False,
            hair=(25, 22, 20), beard=(45, 38, 35), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def dad(c, x, y, s, t=0, face="smile", arms="down", role="dad", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(80, 110, 160), pants=(55, 55, 65), ornament=False,
            hair=(40, 32, 28), mustache=(55, 40, 32), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def doctor(c, x, y, s, t=0, face="think", arms="down", role="doctor", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(246, 246, 250), tie=True, glasses=True, ornament=False,
            hair=(150, 150, 150), pants=(70, 80, 100), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
    if kw.get("pose", "stand") != "sit":   # stethoscope
        c.line([(x - 40 * s, y - 570 * s), (x - 50 * s, y - 450 * s), (x, y - 410 * s), (x + 50 * s, y - 450 * s), (x + 40 * s, y - 570 * s)], (60, 60, 70), 6 * s)
        c.ell(x, y - 405 * s, 14 * s, 14 * s, (180, 180, 190), 4 * s)

def surgeon(c, x, y, s, t=0, face="think", arms="down", role="surgeon", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(70, 165, 160), pants=(70, 165, 160), ornament=False,
            hair=(30, 25, 25), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
    c.d.chord([v * SS for v in (x - 100 * s, y - 900 * s, x + 100 * s, y - 760 * s)], 180, 360, fill=(70, 165, 160), outline=OUT, width=int(5 * s * SS))

def kid(c, x, y, s, t=0, k=0, face="happy", arms="up", **kw):
    role = kw.pop("role", None)
    sh = [(240, 200, 60), (90, 140, 220), (230, 110, 160), (140, 90, 200)][k % 4]
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=sh, ornament=False, hair=[(40, 30, 25), (90, 60, 40), (20, 20, 20), (60, 40, 30)][k % 4],
            long_hair=(k % 2 == 1), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)

def cast_leg(c, x, y, s):
    """white plaster cast over Aibek's left leg (stand pose)."""
    c.rect(x - 68 * s, y - 230 * s, x - 2 * s, y - 8 * s, (250, 250, 250), 5 * s, r=16 * s)
    for k in range(4):
        yy = y - (200 - k * 50) * s
        c.line([(x - 66 * s, yy), (x - 4 * s, yy + 10 * s)], (215, 215, 220), 3 * s)
