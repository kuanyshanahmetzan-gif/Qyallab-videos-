import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s01, s28
from engine import Shot, push, still

def split(shots, maxd=4.6, piece=3.4):
    out = []
    for s in shots:
        if s.dur <= maxd:
            out.append(s); continue
        n = max(2, round(s.dur / piece))
        d = s.dur / n
        for k in range(n):
            off = k * d
            def fn(c, t, _s, f=s.fn, o=s, off=off):
                return f(c, t + off, o)
            if k == 0:
                cam = (lambda t, _s, cm=s.cam, o=s, off=off: cm(t + off, o)) if s.cam else None
                ns = Shot(s.start, s.start + d, fn, cam=cam, trans=s.trans, tdur=s.tdur, subs=s.subs)
            else:
                v = k % 3
                if v == 1:   # medium, drifting toward the upper middle where faces are
                    cam = push(1.22, 1.3, 960, 470, 960 + (60 if k % 2 else -60), 450)
                elif v == 2:   # back to wide with a slow pull
                    cam = push(1.08, 1.0)
                else:
                    cam = push(1.0, 1.12, 960, 540, 960 - 80, 500)
                ns = Shot(s.start + off, s.start + off + d, fn, cam=cam, trans='cut', subs=s.subs)
            out.append(ns)
    return out

SHOTS = split(s01.SHOTS + s28.SHOTS)
