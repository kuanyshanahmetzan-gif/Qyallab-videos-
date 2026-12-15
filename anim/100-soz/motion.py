"""Body motion on top of the fixed character design: head split (shake / nod / tilt),
talking mouth synced to word timings, blinking, stepping legs. The design itself is untouched:
the sprite is drawn by qlab.aibek exactly as before, then cut into body + head at the collar."""
import math
from PIL import Image, ImageDraw
import engine as E
from qlab import OUT, SKIN

BEARD = {"O": (235, 235, 235), "P": (60, 45, 35), "AF": (130, 120, 110)}
VOWELS = set("аәеэиіоөұүуыюяёАӘЕЭИІОӨҰҮУЫЮЯЁ")


def geom(role, scale, pose):
    s = scale * E.SMALL.get(role, 1.0)
    hy = -690 + (150 if pose == "sit" else 0)
    return s, hy


def split(im, ax, ay, role, scale, pose):
    """-> body (head area cleared), head crop, (hx0, hy0) head crop origin in sprite px, pivot (px, py) in head-local px."""
    s, hy = geom(role, scale, pose)
    x0, x1 = ax - 205 * s, ax + 205 * s
    y0, y1 = ay + (hy - 185) * s, ay + (hy + 120) * s
    box = (int(max(0, x0)), int(max(0, y0)), int(min(im.width, x1)), int(y1))
    head = im.crop(box)
    body = im.copy()
    body.paste((0, 0, 0, 0), box)
    pivot = (ax - box[0], ay + (hy + 120) * s - box[1])
    return body, head, box[:2], pivot


def syllables(w):
    return max(1, sum(ch in VOWELS for ch in w))


def mouth_state(words, tl):
    """words: list of (s, e, w) spoken by this actor. 0 closed, 1 half, 2 open."""
    for s, e, w in words:
        if s - 0.02 <= tl <= e:
            n = syllables(w)
            u = (tl - s) / max(0.05, e - s) * n
            f = u % 1.0
            if f > 0.82: return 0
            return 2 if f < 0.45 else 1
    return 0


def blink_on(tl, seed):
    p = 3.4 + (seed % 7) * 0.31
    ph = (tl + seed * 0.77) % p
    return ph < 0.13


def face_overlay(head, role, scale, pose, face, mouth, blink, pivot):
    """Draw open mouth / closed eyes onto the head crop (supersampled x2)."""
    if mouth == 0 and not blink: return head
    s, hy = geom(role, scale, pose)
    K = 2
    ov = Image.new("RGBA", (head.width * K, head.height * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # head centre in head-local px: pivot is at (0, hy+120)
    cx, cy = pivot[0], pivot[1] - 120 * s
    P = lambda x, y: ((cx + x * s) * K, (cy + y * s) * K)
    ow = max(1, int(6.5 * s * K))

    def ell(x, y, rx, ry, fill, w=0):
        (a, b), (c, e) = P(x - rx, y - ry), P(x + rx, y + ry)
        d.ellipse([a, b, c, e], fill=fill, outline=OUT if w else None, width=w)

    if blink and face in ("smile", "surprised", "think", "sad"):
        r = 21 if face == "surprised" else 17
        for x in (-38, 38):
            ell(x, -8, r + 5, r + 5, SKIN)
            (a, b), (c, e) = P(x - 16, -8 - 14), P(x + 16, -8 + 8)
            d.arc([a, b, c, e], 20, 160, fill=OUT, width=ow)
    if mouth:
        beard = BEARD.get(role)
        if beard:
            ry = 8 if mouth == 1 else 15
            ell(0, 74, 16, ry, (110, 35, 45), ow)
        else:
            ell(4, 52, 50, 34, SKIN)
            wide = 26 if face in ("happy", "smile") else 19
            if mouth == 1:
                ell(0, 52, wide + 2, 11, (150, 40, 50), ow)
            else:
                ell(0, 56, wide + 4, 21, (150, 40, 50), ow)
                ell(0, 67, 12, 6, (240, 130, 140))
    ov = ov.resize(head.size, Image.LANCZOS)
    out = head.copy()
    out.alpha_composite(ov)
    return out


def step_legs(body, ax, ay, role, scale, tl, speed=9.0):
    """Lift legs alternately (walk cycle). Works on stand pose only."""
    s, _ = geom(role, scale, "stand")
    ph = math.sin(tl * speed)
    lift = (max(0, ph) * 24 * s, max(0, -ph) * 24 * s)
    y0, y1 = int(ay - 200 * s), int(ay + 2)
    out = body.copy()
    for side, L in ((0, lift[0]), (1, lift[1])):
        if L < 1: continue
        x0 = int(ax - 80 * s) if side == 0 else int(ax)
        x1 = int(ax) if side == 0 else int(ax + 80 * s)
        piece = body.crop((x0, y0, x1, y1))
        out.paste((0, 0, 0, 0), (x0, int(y1 - L), x1, y1))
        out.alpha_composite(piece, (x0, int(y0 - L)))
    return out


def place_head(img, head, pos, pivot, angle, dy):
    """Rotate head about the neck pivot and paste. pos = head crop origin in screen px."""
    if abs(angle) > 0.2:
        head = head.rotate(angle, resample=Image.BICUBIC, center=pivot)
    img.paste(head, (int(pos[0]), int(pos[1] + dy)), head)
