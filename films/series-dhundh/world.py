"""Places of धुंध का घर: cheed forest, mud track, Milestone 44, dak bungalow. Textures: Poly Haven / ambientCG, CC0."""
from cast import *; from PIL import Image as PI, ImageFilter
E_='/home/claude/h3d/lib/env/'; S_='/home/claude/h3d/lib/scans/'
def img(p,cs='sRGB'): i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name=cs; return i
def pbr(n,col,nor=None,rough=None,sc=1,tint=(1,1,1),bump=1,wet=0,rv=.8,box=True,disp=None,bright=1,uv=False):
    m,N,L,p=newmat(n); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,)*3; L.new(tc.outputs['UV' if uv else 'Object'],mp.inputs[0])
    def T_(f,cs='sRGB'): t=N.new('ShaderNodeTexImage'); t.image=img(f,cs); L.new(mp.outputs[0],t.inputs[0]); (setattr(t,'projection','BOX'),setattr(t,'projection_blend',.25)) if box and not uv else None; return t
    c=T_(col); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*[q*bright*(1-.45*wet) for q in tint],1); L.new(c.outputs[0],mx.inputs[6]); L.new(mx.outputs[2],p.inputs['Base Color'])
    if rough: r=T_(rough,'Non-Color'); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=1-.6*wet; L.new(r.outputs[0],mm.inputs[0]); L.new(mm.outputs[0],p.inputs['Roughness'])
    else: p.inputs['Roughness'].default_value=rv*(1-.6*wet)
    if nor: t=T_(nor,'Non-Color'); q=N.new('ShaderNodeNormalMap'); q.inputs['Strength'].default_value=bump; L.new(t.outputs[0],q.inputs['Color']); L.new(q.outputs[0],p.inputs['Normal'])
    p.inputs['Specular IOR Level'].default_value=.3+.3*wet; return m
def ph(n,k,**kw): d=f'{E_}{n}_2k_jpg/{n}_'; f=lambda x:next((d+q+'_2k.jpg' for q in x if os.path.exists(d+q+'_2k.jpg')),None); return pbr(n,f(('diff',)),f(('nor',)),f(('rough',)),**kw)
def acg(n,**kw): d=f'{E_}{n}_2K-JPG/{n}_2K_'; return pbr(n,d+'Color.jpg',d+'Normal.jpg' if os.path.exists(d+'Normal.jpg') else (d+'NormalGL.jpg' if os.path.exists(d+'NormalGL.jpg') else None),d+'Roughness.jpg',**kw)
def scan(n,**kw): return pbr(n,S_+n+'-color.webp',S_+n+'-normal.webp',None,**kw)
def leafmat(f,tint=(1,1,1),bright=1):
    m,N,L,p=newmat('leaf'); t=N.new('ShaderNodeTexImage'); t.image=img(f); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*[q*bright for q in tint],1); L.new(t.outputs[0],mx.inputs[6]); L.new(mx.outputs[2],p.inputs['Base Color']); L.new(t.outputs[1],p.inputs['Alpha']); p.inputs['Roughness'].default_value=.5; p.inputs['Subsurface Weight'].default_value=0; return m
def gh(x,y,amp=.10): return amp*(1.0*math.sin(x*.55+1.3)*math.cos(y*.43)+.45*math.sin(x*1.7+y*1.1)+.22*math.sin(x*3.9-y*3.1+2))
def terrain(m,x=(-22,22),y=(-8,46),n=(180,220),amp=.10,road=None,bank=.55,rh=0):   # road(y)->(centre x, half width)
    V_=[];H_=[]
    for j in range(n[1]):
        yy=y[0]+(y[1]-y[0])*(j/(n[1]-1))**1.25
        for i in range(n[0]):
            u=i/(n[0]-1)*2-1; xx=(x[1] if u>0 else -x[0])*abs(u)**1.7*(1 if u>0 else -1); z=gh(xx,yy,amp)
            if road:
                c,w=road(yy); d=abs(xx-c); k=min(1,max(0,(d-w)/.9)); k=k*k*(3-2*k); z=z*k+k*bank*min(1,(d-w)/6)*(1+.3*math.sin(yy*.7+xx))+(1-k)*(-.05+.022*math.sin(xx*9+yy*.6)+.020*math.sin(yy*3.3+xx*2)-.05*math.exp(-((d-w*.52)/.14)**2)+.03*math.exp(-(d/.22)**2))
            V_.append((xx,yy,z))
    f=[(j*n[0]+i,j*n[0]+i+1,j*n[0]+n[0]+i+1,j*n[0]+n[0]+i) for j in range(n[1]-1) for i in range(n[0]-1)]; o=meshob('ground',V_,f,m)
    if road:   # the wet track lies on top and fades out at its edges
        a=np.array(V_); c=np.array([road(v)[0] for v in a[:,1]]); w=np.array([road(v)[1] for v in a[:,1]]); d=(np.abs(a[:,0]-c)-w); fs=[q for q in f if min(d[k] for k in q)<.45]; u=sorted(set(k for q in fs for k in q)); mp={k:n_ for n_,k in enumerate(u)}; mm=mudmat(); r=meshob('track',[(V_[k][0],V_[k][1],V_[k][2]+.006) for k in u],[tuple(mp[k] for k in q) for q in fs],mm); at=r.data.attributes.new('edge','FLOAT','POINT'); at.data.foreach_set('value',[float(d[k]) for k in u]); N=mm.node_tree.nodes; L=mm.node_tree.links; p=[q for q in N if q.type=='BSDF_PRINCIPLED'][0]; A_=N.new('ShaderNodeAttribute'); A_.attribute_name='edge'; n_=N.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value=2.6; n_.inputs['Detail'].default_value=7; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],n_.inputs[0]); m1=N.new('ShaderNodeMath'); m1.operation='MULTIPLY_ADD'; m1.inputs[1].default_value=-1.1; m1.inputs[2].default_value=.45; L.new(n_.outputs[0],m1.inputs[0]); m2=N.new('ShaderNodeMath'); L.new(m1.outputs[0],m2.inputs[0]); L.new(A_.outputs['Fac'],m2.inputs[1]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.14; mr.inputs[2].default_value=-.06; L.new(m2.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],p.inputs['Alpha'])
    return o
def zat(o):
    b=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()); 
    def f(x,y): h_=b.ray_cast(V((x,y,20)),V((0,0,-1))); return h_[0].z if h_[0] else 0
    return f
def trunk(x,y,z,r,hgt,m,seed,lean=.03,par=None):
    rr=np.random.default_rng(seed); n,k=20,26; V_=[]; lx,ly=rr.normal(0,lean,2); ph_=rr.uniform(0,6.28,4)
    for j in range(k):
        t=j/(k-1); h_=hgt*t**1.3; R=r*(1-.55*t)*(1+.65*math.exp(-h_/.35)); cx=x+lx*h_+.10*math.sin(h_*.35+ph_[0]); cy=y+ly*h_+.10*math.sin(h_*.3+ph_[1])
        for i in range(n): a=2*math.pi*i/n; q=R*(1+.07*math.sin(3*a+ph_[2]+h_*.4)+.05*math.sin(7*a+h_*1.2)+.18*math.exp(-h_/.3)*math.sin(4*a+ph_[3])); V_.append((cx+q*math.cos(a),cy+q*math.sin(a),z-.15+h_))
    f=[(j*n+i,j*n+(i+1)%n,j*n+n+(i+1)%n,j*n+n+i) for j in range(k-1) for i in range(n)]; me=bpy.data.meshes.new('trunk'); me.from_pydata(V_,[],f); u=me.uv_layers.new(name='uv'); uv=[]; w=max(1,round(2*math.pi*r/.9))
    for j in range(k-1):
        for i in range(n): a,b=hgt*(j/(k-1))**1.3/2.0,hgt*((j+1)/(k-1))**1.3/2.0; uv+=[i/n*w,a,(i+1)/n*w,a,(i+1)/n*w,b,i/n*w,b]
    u.data.foreach_set('uv',uv); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(m); o=link(bpy.data.objects.new('trunk',me)); return lambda h_:V((x+lx*h_+.10*math.sin(h_*.35+ph_[0]),y+ly*h_+.10*math.sin(h_*.3+ph_[1]),z-.15+h_))
class Cards:   # many textured leaf cards in one mesh
    def __init__(s,m): s.m=m; s.v=[];s.f=[];s.u=[]
    def add(s,p,d,up,L,W,bend_=0):
        d=V(d).normalized(); sd=d.cross(V(up)).normalized(); nn=sd.cross(d); k=len(s.v); p=V(p); a=p-sd*W/2; b=p+sd*W/2; m1=p+d*L*.55+nn*bend_*L*.35; e=p+d*L-nn*bend_*L*.3; s.v+=[a,b,m1-sd*W/2,m1+sd*W/2,e-sd*W/2,e+sd*W/2]; s.f+=[(k,k+1,k+3,k+2),(k+2,k+3,k+5,k+4)]; s.u+=[0,0,1,0,1,.55,0,.55,0,.55,1,.55,1,1,0,1]
    def done(s): me=bpy.data.meshes.new('cards'); me.from_pydata([tuple(q) for q in s.v],[],s.f); u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',s.u); me.materials.append(s.m); return link(bpy.data.objects.new('cards',me))
def forest(z,road=None,n=70,seed=1,y=(1,40),spread=.55,clear=1.2,keep=None,near=(),wet=.4,crown=True,ferns=160):
    rr=np.random.default_rng(seed); bk=[ph('bark_brown_02',1,sc=1,uv=True,wet=wet,bump=1.6,tint=(1.0,.82,.70)),scan('knotted_pine_bark',sc=1,uv=True,wet=wet,bump=1.6)]; sp=Cards(leafmat(S_+'pine_tree_01-sprig.webp',(.75,.95,.70),.75)); fe=Cards(leafmat(S_+'fern_02-frond.webp',(.8,1,.7),.75)); gr=Cards(leafmat(S_+'grass_medium_02-blade.webp',(.85,.95,.6),.6)); T_=[]; P=list(near)
    while len(P)<n+len(near):
        yy=y[0]+(y[1]-y[0])*rr.random()**.8; xx=rr.uniform(-1,1)*(3.0+yy*spread); c,w=road(yy) if road else (0,.6)
        if abs(xx-c)<w+clear or (keep and not keep(xx,yy)) or any(abs(xx-a[0])<.7 and abs(yy-a[1])<.7 for a in P): continue
        P.append((xx,yy))
    for i,p in enumerate(P):
        xx,yy=p[:2]; r=p[2] if len(p)>2 else rr.uniform(.13,.30); H_=rr.uniform(13,19); g=trunk(xx,yy,z(xx,yy),r,H_,bk[i%2],seed*100+i); T_.append((xx,yy,r))
        for q in range(rr.integers(3,8)):   # dead snags low down, live boughs high up
            h_=rr.uniform(1.6,5.5); a=rr.uniform(0,6.28); L=rr.uniform(.25,1.1); b=g(h_); tube([b,b+V((math.cos(a)*L*.6,math.sin(a)*L*.6,.05)),b+V((math.cos(a)*L,math.sin(a)*L,rr.uniform(-.15,.2)))],.014,bk[i%2],rad=[1.4,.8,.15],res=1,ru=2)
        if crown:
            for q in range(16):
                h_=rr.uniform(.30,1)*H_; a=rr.uniform(0,6.28); L=rr.uniform(1.0,2.6)*(1.15-h_/H_*.7); b=g(h_)
                for c_ in range(5): t=(c_+1)/5; e=b+V((math.cos(a)*L*t,math.sin(a)*L*t,-.18*L*t*t)); sp.add(e-V((math.cos(a),math.sin(a),0))*.3,(math.cos(a+rr.normal(0,.7)),math.sin(a+rr.normal(0,.7)),rr.uniform(-.5,.25)),(0,0,1) if rr.random()<.6 else (math.sin(a),-math.cos(a),.4),rr.uniform(.6,1.0),rr.uniform(.45,.7),.3)
    for i in range(ferns):
        yy=rr.uniform(y[0]-3.5,y[0]+12); xx=rr.uniform(-1,1)*(2.5+yy*.6); c,w=road(yy) if road else (0,.5)
        if abs(xx-c)<w+.35 or (keep and not keep(xx,yy)): continue
        zz=z(xx,yy); k=rr.uniform(.35,.75)
        for q in range(rr.integers(6,10)): a=rr.uniform(0,6.28); fe.add((xx,yy,zz),(math.cos(a),math.sin(a),rr.uniform(.5,1.1)),(0,0,1),k*rr.uniform(.8,1.2),k*.42,.45)
    for i in range(ferns*22):
        yy=rr.uniform(y[0]-3.5,y[0]+9); xx=rr.uniform(-1,1)*(2.2+yy*.55); c,w=road(yy) if road else (0,.4)
        if abs(xx-c)<w+.05 and (road or rr.random()<.93): continue
        a=rr.uniform(0,6.28); gr.add((xx,yy,z(xx,yy)-.02),(math.cos(a)*.35,math.sin(a)*.35,1),(math.sin(a),-math.cos(a),0),rr.uniform(.12,.36),.012,.18)
    [q.done() for q in(sp,fe,gr) if q.v]; return T_
def paint(n,col,dirt=(.10,.085,.06),rough=.6,sc=3.2,lo=.50,hi=.72,wet=.3):   # old paint: chips, moss, rain streaks
    m,N,L,p=newmat(n); tc=N.new('ShaderNodeTexCoord'); a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=sc; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.68; L.new(tc.outputs['Object'],a.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; L.new(a.outputs[0],r.inputs[0]); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,9,.9); L.new(tc.outputs['Object'],mp.inputs[0]); st=N.new('ShaderNodeTexNoise'); st.inputs['Scale'].default_value=2.2; st.inputs['Detail'].default_value=5; L.new(mp.outputs[0],st.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.5; r2.inputs[2].default_value=.8; r2.inputs[4].default_value=.65; L.new(st.outputs[0],r2.inputs[0]); mxm=N.new('ShaderNodeMath'); mxm.operation='MAXIMUM'; L.new(r.outputs[0],mxm.inputs[0]); L.new(r2.outputs[0],mxm.inputs[1]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mxm.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(*col,1); mx.inputs[7].default_value=(*dirt,1); L.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Coat Weight'].default_value=wet; p.inputs['Coat Roughness'].default_value=.2; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.004; b.invert=True; L.new(r.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def mudmat():   # wet track: puddles mirror the light
    m=pbr('mud','/home/claude/h3d/lib/ez/dirt_color.jpg','/home/claude/h3d/lib/ez/dirt_normal.jpg',None,sc=.8,tint=(.62,.52,.44),bright=.75,wet=.3,rv=.75,bump=1.4); N=m.node_tree.nodes; L=m.node_tree.links; p=[q for q in N if q.type=='BSDF_PRINCIPLED'][0]; g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],x.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],n.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.14; L.new(n.outputs[0],a.inputs[0]); L.new(x.outputs[2],a.inputs[2]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-.012; r.inputs[2].default_value=.008; r.inputs[3].default_value=.03; r.inputs[4].default_value=.55; L.new(a.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Roughness']); q=[k for k in N if k.type=='NORMAL_MAP'][0]; r3=N.new('ShaderNodeMapRange'); r3.inputs[1].default_value=-.012; r3.inputs[2].default_value=.012; r3.inputs[4].default_value=1.4; L.new(a.outputs[0],r3.inputs[0]); L.new(r3.outputs[0],q.inputs['Strength']); mx=[k for k in N if k.type=='MIX'][0]; h=N.new('ShaderNodeHueSaturation'); r4=N.new('ShaderNodeMapRange'); r4.inputs[1].default_value=-.012; r4.inputs[2].default_value=.02; r4.inputs[3].default_value=.35; L.new(a.outputs[0],r4.inputs[0]); L.new(mx.outputs[2],h.inputs['Color']); L.new(r4.outputs[0],h.inputs['Value']); L.new(h.outputs[0],p.inputs['Base Color']); return m
def stone44(p,z,num='44',yaw=0,par=None):   # old yellow-and-white hill-road milestone
    e=empty(par,(p[0],p[1],z),(0,0,yaw)); wh=paint('msw',(.62,.60,.53)); ye=paint('msy',(.78,.46,.03)); bk=mat('msk',(.012,.012,.012),.7)
    def slab(z0,z1,m,arch=False):
        n=20; w=.21; d=.095; pr=[(-w,z0),(w,z0)]+([(w,z1),(-w,z1)] if not arch else [(w*math.cos(a),z1+w*.95*math.sin(a)) for a in [math.pi*i/n for i in range(n+1)]]); k=len(pr); v=[(x,-d,q) for x,q in pr]+[(x,d,q) for x,q in pr]; o=meshob('ms',v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],m,e,smooth=False,bevel=.012); return o
    slab(-.3,.52,wh); slab(.521,.62,ye,True); f='/home/claude/h3d/lib/kalam.ttf'; text(num,.25,bk,e,(0,-.0975,.33),ext=.0015,font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'); text('LANSDOWNE',.050,bk,e,(0,-.0975,.60),ext=.001,font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'); text('km',.075,bk,e,(0,-.0975,.145),ext=.001,font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'); return e
# ---------- light, camera, render, fog, rain
def setup(W=1080,H_=1350,spp=48,amb=(.02,.035,.05),amb_e=1,hdr=None,look=0):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.cycles.transparent_max_bounces=24; s.render.resolution_x=W; s.render.resolution_y=H_; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=look; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; N=w.node_tree.nodes; b=N['Background']; b.inputs[0].default_value=(*amb,1); b.inputs[1].default_value=amb_e
    if hdr: t=N.new('ShaderNodeTexEnvironment'); t.image=img(E_+'hdris/'+hdr,'Linear Rec.709'); w.node_tree.links.new(t.outputs[0],b.inputs[0])
    return s
def area(p,t,c,e,sz,spread=None,vis=False): d=bpy.data.lights.new('l','AREA'); d.energy=e; d.color=c; d.size=sz; o=link(bpy.data.objects.new('l',d)); o.location=p; o.rotation_euler=(V(p)-V(t)).to_track_quat('Z','Y').to_euler(); o.visible_camera=vis; (setattr(d,'spread',spread) if spread else None); return o
def spot(p,t,c,e,ang=40,sz=.05,blend=.4): d=bpy.data.lights.new('s','SPOT'); d.energy=e; d.color=c; d.spot_size=math.radians(ang); d.shadow_soft_size=sz; d.spot_blend=blend; o=link(bpy.data.objects.new('s',d)); o.location=p; o.rotation_euler=(V(p)-V(t)).to_track_quat('Z','Y').to_euler(); return o
def point(p,c,e,sz=.1): d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=c; d.shadow_soft_size=sz; o=link(bpy.data.objects.new('p',d)); o.location=p; return o
def camera(p,t,lens=50,f=None,focus=None,roll=0): c=bpy.data.cameras.new('c'); c.lens=lens; o=link(bpy.data.objects.new('c',c)); o.location=p; q=(V(p)-V(t)).to_track_quat('Z','Y'); o.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler(); bpy.context.scene.camera=o; (setattr(c.dof,'use_dof',True),setattr(c.dof,'aperture_fstop',f),setattr(c.dof,'focus_distance',(V(focus or t)-V(p)).length)) if f else None; return o
def render(path):
    s=bpy.context.scene; s.render.image_settings.file_format='PNG'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
    m=bpy.data.materials.new('dist'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); L=m.node_tree.links; o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); c=N.new('ShaderNodeCameraData'); g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeSeparateXYZ'); k=N.new('ShaderNodeCombineXYZ'); a=N.new('ShaderNodeMath'); a.inputs[1].default_value=10; L.new(g.outputs['Position'],x.inputs[0]); L.new(x.outputs[2],a.inputs[0]); q1=N.new('ShaderNodeMath'); q1.operation='MULTIPLY'; q1.inputs[1].default_value=-.05; q2=N.new('ShaderNodeMath'); q2.operation='EXPONENT'; L.new(c.outputs['View Distance'],q1.inputs[0]); L.new(q1.outputs[0],q2.inputs[0]); L.new(q2.outputs[0],k.inputs[0]); L.new(a.outputs[0],k.inputs[1]); L.new(k.outputs[0],e.inputs[0]); L.new(e.outputs[0],o.inputs[0])
    gt=bpy.data.node_groups.new('DIST','ShaderNodeTree'); gt.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader'); GN,GL=gt.nodes,gt.links; go=GN.new('NodeGroupOutput'); mp={}
    for n_ in N:
        if n_.type!='OUTPUT_MATERIAL':
            q=GN.new(n_.bl_idname); mp[n_]=q; q.location=n_.location
            if n_.type=='MATH': q.operation=n_.operation; q.inputs[1].default_value=n_.inputs[1].default_value
    for l_ in L:
        if l_.from_node in mp:
            fs=list(l_.from_node.outputs).index(l_.from_socket); GL.new(mp[l_.from_node].outputs[fs],go.inputs[0] if l_.to_node not in mp else mp[l_.to_node].inputs[list(l_.to_node.inputs).index(l_.to_socket)])
    undo=[]
    for x_ in bpy.data.materials:
        if x_ is m or not x_.node_tree: continue
        XN,XL=x_.node_tree.nodes,x_.node_tree.links; ou=[q for q in XN if q.type=='OUTPUT_MATERIAL']
        if not ou or not ou[0].inputs[0].links: continue
        src=ou[0].inputs[0].links[0].from_socket; g_=XN.new('ShaderNodeGroup'); g_.node_tree=gt; add=[g_]; s_out=g_.outputs[0]; pr=[q for q in XN if q.type=='BSDF_PRINCIPLED']
        if pr and pr[0].inputs['Alpha'].links: tr=XN.new('ShaderNodeBsdfTransparent'); mx=XN.new('ShaderNodeMixShader'); XL.new(pr[0].inputs['Alpha'].links[0].from_socket,mx.inputs[0]); XL.new(tr.outputs[0],mx.inputs[1]); XL.new(s_out,mx.inputs[2]); s_out=mx.outputs[0]; add+=[tr,mx]
        elif x_.name.startswith('beam') or (pr and pr[0].inputs['Transmission Weight'].default_value>.5) or x_.name.startswith('cgl'): tr=XN.new('ShaderNodeBsdfTransparent'); s_out=tr.outputs[0]; add+=[tr]
        XL.new(s_out,ou[0].inputs[0]); undo.append((x_,ou[0],src,add))
    v=bpy.context.view_layer; sp=s.cycles.samples; den=s.cycles.use_denoising; s.cycles.samples=10; s.cycles.use_denoising=False; dof=s.camera.data.dof.use_dof; s.camera.data.dof.use_dof=False; bg=s.world.node_tree.nodes['Background']; st=bg.inputs[1].default_value; bg.inputs[1].default_value=0; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.filepath=path[:-4]+'_d.exr'; lt=[(q,q.hide_render) for q in bpy.data.objects if q.type=='LIGHT']; [setattr(q,'hide_render',True) for q,_ in lt]; bpy.ops.render.render(write_still=True)
    for x_,ou_,src,add in undo: x_.node_tree.links.new(src,ou_.inputs[0]); [x_.node_tree.nodes.remove(q) for q in add]
    s.cycles.samples=sp; s.cycles.use_denoising=den; s.camera.data.dof.use_dof=dof; bg.inputs[1].default_value=st; [setattr(q,'hide_render',z_) for q,z_ in lt]; i=bpy.data.images.load(path[:-4]+'_d.exr'); W,H_=i.size; a=np.zeros(W*H_*4,np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); a=a.reshape(H_,W,4)[::-1].copy(); a[...,0]=np.where(a[...,0]<1e-5,200,-np.log(np.maximum(a[...,0],1e-6))/.05); np.save(path[:-4]+'_d.npy',a[...,:2]); s.render.image_settings.file_format='PNG'
def nz2(W,H_,sc,seed): r=np.random.default_rng(seed); a=PI.fromarray((r.random((max(2,int(H_/sc)),max(2,int(W/sc))))*255).astype('uint8')).resize((W,H_),PI.BICUBIC); return np.asarray(a).astype(float)/255
def comp(path,out,fog=(.10,.16,.19),dens=.035,start=2,low=.0,glows=(),rain=0,seed=1,vig=.45,grade=(1,1,1),lift=0,grain=.012,sat=1,smoke=0):   # glows: (px,py,radius,color,strength)
    I=np.asarray(PI.open(path).convert('RGB')).astype(float)/255; H_,W,_=I.shape; L=I**2.2; d=np.load(path[:-4]+'_d.npy').astype(float); D=d[...,0]; D=np.where(D<.05,200,D); z=np.where(D>=200,6,d[...,1]-10); n=.55*nz2(W,H_,W/3,seed)+.3*nz2(W,H_,W/7,seed+1)+.15*nz2(W,H_,W/16,seed+2); dn=dens*(.55+.9*n)+low*np.exp(-np.clip(z,0,9)/.55)*(.4+1.1*n); T_=np.exp(-np.clip(D-start,0,None)*dn)[...,None]; F=np.array(fog)[None,None]*(.75+.5*n[...,None]); Y,X=np.mgrid[0:H_,0:W]
    for gx,gy,r,c,k in glows: q=np.hypot(X-gx*W,Y-gy*H_)/(r*W); F=F+np.array(c)*k*(np.exp(-q*2.2))[...,None]
    L=L*T_+F*(1-T_)
    for gx,gy,r,c,k in glows: q=np.hypot(X-gx*W,Y-gy*H_)/(r*W); L=L+np.array(c)*k*.16*(np.exp(-q*3.2))[...,None]
    if rain:
        r=np.random.default_rng(seed)
        for ln,w,a,cnt,bl in((26,1,.10,900,.5),(60,2,.13,420,.9),(130,3,.12,110,2.0)):
            ly=PI.new('L',(W,H_)); from PIL import ImageDraw; dr=ImageDraw.Draw(ly)
            for _ in range(int(cnt*rain)): x,y=r.uniform(-60,W+60),r.uniform(-100,H_); l=ln*r.uniform(.6,1.3)*W/1080; dr.line((x,y,x-l*.10,y+l),fill=int(255*r.uniform(.4,1)),width=max(1,round(w*W/1080)))
            q=np.asarray(ly.filter(ImageFilter.GaussianBlur(bl*W/1080))).astype(float)[...,None]/255; amb=np.asarray(PI.fromarray((np.clip(L,0,1)**(1/2.2)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/12))).astype(float)/255; L=L+q*a*(.10+amb**1.6*1.6)
    bl=np.asarray(PI.fromarray((np.clip(L-.55,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/45))).astype(float)/255; L=L+bl*.7; q=np.hypot((X-W/2)/(W*.75),(Y-H_/2)/(H_*.72)); L=L*(1-vig*np.clip(q-.35,0,1)**1.5)[...,None]*np.array(grade)+lift; g=L.mean(2,keepdims=True); L=g+(L-g)*sat; I=np.clip(L,0,1)**(1/2.2)+np.random.default_rng(3).normal(0,grain,(H_,W,1)); PI.fromarray((np.clip(I,0,1)*255).astype('uint8')).save(out)

# ---------- dak bungalow
def tinroof(par,p,w,d,rise,m,ov=.45,yaw=0,x0=0):   # one corrugated slope: w along x, from the eave (y=0,z=0) up to (y=d,z=rise)
    n=int(w/.038); V_=[]; ny=8
    for j in range(ny):
        for i in range(n+1): t=j/(ny-1); V_.append((p[0]-w/2+w*i/n,p[1]+d*t,p[2]+rise*t+.016*math.sin(i*math.pi/1.5)+.012*math.sin(i*.07+j)))
    return meshob('roof',V_,[(j*(n+1)+i,j*(n+1)+i+1,j*(n+1)+n+2+i,j*(n+1)+n+1+i) for j in range(ny-1) for i in range(n)],m,par)
def window_(par,x,y,z,w,h_,wood,glass,rows=3,cols=2,curt=None,open_=0):
    e=empty(par,(x,y,z)); f=.06; [box((0,0,s_*h_/2),(w+.14,.10,f),wood,e,.008) for s_ in(-1,1)]; [box((s_*w/2,0,0),(f,.10,h_),wood,e,.008) for s_ in(-1,1)]; box((0,-.05,-h_/2-.05),(w+.26,.20,.05),wood,e,.008)
    for i in range(1,cols): box((-w/2+w*i/cols,0,0),(.030,.05,h_),wood,e,.004)
    for i in range(1,rows): box((0,0,-h_/2+h_*i/rows),(w,.05,.026),wood,e,.004)
    o=box((0,.015,0),(w,.008,h_),glass,e,0); o.visible_shadow=False
    if curt: n=60; [meshob('cur',[(sx*(w*.5-w*.30*t_),.09+.022*math.sin(t_*26),zz) for zz in np.linspace(-h_*.55,h_*.52,6) for t_ in np.linspace(0,1,n)],[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(5) for i in range(n-1)],curt,e) for sx in(-1,1)]
    return e
def bungalow(p=(0,0,0),yaw=0,lit=(0,),upper=True):   # British-time dak bungalow: stone below, timber above, red tin roof, deep verandah
    e=empty(None,p,(0,0,yaw)); st=ph('mossy_rock',1,sc=.75,wet=.5,tint=(.85,.82,.78),bump=1.6); st2=ph('sandstone_cracks',1,sc=.8,wet=.4,tint=(.62,.58,.52),bump=1.5); wd=ph('brown_planks_04',1,sc=.9,wet=.35,tint=(.55,.42,.33),bump=1.3); fr=paint('fr',(.10,.045,.028),(.03,.025,.02),.6); rf=paint('rf',(.165,.032,.022),(.045,.028,.018),.5,sc=1.1,lo=.46,hi=.66,wet=.5); gd=mat('gd',(.012,.016,.02),.04,coat=1); gl=mat('glit',(1,.36,.07),.4,emit=1.5); cu=fabric('curt',(.34,.10,.05)); W,D,H1,H2=9.0,6.0,3.0,2.7
    box((0,D/2,.0),(W+2.2,D+4.2,.7),st,e,.03); box((0,D/2,.35+H1/2),(W,D,H1),st,e,.02); box((0,D/2,.35+H1+.09),(W+.25,D+.25,.18),fr,e,.02)
    if upper: box((0,D/2,.35+H1+.18+H2/2),(W-.1,D-.1,H2),wd,e,.02); [box((x,-.02+.05,.35+H1+.18+H2/2),(.16,.12,H2),fr,e,.01) for x in np.linspace(-W/2+.1,W/2-.1,6)]
    zt=.35+H1+.18+(H2 if upper else 0); [tinroof(empty(e,(0,D/2,zt),(0,0,a)),(0,-D/2-.85,-.25),W+1.7,D/2+.85,2.35,rf) for a in(0,math.pi)]; box((0,D/2,zt+2.12),(W+1.75,.34,.07),rf,e,.02)
    for sx in(-1,1): meshob('gab',[(sx*(W/2-.05),0,zt),(sx*(W/2-.05),D,zt),(sx*(W/2-.05),D/2,zt+1.95)],[(0,1,2) if sx>0 else (2,1,0)],wd,e,smooth=False)
    # carved eave board
    [box((-W/2-.8+.20*i,-.88,zt-.33),(.15,.03,.15),fr,e,.02,(0,math.pi/4,0)) for i in range(54)]
    # verandah
    tinroof(e,(0,-2.35,.35+H1-.62),W+1.4,2.45,.72,rf); xs=[-4.5,-2.7,-.95,.95,2.7,4.5]
    for x in xs: box((x,-2.0,.35+(H1-.7)/2),(.15,.15,H1-.7),fr,e,.015); box((x,-2.0,.35+H1-.78),(.55,.10,.10),fr,e,.03); box((x,-2.0,.42),(.24,.24,.16),st2,e,.02)
    box((0,-2.0,.35+H1-.66),(W+.6,.13,.16),fr,e,.02)
    for a,b in zip(xs,xs[1:]):
        if abs((a+b)/2)<.1: continue
        [box(((a+b)/2,-2.0,z_),(b-a,.06,.07),fr,e,.01) for z_ in(.35+.92,.35+.18)]; k=int((b-a)/.14); [box((a+(b-a)*(i+.5)/k,-2.0,.35+.55),(.045,.03,.70),fr,e,.006) for i in range(k)]
    for i in range(3): box((0,-2.55-.33*i,.24-.13*i),(2.0+.2*i,.36,.14),st2,e,.02)
    dr=empty(e,(0,-.06,.35)); [box((x,0,1.08),(.52,.07,2.12),wd,dr,.01) for x in(-.27,.27)]; [box((x*.27,-.045,z_),(.36,.02,.72),fr,dr,.012) for x in(-1,1) for z_ in(.55,1.55)]; [box((x,0,1.10),(.12,.16,2.3),fr,dr,.01) for x in(-.61,.61)]; box((0,0,2.27),(1.36,.18,.14),fr,dr,.01); lathe([(0,.03),(.01,.034),(.012,.0)],mat('ir',(.05,.045,.04),.4,metal=.9),dr,(.06,-.05,1.05),(math.pi/2,0,0)); box((-.02,-.075,1.02),(.07,.05,.085),mat('lk',(.16,.12,.07),.45,metal=.9,bump=(50,.5,.002)),dr,.012)
    k=0
    for x in(-3.4,-1.8,1.8,3.4): on=k in lit; window_(e,x,-.05,.35+1.55,.95,1.35,fr,gl if on else gd,curt=None); k+=1
    if upper:
        for x in(-3.2,-1.1,1.1,3.2): window_(e,x,-.0,.35+H1+.18+1.45,.85,1.35,fr,gl if k in lit else gd); k+=1
    ch=empty(e,(-W/2-.05,D*.55,0)); box((0,0,4.0),(.95,1.15,8.2),st,ch,.03); box((0,0,8.15),(1.15,1.35,.22),st2,ch,.03); [box((0,y_,8.45),(.26,.26,.42),paint('pot',(.32,.12,.06)),ch,.03) for y_ in(-.28,.28)]
    bd=empty(e,(0,-2.10,.35+H1-.30),(math.radians(8),0,0)); box((0,0,0),(2.1,.04,.42),wd,bd,.01); text('DAK BUNGALOW',.185,paint('wt',(.62,.58,.48),(.10,.08,.06),wet=0),bd,(0,-.026,.055),font='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'); text('ESTD. 1911',.085,paint('wt2',(.55,.50,.40),(.10,.08,.06),wet=0),bd,(0,-.026,-.125),font='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'); return e
def fire(par,p,w=.7,seed=1,e=120):   # logs and flames
    k=empty(par,p); r=np.random.default_rng(seed); lg=scan('tree_bark_03',sc=1.5,wet=0,bright=.35); em=mat('ember',(1,.22,.03),.5,emit=9)
    for i in range(6): a=r.uniform(-.35,.35); lathe([(-w*.42,.045),(w*.42,.040)],lg,k,(r.uniform(-.05,.05),r.uniform(-.10,.10),.06+.05*(i//2)),(a*.3,math.pi/2,a),n=12)
    [lathe([(0,.0),(.015,.03),(.03,.0)],em,k,(r.uniform(-w*.4,w*.4),r.uniform(-.14,.10),.02),n=8) for _ in range(22)]
    fm,N,L,q=newmat('flm'); q.inputs['Base Color'].default_value=(0,0,0,1); g=N.new('ShaderNodeTexCoord'); x=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Generated'],x.inputs[0]); cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(1,.55,.13,1); cr.color_ramp.elements[1].color=(.9,.10,.01,1); L.new(x.outputs[2],cr.inputs[0]); L.new(cr.outputs[0],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=5; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=.75; mr.inputs[4].default_value=0; L.new(lw.outputs['Facing'],mr.inputs[0]); L.new(mr.outputs[0],q.inputs['Alpha'])
    for i in range(15): h_=r.uniform(.16,.50)*(1.2-abs(i/7-1)*.7); x0=(i/14-.5)*w*.85; n,mm=14,12; V_=[(x0+.05*math.sin(j*.7+i)*(j/mm)+.055*math.sin(math.pi*(j/mm)**.6)*(1-j/mm)**.5*math.cos(2*math.pi*a/n)+0,r.uniform(-.0,.0)+(i%3-1)*.06+.04*math.sin(math.pi*(j/mm)**.6)*(1-j/mm)**.5*math.sin(2*math.pi*a/n),.06+h_*j/mm) for j in range(mm+1) for a in range(n)]; o=meshob('fl',V_,[(j*n+a,j*n+(a+1)%n,j*n+n+(a+1)%n,j*n+n+a) for j in range(mm) for a in range(n)],fm,k); o.visible_shadow=False
    d=bpy.data.lights.new('fire','AREA'); d.energy=e; d.color=(1,.40,.12); d.size=w*.8; d.shape='SQUARE'; o=link(bpy.data.objects.new('fire',d),k); o.location=(0,-.25,.30); o.rotation_euler=(math.radians(90),0,0); return k
def frame(par,p,w,h_,pic=None,tilt=0,m=None): e=empty(par,p,(0,tilt,0)); m=m or paint('fmw',(.12,.055,.025),(.03,.02,.012),.45,wet=.3); [box((0,0,s_*h_/2),(w+.05,.03,.05),m,e,.008) for s_ in(-1,1)]; [box((s_*w/2,0,0),(.05,.03,h_),m,e,.008) for s_ in(-1,1)]; box((0,.005,0),(w,.006,h_),pic or paint('oldp',(.33,.27,.17),(.07,.05,.03),.4,sc=6,lo=.4,hi=.8),e,0); return e
def clock2(par,p,hh=2,mm=0): e=empty(par,p); w=paint('clw',(.13,.055,.022),(.04,.02,.01),.35,wet=.5); br=mat('clb',(.55,.38,.14),.3,metal=1); box((0,0,-.10),(.34,.13,.78),w,e,.02); box((0,0,.33),(.42,.16,.10),w,e,.03); lathe([(0,.135),(.012,.135),(.018,.125)],br,e,(0,-.066,.10),(math.pi/2,0,0)); lathe([(0,.120),(.002,.120)],mat('dial',(.72,.66,.50),.4),e,(0,-.083,.10),(math.pi/2,0,0)); k=mat('hnd',(.01,.01,.01),.5); a=math.radians(90-30*(hh+mm/60)); b=math.radians(90-6*mm); [tube([(0,-.090,.10),(r*math.cos(q),-.090,.10+r*math.sin(q))],.004,k,e,poly=True) for q,r in((a,.065),(b,.100))]; [box((.103*math.cos(q),-.087,.10+.103*math.sin(q)),(.012,.002,.004),k,e,0,(0,-q,0)) for q in [i*math.pi/6 for i in range(12)]]; box((0,-.062,-.26),(.22,.01,.36),mat('clg',(.02,.018,.015),.05,coat=1),e,.004); tube([(0,-.070,-.12),(.02,-.070,-.34)],.003,br,e,poly=True); lathe([(0,.045),(.008,.040)],br,e,(.022,-.070,-.36),(math.pi/2,0,0)); return e
def hall(W=6.4,D=3.2,H_=3.0,firee=120,window=None,stairs=True,fp=0):   # inside: planks, stone fireplace, stairs, clock at two
    fl=acg('WoodFloor041',sc=.7,tint=(.50,.36,.26),wet=.25); wl=ph('brown_planks_04',1,sc=.55,tint=(.62,.44,.32),wet=.1,bump=1.2); st=ph('mossy_rock',1,sc=1.0,tint=(.72,.62,.54),bump=1.7); dk=paint('beam',(.10,.05,.026),(.03,.02,.013),.55,wet=.2); box((0,0,-.05),(W+4,D*2+4,.1),fl,None,0)
    y=D
    if window: a,b,z0,z1=window; box(((-W/2-2+a)/2,y+.05,H_/2),(a+W/2+2,.1,H_),wl,None,0); box(((b+W/2+2)/2,y+.05,H_/2),(W/2+2-b,.1,H_),wl,None,0); box(((a+b)/2,y+.05,z0/2),(b-a,.1,z0),wl,None,0); box(((a+b)/2,y+.05,(z1+H_)/2),(b-a,.1,H_-z1),wl,None,0)
    else: box((0,y+.05,H_/2),(W+4,.1,H_),wl,None,0)
    [box((s_*(W/2),0,H_/2),(.1,D*2+4,H_),wl,None,0) for s_ in(-1,1)]; box((0,0,H_+.05),(W+4,D*2+4,.1),wl,None,0); [box((x,0,H_-.09),(.16,D*2+4,.20),dk,None,.02) for x in np.linspace(-W/2+.5,W/2-.5,6)]; box((0,y-.02,.09),(W+4,.05,.18),dk,None,.01); box((0,y-.03,1.02),(W+4,.05,.07),dk,None,.01) if not window else None; [box((x,y-.02,H_/2),(.12,.06,H_),dk,None,.015) for x in(-W/2+.1,W/2-.1)]
    if fp is not None:
        for sx in(-1,1): box((fp+sx*.66,y-.28,.62),(.40,.62,1.24),st,None,.04)
        box((fp,y-.28,1.36),(1.78,.64,.30),st,None,.04); box((fp,y-.20,2.25),(1.30,.46,1.55),st,None,.05); box((fp,y-.36,1.56),(2.05,.52,.10),dk,None,.02); box((fp,y-.03,.6),(1.0,.05,1.24),mat('soot',(.012,.010,.009),.9),None,0); box((fp,y-.75,.03),(1.9,.55,.07),st,None,.02); fire(None,(fp,y-.30,.05),.66,e=firee); clock2(None,(fp,y-.48,2.22)); [lathe([(0,.045),(.02,.05),(.10,.028),(.16,.040),(.17,.036)],mat('brs',(.50,.33,.11),.32,metal=1,bump=(60,.3,.001)),None,(fp+sx*.78,y-.42,1.61)) for sx in(-1,1)]
    if stairs:
        for i in range(12): box((W/2-.62,1.9-.27*i+.2,.10+.20*i),(1.1,.32,.05),fl,None,.01); box((W/2-.62,1.9-.27*i+.35,.0+.20*i),(1.1,.03,.20),wl,None,0)
        [box((W/2-1.17,1.9-.27*i+.2,.55+.20*i),(.045,.045,.85),dk,None,.01) for i in range(12)]; tube([(W/2-1.17,2.15,.95),(W/2-1.17,2.15-.27*12,.95+.20*12)],.035,dk,None,poly=True)
def dust(path_out,seed=2,n=90,col=(1,.75,.45)):   # specks in the light
    from PIL import ImageDraw
    I=PI.open(path_out).convert('RGB'); W,H_=I.size; r=np.random.default_rng(seed); a=np.asarray(I).astype(float)/255; ly=PI.new('L',(W,H_)); d=ImageDraw.Draw(ly); [d.ellipse((x-q,y-q,x+q,y+q),fill=int(r.uniform(40,150))) for x,y,q in zip(r.uniform(0,W,n),r.uniform(0,H_,n),r.uniform(.6,2.6,n)*W/1080)]; m=np.asarray(ly.filter(ImageFilter.GaussianBlur(W/900))).astype(float)[...,None]/255; amb=np.asarray(I.filter(ImageFilter.GaussianBlur(W/10))).astype(float)/255; PI.fromarray((np.clip(a+m*amb*np.array(col)*1.3,0,1)*255).astype('uint8')).save(path_out)

def photo(par,p,rot,n,s_=(.105,.135)):   # an old torn print
    m,N,L,q=newmat('ph'); i=N.new('ShaderNodeTexImage'); i.image=img(n); L.new(i.outputs[0],q.inputs['Base Color']); L.new(i.outputs[1],q.inputs['Alpha']); q.inputs['Roughness'].default_value=.35; w,h_=s_; o=meshob('photo',[(-w/2,0,-h_/2),(w/2,0,-h_/2),(w/2,0,h_/2),(-w/2,0,h_/2)],[(0,1,2,3)],m,par,smooth=False); u=o.data.uv_layers.new(name='uv'); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o.location=p; o.rotation_euler=rot; return o
ENV=lambda q,spp,**k: setup(int(1080*q),int(1350*q),spp,**{**dict(amb=(.045,.085,.12),amb_e=.55),**k})
def woods(road=lambda y:(.35*math.sin(y*.16)+.04*y,1.35),n=60,near=(),seed=1,clear=.8,**k): g=terrain(ph('forrest_ground_03',1,sc=.55,wet=.75,tint=(.80,.72,.62)),road=road); z=zat(g); forest(z,road,n=n,near=near,clear=clear,seed=seed,**k); return z
def teeth(b=1.5):   # keep the smile readable in the dark
    for m in bpy.data.materials:
        if m.name.startswith('teeth') and m.node_tree:
            p=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; k=p.inputs['Base Color'].links
            if k: m.node_tree.links.new(k[0].from_socket,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.10*b
O='/home/claude/h3d/out/'

def sparks(p,n=70,seed=4,area_=(.12,.98,.25,.98)):   # embers drifting off the body
    from PIL import ImageDraw
    I=PI.open(p).convert('RGB'); W,H_=I.size; r=np.random.default_rng(seed); a=(np.asarray(I).astype(float)/255)**2.2; ly=PI.new('L',(W,H_)); d=ImageDraw.Draw(ly)
    for _ in range(n): x=W*r.normal(.5,.17); y=H_*r.uniform(area_[2],area_[3]); q=r.uniform(.8,3.0)*W/1080*(1+1.2*(r.random()<.08)); dx,dy=r.uniform(-4,4)*W/1080,-r.uniform(2,11)*W/1080; d.line((x,y,x+dx,y+dy),fill=int(r.uniform(90,255)),width=max(1,round(q)))
    c=np.asarray(ly.filter(ImageFilter.GaussianBlur(W/1300))).astype(float)[...,None]/255; g=np.asarray(ly.filter(ImageFilter.GaussianBlur(W/110))).astype(float)[...,None]/255; a=a+c*np.array([1.5,.42,.07])+g*np.array([.6,.10,.01]); PI.fromarray((np.clip(a,0,1)**(1/2.2)*255).astype('uint8')).save(p)
