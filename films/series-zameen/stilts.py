"""the village on stilts: bamboo decks, huts, ropes, jungle and fog. Deck top is z=0, the forest floor is z=-GH"""
from people import *
import people
GH=4.2
class Set:
    def __init__(s,seed=2,deck=(-3.2,3.2,-1.5,1.7),huts=True,jungle=True):
        sc=bpy.context.scene; rr=random.Random(seed)
        w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputWorld'); lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); a=N.new('ShaderNodeBackground'); b=N.new('ShaderNodeBackground'); a.inputs[0].default_value=(.12,.27,.36,1); a.inputs[1].default_value=.42
        tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[0].color=(*FOG,1); r.color_ramp.elements[1].position=.7; r.color_ramp.elements[1].color=(.005,.020,.036,1)
        L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs[2],r.inputs[0]); L.new(r.outputs[0],b.inputs[0]); L.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); L.new(a.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0])
        s.bam=[mat('bam%d'%i,c,.5,var=(d,7,.2),bump=('noise',20,.3,.008)) for i,(c,d) in enumerate((((.40,.27,.11),(.24,.15,.055)),((.33,.23,.10),(.18,.12,.05)),((.42,.31,.15),(.27,.17,.07))))]
        s.rope=mat('rope',(.42,.31,.17),.9,bump=('noise',70,.8,.01)); s.th=[mat('th%d'%i,c,.95) for i,c in enumerate(((.24,.17,.08),(.16,.11,.05),(.31,.23,.11)))]; s.wov=mat('wov',(.34,.23,.11),.85,checker=((.27,.18,.085),24,'Object'),bump=('noise',40,.6,.012)); s.win=emis('win',(1,.52,.17),4.5); s.bark=mat('bark',(.10,.085,.065),.9,var=((.03,.035,.028),4,.2),bump=('noise',9,1,.08))
        if deck: s.deck(*deck,rr)
        if huts:
            for x,y,z,sc_,yw in((-5.6,7.5,-.3,1.0,.3),(4.9,8.5,.3,1.0,-.35),(-1.1,13,.5,1.05,.05),(9.5,14,-.2,1.1,-.5),(-9.5,14.5,.6,1.1,.5)): s.hut(x,y,z,sc_,yw,rr)
            for a_,b_ in(((-2.9,1.6,0),(-5.0,6.3,-.3)),((2.9,1.6,0),(4.3,7.2,.3)),((-4.4,7.4,-.3),(-2.0,12,.5)),((3.9,8.6,.3),(-.1,12,.5)),((-4.2,7.0,-.3),(3.6,7.7,.3)))[0 if deck else 2:5 if not deck else 4]: s.bridge(a_,b_)
        if jungle:
            for i in range(26):
                a=rr.uniform(-1,1); y=rr.uniform(4.5,21); x=a*(4+y*.75); 
                if abs(x)<1.8 and y<12: x+=3.4*(1 if x>0 else -1)
                rad=rr.uniform(.13,.42); tube('tr',[(x,y,-GH-1),(x+rr.uniform(-.3,.3),y,0),(x+rr.uniform(-.5,.5),y,5),(x+rr.uniform(-.7,.7),y,11)],rad,s.bark,rad=[1.6,1.05,.9,.8],ru=6)
            lf=[mat('lf%d'%i,c,1) for i,c in enumerate(((.022,.060,.028),(.035,.085,.035)))]
            for q in(0,1):
                vs=[];fs=[]
                for c in range(120):
                    y=rr.uniform(5,18); C=V((rr.uniform(-1,1)*(5+y*.8),y,rr.uniform(4.6,8.5)+y*.12))
                    for l in range(55):
                        p=C+V((rr.gauss(0,.6),rr.gauss(0,.5),rr.gauss(0,.32))); u=V((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(-.5,.6))).normalized(); v=u.cross(V((rr.gauss(0,1),rr.gauss(0,1),1))).normalized(); l_=rr.uniform(.10,.19); k=len(vs); vs+=[p-u*l_*.6,p+v*l_*.40,p+u*l_,p-v*l_*.40]; fs.append((k,k+1,k+2,k+3))
                mesh('lv',vs,fs,lf[q],smooth=False)
            gm=mat('gnd',(.05,.045,.03),.95,var=((.02,.035,.018),1.3,.2),bump=('noise',6,1,.1)); mesh('gnd',[(-30,-14,-GH),(30,-14,-GH),(30,40,-GH),(-30,40,-GH)],[(0,1,2,3)],gm)
    def deck(s,x0,x1,y0,y1,rr):
        y=y0; i=0
        while y<y1:
            r=rr.uniform(.052,.066); y+=r; tube('sl',[(x0-rr.uniform(0,.22),y,-r),((x0+x1)/2,y+rr.uniform(-.008,.008),-r+rr.uniform(-.008,.004)),(x1+rr.uniform(0,.22),y,-r)],r,s.bam[i%3],ru=4,res=5); 
            for k in range(6): x=x0+(k+rr.random())*(x1-x0)/6; tube('nd',[(x,y+r*1.04*math.cos(a),-r+r*1.04*math.sin(a)) for a in [2*pi*q/8 for q in range(8)]],.007,s.bam[(i+1)%3],cyc=True,res=2,ru=4)
            y+=r+.004; i+=1
        for x in(x0+.3,x1-.3):
            tube('bm',[(x,y0-.1,-.21),(x,y1+.1,-.21)],.085,s.bam[1],ru=2)
            for yy in(y0+.12,y1-.05): tube('po',[(x,yy,-GH-.3),(x,yy,1.05 if yy>0 else -.05)],.085,s.bam[0],ru=2); s.lash((x,yy,-.2),.105)
        z=.78; P=[(x0+.3+(x1-x0-.6)*i/8,y1-.05,z-.07*math.sin(pi*i/8)) for i in range(9)]; tube('rl',P,.021,s.rope); tube('rl',[(p[0],p[1],p[2]-.36) for p in P],.017,s.rope)
    def lash(s,c,r):
        for k in range(4): tube('ls',[(c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2]+(k-1.5)*.034+.01*math.sin(a*2)) for a in [2*pi*q/10 for q in range(10)]],.017,s.rope,cyc=True,res=2)
    def hut(s,x,y,z,k,yaw,rr):
        e=empty('hut',None,(x,y,z)); e.scale=(k,)*3; e.rotation_euler=(0,0,yaw)
        def box(c,sz,m): 
            X,Y,Z=[q/2 for q in sz]; o=mesh('bx',[(-X,-Y,-Z),(X,-Y,-Z),(X,Y,-Z),(-X,Y,-Z),(-X,-Y,Z),(X,-Y,Z),(X,Y,Z),(-X,Y,Z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,e,smooth=False); o.location=c; return o
        box((0,0,-.08),(3.1,2.7,.16),s.bam[1]); box((0,.15,.85),(2.2,1.8,1.7),s.wov)
        dark=mat('dr',(.02,.014,.01),.9); box((-.45,-.76,.70),(.62,.03,1.25),dark); box((.50,-.765,.95),(.55,.03,.50),s.win)
        for t in(-.15,.15): box((.50+t,-.79,.95),(.03,.03,.5),s.bam[1])
        for q in range(3):
            vs=[];fs=[]
            for i in range(900):
                a=rr.uniform(0,2*pi); u=rr.random()**.7; R=u*1.95; h=1.65+1.35*(1-u); ca,sa=math.cos(a),math.sin(a); f=1/max(abs(ca),abs(sa))**.55; px,py=R*ca*f*.92,R*sa*f*.80+.1; w=.028; L=.42; k_=len(vs); d=V((ca,sa,-.85)).normalized(); t=V((-sa,ca,0)); p=V((px,py,h+rr.uniform(-.02,.05))); vs+=[p-t*w,p+t*w,p+t*w*.5+d*L,p-t*w*.5+d*L]; fs.append((k_,k_+1,k_+2,k_+3))
            mesh('tt',vs,fs,s.th[q],e,smooth=False)
        for sx in(-1.35,1.35):
            for sy in(-1.15,1.15): tube('p',[(sx*1.08,sy*1.08,-6),(sx,sy,0)],.085,s.bam[0],e,ru=1)
        l=bpy.data.lights.new('wl','POINT'); l.color=(1,.5,.18); l.energy=22; l.shadow_soft_size=.25; o=link(bpy.data.objects.new('wl',l),e); o.location=(.5,-1.25,.95)
    def bridge(s,a,b):
        a,b=V(a),V(b); d=(b-a); sd=V((-d.y,d.x,0)).normalized(); n=int(d.length/.24); g=lambda u:a.lerp(b,u)-V((0,0,.55*4*u*(1-u)))
        for i in range(n): p=g((i+.5)/n); tube('pl',[p-sd*.36,p+sd*.36],.042,s.bam[i%3],ru=1,res=2)
        for t in(-1,1):
            tube('br',[g(i/10)+sd*.40*t+V((0,0,.72)) for i in range(11)],.020,s.rope,res=2)
            for i in range(0,n,2): p=g((i+.5)/n)+sd*.38*t; tube('bv',[p,p+V((0,0,.72))],.010,s.rope,ru=1,res=1)
    def moon(s,rot=(-3.2,9,9.5),e=2.2):
        d=bpy.data.lights.new('moon','SUN'); d.color=(.50,.76,1); d.energy=e; d.angle=.05; o=link(bpy.data.objects.new('moon',d)); o.rotation_euler=V(rot).to_track_quat('Z','Y').to_euler(); return o
    def lantern(s,p,e=30):
        P=Person.__new__(Person); P.k='papa'; P.root=empty('lr',None,p); P.extra('papa'); P.lamp.data.energy=e; tube('lr2',[p,(p[0],p[1],p[2]+3)],.012,s.rope,ru=1); return P
