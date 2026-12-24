import sys,time; sys.path.insert(0,'/home/claude/b3d')
from kohra import *
which=sys.argv[1].split(','); W=int(sys.argv[2]) if len(sys.argv)>2 else 432; spp=int(sys.argv[3]) if len(sys.argv)>3 else 32
s=reset(); s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.cycles.samples=spp
sh=world(); H=Hero(); C=Churel(); cam=camera(); key=light('key',(-1.6,-3.2,2.6),(0,0,1.4),(.62,.80,1),55,1.6); rim=light('rim',(1.8,2.4,3.0),(0,0,1.5),(.45,.80,1),150,1.0); fill=light('fill',(.9,-2.4,1.0),(0,0,1.6),(1,.62,.36),10,.8)
SC=dict(feet=((-.14,.02,0,0),(.14,-.05,0,0)),hr=(-.36,-.36,1.02),hl=(.45,-.27,.98),lathi='grip',handL=(0,pi/2+.13,0),curl=(1,1))
FAR=(0,60,-20)
def shot(n):
    if n=='face':
        H.pose(**{**SC,'hr':(-.34,-.42,1.16)},head=(.05,.06,-.12),gaze=(.55,.0),lid=1.0,brow=(.75,.8),mouth=(.42,.55,-.3),shrug=.03,swing=(.05,.08)); C.pose(pos=FAR)
        aim(cam,(-.12,-2.6,1.50),(0.02,0,1.52),62,.05,focus=(0,-.3,1.65),f=1.6)
    if n=='full':
        H.pose(**SC,head=(0,.0,.1),gaze=(0,.05),lid=.85,brow=(.1,0),mouth=(.03,.75,1.0)); C.pose(pos=FAR)
        aim(cam,(.35,-4.6,1.25),(0,0,1.08),58,0,focus=(0,-.2,1.5),f=2.8)
    if n=='churel':
        H.pose(pos=(0,60,-20)); H.lan.location=(-.95,-1.15,.95); C.pose(pos=(0,0,0),head=(.10,.16,0),hr=(-.62,-.62,1.50),hl=(.60,-.72,1.72),reach=.9,elbow=(1,1.1))
        aim(cam,(.15,-4.3,1.15),(0,0,1.50),50,-.05,focus=(0,-.2,2.0),f=2.8)
    if n=='behind':
        H.pose(**{**SC,'hr':(-.36,-.42,1.12),'hl':(.17,-.36,1.06),'lathi':None,'handL':None},head=(.04,-.05,.10),gaze=(-.75,.05),lid=1.0,brow=(.8,.85),mouth=(.16,.35,-.4),shrug=.05); C.pose(pos=(.60,.80,.42),yaw=0,head=(.34,.12,-.16),hr=(-.30,-.78,.93),hl=(.62,-.55,1.62),reach=.75,elbow=(.7,1.2),fdir=(-.1,-.9,-.75))
        aim(cam,(-.30,-3.7,1.15),(.24,0,1.80),46,.06,focus=(0,-.3,1.6),f=2.4)
for n in which:
    shot(n); s.render.filepath=f'/home/claude/b3d/s_{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t,1),flush=True)
