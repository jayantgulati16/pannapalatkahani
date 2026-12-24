from stage import *
import stage as S
which=sys.argv[1].split(','); S.build(int(sys.argv[2]),int(sys.argv[3]))
from stage import *
s,G,B,H,D,C,cam=S.s,S.G,S.B,S.H,S.D,S.C,S.cam
key,rim,fill,cardF,cardB=S.key,S.rim,S.fill,S.cardF,S.cardB
def march(t,y0=3.2,sp=1.0,only=None):
    P=[(-.72,0),(.70,.25),(-.62,1.35),(.75,1.55),(.02,2.5),(-.75,2.9)]
    for i,b in enumerate(B):
        if only is None or i in only: b.pose((P[i][0],y0+P[i][1]*sp,0),0,t)
def shot(n):
    S.clear()
    if n=='01':
        G.set(.0,1,.7); H.pose(pos=(0,.2,0),**NL,head=(.0,.04,.30),gaze=(.62,.05),lid=1,brow=(.9,.9),mouth=(.22,.4,-.4),shrug=.05); S.lights((0,.2,0))
        aim(cam,(-.28,-2.9,1.45),(.12,.2,1.72),44,.05,focus=(0,-.1,1.65),f=4)
    if n=='02':
        G.set(0,0,0); H.pose(pos=(-.35,1.9,0),yaw=.15,**SC,head=(.05,0,.1),lid=.66,gaze=(.1,-.1),brow=(0,0),mouth=(.02,.5,.2)); S.lights((-.35,1.9,0),1.5,1,2.5)
        aim(cam,(.25,-3.6,1.15),(-.02,2.8,1.70),44,0,focus=(-.3,1.8,1.5),f=5.6)
    if n=='03':
        S.mood('warm'); G.set(.8,1,1); march(1.3,6.0,1.0); H.pose(pos=(-.42,.9,0),yaw=pi-.25,**SC,head=(.02,0,0)); S.lights((0,.9,0),.35,.4,.3)
        aim(cam,(.55,-2.7,1.15),(.12,3.0,1.72),42,-.04,focus=(0,1,1.5),f=5.6)
    if n=='04':
        S.mood('warm'); G.set(1,1,1); march(1.3,2.0,1.0); S.lights((0,1.6,0),1.3,1,1)
        aim(cam,(.25,-2.3,.75),(.0,2.6,1.75),36,.05,focus=(0,2.1,1.5),f=5.6)
    if n=='05':
        S.mood('warm'); G.set(1,1,1); march(2.1,.8,.9,(0,1,2,3)); S.lights((0,.6,.0),1.0,1,1.5)
        aim(cam,(1.05,-.65,.24),(-.14,.95,.20),50,.03,focus=(-.3,.85,.15),f=4)
    if n=='06':
        S.mood('warm'); G.set(1,1,.8); march(1.7,2.1,1.0,(0,1,2,3)); D.pose(pos=(0,.6,.06),yaw=0,lantern=False,head=(.10,0,0),hr=(-.26,-.10,.62),hl=(.26,-.10,.62),curl=(.35,.35),lid=.9,feet=((-.12,0,0,0),(.12,0,0,0)),sehra=0)
        H.pose(pos=(-.62,-.95,0),yaw=pi-.45,**NL,head=(-.06,0,0)); S.lights((0,.5,0),1,1,1)
        aim(cam,(.30,-2.9,1.55),(-.06,.4,1.58),46,-.03,focus=(0,.3,1.6),f=2.8)
    if n=='07':
        S.mood('dead'); G.set(1,.5,.4); march(1.7,2.4,1.0,(0,3)); D.pose(pos=(0,.6,.06),yaw=0,lantern=False,head=(.06,.10,0),hr=(-.42,-.46,1.40),hl=(.42,-.46,1.40),curl=(.7,.7),lid=1,lidl=1,pupil=.30,brow=(.2,-.3),mouth=(.20,1.05,1.3),shrug=.05,sehra=1,feet=((-.12,0,0,0),(.12,0,0,0)))
        S.lights((0,.6,0),.9,1.2,1.2); aim(cam,(-.08,-1.75,1.42),(0,.6,1.66),52,.07,focus=(0,.2,1.65),f=2.8)
    if n=='08':
        G.set(0,0,0); S.front(False); H.pose(pos=(.1,.6,0),yaw=.25,lean=(.05,.14),hip=.04,head=(-.1,.22,.1),hr=(-.45,-.18,1.62),hl=(.50,-.10,1.66),curl=(.2,.2),spread=(.3,.3),lantern=False,lid=0,brow=(.3,.2),mouth=(.35,.9,1.3),feet=((-.2,.02,0,0),(.12,-.22,.20,-.3)))
        S.lights((0,.6,0),1.6,1,1); aim(cam,(2.1,-3.6,3.6),(0,1.2,.95),38,0)
    if n=='09':
        S.mood('dawn'); G.set(.2,0,0); S.hands(S.mehndi); H.pose(pos=FAR); S.lights((0,-.2,0),.5,.3,1.5)
        cardF.location=(-.05,-.03,1.56); cardF.rotation_euler=(-.10,.06,.05)
        def hold(i,wr,rot,c,sp=0):
            h=H.hand[i]; h.e.location=wr; h.e.rotation_mode='XYZ'; h.e.rotation_euler=rot; h.curl(c,sp); w=V(wr); e=w+V((.10*(1 if i else -1),-.10,-.42)); H.arm[i].set([e+V((.05*(1 if i else -1),-.1,-.3)),e+V((.02,0,-.15)),e,e.lerp(w,.55),w],[1,1,1,1,.98]); align(H.cuff[i],e,w)
        hold(0,(-.13,.045,1.13),(.05,pi,0),.12); hold(1,(.255,-.06,1.12),(.10,pi,-.12),.10,.35)
        aim(cam,(.03,-1.62,1.50),(.035,0,1.47),50,.02,focus=(0,0,1.5),f=2.2)
    if n=='10':
        S.mood('dead'); G.set(1,1,.35); H.pose(pos=(-.12,.0,0),**NL,head=(.03,.05,-.06),gaze=(.85,-.25),lid=1,brow=(1.1,1),mouth=(.70,.6,-.4),shrug=.07,pupil=.55,flick=.6)
        C.pose(pos=(.40,.72,.30),head=(.36,.20,-.16),hr=(-.30,-.72,1.05),hl=(.22,-.80,1.70),reach=.8,elbow=(.7,1.2),fdir=(-.1,-.9,-.75)); S.lights((0,0,0),.8,1.1,1)
        aim(cam,(-.24,-3.3,1.18),(.12,0,1.76),46,.06,focus=(0,-.3,1.6),f=2.8)
_shot=shot
def shot(n):
    if n=='11':
        S.clear(); S.mood('dead'); G.set(1,0,0); H.pose(pos=(0,.6,0),**NL,head=(.04,.03,.15),gaze=(-.5,.1),lid=1,brow=(.9,1),mouth=(.16,.35,-.5),shrug=.06,flick=.5); S.lights((0,.6,0),.7,1,.8)
        aim(cam,(.15,-4.4,2.1),(.05,1.4,1.45),42,-.04,focus=(0,.4,1.5),f=4)
    elif n=='12':
        S.clear(); S.mood('warm'); G.set(1,1,1); march(2.6,2.7,1.0); D.pose(pos=(-.40,1.0,.05),yaw=.06,lantern=False,head=(.08,.02,0),hr=(-.26,-.10,.62),hl=(.30,-.16,.72),curl=(.35,.35),lid=.8,sehra=.75,pupil=.4,brow=(.3,.9),mouth=(.02,.4,-1),feet=((-.12,0,0,0),(.12,0,0,0)))
        C.pose(pos=(.50,1.15,.05),yaw=-.08,head=(.14,-.05,0),hr=(-.42,-.28,.86),hl=(.40,-.35,.95),reach=.3,elbow=(.35,.6),fdir=(0,-.3,-1)); S.lights((0,1.0,0),1.2,1,1.2)
        aim(cam,(.05,-3.2,1.0),(.03,1.2,1.62),42,.0,focus=(0,.8,1.6),f=4)
    else: _shot(n)
for n in which:
    shot(n); s.render.filepath=f'{HERE}/stills/p{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); n=='08' and S.cctv(s.render.filepath,s.render.filepath,'25-12-2026 02:07:33'); print('SHOT',n,round(time.time()-t,1),flush=True)
