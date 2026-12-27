"""P3 thumbnail: two mothers, cheek to cheek. thumb3.py <scale> <spp>"""
import kit; from comic2lib import *; from comic3 import cocoon,store
SC=float(sys.argv[1]); kit.FOGD=.045; s=reset(); cam=camera(); COOL=(.42,.78,1)
T=store(5,9); P=Person('maa'); P.pose(pos=(.37,.10,.10),scale=1.05,yaw=.06,mouth=(.55,.5,-.6),lid=1,brow=(.9,1.1),pupil=.6,gaze=(-.70,.05),head=(-.02,-.06,-.10)); cocoon(P); tm=mat('tear',(.75,.85,.9),.05,coat=1)
for y in(0,1):
    for sx in(-1,1): z=-.13-.06*y; sphere('tr',(.012,.008,.020),(sx*.135,FY(.135,z)-.004,z),tm,P.hc,n=14)
F=Person('fake'); F.pose(pos=(-.36,.02,.10),scale=1.05,yaw=.10,mouth=(.52,1.35,1.9),lid=1,brow=(.5,-.9),head=(.02,.20,.10),hr=(-.6,-.1,.6),hl=(.62,-.46,1.02),curl=(.5,.35),spread=(.4,.5))
for o in F.hc.children:
    if o.name.startswith('lh'): o.hide_render=True
light('k',(1.3,-2.2,1.5),(.35,0,1.5),(1,.70,.42),62,.5); light('mu',(-.7,-1.3,.75),(-.36,0,1.6),(1,.34,.14),30,.3); light('t',(-.6,1.0,3.0),(-.3,.2,1.7),COOL,130,.4); light('r',(1.9,.6,2.2),(.4,.1,1.6),COOL,80,.5)
aim(cam,(.02,-2.72,1.56),(.02,0,1.475),44,.03,focus=(0,-.2,1.6),f=5.6)
s.render.resolution_x=int(1080*SC); s.render.resolution_y=int(1920*SC); s.cycles.samples=int(sys.argv[2]); s.render.filepath='/home/claude/b3d/out/th3_v.png'; bpy.ops.render.render(write_still=True); grade(s.render.filepath)
