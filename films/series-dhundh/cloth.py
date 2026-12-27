"""Tailor-made Indian clothes: cut from the body surface, then settled with Blender's cloth solver."""
from hair import *
def bw(h,pre): return h.W[:,[i for i,b in enumerate(BM['bones']) if b['name'].startswith(pre)]][:13380].sum(1)
def loops(F):   # boundary loops of a quad patch
    c={}
    for q in F:
        for a,b in zip(q,np.roll(q,-1)): c[(int(a),int(b))]=1
    nx={a:b for a,b in c if (b,a) not in c}; out=[]
    while nx:
        a=next(iter(nx)); L=[a]; b=nx.pop(a)
        while b!=a and b in nx: L.append(b); b=nx.pop(b)
        out.append(L)
    return out
def smooth(P,F,it=8,lam=.5,fix=()):
    E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]),1),axis=0); n=len(P); d=np.bincount(E.ravel(),minlength=n)[:,None].clip(1)
    fix=np.array(list(fix),int)
    for _ in range(it): s=np.zeros_like(P); np.add.at(s,E[:,0],P[E[:,1]]); np.add.at(s,E[:,1],P[E[:,0]]); Q=P+lam*(s/d-P); Q[fix]=P[fix] if len(fix) else Q[fix]; P=Q
    return P
def normals(P,F): n=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]); v=np.zeros_like(P); np.add.at(v,F.ravel(),np.repeat(n,4,0)); return nrm(v)
class Cloth:
    def __init__(s,h,H): s.h,s.H=h,H; s.P=Z(h.P)[:13380]; s.F=H.F; s.N=normals(s.P,s.F); s.J=lambda k:Z(h.P[BM['joints'][k]].mean(0)[None])[0]
    def cut(s,sel,ease,sm=6):   # patch of the body pushed out: sel = vertex bool, ease = m or array
        f=s.F[sel[s.F].all(1)]; u=np.unique(f); mp=-np.ones(len(s.P),int); mp[u]=np.arange(len(u)); f=mp[f]; e=np.broadcast_to(ease,(len(s.P),))[u]; B={i for L in loops(f) for i in L}; P=smooth(s.P[u],f,sm,fix=B)+s.N[u]*e[:,None]; P=smooth(P,f,3); return P,f,s.h.W[u].copy()
    def kurta(s,hem,ease=.014,flare=.10,neck=.0,sleeve=1.0,sl_ease=.018,rings=16,vneck=.10,pleat=.012,slit=False):
        h=s.h; P=s.P; zc=s.J('upperleg01.L____head')[2]+.02; up=bw(h,'upperarm')+bw(h,'lowerarm')+bw(h,'wrist'); hand=bw(h,'finger')+bw(h,'wrist')+bw(h,'metacarpal'); n0=s.J('neck01____head'); el,wr=s.J('lowerarm01.L____head'),s.J('wrist.L____head'); q_=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1); ax=wr-el; la=(q_-el)@ax/(ax@ax); sh=s.J('upperarm01.L____head'); ub=el-sh; lu=(q_-sh)@ub/(ub@ub); xl=.97*(sleeve*2-1) if sleeve>.5 else None; arm=(up+hand)>.5
        nk=n0[2]+.030+neck-vneck*np.exp(-(P[:,0]/.034)**2)*(P[:,1]<n0[1]); sel=np.where(arm,(la<xl) if xl is not None else (lu<sleeve*2),(P[:,2]>zc)&(P[:,2]<nk)); ez=np.where(arm,sl_ease,ease+.006*np.clip((1.15-P[:,2]/s.H.top*1.75)*4,0,1)); p,f,W=s.cut(sel,ez); L=loops(f); lo=min(L,key=lambda q:p[q,2].mean()); lo=lo if True else lo; R0=p[lo]; c=R0.mean(0); legs=P[(P[:,2]<zc)&~arm]; k=len(lo); ang=np.arctan2(R0[:,1]-c[1],R0[:,0]-c[0]); V_=[p];F_=[f];W_=[W]; prev=np.array(lo); base=len(p); r0=np.hypot(R0[:,0]-c[0],R0[:,1]-c[1])
        for i in range(1,rings+1):
            t=i/rings; z=R0[:,2]*(1-t)+hem*t if i==rings else R0[:,2]+(hem-R0[:,2])*t; zm=z.mean(); near=legs[np.abs(legs[:,2]-zm)<.03]; la_=np.arctan2(near[:,1]-c[1],near[:,0]-c[0]); lr=np.hypot(near[:,0]-c[0],near[:,1]-c[1]); hull=np.array([max([0]+list((lr*np.cos(la_-a))[np.abs(np.angle(np.exp(1j*(la_-a))))<.9])) for a in ang]); r=np.maximum(r0*(1+flare*t),hull+.02)+pleat*t*np.sin(ang*9+1)+pleat*.6*t*np.sin(ang*17); q=np.stack([c[0]+r*np.cos(ang),c[1]+r*np.sin(ang),z],1); new=np.arange(base,base+k); base+=k; V_.append(q); F_.append(np.stack([prev,new,np.roll(new,-1),np.roll(prev,-1)],1)); 
            w=np.zeros((k,163),np.float32); nm={b['name']:j for j,b in enumerate(BM['bones'])}; g=np.clip(.5+(q[:,0]-c[0])/.16,0,1); a=.75*t; w[:,nm['root'] if 'root' in nm else nm['spine05']]=1-a; w[:,nm['upperleg01.L']]=a*g; w[:,nm['upperleg01.R']]=a*(1-g); W_.append(w); prev=new
        return np.concatenate(V_),np.concatenate(F_),np.concatenate(W_)
    def pants(s,top=.0,ankle=.075,wide=.035,narrow=.012,ease=.012):
        h=s.h; P=s.P; zt=s.J('spine05____head')[2]+.02+top; arm=(bw(h,'upperarm')+bw(h,'lowerarm')+bw(h,'wrist')+bw(h,'finger'))>.3; sel=(P[:,2]<zt)&(P[:,2]>ankle)&~arm; zc=s.J('upperleg01.L____head')[2]; t=np.clip((zc-P[:,2])/(zc-ankle),0,1); e=np.where(P[:,2]>zc,ease,ease+(wide-ease)*np.sin(np.clip(t*1.6,0,1)*pi/2)*(1-t)**.5+narrow*t); return s.cut(sel,e)
    def obj(s,n,P,f,W,m,solid=.003,sub=1):
        h=s.h; uv=np.zeros((len(P),2)); a=np.abs(P[:,0])>.24*s.H.top/1.75; uv[:,0]=np.where(a&(P[:,2]>.9),np.arctan2(P[:,1],P[:,2]-1.2)*.07,np.arctan2(P[:,0],-P[:,1])*.22); uv[:,1]=np.where(a&(P[:,2]>.9),np.abs(P[:,0]),P[:,2]); o=h.mesh(n,P,[tuple(int(x) for x in q) for q in f],[tuple(int(x) for x in q) for q in f],uv,W,m,sub=0); return o
    def body_collider(s,off=.004,others=()):
        for o in [s.h.body]+list(others):
            c=o.modifiers.new('col','COLLISION'); o.collision.thickness_outer=off; o.collision.cloth_friction=18; o.collision.damping=.6
def simulate(o,frames=30,mass=.25,bend=.4,stiff=12,pin=None,air=1.5,shrink=0,selfc=False,q=8,grav=1):
    c=o.modifiers.new('cloth','CLOTH'); st=c.settings; st.quality=q; st.mass=mass; st.tension_stiffness=st.compression_stiffness=stiff; st.shear_stiffness=stiff*.4; st.bending_stiffness=bend; st.air_damping=air; st.tension_damping=st.compression_damping=8; st.shrink_min=shrink; st.effector_weights.gravity=grav; c.collision_settings.collision_quality=3; c.collision_settings.distance_min=.004; c.collision_settings.use_self_collision=selfc; c.collision_settings.self_distance_min=.004
    if pin is not None: g=o.vertex_groups.new(name='pin'); [g.add([int(i)],float(w),'REPLACE') for i,w in enumerate(pin) if w>0]; st.vertex_group_mass='pin'
    c.point_cache.frame_start=1; c.point_cache.frame_end=frames; return c
def settle(objs,frames=30,step=None):   # run all solvers together and freeze the result
    sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=frames; sc.gravity=(0,0,-9.81)
    for f in range(1,frames+1):
        if step: step(f/frames)
        sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); R=[]
    for o in objs: e=o.evaluated_get(dg); me=e.to_mesh(); a=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); R.append(a); e.to_mesh_clear()
    for o,a in zip(objs,R):
        for m in list(o.modifiers): o.modifiers.remove(m)
        o.data.vertices.foreach_set('co',a); o.data.update()
def finish(o,solid=.0025,sub=2,wr=0):
    if solid: m=o.modifiers.new('s','SOLIDIFY'); m.thickness=solid; m.offset=1
    m=o.modifiers.new('ss','SUBSURF'); m.levels=m.render_levels=sub
def sheet(h,n,P,nu,nv,m,uvs=(1,1)):   # grid (nv,nu,3)
    P=P.reshape(-1,3); f=[(j*nu+i,j*nu+i+1,j*nu+nu+i+1,j*nu+nu+i) for j in range(nv-1) for i in range(nu-1)]; me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in P],[],f); u=me.uv_layers.new(name='uv'); uv=np.array([(i/(nu-1)*uvs[0],j/(nv-1)*uvs[1]) for j in range(nv) for i in range(nu)]); u.data.foreach_set('uv',uv[np.array(f)].astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(m); o=link(bpy.data.objects.new(n,me)); return o
def fabric(n,col,col2=None,pattern=None,rough=.85,weave=900,sheen=.35,wet=0,scale=(1,1),border=None,nstr=.35,var=.12):   # pattern: 'check','stripe','dots','flower'
    m,N,L,p=newmat(n); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale[0],scale[1],1); L.new(tc.outputs['UV'],mp.inputs[0]); uv=mp.outputs[0]; c=N.new('ShaderNodeRGB'); c.outputs[0].default_value=(*[q*(1-.35*wet) for q in col],1); cur=c.outputs[0]
    def mix(f,a,b,mode='MIX',fac=None): x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode; (L.new(f,x.inputs[0]) if fac is None else setattr(x.inputs[0],'default_value',fac)); L.new(a,x.inputs[6]); (L.new(b,x.inputs[7]) if hasattr(b,'links') else setattr(x.inputs[7],'default_value',(*b,1))); return x.outputs[2]
    def wave(d,s,lo,hi): w=N.new('ShaderNodeTexWave'); w.bands_direction=d; w.inputs['Scale'].default_value=s; L.new(uv,w.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; L.new(w.outputs['Fac'],r.inputs[0]); return r.outputs[0]
    if pattern=='check':
        for d,s_ in(('X',8),('Y',8)): f=wave(d,s_,.45,.55); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.55; L.new(f,q.inputs[0]); cur=mix(q.outputs[0],cur,col2)
    if pattern=='stripe': cur=mix(wave('X',9,.80,.86),cur,col2)
    if pattern in('dots','flower'):
        vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=26 if pattern=='dots' else 24; vo.inputs['Randomness'].default_value=.15 if pattern=='dots' else .5; L.new(uv,vo.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.20; r.inputs[2].default_value=.16; L.new(vo.outputs['Distance'],r.inputs[0]); cur=mix(r.outputs[0],cur,col2)
    no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5; no.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],no.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=1-var*2; r.inputs[4].default_value=1+var; L.new(no.outputs[0],r.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); L.new(cur,hs.inputs['Color']); L.new(r.outputs[0],hs.inputs['Value']); L.new(hs.outputs[0],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=nstr; b.inputs['Distance'].default_value=.0012; w1=N.new('ShaderNodeTexWave'); w1.inputs['Scale'].default_value=weave/6.28; w2=N.new('ShaderNodeTexWave'); w2.bands_direction='Y'; w2.inputs['Scale'].default_value=weave/6.28; ad=N.new('ShaderNodeMath'); L.new(uv,w1.inputs[0]); L.new(uv,w2.inputs[0]); L.new(w1.outputs['Fac'],ad.inputs[0]); L.new(w2.outputs['Fac'],ad.inputs[1]); L.new(ad.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=rough*(1-.55*wet); p.inputs['Sheen Weight'].default_value=sheen*(1-wet); p.inputs['Specular IOR Level'].default_value=.25+.35*wet; p.inputs['Coat Weight'].default_value=.12*wet; p.inputs['Coat Roughness'].default_value=.25; return m
pi=math.pi

SM=lambda a,b,x: (lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
def cape(C,m,L=.75,open_=28,slope=.22,r0=.078,dz=.035,nu=90,nv=34,lift=0,name='cape',yo=.0,uvs=(5,1.6)):   # disc sheet over the shoulders, open at the front
    n=C.J('neck01____head'); a=np.radians(np.linspace(open_,360-open_,nu))-math.pi/2; r=r0+np.linspace(0,L,nv)**1.0; P=np.stack([np.stack([n[0]+q*np.cos(a)*1.0,n[1]+yo+q*np.sin(a)*.92,np.full(nu,n[2]+dz-slope*(q-r0)+lift)],1) for q in r]); o=sheet(C.h,name,P,nu,nv,m,uvs); return o,np.concatenate([np.ones(nu),np.zeros(nu*(nv-1))])
def strip(C,name,path,width,m,nu=70,nv=12,pleat=.012,uvs=(4,.8)):   # long narrow cloth along a polyline of (point, side vector)
    pts=np.array([p for p,_ in path],float); sd=nrm(np.array([q for _,q in path],float)); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]); u=np.linspace(0,d[-1],nu); cu=lambda A_:np.stack([np.interp(u,d,A_[:,i]) for i in range(3)],1); c=cu(pts); s=nrm(cu(sd))
    for _ in range(4): c[1:-1]=(c[:-2]+2*c[1:-1]+c[2:])/4; s[1:-1]=nrm((s[:-2]+2*s[1:-1]+s[2:])/4)
    t=nrm(np.gradient(c,axis=0)); nn=nrm(np.cross(t,s)); w=np.linspace(-.5,.5,nv); P=np.stack([c+s*(width*q)+nn*(pleat*math.sin(i*2.2)) for i,q in enumerate(w)]); return sheet(C.h,name,P,nu,nv,m,uvs)
def freeze(h,o): o.parent=h.root; o.matrix_parent_inverse=h.root.matrix_world.inverted(); return o
