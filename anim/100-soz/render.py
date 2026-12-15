"""Frame compositor + parallel ffmpeg render for «Жүз сөз»."""
import math, os, random, subprocess, sys
from collections import OrderedDict
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import OW, OH, FPS
import world
from world import WW, WH
import story as S
from lines import CH

# ------------------------------------------------------------------ sprites with scale buckets
_base = OrderedDict()
BUCKETS = [0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 2.8]


def sprite_at(role, scale, face, arms, pose, phone, lying, tq):
    b = next((x for x in BUCKETS if x >= scale * 0.98), BUCKETS[-1])
    key = (role, b, face, arms, pose, phone, lying, tq)
    if key in _base:
        _base.move_to_end(key)
        im, ax, ay = _base[key]
    else:
        im, ax, ay = E.sprite(role, b, face, arms, pose, phone, lying, tq)
        E._spr.clear()
        _base[key] = (im, ax, ay)
        if len(_base) > 80: _base.popitem(last=False)
    k = scale / b
    if abs(k - 1) < 0.01: return im, ax, ay
    w, h = max(1, int(im.width * k)), max(1, int(im.height * k))
    return im.resize((w, h), Image.BILINEAR), ax * k, ay * k


def V(v, tl):
    return v(tl) if callable(v) else v


# ------------------------------------------------------------------ speaker lookup
def current_line(ch, tl):
    """(line index, speaker) of the line being spoken at tl (with small hold)."""
    best = None
    for li, k, s, e, w, sp, cnt in S.WT[ch]:
        if s - 0.05 <= tl <= e + 0.25:
            best = (li, sp)
    return best


SPK2ROLE = {"A": "A", "M": "M", "G": "G", "D": "D", "T": "T", "O": "O", "P": "P"}


def speaker_role(ch, li, sp):
    if sp == "X":
        return "B1" if (ch, li) == ("08", 11) else "X"
    return SPK2ROLE.get(sp)


# ------------------------------------------------------------------ subtitles
def build_chunks():
    out = {}
    for ch, rows in S.WT.items():
        chunks = []
        cur = []
        for r in rows:
            if cur and (r[0] != cur[-1][0] or len(cur) >= 7):
                chunks.append(cur); cur = []
            cur.append(r)
            if r[4].rstrip("»").endswith((".", "!", "?", "…", ":")) and len(cur) >= 2:
                chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        lst = []
        for i, c in enumerate(chunks):
            t0 = c[0][2] - 0.05
            t1 = c[-1][3] + 0.6
            if i + 1 < len(chunks): t1 = min(t1, chunks[i + 1][0][2] - 0.05)
            lst.append((t0, t1, c))
        out[ch] = lst
    return out


CHUNKS = build_chunks()
SUB_Y, SUB_SIZE = 990, 50


def draw_subs(img, ch, tl):
    d = ImageDraw.Draw(img)
    for t0, t1, c in CHUNKS[ch]:
        if t0 <= tl < t1:
            break
    else:
        return
    words = [r[4] for r in c]
    cur = max([i for i, r in enumerate(c) if r[2] <= tl] or [0])
    if tl > c[-1][3] + 0.05: cur = -1
    sp_w = E.tw(" ", SUB_SIZE)
    widths = [E.tw(w, SUB_SIZE) for w in words]
    # wrap into lines
    lines, line, lw = [], [], 0
    for i, w in enumerate(widths):
        if line and lw + sp_w + w > 1600:
            lines.append(line); line, lw = [], 0
        lw += (sp_w if line else 0) + w
        line.append(i)
    lines.append(line)
    y = SUB_Y - (len(lines) - 1) * 66
    # name chip
    li, sp = c[0][0], c[0][5]
    name = S.XNAMES.get((ch, li)) or S.NAMES.get(sp)
    if name and sp != "Nc":
        nm, col = name
        E.pill(d, OW / 2, y - 72, nm, 28, col, anchor_left=False, pad=18)
    for ln in lines:
        total = sum(widths[i] for i in ln) + sp_w * (len(ln) - 1)
        x = OW / 2 - total / 2
        for i in ln:
            col = (255, 214, 40) if i == cur else ((255, 255, 255) if sp != "Nc" else (190, 235, 255))
            d.text((x, y), words[i], font=E.F(SUB_SIZE), fill=col, anchor="lm", stroke_width=6, stroke_fill=(15, 15, 20))
            x += widths[i] + sp_w
        y += 66


# ------------------------------------------------------------------ frame
def find(ch, tl):
    shots = S.CHAPTERS[ch].shots
    for t0, t1, sp in shots:
        if t0 <= tl < t1: return t0, t1, sp
    return shots[-1] if tl >= shots[-1][0] else shots[0]


def chapter_at(tg):
    for c in S.ORDER:
        if S.STARTS[c] <= tg < S.STARTS[c] + S.LENS[c]:
            return c, tg - S.STARTS[c]
    c = S.ORDER[-1]
    return c, tg - S.STARTS[c]


def render(tg):
    ch, tl = chapter_at(tg)
    if ch == "T":
        return S.title_frame(tl)
    t0, t1, sp = find(ch, tl)
    cx, cy, z = V(sp.get("cam", S.WIDE), tl)
    shake = V(sp.get("shake", 0), tl) or 0
    vw, vh = WW / z, WH / z
    sc = OW / vw
    if shake:
        rnd = random.Random(int(tl * 30))
        cx += rnd.uniform(-shake, shake) / sc; cy += rnd.uniform(-shake, shake) / sc
    x0 = min(max(cx - vw / 2, 0), WW - vw)
    y0 = min(max(cy - vh / 2, 0), WH - vh)
    bg = world.get_bg(sp["bg"])
    box = (x0, y0, x0 + vw, y0 + vh)
    img = bg.resize((OW, OH), Image.BILINEAR, box=box)
    if img.mode != "RGB": img = img.convert("RGB")

    W2S = lambda x, y: ((x - x0) * sc, (y - y0) * sc)
    cl = current_line(ch, tl)
    talker = speaker_role(ch, cl[0], cl[1]) if cl else None

    items = []
    a_pos = None
    for a in sp.get("actors", []):
        x, y, s = V(a["x"], tl), V(a["y"], tl), a.get("s", 1.0)
        face, arms = V(a.get("face", "cool"), tl), V(a.get("arms", "down"), tl)
        pose = V(a.get("pose", "stand"), tl)
        phone = V(a.get("phone", False), tl)
        lying = a.get("lying", False)
        dy = 0
        if a.get("walk") and abs(V(a["x"], tl + 0.05) - x) > 0.5:
            dy -= abs(math.sin(tl * 9)) * 16 * s
        if talker == a["role"] and not lying:
            dy -= abs(math.sin(tl * 11)) * 5 * s
        for n0, n1 in a.get("nod", []):
            if n0 <= tl <= n1: dy += math.sin((tl - n0) / (n1 - n0) * math.pi * 2) ** 2 * 12 * s
        dx = 0
        tr = a.get("tremble", 0)
        if tr: dx = math.sin(tl * 47) * tr; dy += math.cos(tl * 53) * tr * 0.5
        tq = int(tl * 10) % 12 if arms in ("up", "wave") else 0
        items.append((y, "actor", (a["role"], x + dx, y + dy, s, face, arms, pose, phone, lying, tq)))
        if a["role"] == "A" and not lying:
            top = y + dy - (830 - (150 if pose == "sit" else 0)) * s
            a_pos = (x, top, s)
    for p in sp.get("props", []):
        items.append((V(p["y"], tl), "prop", (p["name"], V(p["x"], tl), V(p["y"], tl), p.get("scale", 1.0))))
    items.sort(key=lambda it: it[0])
    for _, kind, it in items:
        if kind == "actor":
            role, x, y, s, face, arms, pose, phone, lying, tq = it
            im, ax, ay = sprite_at(role, s * sc, face, arms, pose, phone, lying, tq)
            X, Y = W2S(x, y)
            px, py = int(X - ax), int(Y - ay)
            if px > OW or py > OH or px + im.width < 0 or py + im.height < 0: continue
            img.paste(im, (px, py), im)
        else:
            name, x, y, k = it
            im = E.prop(name, round(k * sc, 2))
            X, Y = W2S(x, y)
            img.paste(im, (int(X - im.width / 2), int(Y - im.height / 2)), im)
    fg = world.get_fg(sp["bg"])
    if fg is not None:
        f = fg.resize((OW, OH), Image.BILINEAR, box=box)
        img.paste(f, (0, 0), f)
    d = ImageDraw.Draw(img)
    parts = V(sp.get("parts", []), tl) or []
    for kind, seed, n, area in parts:
        E.particles(d, kind, tl, x0, y0, sc, seed=seed, n=n, area=area)

    # counter
    tgl = S.STARTS[ch] + tl
    val = S.counter_value(tgl)
    show = sp.get("counter", False) and ch != "14"
    cf = sp.get("counter_from")
    burst = sp.get("burst")
    if burst is not None and tl > burst + 1.3: show = False
    if ch == "13" and tl > S.CHAPTERS["13"].le(1) + 1.3: show = False
    if show and (cf is None or tl >= cf):
        pop = 1.0
        ld = S.last_drop(tgl)
        if ld is not None and tgl - ld < 0.3: pop = 1 + 0.25 * (1 - (tgl - ld) / 0.3)
        if cf is not None and tl - cf < 0.5: pop *= S.ease((tl - cf) / 0.5)
        fl = sp.get("flicker")
        v = val
        if fl and fl[0] <= tl <= fl[1] and (int(tl * 12) % 5 == 0): v = 0
        if sp.get("screen_counter"):
            pass
        elif a_pos:
            X, Y = W2S(a_pos[0], a_pos[1] - 120)
            size = max(56, min(200, 150 * a_pos[2] * sc))
            if Y < size * 0.55:
                X += size * 1.25
                Y = max(size * 0.8, W2S(a_pos[0], a_pos[1] + 200 * a_pos[2])[1])
            if -100 < X < OW + 100:
                E.draw_counter(img, X, Y, v, size * pop, tl)
                if ld is not None and tgl - ld < 0.6 and val > 0:
                    u = (tgl - ld) / 0.6
                    E.text(d, X + size * 0.9, Y - size * 0.3 - u * 60, "−1", size * 0.35, fill=(255, 90, 90), stroke=4)
            else:
                E.draw_counter(img, OW - 120, 190, v, 90 * pop, tl)
        else:
            E.draw_counter(img, OW - 120, 190, v, 90 * pop, tl)
        if burst is not None and tl >= burst and a_pos:
            X, Y = W2S(a_pos[0], a_pos[1] - 120)
            E.sparkle_burst(d, X, Y, tl - burst, sc=1.0, n=40)
    elif burst is not None and tl >= burst and a_pos:
        X, Y = W2S(a_pos[0], a_pos[1] - 120)
        E.sparkle_burst(d, X, Y, tl - burst, sc=1.0, n=40)

    for f in sp.get("post", []):
        img = f(img, tl, ImageDraw.Draw(img)) or img
    if sp.get("screen_counter") and show and (cf is None or tl >= cf):
        E.draw_counter(img, OW - 120, 190, val, 90 * pop, tl)
    d = ImageDraw.Draw(img)
    # letterbox-free UI
    E.logo(d)
    draw_subs(img, ch, tl)
    return img


# ------------------------------------------------------------------ parallel render
def worker(args):
    i, f0, f1, path = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        im = render(f / FPS)
        p.stdin.write(im.tobytes())
        if (f - f0) % 300 == 0:
            print(f"[{i}] {f - f0}/{f1 - f0}", flush=True)
    p.stdin.close(); p.wait()
    return path


if __name__ == "__main__":
    import multiprocessing as mp
    out = sys.argv[1] if len(sys.argv) > 1 else "../../out/100-soz-video.mp4"
    n = int(round(S.TOTAL * FPS))
    nseg = 16
    segs = []
    os.makedirs("/tmp/claude-0/s/835742266545/scratchpad/seg", exist_ok=True)
    for i in range(nseg):
        a, b = n * i // nseg, n * (i + 1) // nseg
        segs.append((i, a, b, f"/tmp/claude-0/s/835742266545/scratchpad/seg/s{i:02d}.mp4"))
    with mp.Pool(4) as pool:
        paths = pool.map(worker, segs, chunksize=1)
    lst = "/tmp/claude-0/s/835742266545/scratchpad/seg/list.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in paths))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    print("video", out, n / FPS)
