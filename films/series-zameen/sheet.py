import kit; from stilts import *
import time
which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3])
def go(n,W,H):
    s.render.resolution_x=int(W*SC); s.render.resolution_y=int(H*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t),flush=True)
def cocoon(P,z0=.0,z1=1.16):   # cloth and thread wound round a body
    cl=mat('coc',(.50,.45,.36),.95,sheen=.4,var=((.27,.22,.15),4,.25),bump=('noise',18,.9,.02)); th=mat('cth',(.75,.72,.66),.6); rr=random.Random(4)
    loft('co',dense([(z0-.25,.05,.05,0,0),(z0-.05,.24,.22,0,0),(.35,.36,.32,0,0),(.75,.37,.32,0,0),(1.02,.33,.27,0,0),(z1,.17,.15,0,0)],10),cl,P.root,n=90,fold=lambda t,z:.03*math.sin(z*44+2*math.sin(t))+.03*math.sin(3*t+z*9),cap=False)
    for i in range(60):
        z=rr.uniform(.05,1.12); R=.385 if z<.9 else .385-(z-.9)*.72; ti=rr.uniform(-.16,.16); tube('ct',[(R*1.02*math.cos(a),R*.90*math.sin(a),z+ti*math.cos(a+i)) for a in [2*pi*q/12 for q in range(12)]],rr.choice((.004,.006,.009)),th,P.root,cyc=True,res=2)
for n in which:
    s=reset(); cam=camera(); kit.FOGD={'family':.034,'gaon':.020}.get(n,.050)
    if n=='family':
        T=Set(); T.moon(e=2.0); T.lantern((.05,1.2,2.12),45); A={k:Person(k) for k in('papa','maa','bittu','munni')}
        T.moon((3,-6,5),.9); A['papa'].pose(pos=(-1.28,.10,0),yaw=.10,scale=1.12,hr=(-.36,-.30,.88),curl=(1,.35),mouth=(0,.42,.35),gaze=(.05,0),lid=.80,head=(0,0,.06)); A['maa'].pose(pos=(-.42,.12,0),yaw=.03,scale=1.05,mouth=(0,.5,.75),hr=(-.09,-.29,.84),hl=(.10,-.30,.82),lid=.85,head=(.02,.04,0))
        A['bittu'].pose(pos=(.48,-.02,0),yaw=-.05,scale=.88,mouth=(.28,.65,.8),hr=(-.33,-.30,.92),curl=(1,.35),lid=.95,brow=(.3,0),head=(0,-.05,0)); A['munni'].pose(pos=(1.27,-.10,0),yaw=-.12,scale=.72,mouth=(0,.5,1.0),hl=(.28,-.24,.80),curl=(.35,1),lid=.92,head=(.0,.08,0))
        light('k',(-2.2,-4.2,3.0),(0,0,1),(1,.80,.60),330,1.6); light('r',(2.8,2.6,3.2),(0,0,1.2),(.45,.78,1),230,1.2); light('r2',(-3,2.4,2.6),(-.5,0,1.2),(.45,.78,1),130,1.0)
        aim(cam,(.0,-6.0,1.35),(.0,0,.95),66,0,focus=(0,-.1,1.2),f=5.6); go(n,1500,1050)
    if n=='bittu':
        T=Set(); T.moon(); P=Person('bittu'); P.pose(scale=.88,yaw=.12,mouth=(.30,.55,-.2),hr=(-.30,-.34,1.0),hl=(.10,-.34,1.0),curl=(1,.6),lid=1,brow=(.8,.8),gaze=(.35,-.25),head=(.02,.06,.10),shrug=.03); light('k',(-1.2,-2.4,2.2),(0,0,1.2),(1,.72,.46),75,.9); light('r',(1.4,1.6,2.2),(0,0,1.2),(.45,.80,1),110,.8)
        aim(cam,(.10,-3.1,1.25),(.0,0,1.20),62,0,focus=(0,-.25,1.3),f=2.8); go(n,900,1000)
    if n=='munni':
        T=Set(); T.moon(); P=Person('munni'); P.pose(scale=.72,yaw=-.10,mouth=(.0,.55,1.1),hl=(.16,-.34,.98),hr=(-.14,-.33,.92),curl=(.6,1),lid=.95,gaze=(0,.02),head=(.0,.12,-.05)); light('k',(-1.2,-2.4,1.9),(0,0,1.0),(1,.76,.5),70,.9); light('r',(1.4,1.6,2.0),(0,0,1.0),(.45,.80,1),110,.8)
        aim(cam,(-.05,-2.75,1.02),(.0,0,.97),62,0,focus=(0,-.22,1.05),f=2.8); go(n,900,1000)
    if n=='maa':
        T=Set(huts=False,jungle=False); P=Person('maa'); P.pose(scale=1.05,yaw=.08,mouth=(.26,.45,-.7),lid=.82,brow=(.7,1.0),gaze=(-.1,.05),head=(-.03,.12,.04)); cocoon(P); [setattr(o,'hide_render',True) for o in P.body.children if o.name.split('.')[0] in('pallu','pb','mang','mp')]; wm=mat('wl',(.20,.14,.07),.9,checker=((.155,.105,.05),24,'Object'),bump=('noise',30,.7,.015)); mesh('w',[(-5,1.5,-1),(5,1.5,-1),(5,1.5,5),(-5,1.5,5)],[(0,1,2,3)],wm)
        t_=T.rope; tube('hang',[(0,.16,1.0),(0,.26,2.2),(0,.2,3.4)],.022,t_)
        for q in range(34): rr=random.Random(q); a=rr.uniform(-2.4,2.4); p0=V((rr.uniform(-.3,.3),.15,rr.uniform(.4,1.15))); p1=V((a,1.45,rr.uniform(.2,3.3))); tube('wb',[p0,p0.lerp(p1,.5)-V((0,0,.05)),p1],.0024,mat('wt',(.75,.75,.72),.5),res=1)
        for y in(0,1): tears=[sphere('tr',(.011,.008,.019),(sx*.135,-.318,-.115-.05*y),mat('tear',(.75,.85,.9),.05,coat=1),P.hc,n=14) for sx in(-1,1)]
        light('k',(-1.3,-2.2,2.5),(0,0,1.4),(1,.66,.36),62,.6); light('r',(1.5,.9,2.4),(0,0,1.3),(.45,.80,1),70,.6)
        aim(cam,(.0,-3.5,1.32),(.0,0,1.28),62,0,focus=(0,-.25,1.6),f=2.8); go(n,900,1000)
    if n=='papa':
        T=Set(deck=None,huts=False); P=Person('papa'); P.pose(pos=(0,0,-GH),scale=1.12,yaw=.05,mouth=(.0,.12,.0),hl=(.045,-.375,1.31),handL=(.10,pi,-.1),curl=(1,1.0),hr=(-.36,-.32,.90),lid=.86,brow=(.5,.7),gaze=(0,.35),head=(-.22,0,0),shrug=.02); h=P.hand[1]; f=h.f[1]; f.set([V((-.016,0,-.118)),V((-.016,-.004,-.170)),V((-.016,-.006,-.215)),V((-.016,-.006,-.250)),V((-.016,-.006,-.262)),V((-.016,-.006,-.268))],[1.05,1.05,1,.95,.7,.1]); P.lamp.data.energy=20
        for x,y in((-1.9,1.2),(1.7,.9),(-1.2,3.6),(2.6,3.4)): tube('po',[(x,y,-GH-.2),(x,y,3)],.10,T.bam[0],ru=1); T.lash((x,y,-GH+1.7),.12)
        light('r',(1.6,1.9,-GH+3.2),(0,0,-GH+1.4),(.45,.80,1),190,.8); light('r2',(-1.8,1.6,-GH+2.6),(0,0,-GH+1.3),(.45,.80,1),110,.7); light('k',(-.6,-2.2,-GH+.8),(0,0,-GH+1.6),(1,.55,.25),32,.5)
        aim(cam,(.12,-3.3,-GH+2.05),(.0,0,-GH+1.36),52,0,focus=(0,-.25,-GH+1.6),f=2.8); go(n,900,1000)
    if n=='fake':
        CE=2.75; T=Set(deck=(-3,3,-2.5,2.6),huts=False,jungle=False); wm=mat('wl',(.22,.15,.075),.9,checker=((.17,.115,.055),24,'Object'),bump=('noise',30,.7,.015)); mesh('w',[(-4,2.4,-1),(4,2.4,-1),(4,2.4,5),(-4,2.4,5)],[(0,1,2,3)],wm)
        for i in range(9): y=-2.2+i*.55; tube('cb',[(-3.4,y,CE+.09),(3.4,y,CE+.09)],.085,T.bam[i%3],ru=1)
        mesh('ce',[(-4,-3,CE+.18),(4,-3,CE+.18),(4,3,CE+.18),(-4,3,CE+.18)],[(3,2,1,0)],mat('cem',(.15,.105,.05),.95,bump=('noise',30,1,.03)))
        F=Person('fake'); F.pose(pos=(.25,.55,CE),rot=(0,pi,0),scale=1.0,hip=-.02,lean=(.95,0,0),head=(-.98,0,-.12),lid=1,mouth=(.55,1.5,1.9),brow=(.5,-.9),hr=(-.98,-.62,.06),hl=(.95,-.95,.06),handR=(1.45,0,-.5),handL=(1.45,0,.5),curl=(.25,.25),spread=(.55,.55),poleR=(-.7,.25,1.2),poleL=(.7,.25,1.2))
        B=Person('bittu'); B.pose(pos=(-.50,-.72,-.02),yaw=pi-.75,scale=.78,head=(-.60,0,0),lid=1,brow=(1,1),mouth=(.5,.5,-.4),hr=(-.42,-.05,1.20),hl=(.42,-.05,1.15),curl=(.2,.2),shrug=.05)
        light('k',(1.5,-2.3,.35),(.2,.2,CE-.8),(1,.55,.24),120,.4); light('r',(2.2,1.9,1.9),(0,.6,CE-.6),(.40,.78,1),100,.6); light('b',(1.1,-3.2,2.2),(-.5,-1.0,1.0),(.45,.78,1),24,.6)
        aim(cam,(.42,-4.4,1.05),(-.02,.2,1.56),40,.04,focus=(0,.2,CE-.8),f=5.6); go(n,900,1300)
    if n=='face':
        T=Set(deck=None,huts=False,jungle=False); F=Person('fake'); F.pose(rot=(0,pi,0),pos=(0,0,3),scale=1,head=(-.05,.08,.0),lid=1,mouth=(.50,1.5,1.9),brow=(.5,-.9),hr=(-.6,-.1,.5),hl=(.6,-.1,.5)); light('k',(-.9,-1.8,.6),(0,0,1.5),(1,.52,.22),40,.4); light('r',(1.3,.9,1.7),(0,0,1.5),(.35,.75,1),80,.5)
        aim(cam,(0,-2.9,1.20),(0,0,1.27),66,.03,focus=(0,-.28,1.45),f=2.8); go(n,900,1000)
    if n=='shadow':
        T=Set(deck=(-3,3,-2.5,2.6),huts=False,jungle=False); wm=mat('wl',(.50,.36,.20),.9,checker=((.44,.31,.165),24,'Object'),bump=('noise',30,.5,.01)); mesh('w',[(-4,1.15,-1),(4,1.15,-1),(4,1.15,5),(-4,1.15,5)],[(0,1,2,3)],wm)
        P=Person('munni'); P.pose(pos=(0,0,0),scale=.72,yaw=0,mouth=(0,.6,1.25),hl=(.20,-.33,.92),hr=(-.16,-.32,.86),curl=(.6,1),lid=1,gaze=(0,.03),head=(.02,.16,0)); bk=mat('sk',(0,0,0),1)
        for sx in(-1,1):
            for q,(a,l) in enumerate(((1.05,1.0),(.45,1.12),(-.15,1.08),(-.65,.95))):
                b=V((sx*.10,.22,.66)); el=b+V((sx*math.cos(a+.55)*.52*l,0,math.sin(a+.55)*.52*l)); tp=el+V((sx*math.cos(a-.75)*.66*l,0,math.sin(a-.75)*.66*l)); o=tube('sl',[b,b.lerp(el,.6)+V((0,0,.03)),el,el.lerp(tp,.55),tp],.040,bk,rad=[1.1,.8,.9,.55,.12]).o; o.visible_camera=o.visible_diffuse=o.visible_glossy=False
        d=bpy.data.lights.new('sp','SPOT'); d.color=(1,.62,.30); d.energy=420; d.shadow_soft_size=.02; d.spot_size=1.5; o=link(bpy.data.objects.new('sp',d)); o.location=(-.15,-3.0,.35); o.rotation_euler=(V(o.location)-V((.05,.3,1.05))).to_track_quat('Z','Y').to_euler()
        light('r',(1.7,.7,2.0),(0,0,1.0),(.45,.80,1),26,.6); aim(cam,(.0,-4.3,1.12),(.04,.3,1.22),52,0,focus=(0,-.2,1.0),f=5.6); go(n,900,1300)
    if n=='gaon':
        T=Set(deck=None); T.moon(e=3.2); 
        for x in(-2.6,2.7): T.lantern((x,6.2,1.6),40)
        P=Person('papa'); P.pose(pos=(.3,5.2,-GH),scale=1.12,yaw=-.1,hr=(-.36,-.30,.88),curl=(1,.35),head=(-.35,0,0),lid=1); P.lamp.data.energy=70
        aim(cam,(.2,-5.2,-1.5),(.0,7,-.15),34,0); go(n,1500,900)
