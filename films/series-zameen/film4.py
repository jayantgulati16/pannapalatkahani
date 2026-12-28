"""Ep 27 zameen mat chhoona P4. film4.py <shots> <W> <spp> [secs|all] [outdir] -> f4/<shot>/%04d.png, 12 poses/s"""
import film1 as F1; from film1 import *; from comic2lib import *; from comic3 import cocoon,bundle,webs,store; from comic4 import walk,night,creep,run
O='/home/claude/b3d/f4'; DUR={'01':7.0,'02':5.6,'03':4.4,'04':5.0,'05':6.6,'06':6.6,'07':5.4,'08':6.2,'09':7.0,'10':5.4,'11':7.6,'12':8.0}
F1.DUR=DUR; F1.VO=json.load(open('/home/claude/b3d/vo4.json')) if os.path.exists('/home/claude/b3d/vo4.json') else {}; D3=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b))
def nodoll(U): [setattr(o,'hide_render',True) for o in U.doll.children]
def stride(u,f=10.5,a=.27,h=.20,ph=0):   # running feet: (x,y,z,toe)
    out=[]
    for sx,p in((-1,ph),(1,ph+pi)): c=u*f+p; out.append((sx*.10,-a*math.sin(c),h*max(0,math.cos(c)),.75*max(0,-math.sin(c))*(math.cos(c)>0)-.25*max(0,math.sin(c))))
    return tuple(out)
def build(n):
    global s
    kit.FOGD={'09':.012,'03':.034,'05':.030,'07':.034}.get(n,.040); s=reset(); cam=camera(); E=F1.env(n); talk=lambda sp,u: float(E[sp][min(len(E[sp])-1,int(u*100)+4)]) if sp in E else 0
    if n=='01':
        T=store(5,9); F=Person('maa'); B=Person('bittu'); hide(B); K=light('u',(.5,-1.5,.12),(.1,.2,1.7),(1,.42,.16),46,.35); light('r',(1.9,1.0,2.7),(.1,.4,1.9),COOL,140,.5); light('r2',(-1.9,.9,2.4),(-.1,.2,1.6),COOL,90,.5); light('k',(-1.4,-3.0,1.8),(0,-.6,1),(1,.70,.42),34,.6)
        def f(u):
            tk=talk('fake',u); a=ss(0,2.6,u); g=ss(2.8,5.2,u); F.pose(pos=(.10+.03*math.sin(u*1.1),lp(1.0,.30,a),0),scale=1.42,yaw=-.04,mouth=(.03+.42*tk,1.05-.12*tk,lp(1.2,2.0,g)),lid=1,pupil=lp(.6,.27,g),brow=(.5,-.6),head=(lp(.10,.28,a),lp(.0,.28,ss(1.0,4.5,u)),.03*math.sin(u*.8)),gaze=(-.10,-.45),hr=D3((-.30,-.18,.72),(-.62,-.44,1.14),g),hl=D3((.30,-.18,.72),(.60,-.48,1.04),ss(2.4,4.8,u)),curl=(lp(.4,.35+.12*math.sin(u*5),g),lp(.4,.40+.10*math.sin(u*4+1),g)),spread=(.5*g,.5*g))
            B.pose(pos=(-.26,lp(-1.05,-1.25,a),-.10),scale=.84,yaw=pi+.12,head=(-.30+tr(u,.008),0,0),hr=(-.34,-.12,.74),hl=(.34,-.12,.74),shrug=.03+.04*a,curl=(.2,.2),spread=(.4,.4)); K.data.energy=46*flk(u*.8)*(.4+.6*a); k=u/DUR[n]; aim(cam,(.12-.05*k,-3.95+.45*k,1.06-.10*k),(.06,0,1.38+.08*k),42,.02+.05*k,focus=(.1,0,1.9),f=5.6)
    if n=='02':
        T=store(5,9); P=Person('maa'); cocoon(P); F=Person('maa'); rp=Tube('hang',3,.024,T.rope); tm=mat('tear',(.75,.85,.9),.05,coat=1); [sphere('tr',(.012,.008,.020),(sx*.135,FY(.135,-.15)-.004,-.15),tm,P.hc,n=14) for sx in(-1,1)]; top=V((.85,.40,3.4))
        light('k',(1.2,-2.6,1.7),(.2,0,1.3),(1,.70,.42),84,.5); light('r',(-1.9,.6,2.4),(-.5,.4,1.5),COOL,100,.5); light('t',(.3,1.1,3.2),(.1,.2,1.5),(.55,.85,1),110,.4)
        def f(u):
            tk=talk('maa',u); w=math.exp(-u*.55); a=(.42 if u<.42 else .42)*math.cos(min(u,.42)/.42*pi) if u<.42 else -.42*math.exp(-(u-.42)*.9)*math.cos((u-.42)*3.4); hit=ss(.36,.55,u); x=.38+(.95 if u<.42 else .45)*a; P.pose(pos=(x,-.22,.16+.10*abs(a)),rot=(0,a*.85,-.28),scale=1.05,mouth=(.10+.75*tk,.55,-.5),lid=1,brow=(.5,.8),pupil=.6,gaze=(.05,-.05),head=(-.06+tr(u,.01),0,.10+.05*math.sin(u*5))); q=P.root.matrix_world@V((0,.15,1.0)); rp.set([q,q.lerp(top,.5),top])
            F.pose(pos=(lp(-.18,-.50,hit),lp(.50,.62,hit),.02),rot=(0,-.17*hit+.10*ss(2.2,3.6,u),.15),scale=1.08,mouth=(lp(.1,.55,hit)-.4*ss(2.4,3.4,u),lp(1,.6,hit),lp(1.5,-.3,hit)+1.6*ss(2.6,3.8,u)),lid=1,pupil=.3,brow=(.2,-1),head=(-.10*hit,-.25*hit,-.2),gaze=(.7,-.1),hr=D3((-.3,-.2,.7),(-.85,-.30,1.35),hit),hl=D3((.4,-.4,.9),(.55,-.55,1.45),hit),curl=(.2,.2),spread=(.5,.5)); k=u/DUR[n]; sh=max(0,1-abs(u-.45)*4); aim(cam,(.02+.03*sh*math.sin(u*70),-4.15+.40*k,1.38+.03*sh*math.sin(u*61)),(.05,0,1.33),45,-.06+.05*k,focus=(.3,-.4,1.5),f=5.6)
    if n=='03':
        T=night(e=3.6); walk(T,-8.5,10.5); vines(T,(-4,4),-2,8,n=26,top=8,lo=1.8,hi=4.5); [tube('ov',[(x_,-9,4.05),(x_*1.05,0,4.0),(x_,11,4.05)],.030,T.rope) for x_ in(.54,.86)]; B=Person('bittu'); hide(B); U=Person('munni'); nodoll(U); F=Person('maa'); LL=[(T.lantern((x,y,z),70),(x,y,z)) for x,y,z in((-.98,2.4,1.75),(1.0,-1.6,1.8),(-.98,-5.0,1.75))]; K=light('k',(0,0,0),(0,0,0),WARM,95,.6); R=light('r',(0,0,0),(0,0,0),COOL,170,.6); Q=light('fl',(0,0,0),(0,0,0),(1,.4,.15),46,.4)
        def f(u):
            y=3.0-1.75*u; b=.05*abs(math.sin(u*10.5)); run(B,0,pos=(-.22,y-.35,.02+b),scale=.90,gaze=(.05+.4*math.sin(u*2.4)*(u>1.4),0),head=(-.16,0,.10*math.sin(u*5)),feet=stride(u),hr=(-.36,-.30+.22*math.sin(u*10.5),.92),hl=(.36,.10,.74),mouth=(.40+.12*math.sin(u*9),.5,-.5),lid=1); run(U,1,pos=(.30,y+.02,.02+.05*abs(math.sin(u*10.5+1))),scale=.74,mouth=(.05,.45,.15),brow=(.3,.2),pupil=.7,gaze=(-.3,.1),feet=stride(u,ph=1.6),hr=(-.30,-.12,.92),hl=(.36,.10+.2*math.sin(u*10.5),.72),lid=1,head=(-.02,0,0))
            F.pose(pos=(.70+.08*math.sin(u*4),y+3.0-.25*u,4.05+.03*math.sin(u*8)),rot=(-.10,pi+.12*math.sin(u*4),0),scale=1.12,mouth=(.18,1,1.8),lid=1,pupil=.3,brow=(.5,-.5),head=(-.10,.2*math.sin(u*4),0),hr=(-.62,-.55+.25*math.sin(u*8),1.45),hl=(.62,-.55-.25*math.sin(u*8),1.45),curl=(.35,.35),spread=(.4,.4))
            for o,(p,t) in((K,((-1.4,y-2.8,1.2),(0,y-.2,.9))),(R,((1.7,y+1.4,2.4),(0,y,1))),(Q,((.35,y+1.7,1.35),(.7,y+2.9,2.6)))): o.location=p; o.rotation_euler=(V(p)-V(t)).to_track_quat('Z','Y').to_euler()
            [sway(l,p,.12*math.sin(u*3+i)) for i,(l,p) in enumerate(LL)]; aim(cam,(.10+.05*math.sin(u*5),y-3.95,.72+.04*math.sin(u*10.5)),(.03,y+.2,1.20),42,.06+.03*math.sin(u*5),focus=(-.1,y-.6,1.1),f=4)
    if n=='04':
        T=night(e=3.0); walk(T,-1.2,8); vines(T,(-4,4),2,8,n=16,top=8,lo=1.8,hi=4.5); B=Person('bittu'); hide(B); L=T.lantern((.95,.9,1.75),46); light('k',(-1.2,-2.2,1.3),(-.1,0,.9),WARM,70,.5); light('r',(1.7,1.4,2.2),(0,.2,1),COOL,150,.6); RP=[(Tube('main',7,r,T.rope),dz) for dz,r in((0,.030),(.022,.009),(-.022,.009))]; C=V((-.60,-.33,.90))
        def f(u):
            sl=ss(1.0,1.35,u); gr=ss(1.25,1.55,u); y=lp(1.6,.30,min(1,u/1.15)); rn=1-ss(.95,1.1,u); vb=(math.exp(-max(0,u-1.55)*.35) if u>1.55 else 0); fs=stride(u); ft=tuple(D3(a,b,1-rn)+(lp(a[3],b[3],1-rn),) for a,b in zip([q[:3]+(q[3],) for q in fs],((-.16,-.30,.20,0),(.18,.12,.10,.5))))
            B.pose(pos=(lp(-.05,-.12,sl),y,lp(.04*abs(math.sin(u*10.5)),-.24,sl)),scale=.92,yaw=.42*sl,lean=(lp(.22,.10,sl),.20*sl,0),lid=1,pupil=lp(.8,.45,ss(1.8,2.2,u)),brow=(1.2,1.1),mouth=(lp(.40,.60,sl)-.35*ss(2.0,2.6,u),.5,-.5),gaze=(lp(0,-.25,gr)+.55*ss(3.0,3.2,u),lp(0,-.45,gr)+.45*ss(3.0,3.2,u)),head=(lp(-.1,.10,sl)-.1*ss(3.0,3.4,u),.05,-.10+.35*ss(3.0,3.4,u)),hr=D3((-.36,-.3+.2*math.sin(u*10.5)*rn,.92),(-.52,-.62,1.02),gr),handR=(1.45*gr,0,-.2*gr) if gr>.05 else None,curl=(lp(.2,1.0,gr),.2),hl=D3((.36,.05,.72),(.36,-.20,1.18),sl),spread=(0,.5*sl),shrug=.04)
            h=B.hand[0].e.matrix_world@V((0,-.055,-.13)); h=C.lerp(h,gr); 
            for tb,dz in RP: w=lambda i: V((0,0,vb*.035*math.sin(u*62-i*1.9)*(1 if dz==0 else 1.3))); tb.set([h+V((-2.2,.55,.30)),h+V((-1.3,.32,.12+dz*2))+w(1),h+V((-.6,.12,.05+dz*3))+w(2),h,h+V((.7,-.12,.04-dz*3))+w(4),h+V((1.4,-.28,.12-dz*2))+w(5),h+V((2.2,-.45,.30))])
            sway(L,(.95,.9,1.75),.08*math.sin(u*2.2)); z=ss(1.6,4.2,u); aim(cam,(lp(-.25,-.34,z),lp(-3.0,-2.45,z),1.10),(lp(-.02,-.10,z),lp(.3,.05,z),lp(.94,1.0,z)),45,lp(.02,.12,sl),focus=(-.4,-.3,1.0),f=4)
    if n=='05':
        T=night(e=3.2,moon=(2,6,7)); walk(T,-3.2,9); vines(T,(-4,4),3,8,n=18,top=8,lo=2.4,hi=4.5); B=Person('bittu'); hide(B); U=Person('munni'); nodoll(U); X=[(Person(k_),x,y,z,sc,ro,hd) for k_,x,y,z,sc,ro,hd in(('gmaa',-.36,1.75,.35,1.05,(0,0,.05),.30),('v1',.40,2.1,.45,1.10,(0,0,-.05),-.30),('kaka',-1.05,1.7,3.15,.98,(0,pi,.25),.1),('v2',1.08,1.6,3.10,.98,(0,pi,-.25),-.1),('v1',-1.75,4.6,.2,1.05,(0,0,.3),.35),('gmaa',1.85,4.6,.3,1.05,(0,0,-.3),-.35),('maa',.02,3.6,1.10,1.30,(0,0,0),.25))]
        RP=[(Tube('hr',5,.030,T.rope),sx) for sx in(-1,1)]; light('u',(0,-.2,.5),(0,2.2,1.9),(1,.48,.18),230,.8); light('u2',(0,3.2,.2),(0,5,1.6),(1,.48,.18),90,.6); light('r',(2.6,5,4.4),(0,2.5,1.6),COOL,330,1); light('l',(-1.6,-3.8,2.6),(0,-1.7,1),COOL,50,.7)
        def f(u):
            v=ss(1.35,1.50,u); q=ss(1.8,3.2,u); st=ss(4.4,4.6,u); vb=math.exp(-max(0,u-.2)*.9)
            for i,(P,x,y,z,sc,ro,hd) in enumerate(X): aw=(1.0 if i%2 else -1.0)*(1-v); P.pose(pos=(x,y-.16*st*(ro[1]==0),z),rot=(ro[0]+.02*math.sin(u*1.3+i)*(ro[1]!=0),ro[1],ro[2]),scale=sc,mouth=(.03+.05*q,lp(.5,.95,q),lp(.0,1.7,q)),lid=1,pupil=lp(.8,.30,q),head=(.02,lp(0,hd,ss(2.2,4.2,u)),aw*.9),gaze=(aw*.4,-.2 if ro[1]==0 else .2),hr=(-.14,-.20,.72),hl=(.14,-.20,.72))
            B.pose(pos=(-.26,-1.35,-.02),scale=.80,yaw=pi,head=(-.12+tr(u,.006)*v,0,.35*(1-ss(.6,1.3,u))),hr=(-.34,-.16,.80),hl=(.34,-.12,.74),curl=(.3,.3),shrug=.03+.05*v); U.pose(pos=(.30,-1.25,0),scale=.66,yaw=pi+.2,head=(-.12,0,-.45*ss(4.6,5.2,u)))
            for tb,sx in RP: tb.set([(-5,2.1+.3*sx,3.35),(-2.4,2.12+.25*sx,3.18+.04*vb*math.sin(u*55)),(0,2.15+.2*sx,3.10+.05*vb*math.sin(u*55-1.5)),(2.4,2.08+.25*sx,3.18+.04*vb*math.sin(u*55-3)),(5,2.0+.3*sx,3.3)])
            k=u/DUR[n]; aim(cam,(.06,-5.1+.55*k,2.35-.12*k),(.02,2,1.62),42,.03*st,focus=(0,1.8,1.8),f=8)
    if n=='06':
        T=night(e=2.2); vines(T,(-3,3),1.6,5,n=14,top=6,lo=1.4,hi=3.5); K=Person('kaka'); RP=[Tube('rp',7,r,T.rope) for r in(.030,.009,.009)]; rr=random.Random(3)
        for i in range(18): q=pi*(.02+.96*i/17); R=rr.uniform(2.6,3.6); tube('web',[(0,1.05,1.5),(R*.5*math.cos(q),1.2,1.5+R*.5*math.sin(q)-.05),(R*math.cos(q),1.38,1.5+R*math.sin(q))],.013,T.rope,ru=3,res=2)
        for q in range(1,7): R=.28*q+.12; tube('wc',[(R*math.cos(c)*(1+.05*(i%2)),1.12+R*.06,1.5+R*math.sin(c)*(1+.05*(i%2))) for i,c in enumerate([pi*(.02+.96*j/21) for j in range(22)])],.009,T.rope,ru=2,res=2)
        U_=light('u',(.3,-1.5,.2),(0,.1,1.5),(1,.46,.18),48,.35); light('k',(-1.5,-2.4,1.9),(0,0,1.5),WARM,34,.5); light('r',(1.8,1.0,2.6),(0,.2,1.6),COOL,130,.6)
        def f(u):
            tk=talk('kaka',u); up=ss(.5,1.0,u); g=ss(3.6,5.6,u); vb=math.exp(-u*.7); pl=ss(4.4,4.9,u); K.pose(pos=(0,.25,-.16),scale=1.14,lean=(.12,0,0),mouth=(.03+.45*tk,lp(.75,1.0,g)-.12*tk,lp(1.1,1.8,g)),lid=lp(.45,1,up),pupil=lp(.7,.30,g),brow=(.6*up,-.2),gaze=(0,lp(-.7,.05,up)),head=(lp(.30,.08,up),lp(.05,.30,ss(1.5,5.0,u)),.03*math.sin(u*1.4)),hr=(-.30-.08*pl,-.46,1.06+.05*pl),hl=(.30+.08*pl,-.46,1.06+.05*pl),curl=(1.0,1.0),handR=(1.4,0,.4),handL=(1.4,0,-.4)); a,b=[h.e.matrix_world@V((0,-.055,-.13)) for h in K.hand]
            for tb,z in zip(RP,(.0,.035,-.03)): w=vb*.03*math.sin(u*60+z*40); tb.set([a+V((-2.2,.5,.5)),a+V((-.5,.05,.08+w)),a,a.lerp(b,.5)+V((0,-.03,z*(1-pl)+w)),b,b+V((.5,.05,.08-w)),b+V((2.2,.5,.5))])
            U_.data.energy=48*flk(u*.7); k=u/DUR[n]; aim(cam,(.05-.06*k,-2.85+.45*k,1.28),(0,.1,1.40+.05*k),43,.02+.05*k,focus=(0,-.2,1.5),f=4)
    if n=='07':
        T=night(e=4.2,moon=(-3,-3,6)); walk(T,-1.4,9.5,w=.66); B=Person('bittu'); hide(B); U=Person('munni'); nodoll(U); C=[(creep(k_,(x,y,z),sc),x,y,z,sc,yw,sp) for k_,x,y,z,sc,yw,sp in(('gmaa',-.26,1.35,-.42,.84,.06,1.0),('v1',.40,2.35,-.46,.86,-.08,1.1),('v2',-.40,3.7,-.46,.86,0,1.15),('kaka',.30,4.9,-.46,.88,0,1.2))]
        light('u',(.3,-1.4,-2.0),(0,1.0,-.6),(1,.50,.20),120,.6); light('u2',(-.6,1.8,-2.2),(0,3.4,-.6),(1,.50,.20),110,.6); light('k',(-1.3,-2.2,1.2),(0,.1,.8),WARM,60,.5); light('r',(1.8,1.6,1.6),(0,.4,.4),COOL,170,.6)
        def f(u):
            run(B,1,pos=(-.20,.10+.10*math.sin(u*1.3),.04*abs(math.sin(u*10.5))),scale=.78,feet=stride(u,a=.20),hr=(-.36,-.30+.2*math.sin(u*10.5),.92),hl=(.34,.0,.72),gaze=(.05,-.1-.4*ss(2.6,2.9,u)),head=(-.16+.25*ss(2.6,3.0,u),0,0),mouth=(.5,.5,-.5)); run(U,0,pos=(.28,.40,.04*abs(math.sin(u*10.5+1))),scale=.64,feet=stride(u,a=.20,ph=1.6),mouth=(.05,.5,.3),brow=(.3,.2),gaze=(-.2,-.3),head=(.10,0,0),hr=(-.30,-.12,.92),hl=(.36,.1,.72))
            for i,(P,x,y,z,sc,yw,sp) in enumerate(C): c=u*7.5+i*1.7; jy=max(0,3.4*(1-u/2.6))*sp; h1=.30*math.sin(c); P.pose(pos=(x+.02*math.sin(c),y+jy,z-.02*abs(math.cos(c))),rot=(-pi/2,.05*math.sin(c),pi+yw),scale=sc,head=(-1.05+.08*math.sin(c*.5),.25*math.sin(u*1.1+i),.0),lid=1,pupil=.33,mouth=(.10+.2*ss(2.6,3.6,u),1.0,1.7),brow=(.5,-.4),hr=(-.42,-.40,1.26+.22*math.sin(c)),hl=(.42,-.40,1.26-.22*math.sin(c)),curl=(.9,.9),poleR=(-1,-.2,0),poleL=(1,-.2,0),feet=((-.26,-.34,.20+.14*math.sin(c+pi),0),(.26,-.34,.20+.14*math.sin(c),0)))
            d=ss(.7,2.0,u); k=u/DUR[n]; aim(cam,(.06,-3.6,lp(.35,-.42,d)),(.03,.6,lp(.85,.10,d)),lp(40,45,d),.05+.02*math.sin(u*5),focus=(0,.2,.1),f=8)
    if n=='08':
        T=night(e=3.0); walk(T,-2.6,8); vines(T,(-4,4),2,8,n=16,top=8,lo=1.8,hi=4.5); G=Person('gopi'); B=Person('bittu'); hide(B); hairs('gt',[([V((.10+.02*i,.40,1.55)),V((.12+.05*i,.45,3)),V((.15+.1*i,.5,6))],[1,1,1]) for i in(-2,-1,0,1,2)],.004,mat('silk',(.85,.88,.85),.3),None,res=1); L=T.lantern((.98,.6,1.75),40); K=light('u',(.35,-1.0,.15),(.1,.2,1.3),(1,.46,.18),30,.3); light('r',(1.7,1.4,2.4),(0,.3,1.2),COOL,170,.6); light('l',(-1.7,.8,2.0),(-.2,-.3,1.1),COOL,90,.6); light('k',(-1.4,-3,1.6),(0,-.4,1.1),WARM,42,.6)
        def f(u):
            tk=talk('gopi',u); up=ss(1.0,1.12,u); j=ss(2.0,2.1,u)+ss(2.35,2.45,u); w=math.sin(u*9)*.05*ss(2.5,2.8,u); g=ss(3.4,5.2,u); G.pose(pos=(.10,.35,.02*max(0,math.sin(u*3))),scale=1.02,mouth=(.04+.55*tk,lp(.75,1.05,g)-.1*tk,lp(.9,1.9,g)),lid=1,pupil=lp(.7,.27,g),brow=(.5,-.1),head=(lp(.55,.06,up),lp(.0,.36,g),.0),gaze=(-.12,-.05),hr=D3((-.30,-.12,.62),(-.42+w,-.40,1.12),j/2),hl=(.14,-.18,.66),curl=(.15,.4),handR=(1.9*j/2,0,.2) if j>.1 else None,spread=(.4*j/2,0))
            st=ss(.0,.7,u); B.pose(pos=(-.40,lp(-1.65,-1.25,st)-.10*ss(3.0,3.4,u),.02),scale=.86,yaw=pi+.22,head=(-.02+tr(u,.006),0,-.12),hr=(-.34,-.14,.74),hl=(.34,-.12,.74),shrug=.03+.04*st); sway(L,(.98,.6,1.75),.06*math.sin(u*1.7)); K.data.energy=lp(8,30,up)*flk(u); k=u/DUR[n]; aim(cam,(.10,-3.45+.45*k,1.26),(.0+.04*k,0,1.14+.05*k),43,-.04+.05*g,focus=(.1,0,1.3),f=4)
    if n=='09':
        T=Set(deck=None,huts=False); ground(T); T.moon((-2,-3,8),2.0); walk(T,-3,-.40,rail=False,x=0); P=Person('papa'); B=Person('bittu'); hide(B)
        for o in list(B.body.children_recursive)+[q.o for q in B.arm+B.slv]+[q for h in B.hand for q in h.e.children_recursive]: o.hide_render=True
        light('k',(-1.0,-.6,-GH+3.8),(0,.6,-GH+1),WARM,130,.6); light('r',(1.8,2.6,-GH+2.8),(0,.7,-GH+1),COOL,140,.7); light('b',(1.1,.5,1.5),(0,-.5,.0),(1,.72,.42),46,.5)
        def f(u):
            tk=talk('papa',u); w=math.sin(u*6)*ss(2.6,3.0,u); r=ss(1.0,2.0,u); P.pose(pos=(.06,lp(1.9,.95,r),-GH),scale=1.30,lean=(-.14,0,0),mouth=(.06+.75*tk,.6,-.2),lid=blk(u,3.3),brow=(1,1),gaze=(0,.40),head=(-.62,0,.05*w),hr=(-.48+.05*w,-.36,1.62),hl=(.50+.08*w,-.34,1.66+.06*w),curl=(1,.10),spread=(0,.6),feet=stride(u,f=9,a=.2*(1-r),h=.12*(1-r))); P.lamp.data.energy=30*flk(u)
            B.pose(pos=(0,-.72,.0),yaw=pi,scale=.92,hip=-.06,feet=((-.12,-.24+.02*tr(u,1),0,0),(.12,lp(-.12,-.29,ss(.5,.8,u)),.0,.10)),hr=(-.4,-.2,.7),hl=(.4,-.2,.7)); d=ss(.4,1.7,u); k=u/DUR[n]; aim(cam,(.03,-.46+.03*k,1.75-.08*k),(lp(.2,.05,d),lp(4.5,.74,d),lp(-1.6,-2.75,d)),50,.04*math.sin(u*.8),focus=(0,.5,-GH+1.4),f=11)
    if n=='10':
        T=night(e=3.0,moon=(3,6,7)); walk(T,-1.4,9); vines(T,(-4,4),3,8,n=14,top=8,lo=2.6,hi=4.5); F=Person('maa'); X=[(Person(k_),x,y,sc,hd) for k_,x,y,sc,hd in(('gmaa',-.62,2.1,1.0,.25),('kaka',.66,2.2,1.04,-.25),('v1',-.35,3.4,1.12,.3),('v2',.40,3.5,1.1,-.3))]; light('k',(-1.2,-2.4,1.2),(0,.2,1.4),WARM,58,.5); U_=light('u',(0,-.9,.05),(0,.3,1.5),(1,.42,.16),22,.3); light('bk',(0,1.2,.2),(0,2.6,1.4),(1,.46,.18),60,.5); light('r',(1.8,1.3,2.8),(0,.4,1.6),COOL,170,.6)
        def f(u):
            tk=talk('fake',u); a=ss(0,3.2,u); stp=sum(ss(t,t+.18,u) for t in(.5,1.6,2.7,3.8))/4; g=ss(3.4,4.8,u); F.pose(pos=(.03*math.sin(u*2.2),lp(.95,.42,a),0),scale=1.22,mouth=(.04+.42*tk,.85,lp(.7,1.8,g)),lid=lp(.80,1,g)*blk(u,1.3),pupil=lp(.8,.35,g),brow=(1.0,lp(1.0,-.2,g)),head=(.08,lp(.10,.24,g),.04*math.sin(u*1.3)),gaze=(0,-.12),hr=D3((-.40,-.25,.80),(-.62,-.54,1.02),ss(.2,1.6,u)),hl=D3((.40,-.25,.80),(.62,-.54,1.02),ss(.3,1.7,u)),curl=(.15,.15),spread=(.4,.4))
            for i,(Q,x,y,sc,hd) in enumerate(X): Q.pose(pos=(x,y+.9-.9*stp,0),scale=sc,mouth=(.05,.95,1.6),lid=1,pupil=.32,head=(.04,hd,0),gaze=(-x*.2,-.1),hr=(-.14,-.2,.72),hl=(.14,-.2,.72))
            U_.data.energy=22*(1+1.2*g)*flk(u*.7); k=u/DUR[n]; aim(cam,(0,-3.25+.15*k,1.30),(0,.2,1.34+.05*k),45,.02+.04*g,focus=(0,0,1.6),f=5.6)
    if n=='11':
        T=night(e=3.0); walk(T,-2,7); vines(T,(-4,4),2,8,n=14,top=8,lo=2,hi=4.5); B=Person('bittu'); hide(B); U=Person('munni'); nodoll(U); light('k',(-1.3,-2.4,1.3),(0,0,1.1),WARM,62,.5); K=light('u',(.6,-1.4,.15),(.3,-.1,1.0),(1,.45,.18),16,.3); light('r',(1.7,1.2,2.2),(.1,0,1.1),COOL,170,.6); light('l',(-1.7,.9,2.0),(-.3,0,1.2),COOL,90,.6)
        def f(u):
            tk=talk('munni',u); a=ss(.1,.8,u); sh=ss(3.0,3.3,u); g=ss(5.2,6.6,u); B.pose(pos=(-.30,.0,0),scale=.92,yaw=.18,mouth=(lp(.06,.20,sh),.4,-.6),lid=blk(u,1.4,4.6),pupil=lp(.85,.45,sh),brow=(lp(.6,1.2,sh),1.1),gaze=(lp(.60,-.05,sh)-.0*g,lp(-.05,-.45,sh)),head=(.06+.08*sh,0,lp(.16,.0,sh)),shrug=.05,hr=(-.30,-.20,.74),hl=(.18,-.30,.78),curl=(.4,.7)); U.pose(pos=(lp(.46,.34,a),-.10,.02),scale=.84,yaw=-.62,mouth=(.03+.42*tk,lp(.5,.72,g)-.05*tk,lp(.5,1.6,g)),lid=lp(.80,1,g)*blk(u,2.2),pupil=lp(.7,.36,g),gaze=(lp(-.35,.55,g),.12),head=(-.06,.16,-.22+.10*g),hr=(-.18,-.42,1.02),hl=(.22,-.24,.76),curl=(.3,.4))
            K.data.energy=16+14*g; k=u/DUR[n]; aim(cam,(.02+.10*k,-2.85+.35*k,1.16),(.02+.08*k,0,1.10+.02*k),46,.04,focus=(.1,-.3,1.15),f=2.8)
    if n=='12':
        T=night(e=3.0,moon=(3,6,7)); walk(T,.12,9); vines(T,(-4,4),3,8,n=14,top=8,lo=2.6,hi=4.5); B=Person('bittu'); hide(B); F=Person('maa'); X=[(Person(k_),x,y,sc,hd) for k_,x,y,sc,hd in(('gmaa',-.66,2.3,1.1,.25),('kaka',-.05,3.6,1.3,-.25))]; U_=light('up',(.1,-1.5,-1.9),(0,.2,.9),(1,.52,.22),120,.5); M_=light('mu',(.75,.2,.3),(.4,1.0,2.0),(1,.35,.12),30,.3); light('r',(1.9,1.4,2.8),(0,.8,1.4),COOL,170,.6); light('k',(-1.4,-2.6,1.4),(0,.2,1.1),COOL,30,.6)
        def f(u):
            lb=ss(.3,.6,u)-ss(1.4,1.8,u); ld=ss(1.8,2.1,u)-ss(3.0,3.4,u); me=ss(3.4,3.8,u); st=ss(4.8,5.6,u); a=ss(.2,5.5,u); B.pose(pos=(.01*math.sin(u*3),.22,0),scale=.90,mouth=(.14+.14*lb,.45,-.6),lid=blk(u,3.3,5.4),pupil=lp(.7,.48,me),brow=(1.2,1.1),gaze=(.55*lb,-.02-.55*ld+.03*me),head=(-.04+.24*ld+tr(u,.005),.04,.55*lb),shrug=.06,hr=(-.42,-.18,.82+.03*math.sin(u*5)),hl=(.42,-.18,.82-.03*math.sin(u*5)),curl=(.2,.2),spread=(.5,.5),feet=((-.10,.02,0,0),(.12,lp(-.12,-.38,st),.10*math.sin(pi*st)+.03*st,.2*st)))
            F.pose(pos=(.40,lp(1.35,.92,a),0),scale=1.44,mouth=(.04+.10*ss(5,7,u),1.0,lp(1.2,1.9,a)),lid=1,pupil=.30,brow=(.5,-.3),head=(.12,lp(.05,.26,a),0),gaze=(-.10,-.40),hr=D3((-.30,-.35,.80),(-.34,-.50,1.25),a),hl=(.46,-.74,1.12),curl=(.35+.1*math.sin(u*4),.35),spread=(.4,.4))
            for i,(Q,x,y,sc,hd) in enumerate(X): Q.pose(pos=(x,y-.25*a,0),scale=sc,mouth=(.05,.95,1.6),lid=1,pupil=.32,head=(.04,hd,0),gaze=(-x*.2,-.1),hr=(-.14,-.2,.72),hl=(.14,-.2,.72))
            U_.data.energy=120*flk(u); M_.data.energy=30*flk(u*.7+2); k=u/DUR[n]; aim(cam,(.10-.05*k,-3.6+.55*k,.80),(.12-.06*k,.4,1.14+.03*k),45,.04-.05*k,focus=(0,0,1.0),f=5.6)
    return f
if __name__=='__main__':
    W=int(sys.argv[2]); spp=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else O
    for n in sys.argv[1].split(','):
        N=min(int(DUR[n]*FPS),round(dict(__import__('edit4').E)[n]*FPS)+1); os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(N) if sel=='all' else [int(float(x)*FPS) for x in sel.split(',')]; fr=[i for i in fr if i<N and not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        f=build(n); s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.cycles.samples=spp
        for i in fr:
            t=time.time(); f(i/FPS); bpy.context.view_layer.update(); s.cycles.seed=i; q=f'{out}/{n}/_t.png'; s.render.filepath=q; bpy.ops.render.render(write_still=True); grade(q); os.replace(q,f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
