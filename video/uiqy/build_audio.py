"""Voice: cut each scene's TTS into lines by its word timings, pitch-shift the other speakers (free), insert the mother's shout -> timeline + mouth."""
import json, os, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; ROOT = os.path.abspath(D + '../..') + '/'
A = ROOT + 'public/audio/uiqy/'; OUT = ROOT + 'out/'; SR = 44100; GAP = 0.7
V = {'eskishi': (-3.5, 0.95), 'dauren': (3, 1.05), 'saule': (4.5, 1.0), 'baker': (-2, 1.0), 'sweeper': (-4.5, 1.0), 'taxi': (2, 1.03)}
L = json.load(open(D + 'lines.json'))
def load(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)
def ff(x, af):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)
def shift(x, st, t): return ff(x, f'rubberband=pitch={2 ** (st / 12):.5f}:tempo={t}:pitchq=quality:transients=smooth:formant=shifted,aresample={SR}')      # clean shifter: atempo made the words stutter
def pauses(x):
    """silences of the recording [(start, end)], s. The transcript's times are only rough, so lines are cut inside these."""
    h = SR // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, 'same')[::h]) + 1e-6); q = list(e < np.percentile(e, 90) - 28) + [False]; out = []; a = None
    for k, v in enumerate(q):
        if v and a is None: a = k
        if not v and a is not None:
            if k - a >= 6: out.append((a / 100, k / 100))
            a = None
    return out
def level(x, db): y = x * (10 ** (db / 20) / (x.std() + 1e-9)); return y * min(1.0, 0.9 / np.abs(y).max())
def chorus(seg, sts):
    g = [shift(seg, s, 1.0) for s in sts]; acc = np.zeros(max(map(len, g)) + 1300 * len(g), np.float32)
    for j, z in enumerate(g): acc[j * 1100:j * 1100 + len(z)] += z * 0.5
    return acc
# extra silence after a line (s): room for a gag, a sound or a feeling
EXTRA = {(0, 1): .2, (0, 4): .3, (1, 3): .3, (1, 8): .5, (1, 10): .3, (1, 11): .3, (2, 1): .5, (2, 3): .5, (2, 5): .3, (2, 7): .4, (3, 2): .3, (3, 3): .5, (3, 7): .5, (3, 8): .4, (4, 2): .3, (4, 3): .4, (4, 6): .4, (4, 8): .5, (4, 9): .5,
         (4, 12): .7, (5, 1): .6, (5, 2): .4, (5, 3): .8, (5, 5): .5, (5, 6): .4, (5, 7): .6, (5, 8): .7, (6, 1): .5, (6, 3): .4, (6, 4): .3, (6, 7): .5, (6, 8): .5, (7, 1): .4, (7, 3): .7, (7, 4): .5, (7, 7): .6, (8, 1): .8, (8, 2): 1.4, (8, 3): .6, (8, 5): .3, (8, 6): .5, (8, 8): .8, (8, 10): .2}
BUB = {(l['scene'], l['idx']) for l in L if l['role']}
shout = level(load(ROOT + 'public/audio/alem/mama.mp3')[:int(.93 * SR)], -19.0)      # «АЙБЕКЖАН!» from the earlier video
mx = load(A + 'mama.mp3'); mw = json.load(open(D + 'words/mama.json'))['words']; mp = pauses(mx); mcut = [0.0]; mn = [2, 2, 9]
for q in (2, 4): r0, r1 = [r for r in mp if r[1] < mw[q]['start'] + .2][-1]; mcut.append(max(r1 - .07, (r0 + r1) / 2))
mcut.append(len(mx) / SR)
def mclip(n):
    """n-th new line of the mother -> (sound, word times)"""
    k = sum(mn[:n]); c0, c1 = mcut[n], mcut[n + 1]
    return level(mx[int(c0 * SR):int(c1 * SR)], -19.0), [(max(0., a['start'] - c0), min(a['end'], c1) - c0) for a in mw[k:k + mn[n]]]
def mother(i, idx):
    sh = (shout, [(0.0, .74)])
    if (i, idx) == (1, 2): return mclip(0)
    if (i, idx) == (8, 6): return mclip(2)
    if i == 8: return sh
    y, w = mclip(1); g = np.zeros(int(.2 * SR), np.float32); o = (len(shout) + len(g)) / SR
    return np.concatenate([shout, g, y]), sh[1] + [(a + o, b + o) for a, b in w]
tl, scenes, allx, off = [], [], [], 0.0; lvl = {}
for i in range(9):
    x = load(A + f'{i}.mp3'); T = len(x) / SR; ws = json.load(open(D + f'words/{i}.json'))['words']; ls = [l for l in L if l['scene'] == i]; q = 0; sp = {}
    for l in ls:
        if l['who'] == 'mama': continue
        n = len(l['text'].split()); w = [(a['start'], min(a['end'], T)) for a in ws[q:q + n]]; q += n; sp[l['idx']] = w
    assert q == len(ws), (i, q, len(ws))
    ids = list(sp); t0 = 0.0; parts = []; P = pauses(x); cuts = {}
    for a, b in zip(ids, ids[1:]):      # real silence before the next line: keep 70 ms of it so no first sound is lost
        s0 = sp[b][0][0]; r0, r1 = [r for r in P if s0 - .5 < r[1] < s0 + .15][-1]; cuts[a] = max(r1 - .07, (r0 + r1) / 2)
        sp[b][0] = (r1, max(sp[b][0][1], r1 + .1)); w = sp[a][-1]; sp[a][-1] = (w[0], max(w[0] + .15, min(w[1], r0 + .05)))
    for k, l in enumerate(ls):
        who, idx = l['who'], l['idx']
        if who == 'mama': seg, w = mother(i, idx); c0 = 0.0; r = 1.0
        else:
            j = ids.index(idx); w = sp[idx]
            c0 = 0.0 if j == 0 else cuts[ids[j - 1]]; c1 = T if j == len(ids) - 1 else cuts[idx]
            seg = x[int(c0 * SR):int(c1 * SR)].copy(); r = 1.0
            if who in V: seg = shift(seg, *V[who]); r = 1 / V[who][1]
            if who == 'kids': seg = chorus(seg, (-3, .5, 3))
            if who == 'bai' and i == 2: seg = ff(seg, 'highpass=f=260,lowpass=f=4200')      # from the tablet
        if who != 'mama':      # every line equally loud, so no quiet one gets lost under the music
            h = SR // 50; f = seg[:len(seg) // h * h].reshape(-1, h).std(1); lv = np.sqrt(np.mean(f[f > .12 * np.percentile(f, 95)] ** 2)); lvl[(i, idx)] = 20 * np.log10(lv); seg = seg * min(10 ** (float(np.clip(-17.5 - lvl[(i, idx)], -7, 9)) / 20), .95 / np.abs(seg).max())
        seg = np.array(seg, np.float32); fd = int(.006 * SR); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        W = [[round(off + t0 + (a - c0) * r, 3), round(off + t0 + (b - c0) * r, 3)] for a, b in w]
        tl.append(dict(scene=i, idx=idx, who=who, role=l['role'], text=l['text'], start=W[0][0], end=W[-1][1], words=W, bubble=(i, idx) in BUB))
        parts.append(seg); t0 += len(seg) / SR
        if k < len(ls) - 1: g = np.zeros(int((.25 + EXTRA.get((i, idx), 0)) * SR), np.float32); parts.append(g); t0 += len(g) / SR
    y = np.concatenate(parts); scenes.append(dict(start=round(off, 3), dur=round(len(y) / SR, 3))); allx += [y, np.zeros(int(GAP * SR), np.float32)]; off += len(y) / SR + int(GAP * SR) / SR
v = np.clip(np.concatenate(allx[:-1]), -1, 1); total = len(v) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', OUT + 'uiqy-voice.wav'], input=v.astype(np.float32).tobytes(), check=True)
hop = SR // 30; rms = np.array([np.sqrt(np.mean(v[k * hop:(k + 1) * hop] ** 2) + 1e-12) for k in range(int(total * 30))]); rms = rms / (np.percentile(rms, 95) + 1e-9)
json.dump([round(float(min(1.5, r)), 3) for r in rms], open(D + 'mouth.json', 'w'))
json.dump(dict(lines=tl, scenes=scenes, total=round(total, 3)), open(D + 'timeline.json', 'w'), ensure_ascii=False, indent=0)
print('total %.2f' % total, [s['dur'] for s in scenes])
for l in tl:
    m = min(b[0] - a[1] for a, b in zip(l['words'], l['words'][1:])) if len(l['words']) > 1 else 0
    if l['end'] - l['start'] < .3 or m < -.02: print('odd', l['scene'], l['idx'], l['start'], l['end'], m)
print('line levels before levelling, dB:', sorted((round(float(v), 1), k) for k, v in lvl.items())[:8], 'max', round(float(max(lvl.values())), 1))
