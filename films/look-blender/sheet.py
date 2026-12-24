import sys
from PIL import Image
f=sys.argv[2:]; I=[Image.open(x).convert('RGB') for x in f]; h=max(i.height for i in I); W=sum(i.width for i in I); o=Image.new('RGB',(W,h)); x=0
for i in I: o.paste(i,(x,0)); x+=i.width
o.save(sys.argv[1])
