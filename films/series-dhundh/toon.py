"""Cartoon look with real light: ink lines from normals/ids/depth, flattened paint-like colour, light beams, wet glass."""
from vehicles import *; import cv2
def _group(name,build):
    g=bpy.data.node_groups.new(name,'ShaderNodeTree'); g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader'); g.interface.new_socket('id',in_out='INPUT',socket_type='NodeSocketFloat'); N,L=g.nodes,g.links; i=N.new('NodeGroupInput'); o=N.new('NodeGroupOutput'); e=N.new('ShaderNodeEmission'); build(N,L,i,e); L.new(e.outputs[0],o.inputs[0]); return g
def _nrm(N,L,i,e): g=N.new('ShaderNodeNewGeometry'); v=N.new('ShaderNodeVectorTransform'); v.vector_type='NORMAL'; v.convert_from='WORLD'; v.convert_to='CAMERA'; x=N.new('ShaderNodeSeparateXYZ'); k=N.new('ShaderNodeCombineXYZ'); L.new(g.outputs['Normal'],v.inputs[0]); L.new(v.outputs[0],x.inputs[0]); [(lambda m:(setattr(m,'operation','MULTIPLY_ADD'),setattr(m.inputs[1],'default_value',.5),setattr(m.inputs[2],'default_value',.5),L.new(x.outputs[a],m.inputs[0]),L.new(m.outputs[0],k.inputs[a])))(N.new('ShaderNodeMath')) for a in(0,1)]; L.new(i.outputs[0],k.inputs[2]); L.new(k.outputs[0],e.inputs[0])
def _flat(N,L,i,e): k=N.new('ShaderNodeCombineXYZ'); k.inputs[0].default_value=k.inputs[1].default_value=.5; L.new(i.outputs[0],k.inputs[2]); L.new(k.outputs[0],e.inputs[0])
def lines(path,spp=8):   # normals (r,g) + material id (b)
    s=bpy.context.scene; G,F=_group('NRM',_nrm),_group('FLT',_flat); undo=[]; r=np.random.default_rng(7)
    for x_ in bpy.data.materials:
        if not x_.node_tree: continue
        XN,XL=x_.node_tree.nodes,x_.node_tree.links; ou=[q for q in XN if q.type=='OUTPUT_MATERIAL']
        if not ou or not ou[0].inputs[0].links: continue
        src=ou[0].inputs[0].links[0].from_socket; pr=[q for q in XN if q.type=='BSDF_PRINCIPLED']; leaf=x_.name.startswith(('leaf','hair','mud','ground','forrest')); g_=XN.new('ShaderNodeGroup'); g_.node_tree=F if leaf else G; g_.inputs[0].default_value=float(.12+.8*r.random()) if not x_.name.startswith('hair') else .06; add=[g_]; out=g_.outputs[0]
        if x_.name.startswith(('beam','drop','flm','xhair')) or (pr and pr[0].inputs['Transmission Weight'].default_value>.5) or x_.name.startswith('cgl'): tr=XN.new('ShaderNodeBsdfTransparent'); add.append(tr); out=tr.outputs[0]
        elif pr and pr[0].inputs['Alpha'].links: tr=XN.new('ShaderNodeBsdfTransparent'); mx=XN.new('ShaderNodeMixShader'); XL.new(pr[0].inputs['Alpha'].links[0].from_socket,mx.inputs[0]); XL.new(tr.outputs[0],mx.inputs[1]); XL.new(out,mx.inputs[2]); out=mx.outputs[0]; add+=[tr,mx]
        XL.new(out,ou[0].inputs[0]); undo.append((x_,ou[0],src,add))
    sp,dn,df=s.cycles.samples,s.cycles.use_denoising,s.camera.data.dof.use_dof; s.cycles.samples=spp; s.cycles.use_denoising=False; s.camera.data.dof.use_dof=False; bg=s.world.node_tree.nodes['Background']; st=bg.inputs[1].default_value; bg.inputs[1].default_value=0; lt=[(q,q.hide_render) for q in bpy.data.objects if q.type=='LIGHT']; [setattr(q,'hide_render',True) for q,_ in lt]; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.filepath=path[:-4]+'_n.exr'; bpy.ops.render.render(write_still=True)
    for x_,ou_,src,add in undo: x_.node_tree.links.new(src,ou_.inputs[0]); [x_.node_tree.nodes.remove(q) for q in add]
    s.cycles.samples,s.cycles.use_denoising=sp,dn; s.camera.data.dof.use_dof=df; bg.inputs[1].default_value=st; [setattr(q,'hide_render',z_) for q,z_ in lt]; i=bpy.data.images.load(path[:-4]+'_n.exr'); W,H_=i.size; a=np.zeros(W*H_*4,np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); np.save(path[:-4]+'_n.npy',a.reshape(H_,W,4)[::-1][...,:3].copy()); s.render.image_settings.file_format='PNG'; bpy.data.node_groups.remove(G); bpy.data.node_groups.remove(F)
def paintover(I,W):   # flat brush-like colour, crisp shapes
    k=W/1080; a=cv2.bilateralFilter(I,int(9*k)|1,28,7*k); a=cv2.edgePreservingFilter(a,flags=1,sigma_s=14*k+2,sigma_r=.22); return a
def cel(L,n=5,soft=.16):   # light in steps, with softened edges between them
    y=np.clip(L.mean(2,keepdims=True),1e-4,None); g=y**(1/2.2); q=g*n; f=np.floor(q); t=q-f;  st=(f+np.clip((t-.5)/soft+.5,0,1))/n; st=.62*st+.38*g; return L*np.clip((st**2.2)/y,.35,2.6)
def cartoon(path,out,ink=(.012,.016,.030),line=1.0,fog=(.10,.16,.19),dens=.035,start=2,low=0,glows=(),rain=0,seed=1,vig=.5,sat=1.30,bands=5,grade=(1,1,1),bloom=.8,contrast=1.05,far=0,lift=(.010,.018,.042)):
    I=cv2.cvtColor(cv2.imread(path),cv2.COLOR_BGR2RGB); H_,W,_=I.shape; k=W/1080; L=(paintover(I,W).astype(float)/255)**2.2; L=cel(L,bands); L=L+np.array(lift)*np.exp(-L.mean(2,keepdims=True)*9)*(.35+.65*np.clip(np.load(path[:-4]+'_n.npy')[...,1:2].astype(float),0,1)); g=L.mean(2,keepdims=True); L=np.clip(g+(L-g)*sat,0,None)
    d=np.load(path[:-4]+'_d.npy').astype(float); D=np.where(d[...,0]<.05,200,d[...,0]); z=np.where(D>=200,6,d[...,1]-10); N_=np.load(path[:-4]+'_n.npy').astype(np.float32)
    sob=lambda c:np.hypot(cv2.Sobel(c,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(c,cv2.CV_32F,0,1,ksize=3)); nb=cv2.GaussianBlur(N_,(0,0),.6*max(k,.6)); en=np.clip((np.hypot(sob(nb[...,0]),sob(nb[...,1]))-.55)/.9,0,1); ha=cv2.GaussianBlur(cv2.dilate((np.abs(N_[...,2]-.06)<.03).astype(np.uint8),np.ones((max(3,int(9*k)|1),)*2,np.uint8)).astype(np.float32),(0,0),2.2*max(k,.5)); en=en*(1-np.clip(ha*3,0,1)); ei=np.clip((sob(nb[...,2])-.10)/.22,0,1); ei=ei*np.clip(1.1-ha*2.2,0,1); ld=np.log(np.clip(D,.2,200)).astype(np.float32); ed=np.clip((sob(cv2.GaussianBlur(ld,(0,0),.6*max(k,.6)))-.16)/.30,0,1); ed=ed*(1-np.clip(ha*1.6-.2,0,1)); E=np.maximum(np.maximum(en*.75,ei),ed); nc,lb,st_,_c=cv2.connectedComponentsWithStats((E>.18).astype(np.uint8),connectivity=8); sm=st_[:,4]<70*k*k; sm[0]=False; E=np.where(sm[lb],0,E); E=cv2.GaussianBlur(cv2.dilate(E.astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,round(2.0*k)),)*2)),(0,0),.75*max(k,.5)); E=np.clip(E*1.25,0,1)*line/(1+np.clip(D-3,0,60)*.035); L=L*(1-.93*E[...,None])+np.minimum(L,np.array(ink))*.9*E[...,None]
    n=.55*nz2(W,H_,W/3,seed)+.3*nz2(W,H_,W/7,seed+1)+.15*nz2(W,H_,W/16,seed+2); n2=np.floor(n*7)/7*.55+n*.45; dn=dens*(.5+1.0*n2)+low*np.exp(-np.clip(z,0,9)/.55)*(.3+1.3*n2); T_=np.exp(-np.clip(D-start,0,None)*dn)[...,None]; F=np.array(fog)[None,None]*(.70+.6*n2[...,None]); Y,X=np.mgrid[0:H_,0:W]
    for gx,gy,r,c,s_ in glows: q=np.hypot(X-gx*W,Y-gy*H_)/(r*W); F=F+np.array(c)*s_*np.exp(-q*2.2)[...,None]
    L=L*T_+F*(1-T_)
    for gx,gy,r,c,s_ in glows: q=np.hypot(X-gx*W,Y-gy*H_)/(r*W); L=L+np.array(c)*s_*.20*np.exp(-q*3.0)[...,None]
    if rain: L0=L; L=rainfall(L,rain,seed,k); L=np.where((D>far)[...,None],L,L0)
    b=np.clip(L-.50,0,1.5); L=L+bloom*(.45*cv2.GaussianBlur(b,(0,0),W/70)+.35*cv2.GaussianBlur(b,(0,0),W/22))
    q=np.hypot((X-W/2)/(W*.78),(Y-H_/2)/(H_*.72)); L=L*(1-vig*np.clip(q-.35,0,1)**1.4)[...,None]*np.array(grade); I=np.clip(L,0,1)**(1/2.2); I=np.clip((I-.5)*contrast+.5,0,1); PI.fromarray((I*255).astype('uint8')).save(out)
def rainfall(L,amt,seed,k):   # three depths of rain; near drops are drawn long and bright
    from PIL import ImageDraw
    H_,W,_=L.shape; r=np.random.default_rng(seed); amb=cv2.GaussianBlur(np.clip(L,0,1),(0,0),W/14)
    for ln,w,a,cnt,bl in((30,1.6,.16,700,.4),(80,2.6,.20,300,.6),(210,4.5,.17,60,1.6)):
        ly=PI.new('L',(W,H_)); dr=ImageDraw.Draw(ly)
        for _ in range(int(cnt*amt)): x,y=r.uniform(-60,W+90),r.uniform(-160,H_); l=ln*r.uniform(.6,1.3)*k; dr.line((x,y,x-l*.13,y+l),fill=int(255*r.uniform(.45,1)),width=max(1,round(w*k)))
        q=np.asarray(ly.filter(ImageFilter.GaussianBlur(bl*k))).astype(float)[...,None]/255; L=L+q*a*(.10+amb**.9*1.7)
    return L
def beam(p,t,length=9,ang=11,col=(1,.85,.6),e=1.0,r0=.07,seed=0):   # a visible shaft of light in the mist
    m=bpy.data.materials.new('beam'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); L=m.node_tree.links; o=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); L.new(em.outputs[0],ad.inputs[0]); L.new(tr.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],o.inputs[0]); at=N.new('ShaderNodeAttribute'); at.attribute_name='u'; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L.new(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.4; L.new(iv.outputs[0],pw.inputs[0]); fa=N.new('ShaderNodeMath'); fa.operation='SUBTRACT'; fa.inputs[0].default_value=1; L.new(at.outputs['Fac'],fa.inputs[1]); f2=N.new('ShaderNodeMath'); f2.operation='POWER'; f2.inputs[1].default_value=1.7; L.new(fa.outputs[0],f2.inputs[0]); g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],n.inputs[0]); m1=N.new('ShaderNodeMath'); m1.operation='MULTIPLY'; L.new(pw.outputs[0],m1.inputs[0]); L.new(f2.outputs[0],m1.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L.new(m1.outputs[0],m2.inputs[0]); L.new(n.outputs[0],m2.inputs[1]); m3=N.new('ShaderNodeMath'); m3.operation='MULTIPLY'; m3.inputs[1].default_value=e; L.new(m2.outputs[0],m3.inputs[0]); L.new(m3.outputs[0],em.inputs[1])
    k,j=48,14; V_=[];U=[]
    for a in range(j): u=a/(j-1); R=r0+length*u*math.tan(math.radians(ang)); V_+=[(R*math.cos(q),R*math.sin(q),-length*u) for q in [2*math.pi*i/k for i in range(k)]]; U+=[u]*k
    o=meshob('beam',V_,[(a*k+i,a*k+(i+1)%k,a*k+k+(i+1)%k,a*k+k+i) for a in range(j-1) for i in range(k)],m); x=o.data.attributes.new('u','FLOAT','POINT'); x.data.foreach_set('value',U); o.location=p; o.rotation_euler=(V(p)-V(t)).to_track_quat('Z','Y').to_euler(); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; return o
def wetglass(pt,n=420,seed=3,rm=(.0025,.0085),clear=None):   # pt(u,v)->(point,normal); beads and running drops, real refraction
    m,N,L,p=newmat('drop'); p.inputs['Transmission Weight'].default_value=1; p.inputs['IOR'].default_value=1.33; p.inputs['Roughness'].default_value=.02; r=np.random.default_rng(seed); V_=[];F=[]; nn,k=10,5
    for _ in range(n):
        u,v=r.random(2)
        if clear and clear(u,v): continue
        P,nr=pt(u,v); P,nr=V(P),V(nr).normalized(); R=r.uniform(*rm)*(1.6 if r.random()<.08 else 1); st=1+(r.random()<.16)*r.uniform(1,3.5); t1=nr.orthogonal().normalized(); dn=(V((0,0,-1))-nr*V((0,0,-1)).dot(nr)).normalized(); sd=dn.cross(nr); b=len(V_)
        for a in range(k): h_=a/(k-1); q=math.cos(h_*math.pi/2); V_+=[P+nr*R*.62*math.sin(h_*math.pi/2)+(sd*math.cos(c)+dn*math.sin(c)*(st if math.sin(c)<0 else 1))*R*q*(1+0) for c in [2*math.pi*i/nn for i in range(nn)]]
        F+=[(b+a*nn+i,b+a*nn+(i+1)%nn,b+a*nn+nn+(i+1)%nn,b+a*nn+nn+i) for a in range(k-1) for i in range(nn)]
    o=meshob('drops',V_,F,m); o.visible_shadow=False; return o
def big_eyes(h,k=1.12): b=h.B['head']; b.scale=(k,)*3; bpy.context.view_layer.update()   # a slightly larger head reads as a drawn character
WIP=[]
def wipe_(a):   # both blades, degrees from the drawn position
    for w_,n_ in WIP: w_.rotation_quaternion=Quaternion(n_,math.radians(a))
def cabin(on=True,charm=True,belt=True,mirror=True,aim=None,col=(.30,.028,.018)):   # inside Rohan's old 4x4; he sits on the right, the car faces -y
    e=empty(None); db=mat('dash',(.050,.036,.028),.55,bump=(260,.35,.0008)); dk=mat('dkp',(.016,.015,.015),.6,bump=(300,.3,.0006)); cr=mat('head',(.20,.17,.13),.9,bump=(500,.4,.0008)); ch=mat('chr',(.55,.55,.55),.2,metal=1); st=mat('stl',(.13,.050,.025),.5,bump=(180,.4,.001)); pc=carpaint('hood',col,h_=-.6); W=1.52; seam=mat('seam',(.30,.16,.07),.7)
    box((0,-.92,.98),(W,.56,.22),db,e,.05,seg=6); box((0,-.74,.84),(W,.22,.30),db,e,.05,seg=6); box((0,-.625,1.015),(W-.04,.035,.05),dk,e,.015); box((.0,-.60,.70),(.30,.30,.62),db,e,.04)
    h_=box((-.36,-.86,1.115),(.44,.34,.09),dk,e,.04,seg=6); [(lathe([(0,.058),(.006,.058)],mat('dial%d'%i,(.02,.025,.022),.3),e,(-.36+dx,-.690,1.085),(math.radians(80),0,0)),tube([(-.36+dx+.050*math.cos(a),-.697,1.085+.050*math.sin(a)) for a in np.linspace(-.6,3.74,18)],.0022,mat('dl',(.25,1,.72),.4,emit=5 if on else 0),e,poly=True),tube([(-.36+dx,-.700,1.085),(-.36+dx-.034,-.700,1.085+.026)],.0022,mat('nd',(1,.18,.04),.4,emit=6 if on else 0),e,poly=True)) for i,dx in enumerate((-.085,.085))]
    # wheel
    k=empty(e,(-.36,-.50,1.02),(math.radians(66),0,0)); tube([(.185*math.cos(a),.185*math.sin(a),0) for a in [i*math.pi/16 for i in range(32)]],.0145,dk,k,cyc=True); lathe([(-.02,.055),(.02,.050),(.030,.036),(.032,0)],dk,k); [tube([(.05*math.cos(a),.05*math.sin(a),.01),(.18*math.cos(a),.18*math.sin(a),.0)],.013,dk,k) for a in(0.15,math.pi-.15,-math.pi/2)]; tube([(0,0,0),(0,0,-.35)],.028,dk,k)
    # radio, vents, warning light, tape
    box((0,-.445,.925),(.215,.02,.068),dk,e,.006); box((.0,-.4335,.932),(.105,.004,.030),mat('lcdr',(.08,1,.72),.3,emit=2.2 if on else 0),e,.002); text('98.4 FM',.021,mat('lt',(.0,.06,.05),.5),e,(0,-.4305,.932),(math.pi/2,0,math.pi),font=FB,ext=.0004); [lathe([(0,.015),(.016,.013),(.017,0)],ch,e,(sx*.082,-.435,.925),(math.pi/2,0,0)) for sx in(-1,1)]
    for x in(-.10,.10): 
        box((x,-.622,1.065),(.155,.02,.070),dk,e,.010); [box((x,-.609,1.045+.012*i),(.138,.010,.004),ch,e,.001) for i in range(4)]
    box((0,-.440,.855),(.036,.012,.026),mat('hz',(1,.10,.03),.3,emit=3 if on else 0),e,.003); box((.46,-.622,.93),(.46,.02,.17),db,e,.02); box((.46,-.606,.985),(.09,.012,.016),ch,e,.004); tube([(.05,-.36,.62),(.055,-.30,.80),(.06,-.27,.93)],.010,ch,e); sphere_=lathe([(-.026,.0),(-.02,.017),(0,.026),(.02,.017),(.026,0)],dk,e,(.06,-.268,.955))
    # windscreen frame, pillars, roof, visors, sides
    y0,z0,y1,z1=-1.04,1.10,-.56,1.655; a0,a1=.74,.655
    for sx in(-1,1): tube([(sx*a0,y0,z0-.03),(sx*a1,y1,z1),(sx*a1,y1+.10,z1+.03)],.040,cr,e); tube([(sx*a1,y1,z1+.02),(sx*.665,.22,z1+.045),(sx*.665,1.30,z1+.03)],.036,cr,e); tube([(sx*.69,.24,.95),(sx*.665,.24,z1+.03)],.034,cr,e); box((sx*.755,.20,.86),(.07,2.6,.46),db,e,.04); box((sx*.742,.20,1.098),(.085,2.6,.035),dk,e,.012); box((sx*.700,-.12,.93),(.06,.42,.05),st,e,.02); box((sx*.715,-.36,1.00),(.02,.10,.025),ch,e,.006); v=box((sx*.33,-.47,1.615),(.46,.20,.022),cr,e,.010); v.rotation_euler=(math.radians(-14),0,0)
    box((0,.42,z1+.095),(1.44,2.1,.06),cr,e,.03); tube([(-a1,y1,z1),(a1,y1,z1)],.036,cr,e); tube([(-a0,y0,z0-.02),(a0,y0,z0-.02)],.030,dk,e)
    gl=glassm(.10); gl.name='cgl'; g_=meshob('ws',[(-a0,y0,z0),(a0,y0,z0),(a1,y1,z1),(-a1,y1,z1)],[(0,1,2,3)],gl,e,smooth=False); g_.visible_shadow=False; nr=(0,-(z1-z0),(y1-y0)); nr=V((0,-(z1-z0),(y1-y0))).normalized()
    wet=lambda u,v:((( (u-.5)*2*(a0+(a1-a0)*v)), y0+(y1-y0)*v, z0+(z1-z0)*v),nr)
    # hood, wipers, wing mirrors outside
    prism([(-2.55,.90),(-2.50,1.0),(-1.10,1.075),(-1.06,.90)],1.50,pc,e,.03); box((0,-1.75,1.045),(.50,.75,.03),pc,e,.012)
    WIP.clear()
    for x in(-.62,.02): q_=V((x,y0-.02,z0+.012)); wp=empty(e,q_); wp.rotation_mode='QUATERNION'; f=lambda s_,t_:V((s_,(y1-y0)*t_,(z1-z0)*t_))+nr*.016; tube([f(0,0),f(.30,.36)],.006,dk,wp,poly=True); tube([f(.06,.10),f(.50,.66)],.0075,dk,wp,poly=True); WIP.append((wp,nr))
    for sx in(-1,1): m_=empty(e,(sx*.90,-.72,1.18),(0,0,sx*.30)); box((0,0,0),(.17,.07,.12),dk,m_,.02); box((0,.037,0),(.145,.004,.098),mat('mir',(.8,.85,.9),.015,metal=1),m_,.002)
    if mirror: k=empty(e,(0,-.50,1.565),(math.radians(-8),0,math.radians(9))); aim and setattr(k,'rotation_euler',(-(((V(aim[0])-k.location).normalized()+(V(aim[1])-k.location).normalized()).normalized())).to_track_quat('-Y','Z').to_euler()); box((0,0,0),(.255,.028,.072),dk,k,.016,seg=5); box((0,.0155,0),(.236,.003,.056),mat('mir2',(.92,.94,.96),.01,metal=1),k,.002); tube([(0,-.01,.03),(0,-.04,.10)],.008,dk,k)
    if charm: rd=mat('thr',(.55,.02,.03),.7); bs=mat('bell',(.75,.48,.14),.25,metal=1); tube([(0,-.49,1.53),(.006,-.485,1.44),(.010,-.48,1.385)],.0022,rd,e); lathe([(-.034,.021),(-.030,.0195),(-.012,.013),(.0,.006),(.004,0)],bs,e,(.010,-.48,1.385)); [lathe([(-.005,0),(-.003,.005),(.002,.005),(.004,0)],mat('bd%d'%i,((.8,.45,.03),(.02,.25,.30))[i%2],.3),e,(.008,-.483,1.40+.014*i)) for i in range(5)]
    box((0,.2,.60),(1.5,2.6,.06),dk,e,.01)
    # seats
    for x in(-.36,.36): box((x,.33,1.03),(.46,.13,.66),st,e,.06,(math.radians(-12),0,0),6); box((x,.42,1.455),(.25,.085,.17),st,e,.04,(math.radians(-10),0,0),6); [tube([(x+sx*.06,.40,1.33),(x+sx*.06,.42,1.42)],.007,ch,e) for sx in(-1,1)]; box((x,.05,.70),(.48,.56,.16),st,e,.06,None,6); [tube([(x+sx*.125,.255,.78),(x+sx*.125,.375,1.32)],.0035,seam,e) for sx in(-1,1)]
    box((0,1.26,1.02),(1.28,.14,.62),st,e,.06,(math.radians(-10),0,0),6); box((0,.98,.72),(1.30,.52,.18),st,e,.06,None,6); [tube([(x,1.175,.80),(x,1.235,1.32)],.0035,seam,e) for x in(-.42,-.14,.14,.42)]
    return e,wet
def driver(h,x=-.36,y=.13,z=-.335,wheel=True,lean=6,**P):   # seat him; hands on the wheel
    R=math.radians; c=V((x,-.50,1.02)); up=V((0,-math.sin(R(66)-math.pi/2)*0,1)); f=lambda a:V((x+.185*math.cos(a),-.50+.185*math.sin(a)*math.cos(R(66)),1.02+.185*math.sin(a)*math.sin(R(66)))); h.root.location=(x,y,z); o=V((x,y,z)); pose={**STAND,'spine03':(-4,0,0),'spine02':(lean*.4,0,0),'spine01':(lean*.4,0,0),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0),'lowerleg01.L':(60,0,0),'lowerleg01.R':(60,0,0),**P}
    if wheel:
        for sd,a,sx in(('L',.55,1),('R',math.pi-.55,-1)): p=f(a)-o; pose['reach.'+sd]=(tuple(p+V((sx*.045,.075,-.030))),(sx*.7,.25,-.9),(-sx*.25,-.75,.45),(-sx*.75,-.45,-.45),(66,34))
    return pose
def shoot(n,sz=(1080,1920),**k): render(O+n+'.png'); lines(O+n+'.png'); cartoon(O+n+'.png',O+n+'_t.png',**k)
V9=lambda q,spp,**k: setup(int(1080*q),int(1920*q),spp,**{**dict(amb=(.045,.075,.14),amb_e=.7),**k})
