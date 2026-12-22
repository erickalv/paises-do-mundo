import json, random
from PIL import Image, ImageDraw
d=json.load(open('eu-1000-1300.json'))
W,H=900,700
def px(a,b): return ((a/100+12)/57*W,(72-b/100)/38*H)
def col(n):
    random.seed(n); return (int(random.random()*150+80),int(random.random()*150+80),int(random.random()*150+80))
for y in (1066,1200):
    im=Image.new('RGB',(W,H),(170,200,230)); dr=ImageDraw.Draw(im)
    for s in d:
        if s['y0']<=y<=s['y1']:
            for r in s['r'][:1]:
                dr.polygon([px(a,b) for a,b in r],fill=col(s['n']),outline=(0,0,0))
    im.save(f'p{y}.png')
