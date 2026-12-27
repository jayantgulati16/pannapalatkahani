import sys; from PIL import Image
a=[Image.open(f'/home/claude/h3d/{n}.png').convert('RGB') for n in(sys.argv[1:] or ['a','b'])]; W=Image.new('RGB',(sum(i.width for i in a),a[0].height)); x=0
for i in a: W.paste(i,(x,0)); x+=i.width
W.save('/home/claude/h3d/s.png')
