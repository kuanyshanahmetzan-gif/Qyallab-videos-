"""YouTube preview: find Aibek among the toy bears. -> out/artqa-preview.png (1280x720)"""
import os; os.environ['QLAB_SS'] = '1.5'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import *   # noqa
c = Canvas((0, 0, 0)); bgz(c, toyclose(False, True), 1.15, 960, 520, 3)
for x in (300, 1640): bear(c, x, 1010, 1.75, shadow=False)
bear(c, 960, 1050, 2.25, True, face='scared', speak=False)
big_text(c, 960, 130, "АЙБЕКТІ ТАП!", 178, 1, fill=(255, 226, 40), stroke=20)
c.img.resize((1280, 720), Image.LANCZOS).save('/home/user/Qyallab-videos-/out/artqa-preview.png')
