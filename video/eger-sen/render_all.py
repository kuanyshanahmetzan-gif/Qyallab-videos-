import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
import all as A
t = time.time()
E.render(A.SHOTS, 0.0, E.TL['total'] + 2.0, '/home/user/Qyallab-videos-/out/eger-sen-video.mp4', workers=4)
print('done', time.time() - t)
