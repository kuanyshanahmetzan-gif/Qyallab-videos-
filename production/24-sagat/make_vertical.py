"""Vertical 1080x1920 cut-downs of the 24 сағат video (TikTok parts, Shorts).

usage: python3 make_vertical.py <source.mp4> <outdir>
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
FONT = os.path.join(os.path.dirname(__file__), '../../public/fonts/Montserrat-Variable.ttf')
TMP = os.path.join(OUT, '_vert'); os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1920
ZW = 1242                     # 16:9 frame zoomed to this width, then cropped to 1080
ZH = ZW * 9 // 16 // 2 * 2
FY = (H - ZH) // 2 - 60       # frame a little above centre (TikTok UI covers the bottom)


def font(sz):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_name('Black')
    except Exception: pass
    return f


def ctext(d, y, s, sz, fill, stroke=8):
    d.text((W // 2, y), s, font=font(sz), fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0))


def badge(d, y, s, sz=64, col=(230, 40, 50)):
    f = font(sz); w = d.textlength(s, font=f)
    d.rounded_rectangle([W / 2 - w / 2 - 36, y - sz * 0.75, W / 2 + w / 2 + 36, y + sz * 0.75], radius=22, fill=col)
    d.text((W // 2, y), s, font=f, fill='white', anchor='mm')


def overlay(name, part, hook, bottom):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    badge(d, 230, '24 САҒАТ' + (f' · {part}' if part else ''))
    for i, ln in enumerate(hook):
        ctext(d, 345 + i * 88, ln, 72, (255, 255, 255) if i == 0 else (255, 214, 40))
    if bottom: ctext(d, FY + ZH + 110, bottom, 52, (255, 255, 255), 6)
    p = os.path.join(TMP, name + '_ov.png'); im.save(p); return p


def endcard(name, lines):
    im = Image.new('RGB', (W, H), (18, 20, 48)); d = ImageDraw.Draw(im)
    for r in range(900, 0, -30):
        k = r / 900; d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill=(int(18 + 160 * (1 - k)), int(20 + 30 * (1 - k)), int(48 + 10 * (1 - k))))
    badge(d, 640, '24 САҒАТ')
    y = 820
    for s, sz, col in lines:
        ctext(d, y, s, sz, col); y += int(sz * 1.35)
    badge(d, 1400, 'ҚиялLab', 56, (40, 40, 60))
    p = os.path.join(TMP, name + '_end.png'); im.save(p); return p


def build(name, segs, ov, end, end_dur=3.0):
    n = len(segs)
    fc, cat = [], ''
    for i, (a, b) in enumerate(segs):
        j = i + 4   # each segment is its own (fast-seeked) input, so nothing is buffered
        fc.append(f"[{j}:v]setpts=PTS-STARTPTS,fps=30[v{i}];"
                  f"[{j}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={b - a - 0.12:.2f}:d=0.12[a{i}];")
        cat += f"[v{i}][a{i}]"
    fc.append(f"{cat}concat=n={n}:v=1:a=1[cv][ca];")
    fc.append(f"[cv]split[s1][s2];"
              f"[s1]scale=-2:{H},crop={W}:{H},boxblur=28:2,eq=brightness=-0.18:saturation=0.8[bg];"
              f"[s2]scale={ZW}:{ZH},crop={W}:{ZH}[fg];"
              f"[bg][fg]overlay=0:{FY}[b1];[b1][1:v]overlay=0:0,format=yuv420p[main];")
    fc.append(f"[2:v]scale={W}:{H},fps=30,format=yuv420p,trim=0:{end_dur},setpts=PTS-STARTPTS[ev];"
              f"[3:a]atrim=0:{end_dur}[ea];"
              f"[main][ca][ev][ea]concat=n=2:v=1:a=1[ov][oa]")
    out = os.path.join(OUT, name + '.mp4')
    segin = []
    for a, b in segs: segin += ['-ss', str(a), '-t', f'{b - a:.3f}', '-i', SRC]
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'color=black:s=16x16:d=0.1', '-i', ov, '-loop', '1', '-t', str(end_dur), '-i', end,
           '-f', 'lavfi', '-t', str(end_dur), '-i', 'anullsrc=r=44100:cl=mono', *segin,
           '-filter_complex', ''.join(fc), '-map', '[ov]', '-map', '[oa]',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    print('ok', out)


SUB_AT, SUB_END, END = 316.38, 322.88, 659.6   # mid-video subscribe insert (8.5c) and total length

jobs = {
    'tiktok-1': dict(segs=[(0, SUB_AT)],
                     ov=overlay('tiktok-1', '1-БӨЛІМ', ['Бүкіл әлем маған', 'бағынса не болады?'], ''),
                     end=endcard('tiktok-1', [('ЖАЛҒАСЫ', 110, (255, 255, 255)), ('2-БӨЛІМДЕ!', 110, (255, 214, 40)),
                                              ('Профильге кіріп көр', 56, (255, 255, 255)), ('және жазылуды ұмытпа', 56, (255, 255, 255))])),
    'tiktok-2': dict(segs=[(306.27, SUB_AT), (SUB_END, END)],
                     ov=overlay('tiktok-2', '2-БӨЛІМ', ['Әр бұйрықтың', 'бағасы бар...'], ''),
                     end=endcard('tiktok-2', [('Сен 24 сағат', 90, (255, 255, 255)), ('не бұйырар едің?', 90, (255, 214, 40)),
                                              ('Комментке жаз!', 60, (255, 255, 255))])),
    'shorts': dict(segs=[(0, 4.84), (293.22, SUB_AT)],
                   ov=overlay('shorts', '', ['Бір сөзім —', 'бүкіл қала тоқтады!'], ''),
                   end=endcard('shorts', [('Не болды?', 110, (255, 255, 255)), ('Толық видео —', 80, (255, 214, 40)),
                                          ('арнада!', 80, (255, 214, 40)), ('Жазылуды ұмытпа', 56, (255, 255, 255))])),
}
for k in (sys.argv[3:] or jobs):
    build(k, **jobs[k])
