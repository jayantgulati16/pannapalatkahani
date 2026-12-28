"""धुंध का घर: the cast. make(name, pose) -> Human, dressed, posed, clothes settled."""
from cloth import *; from props import *
STAND={'upperarm01.L':(6,34,0),'upperarm01.R':(6,-34,0),'lowerarm01.L':(-12,8,-14),'lowerarm01.R':(-12,-8,14)}
ARM=('upperarm01','upperarm02','lowerarm01','lowerarm02','wrist')
def pinz(o,top=.04,bot=0):
    z=np.array([v.co.z for v in o.data.vertices]); return ((z>z.max()-top)|(z<z.min()+bot)).astype(float)
def bend(h,P,k=1):   # P: bone->(x,y,z) degrees, or 'reach.L'->(target,pole,fdir,palm,grip)
    for b,a in P.items():
        if '.' not in b or b.split('.')[0]!='reach': h.rot(b,*[q*k for q in a])
    for sd in 'LR':   # relaxed fingers
        for f in range(2,6):
            for j in(1,2,3): b=f'finger{f}-{j}.{sd}'; h.curl(b,(7+4*f if j<3 else 9)*k*h.grip.get(sd,1))
    for b,a in P.items():
        if b.startswith('reach.') and k>0:
            sd=b[-1]; bpy.context.view_layer.update(); q0=[h.B[f'{n}.{sd}'].rotation_quaternion.copy() for n in ARM]; h.reach(sd,a[0],*(a[1:4])); 
            if k<1: 
                for n in ARM: B_=h.B[f'{n}.{sd}']; B_.rotation_quaternion=Quaternion().slerp(B_.rotation_quaternion,k)
            if len(a)>4 and a[4] is not None: h.grip_(sd,*[q*k for q in a[4]])
def curl(s,b,a): pb=s.B[b]; pb.rotation_quaternion=Quaternion((1,0,0),math.radians(a))
Human.curl=curl; Human.grip_=Human.grip
def base(name,pose=None,**k): h=Human(name,**k); h.grip={}; H=Head(h); C=Cloth(h,H); h.H,h.C=H,C; return h,H,C
def hems(done):   # trousers hidden under a long shirt are trimmed away, so they can never poke through
    a={o.name.split('.')[0]:o for o in done}; top=a.get('kurta') or a.get('kameez'); pt=a.get('pj') or a.get('salwar')
    if top and pt:
        z=min(v.co.z for v in top.data.vertices)+.10; g=pt.vertex_groups.new(name='cutz'); g.add([v.index for v in pt.data.vertices if v.co.z>z],1,'REPLACE'); m=pt.modifiers.new('mk','MASK'); m.vertex_group='cutz'; m.invert_vertex_group=True; bpy.context.view_layer.objects.active=pt
        while pt.modifiers[0].name!='mk': bpy.ops.object.modifier_move_up(modifier='mk')
def dress(h,stages,pose,frames=30,sett=.55,over=()):   # stages: [[(obj,kw)..],..]; stage 1 follows the body into the pose, later layers fall on top of it
    h.C.body_collider(others=over); done=[]
    for q,cl in enumerate(stages):
        for o in done: o.modifiers.new('col','COLLISION'); o.collision.thickness_outer=.012; o.collision.thickness_inner=.012; o.collision.cloth_friction=30
        for o,k in cl: simulate(o,k.pop('frames',frames),**k)
        settle([o for o,_ in cl],frames,(lambda t:(bend(h,pose,SM(0,sett,t)),bpy.context.view_layer.update())) if q==0 else None); bend(h,pose); bpy.context.view_layer.update()
        for o in done: o.modifiers.remove(o.modifiers['col'])
        done+=[o for o,_ in cl]
    [finish(o,o.get('thick',.0025)) for o in done]; [setattr(o,'parent',h.root) for o in done if o.parent is None]; hems(done); bpy.context.view_layer.update()
def rohan(pose=STAND,cam=True,**kw):
    h,H,C=base('rohan',brow=None,gender=1,age=.545,muscle=.58,weight=.47,height=.60,race=(.82,.03,.15),tint=(.62,.45,.345),skin='skin_young_caucasian_male.jpg',extra={'nose/nose-hump-incr':.30,'nose/nose-scale-vert-incr':.15,'eyes/*-eye-scale-incr':.35,'chin/chin-width-incr':.3,'chin/chin-prominent-incr':.25,'mouth/mouth-lowerlip-volume-incr':.3,'forehead/forehead-temple-decr':.2}); short(H,top=.070,side=.026,mess=.75,forward=.35,part=.35,line=.66); brows(H,n=1900,thick=1.45,rad=.00007); beard(H,15000,.0055,dens=1,rad=.00006); shade(h,H,[(h.sc,.85),(h.bm,.62)]); h.wear('outfits','male_casualsuit05',bright=.72,sat=1.05); h.wear('shoes','shoes01',bright=.6); h.done(); bend(h,pose); bpy.context.view_layer.update()
    if cam:
        c=C.J('spine01____tail'); f=min(h.P[:13380,2].max(),9)*0; y=C.P[(abs(C.P[:,0])<.05)&(abs(C.P[:,2]-1.22)<.05)][:,1].min()-.075; k=dslr(h.root,(.0,y-.062,1.19),(math.radians(8),0,0)); st=mat('strap',(.17,.065,.022),.6); nk=C.J('neck01____head')
        for sx in(-1,1): tube([(sx*.066,y-.050,1.215),(sx*.080,y+.010,1.30),(sx*.088,nk[1]-.088,nk[2]-.050),(sx*.083,nk[1]-.010,nk[2]+.016),(sx*.045,nk[1]+.062,nk[2]+.040),(0,nk[1]+.078,nk[2]+.045)],.0045,st,h.root)
    return h
def harikaka(pose=STAND,**kw):
    h,H,C=base('hari',brow=None,gender=1,age=.88,muscle=.34,weight=.40,height=.42,race=(.82,.05,.13),tint=(.60,.42,.315),skin='skin_old_caucasian_male.jpg',extra={'nose/nose-hump-incr':.9,'nose/nose-scale-vert-incr':.8,'nose/nose-scale-depth-incr':.6,'nose/nose-point-down':.6,'head/head-age-incr':.8,'cheek/*-cheek-inner-decr':1.0,'cheek/*-cheek-volume-decr':1.0,'cheek/*-cheek-bones-incr':1.0,'ears/*-ear-scale-incr':.9,'mouth/mouth-scale-horiz-incr':.95,'chin/chin-prominent-incr':.8,'chin/chin-height-incr':.4,'head/head-scale-vert-incr':.5,'eyes/*-eye-push1-in':.6,'eyes/*-eye-push2-in':.6,'eyes/*-eye-bag-incr':.9,'eyes/*-eye-scale-incr':.35,'eyebrows/eyebrows-trans-forward':.9,'forehead/forehead-temple-decr':.8,'neck/neck-scale-horiz-decr':.4},eyes='ice'); short(H,bald=.75,top=.035,side=.022,col=(.62,.60,.57),recede=.25,mess=.4); brows(H,n=2600,thick=2.1,col=(.62,.60,.57),rad=.00008); beard(H,9000,.007,col=(.72,.70,.67),dens=.8,rad=.00007); shade(h,H,[(h.sc,.12),(eyering(H,1.45),.80),(hollow(H),.45)]); pinpupil(h); kn=C.J('lowerleg01.L____head')[2]
    ku=C.obj('kurta',*C.kurta(kn-.04,ease=.020,flare=.24,vneck=.05,neck=.012,sl_ease=.024),fabric('ku',(.40,.335,.235))); pj=C.obj('pj',*C.pants(wide=.020,narrow=.020),fabric('pj',(.46,.43,.37))); sh,pin=cape(C,fabric('shawl',(.115,.032,.028),(.42,.30,.16),'stripe',weave=420,nstr=.7,scale=(.45,1)),L=.62,open_=16,yo=-.005)
    sh['thick']=.004; h.done(); dress(h,[[(ku,dict(shrink=-.05,bend=.12)),(pj,dict(shrink=-.04,bend=.12,pin=pinz(pj,top=.05,bot=.03)))],[(sh,dict(pin=pin,bend=.2,mass=.35,q=6))]],pose); topi(h,(.05,.05,.055),(.45,.05,.05)); h.wear('shoes','shoes04',bright=.5); return h
def topi(h,col,band,hgt=.066,tilt=-.06):
    H=h.H; P=H.P[:13380]; z0=H.eye[2]+H.H*.50; a=np.linspace(0,2*math.pi,64,endpoint=False); near=P[(P[:,2]>z0-.012)&(P[:,2]<z0+.03)]; c=np.array([0,(near[:,1].min()+near[:,1].max())/2]); d=near[:,:2]-c; r=np.array([(d@np.array([math.cos(q),math.sin(q)])).max() for q in a])+.010; r=(np.roll(r,1)+r+np.roll(r,-1))/3; prof=[(-.008,1.0),(.0,1.03),(.030,1.03),(.034,1.0),(hgt*.75,.97),(hgt,.84),(hgt*1.08,.55),(hgt*1.0,.25),(hgt*.98,.02)]; V_=[(math.cos(q)*r[i]*k,c[1]+math.sin(q)*r[i]*k,z0+z-(math.sin(q)*r[i]*k)*tilt+.0022*math.sin(9*q)*(z>.05)) for z,k in prof for i,q in enumerate(a)]; n=64; f=[(j*n+i,j*n+(i+1)%n,j*n+n+(i+1)%n,j*n+n+i) for j in range(len(prof)-1) for i in range(n)]; m=fabric('topi',col,weave=1500,nstr=.9,sheen=.15,scale=(3,3)); o=meshob('topi',V_,f,m,None,sub=2); o.data.materials.append(fabric('band',band,(.75,.55,.10),'stripe',scale=(3,3)))
    for i,p in enumerate(o.data.polygons):
        if i//n in(1,): p.material_index=1
    o.parent=h.a; o.parent_type='BONE'; o.parent_bone='head'; b=h.a.data.bones['head']; o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted(); return o

def longhair(H,n=1500,m=16,L=.52,col=(.008,.006,.005),wet=0,part=0,seed=8,over=.0,rad=.00008,spread=.0045,curl=0):   # centre parting, falls over shoulders; over = share that falls across the face
    f0=scalp(H,line=.60,burn=.05,nape=-.55); H.h.sc=f0; p,nn,_=H.sample(f0,n,seed); r=np.random.default_rng(seed); sd=np.where(p[:,0]-part>0,1.,-1.); fr=np.clip((H.c[1]-p[:,1])/(H.c[1]-H.front),0,1); ov=(r.random(n)<over)*(fr>.35)
    def dirf(q,N,t):
        M=np.zeros_like(q); ds=np.ones(len(q))
        for a in range(len(q)):
            l_,n_,_,d_=H.bvh.find_nearest(V(q[a]),.25)
            if l_ is not None: M[a]=n_; ds[a]=d_
        up=np.clip(1-np.abs(q[:,0]-part)/(H.w*.80),0,1)*(q[:,2]>H.eye[2]+.01); v=np.stack([sd*(1.15*up*(1-.7*ov)),np.where(ov>0,-.55*up,.22*up*fr+.03),-(.45+.8*(1-up))],1); nr=np.clip(1-ds/.03,0,1)[:,None]; v=v-np.minimum((v*M).sum(1,keepdims=True),0)*M*nr-.35*np.maximum((v*M).sum(1,keepdims=True),0)*M*nr; return nrm(nrm(v)+noise3(q,22,seed)*(.10+curl)+noise3(q,70,seed+1)*(.04+curl*.5))
    nz=H.h.C.J('neck01____head')[2] if hasattr(H.h,'C') else 0
    G=grow(H,p,nn,dirf,L*r.uniform(.72,1.05,n),k=18,stiff=.35,lift=.10,grav=.06,off=.006); fw=np.clip((nz+.03-G[...,2])/.10,0,1); G[...,1]-=fw*.042*(G[...,1]<H.c[1]+.05); G[...,1]+=fw*.030*(G[...,1]>=H.c[1]+.05); S=children(G,m,spread*(1-.35*wet),.35+.55*wet,seed,.0005); return strands(H.h,'hair',S,rad*(1+.3*wet),hairmat(col,.20 if wet else .26,wet*.8,.2),'head')
def blackeyes(h): m=mat('beye',(.002,.002,.002),.04,coat=1); [o.data.materials.clear() or o.data.materials.append(m) for o in h.obs if o.name.startswith('high-poly')]
def meera(pose=STAND,ghost=True,photo=True,dupatta=True,**kw):
    gh=dict(tint=(.60,.55,.52),skinkw=dict(pale=(.30,.36,.38,.30),wet=.22,sss=.10)) if ghost else dict(tint=(.68,.50,.385)); h,H,C=base('meera',brow=None,lash='eyelashes03',gender=0,age=.52,muscle=.42,weight=.38,height=.52,prop=.75,race=(.84,.04,.12),skin='skin_young_caucasian_female.jpg',extra={'eyes/*-eye-scale-incr':.95,'cheek/*-cheek-inner-decr':.6 if ghost else .1,'cheek/*-cheek-bones-incr':.7,'cheek/*-cheek-volume-decr':.7 if ghost else 0,'nose/nose-scale-horiz-decr':.4,'nose/nose-hump-decr':.2,'mouth/mouth-lowerlip-volume-incr':.4,'mouth/mouth-upperlip-volume-incr':.3,'head/head-oval':.4,'chin/chin-width-decr':.2,'breast/breast-volume-vert-down':0},**gh); s=1 if ghost else 0
    longhair(H,wet=s,over=.16*s,L=.60,n=1500 if ghost else 1700); brows(H,n=1000,thick=.72,rad=.000055); shade(h,H,[(h.sc,.9)]+([(eyering(H,1.35),.72),(hollow(H),.35),(tears(H,3),.9)] if ghost else [])); kn=C.J('lowerleg01.L____head')[2]
    ka=C.obj('kameez',*C.kurta(kn+.02,ease=.022,flare=.42,vneck=.045,sleeve=.92,sl_ease=.013,pleat=.014),fabric('kam',(.42,.155,.018),(.55,.40,.16),'flower',wet=.45*s)); sa=C.obj('salwar',*C.pants(wide=.018,narrow=.010,ankle=.06),fabric('sal',(.10,.018,.022),wet=.45*s)); h.done(); st=[[(ka,dict(shrink=-.04+.05*s,bend=.08)),(sa,dict(shrink=-.05,bend=.08,pin=pinz(sa,.05,.02)))]]
    if dupatta:
        n=C.J('neck01____head'); sh=C.J('upperarm01.L____head'); b=C.P[(abs(C.P[:,0])<.12)&(abs(C.P[:,2]-(n[2]-.16))<.03)][:,1].min()-.035; x=sh[0]*.66; path=[((-x-.03,n[1]+.17,n[2]-.62),(1,0,0)),((-x,n[1]+.13,n[2]-.12),(1,0,0)),((-x,n[1]-.0,n[2]+.045),(1,0,0)),((-x*.75,b+.04,n[2]-.05),(.8,0,.5)),((0,b-.01,n[2]-.16),(0,0,1)),((x*.75,b+.04,n[2]-.05),(-.8,0,.5)),((x,n[1]-.0,n[2]+.045),(-1,0,0)),((x,n[1]+.13,n[2]-.12),(-1,0,0)),((x+.03,n[1]+.17,n[2]-.62),(-1,0,0))]; du=strip(C,'dup',path,.16,fabric('dup',(.24,.030,.030),wet=.4*s,sheen=.1),nu=110,nv=12); st.append([(du,dict(bend=.05,mass=.12,air=3))]); du['thick']=.0012
    dress(h,st,pose); jh=mat('jh',(.80,.62,.28),.25,metal=1)
    for sx in(-1,1): 
        e=H.P[[i for i in H.ears if (H.P[i,0]*sx)>0]]; q=e[e[:,2].argmin()]; o=lathe([(0,.0015),(-.004,.004),(-.010,.0085),(-.013,.0088),(-.014,.004)],jh,None,(q[0],q[1],q[2]+.002)); bone(h,o,'head')
    return h
def mous(H,n=5200,col=(.028,.024,.022),L=.030,rad=.00009,seed=9,up=.55):   # big combed-out moustache, ends lifted
    e=H.eye[2]; mz=[Z(H.h.P[BM['joints'][k]].mean(0)[None])[0] for k in BM['joints'] if k.startswith('oris03.L') or k.startswith('oris04.L') or k.startswith('oris05')]; tip=H.P[:13380]; f=tip[(abs(tip[:,0])<.012)&(tip[:,2]<e-.02)&(tip[:,2]>e-.09)]; nz=f[f[:,1].argmin()][2]; zc=nz-.0125
    def mk(C,N): x=np.abs(C[:,0]); return (x<.036)*(x>.0025)*(C[:,1]<H.front+.045)*np.exp(-((C[:,2]-(zc-.10*x))/.0062)**2)
    def dv(q,N,t): s=np.sign(q[:,0]); x=np.abs(q[:,0]); return np.stack([s*(1.0),np.full(len(q),.10)+x*4,-.85+np.clip(x/.034,0,1.3)*(.75+up)*(0.6+t)],1)
    return patch(H,mk,n,lambda p:L*(.55+.75*np.clip(np.abs(p[:,0])/.034,0,1)),dv,col,rad,seed,lift=.42,grav=0,m=2,mess=.10,k=7,spread=.0009,rough=.28)
def tears(H,seed=3):   # black water running from the eyes
    J=lambda k:H.P[BM['joints'][k]].mean(0); r=np.random.default_rng(seed); S=[(sx*(abs(J('eye.L____head')[0])+r.uniform(-.011,.011)),r.uniform(.035,.085),r.uniform(.0011,.0022),r.uniform(0,6)) for sx in(-1,1) for _ in range(3)]; e=H.eye[2]
    return lambda C,N: np.clip(sum(np.exp(-((C[:,0]-x-.0025*np.sin((e-C[:,2])*160+p))/w)**2)*np.clip(((e-.010)-C[:,2])/.004,0,1)*np.clip((C[:,2]-(e-.010-L))/.02,0,1)*(C[:,1]<H.c[1]-.02) for x,L,w,p in S),0,1)
def hollow(H):   # shadow under the cheekbones
    return lambda C,N: np.exp(-(((np.abs(C[:,0])-.048)/.016)**2+((C[:,2]-H.eye[2]+.055)/.026)**2))*(C[:,1]<H.c[1])
def pinpupil(h,col=(.62,.60,.50)):   # clouded eyes, tiny black pupil
    m,N,L,p=newmat('pin'); at=N.new('ShaderNodeAttribute'); at.attribute_name='pr'; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.002,.002,.002,1); e[1].position=1; e[1].color=(.66,.62,.54,1)
    for q,c in((.115,(.002,.002,.002,1)),(.15,(.50,.50,.40,1)),(.38,(.30,.31,.24,1)),(.44,(.05,.045,.035,1)),(.50,(.66,.60,.52,1))): x=e.new(q); x.color=c
    L.new(at.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.12; p.inputs['Coat Weight'].default_value=1; p.inputs['Coat Roughness'].default_value=.02; L.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.05
    for o in h.obs:
        if not o.name.startswith('high-poly'): continue
        v=np.array([q.co for q in o.data.vertices]); d=np.zeros(len(v))
        for sx in(-1,1): k=v[:,0]*sx>0; c=(v[k].max(0)+v[k].min(0))/2; f=v[k][:,1].min(); R=(v[k][:,0].max()-v[k][:,0].min())/2; d[k]=np.where(v[k][:,1]<c[1],np.hypot(v[k][:,0]-c[0],v[k][:,2]-c[2])/R,1)
        a=o.data.attributes.new('pr','FLOAT','POINT'); a.data.foreach_set('value',d.astype(np.float32)); o.data.materials.clear(); o.data.materials.append(m)
def eyering(H,k=1):
    J=lambda k:H.P[BM['joints'][k]].mean(0); L,R=J('eye.L____head'),J('eye.R____head')
    return lambda C,N: sum(np.exp(-(((C[:,0]-e[0])/(.021*k))**2+((C[:,2]-e[2]+.004)/(.016*k))**2)**1.4)*(C[:,1]<H.c[1]) for e in(L,R))
def bone(h,o,b): o.parent=h.a; o.parent_type='BONE'; o.parent_bone=b; q=h.a.data.bones[b]; o.matrix_parent_inverse=(q.matrix_local@Matrix.Translation((0,q.length,0))).inverted(); return o
def suraj(pose=STAND,ghost=True,**kw):
    gh=dict(tint=(.58,.52,.48),skinkw=dict(pale=(.30,.36,.38,.30),wet=.22,sss=.10)) if ghost else dict(tint=(.60,.43,.33)); h,H,C=base('suraj',brow=None,gender=1,age=.52,muscle=.45,weight=.38,height=.58,race=(.84,.04,.12),skin='skin_young_caucasian_male2.jpg',extra={'eyes/*-eye-scale-incr':1.0,'cheek/*-cheek-inner-decr':.8 if ghost else .2,'cheek/*-cheek-volume-decr':.8 if ghost else 0,'cheek/*-cheek-bones-incr':.8,'head/head-oval':.7,'head/head-scale-vert-incr':.4,'nose/nose-scale-horiz-decr':.25,'mouth/mouth-lowerlip-volume-incr':.4,'chin/chin-width-decr':.3},**gh); s=1 if ghost else 0
    longhair(H,n=1500,m=14,L=.17,wet=s,part=.012,over=.14,seed=11,spread=.004,curl=.12); brows(H,n=1500,thick=1.1,rad=.00006); beard(H,40,.0005,dens=.6,rad=.00001,full=False); shade(h,H,[(h.sc,.85),(h.bm,.25)]+([(eyering(H,1.5),.85),(hollow(H),.45),(tears(H,5),1.0)] if ghost else [])); h.wear('outfits','male_casualsuit03',bright=.62 if ghost else .9,sat=.8,rough=.45 if ghost else None); h.wear('shoes','shoes02',bright=.6); h.done(); bend(h,pose)
    if ghost: blackeyes(h)
    bpy.context.view_layer.update(); return h
def dev(pose=STAND,guard=False,gam=True,scar=True,**kw):
    h,H,C=base('dev',brow=None,gender=1,age=.67,muscle=.62,weight=.60,height=.50,race=(.80,.03,.17),tint=(.50,.345,.255),skin='skin_middleage_caucasian_male.jpg',extra={'nose/nose-hump-incr':.8,'nose/nose-scale-horiz-incr':.8,'nose/nose-scale-vert-incr':.4,'nose/nose-volume-incr':.5,'head/head-square':.9,'chin/chin-width-incr':.9,'chin/chin-prominent-incr':.5,'eyes/*-eye-bag-incr':1.0,'eyes/*-eye-push1-in':.4,'eyebrows/eyebrows-trans-forward':.8,'eyebrows/eyebrows-trans-down':.6,'mouth/mouth-scale-horiz-incr':.5,'neck/neck-scale-horiz-incr':.5},**kw); short(H,top=.040,side=.020,mess=.45,col=(.05,.045,.042),recede=.25,forward=.25,wet=.5 if guard else 0); brows(H,n=2000,thick=1.35,rad=.00007); beard(H,17000,.0045,col=(.06,.055,.05),rad=.00006); h.stub=h.bm; mous(H); shade(h,H,[(h.sc,.7),(h.stub,.55),(eyering(H,1.2),.45)]); h.wear('outfits','male_casualsuit01',dye=(.36,.27,.15),bright=.9); h.shirt=h.obs[-1]; h.wear('shoes','shoes04',bright=.5); h.done()
    if guard:
        rc=fabric('rain',(.030,.045,.030),weave=60,rough=.55,sheen=0,wet=.5,nstr=.05); cp,pin=cape(C,rc,L=1.05,open_=7,slope=.42,r0=.105,dz=.075,nu=100,nv=44); cp['thick']=.002; dress(h,[[(cp,dict(pin=pin,bend=.35,mass=.30))]],pose,frames=44,over=[h.shirt]); hood(h,C,rc)
    else:
        n=C.J('neck01____head'); b=C.P[(abs(C.P[:,0])<.12)&(abs(C.P[:,2]-(n[2]-.14))<.03)][:,1].min()-.035; path=[((-.075,b-.02,n[2]-.42),(1,0,0)),((-.085,b-.012,n[2]-.16),(1,0,0)),((-.112,n[1]-.055,n[2]+.045),(.7,.7,0)),((-.092,n[1]+.055,n[2]+.075),(.3,.2,1)),((0,n[1]+.105,n[2]+.08),(0,.3,1)),((.092,n[1]+.055,n[2]+.075),(-.3,.2,1)),((.112,n[1]-.055,n[2]+.045),(-.7,.7,0)),((.085,b-.012,n[2]-.16),(-1,0,0)),((.075,b-.02,n[2]-.36),(-1,0,0))]; g=strip(C,'gam',path,.13,fabric('gam',(.55,.05,.04),(.72,.66,.55),'check',scale=(1.6,1.6)),nu=80,nv=10,pleat=.010); dress(h,[[(g,dict(bend=.08,mass=.15))]],pose,over=[h.shirt]) if gam else bend(h,pose)
        br=mat('brass',(.62,.42,.14),.28,metal=1,bump=(90,.3,.001)); k=empty(None,(0,b+.013,n[2]-.115),(math.radians(-12),0,0)); key(k,br); bone(h,k,'spine01'); tb=tube([(-.075,n[1]-.04,n[2]+.012),(-.04,b+.030,n[2]-.055),(0,b+.018,n[2]-.092),(.04,b+.030,n[2]-.055),(.075,n[1]-.04,n[2]+.012)],.0016,mat('cord',(.01,.01,.01),.8)); bone(h,tb,'spine01')
    bpy.context.view_layer.update(); return h
def key(e,m,s=1):   # the brass key of the dak bungalow, tag 44
    tube([(.017*math.cos(a)*s,0,(.020+.014*math.sin(a))*s) for a in [i*math.pi/8 for i in range(16)]],.0032*s,m,e,cyc=True); lathe([(-.075*s,.0036*s),(-.004*s,.0036*s),(-.002*s,.0060*s),(.004*s,.0060*s),(.006*s,.003*s)],m,e); box((.010*s,0,-.066*s),(.017*s,.0042*s,.013*s),m,e,.0006*s); box((.008*s,0,-.050*s),(.012*s,.0042*s,.007*s),m,e,.0006*s); return e
def hood(h,C,m):
    H=C.H; n=C.J('neck01____head'); V_=[]; k=44; R=[(n[2]-.03,.125,34,.0),(n[2]+.03,.108,34,.0),(H.eye[2]-.08,.110,42,-.004),(H.eye[2]-.02,.118,46,-.014),(H.eye[2]+.04,.122,46,-.024),(H.eye[2]+.085,.116,40,-.030),(H.top-.005,.098,26,-.030),(H.top+.018,.066,10,-.020),(H.top+.030,.030,1,-.008),(H.top+.033,.001,1,0)]
    for z,r,op,dy in R:
        for i in range(k): q=math.radians(op+(360-2*op)*i/(k-1))-math.pi/2; V_.append((r*math.cos(q),H.c[1]+.006+dy*max(0,-math.sin(q))+r*1.14*math.sin(q),z-.010*max(0,-math.sin(q))*(z>H.eye[2])))
    o=meshob('hood',V_,[(j*k+i,j*k+i+1,j*k+k+i+1,j*k+k+i) for j in range(len(R)-1) for i in range(k-1)],m,None,sub=2); q=o.modifiers.new('sl','SOLIDIFY'); q.thickness=.004; return bone(h,o,'head')
def charred(heat=1.0):   # burnt wood, embers still alive in the cracks: it was born in the fire of 1998
    m,N,L,p=newmat('saaya'); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.42); L.new(tc.outputs['Object'],mp.inputs[0]); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=6; nz.inputs['Detail'].default_value=6; L.new(mp.outputs[0],nz.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='LINEAR_LIGHT'; mx.inputs[0].default_value=.05; L.new(mp.outputs[0],mx.inputs[6]); L.new(nz.outputs[1],mx.inputs[7])
    H=None
    for sc_,w_,k_ in((13,.034,1.0),(34,.022,.40)):
        v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=sc_; L.new(mx.outputs[2],v.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=w_; r.inputs[3].default_value=k_; r.inputs[4].default_value=0; L.new(v.outputs['Distance'],r.inputs[0]); H=r.outputs[0] if H is None else (lambda q:(setattr(q,'operation','MAXIMUM'),L.new(H,q.inputs[0]),L.new(r.outputs[0],q.inputs[1]),q.outputs[0])[-1])(N.new('ShaderNodeMath'))
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.012; b.invert=True; L.new(H,b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); p.inputs['Base Color'].default_value=(.0035,.0035,.0045,1); p.inputs['Roughness'].default_value=.62; p.inputs['Specular IOR Level'].default_value=.35
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=3.2; n2.inputs['Detail'].default_value=3; L.new(tc.outputs['Object'],n2.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.50; r2.inputs[2].default_value=.72; L.new(n2.outputs[0],r2.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(H,q.inputs[0]); L.new(r2.outputs[0],q.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; L.new(q.outputs[0],pw.inputs[0]); s_=N.new('ShaderNodeMath'); s_.operation='MULTIPLY'; s_.inputs[1].default_value=5.5*heat; x_=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],x_.inputs[0]); r3=N.new('ShaderNodeMapRange'); r3.inputs[1].default_value=1.52; r3.inputs[2].default_value=1.66; r3.inputs[3].default_value=1; r3.inputs[4].default_value=.10; L.new(x_.outputs[2],r3.inputs[0]); q3=N.new('ShaderNodeMath'); q3.operation='MULTIPLY'; L.new(pw.outputs[0],q3.inputs[0]); L.new(r3.outputs[0],q3.inputs[1]); L.new(q3.outputs[0],s_.inputs[0]); p.inputs['Emission Color'].default_value=(1,.16,.018,1); L.new(s_.outputs[0],p.inputs['Emission Strength']); return m
def saaya(pose=None,smile=True,horror=True,**kw):   # eight feet, arms down to the ground, wearing his smile
    h,H,C=base('saaya',brow=None,lash=None,gender=1,age=.72,muscle=.10,weight=.02,height=1.0,race=(.7,.1,.2),tint=(.004,.004,.005),skin='skin_old_caucasian_male.jpg',extra={'mouth/mouth-scale-horiz-incr':1.0,'head/head-oval':1,'cheek/*-cheek-inner-decr':1,'cheek/*-cheek-bones-incr':.8,'chin/chin-height-incr':.8,'nose/nose-volume-decr':1,'neck/neck-scale-vert-incr':1,'ears/*-ear-scale-decr':1.0,'head/head-scale-vert-incr':.45,'head/head-scale-horiz-decr':.45,'nose/nose-scale-depth-decr':1.0,'nose/nose-scale-horiz-decr':1.0,'torso/torso-scale-horiz-decr':.6,'stomach/stomach-tone-incr':1 if 'stomach/stomach-tone-incr' in T else 0},**kw); m=charred(); h.body.data.materials[0]=m; e=mat('hole',(.0,.0,.0),.05,coat=1); [o.data.materials.clear() or o.data.materials.append(e) for o in h.obs if o.name.startswith('high-poly')]; h.grip={'L':.55,'R':.55}
    if horror: grin(h); redeyes(h); ribs(h)
    if smile and not horror: h.face(mouth_corner_puller=1.7,mouth_retraction=.8,mouth_parling=1.3,mouth_open=.18,eyebrows_LR_down=.8)
    h.done(); bend(h,pose or {'upperarm01.L':(10,40,0),'upperarm01.R':(10,-40,0),'lowerarm01.L':(-10,6,0),'lowerarm01.R':(-10,-6,0),'spine03':(14,0,0),'spine02':(12,0,0),'spine01':(10,0,0),'neck01':(-8,0,0),'head':(-22,9,0)})
    for sd in 'LR':
        for b in('upperarm01','upperarm02','lowerarm01','lowerarm02'): h.B[f'{b}.{sd}'].scale=(1,1.38,1)
        for f in range(1,6):
            for j in(1,2,3): b=h.B.get(f'finger{f}-{j}.{sd}'); b and setattr(b,'scale',(.95,1.5,.95))
    h.B['head'].scale=(1.0,1.04,1.0); h.root.scale=(1.22,)*3; bpy.context.view_layer.update(); return h

def grin(h,w=78,hh=.034,rise=.060,n=17,open_=1.0,seed=2,drop=.072,white=1.15):   # ear-to-ear mouth cut across the face, full of needle teeth
    H=h.H; P=H.P[:13380]; e=H.eye[2]; zm=e-drop; r=np.random.default_rng(seed); cy=H.c[1]-.012
    def on(th,z,off): d=V((math.sin(th),-math.cos(th),0)); l,nn,_,_=H.bvh.ray_cast(V((0,cy,z))+d*.4,-d,.5); return (l if l else V((0,cy,z))+d*.07)+d*off
    W=math.radians(w); mid=lambda u: zm+rise*abs(u)**2.2; op=lambda u: hh*open_*max(0,1-abs(u)**2.6)**.55+.0012; up=lambda u: mid(u)+op(u)*.55; lo=lambda u: mid(u)-op(u)*1.0
    dk,N,L,p=newmat('maw'); p.inputs['Base Color'].default_value=(.006,.0,.0,1); p.inputs['Roughness'].default_value=.35; p.inputs['Emission Color'].default_value=(1,.03,.005,1); p.inputs['Emission Strength'].default_value=.10
    k=61; m=7; V_=[on(W*(2*i/(k-1)-1),lo(2*i/(k-1)-1)+(up(2*i/(k-1)-1)-lo(2*i/(k-1)-1))*j/(m-1),.0022) for j in range(m) for i in range(k)]; bone(h,meshob('maw',V_,[(j*k+i,j*k+i+1,j*k+k+i+1,j*k+k+i) for j in range(m-1) for i in range(k-1)],dk),'head')
    lipm=charred(.0); lipm.name='xlip'
    for f,s_ in((up,1),(lo,-1)): bone(h,tube([on(W*u,f(u)+s_*.0030,.0050) for u in np.linspace(-1,1,31)],.0052,lipm,rad=[.5]+[1+.25*math.sin(i*2.1) for i in range(29)]+[.5],res=3,ru=4),'head')
    tm,N,L,p=newmat('fang'); p.inputs['Base Color'].default_value=(.92,.90,.84,1); p.inputs['Roughness'].default_value=.18; p.inputs['Coat Weight'].default_value=1; p.inputs['Emission Color'].default_value=(1,.96,.88,1); p.inputs['Emission Strength'].default_value=white
    vs=[];fs=[]
    for row,f,s_,cnt in(('u',up,-1,n),('l',lo,1,n-1)):
        for i in range(cnt):
            u=(2*(i+.5)/cnt-1)*.93+r.uniform(-.008,.008); H_=(up(u)-lo(u))*r.uniform(.50,.74)*(1.28 if i%3==1 else 1); wd=.93/cnt*r.uniform(.86,1.0); z0=f(u)-s_*.001; b=len(vs); ln=r.uniform(-.10,.10)/cnt; R=5
            for j in range(R): q=j/(R-1); c=wd*(1-q)**.95; z=z0+s_*H_*q; vs+=[on(W*(u-c+ln*q),z,.0030),on(W*(u+ln*q),z,.0030+.0052*(1-q)**.5+.0014),on(W*(u+c+ln*q),z,.0030)]
            for j in range(R-1): a=b+3*j; fs+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    o=meshob('fangs',vs,fs,tm); bone(h,o,'head'); return o
def redeyes(h,size=1.15,e=2.0,slant=30):   # burning red, slanted, sunk in black sockets
    H=h.H; J=lambda k:H.P[BM['joints'][k]].mean(0); mk=mat('eyr',(1,.002,.001),.2,emit=e); co=mat('eyc',(.0,.0,.0),.2); bs=mat('sock',(.0,.0,.0),.9)
    for sx,b_ in((1,'eye.L____head'),(-1,'eye.R____head')):
        c=V(J(b_)); y=c.y-.0175; R=(0,math.radians(sx*slant),math.radians(sx*14))
        def ball(n_,m,s_,dy): o=lathe([(-math.cos(a),math.sin(a)) for a in np.linspace(0,math.pi,17)],m,None,n=28); o.scale=[q*size for q in s_]; o.rotation_euler=R; o.location=(c.x*1.04,y+dy,c.z); bpy.context.view_layer.update(); return bone(h,o,'head')
        ball('s',bs,(.0225,.0050,.0175),-.0005); ball('e',mk,(.0170,.0060,.0074),-.0035); ball('c',co,(.0022,.0060,.0062),-.0042); m_=charred(.4); m_.name='brow_'; bone(h,tube([(c.x*1.04+sx*x_,y+dy_,c.z+z_) for x_,dy_,z_ in((-.022,-.006,-.001),(-.008,-.0125,.0055),(.010,-.0115,.0135),(.026,-.001,.0215))],.0060,m_,rad=[.7,1.2,1.1,.4],res=4),'head')
def ribs(h,n=6):   # bones pushing through burnt skin
    H=h.H; T_=H.top; m=charred(.5); m.name='rib'; 
    for i in range(n):
        z0=T_*(.735-.024*i)
        for sx in(-1,1):
            pts=[]
            for q in np.linspace(0,1,12): th=math.radians(8+92*q)*sx; z=z0-.045*q**.8*(1-.55*q)*T_/1.75-.012*i*q; d=V((math.sin(th),-math.cos(th),0)); l,nn,_,_=H.bvh.ray_cast(V((0,.0,z))+d*.25,-d,.3); pts.append((l if l and abs(l.x)<.17 else V((0,0,z))+d*.10)+d*.001)
            bone(h,tube(pts,.0062,m,rad=[.35,.8]+[1]*8+[.8,.4],res=3,ru=4),'spine02')

def deadface(h,seed=3,pale=(.34,.33,.27)):   # it wears a dead man's face: pale skin stretched over the burnt head, ragged at the edge
    H=h.H; n=len(h.body.data.vertices); P=H.P[:n]; e=H.eye[2]; r=np.random.default_rng(seed); x=P[:,0]; z=P[:,2]-e; th=np.degrees(np.arctan2(np.abs(x),-(P[:,1]-H.c[1]+.012)))
    rg=noise3(P,75,seed)[:,0]*.5+noise3(P,190,seed+1)[:,0]*.35+noise3(P,420,seed+2)[:,0]*.2; d=np.minimum(np.minimum((82-th)/82*.11,(.098-z)*.9),(z+.118)*.9)+rg*.012; wj=np.array(h.B['wrist.L'].bone.head_local); wd=np.array(h.B['finger3-1.L'].bone.head_local)-wj; wd/=np.linalg.norm(wd); q_=P.copy(); q_[:,0]=np.abs(x); al=(q_-wj)@wd; d=np.where(np.linalg.norm(q_-wj,axis=1)<.30,np.maximum(d,(al+.012)*.8+rg*.012),d); at=h.body.data.attributes.new('mask','FLOAT','POINT'); at.data.foreach_set('value',d.astype(np.float32))
    m=charred(.55); m.name='deadface'; N,L=m.node_tree.nodes,m.node_tree.links; p=[q for q in N if q.type=='BSDF_PRINCIPLED'][0]; o=[q for q in N if q.type=='OUTPUT_MATERIAL'][0]; s=skinmat('skin_old_caucasian_male.jpg',(.62,.56,.50),rough=.5,sss=.08,pale=(*pale,.30),wet=.12); SN=s.node_tree.nodes; mp={}
    for q in SN:
        if q.type=='OUTPUT_MATERIAL': continue
        w=N.new(q.bl_idname); mp[q.name]=w
        for a in('image','blend_type','data_type','operation'):
            if hasattr(q,a):
                try: setattr(w,a,getattr(q,a))
                except Exception: pass
        for i_,s_ in enumerate(q.inputs):
            if hasattr(s_,'default_value'):
                try: w.inputs[i_].default_value=s_.default_value
                except Exception: pass
    for l in s.node_tree.links:
        if l.to_node.name in mp: L.new(mp[l.from_node.name].outputs[list(l.from_node.outputs).index(l.from_socket)],mp[l.to_node.name].inputs[list(l.to_node.inputs).index(l.to_socket)])
    sp=[w for k,w in mp.items() if w.type=='BSDF_PRINCIPLED'][0]; A_=N.new('ShaderNodeAttribute'); A_.attribute_name='mask'; r1=N.new('ShaderNodeMapRange'); r1.inputs[1].default_value=-.0008; r1.inputs[2].default_value=.0012; L.new(A_.outputs['Fac'],r1.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.0; r2.inputs[2].default_value=.016; r2.inputs[3].default_value=1; r2.inputs[4].default_value=0; L.new(A_.outputs['Fac'],r2.inputs[0])
    src=sp.inputs['Base Color'].links[0].from_socket; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r2.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[6]); mx.inputs[7].default_value=(.045,.006,.004,1); vo=N.new('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value=16; vo.inputs['Detail'].default_value=7; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],vo.inputs[0]); r3=N.new('ShaderNodeMapRange'); r3.inputs[1].default_value=.52; r3.inputs[2].default_value=.72; r3.inputs[4].default_value=.80; L.new(vo.outputs[0],r3.inputs[0]); m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(r3.outputs[0],m2.inputs[0]); L.new(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(.10,.085,.07,1); P_=H.P[:n]; Nn=np.zeros_like(P_); np.add.at(Nn,H.F.ravel(),np.repeat(H.N,4,0)); dv=np.clip(np.maximum(eyering(H,1.75)(P_,Nn)*.96,hollow(H)(P_,Nn)*.75),0,1); a2=h.body.data.attributes.new('dkk','FLOAT','POINT'); a2.data.foreach_set('value',dv.astype(np.float32)); A2=N.new('ShaderNodeAttribute'); A2.attribute_name='dkk'; m3=N.new('ShaderNodeMix'); m3.data_type='RGBA'; L.new(A2.outputs['Fac'],m3.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.38; hs.inputs['Value'].default_value=.80; L.new(m2.outputs[2],hs.inputs['Color']); L.new(hs.outputs[0],m3.inputs[6]); m3.inputs[7].default_value=(.018,.007,.006,1); L.new(m3.outputs[2],sp.inputs['Base Color'])
    ms=N.new('ShaderNodeMixShader'); L.new(r1.outputs[0],ms.inputs[0]); L.new(p.outputs[0],ms.inputs[1]); L.new(sp.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],o.inputs[0]); h.body.data.materials[0]=m; bpy.data.materials.remove(s); return m
def humangrin(h,w=70,hh=.0215,rise=.066,n=20,drop=.0945,seed=6,white=.10):   # far too wide, and the teeth are a man's teeth: that is what is wrong with it
    H=h.H; e=H.eye[2]; zm=e-drop; r=np.random.default_rng(seed); cy=H.c[1]-.012; W=math.radians(w)
    def on(th,z,off): d=V((math.sin(th),-math.cos(th),0)); l,nn,_,_=H.bvh.ray_cast(V((0,cy,z))+d*.4,-d,.5); return (l if l else V((0,cy,z))+d*.07)+d*off
    mid=lambda u: zm+rise*abs(u)**2.0; op=lambda u: hh*max(0,1-abs(u)**3)**.6+.0008; up=lambda u: mid(u)+op(u)*.62; lo=lambda u: mid(u)-op(u)*.90
    dk,N,L,p=newmat('maw'); p.inputs['Base Color'].default_value=(.012,.0015,.001,1); p.inputs['Roughness'].default_value=.25; k=61; m=7; V_=[on(W*(2*i/(k-1)-1),lo(2*i/(k-1)-1)+(up(2*i/(k-1)-1)-lo(2*i/(k-1)-1))*j/(m-1),.0012) for j in range(m) for i in range(k)]; bone(h,meshob('maw',V_,[(j*k+i,j*k+i+1,j*k+k+i+1,j*k+k+i) for j in range(m-1) for i in range(k-1)],dk),'head')
    gm=mat('gum',(.115,.012,.012),.22,coat=.8,bump=(120,.4,.0008)); lp_=mat('lipd',(.10,.030,.026),.38,coat=.4,bump=(260,.8,.0012))
    for f,s_ in((up,1),(lo,-1)):
        bone(h,tube([on(W*u*.97,f(u*.97)-s_*.0016,.0012) for u in np.linspace(-1,1,31)],.0026,gm,rad=[.3]+[1]*29+[.3],res=3,ru=4),'head'); bone(h,tube([on(W*u,f(u)+s_*.0022,.0016) for u in np.linspace(-1,1,41)],.0030,lp_,rad=[.25]+[.8+.35*r.random() for _ in range(39)]+[.25],res=3,ru=4),'head')
    tm,N,L,p=newmat('tooth'); p.inputs['Base Color'].default_value=(.90,.875,.80,1); p.inputs['Roughness'].default_value=.16; p.inputs['Coat Weight'].default_value=1; p.inputs['Subsurface Weight'].default_value=.15; p.inputs['Subsurface Scale'].default_value=.003; p.inputs['Emission Color'].default_value=(1,.95,.86,1); p.inputs['Emission Strength'].default_value=white
    vs=[];fs=[]; pr=((0,.74),(.12,.92),(.35,1.0),(.62,1.0),(.84,.96),(.95,.84),(1.0,.62))
    for f,s_,cnt,Lk in((up,-1,n,.60),(lo,1,n+2,.52)):
        for i in range(cnt):
            u=(2*(i+.5)/cnt-1)*.955; H_=(up(u)-lo(u))*Lk*r.uniform(.90,1.08); wd=.955/cnt*r.uniform(.93,1.0); ln=r.uniform(-.05,.05)/cnt; b=len(vs); X=7; of=r.uniform(-.0006,.0006)
            for q,c in pr:
                for a in range(X): v=2*a/(X-1)-1; vs.append(on(W*(u+wd*c*v+ln*q),f(u+wd*c*v*.9)-s_*(-.0)+s_*(H_*q-.0004),.0016+of+.0026*(1-abs(v)**2.6)**.5*(1-.35*q**4)))
            for j in range(len(pr)-1):
                for a in range(X-1): c_=b+j*X+a; fs.append((c_,c_+1,c_+X+1,c_+X))
    o=meshob('teethx',vs,fs,tm,sub=1); return bone(h,o,'head')
def bloodeyes(h,glow=.16):   # wide open, wet, blood red; a pin of light where the pupil should be
    m,N,L,p=newmat('beye'); at=N.new('ShaderNodeAttribute'); at.attribute_name='pr'; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(1,.16,.06,1); e[1].position=1; e[1].color=(.16,.004,.003,1)
    for q,c in((.07,(1,.10,.03,1)),(.095,(.0,.0,.0,1)),(.20,(.0,.0,.0,1)),(.25,(.42,.003,.0015,1)),(.42,(.24,.003,.002,1)),(.47,(.05,.001,.001,1)),(.54,(.30,.010,.007,1))): x=e.new(q); x.color=c
    L.new(at.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.1; p.inputs['Coat Weight'].default_value=1; p.inputs['Coat Roughness'].default_value=.02; L.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=glow
    for o in h.obs:
        if not o.name.startswith('high-poly'): continue
        v=np.array([q.co for q in o.data.vertices]); d=np.zeros(len(v))
        for sx in(-1,1): k=v[:,0]*sx>0; c=(v[k].max(0)+v[k].min(0))/2; f=v[k][:,1].min(); R=(v[k][:,0].max()-v[k][:,0].min())/2; d[k]=np.where(v[k][:,1]<c[1],np.hypot(v[k][:,0]-c[0],v[k][:,2]-c[2])/R,1)
        a=o.data.attributes.new('pr','FLOAT','POINT'); a.data.foreach_set('value',d.astype(np.float32)); o.data.materials.clear(); o.data.materials.append(m)
def wisps(H,n=70,m=3,L=.44,seed=5):   # a few wet strands left on the skull
    p,nn,_=H.sample(scalp(H,line=.80,burn=.2,nape=-.5),n,seed); r=np.random.default_rng(seed); sd=np.sign(p[:,0]+1e-6)
    def f(q,N,t): k=np.clip((H.eye[2]+.06-q[:,2])/.06,0,1)[:,None]; a=np.stack([sd*.9,-.25+.0*sd,-.35-t*1.0+0*sd],1); return nrm(a*(1-k)+np.array([0,0,-1.])*k+noise3(q,18,seed)*.12)
    G=grow(H,p,nn,f,L*r.uniform(.4,1.1,n),k=16,stiff=.4,lift=.1,grav=.08,off=.004); S=children(G,m,.0012,.8,seed,.0004); return strands(H.h,'hair',S,.00016,hairmat((.012,.010,.009),.2,.8,.2),'head')
def saaya2(pose=None,arms=True,**kw):
    h,H,C=base('saaya',brow=None,lash=None,gender=1,age=.92,muscle=.10,weight=.03,height=1.0,race=(.8,.05,.15),tint=(.5,.5,.5),skin='skin_old_caucasian_male.jpg',extra={'head/head-scale-vert-incr':.55,'head/head-scale-horiz-decr':.5,'head/head-age-incr':1.0,'cheek/*-cheek-inner-decr':1.0,'cheek/*-cheek-volume-decr':1.0,'cheek/*-cheek-bones-incr':1.0,'chin/chin-height-incr':.7,'nose/nose-hump-incr':.7,'nose/nose-scale-vert-incr':.5,'nose/nose-volume-decr':.6,'ears/*-ear-scale-decr':.8,'eyes/*-eye-scale-incr':.9,'eyes/*-eye-push1-in':.9,'eyes/*-eye-push2-in':.9,'eyes/*-eye-bag-incr':1.0,'eyebrows/eyebrows-trans-forward':.8,'forehead/forehead-temple-decr':1.0,'neck/neck-scale-vert-incr':1,'neck/neck-scale-horiz-decr':.8,'torso/torso-scale-horiz-decr':.6},**kw); h.under=(.006,.003,.003); h.face(eye_left_opened_up=1.6,eye_right_opened_up=1.6,eyebrows_LR_up=.9,eyebrows_LR_inner_up=.5); deadface(h); humangrin(h); bloodeyes(h); longhair(H,n=85,m=3,L=.50,wet=1,over=.42,seed=21,rad=.00016,spread=.0014); h.grip={'L':.5,'R':.5}; h.done(); bend(h,pose or {})
    if arms:
        for sd in 'LR':
            for b in('upperarm01','upperarm02','lowerarm01','lowerarm02'): h.B[f'{b}.{sd}'].scale=(1,1.38,1)
    for sd in 'LR':
        for f in range(1,6):
            for j in(1,2,3): b=h.B.get(f'finger{f}-{j}.{sd}'); b and setattr(b,'scale',(.88,1.55 if j<3 else 1.3,.88))
    h.root.scale=(1.22,)*3; bpy.context.view_layer.update(); return h
