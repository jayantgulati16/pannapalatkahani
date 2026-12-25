import kit; from rooms import *
import time
which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3])
def go(n):
    s.render.resolution_x=int(1080*SC); s.render.resolution_y=int(1920*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/c{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t),flush=True)
WARM=(1,.60,.28); COOL=(.42,.78,1)
def scared(P,**k): P.pose(**{**dict(lid=1,brow=(1,1),mouth=(.35,.5,-.4),shrug=.04),**k})
for n in which:
    kit.FOGD={'02':.020,'05':.036,'06':.036,'07':.030,'08':.010,'01':.050}.get(n,.045); s=reset(); cam=camera()
    if n=='01':   # hook: feet over the dark
        T=Set(deck=(-3.2,3.2,-.05,3.0)); T.moon((-2,-5,6),1.8); ground(T); vines(T,(-3,3),.6,2.6,n=14,top=5,lo=1.2,hi=3); T.lantern((.75,.45,1.75),36); clothesline(T,(-2.8,1.6,1.75),(2.8,1.8,1.75))
        B=Person('bittu'); scared(B,pos=(0,.02,-.52),scale=.88,hr=(-.36,-.10,.66),hl=(.36,-.10,.66),curl=(.7,.7),feet=((-.14,-.50,.02,.35),(.14,-.54,.10,.25)),head=(-.10,0,.05),gaze=(.1,-.25),lean=(.06,0,0)); [setattr(o,'hide_render',True) for o in B.cat.children]
        light('k',(-1.4,-2.0,.5),(0,-.1,.5),WARM,60,.7); light('u',(.8,-1.4,-2.0),(0,-.2,-.2),COOL,60,.8); light('gr',(1.5,-4,1),(.2,-1.4,-GH),COOL,420,1.5); aim(cam,(.55,-1.75,2.55),(-.02,-.42,-.12),29,.06,focus=(0,-.2,.4),f=5.6); go(n)
    if n=='02':   # village
        T=Set(deck=None,seed=2); T.moon(e=5.5); ground(T); vines(T,(-6,6),4,9,n=40,top=9,lo=.5,hi=5)
        for x,y,z in((-1.7,6.4,1.7),(1.9,6.6,1.9),(0,9,2.4)): T.lantern((x,y,z),90)
        for k,x,y,z in(('kaka',-4.7,6.1,-.3),('gmaa',4.6,6.7,.3)): P=Person(k); P.pose(pos=(x,y,z),scale=1.0,yaw=.3 if x<0 else -.3)
        light('fr',(0,-4,3),(0,7,0),COOL,1500,4); aim(cam,(0,-8.6,-2.2),(0,7,.10),23,0); go(n)
    if n=='03':   # Maa and the children, Papa's chappal on the wall
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T); pots(T,-1.55,1.05,n=3); L=T.lantern((-.95,.55,2.35),26); chappal(T,(.82,1.38,2.12),(pi/2,0,.25)); tube('nl',[(.82,1.36,2.32),(.82,1.5,2.32)],.012,mat('iro',(.05,.05,.05),.4,metal=.8))
        M=Person('maa'); M.pose(pos=(0,.35,0),scale=1.08,mouth=(.12,.55,.8),lid=.72,gaze=(-.25,-.35),head=(.12,.06,-.12),hr=(-.50,-.30,1.02),hl=(.52,-.30,.86),curl=(.15,.15),handR=(1.25,0,.1),handL=(1.25,0,-.1)); B=Person('bittu'); B.pose(pos=(-.56,-.12,0),scale=.80,yaw=.22,mouth=(.15,.4,-.2),lid=1,brow=(.5,.7),gaze=(.35,.45),head=(-.16,0,.10),curl=(1,.35)); U=Person('munni'); U.pose(pos=(.58,-.16,0),scale=.68,yaw=-.2,mouth=(0,.5,1),hl=(.14,-.33,.95),curl=(.4,1),gaze=(-.3,.4),head=(-.14,0,-.1))
        light('k',(-1.6,-2.8,2.2),(0,0,1.1),WARM,130,.8); light('f',(1.6,-2.8,1.6),(0,0,1.0),(1,.8,.65),40,1.2); light('w',(.8,-.2,2.75),(.82,1.4,2.1),WARM,16,.2); light('r',(2.1,.9,2.4),(0,0,1.3),COOL,60,.7); aim(cam,(.05,-4.5,1.42),(.05,0,1.16),41,0,focus=(0,0,1.3),f=4); go(n)
    if n=='04':   # Rassi Kaka
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=False); K=Person('kaka'); K.pose(pos=(0,.25,-.16),scale=1.08,lean=(.10,0,0),mouth=(0,.75,1.3),lid=.70,gaze=(0,.05),head=(.10,.10,0),hr=(-.17,-.46,.86),hl=(.17,-.46,.94),curl=(1.05,1.05),feet=((-.22,-.40,.15,0),(.22,-.42,.15,0)))
        loft('stool',[(0,.30,.26,0,.42),(.30,.27,.24,0,.42)],T.bam[1],n=40); rr=random.Random(3)
        for i in range(22):
            a=pi*(.02+.96*i/21); R=rr.uniform(2.6,3.6); tube('web',[(0,1.05,1.5),(R*.5*math.cos(a),1.2,1.5+R*.5*math.sin(a)-.05),(R*math.cos(a),1.38,1.5+R*math.sin(a))],.013,T.rope,ru=3,res=2)
        for q in range(1,7): R=.28*q+.12; tube('wc',[(R*math.cos(a)*(1+.05*(i%2)),1.12+R*.06,1.5+R*math.sin(a)*(1+.05*(i%2))) for i,a in enumerate([pi*(.02+.96*j/21) for j in range(22)])],.009,T.rope,ru=2,res=2)
        for x,y in((-.95,-.25),(.98,-.1),(-1.25,.5)):
            for q in range(6): tube('coil',[(x+(.26-.012*q)*math.cos(a),y+(.26-.012*q)*math.sin(a),.05+q*.055) for a in [2*pi*j/14 for j in range(14)]],.032,T.rope,cyc=True)
        h=K.root.matrix_world; tube('rp',[h@V((-.62,-.55,.10)),h@V((-.36,-.60,.55)),h@V((-.17,-.52,.80)),h@V((0,-.56,.86)),h@V((.17,-.52,.88)),h@V((.40,-.60,.52)),h@V((.70,-.60,.10))],.030,T.rope)
        T.lantern((-.95,-.5,1.95),16); light('k',(-1.3,-2.6,1.7),(0,0,1.5),WARM,60,.6); light('w',(1.5,.3,.3),(0,1.4,1.9),WARM,46,.4); lm=bpy.data.materials['lungi']; sphere('lap',None,(0,-.10,.40),lm,None,fn=lambda v:V((v.x*.40*(1+.10*max(0,-v.y)),v.y*.44,v.z*.24*(1+.10*math.sin(5*v.x)))),n=60); [tube('lc',[((.27-.014*q)*math.cos(a),-.16+(.22-.012*q)*math.sin(a),.66+q*.05) for a in [2*pi*j/14 for j in range(14)]],.030,T.rope,cyc=True) for q in range(3)]; light('r',(1.9,.6,2.6),(0,0,1.3),COOL,90,.6); aim(cam,(.1,-3.9,1.05),(0,.1,1.22),41,.0,focus=(0,-.1,1.4),f=4); go(n)
    if n=='05':   # the doll falls
        T=Set(deck=(-3.2,3.2,-.05,3.0)); T.moon((-2,-5,6),1.6); vines(T,(-3,3),.6,2.6,n=14,top=5.4,lo=1.8,hi=3.4); T.lantern((-.9,.5,2.0),40)
        U=Person('munni'); scared(U,pos=(.42,.18,0),scale=.72,lean=(.62,0,0),hr=(-.18,-.92,.42),hl=(.18,-.95,.38),curl=(.05,.05),spread=(.5,.5),head=(-.25,0,0),gaze=(0,-.3),mouth=(.75,.55,-.3)); W=U.doll; W.parent=None; W.scale=(1.15,)*3; W.location=(.42,-1.55,-.92); W.rotation_euler=(.5,.7,.3)
        B=Person('bittu'); scared(B,pos=(-.36,.16,0),scale=.88,lean=(.42,0,0),hr=(-.30,-.62,.62),hl=(.28,-.55,.62),head=(-.12,0,.12),gaze=(.35,-.35),mouth=(.5,.5,-.4),curl=(1,.2)); G=Person('gopi'); G.pose(pos=(1.24,.30,0),scale=.86,yaw=-.3,lean=(.25,0,0),head=(.0,0,-.2),gaze=(-.3,-.3),lid=.95,mouth=(.2,.7,.6),brow=(.6,.2),hr=(-.36,-.30,.78),hl=(.30,-.12,.62))
        light('k',(-1.4,-2.4,.4),(0,0,.7),WARM,95,.7); light('d',(1.2,-3.0,.2),(.4,-1.5,-.9),(1,.85,.7),22,.4); light('r',(1.8,1.6,2.8),(0,0,.8),COOL,90,.8); aim(cam,(.44,-4.2,-1.2),(.42,0,.42),32,.04,focus=(.3,-.4,.7),f=8); go(n)
    if n=='06':   # Gopi on the ground
        T=Set(deck=(-3.2,3.2,2.0,4.5),huts=False); ground(T); T.moon((-2,-3,8),1.8); G=Person('gopi'); G.pose(pos=(0,0,-GH),scale=.92,mouth=(.75,.85,1.0),lid=1,brow=(.7,.1),gaze=(0,.45),head=(-.55,.08,0),hr=(-.30,-.20,1.62),hl=(.42,-.30,.80),curl=(.9,.2),spread=(0,.4),lean=(-.08,0,0))
        U=Person('munni'); U.pose(pos=(0,60,-40)); d=U.doll; d.parent=None; bpy.context.view_layer.update(); d.location=G.hand[0].e.matrix_world@V((0,-.03,-.05)); d.scale=(.95,)*3; d.rotation_euler=(-.3,.2,.3); d.location.z+=.42*.95
        light('k',(-1.0,-1.5,-GH+3.6),(0,0,-GH+1),WARM,120,.6); light('r',(1.8,1.6,-GH+2.6),(0,0,-GH+1),COOL,120,.7); light('f',(.6,-2.4,-GH+1.2),(0,0,-GH+1),COOL,22,1); aim(cam,(.25,-1.75,-GH+3.95),(.02,.02,-GH+.98),34,-.06,focus=(0,-.1,-GH+1.4),f=5.6); go(n)
    if n=='07':   # everybody is staring
        T=Set(deck=(-3.4,3.4,.4,3.2)); T.moon((2,6,7),2.4); X=[('v2',-2.0,1.03),('kaka',-1.18,1.07),('maa',-.28,1.08),('gmaa',.62,1.05),('v1',1.55,1.14)]
        for k,x,sc in X: P=Person(k); P.pose(pos=(x,.62+.05*abs(x),0),scale=sc,yaw=-x*.12,mouth=(0,.80,1.45),lid=1,pupil=.55,gaze=(-x*.12,-.55),head=(.42,.10,0))
        G=Person('gopi'); G.pose(pos=(-.05,-2.0,-2.55),yaw=pi+.12,scale=.88,head=(-.34,0,0),hr=(-.30,-.1,.62),hl=(.30,-.1,.62)); 
        light('u',(0,-1.6,-1.2),(0,.7,1.0),(1,.50,.20),150,1.2); light('r',(2.4,2.8,3.4),(0,.6,1.2),COOL,260,1.2); light('g',(-1.4,-3.4,.6),(0,-2.0,-1.3),COOL,40,.6); aim(cam,(.16,-5.6,-1.75),(-.10,.6,.32),35,0,focus=(0,.5,1.3),f=8); go(n)
    if n=='08':   # morning, empty cot
        T=Set(deck=(-3,3,-2.5,1.6),huts=True); interior(T,win=(-.95,.35,1.05,2.05),props=False); e,q=cot(T,(-.35,.35,.62),top=3.0,yaw=pi/2-.12); m=mesh('qq',[(-.44+.088*i,-.55+.09*j,.07+.035*math.sin(i*1.7)*math.sin(j*1.3)+.03*math.sin(i*.9+j)) for j in range(14) for i in range(11)],[(j*11+i,j*11+i+1,j*11+i+12,j*11+i+11) for j in range(13) for i in range(10)],q,e,solid=.02,uvs=[(i/10,j/13) for j in range(14) for i in range(11)],sub=1); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.70,.10),e)
        G=Person('gopi'); G.pose(pos=(0,60,-40)); [(setattr(o,'parent',e)) for o in G.cap]; [setattr(o,'location',V((.02,.30,-.07))+(V((0,-.300,.235)) if o.name.startswith('cv') else V((0,.01,.02)))) for o in G.cap]
        M=Person('gmaa'); M.pose(pos=(.92,.30,0),scale=1.08,yaw=-.18,mouth=(0,.80,1.45),lid=.92,pupil=.7,head=(.03,.14,.05),hr=(-.09,-.29,.84),hl=(.10,-.30,.82)); pots(T,1.6,1.15,n=2,seed=5); dawn(T)
        d=bpy.data.lights.new('sun','SUN'); d.color=(1,.80,.55); d.energy=5; d.angle=.03; o=link(bpy.data.objects.new('sun',d)); o.rotation_euler=V((-1.1,2.6,1.7)).to_track_quat('Z','Y').to_euler(); light('k',(-1.4,-3,2.2),(.4,0,1.1),(1,.86,.70),120,1.4); aim(cam,(.12,-4.7,1.72),(.18,.2,1.12),38,0,focus=(.6,.2,1.3),f=5.6); go(n)
    if n=='09':   # awake
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=False,ce=6); e,q=cot(T,(0,0,.62),top=6); B=Person('bittu'); B.pose(pos=(0,-.98,.86),rot=(-pi/2,0,0),scale=.86,mouth=(.10,.35,-.5),lid=1,brow=(1.1,1),gaze=(.65,-.1),head=(0,0,.10),hr=(-.17,-.30,1.02),hl=(.17,-.30,1.02),curl=(1.05,1.05)); [setattr(o,'hide_render',True) for o in B.cat.children]; [setattr(o,'hide_render',True) for f in B.foot for o in f.children]
        g=lambda i,j: (-.60+.10*i,-1.05+.085*j,.64+.55*math.exp(-((i-6)/4.3)**4)*(1-.05*math.sin(j*.7))*min(1,.55+.12*j)+.018*math.sin(i*2.1+j*.8)+.012*math.sin(j*1.9)); mesh('qq',[g(i,j) for j in range(13) for i in range(13)],[(j*13+i,j*13+i+1,j*13+i+14,j*13+i+13) for j in range(12) for i in range(12)],q,None,solid=.03,uvs=[(i/12,j/12) for j in range(13) for i in range(13)],sub=2); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.42,.72),sc=1.15)
        light('u',(.9,.2,-.9),(0,.2,1),WARM,60,.3); light('k',(1.6,-.2,1.5),(0,.2,.9),WARM,26,.3); light('m',(-1.8,.8,3.0),(0,0,.8),COOL,120,.8); aim(cam,(.10,-.62,3.95),(.02,-.10,.7),40,.10,focus=(0,.2,1.15),f=4); go(n)
    if n=='10':   # through the gap in the floor
        T=Set(deck=None,huts=False,jungle=False); rr=random.Random(5); y=-1.6; i=0
        while y<1.6:
            r=.062
            if abs(y-.02)>.23: tube('sl',[(-2,y,0),(0,y+rr.uniform(-.01,.01),0),(2,y,0)],r,T.bam[i%3],res=6); tube('nd',[(rr.uniform(-.5,.5),y+r*1.04*math.cos(a),r*1.04*math.sin(a)) for a in [2*pi*q/8 for q in range(8)]],.007,T.bam[(i+1)%3],cyc=True) if 0 else None
            y+=.128; i+=1
        for sx in(-1,1): tube('brk',[(sx*2,.02,0),(sx*.50,.03,0),(sx*(.40),.02,-.01)],.062,T.bam[2],rad=[1,1,.7])
        P=Person('papa'); P.pose(pos=(0,-.25,-2.80),scale=1.12,lid=1,gaze=(0,.25),head=(-1.15,0,0),lean=(-.18,0,0),mouth=(.0,.1,-.1),brow=(.5,.6),hr=(-.42,-.52,1.30),curl=(1,.3)); P.lamp.data.energy=14; light('k',(-.5,-.9,-1.0),(0,0,-1.5),WARM,30,.3); light('m',(-1.2,-1.2,2.6),(0,0,0),COOL,60,.7); aim(cam,(.0,-.15,2.0),(0,.03,-.2),36,.16,focus=(0,0,-1.3),f=8); go(n)
    if n=='11':   # Shh
        T=Set(deck=(-3.2,3.2,1.2,3.6),huts=False,jungle=True); ground(T); P=Person('papa'); P.pose(pos=(0,0,-GH),scale=1.12,yaw=.05,mouth=(.0,.12,.0),hl=(.045,-.385,1.31),handL=(.10,pi,-.1),curl=(1,1.0),hr=(-.40,-.32,.90),lid=1,brow=(.7,.6),gaze=(0,.35),head=(-.26,0,0),shrug=.02); h=P.hand[1]; h.f[1].set([V((-.016,0,-.118)),V((-.016,-.004,-.170)),V((-.016,-.006,-.215)),V((-.016,-.006,-.250)),V((-.016,-.006,-.262)),V((-.016,-.006,-.268))],[1.05,1.05,1,.95,.7,.1]); P.lamp.data.energy=26
        light('r',(1.6,1.9,-GH+3.2),(0,0,-GH+1.4),COOL,190,.8); light('r2',(-1.8,1.6,-GH+2.6),(0,0,-GH+1.3),COOL,110,.7); light('k',(-.6,-2.2,-GH+.8),(0,0,-GH+1.6),(1,.55,.25),46,.5); aim(cam,(.16,-2.75,-GH+2.75),(.0,0,-GH+1.22),41,.03,focus=(0,-.25,-GH+1.6),f=4); go(n)
    if n=='12':   # behind you
        T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=False); e,q=cot(T,(0,-.75,.55),top=6,yaw=pi/2,L=2.3,W=.9); B=Person('bittu'); scared(B,pos=(-.24,-.62,.10),scale=.86,lean=(.55,0,0),hr=(-.32,-.56,.60),hl=(.32,-.56,.60),head=(-.52,0,0),gaze=(.75,.10),mouth=(.10,.40,-.6),curl=(1,1),pupil=.6); [setattr(o,'hide_render',True) for o in B.cat.children]
        M=Person('maa'); M.pose(pos=(.50,.50,.0),scale=1.36,yaw=-.05,mouth=(0,.95,1.7),lid=1,pupil=.45,brow=(.5,-.3),head=(.20,.34,-.06),gaze=(-.12,-.35))
        light('u',(-.5,-2.1,.15),(-.1,-.9,1.0),WARM,40,.35); light('mu',(.75,-.75,.75),(.5,.5,2.0),(1,.46,.17),17,.3); light('r',(1.9,1.2,2.5),(.3,.6,1.8),COOL,120,.6); light('r2',(-1.9,.8,2.3),(-.1,-.7,1.2),COOL,70,.6); aim(cam,(.04,-3.75,1.10),(.10,0,1.40),36,.03,focus=(-.1,-1.0,1.1),f=5.6); go(n)
