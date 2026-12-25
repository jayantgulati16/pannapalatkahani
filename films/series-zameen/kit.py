import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion, noise, Euler
V=Vector; pi=math.pi
FOG=(0.024,0.082,0.115); FOGD=0.050
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=True
    s.cycles.max_bounces=4; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transparent_max_bounces=6
    s.cycles.sample_clamp_indirect=3; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    return s
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def empty(name,parent=None,loc=(0,0,0)):
    o=link(bpy.data.objects.new(name,None),parent); o.location=loc; return o
# ---------- materials
def mat(name,col,rough=.6,sss=0,sheen=0,coat=0,emit=None,es=0,bump=None,var=None,fog=True,checker=None,dots=None,metal=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    N.clear(); out=N.new('ShaderNodeOutputMaterial'); p=N.new('ShaderNodeBsdfPrincipled')
    I=p.inputs; I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.09,.035,.02); I['Subsurface Scale'].default_value=.6
    I['Sheen Weight'].default_value=sheen; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.1
    if emit: I['Emission Color'].default_value=(*emit,1); I['Emission Strength'].default_value=es
    tc=N.new('ShaderNodeTexCoord'); cur=None
    def mix(fac,a,b):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'
        L.new(fac,x.inputs[0])
        for i,c in ((6,a),(7,b)):
            if hasattr(c,'links'): L.new(c,x.inputs[i])
            else: x.inputs[i].default_value=(*c,1)
        return x.outputs[2]
    if checker:
        c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=checker[1]
        c.inputs['Color1'].default_value=(*col,1); c.inputs['Color2'].default_value=(*checker[0],1)
        L.new(tc.outputs[checker[2]],c.inputs['Vector']); cur=c.outputs['Color']
    if var: # (colour2, scale, contrast)
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=var[1]; n.inputs['Detail'].default_value=5
        L.new(tc.outputs['Object'],n.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.5-var[2]; r.color_ramp.elements[1].position=.5+var[2]
        L.new(n.outputs[0],r.inputs[0]); cur=mix(r.outputs[0],cur if cur else col,var[0])
    if dots: # (colour, uvscale, thr)
        mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=dots[1]; L.new(tc.outputs['UV'],mp.inputs[0])
        v=N.new('ShaderNodeTexVoronoi'); v.inputs['Randomness'].default_value=0; v.inputs['Scale'].default_value=1; L.new(mp.outputs[0],v.inputs['Vector'])
        lt=N.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=dots[2]; L.new(v.outputs['Distance'],lt.inputs[0])
        cur=mix(lt.outputs[0],cur if cur else col,dots[0])
    if cur: L.new(cur,I['Base Color'])
    if bump: # (type, scale, strength, dist)
        if bump[0]=='noise':
            n=N.new('ShaderNodeTexNoise'); n.inputs['Detail'].default_value=6; h=n.outputs[0]
        else:
            n=N.new('ShaderNodeTexWave'); n.bands_direction='X' if bump[0]=='ribx' else 'Z'; n.inputs['Distortion'].default_value=1.2; n.inputs['Detail Scale'].default_value=3; h=n.outputs['Fac']
        n.inputs['Scale'].default_value=bump[1]
        L.new(tc.outputs['UV' if len(bump)>4 else 'Object'],n.inputs['Vector'])
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[2]; b.inputs['Distance'].default_value=bump[3]
        L.new(h,b.inputs['Height']); L.new(b.outputs[0],I['Normal'])
    sh=p.outputs[0]
    if fog:
        cd=N.new('ShaderNodeCameraData'); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=-FOGD
        pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.25
        L.new(cd.outputs['View Distance'],pw.inputs[0]); L.new(pw.outputs[0],a.inputs[0])
        e=N.new('ShaderNodeMath'); e.operation='EXPONENT'; L.new(a.outputs[0],e.inputs[0])
        em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*FOG,1); em.inputs[1].default_value=1
        mx=N.new('ShaderNodeMixShader'); L.new(e.outputs[0],mx.inputs[0]); L.new(em.outputs[0],mx.inputs[1]); L.new(sh,mx.inputs[2]); sh=mx.outputs[0]
    L.new(sh,out.inputs[0]); return m
def emis(name,col,st):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; N.clear()
    o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=st
    m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
# ---------- meshes
def mesh(name,vs,fs,m=None,parent=None,smooth=True,uvs=None,sub=0,solid=0):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); me.update()
    if uvs is not None:
        ul=me.uv_layers.new()
        for l in me.loops: ul.data[l.index].uv=uvs[l.vertex_index]
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if m: me.materials.append(m)
    o=link(bpy.data.objects.new(name,me),parent)
    if solid: x=o.modifiers.new('s','SOLIDIFY'); x.thickness=solid
    if sub: x=o.modifiers.new('u','SUBSURF'); x.levels=x.render_levels=sub
    return o
def sphere(name,scale,loc,m,parent=None,fn=None,n=40,keep=None,solid=0,rot=None):
    vs=[];fs=[];k=n//2
    for i in range(k+1):
        ph=pi*i/k
        for j in range(n):
            th=2*pi*j/n; v=V((math.sin(ph)*math.cos(th),math.sin(ph)*math.sin(th),math.cos(ph))); vs.append(v)
    for i in range(k):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n; f=(a,a+n,b+n,b)
            if keep is None or all(keep(vs[q]) for q in f): fs.append(f)
    out=[fn(v) if fn else V((v.x*scale[0],v.y*scale[1],v.z*scale[2])) for v in vs]
    o=mesh(name,out,fs,m,parent,solid=solid); o.location=loc
    if rot: o.rotation_euler=rot
    return o
def loft(name,rings,m,parent=None,n=48,fold=None,cap=True,keep=None,solid=0,uvrep=1):
    """rings: (z,rx,ry,cx,cy)"""
    vs=[];fs=[];uv=[]
    for i,(z,rx,ry,cx,cy) in enumerate(rings):
        for j in range(n):
            th=2*pi*j/n; f=1+(fold(th,z) if fold else 0)
            vs.append(V((cx+rx*f*math.cos(th),cy+ry*f*math.sin(th),z))); uv.append((j/n,z))
    for i in range(len(rings)-1):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n; f=(a,b,b+n,a+n)
            if keep is None or all(keep(vs[q]) for q in f): fs.append(f)
    if cap: fs.append(tuple(range((len(rings)-1)*n,len(rings)*n)))
    return mesh(name,vs,fs,m,parent,uvs=uv,solid=solid)
def dense(keys,k=6):
    out=[]
    for a,b in zip(keys,keys[1:]):
        for i in range(k):
            t=i/k; s=t*t*(3-2*t); out.append(tuple(x+(y-x)*(t if q==0 else s) for q,(x,y) in enumerate(zip(a,b))))
    return out+[keys[-1]]
class Tube:
    def __init__(s,name,n,depth,m,parent=None,cyc=False,res=4,ru=10):
        cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=depth; cu.bevel_resolution=res; cu.resolution_u=ru; cu.use_fill_caps=True
        sp=cu.splines.new('BEZIER'); sp.bezier_points.add(n-1); sp.use_cyclic_u=cyc
        cu.materials.append(m); s.sp=sp; s.o=link(bpy.data.objects.new(name,cu),parent); s.cu=cu
    def set(s,pts,rad=None):
        for i,(b,p) in enumerate(zip(s.sp.bezier_points,pts)):
            b.handle_left_type=b.handle_right_type='AUTO'; b.co=p
            if rad: b.radius=rad[i]
        s.cu.update_tag(); return s
def tube(name,pts,depth,m,parent=None,rad=None,cyc=False,res=4,ru=10): return Tube(name,len(pts),depth,m,parent,cyc,res,ru).set([V(p) for p in pts],rad)
def capm(name,R,ang,m,parent,n=32,k=8):  # spherical cap facing -Y
    vs=[V((0,-R,0))];fs=[]
    for i in range(1,k+1):
        a=ang*i/k
        for j in range(n):
            t=2*pi*j/n; vs.append(V((R*math.sin(a)*math.cos(t),-R*math.cos(a),R*math.sin(a)*math.sin(t))))
    for j in range(n): fs.append((0,1+j,1+(j+1)%n))
    for i in range(k-1):
        for j in range(n):
            a=1+i*n+j;b=1+i*n+(j+1)%n; fs.append((a,a+n,b+n,b))
    return mesh(name,vs,fs,m,parent)
def align(o,a,b,up=V((0,-1,0))):
    d=(b-a).normalized(); q=d.to_track_quat('-Z','Y'); o.location=b; o.rotation_mode='QUATERNION'; o.rotation_quaternion=q
def ik(a,t,l1,l2,pole):
    d=t-a; L=min(d.length,(l1+l2)*.999); u=d.normalized(); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(l1*l1-x*x,0))
    p=(pole-u*pole.dot(u)).normalized(); return a+u*x+p*h, a+u*L
# ---------- hand
class Hand:
    """local: wrist at 0, fingers toward -Z, palm faces -Y, rod axis = X"""
    def __init__(s,name,side,skin,scale=1):
        s.e=empty(name); s.e.scale=(scale,)*3; s.side=side
        sphere(name+'p',(.066,.040,.072),(0,0,-.075),skin,s.e,n=24)
        s.f=[Tube(f'{name}f{i}',6,.0205 if i<3 else .0175,skin,s.e,ru=6) for i in range(4)]; s.t=Tube(name+'t',5,.0225,skin,s.e,ru=6); nm=mat('nail',(.72,.42,.32),.25,coat=.6); s.nl=[sphere('nl',(.012,.0045,.014),(0,0,0),nm,s.e,n=12) for _ in range(4)]; s.curl(0.3)
    def curl(s,c,spread=0):
        for i,f in enumerate(s.f):
            x=(-.047+.031*i)*-s.side; p=V((x,0,-.118)); pts=[p]; a=c*.35
            for k,l in enumerate((.052,.044,.036)):
                a+=c*(.95 if k==0 else 1.1); l*=(.92,1.05,1,.8)[i]
                p=p+V((x*spread*3*l/.05,-math.sin(a)*l,-math.cos(a)*l)); pts.append(p)
            d=(pts[-1]-pts[-2]).normalized(); w=.0205 if i<3 else .0175; pts+=[p+d*w*.62,p+d*w*.92]; f.set(pts,[1.05,1.08,1,.90,.62,.08]); nl=s.nl[i]; nl.location=p+V((0,math.cos(a),-math.sin(a)))*w*.80+d*w*.05; nl.rotation_euler=(-a,0,0)
        x=s.side*.058
        P=[V((x,-.006,-.05)),V((x*(1.45-.5*c),-.035*c-.01,-.09)),V((x*(1.6-1.45*c),-.018-.062*c,-.125+.02*c))]; d=(P[2]-P[1]).normalized(); s.t.set(P+[P[2]+d*.014,P[2]+d*.021],[1.05,1.1,.95,.64,.08])
# ---------- HERO
class Hero:
    L1,L2=.31,.30
    def __init__(s,kind='ramesh'):
        D=kind=='dulha'; s.kind=kind
        skin=mat('skin',(.20,.235,.225) if D else (.40,.185,.095),.48,sss=.25,var=((.13,.17,.17) if D else (.46,.20,.11),7,.25),bump=('noise',60,.08,.004)); s.skin=skin
        red=mat('nose',(.17,.20,.20) if D else (.50,.17,.10),.42,sss=.35)
        capk=mat('capk',(.88,.40,.020),.9,sheen=.35,bump=('ribx',26,.9,.02,'uv'),var=((.74,.30,.012),9,.2))
        capd=mat('capd',(.15,.055,.025),.9,sheen=.5,bump=('noise',70,.8,.012))
        coat=mat('coat',(.62,.52,.34) if D else (.150,.128,.070),.7,sheen=.3,dots=((.80,.50,.13),(24,9,1),.17) if D else None,var=None if D else ((.105,.090,.050),4,.25),bump=('noise',95,.35,.005))
        pant=mat('pant',(.55,.47,.33) if D else (.050,.052,.060),.85,sheen=.2,bump=('noise',60,.4,.006))
        muf=mat('muf',(.42,.012,.014) if D else (.70,.60,.45),.95,sheen=.6,checker=((.42,.012,.014) if D else (.42,.075,.03),17,'Object'),bump=('noise',110,.6,.007))
        boot=mat('boot',(.40,.20,.05) if D else (.012,.012,.014),.28,coat=.5,var=((.06,.045,.03),6,.2)); brass=mat('brass',(.75,.47,.14),.3,metal=1)
        leather=mat('lth',(.07,.028,.012),.45); white=mat('eyew',(.82,.80,.74),.18,coat=1); iris=mat('iris',(.55,.60,.58) if D else (.20,.075,.018),.25,coat=1); blk=mat('blk',(.004,.004,.005),.15,coat=1)
        hair=mat('hair',(.012,.010,.010),.55,bump=('noise',80,.6,.01)); dark=mat('mouthd',(.045,.006,.006),.6); tooth=mat('tooth',(.80,.74,.60),.3); wire=mat('wire',(.03,.022,.018),.3,metal=.6)
        lip=mat('lip',(.10,.10,.12) if D else (.30,.105,.065),.5,sss=.2); wood=mat('wood',(.20,.10,.045),.6,var=((.11,.05,.02),14,.2)); iron=mat('iron',(.10,.022,.016),.45,metal=.5,var=((.035,.02,.015),18,.2))
        s.root=empty('root'); s.body=empty('body',s.root); s.head=empty('head',s.body,(0,-.03,1.27))
        # coat
        def fold(th,z): k=max(0,(.80-z)/.42); return .055*k*math.sin(7*th+1.2)+.02*k*math.sin(13*th)+.014*math.sin(3*th+z*21)*math.sin(z*17)
        loft('coat',dense([(.40,.325,.275,0,.01),(.60,.275,.225,0,.005),(.775,.215,.175,0,0),(.95,.245,.195,0,-.005),(1.10,.265,.19,0,0),(1.20,.215,.16,0,0),(1.27,.11,.11,0,0)],8),coat,s.body,n=72,fold=fold)
        loft('belt',[(.745,.232,.192,0,0),(.750,.243,.202,0,0),(.800,.243,.202,0,0),(.805,.232,.192,0,0)],leather,s.body,cap=False,n=60)
        b=mesh('buckle',[(-.05,0,-.036),(.05,0,-.036),(.05,0,.036),(-.05,0,.036)],[(0,1,2,3)],brass,s.body,solid=.02); b.location=(0,-.207,.775)
        for z,y in ((1.10,-.196),(.99,-.206),(.88,-.197),(.66,-.225),(.55,-.255)): sphere('btn',(.02,.012,.02),(.035,y,z),brass,s.body,n=16)
        tube('flap',[(-.02,-.196,1.15),(-.02,-.203,.98),(-.02,-.186,.80),(-.02,-.219,.63),(-.02,-.287,.405)],.007,coat,s.body)
        for sx in (-1,1):
            q=mesh('pocket',[(-.05,0,-.055),(.05,0,-.055),(.05,0,.05),(-.05,0,.05)],[(0,1,2,3)],coat,s.body,solid=.018,smooth=False); q.location=(sx*.135,-.178,1.0); q.rotation_euler=(0,0,sx*.42)
            mesh('pf',[(-.057,-.012,.058),(.057,-.012,.058),(.057,-.016,.022),(0,-.018,.004),(-.057,-.016,.022)],[(4,3,2,1,0)],coat,q,solid=.012,smooth=False); sphere('pb',(.012,.008,.012),(0,-.030,.020),brass,q,n=12)
        # muffler
        random.seed(3)
        for k,(r,z,d) in enumerate(((.195,1.215,.066),(.175,1.285,.060))):
            tube('muf%d'%k,[(r*math.cos(a)*1.06,r*.92*math.sin(a)-.015,z+.018*math.sin(2*a+k)-.02*math.sin(a)) for a in [2*pi*i/10 for i in range(10)]],d,muf,s.body,rad=[random.uniform(.88,1.12) for _ in range(10)],cyc=True)
        def strip(nm,pts,w):
            vs=[];fs=[]
            for i,p in enumerate(pts):
                for j in range(7):
                    u=(j/6-.5); vs.append(V(p)+V((u*w,-.012*math.cos(u*9),0)))
            for i in range(len(pts)-1):
                for j in range(6): a=i*7+j; fs.append((a,a+1,a+8,a+7))
            return mesh(nm,vs,fs,muf,s.tail,solid=.024,sub=2)
        s.tail=empty('tail',s.body,(.10,-.20,1.21))
        strip('tail1',[(0,.02,.02),(.01,-.035,-.03),(.02,-.045,-.12),(.022,-.04,-.22),(.03,-.035,-.32),(.035,-.04,-.40)],.135)
        for i in range(7): tube('fr',[(.035+(i/6-.5)*.12,-.05,-.40),(.036+(i/6-.5)*.13,-.052,-.455)],.007,muf,s.tail)
        # head
        def hf(v):
            z=v.z; w=1-.30*max(0,-z)**1.4+.05*math.exp(-((z+.18)/.2)**2); return V((v.x*.335*w,v.y*.325*(1-.16*max(0,-z)**1.5)-(.030*max(0,-z)**2),z*.415))
        s.hc=empty('hc',s.head,(0,0,.36)); H=s.hc
        sphere('skull',None,(0,0,0),skin,H,fn=hf,n=64)
        def cf(v):
            z=v.z; r=1.0
            th=math.atan2(v.y,v.x); rb=1+.013*math.sin(34*th)*min(1,(1-abs(z))*4)
            if z>=0: return V((v.x*.385*rb,v.y*.375*rb+.012,z*.475))
            q=(1-z*z)**.5; k=1/max(q,.2); rr=(1-.40*min(1,-z*1.05)**1.7)*rb; return V((v.x*k*.385*rr,v.y*k*.375*rr+.012,z*.46))
        def ck(v): 
            p=cf(v); return v.z>-.93 and not(p.y<.02 and (p.x/.300)**2+((p.z+.035)/.345)**2<1)
        o=sphere('cap',None,(0,0,0),capk,H,fn=cf,n=272,keep=ck,solid=-.03)
        ul=o.data.uv_layers.new()
        for l in o.data.loops: c=o.data.vertices[l.vertex_index].co; ul.data[l.index].uv=(abs(math.atan2(c.y,c.x))/pi*4,c.z)
        def capy(x,z):
            if z>=0: t=1-(x/.385)**2-(z/.475)**2; return .012-.375*math.sqrt(max(t,0))
            zz=-z/.46; rr=1-.40*min(1,zz*1.05)**1.7; return .012-.375*rr*math.sqrt(max(0,1-(x/(.385*rr))**2))
        tube('capb',[(0.300*math.cos(a),capy(0.300*math.cos(a),-.035+0.345*math.sin(a))-.012,-.035+0.345*math.sin(a)) for a in [2*pi*i/28 for i in range(28)]],.030,capd,H,cyc=True)
        for z,d in ((.335,.016),(.385,.013)):
            rx=.392*math.sqrt(1-(z/.475)**2); tube('strp',[(rx*math.cos(a),.012+rx*.975*math.sin(a),z+.004) for a in [2*pi*i/16 for i in range(16)]],d,capd,H,cyc=True)
        def pf(v): n=noise.noise(v*4.5)*.35+noise.noise(v*11)*.22; return v*.088*(1+n)
        sphere('pom',None,(.01,.02,.535),capd,H,fn=pf,n=72)
        s.capo=[c for c in H.children if c.name.split('.')[0] in ('cap','capb','strp','pom')]
        if D: s.safa(H)
        # eyes
        R=.112; s.eyes=[]
        for sx in (-1,1):
            e=empty('eye',H,(sx*.128,-.232,.045)); sphere('ball',(R,R,R*1.10),(0,0,0),white,e,n=48)
            g=empty('gz',e); 
            capm('iris',R*1.035,.56,iris,g); capm('pup',R*1.05,.34,blk,g); 
            sphere('gl',(.017,.008,.021),(-.036,-R*1.045,.046),emis('gl',(1,.95,.85),5),e,n=16); sphere('gl2',(.008,.005,.008),(.032,-R*1.07,-.034),emis('gl',(1,.9,.7),2),e,n=12)
            up=sphere('lidu',(R*1.10,R*1.10,R*1.20),(0,0,0),skin,e,n=48,keep=lambda v:v.z>-.001); lo=sphere('lidl',(R*1.09,R*1.09,R*1.18),(0,0,0),skin,e,n=48,keep=lambda v:v.z<.001)
            br=tube('brow',[(-sx*.085,0,-.006),(-sx*.03,-.022,.018),(sx*.04,-.016,.022),(sx*.105,.030,-.004)],.0235,hair,H,rad=[.75,1.15,1.0,.35])
            tube('rim',[(.131*math.cos(a),0,.131*math.sin(a)) for a in [2*pi*i/16 for i in range(16)]],.0085,wire,e,cyc=True).o.location=(0,-.085,-.004)
            tube('temple',[(sx*.13,-.085,.02),(sx*.17,.02,.03),(sx*.19,.16,.03)],.007,wire,e)
            s.eyes.append((sx,g,up,lo,br))
        tube('bridge',[(-.012,-.317,.058),(0,-.330,.070),(.012,-.317,.058)],.009,wire,H)
        tube('nose',[(0,-.27,.05),(0,-.345,-.03),(0,-.395,-.085)],.040,red,H,rad=[.55,.85,1.0]); sphere('nt',(.056,.050,.047),(0,-.398,-.090),red,H,n=28)
        for sx in(-1,1): sphere('ns',(.026,.030,.022),(sx*.043,-.362,-.098),red,H,n=20)
        for sx in(-1,1): tube('nl',[(sx*.075,-.312,-.10),(sx*.118,-.288,-.155),(sx*.124,-.262,-.215)],.006,skin,H,rad=[.5,1,.4])
        # chin stubble + goatee tuft
        def gf(v): n=noise.noise(v*6)*.4; return V((v.x*.052*(1+n),v.y*.036,v.z*.062*(1+n*.6)))
        sphere('goat',None,(0,-.215,-.352),hair,H,fn=gf,n=40)
        # mouth
        s.m=empty('mouth',H,(0,-.285,-.225)); s.mi=sphere('mi',(1,.030,1),(0,0,0),dark,s.m,n=36); s.ton=sphere('ton',(1,.022,1),(0,-.016,0),mat('tng',(.42,.07,.06),.4),s.m,n=24)
        s.lip=Tube('lip',12,.0125,lip,s.m,cyc=True)
        s.teeth=[]
        for x,w in ((-.021,.0205),(.021,.0205)):
            t=sphere('tt',(w,.012,.027),(x,-.036,0),tooth,s.m,n=20,fn=lambda v,w=w:V((math.copysign(abs(v.x)**.6,v.x)*w,v.y*.013,math.copysign(abs(v.z)**.6,v.z)*.027))); s.teeth.append(t)
        # limbs
        s.arm=[Tube('arm%d'%i,5,.078,coat,ru=12,res=6) for i in range(2)]; s.leg=[Tube('leg%d'%i,5,.085,pant,ru=12,res=6) for i in range(2)]
        s.hand=[Hand('hR',-1,skin,1.18),Hand('hL',1,skin,1.18)]
        s.cuff=[]
        for i in range(2):
            e=empty('cuff'); loft('cf',[(-.02,.066,.066,0,0),(-.012,.080,.080,0,0),(.055,.084,.084,0,0),(.065,.07,.07,0,0)],coat,e,cap=False,n=28); s.cuff.append(e)
        s.boot=[]
        for i in range(2):
            e=empty('boot')
            def bf(v): 
                z=max(v.z,-.55); w=.088*(1+.12*max(0,-v.y)); return V((v.x*w,v.y*.165-.055,z*.085*(1+.18*max(0,-v.y))+.05))
            sphere('ft',None,(0,0,0),boot,e,fn=bf,n=40); loft('sh',dense([(.05,.072,.080,0,.02),(.16,.074,.078,0,.03),(.27,.088,.092,0,.03),(.285,.080,.084,0,.03)],4),boot,e,n=30)
            tube('br',[(.089*math.cos(a),.03+.093*math.sin(a),.275) for a in [2*pi*k/12 for k in range(12)]],.012,boot,e,cyc=True)
            s.boot.append(e)
        # lantern
        s.lan=empty('lan'); L=s.lan
        loft('lb',dense([(-.52,.075,.075,0,0),(-.50,.085,.085,0,0),(-.44,.085,.085,0,0),(-.425,.05,.05,0,0),(-.40,.045,.045,0,0)],3),iron,L,n=32)
        loft('lt',dense([(-.215,.055,.055,0,0),(-.205,.062,.062,0,0),(-.19,.04,.04,0,0),(-.155,.034,.034,0,0),(-.145,.05,.05,0,0),(-.13,.02,.02,0,0)],3),iron,L,n=32)
        gm=bpy.data.materials.new('glass'); gm.use_nodes=True; N=gm.node_tree.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); mx=N.new('ShaderNodeMixShader'); tr=N.new('ShaderNodeBsdfTransparent'); gl=N.new('ShaderNodeEmission'); gl.inputs[0].default_value=(1,.42,.10,1); gl.inputs[1].default_value=2.4; mx.inputs[0].default_value=.30
        gm.node_tree.links.new(tr.outputs[0],mx.inputs[1]); gm.node_tree.links.new(gl.outputs[0],mx.inputs[2]); gm.node_tree.links.new(mx.outputs[0],o.inputs[0])
        loft('lg',dense([(-.40,.045,.045,0,0),(-.345,.074,.074,0,0),(-.28,.066,.066,0,0),(-.21,.046,.046,0,0)],5),gm,L,n=32,cap=False).visible_shadow=False
        s.flame=sphere('fl',(.021,.021,.052),(0,0,-.325),emis('flame',(1,.50,.13),42),L,n=20); s.flame.visible_shadow=False
        for a in (0,pi): 
            c=math.cos(a); tube('lw',[(c*.08,0,-.47),(c*.105,0,-.40),(c*.10,0,-.25),(c*.055,0,-.165)],.0085,iron,L)
        tube('lh',[(-.095,0,-.23),(-.105,0,-.12),(-.05,0,-.015),(.05,0,-.015),(.105,0,-.12),(.095,0,-.23)],.006,iron,L)
        ld=bpy.data.lights.new('lamp','POINT'); ld.color=(1,.50,.20); ld.energy=26; ld.shadow_soft_size=.05; s.lamp=link(bpy.data.objects.new('lamp',ld),L); s.lamp.location=(0,0,-.32)
        for o in L.children: 
            if o.name.startswith(('lb','lt','lw','lh')): o.visible_shadow=False
        # lathi
        s.lathi=Tube('lathi',4,.021,wood); s.lw=wood
    def safa(s,H):
        for c in s.capo: c.hide_render=True
        red=mat('safa',(.45,.012,.016),.7,sheen=.5,bump=('noise',40,.4,.01)); gold=mat('sgold',(.85,.55,.15),.3,metal=.8,bump=('noise',90,.6,.008)); mg=[mat('gen%d'%i,c,.8,sheen=.4,bump=('noise',60,.8,.012)) for i,c in enumerate(((.90,.30,.015),(.92,.52,.03),(.85,.80,.68)))]
        hair=mat('dh',(.01,.01,.012),.5)
        sphere('dhair',(.350,.335,.36),(0,.03,.05),hair,H,n=48,keep=lambda v:v.y>-.15 or v.z>.55)
        for k,(r,z,d,ti) in enumerate(((.335,.20,.080,.10),(.330,.27,.085,-.12),(.300,.345,.085,.14),(.245,.415,.080,-.1),(.16,.465,.075,.08))):
            tube('sf',[(r*math.cos(a),r*.97*math.sin(a)+.01,z+ti*.5*math.cos(a+k)) for a in [2*pi*i/14 for i in range(14)]],d,gold if k==1 else red,H,cyc=True)
        tube('sft',[(.10,.30,.30),(.20,.40,.05),(.17,.42,-.35),(.20,.40,-.75)],.055,red,H,rad=[.8,1,1.2,1.5])
        sphere('brooch',(.055,.03,.065),(0,-.405,.27),gold,H,n=24); 
        for k in range(7): a=(k-3)*.16; tube('kal',[(0,-.40,.30),(math.sin(a)*.12,-.40,.42),(math.sin(a)*.30,-.36,.56)],.010,mg[2],H,rad=[.5,1.6,.3])
        s.str=[]
        for i in range(19):
            u=(i-9)/9; o=Tube('sehra%d'%i,30,.0185,mg[i%3 if i%2 else 1],H,ru=5,res=4); s.str.append((u,o,1-.25*abs(u)))
    def sehra(s,k,sw=0):
        for i,(u,o,l) in enumerate(s.str):
            pts=[];rad=[]
            for j in range(30):
                q=j/29; x0=u*.31; y0=-.475+.27*u*u; x1=math.copysign(.285+.085*abs(u),u if u else 1); op=k*min(1,q*2.2)**.8
                x=x0+(x1-x0)*op+sw*.05*q*math.sin(i+1); y=y0+(.10*op)-.035*math.sin(q*pi)*(1-op); pts.append(V((x,y,.185-q*.70*l))); rad.append(1.25 if j%2 else .45)
            o.set(pts,rad)
    def pose(s,pos=(0,0,0),yaw=0,lean=(0,0),hip=0,head=(0,0,0),gaze=(0,0),lid=1.0,lidl=None,brow=(0,0),mouth=(.3,.6,0),
             hr=(-.30,-.38,1.10),hl=(.30,-.30,.85),feet=((-.13,0,0,0),(.13,0,0,0)),lantern=True,sehra=0,ssw=0,swing=(0,0),lathi=None,handR=None,handL=None,curl=(1,1),spread=(0,0),pupil=1,flick=1,tail=(0,0),shrug=0):
        s.root.location=pos; s.root.rotation_euler=(0,0,yaw); s.body.location=(0,0,hip); s.body.rotation_euler=(lean[0],lean[1],0)
        s.head.rotation_euler=(head[0],head[1],head[2]); s.tail.rotation_euler=(tail[0],0,tail[1])
        for sx,g,up,lo,br in s.eyes:
            g.rotation_euler=(-gaze[1]*.6,0,gaze[0]*.75); g.scale=(1,1,1)
            for c in g.children: 
                if c.name.startswith('pup'): c.scale=(pupil,1,pupil)
            up.rotation_euler=(math.radians(18-78*lid),0,0); ll=lid if lidl is None else lidl; lo.rotation_euler=(math.radians(-12+58*ll),0,0)
            br.o.location=(sx*.128,-.318,.205+brow[0]*.05); br.o.rotation_euler=(0,sx*brow[1]*.45,0)
        if s.kind=='dulha': s.sehra(sehra,ssw)
        op,w,sm=mouth; ww=.035+.085*w; hh=.006+.085*op
        s.mi.scale=(ww,1,hh); s.ton.scale=(ww*.62,1,hh*.42); s.ton.location=(0,-.012,-hh*.52)
        s.lip.set([V((ww*1.03*math.cos(a),-.022-.012*abs(math.sin(a))+.028*abs(math.cos(a))**3,hh*1.05*math.sin(a)+sm*.035*(math.cos(a)**2))) for a in [2*pi*i/12 for i in range(12)]],[.8,1,1.1,1.1,1.1,1,.8,1,1.25,1.35,1.25,1])
        for t in s.teeth: t.location.z=hh-.018; t.scale=(1,1,1) if op>.10 else (.001,.001,.001)
        bpy.context.view_layer.update(); M=s.body.matrix_world; RM=s.root.matrix_world; f=RM.to_3x3()
        tg=[RM@V(hr),RM@V(hl)]
        for i,sx in enumerate((-1,1)):
            sh=M@V((sx*.215,0,1.135+shrug)); pole=f@V((sx*.42,.30,-1)); el,wr=ik(sh,tg[i],s.L1,s.L2,pole)
            s.arm[i].set([M@V((sx*.10,0,1.15+shrug*.6)),sh,el,el.lerp(wr,.55),wr],[.95,1.08,.95,.93,.98])
            h=s.hand[i].e; hm=(handR,handL)[i]; 
            align(s.cuff[i],el,wr); 
            if hm is None: align(h,el,wr)
            else: h.location=wr; h.rotation_mode='QUATERNION'; h.rotation_quaternion=(f.to_quaternion()@Euler(hm).to_quaternion())
            s.hand[i].curl(curl[i],spread[i])
        for i,sx in enumerate((-1,1)):
            fx,fy,fz,fr=feet[i]; an=RM@V((fx,fy+.03,fz+.24)); hp=M@V((sx*.10,.01,.60)); kn,an2=ik(hp,an,.24,.24,f@V((sx*.25,-1,0)))
            s.leg[i].set([hp+V((0,0,.08)),hp,kn,kn.lerp(an2,.5),an2],[1,1.02,.92,.88,.80])
            b=s.boot[i]; b.location=RM@V((fx,fy,fz)); b.rotation_euler=(fr,0,yaw+sx*.18)
        bpy.context.view_layer.update()
        s.lan.location=s.hand[0].e.matrix_world@V((0,-.045,-.135)); s.lan.rotation_euler=(swing[0],swing[1],yaw+.5); s.lamp.data.energy=26*flick
        for o in [s.lan]+list(s.lan.children): o.hide_render=not lantern
        if lathi is None:
            s.lathi.o.hide_render=True
        else:
            s.lathi.o.hide_render=False
            if lathi=='grip': c=s.hand[1].e.matrix_world@V((0,-.045,-.130)); ax=(s.hand[1].e.matrix_world.to_3x3()@V((1,0,0))).normalized(); a,b=c-ax*.95,c+ax*.62
            else: a,b=RM@V(lathi[0]),RM@V(lathi[1])
            s.lathi.set([a,a.lerp(b,.33)+V((.008,0,0)),a.lerp(b,.66)-V((.008,0,0)),b],[.9,1.05,1,1.15])
# ---------- CREATURE
class Churel:
    def __init__(s):
        red=mat('ghu',(.27,.007,.009),.62,sheen=.35,var=((.075,.006,.010),2.6,.22),dots=((.85,.50,.14),(44,13,1),.13),bump=('noise',30,.35,.012)); gold=mat('gota',(.80,.50,.14),.35,metal=.8,bump=('noise',90,.8,.01))
        s.void=emis('void',(0.0015,.0008,.001),1); bark=mat('bark',(.085,.062,.055),.8,var=((.20,.165,.15),12,.2),bump=('noise',24,1,.02)); hair=mat('chair',(.006,.005,.007),.35)
        s.eye=emis('ember',(1,.085,.008),9); ash=mat('ash',(.16,.14,.15),.7,bump=('noise',30,.6,.01))
        s.root=empty('croot'); s.h=empty('chead',s.root,(0,0,2.18)); 
        def fold(th,z): k=min(1,max(0,(2.05-z)/1.5)); return .13*k*math.sin(9*th+z*1.3)+.07*k*math.sin(17*th+2*z)+.035*math.sin(5*th+z*9)*k
        loft('sari',dense([(.10,.50,.44,0,.08),(.5,.43,.37,0,.05),(1.0,.33,.28,0,.02),(1.45,.27,.22,0,0),(1.80,.30,.21,0,.01),(1.98,.23,.18,0,.03),(2.08,.10,.10,0,.05)],14),red,s.root,n=170,fold=fold,cap=False,keep=lambda v: v.z>.16+.10*noise.noise(V((v.x*7,v.y*7,0)))*2 ,solid=.01)
        # hood
        ww=lambda q: 1-.17*math.exp(-((q-.27)/.13)**2)+.55*q**1.2*min(1,max(0,(q-.12)*2.2))
        def hf(v):
            z=v.z
            if z>0: return V((v.x*.27,v.y*.30+.02,z*.36))
            q=(1-z*z)**.5; k=1/max(q,.16); th=math.atan2(v.y,v.x); w=ww(-z); fo=1+.13*(-z)**1.3*math.sin(9*th)+.07*(-z)*math.sin(17*th+1); return V((v.x*k*.27*w*fo,v.y*k*.30*w*fo*.9+.02,z*(.98+.16*math.sin(3*th+1)+.07*math.sin(23*th))))
        def hw(u): return .150*math.sqrt(max(0,1-u*u))*(1-.42*u)
        def inside(x,z): u=(z+.16)/.36; return abs(u)<1 and abs(x)<hw(u)
        def hk(v): p=hf(v); return v.z>-.985 and not(p.y<0 and inside(p.x,p.z))
        s.hood=sphere('hood',None,(0,0,0),red,s.h,fn=hf,n=140,keep=hk,solid=-.012)
        ul=s.hood.data.uv_layers.new()
        for l in s.hood.data.loops: c=s.hood.data.vertices[l.vertex_index].co; ul.data[l.index].uv=((math.atan2(c.y,c.x)/(2*pi))%1,c.z)
        def hy(x,z):
            if z>0: return .02-.30*math.sqrt(max(0,1-(x/.27)**2-(z/.36)**2))
            zz=-z/.98; w=ww(zz); return .02-.27*w*math.sqrt(max(0,1-(x/(.27*w))**2))
        gp=[(math.copysign(hw(math.sin(a)),math.cos(a)),-.16+.36*math.sin(a)) for a in [2*pi*i/44+.01 for i in range(44)]]; tube('gota',[(x,hy(x,z)-.006,z) for x,z in gp],.0135,gold,s.h,cyc=True)
        sphere('vd',(.215,.20,.42),(0,.0,-.17),s.void,s.h,n=32)
        s.eyes=[]
        for sx in (-1,1):
            e=sphere('em',(.036,.014,.020),(sx*.058,-.218,-.055),s.eye,s.h,n=20,rot=(0,sx*.35,0)); s.eyes.append(e)
        ld=bpy.data.lights.new('el','POINT'); ld.color=(1,.22,.05); ld.energy=.9; ld.shadow_soft_size=.05; s.el=link(bpy.data.objects.new('el',ld),s.h); s.el.location=(0,-.30,-.03)
        random.seed(8)
        for i in range(26):
            x=random.choice((-1,1))*random.uniform(.075,.135) if i<22 else random.uniform(-.02,.02); l=random.uniform(.7,1.25); y=-.250-random.random()*.05
            tube('hr',[(x*.35,y+.02,.16),(x,y,-.10),(x*1.2+random.uniform(-.03,.03),y-.03,-.10-l*.5),(x*1.3+random.uniform(-.06,.06),y-.02,-.10-l)],.0075,hair,s.h,rad=[1,1,.8,.15])
        # maang tikka
        sphere('tk',(.020,.010,.028),(0,-.285,.150),gold,s.h,n=20); 
        s.arm=[]; s.fin=[]
        for i in range(2):
            s.arm.append([Tube('ca%d%d'%(i,k),6,d,bark,ru=12) for k,d in enumerate((.040,.018,.015))]); s.fin.append([Tube('cf%d%d'%(i,k),4,.0165,bark,ru=10) for k in range(5)])
        s.bang=[[tube('bg',[(.06*math.cos(a),.06*math.sin(a),k*.032) for a in [2*pi*q/12 for q in range(12)]],.0095,gold if k%2 else red,None,cyc=True) for k in range(4)] for i in range(2)]
        for sx in (-1,1):  # feet turned backwards
            f=empty('cft',s.root,(sx*.15,-.20,.0))
            sphere('hl',(.055,.06,.06),(0,-.09,.055),ash,f,n=24); sphere('ft',(.062,.15,.040),(0,.03,.045),ash,f,n=24); tube('an',[(0,-.07,.07),(0,-.05,.20),(0,-.02,.40)],.040,ash,f)
            for k in range(5): tube('toe',[((k-2)*.026,.14,.035),((k-2)*.032,.20,.030)],.0135,ash,f)
            tube('pyl',[(.052*math.cos(a),-.052+.055*math.sin(a),.155+.01*math.sin(a)) for a in [2*pi*q/12 for q in range(12)]],.009,gold,f,cyc=True)
    def pose(s,pos=(0,0,0),yaw=0,head=(0,0,0),hr=(-.5,-.8,1.5),hl=(.5,-.8,1.5),reach=.5,eye=1,elbow=(.5,.5),fdir=(0,-.4,-1),t=0):
        s.root.location=pos; s.root.rotation_euler=(0,0,yaw); s.h.rotation_euler=head; bpy.context.view_layer.update(); M=s.root.matrix_world; R3=M.to_3x3()
        s.eye.node_tree.nodes['Emission'].inputs[1].default_value=9*eye; s.el.data.energy=.9*eye
        for i,sx in enumerate((-1,1)):
            sh=V((sx*.22,-.02,1.80)); wr=V((hr,hl)[i]); mid=sh.lerp(wr,.48)+V((sx*.30*elbow[i],.05,.16*elbow[i])); d=(wr-mid).normalized()
            P=[sh,sh.lerp(mid,.5)+V((sx*.03,0,.04)),mid,mid.lerp(wr,.35)+V((0,.02,.012)),mid.lerp(wr,.7),wr]
            for k,tb in enumerate(s.arm[i]):
                off=[V((0,0,0)) if k==0 else V((math.cos(j*1.7+k*2.6),math.sin(j*1.7+k*2.6),math.sin(j*2.1+k)))*.034 for j in range(6)]
                tb.set([M@(p+o) for p,o in zip(P,off)],[1.1,.95,1.15,.72,.66,.85] if k==0 else [1,1.1,.9,1,.9,.6])
            for k,b in enumerate(s.bang[i]):
                c=mid.lerp(wr,.74); b.o.location=M@(c+d*k*.034-d*.03); b.o.rotation_mode='QUATERNION'; b.o.rotation_quaternion=(R3@d).to_track_quat('Z','Y'); 
            fd=(d*.55+V(fdir).normalized()*.6).normalized(); side=fd.cross(V((0,1,0))).normalized() if abs(fd.y)<.9 else V((1,0,0)); up=side.cross(fd).normalized()
            for k,tb in enumerate(s.fin[i]):
                a=(k-1.9)*.30*(.55+.6*reach) ; l=(.27,.36,.40,.37,.29)[k]
                if k==0: a=-1.05
                u=(fd*math.cos(a)+side*math.sin(a)*-sx); w=.016*math.sin(t*2+k)
                tb.set([M@wr,M@(wr+u*l*.40+up*(.035+w)),M@(wr+u*l*.74+up*(.012+w)),M@(wr+u*l*.98-up*(.075+.05*(1-reach)))],[1.25,1.15,.85,.12])
# ---------- WORLD
def world(moon=(-3.2,16,9.5),seed=1,trees=None,moonpos=(-.9,42,11.2),fogy=((2.2,1.3),(4.6,1.9),(7.5,2.6),(11,3.4)),bend=.55):
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; N.clear()
    o=N.new('ShaderNodeOutputWorld'); lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); a=N.new('ShaderNodeBackground'); b=N.new('ShaderNodeBackground')
    a.inputs[0].default_value=(.10,.26,.36,1); a.inputs[1].default_value=.28
    tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.02; r.color_ramp.elements[0].color=(*FOG,1); r.color_ramp.elements[1].position=.75; r.color_ramp.elements[1].color=(.004,.014,.028,1)
    L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs[2],r.inputs[0]); L.new(r.outputs[0],b.inputs[0])
    L.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); L.new(a.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0])
    sun=bpy.data.lights.new('moon','SUN'); sun.color=(.50,.76,1); sun.energy=3.0; sun.angle=.05; so=link(bpy.data.objects.new('moon',sun)); so.rotation_euler=(V(moon)-V((0,0,0))).to_track_quat('Z','Y').to_euler()
    m=sphere('moond',(1.7,1.7,1.7),V(moonpos),emis('moonm',(.80,.93,1),2.2),n=48); m.visible_diffuse=m.visible_glossy=False; m.visible_shadow=False
    random.seed(seed); rnd=random.Random(seed)
    gm=mat('ground',(.055,.036,.022),.95,var=((.022,.028,.014),1.6,.12),bump=('noise',9,1,.09))
    n=130; vs=[];fs=[]
    def gz(x,y): p=min(1,max(0,(abs(x-pathx(y))-.75)/1.4)); return p*(.10+.16*noise.noise(V((x*.7,y*.7,3))))+.035*noise.noise(V((x*2.5,y*2.5,0)))-.012
    def pathx(y): return bend*math.sin(y*.28)
    for i in range(n):
        for j in range(n): x=(j/(n-1)-.5)*34; y=-7+i/(n-1)*36; x=x*abs(x)/17 ; vs.append(V((x,y,gz(x,y))))
    for i in range(n-1):
        for j in range(n-1): a=i*n+j; fs.append((a,a+1,a+n+1,a+n))
    mesh('ground',vs,fs,gm)
    # grass
    gr=[mat('grass%d'%i,c,.7) for i,c in enumerate(((.045,.085,.025),(.10,.11,.035),(.03,.06,.03)))]
    for q in range(3):
        vs=[];fs=[]
        for c in range(620):
            y=rnd.uniform(-4,17); x=rnd.choice((-1,1))*(rnd.random()**1.5*6.5+.62)+pathx(y); z=gz(x,y)
            for b in range(rnd.randint(6,13)):
                a=rnd.uniform(0,2*pi); h=rnd.uniform(.10,.34)*min(1,(abs(x-pathx(y))-.3)); le=rnd.uniform(.03,.17); bx=x+rnd.gauss(0,.05); by=y+rnd.gauss(0,.05); w=.008; k=len(vs); dx,dy=math.cos(a),math.sin(a)
                vs+=[(bx-dy*w,by+dx*w,z-.02),(bx+dy*w,by-dx*w,z-.02),(bx+dx*le*.35+dy*w*.8,by+dy*le*.35-dx*w*.8,z+h*.6),(bx+dx*le*.35-dy*w*.8,by+dy*le*.35+dx*w*.8,z+h*.6),(bx+dx*le,by+dy*le,z+h)]; fs+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
        mesh('grass',vs,fs,gr[q])
    st=mat('stone',(.10,.105,.11),.85,var=((.045,.06,.045),5,.2),bump=('noise',14,.8,.03))
    for i in range(34):
        y=rnd.uniform(-2.5,12); x=pathx(y)+rnd.choice((-1,1))*rnd.uniform(.65,2.6); r=rnd.uniform(.04,.17); k=rnd.random()*50
        sphere('st',None,(x,y,gz(x,y)+r*.25),st,fn=lambda v:V((v.x*r*1.3,v.y*r,v.z*r*.75))*(1+.45*noise.noise(v*1.6+V((k,0,0)))),n=20)
    # banyan trees
    bk=mat('banyan',(.13,.10,.08),.9,var=((.035,.032,.028),5,.2),bump=('noise',11,1,.07)); lf=[mat('leaf%d'%i,c,1.0) for i,c in enumerate(((.022,.055,.022),(.035,.07,.03),(.015,.035,.022)))]
    def tree(cx,cy,sc,sd,det=1):
        rr=random.Random(sd); 
        for i in range(int(22*det)):
            a=2*pi*i/(22*det)+rr.uniform(-.12,.12); r0=rr.uniform(.62,.95)*sc; r1=rr.uniform(.22,.40)*sc; tw=rr.uniform(.35,.9); pts=[]
            for k in range(7):
                t=k/6; r=(r0-r1)*(1-t)**2.6+r1+(.9*sc*max(0,t-.72)*3); aa=a+tw*t+rr.uniform(-.07,.07); pts.append((cx+r*math.cos(aa),cy+r*math.sin(aa),-.12+t*4.6*sc))
            tube('bt',pts,.125*sc,bk,rad=[rr.uniform(.9,1.3),.95,.9,.95,.9,.85,.6],ru=6)
        for i in range(int(30*det)):
            a=rr.uniform(0,2*pi); r=rr.uniform(.7,2.7)*sc; x=cx+r*math.cos(a); y=cy+r*math.sin(a); e=rr.choice((0,0,.7,1.3,1.8))*sc
            tube('rt',[(x+rr.uniform(-.1,.1),y,4.9*sc),(x+rr.uniform(-.12,.12),y+rr.uniform(-.1,.1),3.2*sc),(x+rr.uniform(-.08,.08),y,1.9*sc),(x,y,e-.05)],rr.choice((.012,.018,.03))*sc,bk,rad=[1.2,1,.9,.6],ru=5,res=2)
        for q in range(3):
            vs=[];fs=[]
            for c in range(int(60*det)):
                a=rr.uniform(0,2*pi); r=rr.uniform(.2,3.3)*sc; C=V((cx+r*math.cos(a),cy+r*math.sin(a),(4.35+rr.uniform(-.5,1.5)-.10*r)*sc))
                for l in range(70):
                    p=C+V((rr.gauss(0,.32),rr.gauss(0,.32),rr.gauss(0,.20)))*sc; u=V((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(-.6,.6))).normalized(); v=u.cross(V((rr.gauss(0,1),rr.gauss(0,1),1))).normalized(); L_=rr.uniform(.055,.095)*sc; k=len(vs)
                    vs+=[p-u*L_*.6,p+v*L_*.42,p+u*L_,p-v*L_*.42]; fs.append((k,k+1,k+2,k+3))
            mesh('lv',vs,fs,lf[q],smooth=False)
    for a in trees or ((-1.42,3.0,.90,4),(1.75,5.0,1.0,9),(-2.6,8.0,1.1,12,.6),(2.3,11.5,1.2,5,.6),(5.2,9,1.2,15,.5),(-1.9,15.5,1.3,21,.5),(-5.5,5.5,1.2,31,.5)): tree(*a)
    # fog sheets
    fm=bpy.data.materials.new('sheet'); fm.use_nodes=True; N=fm.node_tree.nodes; L=fm.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); mx=N.new('ShaderNodeMixShader'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(.055,.16,.20,1)
    tc=N.new('ShaderNodeTexCoord'); ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.55; ns.inputs['Detail'].default_value=4; L.new(tc.outputs['Object'],ns.inputs[0]); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'],sp.inputs[0])
    rp=N.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(0,0,0,1); e[1].position=1; e[1].color=(0,0,0,1); q=e.new(.22); q.color=(1,1,1,1); L.new(sp.outputs[1],rp.inputs[0])
    rn=N.new('ShaderNodeValToRGB'); rn.color_ramp.elements[0].position=.38; rn.color_ramp.elements[1].position=.75; L.new(ns.outputs[0],rn.inputs[0])
    mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(rp.outputs[0],mu.inputs[0]); L.new(rn.outputs[0],mu.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.55; L.new(mu.outputs[0],m2.inputs[0])
    L.new(m2.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0])
    sh=[]
    for y,h in fogy:
        f=mesh('fogs',[(-14,0,0),(14,0,0),(14,0,h),(-14,0,h)],[(0,1,2,3)],fm,uvs=[(0,0),(1,0),(1,1),(0,1)]); f.location=(0,y,-.1); f.visible_shadow=f.visible_diffuse=f.visible_glossy=False; sh.append(f)
    return sh
def light(name,loc,target,col,e,size):
    d=bpy.data.lights.new(name,'AREA'); d.color=col; d.energy=e; d.size=size; o=link(bpy.data.objects.new(name,d)); o.location=loc; o.rotation_euler=(V(loc)-V(target)).to_track_quat('Z','Y').to_euler(); return o
def camera():
    c=bpy.data.cameras.new('cam'); o=link(bpy.data.objects.new('cam',c)); bpy.context.scene.camera=o; c.sensor_fit='VERTICAL'; c.sensor_height=36; return o
def aim(cam,loc,tgt,lens=50,roll=0,focus=None,f=2.0):
    cam.location=loc; q=(V(tgt)-V(loc)).to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q@Quaternion((0,0,1),roll); cam.data.lens=lens
    cam.data.dof.use_dof=focus is not None
    if focus is not None: cam.data.dof.focus_distance=(V(focus)-V(loc)).length; cam.data.dof.aperture_fstop=f
def grade(src,dst=None,size=None):
    from PIL import Image, ImageFilter
    im=Image.open(src).convert('RGB')
    if size: im=im.resize(size,Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)/255; h,w=a.shape[:2]
    b=np.clip(a-.62,0,1)*2.2; B=0
    for r,k in ((w*.012,.5),(w*.04,.45),(w*.10,.40)): B=B+k*np.asarray(Image.fromarray((np.clip(b,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
    a=1-(1-a)*(1-np.clip(B,0,.9))
    y,x=np.mgrid[0:h,0:w]; d=((x/w-.5)**2*1.1+(y/h-.5)**2*.9)**.5; a*=(1-.55*np.clip((d-.28)/.45,0,1)**1.6)[...,None]
    Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(dst or src,quality=94)

# ---------- textured plane
def pic(name,path,w,h,parent=None,rough=.6,emit=0,bend=0,solid=0,fog=True):
    m=mat(name,(1,1,1),rough,fog=fog); N=m.node_tree.nodes; L=m.node_tree.links; im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(path); p=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    L.new(im.outputs[0],p.inputs['Base Color'])
    if emit: L.new(im.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    k=9; vs=[];uv=[];fs=[]
    for j in range(2):
        for i in range(k): u=i/(k-1); vs.append((w*(u-.5),bend*(1-(2*u-1)**2),h*(j-.5))); uv.append((u,j))
    for i in range(k-1): fs.append((i,i+1,i+1+k,i+k))
    return mesh(name,vs,fs,m,parent,uvs=uv,solid=solid)
class Garden:
    """gate at y=GY; bulbs strung toward -y; iron leaves hinged"""
    def __init__(s,tex,GY=4.2):
        br=mat('brick',(.30,.115,.070),.9,var=((.17,.07,.05),6,.2),bump=('noise',16,.9,.03)); pl=mat('plas',(.52,.44,.33),.9,var=((.25,.24,.19),2.2,.18),bump=('noise',12,.6,.02)); ir=mat('gate',(.035,.05,.05),.45,metal=.6,var=((.14,.06,.03),7,.12)); gold=mat('gg',(.55,.36,.12),.4,metal=.7)
        s.b_on=emis('bon',(1,.60,.22),14); s.b_off=mat('boff',(.30,.25,.18),.25,coat=.6); wire=mat('gw',(.01,.01,.01),.6); s.GY=GY
        def box(n,c,sz,m,par=None):
            x,y,z=[q/2 for q in sz]; o=mesh(n,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,par,smooth=False); o.location=c; b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=2; return o
        s.box=box
        s.plamp=[]
        for sx in (-1,1):
            box('pil',(sx*1.45,GY,1.35),(.52,.52,2.9),pl); box('pb',(sx*1.45,GY,.2),(.62,.62,.45),br); box('pc',(sx*1.45,GY,2.84),(.68,.68,.14),gold)
            o=sphere('pl',(.17,.17,.17),(sx*1.45,GY,3.08),s.b_off,n=28); s.plamp.append(o)
            box('wall',(sx*4.8,GY+.05,.85),(6.2,.28,1.9),br); box('wc',(sx*4.8,GY+.05,1.84),(6.2,.36,.10),pl)
        box('sb',(0,GY-.02,3.02),(2.30,.10,.56),ir); g=pic('signp',tex+'/sign.png',2.22,.50); g.location=(0,GY-.09,3.02)
        s.leaf=[]
        for sx in (-1,1):
            h=empty('hinge',None,(sx*1.19,GY,0)); s.leaf.append((sx,h)); W=1.17
            for z in (.12,1.0,1.95): box('rl',(-sx*W/2,0,z),(W,.045,.055),ir,h)
            for i in range(9): x=-sx*(.03+i*(W-.06)/8); tp=2.05+.28*math.sin((i/8)*pi/2); tube('bar',[(x,0,.05),(x,0,tp)],.015,ir,h,res=2,ru=1); sphere('tip',(.026,.026,.06),(x,0,tp+.03),gold,h,n=10)
            for i in range(4):
                x=-sx*(.17+i*.28); tube('scr',[(x+.09*math.cos(a),0,1.47+.20*math.sin(a)) for a in [2*pi*q/8 for q in range(8)]],.010,gold,h,cyc=True,res=2,ru=5)
        n=pic('notice',tex+'/band.png',.62,.29,s.leaf[0][1]); n.location=(.72,-.05,1.24); n.rotation_euler=(0,.05,0); s.notice=n
        # bulb strings
        s.bulbs=[]; s.wires=[]
        def string(a,b,sag,n):
            a,b=V(a),V(b); P=[a.lerp(b,i/12)-V((0,0,sag*4*(i/12)*(1-i/12))) for i in range(13)]; s.wires.append((max(a.y,b.y),tube('wr',P,.006,wire,res=1,ru=3).o))
            for i in range(n): u=(i+.5)/n; p=a.lerp(b,u)-V((0,0,sag*4*u*(1-u)+.05)); s.bulbs.append((p.y,sphere('bulb',(.034,.034,.045),p,s.b_off,n=12)))
        for sx in (-1,1):
            tops=[(sx*1.45,GY-.2,2.9),(sx*1.75,GY-2.6,2.75),(sx*1.9,GY-5.2,2.85),(sx*2.0,GY-8,2.9)]
            for a,b in zip(tops,tops[1:]): string(a,b,.32,11)
            for q in tops[1:]: tube('pole',[(q[0],q[1],0),(q[0],q[1],q[2]+.1)],.035,ir,res=2,ru=1)
        for k in (0,1): y=GY-2.6*(k+1); string((-1.8,y,2.78),(1.8,y,2.78),.42,14)
        s.ld=[]
        for y,z in ((GY-.8,2.3),(GY-3.4,2.3)):
            l=bpy.data.lights.new('gl','POINT'); l.color=(1,.55,.24); l.shadow_soft_size=.5; l.energy=0; s.ld.append(l); link(bpy.data.objects.new('gl',l)).location=(0,y,z)
        l=bpy.data.lights.new('bk','AREA'); l.size=2.6; l.color=(1,.50,.20); l.energy=0; s.back=l; o=link(bpy.data.objects.new('bk',l)); o.location=(0,GY+4.5,2.0); o.rotation_euler=(pi/2+.05,0,0); o.visible_camera=False
        # plastic chairs stack + stool
        ch=mat('chr',(.42,.03,.025),.4,coat=.3)
        for sx,y,n in ((-1.75,GY-1.2,6),(1.85,GY-1.7,4)):
            for k in range(n):
                z=.42+k*.085; box('seat',(sx,y,z),(.42,.42,.03),ch); bk=box('bkr',(sx,y+.20,z+.26),(.42,.03,.44),ch); bk.rotation_euler=(-.15,0,0)
            for dx in (-.18,.18):
                for dy in (-.18,.18): tube('lg',[(sx+dx,y+dy,.42),(sx+dx*1.15,y+dy*1.15,0)],.018,ch,res=1,ru=1)
    def set(s,open=0,on=0,glow=0):
        for sx,h in s.leaf: h.rotation_euler=(0,0,-sx*open*1.45)
        ys=sorted((b[0] for b in s.bulbs),reverse=True); c=int(on*len(ys)); thr=ys[c-1] if c else 1e9
        for y,o in s.bulbs:
            m=s.b_on if (c and y>=thr) else s.b_off
            if o.data.materials[0]!=m: o.data.materials[0]=m
        for o in s.plamp: o.data.materials[0]=s.b_on if on>.05 else s.b_off
        s.ld[0].energy=55*min(1,on*2); s.ld[1].energy=55*max(0,on*2-1); s.back.energy=260*glow
class Baraati:
    """faceless band man. kind: lamp / dhol / trumpet"""
    M=None
    def __init__(s,kind,seed=0):
        if Baraati.M is None:
            Baraati.M=dict(uni=mat('uni',(.20,.008,.018),.7,sheen=.3,bump=('noise',80,.3,.005)),gold=mat('ug',(.85,.55,.15),.3,metal=.9),wh=mat('uw',(.50,.46,.38),.8),sk=mat('usk',(.27,.29,.28),.5,sss=.15,var=((.17,.20,.20),5,.2)),
              saf=mat('usaf',(.75,.30,.02),.8,sheen=.4),shoe=mat('ush',(.33,.16,.04),.4),drum=mat('ud',(.35,.10,.03),.5),skin=mat('uds',(.60,.50,.36),.6),lamp=emis('ulamp',(1,.62,.26),16),dk=mat('udk',(.05,.055,.055),.7))
        m=s.m=Baraati.M; s.kind=kind; R=s.root=empty('br'); s.seed=seed
        loft('u',dense([(.66,.285,.235,0,0),(.80,.225,.18,0,0),(1.08,.27,.20,0,0),(1.22,.20,.15,0,0),(1.30,.075,.075,0,0),(1.42,.07,.07,0,0)],6),m['uni'],R,n=40)
        loft('ub',[(.79,.235,.19,0,0),(.85,.235,.19,0,0)],m['gold'],R,cap=False,n=40)
        for k in range(5): tube('ubr',[(-.13,-.165-.008*k,1.14-.062*k),(0,-.215,1.12-.062*k),(.13,-.165-.008*k,1.14-.062*k)],.010,m['gold'],R,res=2)
        for sx in (-1,1): sphere('ep',(.085,.075,.035),(sx*.235,0,1.20),m['gold'],R,n=16)
        s.h=empty('bh',R,(0,-.02,1.40))
        def hf(v): return V((v.x*.20*(1-.22*max(0,-v.z)),v.y*.20-(.02 if v.y<0 else 0),v.z*.255))
        sphere('bf',None,(0,0,.22),m['sk'],s.h,fn=hf,n=40)
        for sx in (-1,1): sphere('hol',(.052,.018,.042),(sx*.078,-.198,.245),m['dk'],s.h,n=18)
        rr=random.Random(seed)
        for k,(r,z,d) in enumerate(((.205,.34,.055),(.195,.40,.055),(.15,.455,.055),(.07,.49,.05))): tube('bs',[(r*math.cos(a),r*math.sin(a),z+.03*math.cos(a+k*1.3+seed)) for a in [2*pi*i/10 for i in range(10)]],d,m['saf'],s.h,cyc=True,res=3)
        tube('bk',[(0,-.20,.42),(.02,-.20,.55),(.07,-.18,.66)],.014,m['gold'],s.h,rad=[.6,1.8,.3]); tube('btl',[(.05,.18,.40),(.10,.26,.2),(.09,.27,-.15)],.04,m['saf'],s.h)
        s.arm=[Tube('ba',3,.058,m['uni']) for _ in range(2)]; s.hd=[sphere('bhd',(.055,.055,.065),(0,0,0),m['sk'],None,n=18) for _ in range(2)]
        s.leg=[Tube('bl',3,.072,m['wh']) for _ in range(2)]; s.ft=[]
        for i in range(2):  # toes point BACK (+y)
            e=empty('bft',R); sphere('bs1',(.062,.135,.048),(0,.075,.045),m['shoe'],e,n=20); tube('curl',[(0,.18,.05),(0,.235,.075),(0,.225,.13)],.020,m['shoe'],e,rad=[1.4,.9,.3]); tube('trim',[(.055*math.cos(a),.0+.05*math.sin(a),.085) for a in [2*pi*q/8 for q in range(8)]],.008,m['gold'],e,cyc=True); s.ft.append(e)
        P=s.prop=empty('prop',R); s.lt=None
        if kind=='lamp':
            P.location=(0,0,2.02); loft('lb',[(-.03,.17,.17,0,0),(.02,.19,.19,0,0),(.04,.10,.10,0,0)],m['gold'],P,n=24); tube('ls',[(0,0,0),(0,0,.62)],.022,m['gold'],P)
            for z,r,n in ((.20,.27,7),(.42,.19,5)):
                for i in range(n):
                    a=2*pi*i/n+z*5; tube('la',[(0,0,z-.03),(r*.6*math.cos(a),r*.6*math.sin(a),z-.08),(r*math.cos(a),r*math.sin(a),z+.02)],.011,m['gold'],P,res=2); sphere('ll',(.036,.036,.060),(r*math.cos(a),r*math.sin(a),z+.085),m['lamp'],P,n=12)
            sphere('lf',(.045,.045,.075),(0,0,.68),m['lamp'],P,n=12)
            l=bpy.data.lights.new('bl','POINT'); l.color=(1,.58,.25); l.energy=20; l.shadow_soft_size=.2; o=link(bpy.data.objects.new('bl',l),P); o.location=(0,-.35,.35); s.lt=l
        elif kind=='dhol':
            P.location=(0,-.40,.95); P.rotation_euler=(0,pi/2-.18,0); loft('dh',dense([(-.34,.17,.17,0,0),(0,.225,.225,0,0),(.34,.17,.17,0,0)],5),m['drum'],P,n=32)
            for z in (-.345,.345): sphere('ds',(.17,.17,.012),(0,0,z),m['skin'],P,n=28); 
            for z in (-.33,.33): tube('dr',[(.178*math.cos(a),.178*math.sin(a),z) for a in [2*pi*q/12 for q in range(12)]],.016,m['gold'],P,cyc=True)
            for i in range(9): a=2*pi*i/9; tube('dl',[(.18*math.cos(a),.18*math.sin(a),-.33),(.235*math.cos(a+.2),.235*math.sin(a+.2),0),(.18*math.cos(a+.4),.18*math.sin(a+.4),.33)],.007,m['wh'],P,res=1)
            s.stick=[tube('stk',[(0,0,0),(0,-.02,-.34)],.012,m['skin'],s.hd[i]) for i in range(2)]
        else:
            P.location=(0,-.24,1.56); P.rotation_euler=(-1.75,0,0); loft('tr',dense([(0,.014,.014,0,0),(.42,.022,.022,0,0),(.60,.050,.050,0,0),(.70,.135,.135,0,0)],6),m['gold'],P,n=28,cap=False,solid=.004); tube('tl',[(0,-.02,.10),(0,-.10,.14),(0,-.10,.34),(0,-.02,.38)],.013,m['gold'],P)
    def pose(s,pos,yaw=0,t=0,float_=.09,hide=False):
        s.root.location=(pos[0],pos[1],pos[2]+float_+.03*math.sin(t*3+s.seed)); b=math.sin(t*2*pi*1.9+s.seed*0); s.root.rotation_euler=(0,.05*math.sin(t*2*pi*.95+s.seed),yaw); s.h.rotation_euler=(.06*b,.22*math.sin(t*1.1+s.seed*2),.1*math.sin(t*.9+s.seed))
        bpy.context.view_layer.update(); M=s.root.matrix_world; F=M.to_3x3()
        if s.kind=='lamp': tg=[(-.20,-.04,1.98),(.20,-.04,1.98)]
        elif s.kind=='dhol': tg=[(-.42,-.52,1.10+.10*max(0,b)),(.42,-.52,1.10+.10*max(0,-b))]
        else: tg=[(-.05,-.42,1.50),(.05,-.52,1.50)]
        for i,sx in enumerate((-1,1)):
            sh=V((sx*.24,0,1.16)); el,wr=ik(sh,V(tg[i]),.32,.32,V((sx,.2,-.5 if s.kind!='lamp' else .1))); s.arm[i].set([M@sh,M@el,M@wr],[1.1,1,.85]); s.hd[i].location=M@wr; s.hd[i].rotation_euler=(0,0,yaw)
            fy=.10*math.sin(t*2*pi*.95+i*pi+s.seed); s.ft[i].location=(sx*.11,fy,0); hp=V((sx*.11,0,.74)); s.leg[i].set([M@hp,M@V((sx*.12,fy*.5-.03,.42)),M@V((sx*.11,fy,.10))],[1.1,.95,.75])
def baraat(): return [Baraati(k,i) for i,k in enumerate(('lamp','dhol','trumpet','lamp','trumpet','dhol'))]
