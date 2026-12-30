"""all scenes of «Егер өміріңді артқа қайтара алсаң ше?», part 1"""
from scenes_a import *   # noqa
import os as _os
if _os.path.exists(E.D + 'scenes_b.py'): from scenes_b import *   # noqa
if _os.path.exists(E.D + 'scenes_c.py'): from scenes_c import *   # noqa
SH.sort(key=lambda x: x.start)
for _p, _n in zip(SH, SH[1:]): _p.end = _n.start
SH[-1].end = E.TL['total'] + 3.2 if _os.path.exists(E.D + 'scenes_c.py') else SH[-1].start + 4
E.TAGS.clear(); E.TIMERS.clear()
_c = [(WF(2, 4, "бір") + .1, 1)] + [(PR[k], k) for k in sorted(PR)] + ([(WF(10, 8, "Отыз"), 30), (WF(10, 8, "Елу"), 50), (WF(10, 8, "Жетпіс"), 70), (WF(10, 15, "тоқсан"), 99)])
for (a, n), (b, _) in zip(_c, _c[1:] + [(SC[14]['start'], 0)]): E.TIMERS.append((a, b, f"ЕСЕПТЕГІШ: {n}"))
_l = [(SC[14]['start'] + .2, 98), (WF(14, 6, "барлық"), 6), (WF(14, 10, "кетті"), 3), (WF(14, 14, "кетті"), 2), (WF(14, 19, "кетті"), 1), (WF(14, 23, "болып"), 0)]
for (a, n), (b, _) in zip(_l, _l[1:] + [(SC[15]['start'] - .2, 0)]): E.TIMERS.append((a, b, f"ҚАЛҒАН АЙБЕК: {n}"))
