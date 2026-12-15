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
import motion as M
from lines import CH

# ------------------------------------------------------------------ sprites with scale buckets
_base = OrderedDict()
BUCKETS = [0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 2.8]


def sprite_at(role, scale, face, arms, pose, phone, lying, tq):
    """-> dict(im, ax, ay, body, head, hpos, pivot) at the exact scale."""
    b = next((x for x in BUCKETS if x >= scale * 0.98), BUCKETS[-1])
    key = (role, b, face, arms, pose, phone, lying, tq)
    if key in _base:
        _base.move_to_end(key)
        r = _base[key]
    else:
        im, ax, ay = E.sprite(role, b, face, arms, pose, phone, lying, tq)
        E._spr.clear()
        r = dict(im=im, ax=ax, ay=ay, body=None)
        if not lying and arms not in ("up", "wave"):
            r["body"], r["head"], r["hpos"], r["pivot"] = M.split(im, ax, ay, role, b, pose)
        _base[key] = r
        if len(_base) > 90: _base.popitem(last=False)
    k = scale / b
    if abs(k - 1) < 0.01: return r
    rs = lambda im: im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BILINEAR)
    out = dict(im=rs(r["im"]) if r["body"] is None else None, ax=r["ax"] * k, ay=r["ay"] * k, body=None)
    if r["body"] is not None:
        out["body"] = rs(r["body"]); out["head"] = rs(r["head"])
        out["hpos"] = (r["hpos"][0] * k, r["hpos"][1] * k); out["pivot"] = (r["pivot"][0] * k, r["pivot"][1] * k)
    return out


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


SPOKEN = {}
for _ch, _rows in S.WT.items():
    for li, k, s0, e0, w, sp, cnt in _rows:
        if sp in ("N", "Nc"): continue
        rl = speaker_role(_ch, li, sp)
        SPOKEN.setdefault(_ch, {}).setdefault(rl, []).append((s0, e0, w))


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
SUB_Y, SUB_SIZE = (1330, 60) if E.VERT else (990, 50)
SUB_W = 960 if E.VERT else 1600
SUB_LH = 78 if E.VERT else 66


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
        if line and lw + sp_w + w > SUB_W:
            lines.append(line); line, lw = [], 0
        lw += (sp_w if line else 0) + w
        line.append(i)
    lines.append(line)
    y = SUB_Y - (len(lines) - 1) * SUB_LH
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
        y += SUB_LH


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


GEST_STAND = ["shrug", "point", "down", "hips", "think", "point"]
GEST_SIT = ["point", "down", "think", "shrug"]


def chunk_index(ch, tl):
    for i, (t0, t1, c) in enumerate(CHUNKS[ch]):
        if t0 <= tl < t1: return i, c
    return None, None


def auto_cam(base, t0, t1, tl, focus, other):
    """Split long shots into ~2.6 s cuts: odd cuts reframe on the focus actor or go wide."""
    cx, cy, z = base
    D = t1 - t0
    if D < 4.2 or focus is None: return (cx, cy, z * (1 + 0.035 * (tl - t0) / max(1, D)))
    n = max(2, round(D / 2.6))
    k = min(n - 1, int((tl - t0) / D * n))
    u = (tl - t0) / D * n - k
    if k % 2 == 0:
        return (cx, cy, z * (1 + 0.05 * u))
    fx, fy = focus
    v = (k // 2) % 3
    if v == 0:      # close on focus
        zz = max(z * 1.35, 2.0)
        return (fx + 20 * u, fy, zz * (1 + 0.04 * u))
    if v == 1:      # over to the other actor / medium two-shot
        if other is not None:
            return ((fx + other[0]) / 2, (fy + other[1]) / 2 + 120, max(1.3, z * 1.05) * (1 + 0.04 * u))
        return (fx - 60 + 120 * u, fy + 120, max(1.4, z * 1.1))
    return (cx - 80 + 160 * u, cy, max(1.0, z * 0.85))   # wide drift


def render(tg):
    ch, tl = chapter_at(tg)
    if ch == "T":
        return S.title_frame(tl)
    t0, t1, sp = find(ch, tl)
    cl = current_line(ch, tl)
    talker = speaker_role(ch, cl[0], cl[1]) if cl else None
    ci, chunk = chunk_index(ch, tl)

    # ---- actor state (world space, independent of camera)
    states = []
    a_pos = None
    heads = {}
    for a in sp.get("actors", []):
        x, y, s = V(a["x"], tl), V(a["y"], tl), a.get("s", 1.0)
        face, arms = V(a.get("face", "cool"), tl), V(a.get("arms", "down"), tl)
        pose = V(a.get("pose", "stand"), tl)
        phone = V(a.get("phone", False), tl)
        lying = a.get("lying", False)
        role = a["role"]
        seed = sum(map(ord, role)) % 10
        walking = a.get("walk") and abs(V(a["x"], tl + 0.04) - x) > 0.4 and pose == "stand"
        talking = talker == role and not lying
        dy = math.sin(tl * 2.0 + seed) * 2.5 * s          # breathing
        if walking:
            dy -= abs(math.sin(tl * 12)) * 10 * s
        dx = 0
        tr = a.get("tremble", 0)
        if tr: dx = math.sin(tl * 47) * tr; dy += math.cos(tl * 53) * tr * 0.5
        # talking gestures (only where the scene left the arms at rest)
        if talking and arms == "down" and not phone and ci is not None and not a.get("still"):
            last = chunk[-1][4]
            if last.endswith("?"): arms = "shrug"
            elif last.endswith("!"): arms = "point"
            else:
                g = GEST_SIT if pose == "sit" else GEST_STAND
                arms = g[(ci + seed) % len(g)]
        words = SPOKEN.get(ch, {}).get(role, [])
        mouth = M.mouth_state(words, tl) if talking else 0
        ang = 1.5 * math.sin(tl * 1.1 + seed)
        hdy = 0.0
        if talking:
            ang += 4.0 * math.sin(tl * 4.3 + seed)
            hdy += (abs(math.sin(tl * 5.5)) - 0.5) * 7 * s
        elif talker and talker != role and not lying:
            # listener: small nod after each phrase of the speaker
            for (c0, c1, cc) in CHUNKS[ch]:
                if 0 < tl - c1 < 0.55 and (hash((role, round(c1, 1))) % 3 != 0):
                    hdy += math.sin((tl - c1) / 0.55 * math.pi) * 12 * s
            ang += 2.0 * math.sin(tl * 0.9 + seed)
        if face == "sad":
            ang += 3.0; hdy += 6 * s
        for n0, n1 in a.get("nod", []):
            if n0 <= tl <= n1: hdy += math.sin((tl - n0) / (n1 - n0) * math.pi * 2) ** 2 * 16 * s
        for h0, h1 in a.get("hshake", []):
            if h0 <= tl <= h1:
                env = math.sin((tl - h0) / (h1 - h0) * math.pi)
                ang += 10 * math.sin((tl - h0) * 13) * env
        blink = M.blink_on(tl, seed) and face not in ("sleep", "happy", "cool")
        tq = int(tl * 10) % 12 if arms in ("up", "wave") else 0
        states.append((y, "actor", (role, x + dx, y + dy, s, face, arms, pose, phone, lying, tq, mouth, blink, ang, hdy, walking)))
        if not lying:
            top = y + dy - (830 - (150 if pose == "sit" else 0)) * s
            heads[role] = (x, top + 300 * s, top, s)
            if role == "A": a_pos = (x, top, s)

    # ---- camera: designed move + automatic coverage cuts
    base = V(sp.get("cam", S.WIDE), tl)
    focus_role = talker if talker in heads else ("A" if "A" in heads else (next(iter(heads)) if heads else None))
    focus = heads[focus_role][:2] if focus_role else None
    others = [h[:2] for r_, h in heads.items() if r_ != focus_role]
    other = others[0] if others else None
    if sp.get("lock"):
        cx, cy, z = base
    else:
        cx, cy, z = auto_cam(base, t0, t1, tl, focus, other)
    if E.VERT:
        z = max(1.0, z * 0.8)
        if focus is not None: cx = 0.35 * cx + 0.65 * focus[0]
    z = max(1.0, z)
    shake = V(sp.get("shake", 0), tl) or 0
    if E.VERT:
        vh = WH / z; vw = vh * OW / OH; sc = OH / vh
    else:
        vw, vh = WW / z, WH / z
        sc = OW / vw

    # ---- counter visibility + headroom so it always sits above Aibek's head
    tgl = S.STARTS[ch] + tl
    val = S.counter_value(tgl)
    show = sp.get("counter", False) and ch != "14"
    cf = sp.get("counter_from")
    burst = sp.get("burst")
    if burst is not None and tl > burst + 1.3: show = False
    if ch == "13" and tl > S.CHAPTERS["13"].le(1) + 1.3: show = False
    above = show and (cf is None or tl >= cf) and a_pos and not sp.get("screen_counter")
    csize = max(56, min(130, 120 * a_pos[2] * sc)) if a_pos else 90
    x0 = min(max(cx - vw / 2, 0), WW - vw)
    y0 = min(max(cy - vh / 2, 0), WH - vh)
    if above:
        cyw = a_pos[1] - 25 * a_pos[2] - csize * 0.55 / sc        # counter centre (world)
        need = cyw - csize * 1.0 / sc
        if need < y0:
            y0 = max(0.0, need)
    if shake:
        rnd = random.Random(int(tl * 30))
        x0 += rnd.uniform(-shake, shake) / sc; y0 += rnd.uniform(-shake, shake) / sc
        x0 = min(max(x0, 0), WW - vw); y0 = min(max(y0, 0), WH - vh)
    bg = world.get_bg(sp["bg"])
    box = (x0, y0, x0 + vw, y0 + vh)
    img = bg.resize((OW, OH), Image.BILINEAR, box=box)
    if img.mode != "RGB": img = img.convert("RGB")
    W2S = lambda x, y: ((x - x0) * sc, (y - y0) * sc)

    items = list(states)
    for p in sp.get("props", []):
        items.append((V(p["y"], tl), "prop", (p["name"], V(p["x"], tl), V(p["y"], tl), p.get("scale", 1.0))))
    items.sort(key=lambda it: it[0])
    for _, kind, it in items:
        if kind == "actor":
            role, x, y, s, face, arms, pose, phone, lying, tq, mouth, blink, ang, hdy, walking = it
            r = sprite_at(role, s * sc, face, arms, pose, phone, lying, tq)
            X, Y = W2S(x, y)
            ax, ay = r["ax"], r["ay"]
            px, py = int(X - ax), int(Y - ay)
            ref = r["im"] if r["body"] is None else r["body"]
            if px > OW or py > OH or px + ref.width < 0 or py + ref.height < 0: continue
            if r["body"] is None:
                img.paste(ref, (px, py), ref)
                continue
            body = r["body"]
            if walking: body = M.step_legs(body, ax, ay, role, s * sc, tl, speed=12.0)
            img.paste(body, (px, py), body)
            head = M.face_overlay(r["head"], role, s * sc, pose, face, mouth, blink, r["pivot"])
            M.place_head(img, head, (px + r["hpos"][0], py + r["hpos"][1]), r["pivot"], ang, hdy * sc)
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
            X, Y = W2S(a_pos[0], a_pos[1] - 25 * a_pos[2])
            Y -= csize * 0.55
            if -100 < X < OW + 100:
                E.draw_counter(img, X, Y, v, csize * pop, tl)
                if ld is not None and tgl - ld < 0.6 and val > 0:
                    u = (tgl - ld) / 0.6
                    E.text(d, X + csize * 0.9, Y - csize * 0.3 - u * 60, "−1", csize * 0.35, fill=(255, 90, 90), stroke=4)
            else:
                E.draw_counter(img, OW - 120, 190, v, 90 * pop, tl)
        else:
            E.draw_counter(img, OW - 120, 190, v, 90 * pop, tl)
        if burst is not None and tl >= burst and a_pos:
            X, Y = W2S(a_pos[0], a_pos[1] - 25 * a_pos[2]); Y -= csize * 0.55
            E.sparkle_burst(d, X, Y, tl - burst, sc=1.0, n=40)
    elif burst is not None and tl >= burst and a_pos:
        X, Y = W2S(a_pos[0], a_pos[1] - 25 * a_pos[2]); Y -= csize * 0.55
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
