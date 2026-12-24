import sys,time,os; sys.path.insert(0,'/home/claude/b3d')
from kohra import *
W=540; spp=int(sys.argv[1]); only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
FPS=12; T1,T2,END=2.5,4.5,6.5
s=reset(); s.render.resolution_x=W; s.render.resolution_y=960; s.cycles.samples=spp
fog=world(); H=Hero(); C=Churel(); cam=camera(); key=light('key',(-1.6,-3.2,2.6),(0,0,1.4),(.62,.80,1),55,1.6); rim=light('rim',(1.8,2.4,3.0),(0,0,1.5),(.45,.80,1),150,1.0); fill=light('fill',(.9,-2.4,1.0),(0,0,1.6),(1,.62,.36),10,.8)
S0={o:o.location.copy() for o in (key,rim,fill)}
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lp(a,b,k): return a+(b-a)*k
def blink(t,ts): 
    return min([1]+[min(1,abs(t-x)/.13) for x in ts])
FAR=(0,60,-20); os.makedirs('/home/claude/b3d/fr',exist_ok=True)
def frame(t):
    fl=1+.10*math.sin(t*23)+.07*math.sin(t*37+1)
    for i,f in enumerate(fog): f.location.x=t*(.12+.05*i)
    oy=0
    if t<T1: # walk to camera, slow, stop
        w=1-ss(1.75,2.05,t); d=.62*min(t,1.9)-(0 if t<1.75 else .0); y0=1.5-d; oy=y0; ph=t*2*pi*.95
        def foot(o,sx):
            p=(ph+o)%(2*pi)
            if p<pi: y=lp(-.20,.20,p/pi); z=0;r=0
            else: q=(p-pi)/pi; y=lp(.20,-.20,ss(0,1,q)); z=.13*math.sin(pi*q); r=.45*math.sin(2*pi*q)
            return (sx*.13,y*w,z*w,r*w)
        b=abs(math.sin(ph))*.035*w; sw=math.sin(ph)
        g=ss(1.95,2.1,t)-2*ss(2.25,2.36,t)
        H.pose(pos=(.03*sw*w,y0,0),hip=b-.01,lean=(.05*w-.04*(1-w),.045*sw*w),head=(.02+.03*math.sin(2*ph)*w,-.05*sw*w,.06*sw*w+.12*g),gaze=(.85*g,0),lid=lp(.80,1,1-w)*blink(t,(.9,)),brow=(lp(.1,.7,1-w),lp(0,.8,1-w)),mouth=(lp(.03,.14,1-w),lp(.7,.35,1-w),lp(.9,-.3,1-w)),
            feet=(foot(0,-1),foot(pi,1)),hr=(-.36,-.34+.07*sw*w,1.02+b),hl=(.45,-.27-.06*sw*w,.98+b),lathi='grip',handL=(.12*sw*w,pi/2+.13,0),swing=(.20*math.sin(ph-.7)*w+.25*math.sin((t-1.9)*8)*math.exp(-max(0,t-1.9)*3)*(1-w),.12*sw*w),flick=fl,tail=(.12*math.sin(ph*2)*w,.08*sw*w))
        C.pose(pos=FAR); aim(cam,(.30,y0-4.5+.35*ss(0,2.5,t),1.20),(.02,y0,1.10),56,.02*math.sin(t),focus=(0,y0-.2,1.5),f=2.4)
    elif t<T2:
        u=t-T1; land=ss(.55,.72,u); sc=ss(.95,1.12,u); tr=.012*math.sin(t*61)*(land*.6+sc)
        hz=-.012*math.exp(-((u-.76)/.06)**2)
        H.pose(hip=hz,head=(.03+.05*sc,.05,-.10+.0*sc+tr),gaze=(lp(-.7,.85,ss(.18,.30,u))*1.0 if u<.9 else .95, lp(0,-.45,ss(.86,.96,u))),lid=lp(.9,1.0,land)*blink(t,(T1+.24,)),lidl=1,brow=(lp(.55,1.05,sc),lp(.7,1,sc)),mouth=(lp(.12,.72,sc)+.05*math.sin(t*40)*sc,lp(.35,.62,sc),-.4),
            hr=(-.36,-.42,1.12+tr),hl=(.17,-.36,1.02),swing=(.05+tr*4,.08+tr*4),flick=fl*(1-.35*sc),shrug=.02+.05*sc,pupil=lp(1,.55,sc),tail=(0,tr*2))
        C.pose(pos=(.60+(1-ss(.40,.72,u))*1.5,.80,.42+(1-land)*.30),head=(.3,.1,-.1),hr=(-.27,-.80,.95),hl=(.7,-.4,1.4),reach=lp(1.2,.6,ss(.68,.9,u)),elbow=(.7,1.2),fdir=(-.1,-.9,-.75),t=t,eye=0)
        k=ss(0,2,u); aim(cam,(-.18,-2.75+.35*k,1.42),(.10,0,1.50),58,.05+.03*sc+tr*.4,focus=(0,-.3,1.6),f=2.2)
    else:
        u=t-T2; ig=ss(.35,.5,u)*(1+.25*math.sin(t*31)); tr=.012*math.sin(t*61); turn=ss(.55,1.5,u)
        H.pose(head=(.04-.10*turn,.02,.05+.40*turn+tr),gaze=(lp(.75,.42,turn),.30*turn),lid=1,lidl=1,brow=(1.0,1),mouth=(lp(.25,.5,turn),.4,-.4),hr=(-.36,-.42,1.10+tr),hl=(.17,-.36,1.04),swing=(tr*4,.08+tr*4),flick=fl*lp(.7,.55,turn),shrug=.06,pupil=.55)
        C.pose(pos=(.60,.80,.42+.10*ss(0,2,u)),head=(.10+.26*ss(.2,1.2,u),lp(-.05,.30,ss(.6,1.6,u)),-.16),hr=(-.30,-.78,.93-.10*ss(0,2,u)),hl=(lp(.62,.30,ss(.9,1.8,u)),-.62,lp(1.45,1.72,ss(.2,1.4,u))),reach=.75+.2*math.sin(t*3),elbow=(.7,1.2),fdir=(-.1,-.9,-.75),t=t*2,eye=ig)
        k=ss(0,2,u); aim(cam,(-.30,-3.9+.55*k,1.12),(.24,0,1.78+.05*k),46,.06*k,focus=(0,-.3,1.6),f=2.8)
    for o in (key,rim,fill): o.location=S0[o]+V((0,oy,0))
N=int(END*FPS)
for i in (only or range(N)):
    p=f'/home/claude/b3d/fr/{i:04d}.png'
    if os.path.exists(p) and not only: continue
    t0=time.time(); frame(i/FPS); s.cycles.seed=i; s.render.filepath='/home/claude/b3d/fr/_t.png'; bpy.ops.render.render(write_still=True); grade('/home/claude/b3d/fr/_t.png',p); print('FR',i,round(time.time()-t0,1),flush=True)
