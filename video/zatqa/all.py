import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes
from engine import Shot, push

def split(shots, maxd=4.8, piece=3.4):
    out = []
    for s in shots:
        fl = getattr(s.fn, 'flat', False)
        if s.dur <= maxd or fl and s.dur <= 5.3:
            out.append(s); continue
        n = max(2, round(s.dur / piece)); d = s.dur / n
        for k in range(n):
            off = k * d
            def fn(c, t, _s, f=s.fn, o=s, off=off):
                return f(c, t + off, o)
            if k == 0:
                cam = (lambda t, _s, cm=s.cam, o=s, off=off: cm(t + off, o)) if s.cam else None
                ns = Shot(s.start, s.start + d, fn, cam=cam, trans=s.trans, tdur=s.tdur, subs=s.subs)
            else:
                v = k % 3
                cam = push(1.13, 1.18, 960, 505) if fl else push(1.2, 1.28, 960, 470, 960 + (60 if k % 2 else -60), 450) if v == 1 else push(1.08, 1.0) if v == 2 else push(1.0, 1.1, 960, 540, 880, 500)
                ns = Shot(s.start + off, s.start + off + d, fn, cam=cam, trans='cut', subs=s.subs)
            out.append(ns)
    return out

SHOTS = split(scenes.SH)
