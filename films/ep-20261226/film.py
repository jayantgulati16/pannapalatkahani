import wave
from stage import *
import stage as S
from lines import T as LINES,END,FPS,CUTS
import numpy as np
def env():
    e=np.zeros(int(END*100)+200)
    for i,t0,cut,sp,_ in LINES:
        if sp not in('रमेश',): continue
        w=wave.open(f'{HERE}/voice/{i}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; k=w.getframerate()//100
        for q in range(len(a)//k): e[int(t0*100)+q]=min(1,np.sqrt((a[q*k:q*k+k]**2).mean())*6)
    return np.convolve(e,np.ones(6)/6,'same')
ENV=env()
def talk(t): return float(ENV[int(t*100)+4])
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lp(a,b,k): return a+(b-a)*k
def blk(t,*ts): return min([1]+[min(1,abs(t-x)/.13) for x in ts])
def flk(t): return 1+.10*math.sin(t*23)+.07*math.sin(t*37+1)
def tr(t,a=.012): return a*math.sin(t*61)
def walk(t,w=1,sp=.95):
    ph=t*2*pi*sp
    def foot(o,sx):
        p=(ph+o)%(2*pi)
        if p<pi: y=lp(-.20,.20,p/pi);z=r=0
        else: q=(p-pi)/pi; y=lp(.20,-.20,ss(0,1,q)); z=.13*math.sin(pi*q); r=.45*math.sin(2*pi*q)
        return (sx*.13,y*w,z*w,r*w)
    b=abs(math.sin(ph))*.035*w; sw=math.sin(ph)*w
    return dict(hip=b-.01,lean=(.05*w,.045*sw),feet=(foot(0,-1),foot(pi,1)),hr=(-.36,-.34+.07*sw,1.02+b),hl=(.45,-.27-.06*sw,.98+b),lathi='grip',handL=(.12*sw,pi/2+.13,0),swing=(.20*math.sin(ph-.7)*w,.12*sw),tail=(.12*math.sin(ph*2)*w,.08*sw)),sw
def march(t,y0,only=range(6),sp=1.0,x=1.0):
    P=[(-.72,0),(.70,.25),(-.62,1.35),(.75,1.55),(.02,2.5),(-.75,2.9)]
    for i in only: S.B[i].pose((P[i][0]*x,y0+P[i][1]*sp,0),0,t)
def ghostpose(t,**k): return {**dict(lantern=False,hr=(-.26,-.10,.62),hl=(.26,-.10,.62),curl=(.35,.35),feet=((-.12,0,0,0),(.12,0,0,0))),**k}
cur=[None,None]
def frame(t):
    G,H,D,C,cam,B=S.G,S.H,S.D,S.C,S.cam,S.B
    n=max(i for i,c in enumerate(CUTS) if t>=c-1e-6); u=t-CUTS[n]; L=(CUTS+[END])[n+1]-CUTS[n]; k=u/L
    if cur[0]!=n: S.clear(); cur[0]=n; cur[1]=None
    def mood(m):
        if cur[1]!=m: S.mood(m); cur[1]=m
    f=flk(t); q=tr(t); tk=talk(t)
    for i,o in enumerate(S.fog): o.location.x=t*(.10+.05*i)
    if n==0:
        mood('night'); on=1 if (int(t*FPS)%29 not in (11,12,14)) else .5; G.set(.04*abs(math.sin(t*9))*ss(1,2,t),on,.7); look=ss(3.9,4.3,t)
        H.pose(pos=(0,.2,0),**{**NL,'hr':(-.36,-.42,1.12+q)},head=(.02,.04,lp(.34,-.03,look)+q),gaze=(lp(.66+.12*math.sin(t*5),-.05,look),.05*(1-look)),lid=blk(t,2.6,4.0),lidl=1,brow=(.9,.9),mouth=(.22+.06*math.sin(t*9),.4,-.4),shrug=.05,swing=(q*3,.06),flick=f,pupil=lp(1,.7,look)); S.lights((0,.2,0))
        aim(cam,(-.28,-3.1+.55*ss(0,6.4,t),1.45),(.12,.2,1.72),44,.05*math.cos(t*.4),focus=(0,-.1,1.65),f=4)
    elif n==1:
        mood('night'); G.set(0,0,0); w,sw=walk(t); y=2.9-.52*u; H.pose(pos=(-.30,y,0),**w,head=(.03,-.05*sw,.08*sw),gaze=(.25*math.sin(t*1.5),0),lid=.70*blk(t,8.1),brow=(0,0),mouth=(.02,.5,.4),flick=f); S.lights((-.3,y,0),1.5,1,2.2)
        aim(cam,(.35-.1*k,-2.9,1.10),(-.02,2.8,1.62),40,.015,focus=(-.3,y,1.5),f=5.6)
    elif n==2:
        mood('night'); G.set(0,0,0); S.lights((.0,2.8,0),1.6,.6,1.4); nx=S.leaf_notice(); aim(cam,(nx.x+.10-.12*k,nx.y-1.15+.18*k,nx.z-.02),nx,50,-.05+.03*k,focus=nx,f=2.8)
        S.lamp(( nx.x-.55+.25*k,nx.y-.55,nx.z-.05),f)
    elif n==3:
        mood('night'); G.set(0,0,0); ya=ss(.5,.9,u)-ss(1.7,2.1,u); H.pose(pos=(.05,1.6,0),**{**SC,'hr':(-.36,-.36,1.02)},head=(-.02-.14*ya,.05,-.06+.1*math.sin(u)),lid=lp(.62,.05,ya)*blk(t,14.0),lidl=.6,brow=(.0+.6*ya,.2),mouth=(.03+.62*ya,.55-.1*ya,.1),flick=f); S.lights((.05,1.6,0),1.7,1,2)
        aim(cam,(.40,-1.55+.15*k,1.42),(.06,1.6,1.50),46,.02,focus=(0,1.4,1.6),f=2.8)
    elif n==4:
        mood('night'); G.set(0,0,0); a=ss(.05,.35,u); H.pose(pos=(0,1.4,0),**{**NL,'hl':(lp(.20,.46,a),lp(-.36,-.12,a),lp(1.04,1.60,a))},handL=None,curl=(1,lp(1,.35,a)),head=(.02,.10*a,lp(-.05,.24,a)),gaze=(lp(0,.6,a)+.15*math.sin(t*6),.1),lid=lp(.8,1,a)*blk(t,15.9),brow=(.6,.4),mouth=(.05+.6*tk,.5,-.1),flick=f); S.lights((0,1.4,0),1.5,1,2)
        aim(cam,(-.15,-1.30+.25*k,1.50),(.08,1.4,1.62),52,-.04,focus=(0,1.1,1.65),f=2.4)
    elif n==5:
        mood('warm'); on=ss(.5,3.0,u); op=ss(3.0,4.7,u); G.set(op+.03*math.sin(t*30)*ss(2.7,3,u)*(1-op),on,op)
        if u>2.9: march(t,8.6-1.0*(u-2.9))
        H.pose(pos=(-.42,.9-.15*ss(4.2,4.7,u),0),yaw=pi-.25,**{**SC,'hr':(-.36,-.36,1.02+q*ss(3,4,u))},head=(.02,0,.12*math.sin(t*1.7)),shrug=.05*ss(3,4,u),flick=f,swing=(0,.05*math.sin(t*3))); S.lights((0,.9,0),.35,.4,.3)
        aim(cam,(.55,-2.9+.5*k,1.15),(.12,3.0,1.72),42,-.04+.05*k,focus=(0,3.4,1.5),f=5.6)
    elif n==6:
        mood('warm'); G.set(1,1,1); y=4.7-.55*u; march(t,y); S.lights((0,y-.6,0),1.2,1,1); aim(cam,(.25,-1.2,.72),(.0,y+.4,1.72),36,.06*math.sin(t*1.3),focus=(0,y,1.5),f=5.6)
    elif n==7:
        mood('warm'); G.set(1,1,1); y=2.6-.38*u; march(t,y,(0,1,2,3,4)); b=B[0]; tn=ss(1.55,1.85,u); b.h.rotation_euler=(.10*tn,.30*tn,lp(-.5,.42,tn)); S.lights((-.5,y,0),1.3,1,1.2)
        aim(cam,(.12,y-1.75+.25*k,1.52),(-.58,y,1.68),50,.05,focus=(-.7,y,1.65),f=2.4)
    elif n==8:
        mood('warm'); G.set(1,1,.8); d=ss(.35,.7,u); H.pose(pos=(0,-.6,0),**{**NL,'hr':(-.36,-.42,1.12+q)},head=(lp(0,.24,d),.03,-.04+q),gaze=(0,lp(.2,-.75,d)),lid=1,lidl=1,brow=(.8,1),mouth=(.16+.2*ss(1.0,1.3,u),.4,-.4),shrug=.05,flick=f); S.lights((0,-.6,0)); march(t,1.2,(0,1,2,3))
        aim(cam,(.10,-3.3,1.30),(.04,-.6,1.62),52,-.03,focus=(0,-.9,1.65),f=2.4)
    elif n==9:
        mood('warm'); G.set(1,1,1); y=.98-.10*u; march(t,y,(0,1,2,3),.9); S.lights((0,.6,.0),1.2,1,1.7); aim(cam,(1.05,-.65,.24+.02*k),(-.14+.25*k,.95,.20),50,.03,focus=(-.3,.85,.15),f=4)
    elif n==10:
        mood('warm'); G.set(1,1,.8); y=1.9-1.3*ss(0,1.0,u); march(1.7+.3*math.sin(t*.5),2.4,(0,1,2,3)); ti=ss(2.7,3.5,u); D.pose(pos=(0,y,.07+.02*math.sin(t*2)),**ghostpose(t),head=(.10,.30*ti,.05*ti),sehra=0,ssw=.6*math.sin(t*2.2)+(1-ss(.8,2,u))*math.sin(t*9)*.6)
        H.pose(pos=(-.62,-.95,0),yaw=pi-.45,**{**NL,'hr':(-.36,-.42,1.12+q)},head=(-.06,0,q),flick=f,swing=(q*3,0)); S.lights((0,.5,0)); aim(cam,(.30,-3.0+.35*k,1.55),(-.06,.4,1.58),46,-.03,focus=(0,.3,1.6),f=2.8)
    elif n==11:
        mood('warm'); G.set(1,1,.8); march(1.7,1.4,(0,1,2,3)); H.pose(pos=(0,-.4,0),**{**NL,'hr':(-.36,-.42,1.12+q),'hl':(.17,-.36,1.04+q)},head=(.02+.05*tk,.03,.03+1.5*q),gaze=(.08,.22),lid=blk(t,41.2,42.9),lidl=1,brow=(.95,1),mouth=(.10+.62*tk,.45,-.45),shrug=.07,flick=f,pupil=.75,swing=(q*4,q*4)); S.lights((0,-.4,0),1.1,1,1.2)
        aim(cam,(-.10,-2.75+.2*k,1.40),(.03,-.4,1.62),56,.05,focus=(0,-.7,1.65),f=2.2)
    elif n==12:
        op=ss(2.3,3.7,u); lastf=u>5.75; mood('dead' if u>2.9 else 'warm'); G.set(1,(0 if lastf else 1) if u<2.9 else (.5 if int(t*FPS)%5 else .2),.4); march(1.7,2.4,(0,3)); up=ss(1.0,2.2,u); gr=ss(3.9,4.8,u)
        D.pose(pos=(0,.6,.06),**ghostpose(t,hr=(lp(-.26,lp(-.16,-.42,op),up),lp(-.10,-.50,up),lp(.62,1.42,up)),hl=(lp(.26,lp(.16,.42,op),up),lp(-.10,-.50,up),lp(.62,1.42,up)),curl=(.7,.7)),head=(lp(.16,.04,op),.02+.24*gr,0),lid=1,lidl=1,pupil=.30,brow=(.2,-.3),mouth=(.02+.24*gr,.8+.35*gr,.6+.9*gr),shrug=.05,sehra=op,ssw=.4*math.sin(t*2)*(1-op)); S.lights((0,.6,0),.9,1.2,1.2)
        aim(cam,(-.08,-1.95+.42*ss(2.5,6.4,u),1.42),(0,.6,1.64),50,.02+.06*gr+q*.6*gr,focus=(0,.2,1.65),f=2.8)
    elif n==13:
        mood('dead'); G.set(1,0,0); g=math.sin(u*2.2); H.pose(pos=(0,.6,0),**{**NL,'hr':(-.36,-.42,1.12+q*.6)},head=(.04,.03,.32*g),gaze=(.7*math.sin(u*2.2+.5),.1),lid=blk(t,50.35,50.6,53.2),brow=(.9,1),mouth=(.16+.05*math.sin(t*7),.35,-.5),shrug=.06,flick=.35+.25*abs(math.sin(t*13)*math.sin(t*5))); S.lights((0,.6,0),.7,1,.8)
        aim(cam,(.15,-3.0-1.5*ss(0,4,u),1.6+.5*ss(0,4,u)),(.05,1.4,1.45),42,-.04,focus=(0,.4,1.5),f=4)
    elif n==14:
        mood('night'); G.set(0,0,0); S.front(False); b=math.sin(t*2*pi*1.05); b2=abs(math.sin(t*2*pi*1.05)); gl=60.35<=t<60.85
        H.pose(pos=(.1+.12*b,.6,0),yaw=.25+.5*math.sin(t*1.6),lean=(.03,.16*b),hip=.05*b2,head=(-.1,.22*b,.1),hr=(-.45,-.18,1.52+.16*b),hl=(.50,-.10,1.52-.16*b),curl=(.2,.2),spread=(.3,.3),lantern=False,lid=0 if not gl else 1,brow=(.3,.2),mouth=(.35,.9,1.3),feet=((-.2,.02,max(0,.18*b),-.3*max(0,b)),(.14,-.05,max(0,-.18*b),-.3*max(0,-b))))
        if gl:
            for i,b_ in enumerate(B): a=(-.05,.35,.75,2.3,2.8,3.2)[i]; b_.pose((.1+1.25*math.cos(a),1.0+1.05*math.sin(a),0),math.atan2(-(-math.cos(a)),-math.sin(a))+pi*0,t)
            C.pose(pos=(-.25,1.35,.35),yaw=.35,head=(.3,.1,0),hr=(-.6,-.7,1.5),hl=(.6,-.7,1.5))
        else:
            for b_ in B: b_.root.location=(0,-90,-40); 
            for i,b_ in enumerate(B): b_.pose((i*3,-90,-40))
            C.pose(pos=FAR)
        S.lights((0,.6,0),1.6,1,1); aim(cam,(2.1,-3.6,3.6),(0,1.2,.95),38,0)
    elif n==15:
        mood('dawn'); G.set(.2,0,0); S.hands(S.mehndi); H.pose(pos=FAR); S.lights((0,-.2,0),.5,.3,1.5); r=ss(0,.7,u); cd=ss(2.6,3.4,u); sh=.004*math.sin(t*47)
        S.cardF.location=(-.05+sh,-.03,1.56-1.25*(1-cd)); S.cardF.rotation_euler=(-.10,.06+sh*3,.05)
        def hold(i,wr,rot,c,sp=0):
            h=H.hand[i]; h.e.location=wr; h.e.rotation_mode='XYZ'; h.e.rotation_euler=rot; h.curl(c,sp); w=V(wr); sx=1 if i else -1; e=w+V((.10*sx,-.10,-.42)); H.arm[i].set([e+V((.05*sx,-.1,-.3)),e+V((.02,0,-.15)),e,e.lerp(w,.55),w],[1,1,1,1,.98]); align(H.cuff[i],e,w)
        dn=ss(2.0,2.6,u)-cd   # left palm drops to fetch the card
        hold(0,(lp(-.27,-.13,ss(2.2,2.6,u)),.045,lp(.70,1.13,r)-.75*dn+.30*(1-ss(2.0,2.6,u))*r+sh),(.05,pi+.10*(1-cd),0),lp(.08,.12,cd),.35*(1-cd)); hold(1,(.255,-.06,lp(.70,1.13,r)+.28*(1-cd)*r+sh),(.10,pi,-.12+.5*math.sin(u*1.2)*(1-cd)),.10+.05*math.sin(t*3),.35)
        aim(cam,(.03,-1.62+.28*ss(3.4,8.4,u),1.50),(.0,0,1.47+.06*cd),50,.02,focus=(0,0,1.5),f=2.2)
    elif n==16:
        dk=u>.85 or int(t*FPS)%3==1; mood('dead' if dk else 'dawn'); G.set(1,1 if u>1.0 else 0,.35 if dk else 0); land=ss(1.0,1.2,u); see=ss(1.9,2.2,u); ld=ss(2.6,5.2,u)
        H.pose(pos=(-.12,0,0),**{**NL,'hr':(-.36,-.42,1.12+q),'hl':(.17,-.36,1.04+q)},hip=-.012*math.exp(-((u-1.25)/.06)**2),head=(.03,.05,-.06+.22*see+q),gaze=(lp(0,.9,land),lp(0,-.4,land)*(1-see)+.15*see),lid=blk(t,70.95),lidl=1,brow=(1.0,1),mouth=(.18+.22*land+.08*math.sin(t*31)*see,.5,-.4),shrug=.05,pupil=lp(1,.55,land),flick=f*.7)
        C.pose(pos=(.42+1.4*(1-land),.76,.24+.10*ld),head=(lp(.16,.42,ld),lp(-.05,.30,ld),-.16),hr=(-.32,-.76,1.06-.08*ld),hl=(lp(.62,.24,ld),-.62,lp(1.45,1.72,ld)),reach=.75+.2*math.sin(t*3),elbow=(.7,1.2),fdir=(-.1,-.9,-.75),t=t*2,eye=ss(1.5,1.9,u)*(1+.25*math.sin(t*31))); S.lights((0,0,0),.8,1.1,1)
        aim(cam,(-.24,-3.5+.5*k,1.18),(.12,0,1.72),46,.02+.06*k,focus=(0,-.3,1.6),f=2.8)
    elif n==17:
        mood('dead'); G.set(1,1,.6); S.front(False); r=(u/L)**1.6; C.pose(pos=(0,.9-2.35*r,.25-.12*r),head=(.34-.2*r,.5*math.sin(t*37)*.12,q*6),hr=(-.55+.2*r,-.75-.25*r,1.75),hl=(.55-.2*r,-.80-.25*r,1.85),reach=1.2,elbow=(1.1,1.1),fdir=(0,-1,-.2),t=t*8,eye=1.6); S.lights((0,.6-2.0*r,0),1.0,1.4,1.0)
        aim(cam,(.03,-2.75,1.95),(0,0,2.18),40,.10*math.sin(t*40)*(1-.5*r),focus=(0,.6-2.35*r,2.2),f=5.6)
    else:
        mood('warm'); G.set(1,1,1); march(t,2.7); sn=ss(5.1,5.35,u); bob=.02*math.sin(t*2*pi*.95)
        D.pose(pos=(-.40,1.0,.05+bob),yaw=.06,**ghostpose(t,hl=(.30,-.16,.72)),head=(lp(.22,.02,sn),.02+.12*sn,lp(.30,0,sn)),lid=1 if sn>.1 else .55,sehra=.80,pupil=.35,brow=(.3,.6),mouth=(.02+.16*sn,.5+.5*sn,-.9+2.1*sn),ssw=.3*math.sin(t*2))
        C.pose(pos=(.50,1.15,.05-bob),yaw=-.08,head=(lp(.30,.12,sn),-.05-.1*sn,lp(-.35,0,sn)),hr=(-.42,-.28,.86),hl=(.40,-.35,.95),reach=.3,elbow=(.35,.6),fdir=(0,-.3,-1),t=t,eye=.7+.6*sn); S.lights((0,1.0,0),1.2,1,1.2)
        aim(cam,(.05,-3.7+.9*ss(0,11,u),1.02),(.03,1.2,1.62),42,0,focus=(0,.8,1.6),f=4)
    return n
if __name__=='__main__':
    a=sys.argv; W=int(a[1]); spp=int(a[2]); out=a[3]; os.makedirs(out,exist_ok=True); N=int(END*FPS)
    fr=[int(float(x)*FPS+1e-6) for x in a[4].split(',')] if len(a)>4 and a[4]!='all' else range(N)
    S.build(W,spp); s=S.s; t00=time.time()
    for i in fr:
        p=f'{out}/{i:04d}.png'
        if os.path.exists(p): continue
        t0=time.time(); n=frame(i/FPS); s.cycles.seed=i; s.render.filepath=f'{out}/_t.png'; bpy.ops.render.render(write_still=True); grade(s.render.filepath,s.render.filepath)
        if n==14: x=i/FPS-CUTS[14]; S.cctv(s.render.filepath,s.render.filepath,'25-12-2026 02:07:%02d'%(27+int(x)))
        os.replace(s.render.filepath,p); print('FR',i,n,round(time.time()-t0,1),flush=True)
        if time.time()-t00>5400: print('RESTART',flush=True); os._exit(3)
