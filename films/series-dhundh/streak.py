import re
t=open('/home/claude/h3d/cast.py').read()
t=t.replace("def shade2","def shade2"); 
t=t.replace("(hollow(H),.35)] if ghost","(hollow(H),.35),(tears(H,3),.9)] if ghost").replace("(hollow(H),.45)] if ghost","(hollow(H),.45),(tears(H,5),1.0)] if ghost")
open('/home/claude/h3d/cast.py','w').write(t)
