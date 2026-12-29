import sys,glob; from PIL import Image,ImageDraw
d=sys.argv[1]; fs=[(n,p) for n in sys.argv[2].split(',') for p in sorted(glob.glob(f'/home/claude/h3d/{d}/{n}/[0-9]*.png'))]; c=int(sys.argv[3]) if len(sys.argv)>3 else 10; w=1960//c; h=w*16//9
W=Image.new('RGB',(c*w,((len(fs)+c-1)//c)*h)); D=ImageDraw.Draw(W)
for i,(n,p) in enumerate(fs): W.paste(Image.open(p).convert('RGB').resize((w,h)),((i%c)*w,(i//c)*h)); D.text(((i%c)*w+4,(i//c)*h+3),n+' '+p[-8:-4],fill=(255,255,0))
W.save('/home/claude/h3d/a.png'); print(len(fs))
