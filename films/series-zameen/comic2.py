"""Ep 25 zameen mat chhoona P2: 12 key frames. comic2.py <ids> <scale> <samples>"""
import kit; from rooms import *
import time
which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3]); WARM=(1,.60,.28); COOL=(.42,.78,1)
def go(n):
    s.render.resolution_x=int(1080*SC); s.render.resolution_y=int(1920*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/d{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t),flush=True)
def hide(P): [setattr(o,'hide_render',True) for o in P.cat.children]
def room(ce=3.0,props=False,**k): T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=props,ce=ce,**k); return T
def lying(B,**k): B.pose(**{**dict(pos=(0,-.98,.86),rot=(-pi/2,0,0),scale=.86,hr=(-.17,-.30,1.02),hl=(.17,-.30,1.02),curl=(1.05,1.05)),**k}); [setattr(o,'hide_render',True) for f in B.foot for o in f.children]
def quilt(q):
    g=lambda i,j: (-.60+.10*i,-1.05+.085*j,.64+.55*math.exp(-((i-6)/4.3)**4)*(1-.05*math.sin(j*.7))*min(1,.55+.12*j)+.018*math.sin(i*2.1+j*.8)+.012*math.sin(j*1.9)); mesh('qq',[g(i,j) for j in range(13) for i in range(13)],[(j*13+i,j*13+i+1,j*13+i+14,j*13+i+13) for j in range(12) for i in range(12)],q,None,solid=.03,uvs=[(i/12,j/12) for j in range(13) for i in range(13)],sub=2); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.42,.72),sc=1.15)
def legs8(P,b,sc,y,m,cam=False):   # the eight legs exist only as a shadow
    for sx in(-1,1):
        for a,l in((1.05,1.0),(.45,1.12),(-.15,1.08),(-.65,.95)):
            l*=sc; p=V((b[0]+sx*.10,y,b[1])); el=p+V((sx*math.cos(a+.55)*.52*l,0,math.sin(a+.55)*.52*l)); tp=el+V((sx*math.cos(a-.75)*.66*l,0,math.sin(a-.75)*.66*l)); o=tube('sl',[p,p.lerp(el,.6)+V((0,0,.03)),el,el.lerp(tp,.55),tp],.040*sc,m,rad=[1.1,.8,.9,.55,.12]).o; o.visible_camera=o.visible_diffuse=o.visible_glossy=False
def bowl(T,p,food=True):
    m=mat('bw',(.45,.27,.10),.35,metal=.85); e=empty('bw',None,p); loft('bwl',dense([(0,.05,.05,0,0),(.02,.12,.12,0,0),(.07,.17,.17,0,0)],5),m,e,n=36,cap=False,solid=.008)
    if food: rc=mat('rice',(.75,.70,.58),.8,bump=('noise',60,1,.02)); sphere('rc',None,(0,0,.045),rc,e,fn=lambda v:V((v.x*.13,v.y*.13,max(0,v.z)*.075*(1+.2*noise.noise(v*6)))),n=36)
    return e
for n in which:
    kit.FOGD={'03':.036,'12':.008}.get(n,.045); s=reset(); cam=camera()
    if n=='01':   # her face, far too close
        T=room(); M=Person('maa'); M.pose(pos=(.10,.10,0),scale=1.36,mouth=(.10,1.0,1.7),lid=1,pupil=.36,brow=(.5,-.3),head=(.16,.30,-.08),gaze=(-.25,-.30)); B=Person('bittu'); hide(B); B.pose(pos=(-.40,-1.02,.34),scale=.86,yaw=pi-.55,head=(-.32,0,-.10),shrug=.06,lid=1)
        light('k',(-1.3,-2.0,.9),(0,0,1.8),(1,.50,.20),52,.35); light('r',(1.9,1.1,2.6),(0,.1,1.9),COOL,130,.6); light('b',(-1.9,-1.4,2.2),(-.5,-1,1.6),COOL,40,.5); aim(cam,(.18,-2.35,1.62),(.02,0,1.80),40,.05,focus=(.1,-.3,2.0),f=2.8); go(n)
    if n=='02':   # good boy: hand on his head
        T=room(); M=Person('maa'); M.pose(pos=(.42,.38,0),scale=1.30,yaw=-.15,mouth=(.0,.9,1.3),lid=.75,pupil=.5,head=(.24,.22,-.25),gaze=(-.35,-.5),hr=(-.40,-.52,1.02),curl=(.25,.35),handR=(1.35,0,.2)); B=Person('bittu'); B.pose(pos=(-.22,-.42,0),scale=.86,mouth=(.0,.35,-.8),lid=1,brow=(1,1),gaze=(.75,.45),head=(.02,0,.06),shrug=.06,hr=(-.10,-.30,.86),hl=(.12,-.30,.84),curl=(1,1)); hide(B)
        light('k',(-1.5,-2.6,1.5),(0,0,1.2),WARM,90,.6); light('r',(1.9,1.1,2.5),(.2,.2,1.5),COOL,120,.6); aim(cam,(.05,-3.8,1.35),(.06,0,1.24),40,-.02,focus=(-.2,-.6,1.3),f=4); go(n)
    if n=='03':   # the note on the stone, Papa is gone
        T=room(ce=6); e,q=cot(T,(0,0,.62),top=6); st=mat('stn',(.16,.16,.155),.85,var=((.07,.08,.075),6,.25),bump=('noise',20,.8,.02)); B=Person('bittu'); hide(B); B.pose(pos=(0,60,-40))
        sphere('stone',None,(-.02,-.16,.73),st,fn=lambda v:V((v.x*.17,v.y*.13,v.z*.10))*(1+.25*noise.noise(v*1.7)),n=40); tube('sr',[(-.02+.175*math.cos(a),-.16+.02,.73+.108*math.sin(a)) for a in [2*pi*j/14 for j in range(14)]],.008,T.rope,cyc=True)
        g=pic('note','/home/claude/b3d/tex/note.png',.78,.52,rough=.9,emit=.04,fog=False); g.location=(.02,.14,.70); g.rotation_euler=(-pi/2+.0,0,0); g.rotation_euler=(-pi/2+pi,0,0) if False else (0,0,0)
        g.rotation_mode='XYZ'; g.rotation_euler=(-pi/2,0,.10)
        for i,sx in enumerate((-1,1)):
            h=B.hand[i]; h.e.parent=None; h.e.scale=(1.05,)*3; h.e.location=(sx*.50,-.32,.80); h.e.rotation_mode='XYZ'; h.e.rotation_euler=(pi/2+.25,0,-sx*(.75) ) ; h.curl(.35)
        light('u',(.7,.6,-.7),(0,.1,.7),WARM,50,.3); light('k',(-1.0,-1.0,2.2),(0,0,.7),WARM,40,.3); light('m',(1.6,.9,3.0),(0,0,.7),COOL,70,.7); aim(cam,(.02,-.62,2.55),(.02,-.02,.68),50,.06,focus=(0,.12,.72),f=5.6); go(n)
    if n=='04':   # dinner: three bowls for two mouths
        T=room(props=True); L=T.lantern((0,.55,2.30),34); pots(T,-1.6,1.05,n=3); mt=weave(mat('matt',(.42,.17,.06),.9,checker=((.60,.44,.20),9,'UV'),bump=('noise',30,.5,.01)),(140,140)); mesh('mat',[(-1.35,-1.1,.012),(1.35,-1.1,.012),(1.35,.55,.012),(-1.35,.55,.012)],[(0,1,2,3)],mt,uvs=[(0,0),(1,0),(1,.6),(0,.6)],solid=.01)
        sit=dict(feet=((-.20,-.34,.40,.6),(.20,-.34,.40,.6))); M=Person('maa'); M.pose(pos=(0,.35,-.34),scale=1.12,mouth=(0,.75,1.2),lid=.9,pupil=.55,head=(.12,.10,0),gaze=(-.35,-.15),hr=(-.12,-.34,.80),hl=(.12,-.34,.80)); B=Person('bittu'); hide(B); B.pose(pos=(-.80,-.30,-.32),scale=.84,yaw=.65,mouth=(.18,.4,-.3),lid=1,brow=(.5,.8),gaze=(.55,.25),head=(-.10,0,.25),hr=(-.20,-.42,.72),hl=(.16,-.42,.70),curl=(.8,.8),**sit); U=Person('munni'); [setattr(o,'hide_render',True) for o in U.doll.children]; U.pose(pos=(.80,-.30,-.24),scale=.70,yaw=-.65,mouth=(0,.4,.2),lid=.8,gaze=(-.5,-.4),head=(.12,0,-.1),hr=(-.16,-.40,.74),hl=(.16,-.40,.74),curl=(.8,.8),**sit)
        bowl(T,(-.36,-.62,.03)); bowl(T,(.36,-.62,.03)); bowl(T,(0,-.38,.03),False)
        light('k',(-1.6,-3.0,2.0),(0,0,.8),WARM,85,.8); light('f',(1.6,-2.8,1.4),(0,0,.8),(1,.8,.65),28,1.2); light('r',(2.1,.9,2.4),(0,0,1.1),COOL,60,.7); aim(cam,(0,-4.3,1.75),(0,0,.98),40,0,focus=(0,0,1.2),f=5.6); go(n)
    if n=='05':   # Munni knows
        T=room(); U=Person('munni'); [setattr(o,'hide_render',True) for o in U.doll.children]; U.pose(pos=(.34,-.05,0),scale=.80,yaw=-.75,mouth=(.10,.35,.1),lid=.72,pupil=.6,gaze=(-.25,.05),head=(-.02,.10,-.30),hr=(-.10,-.40,1.22),hl=(.20,-.22,.70),curl=(.3,.4),handR=(.2,pi,.5)); B=Person('bittu'); hide(B); B.pose(pos=(-.40,.02,0),scale=.88,yaw=.20,mouth=(.10,.4,-.5),lid=1,brow=(.9,.8),gaze=(.70,-.15),head=(.10,.12,.10),shrug=.03)
        light('k',(-1.4,-2.4,1.5),(0,0,1.1),WARM,72,.5); light('r',(1.8,1.1,2.2),(.2,0,1.1),COOL,110,.6); aim(cam,(.02,-3.05,1.22),(.0,0,1.14),46,.03,focus=(.2,-.3,1.1),f=2.8); go(n)
    if n=='06':   # pretending to sleep, one eye open
        T=room(ce=6); e,q=cot(T,(0,0,.62),top=6); quilt(q); B=Person('bittu'); hide(B); lying(B,mouth=(0,.35,-.4),lid=0,brow=(.6,.8),gaze=(.75,.1),head=(0,0,.22)); up=B.eyes[1][2]; up.rotation_euler=(math.radians(20-78*.62),0,0); B.eyes[1][3].rotation_euler=(math.radians(-12+58*.6),0,0)
        for o in B.eyes[0][2].parent.children: 
            if o.name.startswith('gl'): o.hide_render=True
        light('m',(-1.8,.8,3.0),(0,0,.9),COOL,150,.8); light('k',(1.6,-.3,1.7),(0,.2,1.0),WARM,18,.3); aim(cam,(.12,-.25,3.15),(.02,.03,.90),45,.10,focus=(.1,.1,1.25),f=2.8); go(n)
    if n=='07':   # her cot is empty and still swinging
        T=room(win=(.35,1.55,1.15,2.10)); T.moon((3,6,5),3.0); mn=sphere('mo',(1.1,1.1,1.1),(3.0,14,4.7),emis('mom',(.75,.92,1),1.6),n=40); mn.visible_shadow=False; e,q=cot(T,(.25,.25,.70),top=3.0,yaw=pi/2-.10); e.rotation_euler=(.10,0,pi/2-.10); mesh('qq',[(-.44+.088*i,-.55+.09*j,.07+.035*math.sin(i*1.7)*math.sin(j*1.3)+.05*math.exp(-((i-8)/2)**2)) for j in range(14) for i in range(11)],[(j*11+i,j*11+i+1,j*11+i+12,j*11+i+11) for j in range(13) for i in range(10)],q,e,solid=.02,uvs=[(i/10,j/13) for j in range(14) for i in range(11)],sub=1); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.62,.10),e)
        gl=mat('bgl',(.55,.015,.02),.3); gd=mat('bgd',(.85,.55,.16),.3,metal=.9)
        for i in range(5): tube('bn',[(.05+.05*i+.075*math.cos(a),-.55-.03*i+.075*math.sin(a),.012+.012*i) for a in [2*pi*j/12 for j in range(12)]],.0095,(gl,gd)[i%2],cyc=True)
        light('m',(2.2,1.3,2.6),(.2,.2,.8),COOL,150,.5); light('k',(-1.8,-2.2,.9),(.2,.2,.7),WARM,22,.4); light('t',(0,-1.5,2.5),(.2,-.4,0),COOL,40,.5); aim(cam,(-.35,-4.0,1.55),(.15,.1,.98),40,-.05,focus=(.2,0,.8),f=4); go(n)
    if n=='08':   # the drop
        T=room(ce=6); e,q=cot(T,(0,0,.62),top=6); quilt(q); B=Person('bittu'); hide(B); lying(B,mouth=(.05,.3,-.6),lid=.85,brow=(1,1),gaze=(.45,-.35),head=(0,0,-.05)); dm=mat('drop',(.72,.78,.74),.05,coat=1); bpy.context.view_layer.update()
        c=B.hc.matrix_world; x,z=.185,-.095; p=c@V((x,FY(x,z)-.012,z)); sphere('dr',None,p,dm,fn=lambda v:V((v.x*.042,v.y*.036,v.z*.020)),n=24)
        for i,(a,l) in enumerate(((.3,.05),(1.4,.06),(2.6,.045),(3.8,.055),(5.1,.05))): sphere('ds',(.006,.006,.006),p+V((math.cos(a)*l,math.sin(a)*l,.030+.01*i%2)),dm,n=10)
        sphere('df',None,p+V((-.02,.03,.42)),dm,fn=lambda v:V((v.x*.030*(1-.5*max(0,v.z)),v.y*.030*(1-.5*max(0,v.z)),v.z*.048)),n=24); tube('th',[p+V((-.02,.03,.45)),p+V((-.02,.03,3))],.0022,mat('silk',(.85,.88,.85),.3),res=1,ru=1)
        light('m',(-1.4,.9,2.8),(0,0,.9),COOL,130,.6); light('k',(1.3,-.4,1.7),(0,.1,1.0),WARM,20,.25); aim(cam,(.14,-.28,2.72),(.03,.02,1.0),46,.10,focus=p,f=4); go(n)
    if n=='09':   # sticky thread between his fingers
        T=room(ce=6); e,q=cot(T,(0,0,.62),top=6); quilt(q); B=Person('bittu'); hide(B); lying(B,mouth=(.16,.4,-.5),lid=1,brow=(1.1,1),gaze=(-.75,.10),head=(0,0,-.16),hr=(-.44,-.40,1.42),handR=(.15,pi,.35),curl=(.28,1.05),spread=(.55,0),pupil=.6); W=B.root.matrix_world; h=B.hand[0].e.matrix_world; sk=mat('silk',(.86,.90,.87),.2,coat=1)
        for i in range(4):
            for j in range(3): a=h@V((-.047+.031*i,-.10-.01*j,-.185-.02*j)); b=h@V((-.047+.031*((i+1+j)%4),-.13,-.15)); tube('sk',[a,a.lerp(b,.5)+V((0,0,.03)),b],.0028,sk,res=1)
        for i in range(5): a=h@V((-.05+.025*i,-.05,-.20)); tube('sk',[a,a+V((.02*(i-2),.05,.5)),a+V((.03*(i-2),.08,2.6))],.0026,sk,res=1,ru=4)
        light('m',(-1.6,.8,2.8),(0,0,1.1),COOL,150,.6); light('k',(1.4,-.5,1.9),(0,.1,1.2),WARM,30,.3); aim(cam,(.02,-.30,3.25),(-.12,.10,1.05),44,.08,focus=h@V((0,0,-.12)),f=4); go(n)
    if n in('10','11'):
        CE=3.05; T=room(ce=CE); F=Person('fake')
        if n=='10':
            F.pose(pos=(.18,.45,CE),rot=(0,pi,0),scale=1.0,hip=-.02,lean=(.95,0,0),head=(-.98,0,-.12),lid=1,mouth=(.45,1.5,1.9),brow=(.5,-.9),hr=(-.98,-.62,.06),hl=(.95,-.95,.06),handR=(1.45,0,-.5),handL=(1.45,0,.5),curl=(.25,.25),spread=(.55,.55),poleR=(-.7,.25,1.2),poleL=(.7,.25,1.2)); e,q=cot(T,(0,-.15,.50),top=CE,L=1.9,W=1.0,yaw=pi/2)
            B=Person('bittu'); hide(B); B.pose(pos=(-.80,-.15,.74),rot=(-pi/2,0,-pi/2),scale=.80,lid=1,mouth=(.30,.4,-.5),brow=(1.1,1),gaze=(0,.15),pupil=.5,hr=(-.17,-.30,1.02),hl=(.17,-.30,1.02),curl=(1.05,1.05)); [setattr(o,'hide_render',True) for f in B.foot for o in f.children]
            g=lambda i,j: (-.92+.11*j,-.60+.075*i,.55+.46*math.exp(-((i-6)/4.2)**4)*min(1,.5+.1*j)+.016*math.sin(i*2+j)); mesh('qq',[g(i,j) for j in range(9) for i in range(13)],[(j*13+i,j*13+i+13,j*13+i+14,j*13+i+1) for j in range(8) for i in range(12)],q,None,solid=.03,uvs=[(i/12,j/12) for j in range(9) for i in range(13)],sub=2)
            light('k',(1.5,-2.4,.6),(.2,.2,CE-.8),(1,.55,.24),105,.4); light('r',(2.2,1.3,1.9),(0,.4,CE-.6),COOL,110,.6); light('b',(-1.6,-2.2,2.4),(.4,-.2,.9),COOL,46,.6); aim(cam,(.10,-4.5,1.45),(.08,.1,1.62),38,.03,focus=(.2,.2,CE-.8),f=5.6)
        else:
            F.pose(pos=(0,0,CE),rot=(0,pi,0),scale=1.12,head=(-.05,.10,.0),lid=1,mouth=(.62,1.5,2.0),brow=(.5,-.9),hr=(-.75,-.42,1.05),hl=(.75,-.42,1.10),curl=(.5,.5),spread=(.4,.4)); light('k',(-.9,-1.7,.75),(0,0,CE-1.75),(1,.50,.20),44,.35); light('r',(1.4,.9,CE-1.0),(0,0,CE-1.6),COOL,95,.5); light('r2',(-1.5,.8,CE-1.4),(0,0,CE-1.6),(.35,.75,1),50,.5); aim(cam,(.02,-2.55,CE-2.05),(0,0,CE-1.80),44,.05,focus=(0,-.3,CE-1.7),f=2.8)
        go(n)
    if n=='12':   # morning: her shadow
        T=room(props=False); M=Person('maa'); M.pose(pos=(.02,-.10,0),scale=1.10,yaw=.0,mouth=(.08,.7,1.2),lid=.92,head=(.04,.08,0),hr=(-.10,-.32,.84),hl=(.10,-.32,.82)); bk=mat('sk8',(0,0,0),1); legs8(M,(0,.95),1.15,.16,bk); pots(T,-1.7,1.1,n=2,seed=5)
        d=bpy.data.lights.new('sp','SPOT'); d.color=(1,.78,.50); d.energy=950; d.shadow_soft_size=.02; d.spot_size=1.4; o=link(bpy.data.objects.new('sp',d)); o.location=(-.25,-3.6,.75); o.rotation_euler=(V(o.location)-V((.05,.4,1.45))).to_track_quat('Z','Y').to_euler()
        dawn(T); light('r',(1.9,.8,2.3),(0,0,1.3),(1,.85,.65),60,.6); aim(cam,(.0,-4.0,1.38),(.03,.3,1.46),38,0,focus=(0,-.3,1.4),f=5.6); go(n)
