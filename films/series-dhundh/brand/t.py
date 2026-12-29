from PIL import Image
i=Image.open('/home/claude/h3d/brand/44.png'); b=Image.new('RGB',i.size,(22,30,46)); b.paste(i,(0,0),i); b.save('/home/claude/h3d/a.png')
