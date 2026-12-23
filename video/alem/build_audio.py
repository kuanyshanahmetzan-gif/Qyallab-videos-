"""Voice: split each scene's TTS into lines, pitch-shift non-narrator speakers (free), join scenes -> timeline + mouth."""
import json, math, re, subprocess, numpy as np, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/home/user/Qyallab-videos-/public/audio/alem/'
OUT = '/home/user/Qyallab-videos-/out/'
SR = 44100; GAP = 0.7
V = {'aisha': (5, 1.04), 'ake': (-3, 0.97), 'dauren': (3, 1.05), 'erlan': (-1.5, 0.98),
     'saule': (4.5, 1.0), 'seller': (3, 1.02), 'tv': (-1, 1.05), 'guard': (-4.5, 0.96)}
L = json.load(open(D + 'lines.json'))
W = {str(i): json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words', f'{i}.json')))['words'] for i in range(8)}
def load(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)
def ff(x, af):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-'],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)
def shift(x, st, t):
    p = 2 ** (st / 12)
    return ff(x, f'asetrate={int(SR * p)},aresample={SR},atempo={t / p:.5f}')
# mother: a real Kazakh female voice (ElevenLabs «Aruzhan», eXEr1iiK7vnX4qM1sNwu), used as recorded, no pitch-shifting.
# line -> (cut start, cut end, word times) in mama.mp3; both «котлет» shouts use the same take
_K = (0.0, 2.5, [(0.0, 0.72), (0.96, 1.52), (1.56, 2.24)])
MAMA = {(1, 2): _K, (7, 4): _K, (2, 4): (2.6, 4.8, [(2.8, 3.76), (3.88, 4.0), (4.04, 4.56)]),
        (6, 5): (4.85, 7.72, [(5.04, 6.0), (6.04, 6.32), (6.36, 6.72), (6.76, 7.68)]),
        (6, 10): (7.72, 11.78, [(7.76, 8.88), (8.96, 9.2), (9.24, 10.08), (10.12, 10.24), (10.28, 10.72), (10.76, 10.987), (11.013, 11.76)]),
        (6, 13): (11.78, 14.18, [(11.8, 12.16), (12.2, 13.04), (13.08, 14.16)]),
        (6, 15): (14.18, 16.04, [(14.2, 15.04), (15.12, 15.84)]), (6, 19): (16.1, 17.4, [(16.24, 16.52), (16.56, 16.8), (16.88, 17.36)])}
def level(x, db):
    y = x * (10 ** (db / 20) / (x.std() + 1e-9)); return y * min(1.0, 0.9 / np.abs(y).max())
def pauses(f, db=-38, d=0.18):
    e = subprocess.run(['ffmpeg', '-i', f, '-af', f'silencedetect=n={db}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', e)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', e)]
    return list(zip(st, en))
def weight(l):
    return len(l) + 8 * l.count('...') + 4 * l.count('—') + 3 * len(re.findall(r'[.,!?:]', l))
def dp_spans(f, T, texts, alpha=8.0, beta=2.0):
    P = [p for p in pauses(f) if p[0] > 0.2 and p[1] < T - 0.1]
    w = [weight(l) for l in texts]; rate = T / sum(w); n = len(texts); m = len(P)
    pos = [(0, 0)] + P + [(T, T)]
    def lc(k, a, b):
        d = pos[b][0] - pos[a][1]
        if d <= 0.15: return 1e9
        return alpha * math.log((d + 0.6) / (w[k] * rate + 0.6)) ** 2
    INF = 1e18
    dp = [[INF] * (m + 2) for _ in range(n + 1)]; bk = [[None] * (m + 2) for _ in range(n + 1)]
    dp[0][0] = 0
    for k in range(n):
        for a in range(m + 2):
            if dp[k][a] >= INF: continue
            for b in (range(a + 1, m + 1) if k < n - 1 else [m + 1]):
                c = dp[k][a] + lc(k, a, b) - (beta * (pos[b][1] - pos[b][0]) if k < n - 1 else 0)
                if c < dp[k + 1][b]: dp[k + 1][b] = c; bk[k + 1][b] = a
    b = m + 1; res = []
    for k in range(n, 0, -1):
        a = bk[k][b]
        if k < n: res.append(pos[b])
        b = a
    res = res[::-1]
    st = [0] + [r[1] for r in res]; en = [r[0] for r in res] + [T]
    return list(zip(st, en))
def spans(i, f, T, ls):
    if str(i) in W:
        ws = [x for x in W[str(i)] if x['type'] == 'word']; out = []; k = 0
        for l in ls:
            n = len(l['text'].split()); out.append((ws[k]['start'], ws[k + n - 1]['end'])); k += n
        return out
    return dp_spans(f, T, [l['text'] for l in ls])

WL = {}
TRIM = {}
# extra silence after a line (s): room for the sybyzgy / a deep breath
EXTRA = {(0, 5): 0.5, (1, 8): 3.2, (3, 16): 0.4, (4, 14): 0.3, (5, 1): 0.3, (6, 10): 0.6, (6, 12): 0.5, (6, 13): 2.0, (6, 15): 0.5, (7, 3): 0.3}
# speech clouds only at the key moments (not on every line)
BUB = {(0, 1), (0, 5), (1, 2), (1, 4), (1, 6), (2, 4), (2, 9), (3, 2), (3, 5), (3, 9), (3, 11), (3, 18), (4, 4), (4, 8), (4, 12), (4, 17),
       (5, 3), (6, 3), (6, 5), (6, 13), (6, 15), (6, 19), (7, 4), (7, 6), (7, 8), (7, 11)}
mama = load(A + 'mama.mp3')
tl = []; scenes = []; off = 0.0; allx = []
for i in range(8):
    f = A + f'{i}.mp3'; x = load(f); T = len(x) / SR
    ls = [l for l in L if l['scene'] == i]
    sp = spans(i, f, T, ls); n = len(sp)
    ws_ = [x for x in W[str(i)] if x['type'] == 'word']; WL[i] = []; q = 0
    for l in ls:
        nn = len(l['text'].split()); WL[i].append([(x['start'], x['end']) for x in ws_[q:q + nn]]); q += nn
    cuts = [0] + [(sp[k][1] + sp[k + 1][0]) / 2 for k in range(n - 1)] + [T]
    t0 = 0; parts = []
    for k, l in enumerate(ls):
        a, b = int(cuts[k] * SR), int(cuts[k + 1] * SR); seg = x[a:b].copy()
        lead = sp[k][0] - cuts[k]; tail = cuts[k + 1] - sp[k][1]
        who = l['who']; sw = None
        if (i, l['idx']) in MAMA:
            a_, b_, sw = MAMA[(i, l['idx'])]; b_ = min(b_, len(mama) / SR)
            seg = level(mama[int(a_ * SR):int(b_ * SR)], -20.0 if l['text'].isupper() or '!' in l['text'] else -24.0)
            lead = sw[0][0] - a_; tail = b_ - sw[-1][1]
        if who in V:
            st, tp = V[who]; seg = shift(seg, st, tp); r = (1 / tp)
            if who == 'tv': seg = ff(seg, 'highpass=f=250,lowpass=f=5000')
            lead *= r; tail *= r
        elif who == 'both':   # Aibek's own voice + the dad's, together
            g = [seg, shift(seg, -4, 1.0)]
            m_ = max(len(z) for z in g); acc = np.zeros(m_, np.float32)
            for z in g: acc[:len(z)] += z * 0.6
            seg = acc
        elif who == 'kids':   # a group: three shifted copies, slightly offset
            g = [shift(seg, s, 1.0) for s in (3, 5.5, 7.5)]
            m_ = max(len(z) for z in g); acc = np.zeros(m_ + 4000, np.float32)
            for j, z in enumerate(g): acc[j * 1300: j * 1300 + len(z)] += z * 0.5
            seg = acc
        txt = l['text']; wt_override = None
        if (i, l['idx']) in TRIM:   # keep only some phrases of this line (a shorter subscribe reminder)
            ws_all = txt.split(); lw0 = WL[i][k]; pcs = []; wt_override = []; acc_t = 0.0; kept = []
            for q0, q1 in TRIM[(i, l['idx'])]:
                a0 = lw0[q0][0] - 0.03 if q0 == 0 else max(lw0[q0][0] - 0.03, lw0[q0 - 1][1] + 0.01)
                b0 = lw0[q1 - 1][1] + 0.06 if q1 >= len(lw0) else min(lw0[q1 - 1][1] + 0.06, lw0[q1][0] - 0.02)
                pc = x[int(a0 * SR):int(b0 * SR)].copy(); fz = int(0.025 * SR)
                pc[:fz] *= np.linspace(0, 1, fz); pc[-fz:] *= np.linspace(1, 0, fz)   # no clicks / half-syllables at the joins
                if pcs: pcs.append(np.zeros(int(0.2 * SR), np.float32)); acc_t += 0.2
                for q in range(q0, q1):
                    wt_override.append((acc_t + lw0[q][0] - a0, acc_t + lw0[q][1] - a0)); kept.append(ws_all[q])
                pcs.append(pc); acc_t += len(pc) / SR
            seg = np.concatenate(pcs); txt = ' '.join(kept); lead = 0.04; tail = 0.08
        seg = np.array(seg, np.float32); fd = int(0.006 * SR); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        d = len(seg) / SR
        r_ = (1 / V[who][1]) if who in V else 1.0
        lw = WL[i][k]
        wtimes = [[round(off + t0 + (a_ - cuts[k]) * r_, 3), round(off + t0 + (b_ - cuts[k]) * r_, 3)] for a_, b_ in lw]
        if sw: wtimes = [[round(off + t0 + p - a_, 3), round(off + t0 + q - a_, 3)] for p, q in sw]
        if wt_override is not None:
            wtimes = [[round(off + t0 + a_, 3), round(off + t0 + b_, 3)] for a_, b_ in wt_override]
        tl.append(dict(scene=i, idx=l['idx'], who=who, role=l['role'], text=txt,
                       start=round(off + t0 + max(0, lead), 3), end=round(off + t0 + d - max(0, tail), 3), words=wtimes, bubble=(i, l['idx']) in BUB))
        parts.append(seg); t0 += d
        if k < len(ls) - 1:   # a short breath between lines
            g_ = 0.25 + EXTRA.get((i, l['idx']), 0.0)
            parts.append(np.zeros(int(g_ * SR), np.float32)); t0 += g_
    y = np.concatenate(parts)
    scenes.append(dict(start=round(off, 3), dur=round(len(y) / SR, 3)))
    allx.append(y); allx.append(np.zeros(int(GAP * SR), np.float32))
    off += len(y) / SR + GAP
    print(i, '%.2f -> %.2f' % (T, len(y) / SR))
v = np.clip(np.nan_to_num(np.concatenate(allx[:-1])), -1, 1)
total = len(v) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', OUT + 'alem-voice.wav'],
               input=v.astype(np.float32).tobytes(), check=True)
# mouth: per-frame RMS, normalised
hop = SR // 30; nfr = int(total * 30) + 1
rms = np.array([np.sqrt(np.mean(v[k * hop:(k + 1) * hop] ** 2) + 1e-12) for k in range(nfr)])
rms = rms / (np.percentile(rms, 95) + 1e-9)
json.dump([round(float(min(1.5, r)), 3) for r in rms], open(D + 'mouth.json', 'w'))
json.dump(dict(lines=tl, scenes=scenes, total=round(total, 3)), open(D + 'timeline.json', 'w'), ensure_ascii=False, indent=0)
print('total %.2f' % total)
