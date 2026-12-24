import sys,glob
from PIL import Image,ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); F=sorted(glob.glob(d+'/[0-9]*.png')); I=[Image.open(f).convert('RGB') for f in F]; w,h=I[0].size
if w>220: s=220/w; w,h=220,int(h*s); I=[i.resize((w,h)) for i in I]
r=-(-len(I)//c); S=Image.new('RGB',(w*c,h*r))
for k,i in enumerate(I): ImageDraw.Draw(i).text((4,4),F[k][-8:-4],fill=(255,255,0)); S.paste(i,((k%c)*w,(k//c)*h))
S.save(o)
