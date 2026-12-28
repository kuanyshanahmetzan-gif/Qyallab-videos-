"""Free word timing for a clip without a transcript: sentence ends are matched to the recording's own pauses (dynamic programming), words inside a sentence are spread by length."""
import json, os, re, subprocess, sys, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; A = os.path.abspath(D + '../../public/audio/zatqa') + '/'; SR = 16000; H = 160
def env(f):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    return 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, 'same')[::H]) + 1e-6), len(x) / SR
def runs(q):
    o = []; a = None
    for k, v in enumerate(list(q) + [False]):
        if v and a is None: a = k
        if not v and a is not None: o.append((a / 100, k / 100)); a = None
    return o
def size(w): return len(re.sub(r'[^\w]', '', w)) + 1.2
def align(k):
    e, T = env(A + f'{k}.mp3'); P = [p for p in runs(e < np.percentile(e, 90) - 26) if p[1] - p[0] >= .07 and p[0] > .1 and p[1] < T - .1]
    W = open(D + f'tts/{k}.txt').read().split(); U = [[]]
    for w in W:
        U[-1].append(w)
        if re.search(r'[.!?]$', w): U.append([])
    U = [u for u in U if u]; n = [sum(map(size, u)) + 1 for u in U]; voiced = T - .35 * (len(U) - 1); rate = voiced / sum(n)
    C = {-1: (0.0, 0.0, None)}; hist = []      # state: pause index -> (cost, start of next sentence, previous)
    for i in range(len(U) - 1):
        N = {}
        for j, p in enumerate(P):
            best = min(((c + (((p[0] - s) - n[i] * rate) / (.12 + .18 * n[i] * rate)) ** 2 - 6 * min(p[1] - p[0], .5), q) for q, (c, s, _) in C.items() if q < j), default=None)
            if best: N[j] = (best[0], p[1], best[1])
        hist.append(N); C = N
    end = min(C, key=lambda j: C[j][0] + (((T - C[j][1]) - n[-1] * rate) / (.12 + .18 * n[-1] * rate)) ** 2); path = [end]
    for N in hist[:0:-1]: path.append(N[path[-1]][2])
    path = path[::-1]; st = [0.0] + [P[j][1] for j in path]; en = [P[j][0] for j in path] + [T]; out = []
    for u, a, b in zip(U, st, en):
        z = sum(map(size, u)); c = a
        for w in u: d = (b - a) * size(w) / z; out.append(dict(text=w, start=round(c, 3), end=round(c + d * .94, 3))); c += d
    return out
if __name__ == '__main__':
    for k in ('n0', 'n1', 'n2', 'n5', 'n7', 'n8'):
        r = json.load(open(D + f'words/{k}.json'))['words']; o = align(k); er = np.array([abs(a['start'] - b['start']) for a, b in zip(r, o)]); s = [0] + [i + 1 for i, w in enumerate(r[:-1]) if re.search(r'[.!?]$', w['text'])]
        print(k, len(r) == len(o), 'word mean %.2f p95 %.2f max %.2f | sentence start max %.2f' % (er.mean(), np.percentile(er, 95), er.max(), er[s].max()))
    for k in ('n3', 'n4'):      # these two takes came back without word times
        a = align(k); json.dump(dict(words=a), open(D + f'words/{k}.json', 'w'), ensure_ascii=False); print(k, ' '.join(w['text'] + f"@{w['start']:.1f}" for w in a if w['text'][0].isupper()))
