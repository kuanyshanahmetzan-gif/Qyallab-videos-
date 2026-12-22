"""TikTok parts (1080x1920, full screen) cut from «Егер ауа ақылы болса ше?».

The 16:9 world is re-framed, not letterboxed: every frame shows the full height of the scene
(heads and feet stay in), and the 9:16 window follows the speaker. Shots with no characters
(title cards) are shown whole, and their own background pattern is continued above and below.

    python3 vertical.py analyse <part>   # cheap pass: where is the action in every frame
    python3 vertical.py render <part>    # full-quality render + audio -> out/aua-tiktok-<part>.mp4
"""
import json, math, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'render'
if MODE in ('analyse', 'ana_chunk'):
    os.environ['QLAB_SS'] = '0.5'
elif 'QLAB_SS' not in os.environ:
    os.environ['QLAB_SS'] = '2.0'
sys.path.insert(0, D)
from PIL import Image, ImageDraw
import qlab as Q
import engine as E
import world
import all as A

VW, VH, FPS = 1080, 1920, 30
ROOT = os.path.abspath(D + '../..') + '/'
OUT = ROOT + 'out/'

PARTS = {
    1: dict(a=0.0, b=37.95, hook=("Егер ауа ақылы", "болса ше?!"), cta="Жалғасы — 2-бөлімде!"),
    2: dict(a=141.9, b=185.35, hook=("Ықылық = −20 ₸!", "Автобустағы ағай"), cta="Толық видео — YouTube-та!"),
}
FOCUS = {2: [(148.5, 165.35, 790), (173.6, 185.4, 790)]}   # (from, to, world x): keep Aibek AND the hiccuping ағай in view
CUR = [0]
HIDE_BUB = [False]   # hide speech bubbles while the hook title is on screen
WV = 1080 * 9 / 16   # width of the 9:16 window at full scene height (world units)
FIT_W = 1700         # world width shown for character-less cards


def shot_at(T):
    i = 0
    for k, s in enumerate(A.SHOTS):
        if s.start <= T: i = k
    return i


def draw_world(s, T):
    """Draw shot s at time T on a fresh canvas (no camera). Returns canvas, chars, bubbles."""
    c = Q.Canvas((0, 0, 0))
    Q.STATE['T'] = T
    world.FRAME_CHARS.clear()
    world.HEADS.clear(); world.FROZEN.clear(); world.OVR.clear()
    s.fn(c, T - s.start, s)
    chars = list(world.FRAME_CHARS)
    if HIDE_BUB[0]:
        world.BUBBLES.clear()
    E.draw_tags(c, T)   # the air balance above every head
    if not HIDE_BUB[0]:
        world.draw_bubbles(c)
    bubbles = list(world.DRAWN_BUBBLES)
    return c, chars, bubbles


def target(s, T, chars, bubbles):
    z, cx, cy = s.cam(T - s.start, s) if s.cam else (1.0, 960, 540)
    if not chars:
        return 'fit', None, z, cy
    for a_, b_, fx in FOCUS.get(CUR[0], []):
        if a_ <= T < b_:
            return 'crop', fx, z, cy
    if bubbles:
        hx, bx, bw = bubbles[0]
        x = (hx + bx) / 2
    else:
        ab = [c for c in chars if c[3] == 'aibek']
        if ab:
            x = ab[0][0]
        else:
            x = sum(c[0] for c in chars) / len(chars)
    return 'crop', x, z, cy


# ---------------------------------------------------------------- analysis
def analyse(part):
    P = PARTS[part]
    n = int(round((P['b'] - P['a']) * FPS))
    workers = 4; per = math.ceil(n / workers); procs = []; outs = []
    for w in range(workers):
        a, b = w * per, min(n, (w + 1) * per)
        o = f'{OUT}vt{part}_ana{w}.json'; outs.append(o)
        procs.append(subprocess.Popen([sys.executable, D + 'vertical.py', 'ana_chunk', str(part), str(a), str(b), o]))
    for p in procs:
        if p.wait(): raise SystemExit('analysis failed')
    rows = []
    for o in outs:
        rows += json.load(open(o)); os.remove(o)
    # per shot: fit if most frames have no characters; else smooth the x track
    track = []
    i = 0
    while i < len(rows):
        j = i
        while j < len(rows) and rows[j]['shot'] == rows[i]['shot']: j += 1
        seg = rows[i:j]
        fit = sum(r['mode'] == 'fit' for r in seg) > len(seg) / 2
        xs = [r['x'] for r in seg if r['x'] is not None]
        x = xs[0] if xs else 960
        for r in seg:
            if fit:
                track.append({'mode': 'fit'}); continue
            tx = r['x'] if r['x'] is not None else x
            x += (tx - x) * (1 - math.exp(-1 / (FPS * 0.28)))   # smooth follow, ~0.3 s
            track.append({'mode': 'crop', 'x': x})
        i = j
    if part == 1:   # the opening title card: show it whole
        for i in range(min(len(track), int(2.1 * FPS))): track[i] = {'mode': 'fit'}
    json.dump(track, open(f'{OUT}vt{part}_track.json', 'w'))
    print('analysed', part, len(track))


def ana_chunk(part, a, b, out):
    P = PARTS[part]; rows = []
    CUR[0] = part
    for i in range(a, b):
        T = P['a'] + i / FPS
        E.set_state(T)
        k = shot_at(T); s = A.SHOTS[k]
        _, chars, bubbles = draw_world(s, T)
        mode, x, z, cy = target(s, T, chars, bubbles)
        rows.append({'shot': k, 'mode': mode, 'x': x})
    json.dump(rows, open(out, 'w'))


# ---------------------------------------------------------------- frame
def two_colours(im):
    small = im.resize((48, 27)).convert('P', palette=Image.ADAPTIVE, colors=4).convert('RGB')
    cols = sorted(small.getcolors(64), reverse=True)
    c1 = cols[0][1]; c2 = cols[1][1] if len(cols) > 1 else c1
    return c1, c2


def fit_frame(c):
    """character-less card: show FIT_W world width, continue its background above and below."""
    SS = Q.SS
    x0 = (1920 - FIT_W) / 2
    crop = c.img.crop((int(x0 * SS), 0, int((x0 + FIT_W) * SS), int(1080 * SS)))
    h = round(VW * 1080 / FIT_W)
    crop = crop.resize((VW, h), Image.LANCZOS)
    c1, c2 = two_colours(crop)
    bg = Image.new('RGB', (VW, VH), c1)
    d = ImageDraw.Draw(bg)
    cx, cy = VW / 2, VH / 2
    if sum(abs(a - b) for a, b in zip(c1, c2)) > 45:   # radial rays like the cards' own background
        R = 3000; n = 20
        for i in range(n):
            a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n
            d.polygon([(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R), (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], fill=c2)
    y = (VH - h) // 2
    # feather the seam so the card melts into the continued background
    mask = Image.new('L', (VW, h), 255); md = ImageDraw.Draw(mask)
    f = 60
    for k in range(f):
        v = int(255 * k / f)
        md.line([(0, k), (VW, k)], fill=v); md.line([(0, h - 1 - k), (VW, h - 1 - k)], fill=v)
    bg.paste(crop, (0, y), mask)
    return bg


def crop_frame(c, x, z, cy):
    SS = Q.SS
    z = min(max(z, 1.0), 1.3)
    hh = 1080 / z; ww = hh * 9 / 16
    x0 = Q.clamp(x - ww / 2, 0, 1920 - ww)
    y0 = Q.clamp(cy - hh / 2, 0, 1080 - hh)
    return c.img.resize((VW, VH), Image.LANCZOS, box=(x0 * SS, y0 * SS, (x0 + ww) * SS, (y0 + hh) * SS))


def render_shot(k, T, tr):
    s = A.SHOTS[k]
    z, cx, cy = s.cam(T - s.start, s) if s.cam else (1.0, 960, 540)
    if any(a_ <= T < b_ for a_, b_, _ in FOCUS.get(CUR[0], [])):
        z, cy = 1.0, 540   # two people in view: no zoom
    if tr['mode'] == 'fit':
        world.VWIN = None
    else:
        zz = min(max(z, 1.0), 1.3); ww = 1080 / zz * 9 / 16
        x0 = Q.clamp(tr['x'] - ww / 2, 0, 1920 - ww)
        world.VWIN = (x0, x0 + ww)
    c, chars, bubbles = draw_world(s, T)
    if tr['mode'] == 'fit':
        return fit_frame(c)
    return crop_frame(c, tr['x'], z, cy)


def subtitle(im, T):
    cur = None
    for l in E.LINES:
        if l['start'] - 0.05 <= T < l['end'] + 0.1:
            cur = l
    if not cur: return
    words = E.words_of(cur)
    chunks, ch = [], []
    for w in words:
        if ch and (len(ch) >= 5 or sum(len(x[0]) + 1 for x in ch) + len(w[0]) > 26):
            chunks.append(ch); ch = []
        ch.append(w)
        if w[0][-1] in '.!?' and len(ch) >= 2:
            chunks.append(ch); ch = []
    if ch: chunks.append(ch)
    show = chunks[-1]
    for ch in chunks:
        if T < ch[-1][2]:
            show = ch; break
    d = ImageDraw.Draw(im); f = E.f1(66, 880); sp = d.textlength(' ', font=f)
    # wrap into up to 2 lines of <= 940 px
    lines, cur_l = [], []
    for w in show:
        trial = cur_l + [w]
        if cur_l and sum(d.textlength(x[0], font=f) for x in trial) + sp * (len(trial) - 1) > 940:
            lines.append(cur_l); cur_l = [w]
        else:
            cur_l = trial
    if cur_l: lines.append(cur_l)
    y = 1290 - (len(lines) - 1) * 44
    for ln in lines:
        tw = sum(d.textlength(w[0], font=f) for w in ln) + sp * (len(ln) - 1)
        x = VW / 2 - tw / 2
        for w, a, b in ln:
            col = (255, 214, 40) if a <= T < b + 0.05 else (255, 255, 255)
            d.text((x, y), w, font=f, fill=col, anchor='lm', stroke_width=8, stroke_fill=(20, 20, 20))
            x += d.textlength(w, font=f) + sp
        y += 88


def overlays(im, T, part, t):
    P = PARTS[part]; dur = P['b'] - P['a']
    E.logo(im)
    d = ImageDraw.Draw(im)
    for a, b, s in E.TIMERS:
        if a <= T < b and t >= 2.6:
            E.pill(im, s, VW - 36, 130, fill=(200, 40, 40), size=30, anchor='rm')
    # hook title (first 2.6 s)
    if t < 2.6:
        k = Q.clamp(t / 0.25) * Q.clamp((2.6 - t) / 0.3)
        if k > 0:
            l1, l2 = P['hook']
            ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((60, 190, VW - 60, 470), 40, fill=(20, 18, 50, int(215 * k)))
            im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
            a = int(255 * k)
            d.text((VW / 2, 275), l1, font=E.f1(88, 900), fill=(255, 214, 40), anchor='mm', stroke_width=8, stroke_fill=(20, 20, 20))
            d.text((VW / 2, 390), l2, font=E.f1(60, 880), fill=(255, 255, 255), anchor='mm', stroke_width=7, stroke_fill=(20, 20, 20))
    # call to action (last 2.8 s)
    if t > dur - 2.8:
        txt = P["cta"]
        f = E.f1(54, 900); w = d.textlength(txt, font=f) + 70
        d.rounded_rectangle((VW / 2 - w / 2, 230, VW / 2 + w / 2, 330), 50, fill=(225, 70, 70), outline=(43, 43, 43), width=5)
        d.text((VW / 2, 280), txt, font=f, fill=(255, 255, 255), anchor='mm')


def frame(part, track, i):
    P = PARTS[part]
    T = P['a'] + i / FPS; t = i / FPS
    E.set_state(T)
    k = shot_at(T); s = A.SHOTS[k]
    HIDE_BUB[0] = True   # subtitles carry the words; bubbles would cover faces in 9:16
    im = render_shot(k, T, track[i])
    tt = T - s.start
    j = i - int(round(tt * FPS)) - 1   # track entry of the previous shot's last frame
    if s.trans != 'cut' and tt < s.tdur and k > 0 and j >= 0:
        ease = Q.ease(tt / s.tdur)
        prev = render_shot(k - 1, T, track[j])
        if s.trans in ('fade', 'zoom'):
            im = Image.blend(prev, im, ease)
        elif s.trans == 'flash':
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), Q.clamp(1 - tt / s.tdur) * 0.9)
        elif s.trans == 'whip':   # clean slide (no blur)
            off = int(VW * ease)
            out = Image.new('RGB', (VW, VH)); out.paste(prev, (-off, 0)); out.paste(im, (VW - off, 0)); im = out
        elif s.trans == 'dip':
            if tt < s.tdur / 2:
                im = Image.blend(prev, Image.new('RGB', im.size), tt / (s.tdur / 2))
            else:
                im = Image.blend(Image.new('RGB', im.size), im, (tt - s.tdur / 2) / (s.tdur / 2))
    if s.subs:
        subtitle(im, T)
    overlays(im, T, part, t)
    return im


def chunk(part, a, b, out):
    CUR[0] = part
    track = json.load(open(f'{OUT}vt{part}_track.json'))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out],
                          stdin=subprocess.PIPE)
    for i in range(a, b):
        ff.stdin.write(frame(part, track, i).tobytes())
    ff.stdin.close(); ff.wait()


def render(part):
    P = PARTS[part]
    n = len(json.load(open(f'{OUT}vt{part}_track.json')))
    workers = 4; per = math.ceil(n / workers); procs = []; parts = []
    for w in range(workers):
        a, b = w * per, min(n, (w + 1) * per)
        o = f'{OUT}vt{part}_p{w}.mp4'; parts.append(o)
        procs.append(subprocess.Popen([sys.executable, D + 'vertical.py', 'chunk', str(part), str(a), str(b), o]))
    for p in procs:
        if p.wait(): raise SystemExit('render failed')
    lst = f'{OUT}vt{part}.txt'
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    vid = f'{OUT}vt{part}_video.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    dur = n / FPS
    final = f'{OUT}aua-tiktok-{part}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-ss', f"{P['a']:.3f}", '-t', f'{dur:.3f}', '-i', OUT + 'aua-audio.m4a',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', f'afade=t=in:d=0.05,afade=t=out:st={dur - 0.5:.3f}:d=0.5', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', '-shortest', final], check=True)
    for p in parts + [lst, vid]: os.remove(p)
    print('done', final)


if __name__ == '__main__':
    if MODE == 'analyse':
        analyse(int(sys.argv[2]))
    elif MODE == 'ana_chunk':
        ana_chunk(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif MODE == 'chunk':
        chunk(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif MODE == 'render':
        render(int(sys.argv[2]))
    elif MODE == 'still':   # still <part> <seconds into part> <png>
        part = int(sys.argv[2]); i = int(float(sys.argv[3]) * FPS)
        CUR[0] = part
        track = json.load(open(f'{OUT}vt{part}_track.json'))
        frame(part, track, i).save(sys.argv[4])
