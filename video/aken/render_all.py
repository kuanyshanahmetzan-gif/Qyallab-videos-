import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
t = time.time()
E.render(None, 0.0, E.TL['total'] + 10.5, '/home/user/Qyallab-videos-/out/aken-video.mp4', workers=int(sys.argv[1]) if len(sys.argv) > 1 else 4)
print('done', time.time() - t)
