"""TikTok parts (1:00-1:30) in full vertical 1080x1920: the whole 16:9 frame (nothing cropped),
its sky/floor extended to fill the screen, title above, large karaoke subtitles below.

usage: SHOTS=shots2 LINES_FILE=lines2.json CLIPS=audio2/lines python3 tiktok_parts.py <full.mp4> <outdir> [part ...]
Renders the needed ranges without burnt-in subtitles (NO_SUBS) and composes them.
"""
import os, subprocess, sys
os.environ['NO_SUBS'] = '1'
import render as R
from PIL import Image, ImageDraw, ImageFont

FULL, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(OUT, '_tt'); os.makedirs(TMP, exist_ok=True)
FONTS = os.path.join(HERE, '../../public/fonts')
W, H = 1080, 1920
VH = 608                    # 1080 x 608: the full 16:9 frame
VY = 560                    # video top
SUB_Y = VY + VH + 40        # subtitles start under the video

PARTS = {
    'tiktok-1': dict(segs=[(0, 23.85), (41.06, 46.79), (110.81, 154.02), (191.66, 198.01)],
                     badge='24 САҒАТ · 1-БӨЛІМ', hook=['Бүкіл әлем саған', 'бағынса не болады?'],
                     end=[('ЖАЛҒАСЫ', 110, (255, 255, 255)), ('2-БӨЛІМДЕ!', 110, (255, 214, 40)),
                          ('Профильге кіріп көр', 56, (255, 255, 255)), ('және жазылуды ұмытпа', 56, (255, 255, 255))]),
    'tiktok-2': dict(segs=[(278.36, 316.38), (322.88, 368.64)],
                     badge='24 САҒАТ · 2-БӨЛІМ', hook=['Бір сөз бүкіл', 'қаланы тоқтатты...'],
                     end=[('Соңы не болды?', 90, (255, 255, 255)), ('Толық видео —', 80, (255, 214, 40)),
                          ('профильде!', 80, (255, 214, 40)), ('Комментке жаз', 56, (255, 255, 255))]),
}


def font(sz):
    f = ImageFont.truetype(os.path.join(FONTS, 'Montserrat-Variable.ttf'), sz)
    try: f.set_variation_by_name('Black')
    except Exception: pass
    return f


def ctext(d, y, s, sz, fill, stroke=8):
    d.text((W // 2, y), s, font=font(sz), fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0))


def badge(d, y, s, sz=60, col=(230, 40, 50)):
    f = font(sz); w = d.textlength(s, font=f)
    d.rounded_rectangle([W / 2 - w / 2 - 36, y - sz * 0.75, W / 2 + w / 2 + 36, y + sz * 0.75], radius=22, fill=col)
    d.text((W // 2, y), s, font=f, fill='white', anchor='mm')


def title_png(name, p):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    badge(d, 250, p['badge'])
    for i, ln in enumerate(p['hook']):
        ctext(d, 370 + i * 88, ln, 72, (255, 255, 255) if i == 0 else (255, 214, 40))
    f = os.path.join(TMP, name + '_title.png'); im.save(f); return f


def endcard_png(name, lines):
    im = Image.new('RGB', (W, H), (18, 20, 48)); d = ImageDraw.Draw(im)
    for r in range(900, 0, -30):
        k = r / 900; d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill=(int(18 + 160 * (1 - k)), int(20 + 30 * (1 - k)), int(48 + 10 * (1 - k))))
    badge(d, 640, '24 САҒАТ')
    y = 820
    for s, sz, col in lines:
        ctext(d, y, s, sz, col); y += int(sz * 1.35)
    badge(d, 1400, 'ҚиялLab', 56, (40, 40, 60))
    f = os.path.join(TMP, name + '_end.png'); im.save(f); return f


def ass_time(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'


def make_ass(name, segs):
    """karaoke subtitles from the same word timings the main video uses."""
    tl, _ = R.build()
    ev, off = [], 0.0
    for a, b in segs:
        prev, st = None, None
        n = int(round((b - a) * R.FPS))
        for k in range(n + 1):
            tg = a + k / R.FPS
            idx = max(i for i in range(len(tl)) if tl[i][0] <= tg + 1e-6)
            g, S = tl[idx]
            cur = R.sub_state(S, tg - g) if S.sh['sub'] and k < n else None
            if cur != prev:
                if prev: ev.append((st, off + k / R.FPS, prev))
                prev, st = cur, off + k / R.FPS
        off += b - a
    lines = []
    for s0, s1, (words, act) in ev:
        txt = ' '.join(('{\\c&H28D6FF&}' + w + '{\\c&HFFFFFF&}') if i == act else w for i, w in enumerate(words))
        lines.append(f'Dialogue: 0,{ass_time(s0)},{ass_time(s1)},Sub,,0,0,0,,{txt}')
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,8,70,70,{SUB_Y},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    f = os.path.join(TMP, name + '.ass')
    open(f, 'w').write(head + '\n'.join(lines) + '\n'); return f


def render_seg(a, b, out):
    if os.path.exists(out): return
    pd = os.path.relpath(os.path.join(TMP, 'parts_' + os.path.basename(out)[:-4]), HERE)
    subprocess.run(['python3', 'render.py', 'video', str(a), str(b), out], cwd=HERE, check=True,
                   env=dict(os.environ, NO_SUBS='1', PARTS=pd))


def build(name, p, end_dur=3.0):
    segfiles = []
    for i, (a, b) in enumerate(p['segs']):
        f = os.path.join(TMP, f'{name}_seg{i}.mp4'); render_seg(a, b, f); segfiles.append(f)
    title, end, ass = title_png(name, p), endcard_png(name, p['end']), make_ass(name, p['segs'])
    ins, fc, cat = [], [], ''
    for i, ((a, b), f) in enumerate(zip(p['segs'], segfiles)):
        ins += ['-i', f, '-ss', str(a), '-t', f'{b - a:.3f}', '-i', FULL]
        fc.append(f'[{2 * i}:v]trim=0:{b - a:.3f},setpts=PTS-STARTPTS,fps=30[v{i}];'
                  f'[{2 * i + 1}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={b - a - 0.12:.2f}:d=0.12[a{i}];')
        cat += f'[v{i}][a{i}]'
    k = 2 * len(segfiles)
    ins += ['-i', title, '-loop', '1', '-t', str(end_dur), '-i', end, '-f', 'lavfi', '-t', str(end_dur), '-i', 'anullsrc=r=44100:cl=mono']
    fc.append(f'{cat}concat=n={len(segfiles)}:v=1:a=1[cv][ca];')
    # the scene itself continues up (sky/wall) and down (floor/ground): edge colours are extended outwards
    TB, BB = VY + 4, H - VY - VH + 4
    fc.append(f'[cv]scale={W}:{VH},split=3[m0][t0][u0];'
              f'[m0]crop={W}:{VH - 8}:0:4[m];'
              f'[t0]crop={W}:10:0:4,scale=1:1:flags=area,scale={W}:{TB}:flags=bicubic[t];'
              f'[u0]crop={W}:10:0:{VH - 14},scale=1:1:flags=area,scale={W}:{BB}:flags=bicubic[u];'
              f'[t][m][u]vstack=inputs=3[b1];[b1][{k}:v]overlay=0:0[b2];'
              f"[b2]ass='{ass}':fontsdir='{os.path.abspath(FONTS)}',format=yuv420p[main];")
    fc.append(f'[{k + 1}:v]scale={W}:{H},fps=30,format=yuv420p,trim=0:{end_dur},setpts=PTS-STARTPTS[ev];'
              f'[{k + 2}:a]atrim=0:{end_dur}[ea];[main][ca][ev][ea]concat=n=2:v=1:a=1[ov][oa]')
    out = os.path.join(OUT, name + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', ''.join(fc), '-map', '[ov]', '-map', '[oa]',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', out], check=True)
    print('ok', out)


for n in (sys.argv[3:] or PARTS):
    build(n, PARTS[n])
