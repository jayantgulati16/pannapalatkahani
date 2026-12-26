import kit; from rooms import *
import time
which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3])
for n in which:
    kit.FOGD=.030; s=reset(); cam=camera(); T=Set(deck=None,seed=2); T.moon((3,7,8),2.6); m=sphere('mo',(5.2,5.2,5.2),(.1,30,7.4),emis('mom',(.30,.62,.74),.62),n=64); m.visible_diffuse=m.visible_glossy=False; m.visible_shadow=False
    B=Person('bittu'); [setattr(o,'hide_render',True) for o in B.cat.children]; M=Person('maa'); P=Person('papa')
    B.pose(pos=(0,-.85,-.30),scale=1.0,mouth=(.95,.55,-.3),lid=1.0,lidl=1,brow=(1.35,1.1),pupil=.50,gaze=(0,.02),head=(-.02,0,0),hr=(-.235,-.30,1.30),hl=(.235,-.30,1.30),handR=(.10,pi,.25),handL=(.10,pi,-.25),curl=(.25,.25),spread=(.25,.25),shrug=.05)
    M.pose(pos=(-.60,.15,.30),scale=1.32,yaw=.10,mouth=(.30,1.15,2.0),lid=1,pupil=.30,brow=(.5,-.7),head=(.16,.36,.16),gaze=(.30,-.28)); 
    P.pose(pos=(.60,.10,.22),scale=1.28,yaw=-.12,mouth=(.0,.12,0),lid=1,brow=(.8,.7),pupil=.8,gaze=(-.10,.02),head=(.02,-.12,-.05),hl=(.045,-.40,1.17),handL=(.10,pi,-.1),hr=(-.30,-.10,.70),curl=(1,1)); h=P.hand[1]; h.f[0].set([V((.047,0,-.118)),V((.047,-.004,-.170)),V((.047,-.006,-.215)),V((.047,-.006,-.250)),V((.047,-.006,-.262)),V((.047,-.006,-.268))],[1.05,1.05,1,.95,.7,.1]); [setattr(o,'hide_render',True) for o in P.lan.children]; P.lamp.data.energy=0
    light('red',(-1.9,-1.5,.75),(-.6,0,2.0),(1,.07,.03),75,.4); light('blu',(1.9,-1.4,1.2),(.65,0,1.9),(.10,.50,1),80,.5); light('key',(0,-3.0,1.5),(0,-.9,1.15),(1,.72,.45),30,.6); light('rl',(-1.7,1.2,2.9),(-.4,0,1.9),(1,.22,.10),90,.6); light('rr',(1.8,1.2,2.9),(.4,0,1.9),(.35,.80,1),190,.6)
    if n=='v': W,H=1080,1920; aim(cam,(0,-4.4,1.45),(0,0,1.36),45,0,focus=(0,-1.0,1.5),f=8)
    else: W,H=1920,1080; aim(cam,(-.62,-3.9,1.55),(-.62,0,1.55),56,0,focus=(0,-1.0,1.5),f=8)
    s.render.resolution_x=int(W*SC); s.render.resolution_y=int(H*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/th_{n}.png'; bpy.ops.render.render(write_still=True); grade(s.render.filepath)
