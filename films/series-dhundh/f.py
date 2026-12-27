from world import *; import time   # face test: f.py "<maker>" "<face kwargs>" out
s=setup(560,700,24,amb=(.05,.06,.09),amb_e=.4); h=eval(sys.argv[1]); eval('h.face(%s)'%sys.argv[2]) if sys.argv[2] else None; b=h.root.scale[0]; hh=h.B['head'].head.z*b+.10*b; c=(h.root.matrix_world@h.B['head'].head)
area((-.55,c.y-.75,c.z-.35),(0,c.y,c.z+.06),(1,.50,.20),9,.25); area((.9,c.y+.55,c.z+.5),(0,c.y,c.z+.1),(1,.42,.14),26,.3); area((-.9,c.y+.6,c.z+.4),(0,c.y,c.z+.1),(.35,.55,1),20,.3); area((.3,c.y-1.2,c.z+.45),(0,c.y,c.z),(1,.72,.5),4,.4)
camera((.10,c.y-1.0*b,c.z+.03),(.0,c.y,c.z+.055),70,4,(0,c.y-.1,c.z+.05)); render('/home/claude/h3d/out/f.png'); comp('/home/claude/h3d/out/f.png',sys.argv[3],fog=(.05,.03,.02),dens=.02,start=1)
