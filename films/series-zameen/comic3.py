"""Ep 26 zameen mat chhoona P3: 12 key frames. comic3.py <ids> <scale> <samples>"""
import kit; from comic2lib import *; from people import hairs
import time
WARM=(1,.60,.28); COOL=(.42,.78,1)
def cocoon(P,z0=0,z1=1.16,op=0):   # cloth + thread round a person's body, face free
    cl=mat('coc',(.50,.45,.36),.95,sheen=.4,var=((.27,.22,.15),4,.25),bump=('noise',18,.9,.02)); th=mat('cth',(.78,.76,.70),.6); rr=random.Random(4)
    loft('co',dense([(z0-.25,.05,.05,0,0),(z0-.05,.24,.22,0,0),(.35,.36,.32,0,0),(.75,.37,.32,0,0),(1.02,.33,.27,0,0),(z1,.17,.15,0,0)],10),cl,P.root,n=90,fold=lambda t,z:.03*math.sin(z*44+2*math.sin(t))+.03*math.sin(3*t+z*9),cap=False)
    S=[]
    for i in range(60):
        z=rr.uniform(.05,1.12); R=.385 if z<.9 else .385-(z-.9)*.72; ti=rr.uniform(-.16,.16); q=rr.choice((.5,.75,1.1)); P_=[V((R*1.02*math.cos(a),R*.90*math.sin(a),z+ti*math.cos(a+i))) for a in [2*pi*j/12 for j in range(13)]]; S.append((P_,[q]*13))
    hairs('ct',S,.008,th,P.root,res=2); [setattr(o,'hide_render',True) for o in P.body.children if o.name.split('.')[0] in('pallu','pb','mang','mp')]
    for a in P.arm+(P.slv or []): a.o.hide_render=True
    for h in P.hand: [setattr(o,'hide_render',True) for o in h.e.children]
    for b in P.ban: [setattr(t.o,'hide_render',True) for t in b]
def bundle(T,p,sc=1,h=1.75,top=3.4,seed=1,yaw=0):   # closed bundle hanging from the ceiling
    e=empty('bun',None,p); e.scale=(sc,)*3; e.rotation_euler=(0,0,yaw); cl=mat('coc2',(.47,.42,.34),.95,sheen=.4,var=((.24,.20,.14),4,.25),bump=('noise',18,.9,.02)); th=mat('cth2',(.78,.76,.70),.6); rr=random.Random(seed)
    K=[(0,.05),(.05,.22),(.40,.34),(.80,.36),(1.08,.30),(1.20,.24),(1.40,.33),(1.62,.30),(1.78,.10),(1.86,.05)]; loft('co',dense([(z,r,r*.86,.02*math.sin(z*4+seed),0) for z,r in K],10),cl,e,n=90,fold=lambda t,z:.035*math.sin(z*40+2*math.sin(t)+seed)+.03*math.sin(3*t+z*9))
    R=lambda z: np.interp(z,[q[0] for q in K],[q[1] for q in K]); S=[]
    for i in range(80):
        z=rr.uniform(.08,1.74); ti=rr.uniform(-.13,.13); q=rr.choice((.5,.75,1.1)); S.append(([V((float(R(min(1.8,max(.05,z+ti*math.cos(a+i)))))*1.05*math.cos(a)+.02*math.sin(z*4+seed),float(R(min(1.8,max(.05,z+ti*math.cos(a+i)))))*.92*math.sin(a),z+ti*math.cos(a+i))) for a in [2*pi*j/12 for j in range(13)]],[q]*13))
    hairs('ct',S,.008,th,e,res=2); tube('hg',[(0,0,1.80),(.01,0,2.2),(0,0,(top-p[2])/sc)],.024,T.rope,e); return e
def webs(n,x=(-2.4,2.4),y=(.2,1.45),z=(.2,3.0),seed=1,w=.0026):
    rr=random.Random(seed); S=[]; m=mat('wbt',(.80,.82,.80),.5)
    for i in range(n):
        c=V((rr.uniform(*x),rr.uniform(*y),rr.uniform(*z))); A=[]; k=rr.randint(7,11); R=rr.uniform(.35,.95); tl=rr.uniform(-.5,.5)
        for j in range(k): a=2*pi*j/k+rr.uniform(-.15,.15); q=R*rr.uniform(.75,1.2); A.append(V((math.cos(a),tl*math.cos(a),math.sin(a)))*q); S.append(([c,c+A[-1]*.5,c+A[-1]],[1,1,1]))
        for r in range(1,6): S.append(([c+A[j%k]*(r/5.5)*(1 if True else 1) for j in range(k+1)],[.7]*(k+1)))
    for i in range(n*4): a=V((rr.uniform(*x),rr.uniform(*y),rr.uniform(*z))); b=V((rr.uniform(*x),rr.uniform(*y),rr.uniform(*z))); S.append(([a,a.lerp(b,.5)-V((0,0,.06)),b],[1,1,1]))
    return hairs('webs',S,w,m,None,res=1,ru=2)
def key(par,loc,rot,sc=1):
    k=empty('key',par,loc); k.rotation_euler=rot; k.scale=(sc,)*3; ir=mat('kir',(.42,.30,.14),.35,metal=.9,var=((.20,.10,.05),20,.2)); tube('k1',[(.045*math.cos(a),0,.045*math.sin(a)) for a in [2*pi*j/12 for j in range(12)]],.011,ir,k,cyc=True); tube('k2',[(0,0,-.045),(0,0,-.20)],.011,ir,k,ru=1)
    for z in(-.155,-.19): tube('k3',[(0,0,z),(.045,0,z)],.010,ir,k,ru=1)
    return k
def door(T,x,y,w=1.0,h=1.95):
    wd=mat('dwd',(.20,.115,.055),.8,var=((.10,.055,.025),6,.25),bump=('noise',22,.9,.02)); ir=mat('dir',(.06,.055,.05),.45,metal=.8,var=((.16,.07,.03),14,.2)); e=empty('door',None,(x,y,0))
    def box(c,sz,m): X,Y,Z=[q/2 for q in sz]; o=mesh('bx',[(-X,-Y,-Z),(X,-Y,-Z),(X,Y,-Z),(-X,Y,-Z),(-X,-Y,Z),(X,-Y,Z),(X,Y,Z),(-X,Y,Z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,e,smooth=False); o.location=c; b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2; return o
    for i in range(5): box((-w/2+w*(i+.5)/5,0,h/2),(w/5-.012,.06,h),wd)
    for z in(.35,h-.35): box((0,-.05,z),(w-.06,.035,.11),wd)
    for sx in(-1,1): tube('fr',[(sx*(w/2+.06),-.01,0),(sx*(w/2+.06),-.01,h+.08)],.055,T.bam[0],e,ru=1)
    tube('fr',[(-w/2-.12,-.01,h+.06),(w/2+.12,-.01,h+.06)],.055,T.bam[1],e,ru=1); box((w/2-.16,-.075,h*.50),(.24,.03,.05),ir); box((w/2-.12,-.115,h*.50-.10),(.13,.06,.12),ir); tube('sh',[(w/2-.16,-.115,h*.50-.05),(w/2-.16,-.115,h*.50+.02),(w/2-.12,-.115,h*.50+.045),(w/2-.08,-.115,h*.50+.02),(w/2-.08,-.115,h*.50-.05)],.011,ir,e); return e
def store(seed=1,n=9): T=room(); webs(n,seed=seed); return T
if __name__=='__main__':
    which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3])
    def go(n):
        s.render.resolution_x=int(1080*SC); s.render.resolution_y=int(1920*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/e{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t),flush=True)
    for n in which:
        kit.FOGD={'09':.011}.get(n,.045); s=reset(); cam=camera()
        if n=='01':
            T=room(); door(T,.10,1.38); S=[]; rr=random.Random(5)
            for i in range(26): x=.10+rr.uniform(-.5,.5); z=rr.uniform(.05,2.0); S.append(([V((x,1.30,z)),V((x+rr.uniform(-.2,.2),1.22,z-.05)),V((x+rr.uniform(-.7,.7),1.33,z+rr.uniform(-.5,.5)))],[1,1,1]))
            hairs('dw',S,.0035,mat('wbt',(.80,.82,.80),.5),None,res=1); B=Person('bittu'); hide(B); B.pose(pos=(-.42,.10,0),scale=.90,yaw=pi-.95,mouth=(.12,.4,-.5),lid=1,brow=(1,1),gaze=(.4,.1),head=(-.10,0,-.55),hr=(-.36,-.20,.80),hl=(.20,-.42,1.02),curl=(.3,.3),shrug=.05)
            light('u',(.10,2.2,.12),(.1,.6,.10),(.35,.85,1),60,.5); light('k',(-1.8,-2.2,2.2),(0,.6,1.1),(1,.72,.42),85,.7); light('r',(1.9,.2,2.4),(0,.6,1.2),COOL,60,.6); aim(cam,(-.10,-3.3,1.35),(.0,.6,1.12),42,.03,focus=(-.3,.1,1.4),f=5.6); go(n)
        if n in('02','03'):
            T=room(win=(.75,1.75,1.15,2.10)); M=Person('maa'); M.pose(pos=(0,.45,-.36),scale=1.16,mouth=(.0,.62,.3),lid=1,lidl=1,pupil=.40,head=(.02,.05,.02) if n=='02' else (.02,.05,.0),gaze=(0,.05) if n=='02' else (-.62,-.42),hr=(-.20,-.30,.62),hl=(.20,-.30,.62),curl=(.5,.5)); k=key(M.body,(.0,-.285,.97),(0,0,.1),1.25); tube('kc',[(-.10,-.16,1.17),(-.05,-.24,1.10),(0,-.288,1.03),(.05,-.24,1.10),(.10,-.16,1.17)],.006,T.rope,M.body)
            d=bpy.data.lights.new('sun','SUN'); d.color=(1,.80,.55); d.energy=4; d.angle=.03; o=link(bpy.data.objects.new('sun',d)); o.rotation_euler=V((1.6,2.6,1.9)).to_track_quat('Z','Y').to_euler(); light('f',(-1.6,-2.8,1.8),(0,0,1),(1,.82,.62),70,1.2); light('r',(-1.9,1.0,2.4),(0,.4,1.4),COOL,60,.6)
            B=Person('bittu'); hide(B)
            if n=='02': B.pose(pos=(-.62,-.55,-.20),scale=.86,yaw=pi-.80,mouth=(.06,.35,-.5),lid=1,brow=(1,1),head=(-.04,0,-.25),gaze=(.2,0),hr=(-.24,-.10,.62),hl=(-.06,-.52,1.02),curl=(.5,.3),shrug=.06); aim(cam,(-.02,-3.55,1.38),(-.10,.2,1.06),43,0,focus=(0,.1,1.3),f=5.6)
            else:
                B.pose(pos=(0,60,-40)); h=B.hand[0]; bpy.context.view_layer.update(); W=k.matrix_world; h.e.parent=None; h.e.scale=(.92,)*3; kp=W@V((0,0,-.10)); h.e.location=kp+V((-.24,-.16,-.06)); h.e.rotation_mode='QUATERNION'; h.e.rotation_quaternion=(kp-h.e.location).to_track_quat('-Z','X'); h.curl(.42); ar=Tube('ar',4,.050,B.skin); p=h.e.location; ar.set([p,p+V((-.10,-.05,-.10)),p+V((-.35,-.15,-.42)),p+V((-.6,-.3,-.9))],[.85,.95,1.1,1.2]); aim(cam,(-.14,-2.15,1.22),(-.06,.2,1.06),44,-.04,focus=(-.05,.1,1.4),f=4)
            go(n)
        if n=='04':
            T=store(2,12); bundle(T,(-.44,.45,.80),1.0,seed=1); bundle(T,(.60,.55,1.30),.62,seed=3); B=Person('bittu'); hide(B); B.pose(pos=(.06,-1.75,-.62),scale=.86,yaw=pi,head=(-.16,0,.12),hr=(-.32,-.05,.70),hl=(.32,-.05,.70),shrug=.05)
            light('t',(.2,.9,3.4),(0,.4,1),(.55,.85,1),150,.4); light('b',(-1.9,-.6,2.2),(-.4,.4,1.2),COOL,60,.5); light('k',(.3,-3.4,1.6),(0,0,1),(1,.70,.40),46,.5); aim(cam,(.06,-4.5,1.25),(.04,.2,1.42),40,0,focus=(0,.4,1.4),f=8); go(n)
        if n=='05':
            T=store(4,8); b=bundle(T,(.30,.30,.45),1.0,seed=1); b.rotation_euler=(.03,.13,0); hm=mat('coc2b',(.47,.42,.34),.95,bump=('noise',18,.9,.02))
            for x,z in((.02,1.02),(.12,.92),(.20,1.03)): sphere('pr',None,(x,-.27+.06*abs(x),z),hm,b,fn=lambda v:V((v.x*.045,v.y*.085,v.z*.045)),n=18)
            sphere('pr',None,(.11,-.25,.86),hm,b,fn=lambda v:V((v.x*.12,v.y*.07,v.z*.10)),n=22); B=Person('bittu'); hide(B); B.pose(pos=(-.52,-.35,0),scale=.90,yaw=.65,mouth=(.35,.45,-.5),lid=1,brow=(1.2,1),pupil=.55,gaze=(.6,.0),head=(-.04,0,.12),hr=(-.22,-.36,1.04),hl=(.12,-.42,1.08),curl=(.15,.15),spread=(.4,.4),shrug=.07,lean=(-.10,0,0))
            light('t',(.5,.6,3.2),(.2,.2,1),(.55,.85,1),110,.4); light('k',(-1.3,-2.5,1.4),(0,0,1.2),(1,.66,.36),60,.5); light('r',(1.8,.9,1.8),(.2,.2,1.3),COOL,90,.5); aim(cam,(-.08,-3.35,1.28),(-.10,0,1.18),43,.04,focus=(-.3,-.3,1.3),f=4); go(n)
        if n in('06','07','10','12'):
            T=store(5,9)
            if n=='12': pass
            P=Person('maa'); x0=.32 if n in('07','12') else 0; P.pose(pos=(x0,.25,.28 if n!='06' else .0),scale=1.05,yaw=.08 if n!='07' else -.45,mouth=dict(zip(('06','07','10','12'),((.22,.42,-.5),(.30,.42,-.7),(.35,.45,-.6),(.45,.5,-.6))))[n],lid=.85 if n!='12' else 1,brow=(.8,1.1),gaze={'06':(-.05,-.05),'07':(-.35,-.35),'10':(.85,-.05),'12':(-.1,.1)}[n],head={'06':(-.03,.12,.04),'07':(.14,.05,-.05),'10':(.02,.04,.42),'12':(-.05,.05,0)}[n]); cocoon(P); tube('hang',[(x0,.42,1.3),(x0,.48,2.2),(x0,.42,3.4)],.022,T.rope)
            tm=mat('tear',(.75,.85,.9),.05,coat=1)
            for y in(0,1):
                for sx in(-1,1): z=-.13-.06*y; sphere('tr',(.012,.008,.020),(sx*.135,FY(.135,z)-.004,z),tm,P.hc,n=14)
            if n=='06': light('k',(-1.3,-2.2,2.3),(0,0,1.4),(1,.72,.45),70,.5); light('t',(.3,.8,3.2),(0,.2,1.5),(.55,.85,1),110,.4); light('r',(1.6,.9,2.0),(0,.2,1.5),COOL,60,.5); aim(cam,(.0,-2.6,1.55),(.0,.2,1.48),50,0,focus=(0,-.1,1.6),f=2.8)
            if n=='07': B=Person('bittu'); hide(B); B.pose(pos=(-.42,-.12,0),scale=.90,yaw=.75,mouth=(.20,.4,-.7),lid=1,brow=(1,1.1),gaze=(.65,.40),head=(-.20,0,.20),hr=(-.10,-.36,1.02),hl=(.26,-.40,1.05),curl=(.4,.3)); light('k',(-1.4,-2.6,1.7),(0,0,1.3),(1,.70,.42),82,.6); light('t',(.4,.8,3.2),(.1,.2,1.5),(.55,.85,1),110,.4); light('r',(1.8,.7,2.0),(.1,.2,1.5),COOL,70,.5); aim(cam,(.0,-3.5,1.48),(-.02,0,1.34),43,0,focus=(0,-.1,1.5),f=4)
            if n=='10': b=bundle(T,(.78,-.25,.80),.60,seed=3); b.rotation_euler=(0,.05,0); light('s',(1.5,-1.5,2.4),(.78,-.2,1.3),(.70,.90,1),60,.25); light('k',(-1.4,-2.4,1.6),(-.1,0,1.4),(1,.70,.42),52,.5); light('t',(-.3,.8,3.2),(0,.2,1.5),(.55,.85,1),80,.4); aim(cam,(.36,-3.4,1.45),(.36,0,1.36),45,-.02,focus=(.7,-.3,1.3),f=5.6)
            if n=='12':
                F=Person('maa'); F.pose(pos=(-.60,.95,.0),scale=1.20,yaw=.10,mouth=(.10,1.0,1.8),lid=1,pupil=.32,brow=(.5,-.4),head=(.10,.32,.06),gaze=(.15,-.12)); light('k',(1.3,-2.4,1.2),(.4,0,1.4),(1,.70,.42),46,.5); light('mu',(-.9,-.3,.35),(-.5,.9,1.9),(1,.32,.12),36,.3); light('t',(-.5,1.3,3.1),(-.4,.8,1.7),COOL,120,.4); light('r',(1.9,.8,2.1),(.3,.2,1.5),COOL,60,.5); aim(cam,(.0,-3.3,1.45),(-.06,.2,1.50),43,.04,focus=(-.1,.4,1.6),f=8)
            go(n)
        if n=='08':   # three years ago: face to face with herself
            T=room(); A=Person('maa'); A.pose(pos=(-.46,.0,0),scale=1.10,yaw=1.05,mouth=(.42,.45,-.6),lid=1,brow=(1.2,1.1),pupil=.6,head=(-.02,0,.20),hr=(-.30,-.10,.95),hl=(.18,-.34,1.02),curl=(.2,.2),spread=(.4,.4),shrug=.06); F=Person('fake'); F.pose(pos=(.50,.10,0),scale=1.10,yaw=-1.0,mouth=(.30,1.2,1.7),lid=1,brow=(.5,-.8),head=(.04,.10,-.20),hr=(-.55,-.72,1.32),hl=(.50,-.45,.55),curl=(.3,.4),spread=(.4,.3)); 
            for o in F.hc.children:
                if o.name.startswith('lh'): o.hide_render=True
            webs(4,x=(-2,2),y=(.7,1.4),seed=7); light('k',(-1.4,-2.6,1.4),(-.3,0,1.4),(1,.66,.36),62,.5); light('r',(1.9,-.3,2.2),(.4,0,1.5),(.35,.75,1),95,.5); light('t',(0,1.1,3.0),(0,0,1.5),COOL,70,.5); aim(cam,(.02,-3.55,1.46),(.02,0,1.36),43,.03,focus=(0,-.1,1.5),f=5.6); go(n)
        if n=='09':   # by day the village sleeps upside down
            T=Set(deck=None,seed=2); T.moon((-3,-4,7),1.2); ground(T); vines(T,(-5,5),3,8,n=26,top=9,lo=1.5,hi=5); bz=1.55
            for q in(-.35,.35): tube('br',[(-4,1.0+q,bz+.25),(0,1.0+q,bz-.02),(4,1.0+q,bz+.25)],.05,T.bam[0])
            for i in range(27): x=-3.4+.26*i; tube('pl',[(x,.60,bz+.02+.02*x*x),(x,1.40,bz+.02+.02*x*x)],.05,T.bam[i%3],ru=1,res=3)
            for k_,x,sc,yw in(('kaka',-1.22,.86,.25),('gmaa',-.40,.84,.05),('v1',.44,.90,-.1),('v2',1.26,.84,-.25)):
                P=Person(k_); P.pose(pos=(x,.75,bz-.05),rot=(0,pi,yw),scale=sc,mouth=(0,.75,1.2),lid=1,pupil=.35,head=(.02,.06,0),gaze=(0,0),hr=(-.12,-.24,.92),hl=(.12,-.24,.94),curl=(.5,.5))
            dawn(T); d=bpy.data.lights.new('sun','SUN'); d.color=(1,.84,.62); d.energy=3.2; d.angle=.05; o=link(bpy.data.objects.new('sun',d)); o.rotation_euler=V((-1.5,-2.0,2.4)).to_track_quat('Z','Y').to_euler(); light('k',(0,-3.5,-.6),(0,.6,.4),(1,.85,.66),90,1.5); aim(cam,(.02,-4.2,.10),(.02,.7,.52),36,.0,focus=(0,.7,.4),f=8); go(n)
        if n=='11':   # Munni in the doorway; eight legs in her shadow
            T=Set(deck=(-3,3,-2.5,2.6),huts=False,jungle=False); interior(T,wy=1.5,props=False); webs(5,x=(-2.2,2.2),y=(-.4,1.3),seed=9); U=Person('munni'); U.pose(pos=(.0,-.55,0),scale=.80,mouth=(.05,.65,1.2),lid=1,pupil=.5,gaze=(0,.03),head=(.02,.20,0),hr=(-.16,-.32,.86),hl=(.20,-.33,.92),curl=(.6,1)); bk=mat('sk8',(0,0,0),1); legs8(U,(0,.80),1.0,-.28,bk)
            d=bpy.data.lights.new('sp','SPOT'); d.color=(1,.74,.44); d.energy=1000; d.shadow_soft_size=.02; d.spot_size=1.35; o=link(bpy.data.objects.new('sp',d)); o.location=(.15,-3.9,.35); o.rotation_euler=(V(o.location)-V((0,1.4,1.75))).to_track_quat('Z','Y').to_euler(); light('r',(1.8,.8,2.2),(0,-.4,1.1),COOL,60,.5); aim(cam,(.0,-4.1,1.05),(.0,.3,1.36),40,.0,focus=(0,-.7,1.1),f=8); go(n)
