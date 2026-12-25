"""Ep 24 zameen mat chhoona P1. film1.py <shots> <W> <spp> [frame,frame|all]   -> f1/<shot>/%04d.png at 12 poses/s. Shots carry spare tail; the edit trims them to the voices."""
import kit; from rooms import *
import time,wave,os,json
FPS=12; WARM=(1,.60,.28); COOL=(.42,.78,1); O='/home/claude/b3d/f1'
DUR={'01':5.6,'02':5.8,'03':3.25,'03b':2.9,'04':6.6,'05':8.0,'06':3.9,'07':7.2,'08':7.1,'09':6.0,'10':5.2,'11':5.8,'12':6.1}
VO=json.load(open('/home/claude/b3d/vo.json')) if os.path.exists('/home/claude/b3d/vo.json') else {}   # shot -> [[wav, start in shot, speaker]]
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lp(a,b,k): return a+(b-a)*k
def blk(t,*ts): return min([1]+[min(1,abs(t-x)/.13) for x in ts])
def flk(t): return 1+.10*math.sin(t*23)+.07*math.sin(t*37+1)
def tr(t,a=.012): return a*math.sin(t*61)+a*.5*math.sin(t*43+1)
def pose_(P,b,**k): P.pose(**{**b,**k})
def sway(P,p,a): P.root.location=(p[0]-3*math.sin(a),p[1],p[2]+3*(1-math.cos(a))); P.root.rotation_euler=(0,a,0)
ENV={}
def env(n):
    e={}
    for w_,t0,sp in VO.get(n,[]):
        w=wave.open(w_); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; k=w.getframerate()//100; r=np.array([np.sqrt((a[q*k:q*k+k]**2).mean()) for q in range(len(a)//k)]); r=np.convolve(np.minimum(1,r/(np.percentile(r,92)+1e-6)),np.ones(6)/6,'same'); z=e.setdefault(sp,np.zeros(int(DUR[n]*100)+400)); i=int(t0*100); z[i:i+len(r)]+=r[:len(z)-i]
    return e
def build(n):
    global s,cam
    kit.FOGD={'02':.020,'05':.036,'06':.036,'07':.030,'08':.010,'01':.050}.get(n,.045); s=reset(); cam=camera(); E=env(n); talk=lambda sp,u: float(E[sp][int(u*100)+4]) if sp in E else 0
    if n=='01':
        T=Set(deck=(-3.2,3.2,-.05,3.0)); T.moon((-2,-5,6),1.8); ground(T); vines(T,(-3,3),.6,2.6,n=14,top=5,lo=1.2,hi=3); L=T.lantern((.75,.45,1.75),36); clothesline(T,(-2.8,1.6,1.75),(2.8,1.8,1.75)); B=Person('bittu'); [setattr(o,'hide_render',True) for o in B.cat.children]
        light('k',(-1.4,-2.0,.5),(0,-.1,.5),WARM,60,.7); light('u',(.8,-1.4,-2.0),(0,-.2,-.2),COOL,60,.8); light('gr',(1.5,-4,1),(.2,-1.4,-GH),COOL,420,1.5)
        def f(u):
            a=math.sin(u*2.4); b=math.sin(u*2.4+1.9); jerk=ss(3.7,3.9,u); w=1-jerk; pull=jerk*.10
            pose_(B,dict(pos=(0,.02,-.52),scale=.88,hr=(-.36,-.10,.66),hl=(.36,-.10,.66),curl=(.7,.7),brow=(1,1)),lid=blk(u,1.3,3.6),shrug=.04+.04*jerk,lean=(.06-.10*jerk,0,.02*math.sin(u)),mouth=(.20+.18*jerk,.5,-.4),feet=((-.14,-.50+.13*a*w+.05*pull,.02+.05*abs(a)*w+pull,.35),(.14,-.54+.13*b*w,.10+.05*abs(b)*w+pull*.6,.25)),head=(-.10+.05*math.sin(u*1.1)+tr(u)*jerk,.03*math.sin(u*.9),.05+.05*math.sin(u*.7)),gaze=(.1+.25*math.sin(u*1.2)*w,-.25-.3*w+.25*jerk),pupil=lp(1,.65,jerk)); sway(L,(.75,.45,1.75),.05*math.sin(u*1.3)); L.lamp.data.energy=36*flk(u)
            k=u/DUR[n]; aim(cam,(lp(.62,.42,k),lp(-1.95,-1.55,k),lp(2.75,2.35,k)),(-.02,-.42,-.12),29,.06-.05*k,focus=(0,-.2,.4),f=5.6)
    if n=='02':
        T=Set(deck=None,seed=2); T.moon(e=5.5); ground(T); vines(T,(-6,6),4,9,n=40,top=9,lo=.5,hi=5); LP=[(-1.7,6.4,1.7),(1.9,6.6,1.9),(0,9,2.4)]; LL=[T.lantern(p,90) for p in LP]; P=[Person('kaka'),Person('gmaa')]
        light('fr',(0,-4,3),(0,7,0),COOL,1500,4)
        def f(u):
            for i,(l,p) in enumerate(zip(LL,LP)): sway(l,p,.05*math.sin(u*1.2+i)); l.lamp.data.energy=90*flk(u+i)
            for i,(p,x,y,z) in enumerate(((P[0],-4.7,6.1,-.3),(P[1],4.6,6.7,.3))): q=ss(3.4,4.6,u); p.pose(pos=(x,y,z),scale=1.0,yaw=(.3 if i==0 else -.3),lid=1,head=(.25*q,.03*math.sin(u+i),lp(.5,0,q)*(1 if i else -1)))
            k=u/DUR[n]; aim(cam,(.5-1.0*k,-9.4+1.9*k,-2.6+.5*k),(0,7,.10+.15*k),23,0)
    if n in('03','03b'):
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T); pots(T,-1.55,1.05,n=3); L=T.lantern((-.95,.55,2.35),26); c=chappal(T,(.82,1.38,2.12),(pi/2,0,.25)); c.scale=(1.35,)*3; ft=mat('fpt',(.10,.05,.025),.9); [sphere('fp',(a_,b_,.003),(x_,y_,.0065),ft,c,n=16) for x_,y_,a_,b_ in((0,.10,.040,.042),(.008,-.045,.047,.045),(-.045,-.112,.014,.015),(-.018,-.126,.011,.013),(.006,-.130,.010,.012),(.028,-.124,.009,.011),(.047,-.110,.008,.010))]; gd=[mat('gd%d'%i,x_,.8,sheen=.4,bump=('noise',60,.9,.012)) for i,x_ in enumerate(((.80,.28,.02),(.85,.50,.04)))]; [sphere('gn',(.033,.026,.033),(.82+.27*math.sin(a_)*(1 if abs(math.sin(a_))<1 else 1),1.32,2.10-.34*math.cos(a_)*(1.05 if math.cos(a_)>0 else .72)),gd[i%2],n=14,fn=lambda v:v*.036*(1+.35*noise.noise(v*8+V((i,0,0))))) for i,a_ in enumerate([2*pi*j/30 for j in range(30)])]; tube('nl',[(.82,1.30,2.35),(.82,1.5,2.35)],.012,mat('iro',(.05,.05,.05),.4,metal=.8)); M=Person('maa'); B=Person('bittu'); U=Person('munni')
        light('k',(-1.6,-2.8,2.2),(0,0,1.1),WARM,130,.8); light('f',(1.6,-2.8,1.6),(0,0,1.0),(1,.8,.65),40,1.2); w=light('w',(.8,-.2,2.75),(.82,1.4,2.1),WARM,16,.2); light('r',(2.1,.9,2.4),(0,0,1.3),COOL,60,.7)
        def f(u):
            br=.006*math.sin(u*2.2); lk=ss(2.6,3.2,u); M.pose(pos=(0,.35,0),scale=1.08,mouth=(.0,.55,.8),lid=.76*blk(u,1.7,3.9),gaze=(-.25+.5*ss(1.2,1.5,u),-.35),head=(.12,.06*math.sin(u*.8),-.12+.24*ss(1.1,1.7,u)),hip=br,hr=(-.50,-.30,1.02),hl=(.52,-.30,.86),curl=(.15,.15),handR=(1.25,0,.1),handL=(1.25,0,-.1))
            B.pose(pos=(-.56,-.12,0),scale=.80,yaw=.22,hip=br,mouth=(.05,.4,-.4),lid=blk(u,.8,2.6),brow=(.5,.9),gaze=(lp(.35,.62,lk),lp(.45,.25,lk)),head=(-.16-.1*lk,0,.10+.35*lk),curl=(1,.35)); U.pose(pos=(.58,-.16,0),scale=.68,yaw=-.2,hip=br,mouth=(0,.5,1),hl=(.14,-.33,.95+.02*math.sin(u*3)),curl=(.4,1),lid=blk(u,2.1),gaze=(-.3,.4),head=(-.14,.08*math.sin(u*1.5),-.1))
            sway(L,(-.95,.55,2.35),.04*math.sin(u*1.4)); L.lamp.data.energy=26*flk(u); k=u/DUR[n]
            if n=='03': aim(cam,(.05+.1*k,-4.7+.5*k,1.42),(.05,0,1.16),41,0,focus=(0,0,1.3),f=4)
            else: c.rotation_euler=(pi/2,.10*math.sin(u*1.8),.25); aim(cam,(.66+.08*k,-.10+.35*k,2.00),(.82,1.4,2.04),50,.05-.05*k,focus=(.82,1.36,2.1),f=2.8); w.data.energy=16*flk(u)
    if n=='04':
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=False); K=Person('kaka'); base=dict(pos=(0,.25,-.16),scale=1.08,lean=(.10,0,0),feet=((-.22,-.40,.15,0),(.22,-.42,.15,0)),curl=(1.05,1.05))
        loft('stool',[(0,.30,.26,0,.42),(.30,.27,.24,0,.42)],T.bam[1],n=40); rr=random.Random(3); web=[]
        for i in range(22):
            a=pi*(.02+.96*i/21); R=rr.uniform(2.6,3.6); tube('web',[(0,1.05,1.5),(R*.5*math.cos(a),1.2,1.5+R*.5*math.sin(a)-.05),(R*math.cos(a),1.38,1.5+R*math.sin(a))],.013,T.rope,ru=3,res=2)
        for q in range(1,7): R=.28*q+.12; tube('wc',[(R*math.cos(a)*(1+.05*(i%2)),1.12+R*.06,1.5+R*math.sin(a)*(1+.05*(i%2))) for i,a in enumerate([pi*(.02+.96*j/21) for j in range(22)])],.009,T.rope,ru=2,res=2)
        for x,y in((-.95,-.25),(.98,-.1),(-1.25,.5)):
            for q in range(6): tube('coil',[(x+(.26-.012*q)*math.cos(a),y+(.26-.012*q)*math.sin(a),.05+q*.055) for a in [2*pi*j/14 for j in range(14)]],.032,T.rope,cyc=True)
        sphere('lap',None,(0,-.10,.40),bpy.data.materials['lungi'],None,fn=lambda v:V((v.x*.40*(1+.10*max(0,-v.y)),v.y*.44,v.z*.24*(1+.10*math.sin(5*v.x)))),n=60); [tube('lc',[((.27-.014*q)*math.cos(a),-.16+(.22-.012*q)*math.sin(a),.66+q*.05) for a in [2*pi*j/14 for j in range(14)]],.030,T.rope,cyc=True) for q in range(3)]
        rp=Tube('rp',7,.030,T.rope); L=T.lantern((-.95,-.5,1.95),16); light('k',(-1.3,-2.6,1.7),(0,0,1.5),WARM,60,.6); light('w',(1.5,.3,.3),(0,1.4,1.9),WARM,46,.4); light('r',(1.9,.6,2.6),(0,0,1.3),COOL,90,.6)
        def f(u):
            a=u*4.2; tk=talk('kaka',u); up=ss(.7,1.2,u); h1=V((-.17,-.46+.05*math.cos(a),.86+.05*math.sin(a))); h2=V((.17,-.46-.05*math.cos(a),.94-.05*math.sin(a))); end=ss(5.85,6.35,u)
            pose_(K,base,hr=h1,hl=h2,mouth=(.02+.5*tk,.75-.2*tk,1.3),lid=lp(.35,.80,up)*blk(u,2.9)+.2*end,gaze=(0,lp(-.7,.05,up)),head=(lp(.32,.06,up)+.04*tk,.10*math.sin(u*.9)+.18*end,.03*math.sin(u*2)),brow=(.2*up,0)); M_=K.root.matrix_world; rp.set([M_@V((-.62,-.55,.10)),M_@V((-.36,-.60,.55)),M_@(h1+V((0,-.06,-.06))),M_@((h1+h2)/2+V((0,-.09,-.04))),M_@(h2+V((0,-.06,-.06))),M_@V((.40,-.60,.52)),M_@V((.70,-.60,.10))])
            sway(L,(-.95,-.5,1.95),.03*math.sin(u*1.4)); L.lamp.data.energy=16*flk(u); k=u/DUR[n]; aim(cam,(.1,-3.0-1.1*k,1.12),(0,.1,1.36-.10*k),41,.0,focus=(0,-.1,1.4),f=4)
    if n=='05':
        T=Set(deck=(-3.2,3.2,-.05,3.0)); T.moon((-2,-5,6),1.6); vines(T,(-3,3),.6,2.6,n=14,top=5.4,lo=1.8,hi=3.4); L=T.lantern((-1.45,.7,2.3),40); U=Person('munni'); B=Person('bittu'); G=Person('gopi'); W=U.doll; W.parent=None; W.scale=(.9,)*3
        light('k',(-1.4,-2.4,.4),(0,0,.7),WARM,95,.7); light('d',(1.2,-3.0,.2),(.4,-1.5,-.9),(1,.85,.7),22,.4); light('r',(1.8,1.6,2.8),(0,0,.8),COOL,90,.8)
        def f(u):
            tk=talk('gopi',u); mt=talk('munni',u); k=u/DUR[n]; u-=1.6; d=ss(.35,.6,u); fall=max(0,u-.45); g1=ss(2.6,3.0,u)
            U.pose(pos=(.42,.18,0),scale=.72,lean=(.30*d,0,0),hr=(-.18,lp(-.40,-.92,d),lp(.90,.50,d)),hl=(.18,lp(-.40,-.95,d),lp(.90,.46,d)),curl=(.05,.05),spread=(.5,.5),head=(lp(.1,-.02,d),0,.35*g1),gaze=(.4*g1,-.45*(1-g1)),lid=blk(u,2.2),brow=(1,1),mouth=(.15+.65*max(mt,.35*(ss(.4,.6,u)-ss(.7,.9,u))),.55,-.4),shrug=.04)
            B.pose(pos=(-.36,.16,0),scale=.88,lean=(.22*d,0,0),hr=(-.30,-.62,.62),hl=(.28,-.55,.62),head=(.05,0,.12+.25*g1),gaze=(.35+.4*g1,-.45*(1-g1)),lid=blk(u,1.6,4.2),brow=(1,1),mouth=(.30*d,.5,-.4),curl=(1,.2),shrug=.04)
            pu=ss(3.0,3.4,u); G.pose(pos=(1.24-.06*pu,.30-.12*pu,0),scale=.86,yaw=-.3,lean=(.12+.05*math.sin(u*5)*pu*0,0,0),head=(.02-.10*pu,.05*math.sin(u*4)*pu,-.25),gaze=(-.5,-.1),lid=.92*blk(u,3.6),mouth=(.08+.62*tk,.75,.7),brow=(.6*pu,.2),hr=(lp(-.36,-.12,pu),lp(-.30,-.34,pu),lp(.78,1.02,pu)),hl=(.30,-.12,.62),curl=(lp(.4,.9,pu),.4))
            W.location=(.42+.05*math.sin(fall*3),lp(-.12,-1.55,min(1,fall*1.6)),max(-3.9,.62-.5*4.2*fall*fall*(.55))) if fall>0 else (.42,-.28,.62); W.rotation_euler=(.5+2.2*fall,.7*min(1,fall*2),.3+1.8*fall); sway(L,(-1.45,.7,2.3),.05*math.sin(u*1.3)); L.lamp.data.energy=40*flk(u)
            dv=ss(.6,1.3,u)-ss(1.9,2.6,u); aim(cam,(.44,-4.2+.35*k,-1.2+.2*k),(.42,0,.42-.55*dv+.12*k),32+2*k,.04-.04*k,focus=(.3,-.4,.7),f=8)
    if n=='06':
        T=Set(deck=(-3.2,3.2,2.0,4.5),huts=False); ground(T); T.moon((-2,-3,8),1.8); G=Person('gopi'); U=Person('munni'); U.pose(pos=(0,60,-40)); d=U.doll; d.parent=None; d.scale=(.95,)*3
        k_=light('k',(-1.0,-1.5,-GH+3.6),(0,0,-GH+1),WARM,120,.6); light('r',(1.8,1.6,-GH+2.6),(0,0,-GH+1),COOL,120,.7); light('f',(.6,-2.4,-GH+1.2),(0,0,-GH+1),COOL,22,1)
        def f(u):
            tk=talk('gopi',u); h=abs(math.sin(u*7.5))*(ss(.2,.5,u)-ss(2.6,2.9,u)); w=math.sin(u*9)*.05; z=ss(3.0,3.4,u); G.pose(pos=(0,0,-GH+.16*h),scale=.92,mouth=(lp(.15+.65*tk,.05,z),.85-.3*z,lp(1.0,-.2,z)),lid=blk(u,1.5,3.2),brow=(.7,.1),gaze=(lp(0,.7,z),lp(.45,.25,z)),head=(-.55,.08+w,.35*z),hr=(-.30+w,-.20,1.62-.25*z),hl=(.42-w,-.30,.80+.5*h),curl=(.9,.2),spread=(0,.4),lean=(-.08,w,0),feet=((-.12,-.04*h,.05*h,0),(.12,.04*h,.05*h,0))); bpy.context.view_layer.update(); d.location=G.hand[0].e.matrix_world@V((0,-.03,-.05)); d.location.z+=.40; d.rotation_euler=(-.3,.2+6*w,.3)
            k_.data.energy=120*flk(u); k=u/DUR[n]; aim(cam,(.25,-1.75-.12*k,-GH+3.85+.45*k),(.02,.02,-GH+1.02),34,-.06+.05*k,focus=(0,-.1,-GH+1.4),f=5.6)
    if n=='07':
        T=Set(deck=(-3.4,3.4,.4,3.2)); T.moon((2,6,7),2.4); X=[('v2',-2.0,1.03),('kaka',-1.18,1.07),('maa',-.28,1.08),('gmaa',.62,1.05),('v1',1.55,1.14)]; P=[(Person(k),x,sc) for k,x,sc in X]; G=Person('gopi'); U=light('u',(0,-1.6,-1.2),(0,.7,1.0),(1,.50,.20),150,1.2); light('r',(2.4,2.8,3.4),(0,.6,1.2),COOL,260,1.2); light('g',(-1.4,-3.4,.6),(0,-2.0,-1.3),COOL,40,.6)
        def f(u):
            sm=ss(3.6,5.6,u); ti=ss(6.0,6.25,u)
            for i,(p,x,sc) in enumerate(P): p.pose(pos=(x,.62+.05*abs(x),0),scale=sc,yaw=-x*.12,mouth=(0,lp(.45,.95,sm),lp(.1,1.7,sm)),lid=1,pupil=lp(.9,.45,sm),gaze=(-x*.12,-.55),head=(.42,.05+.34*ti,0),hr=(-.27,-.10,.62),hl=(.27,-.10,.62))
            l=math.sin(u*1.6); st=ss(5.0,5.5,u); G.pose(pos=(-.05,-2.0-.12*st,-2.55),yaw=pi+.12,scale=.88,head=(-.34,0,.30*l*(1-st)),hr=(-.30,-.1,.62+.12*st),hl=(.30,-.1,.62+.12*st),shrug=.06*st); U.data.energy=150*(.85+.15*flk(u)); k=u/DUR[n]; aim(cam,(.16,lp(-5.9,-4.7,ss(0,1,k)),-1.75+.35*k),(-.10,.6,lp(.28,.62,k)),35,.0,focus=(0,.5,1.3),f=8)
    if n=='08':
        T=Set(deck=(-3,3,-2.5,1.6),huts=True); interior(T,win=(-.95,.35,1.05,2.05),props=False); e,q=cot(T,(-.35,.35,.62),top=3.0,yaw=pi/2-.12); mesh('qq',[(-.44+.088*i,-.55+.09*j,.07+.035*math.sin(i*1.7)*math.sin(j*1.3)+.03*math.sin(i*.9+j)) for j in range(14) for i in range(11)],[(j*11+i,j*11+i+1,j*11+i+12,j*11+i+11) for j in range(13) for i in range(10)],q,e,solid=.02,uvs=[(i/10,j/13) for j in range(14) for i in range(11)],sub=1); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.70,.10),e)
        G=Person('gopi'); G.pose(pos=(0,60,-40)); [(setattr(o,'parent',e)) for o in G.cap]; [setattr(o,'location',V((.02,.30,-.07))+(V((0,-.300,.235)) if o.name.startswith('cv') else V((0,.01,.02)))) for o in G.cap]; M=Person('gmaa'); pots(T,1.6,1.15,n=2,seed=5); dawn(T)
        d=bpy.data.lights.new('sun','SUN'); d.color=(1,.80,.55); d.energy=5; d.angle=.03; o=link(bpy.data.objects.new('sun',d)); o.rotation_euler=V((-1.1,2.6,1.7)).to_track_quat('Z','Y').to_euler(); light('k',(-1.4,-3,2.2),(.4,0,1.1),(1,.86,.70),120,1.4)
        def f(u):
            tk=talk('gmaa',u); tn=ss(2.5,3.0,u); e.rotation_euler=(.03*math.sin(u*1.9),0,pi/2-.12); M.pose(pos=(.92,.30,0),scale=1.08,yaw=-.18,mouth=(.45*tk,lp(.35,.80,tn)-.2*tk,lp(.2,1.45,tn)),lid=.95*blk(u,1.6),pupil=.7,head=(lp(.18,.03,tn),lp(0,.18,ss(5.4,6.2,u))+.04,lp(-.55,.05,tn)),gaze=(lp(-.6,0,tn),lp(-.4,0,tn)),hip=.005*math.sin(u*2),hr=(-.09,-.29,.84),hl=(.10,-.30,.82)); k=u/DUR[n]; a=ss(1.4,3.0,u); aim(cam,(lp(-.35,.22,a),lp(-3.3,-4.2,a)+.5*max(0,k-.4),lp(1.45,1.68,a)),(lp(-.42,.32,a),.2,lp(.95,1.18,a)),38,0,focus=(lp(-.4,.8,a),.1,1.2),f=5.6)
    if n=='09':
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=False,ce=6); e,q=cot(T,(0,0,.62),top=6); B=Person('bittu'); [setattr(o,'hide_render',True) for o in B.cat.children]; [setattr(o,'hide_render',True) for f_ in B.foot for o in f_.children]
        g=lambda i,j: (-.60+.10*i,-1.05+.085*j,.64+.55*math.exp(-((i-6)/4.3)**4)*(1-.05*math.sin(j*.7))*min(1,.55+.12*j)+.018*math.sin(i*2.1+j*.8)+.012*math.sin(j*1.9)); mesh('qq',[g(i,j) for j in range(13) for i in range(13)],[(j*13+i,j*13+i+1,j*13+i+14,j*13+i+13) for j in range(12) for i in range(12)],q,None,solid=.03,uvs=[(i/12,j/12) for j in range(13) for i in range(13)],sub=2); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.42,.72),sc=1.15)
        lu=light('u',(.9,.2,-.9),(0,.2,1),WARM,0,.3); light('k',(1.6,-.2,1.5),(0,.2,.9),WARM,22,.3); light('m',(-1.8,.8,3.0),(0,0,.8),COOL,120,.8)
        def f(u):
            c=ss(4.5,4.65,u); lk=ss(5.2,5.45,u)-ss(5.75,5.95,u); B.pose(pos=(0,-.98,.86),rot=(-pi/2,0,0),scale=.86,mouth=(lp(.02,.16,c)+.03*math.sin(u*8)*c,.35,-.5),lid=lp(.62,1,c)*blk(u,.9,2.3,5.2),brow=(lp(.3,1.1,c),1),gaze=(lp(.3*math.sin(u*1.1),.80,c)-1.4*lk,-.1),head=(0,0,lp(.05*math.sin(u*.8),.18,c)-.34*lk+tr(u)*c),hr=(-.17,-.30,1.02+.03*c+tr(u,.006)*c),hl=(.17,-.30,1.02+.03*c),curl=(1.05,1.05),pupil=lp(1,.6,c)); lu.data.energy=60*ss(4.1,5.0,u)*flk(u); k=u/DUR[n]; aim(cam,(.10,-.62,4.05-.55*ss(4.2,6.6,u)),(.02,-.10+.12*k,.7),40,.10+.06*k,focus=(0,.2,1.15),f=4)
    if n=='10':
        T=Set(deck=None,huts=False,jungle=False); rr=random.Random(5); y=-1.6; i=0
        while y<1.6:
            if abs(y-.02)>.23: tube('sl',[(-2,y,0),(0,y+rr.uniform(-.01,.01),0),(2,y,0)],.062,T.bam[i%3],res=6)
            y+=.128; i+=1
        for sx in(-1,1): tube('brk',[(sx*2,.02,0),(sx*.50,.03,0),(sx*(.40),.02,-.01)],.062,T.bam[2],rad=[1,1,.7])
        P=Person('papa'); K=light('k',(-.5,-.9,-1.0),(0,0,-1.5),WARM,30,.3); light('m',(-1.2,-1.2,2.6),(0,0,0),COOL,60,.7)
        def f(u):
            g_=ss(.9,2.3,u); lk=ss(2.7,2.85,u); P.pose(pos=(lp(-1.35,0,g_),-.25,-2.80),scale=1.12,lid=blk(u,3.7),gaze=(lp(.6,0,lk),lp(-.5,.25,lk)),head=(lp(-.55,-1.15,lk),0,.03*math.sin(u*3)),lean=(-.18,0,0),mouth=(.04,.1,-.1),brow=(.5,.6),hr=(-.42,-.52,1.30),curl=(1,.3),pupil=lp(1,.75,lk)); P.lamp.data.energy=14*flk(u); K.data.energy=30*g_*flk(u); k=u/DUR[n]; aim(cam,(.0,-.15,2.25-.65*k),(0,.03,-.2),36,.16-.10*k,focus=(0,0,-1.3),f=8)
    if n=='11':
        T=Set(deck=(-3.2,3.2,1.2,3.6),huts=False,jungle=True); ground(T); P=Person('papa'); R=light('r',(1.6,1.9,-GH+3.2),(0,0,-GH+1.4),COOL,190,.8); light('r2',(-1.8,1.6,-GH+2.6),(0,0,-GH+1.3),COOL,110,.7); K=light('k',(-.6,-2.2,-GH+.8),(0,0,-GH+1.6),(1,.55,.25),46,.5)
        def f(u):
            a=ss(.9,1.35,u); dn=ss(2.3,2.7,u); tk=talk('papa',u); h=P.hand[1]; z=a-.75*dn; P.pose(pos=(0,0,-GH),scale=1.12,yaw=.05,mouth=(.02+.50*tk*dn,.12+.35*dn*tk,.0),hl=(lp(.27,.045,z),lp(-.14,-.385,z),lp(.62,1.31,z)),handL=(.10,pi,-.1) if z>.4 else None,curl=(1,1.0),hr=(-.40,-.32,.90),lid=blk(u,.6,2.5,4.4),brow=(.7,.6),gaze=(0-.7*(ss(4.55,4.7,u)),.35),head=(-.26,0,-.25*ss(4.55,4.85,u)+.03*math.sin(u*1.3)),shrug=.02+.04*ss(4.55,4.75,u))
            if a>.5 and dn<.9: h.f[1].set([V((-.016,0,-.118)),V((-.016,-.004,-.170)),V((-.016,-.006,-.215)),V((-.016,-.006,-.250)),V((-.016,-.006,-.262)),V((-.016,-.006,-.268))],[1.05,1.05,1,.95,.7,.1])
            P.lamp.data.energy=26*flk(u); K.data.energy=46*flk(u); P.lan.rotation_euler=(.05*math.sin(u*2),.05+.05*math.sin(u*1.6),.4); k=u/DUR[n]; aim(cam,(.16,-2.85+.35*k,-GH+2.80),(.0,0,-GH+1.22+.08*k),41+3*k,.03,focus=(0,-.25,-GH+1.6),f=4)
    if n=='12':
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=False); e,q=cot(T,(0,-.75,.55),top=6,yaw=pi/2,L=2.3,W=.9); B=Person('bittu'); [setattr(o,'hide_render',True) for o in B.cat.children]; M=Person('maa'); light('u',(-.5,-2.1,.15),(-.1,-.9,1.0),WARM,40,.35); MU=light('mu',(.75,-.75,.75),(.5,.5,2.0),(1,.46,.17),0,.3); R=light('r',(1.9,1.2,2.5),(.3,.6,1.8),COOL,120,.6); light('r2',(-1.9,.8,2.3),(-.1,-.7,1.2),COOL,70,.6)
        def f(u):
            a=ss(.0,1.3,u); fr=ss(1.55,1.7,u); tk=talk('maa',u); g_=ss(3.7,5.6,u); B.pose(pos=(-.24,-.62,.10),scale=.86,lean=(.55,0,0),hr=(-.32,-.56,.60),hl=(.32,-.56,.60),head=(lp(-.30,-.52,fr)+tr(u,.008)*fr,0,.10*ss(4.4,5.8,u)),gaze=(lp(0,.75,ss(2.6,2.8,u)),lp(-.6,.10,fr)),lid=blk(u,1.0,3.9),brow=(1,1),mouth=(lp(.06,.12,fr)+.03*math.sin(u*9)*fr,.40,-.6),curl=(1,1),pupil=lp(1,.55,fr),shrug=.05*fr)
            M.pose(pos=(.50,.50,.0),scale=1.36,yaw=-.05,mouth=(.02+.42*tk,lp(.60,1.0,g_)-.15*tk,lp(.7,1.8,g_)),lid=1,pupil=lp(.7,.30,g_),brow=(.5,-.3),head=(.20+.08*g_,lp(.05,.44,ss(1.6,4.8,u)),-.06),gaze=(-.12,-.35)); MU.data.energy=17*a*flk(u*.7)*(1-.3*g_); R.data.energy=lp(20,120,a); k=u/DUR[n]; aim(cam,(.04+.05*k,-3.95+.55*k,1.10+.06*k),(.10+.10*k,0,1.36+.10*k),36,.0+.05*g_,focus=(lp(-.1,.45,ss(3.8,4.6,u)),lp(-1.0,.3,ss(3.8,4.6,u)),1.3),f=4)
    return f
if __name__=='__main__':
    W=int(sys.argv[2]); spp=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else O
    for n in sys.argv[1].split(','):
        N=int(DUR[n]*FPS); os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(N) if sel=='all' else [int(float(x)*FPS) for x in sel.split(',')]; fr=[i for i in fr if not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        f=build(n); s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.cycles.samples=spp
        for i in fr:
            t=time.time(); f(i/FPS); bpy.context.view_layer.update(); s.cycles.seed=i; q=f'{out}/{n}/_t.png'; s.render.filepath=q; bpy.ops.render.render(write_still=True); grade(q); os.replace(q,f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
