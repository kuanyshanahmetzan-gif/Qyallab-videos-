"""Split the v2 ElevenLabs batches into per-line clips using transcription word timestamps.

audio2/<voice>.mp3 + audio2/<voice>.words.json + batches2.json -> audio2/lines/<id>.wav/.json
Line boundaries are snapped to the quietest point between two lines.
"""
import json, os, re, subprocess, shutil
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
A2 = os.path.join(HERE, 'audio2')
OUT = os.path.join(A2, 'lines')
SR = 44100
os.makedirs(OUT, exist_ok=True)


def load(mp3):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def save(path, x):
    x = np.clip(x, -1, 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', path],
                   input=(x * 32767).astype(np.int16).tobytes(), check=True)


def env(x, win=0.02):
    n = int(SR * win)
    e = np.sqrt(np.convolve(x * x, np.ones(n) / n, mode='same'))
    return e


def quietest(e, a, b):
    a, b = int(a * SR), int(b * SR)
    if b <= a: return a / SR
    return (a + int(np.argmin(e[a:b]))) / SR


def is_tag(t):
    return '[' in t or ']' in t


B = json.load(open(os.path.join(HERE, 'batches2.json')))
report = []
for v, spec in B.items():
    x = load(os.path.join(A2, f'{v}.mp3'))
    e = env(x)
    words, intag = [], False
    for w in json.load(open(os.path.join(A2, f'{v}.words.json')))['words']:
        if w.get('type', 'word') != 'word': continue
        t = w['text']
        if t.startswith('['): intag = True
        if not intag: words.append(w)
        if intag and ']' in t: intag = False
    items = spec['items']
    counts = [len(re.sub(r"\[[^\]]*\]", " ", t).split()) for _, t in items]
    assert sum(counts) == len(words), (v, sum(counts), len(words))
    groups, k = [], 0
    for c in counts:
        groups.append(words[k:k + c]); k += c
    # cut points between lines
    cuts = [0.0]
    for g1, g2 in zip(groups, groups[1:]):
        a, b = g1[-1]['end'], g2[0]['start']
        lo, hi = min(a, b) - 0.12, max(a, b) + 0.12
        cuts.append(quietest(e, max(lo, cuts[-1] + 0.05), hi))
    cuts.append(len(x) / SR)
    thr = max(0.01, 0.06 * float(np.percentile(e, 95)))
    for (lid, text), g, c0, c1 in zip(items, groups, cuts, cuts[1:]):
        seg = x[int(c0 * SR):int(c1 * SR)]
        se = e[int(c0 * SR):int(c1 * SR)]
        loud = np.where(se > thr)[0]
        s0 = max(0, loud[0] - int(0.06 * SR)) if len(loud) else 0
        s1 = min(len(seg), loud[-1] + int(0.12 * SR)) if len(loud) else len(seg)
        seg = seg[s0:s1].copy()
        f = min(len(seg) // 4, int(0.015 * SR))
        if f:
            seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        st = c0 + s0 / SR
        dur = len(seg) / SR
        ws = [[w['text'], round(max(0, w['start'] - st), 3), round(min(dur, w['end'] - st), 3)] for w in g]
        save(os.path.join(OUT, f'{lid}.wav'), seg)
        json.dump({'dur': round(dur, 3), 'words': ws}, open(os.path.join(OUT, f'{lid}.json'), 'w'), ensure_ascii=False)
        report.append((lid, v, round(dur, 2), re.sub(r"\[[^\]]*\] *", "", text)[:40]))

# old Dana clip reused verbatim (identical text)
for ext in ('wav', 'json'):
    shutil.copy(os.path.join(HERE, 'audio', 'lines', f'96.{ext}'), os.path.join(OUT, f'old96.{ext}'))

for r in sorted(report): print(*r)
print('total speech', round(sum(r[2] for r in report), 1), 's,', len(report), 'clips')
