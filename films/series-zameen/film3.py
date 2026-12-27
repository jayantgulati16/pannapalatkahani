"""Ep 26 zameen mat chhoona P3. film3.py <shots> <W> <spp> [secs|all] [outdir] -> f3/<shot>/%04d.png, 12 poses/s"""
import film1 as F1; from film1 import *; from comic2lib import *; from comic3 import cocoon,bundle,webs,key,door,store
O='/home/claude/b3d/f3'; DUR={'01':6.4,'02':5.7,'03':5.4,'04':6.3,'05':3.6,'06':6.2,'07':4.6,'08':6.1,'09':6.0,'10':4.6,'11':5.1,'12':6.4}
F1.DUR=DUR; F1.VO=json.load(open('/home/claude/b3d/vo3.json')); D3=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b))
KN=(.02,.24,3.95,4.2,4.45,5.45,5.65)   # knocks on the door (shot 01)
def tears(P,n=2):
    tm=mat('tear',(.75,.85,.9),.05,coat=1); return [(sphere('tr',(.012,.008,.020),(0,0,0),tm,P.hc,n=14),sx,i) for i in range(n) for sx in(-1,1)]
def roll(TR,u,sp=.35):
    for o,sx,i in TR: z=-.10-.16*((u*sp+i*.5+(.2 if sx>0 else 0))%1); o.location=(sx*(.135-.10*max(0,-z-.18)),FY(.135,z)-.004,z)
def build(n):
    global s
    kit.FOGD={'09':.011}.get(n,.045); s=reset(); cam=camera(); E=F1.env(n); talk=lambda sp,u: float(E[sp][min(len(E[sp])-1,int(u*100)+4)]) if sp in E else 0
    if n=='01':
        T=room(); dr=door(T,.10,1.38); S=[]; rr=random.Random(5)
        for i in range(26): x=.10+rr.uniform(-.5,.5); z=rr.uniform(.05,2.0); S.append(([V((x,1.30,z)),V((x+rr.uniform(-.2,.2),1.22,z-.05)),V((x+rr.uniform(-.7,.7),1.33,z+rr.uniform(-.5,.5)))],[1,1,1]))
        hairs('dw',S,.0035,mat('wbt',(.80,.82,.80),.5),None,res=1); B=Person('bittu'); hide(B); U=light('u',(.10,2.2,.12),(.1,.6,.10),(.35,.85,1),60,.5); light('k',(-1.8,-2.2,2.2),(0,.6,1.1),(1,.72,.42),85,.7); light('r',(1.9,.2,2.4),(0,.6,1.2),COOL,60,.6)
        def f(u):
            kn=max([0]+[math.exp(-(u-k)*14) for k in KN if u>=k]); dr.location=(.10,1.38-.035*kn,0); dr.rotation_euler=(.012*kn,0,.010*kn*math.sin(u*90)); st=ss(3.95,4.25,u); w=ss(.6,3.2,u); step=abs(math.sin(u*4.5))*w*(1-ss(3.0,3.2,u))
            B.pose(pos=(lp(lp(-.75,-.42,w),-.60,st),lp(lp(-.35,.10,w),-.10,st),.0),scale=.90,yaw=pi-.95,mouth=(.05+.25*st,.4,-.5),lid=blk(u,1.6,5.0),brow=(.4+.6*st,1),gaze=(.4,.1),head=(-.10+.05*math.sin(u*2),0,-.55),hip=.02*step,hr=(-.36,-.20,.80),hl=(lp(.20,.10,st),lp(-.42,-.30,st),lp(1.02,1.12,st)),curl=(.3,.3),shrug=.03+.05*st,feet=((-.10,-.10*math.sin(u*4.5)*w*(1-st),.04*step,0),(.10,.10*math.sin(u*4.5)*w*(1-st),.04*step,0)))
            U.data.energy=60*(1-.8*max(0,math.sin(u*1.9+1))**6); k=u/DUR[n]; aim(cam,(-.10+.04*k,-3.6+.7*k,1.35-.05*k),(.02,.6,1.12),42,.03+.01*kn,focus=(-.3,.1,1.4),f=5.6)
    if n in('02','03'):
        T=room(win=(.75,1.75,1.15,2.10)); M=Person('maa'); k_=key(M.body,(.0,-.285,.97),(0,0,.1),1.25); tube('kc',[(-.10,-.16,1.17),(-.05,-.24,1.10),(0,-.288,1.03),(.05,-.24,1.10),(.10,-.16,1.17)],.006,T.rope,M.body)
        d=bpy.data.lights.new('sun','SUN'); d.color=(1,.80,.55); d.energy=4; d.angle=.03; o=link(bpy.data.objects.new('sun',d)); o.rotation_euler=V((1.6,2.6,1.9)).to_track_quat('Z','Y').to_euler(); light('f',(-1.6,-2.8,1.8),(0,0,1),(1,.82,.62),70,1.2); light('r',(-1.9,1.0,2.4),(0,.4,1.4),COOL,60,.6); B=Person('bittu'); hide(B); mb=dict(pos=(0,.45,-.36),scale=1.16,lid=1,lidl=1,hr=(-.20,-.30,.62),hl=(.20,-.30,.62),curl=(.5,.5))
        if n=='02':
            def f(u):
                w=ss(.2,3.0,u); r=ss(3.0,4.2,u); st=math.sin(u*4)*(1-ss(2.8,3.0,u)); M.pose(**mb,mouth=(0,.62,.3),pupil=.40,head=(.02,.05,.02),gaze=(0,.05)); B.pose(pos=(lp(-1.20,-.62,w),-.55,-.20+.02*abs(st)),scale=.86,yaw=pi-.80,mouth=(.06,.35,-.5),lid=blk(u,2.2),brow=(1,1),head=(-.04,.04*st,-.25),gaze=(.2,0),hr=(-.24,-.10,.62),hl=(lp(.22,-.06,r),lp(-.12,-.52,r)+tr(u,.005)*r,lp(.66,1.02,r)),curl=(.5,.3),shrug=.06); k=u/DUR[n]; aim(cam,(-.02,-3.9+.75*k,1.38),(-.10+.06*k,.2,1.06+.06*k),43,0,focus=(0,.1,1.3),f=5.6)
        else:
            B.pose(pos=(0,60,-40)); h=B.hand[0]; h.e.parent=None; h.e.scale=(.92,)*3; h.e.rotation_mode='QUATERNION'; ar=Tube('ar',4,.050,B.skin)
            def f(u):
                g=ss(2.45,2.6,u); a=ss(.1,2.0,u); M.pose(**mb,mouth=(0,lp(.62,.80,ss(3.6,4.6,u)),lp(.3,1.0,ss(3.6,4.6,u))),pupil=lp(.40,.30,g),head=(.02,.05,0),gaze=(lp(0,-.62,g),lp(.05,-.42,g))); kp=k_.matrix_world@V((0,0,-.10)); fr=ss(2.5,2.6,u); p=kp+V((lp(-.62,-.24,a),lp(-.34,-.16,a),lp(-.30,-.06,a)))+V((0,tr(u,.006),tr(u+.3,.008)))*(.4+fr); h.e.location=p; h.e.rotation_quaternion=(kp-p).to_track_quat('-Z','X'); h.curl(lp(.15,.42,ss(1.5,2.1,u))); ar.set([p,p+V((-.10,-.05,-.10)),p+V((-.35,-.15,-.42)),p+V((-.6,-.3,-.9))],[.85,.95,1.1,1.2]); z=ss(2.6,5.2,u); aim(cam,(-.14+.08*z,-2.25+.55*z,1.22+.14*z),(-.06+.05*z,.2,1.06+.22*z),44,.03*z,focus=(-.05,.1,1.4),f=4)
    if n=='04':
        T=store(2,12); b1=bundle(T,(-.44,.45,.80),1.0,seed=1); b2=bundle(T,(.60,.55,1.30),.62,seed=3); B=Person('bittu'); hide(B); light('t',(.2,.9,3.4),(0,.4,1),(.55,.85,1),150,.4); light('b',(-1.9,-.6,2.2),(-.4,.4,1.2),COOL,60,.5); K=light('k',(.3,-3.4,1.6),(0,0,1),(1,.70,.40),46,.5); S2=light('s2',(1.5,-1.0,2.6),(.6,.5,1.8),(.75,.92,1),0,.25)
        def f(u):
            op=ss(0,.9,u); K.data.energy=lp(6,46,op); b1.rotation_euler=(.02*math.sin(u*1.1),.03*math.sin(u*1.4),0); b2.rotation_euler=(.03*math.sin(u*1.5+1),.05*math.sin(u*1.8+1),0); lk=ss(4.0,4.5,u); S2.data.energy=60*lk; B.pose(pos=(.06,lp(-2.1,-1.75,ss(.4,2.2,u)),-.62),scale=.86,yaw=pi,head=(-.16,0,lp(.35,-.40,lk)*ss(2.8,3.2,u)),hr=(-.32,-.05,.70),hl=(.32,-.05,.70),shrug=.05); k=u/DUR[n]; aim(cam,(lp(.06,.20,lk),-4.7+.5*k,1.25),(lp(.04,.16,lk),.2,1.42+.03*k),40,0,focus=(0,.4,1.4),f=8)
    if n=='05':
        T=store(4,8); b=bundle(T,(.30,.30,.45),1.0,seed=1); hm=mat('coc2b',(.47,.42,.34),.95,bump=('noise',18,.9,.02)); H=[(sphere('pr',None,(x,-.27+.06*abs(x),z),hm,b,fn=lambda v:V((v.x*.045,v.y*.085,v.z*.045)),n=18),-.27) for x,z in((.02,1.02),(.12,.92),(.20,1.03))]+[(sphere('pr',None,(.11,-.25,.86),hm,b,fn=lambda v:V((v.x*.12,v.y*.07,v.z*.10)),n=22),-.25)]; B=Person('bittu'); hide(B); light('t',(.5,.6,3.2),(.2,.2,1),(.55,.85,1),110,.4); light('k',(-1.3,-2.5,1.4),(0,0,1.2),(1,.66,.36),60,.5); light('r',(1.8,.9,1.8),(.2,.2,1.3),COOL,90,.5)
        def f(u):
            j=[max(0,math.exp(-(u-t0)*3.2)) if u>=t0 else 0 for t0 in(1.05,1.75,2.5)]; J=sum(j); b.rotation_euler=(.03+.05*J*math.sin(u*19),.02+.16*J*math.sin(u*13),.08*J*math.sin(u*11)); pu=min(1,J*1.4)
            for o,y0 in H: o.location.y=y0+.10*(1-pu)
            sc=ss(1.05,1.2,u); B.pose(pos=(lp(-.40,-.56,sc),-.35,0),scale=.90,yaw=.65,mouth=(.08+.40*sc,.45,-.5),lid=blk(u,.5),brow=(.5+.7*sc,1),pupil=lp(.9,.5,sc),gaze=(.6,0),head=(-.04,0,.12+tr(u,.01)*sc),hr=(lp(-.10,-.22,sc),lp(-.46,-.36,sc),1.04),hl=(.12,lp(-.50,-.42,sc),1.08),curl=(.15,.15),spread=(.4,.4),shrug=.03+.05*sc,lean=(-.10*sc,0,0)); k=u/DUR[n]; aim(cam,(-.08,-3.45+.4*k,1.28),(-.10,0,1.18),43,.04+.015*J*math.sin(u*31),focus=(-.3,-.3,1.3),f=4)
    if n in('06','07','10','12'):
        T=store(5,9); P=Person('maa'); x0=.32 if n in('07','12') else 0; cocoon(P); tube('hang',[(x0,.42,1.3),(x0,.48,2.2),(x0,.42,3.4)],.022,T.rope); TR=tears(P); base=dict(scale=1.05)
        if n=='06':
            K=light('k',(-1.3,-2.2,2.3),(0,0,1.4),(1,.72,.45),70,.5); light('t',(.3,.8,3.2),(0,.2,1.5),(.55,.85,1),110,.4); light('r',(1.6,.9,2.0),(0,.2,1.5),COOL,60,.5)
            def f(u):
                tk=talk('maa',u); op=ss(1.35,1.75,u); up=ss(1.0,1.9,u); P.pose(**base,pos=(0,.25,0),yaw=.08,mouth=(.05+.45*tk,.42,-.6),lid=.85*op*blk(u,3.6),brow=(.8,1.1),gaze=(-.05,-.05),head=(lp(.32,-.03,up),.12+.03*math.sin(u*1.7),.04+tr(u,.006))); roll(TR,u); [setattr(o,'hide_render',u<2.0) for o,_,_ in TR]; K.data.energy=lp(20,70,ss(0,1.2,u)); k=u/DUR[n]; aim(cam,(.0,-3.0+.75*k,1.55),(.0,.2,1.44+.05*k),50,.02*k,focus=(0,-.1,1.6),f=2.8)
        if n=='07':
            B=Person('bittu'); hide(B); light('k',(-1.4,-2.6,1.7),(0,0,1.3),(1,.70,.42),82,.6); light('t',(.4,.8,3.2),(.1,.2,1.5),(.55,.85,1),110,.4); light('r',(1.8,.7,2.0),(.1,.2,1.5),COOL,70,.5)
            def f(u):
                tk=talk('maa',u); sh=ss(2.6,2.9,u); P.pose(**base,pos=(x0,.25,.28),yaw=-.45,mouth=(.05+.5*tk,.42,-.7),lid=.9*blk(u,1.2),brow=(.9,1.1),gaze=(-.35,-.35),head=(.14,.05,-.05+.16*math.sin(u*9)*sh*(1-ss(3.4,3.7,u)))); roll(TR,u); st=ss(3.0,3.3,u); B.pose(pos=(-.42-.06*st,-.12,0),scale=.90,yaw=.75,mouth=(.08+.25*st,.4,-.7),lid=blk(u,2.1),brow=(1,1.1),pupil=lp(.85,.5,st),gaze=(.65,.40),head=(-.20,0,.20),hr=(-.10,-.36,1.02),hl=(.26-.10*st,-.40,1.05),curl=(.4,.3),shrug=.05*st); k=u/DUR[n]; aim(cam,(.0,-3.65+.4*k,1.48),(-.02,0,1.34+.03*k),43,0,focus=(0,-.1,1.5),f=4)
        if n=='10':
            b=bundle(T,(.78,-.25,.80),.60,seed=3); SL=light('s',(1.5,-1.5,2.4),(.78,-.2,1.3),(.70,.90,1),20,.25); light('k',(-1.4,-2.4,1.6),(-.1,0,1.4),(1,.70,.42),52,.5); light('t',(-.3,.8,3.2),(0,.2,1.5),(.55,.85,1),80,.4)
            def f(u):
                tk=talk('maa',u); lk=ss(.9,1.25,u); fr=ss(3.05,3.2,u); j=math.exp(-(u-3.75)*4) if u>=3.75 else 0; P.pose(**base,pos=(x0,.25,.28),yaw=.08,mouth=(lp(.05+.5*tk,.12,fr),.45,-.6),lid=lp(.85,1,fr),brow=(1,1.1),pupil=lp(.9,.5,fr),gaze=(lp(lp(0,.85,lk),-.1,fr),-.05),head=(.02,.04,lp(lp(0,.42,lk),.02,fr))); roll(TR,u); SL.data.energy=lp(20,64,lk); b.rotation_euler=(.03*math.sin(u*1.3)+.10*j*math.sin(u*23),.05*math.sin(u*1.6)+.22*j*math.sin(u*17),0); z=ss(3.2,4.5,u); aim(cam,(lp(.36,.62,z),lp(-3.55,-2.75,z),1.45),(lp(.36,.64,z),0,lp(1.36,1.30,z)),45,-.02,focus=(.7,-.3,1.3),f=5.6)
        if n=='12':
            F=Person('maa'); light('k',(1.3,-2.4,1.2),(.4,0,1.4),(1,.70,.42),46,.5); MU=light('mu',(-.9,-.3,.35),(-.5,.9,1.9),(1,.32,.12),0,.3); TP=light('t',(-.5,1.3,3.1),(-.4,.8,1.7),COOL,0,.4); light('r',(1.9,.8,2.1),(.3,.2,1.5),COOL,60,.5)
            def f(u):
                tk=talk('fake',u); a=ss(.25,1.2,u); g_=ss(3.7,5.4,u); sl=ss(1.5,1.8,u); P.pose(**base,pos=(x0,.25,.28),yaw=.08,mouth=(.18+.25*sl+.04*math.sin(u*9),.5,-.6),lid=1,brow=(.9,1.1),pupil=lp(.8,.45,sl),gaze=(lp(-.1,-.75,sl),.1),head=(-.05+tr(u,.007),.05,lp(0,-.10,sl))); roll(TR,u); F.pose(pos=(lp(-.72,-.58,a),lp(1.10,.90,a),0),scale=1.20,yaw=.10,mouth=(.03+.42*tk,lp(.8,1.05,g_)-.15*tk,lp(1.1,1.9,g_)),lid=1,pupil=lp(.6,.28,g_),brow=(.5,-.4),head=(.10,lp(.0,.36,ss(1.0,4.8,u)),.06),gaze=(lp(.55,.10,ss(3.8,4.0,u)),-.12)); MU.data.energy=38*a*flk(u*.8); TP.data.energy=120*a; k=u/DUR[n]; z=ss(3.8,6.2,u); aim(cam,(-.10*z,-3.45+.2*k-.0*z+.45*z,1.45+.04*z),(-.06-.16*z,.2,1.50+.06*z),43,.04+.03*z,focus=(-.1,.4,1.6),f=8)
    if n=='08':
        T=room(); A=Person('maa'); F=Person('fake'); [setattr(o,'hide_render',True) for o in F.hc.children if o.name.startswith('lh')]; webs(4,x=(-2,2),y=(.7,1.4),seed=7); K=light('k',(-1.4,-2.6,1.4),(-.3,0,1.4),(1,.66,.36),62,.5); R=light('r',(1.9,-.3,2.2),(.4,0,1.5),(.35,.75,1),95,.5); light('t',(0,1.1,3.0),(0,0,1.5),COOL,70,.5)
        def f(u):
            d=1-(1-ss(0,1.8,u)); c=ss(2.8,5.0,u); F.pose(pos=(lp(.72,.44,c),.10,lp(1.7,0,d)),scale=1.10,yaw=-1.0,mouth=(.12+.30*c,1.2,1.7),lid=1,brow=(.5,-.8),head=(.04,.10+.25*c,-.20),hr=D3((-.45,-.40,1.55),(-.55,-.72,1.32),c),hl=D3((.45,-.10,1.60),(.50,-.45,.55),d),curl=(.3+.1*math.sin(u*6),.4),spread=(.4,.3)); st=ss(1.2,1.6,u); A.pose(pos=(-.46-.06*st,.0,0),scale=1.10,yaw=1.05,mouth=(.10+.40*st,.45,-.6),lid=1,brow=(lp(.3,1.2,st),1.1),pupil=lp(.9,.5,st),gaze=(.1,lp(.75,.0,d)),head=(lp(-.30,-.02,d),0,.20+tr(u,.01)*st),hr=(-.30,-.10,.95),hl=(.18,lp(-.20,-.34,st),lp(.80,1.02,st)),curl=(.2,.2),spread=(.4,.4),shrug=.06*st); fl=1 if int(u*12)%17 not in(3,4,9) else .45; K.data.energy=62*fl; R.data.energy=95*(1.5-.5*fl); k=u/DUR[n]; aim(cam,(.02,-3.75+.55*k,1.46),(.02,0,1.36+.03*k),43,.03+.02*math.sin(u),focus=(0,-.1,1.5),f=5.6)
    if n=='09':
        T=Set(deck=None,seed=2); T.moon((-3,-4,7),1.2); ground(T); vines(T,(-5,5),3,8,n=26,top=9,lo=1.5,hi=5); bz=1.55
        for q in(-.35,.35): tube('br',[(-4,1.0+q,bz+.25),(0,1.0+q,bz-.02),(4,1.0+q,bz+.25)],.05,T.bam[0])
        for i in range(27): x=-3.4+.26*i; tube('pl',[(x,.60,bz+.02+.02*x*x),(x,1.40,bz+.02+.02*x*x)],.05,T.bam[i%3],ru=1,res=3)
        X=[(Person(k_),x,sc,yw) for k_,x,sc,yw in(('kaka',-1.22,.86,.25),('gmaa',-.40,.84,.05),('v1',.44,.90,-.1),('v2',1.26,.84,-.25))]; dawn(T); d=bpy.data.lights.new('sun','SUN'); d.color=(1,.84,.62); d.energy=3.2; d.angle=.05; o=link(bpy.data.objects.new('sun',d)); o.rotation_euler=V((-1.5,-2.0,2.4)).to_track_quat('Z','Y').to_euler(); light('k',(0,-3.5,-.6),(0,.6,.4),(1,.85,.66),90,1.5)
        def f(u):
            wk=ss(4.7,4.85,u)
            for i,(P,x,sc,yw) in enumerate(X): sw=.035*math.sin(u*1.3+i*.4); P.pose(pos=(x,.75,bz-.05),rot=(sw*.6,pi+sw,lp(yw,0,wk)),scale=sc,mouth=(0,lp(.62,.9,wk),lp(.3,1.7,wk)),lid=1,pupil=lp(.35,.28,wk),head=(.02,.06*(1-wk),0),gaze=(lp(.75*(1 if i<2 else -1),0,wk),lp(.6,.15,wk)),hr=(-.12,-.24,.92),hl=(.12,-.24,.94),curl=(.5,.5))
            a=ss(.6,2.4,u); k=u/DUR[n]; aim(cam,(.02,-5.0+.35*k,lp(1.1,.10,a)),(.02,.7,lp(3.0,.45,a)),39,.0,focus=(0,.7,.4),f=8)
    if n=='11':
        T=Set(deck=(-3,3,-2.5,2.6),huts=False,jungle=False); interior(T,wy=1.5,props=False); webs(5,x=(-2.2,2.2),y=(-.4,1.3),seed=9); U=Person('munni'); bk=mat('sk8',(0,0,0),1); n0=set(bpy.data.objects); legs8(U,(0,.80),1.0,-.28,bk); LG=[o for o in bpy.data.objects if o not in n0]
        d=bpy.data.lights.new('sp','SPOT'); d.color=(1,.74,.44); d.energy=1000; d.shadow_soft_size=.02; d.spot_size=1.35; o=link(bpy.data.objects.new('sp',d)); o.location=(.15,-3.9,.35); o.rotation_euler=(V(o.location)-V((0,1.4,1.75))).to_track_quat('Z','Y').to_euler(); light('r',(1.8,.8,2.2),(0,-.4,1.1),COOL,60,.5)
        def f(u):
            tk=talk('munni',u); z=ss(4.1,4.4,u); on=4.02<=u<4.45; d.energy=1000*(1.25 if on else .9*flk(u*.7)); [setattr(o_,'hide_render',not on) for o_ in LG]; w=ss(0,.45,u); U.pose(pos=(0,lp(-.75,-.55,w),.03*abs(math.sin(u*9))*(1-w)),scale=.80,mouth=(.03+.45*tk,lp(.55,.75,z)-.1*tk,lp(.8,1.6,z)),lid=blk(u,1.5),pupil=lp(.7,.4,z),gaze=(0,.03),head=(.02,.10+.14*math.sin(u*1.3)*(1-z)+.12*z,0),hr=(-.16,-.32,.86),hl=(.20,-.33,.92+.02*math.sin(u*2.5)),curl=(.6,1)); k=u/DUR[n]; aim(cam,(0,-4.25+.35*k,1.05),(0,.3,1.32+.04*k),40,0,focus=(0,-.7,1.1),f=8)
    return f
if __name__=='__main__':
    W=int(sys.argv[2]); spp=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else O
    for n in sys.argv[1].split(','):
        N=int(DUR[n]*FPS); os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(N) if sel=='all' else [int(float(x)*FPS) for x in sel.split(',')]; fr=[i for i in fr if i<N and not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        f=build(n); s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.cycles.samples=spp
        for i in fr:
            t=time.time(); f(i/FPS); bpy.context.view_layer.update(); s.cycles.seed=i; q=f'{out}/{n}/_t.png'; s.render.filepath=q; bpy.ops.render.render(write_still=True); grade(q); os.replace(q,f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
