"""YouTube preview: wide-awake Aibek at night, his sleeping mother behind. -> out/uiqy-preview.png (1280x720)"""
import os; os.environ['QLAB_SS'] = '1.5'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *   # noqa
c = Canvas((0, 0, 0)); bg(c, roof('night'), None); c.img = c.img.filter(ImageFilter.GaussianBlur(3)); c.d = ImageDraw.Draw(c.img)
lights(c, [(1320, 520, 900, (120, 150, 255), .45), (1380, 500, 420, (255, 236, 180), .35)])
c.amb = (226, 226, 250); sidebed(c, 60, 1010, mama, 0, 'dream', w=900, s=.78); zzz(c, 300, 640, .6, 1.5)
c.amb = None; aibek(c, 1380, 1500, 1.5, 0, face="scared", arms="down"); cat(c, 1000, 1050, .8, 'sit', 0, True, 'sly')
big_text(c, 560, 160, "ҰЙҚЫ ЖОҚ!", 142, 1, fill=(255, 214, 40), stroke=17)
label(c, 790, 370, "11-ТҮН", 116, bg=(214, 32, 40))
c.img.resize((1280, 720), Image.LANCZOS).save('/home/user/Qyallab-videos-/out/uiqy-preview.png')
