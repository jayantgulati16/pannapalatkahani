"""Real strand hair (Blender curves, Principled Hair) for scalp, brows, beard, moustache."""
from human import *; from mathutils.bvhtree import BVHTree
def hairmat(col=(.012,.008,.006),rough=.32,wet=0,var=.25):
    m=bpy.data.materials.new('hair'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); L=m.node_tree.links; o=N.new('ShaderNodeOutputMaterial'); h=N.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; h.inputs['Color'].default_value=(*col,1); h.inputs['Roughness'].default_value=rough; h.inputs['Radial Roughness'].default_value=.35; h.inputs['Random Roughness'].default_value=.3; h.inputs['Coat'].default_value=wet
    i=N.new('ShaderNodeHairInfo'); hs=N.new('ShaderNodeHueSaturation'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1-var; mr.inputs[4].default_value=1+var*2.5; L.new(i.outputs['Random'],mr.inputs[0]); L.new(mr.outputs[0],hs.inputs['Value']); hs.inputs['Color'].default_value=(*col,1); L.new(hs.outputs[0],h.inputs['Color']); L.new(h.outputs[0],o.inputs[0]); return m
class Head:   # landmarks in rest pose, world metres
    def __init__(s,h):
        s.h=h; P=Z(h.P); s.P=P; J=lambda k:P[BM['joints'][k]].mean(0); s.eye=(J('eye.L____head')+J('eye.R____head'))/2; s.top=P[:13380,2].max(); s.F=np.array(h.bf); b=P[:13380]; m=b[:,2]>s.eye[2]-.02; s.c=np.array([0,(b[m][:,1].min()+b[m][:,1].max())/2,s.eye[2]+.02]); s.w=abs(b[(b[:,2]>s.eye[2]+.03)][:,0]).max(); s.front=b[m][:,1].min(); s.back=b[m][:,1].max(); s.H=s.top-s.eye[2]
        ears=set()
        for k in('ears/l-ear-scale-incr','ears/r-ear-scale-incr'):
            if k in T: i_,d_=tgt(k); q_=np.linalg.norm(d_,axis=1); ears|=set(int(x) for x in i_[q_>.30*q_.max()])
        s.ears=ears; t=s.F; s.bvh=BVHTree.FromPolygons([tuple(p) for p in b],[tuple(int(x) for x in q) for q in t])
        a,b_,c,d=(P[t[:,i]] for i in range(4)); n=np.cross(c-a,d-b_); s.A=np.linalg.norm(n,axis=1)/2; s.N=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12); s.C=(a+b_+c+d)/4; s.isear=np.array([sum(int(v) in ears for v in q)>=3 for q in t])
    def sample(s,mask,n,seed=1):   # mask(C,N)->0..1 density
        r=np.random.default_rng(seed); w=s.A*np.clip(mask(s.C,s.N),0,1)*(~s.isear); w/=w.sum(); f=r.choice(len(w),n,p=w); u,v=r.random((2,n)); q=s.F[f]; P=s.P; p=(P[q[:,0]]*((1-u)*(1-v))[:,None]+P[q[:,1]]*(u*(1-v))[:,None]+P[q[:,2]]*(u*v)[:,None]+P[q[:,3]]*((1-u)*v)[:,None]); return p,s.N[f],q
def strands(h,name,S,rad,m,bone='head',tip=.15):   # S: (n,k,3) rest-pose world points
    n,k,_=S.shape; c=bpy.data.hair_curves.new(name); c.add_curves([k]*n); c.points.foreach_set('position',S.astype(np.float32).ravel()); R=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); t=np.linspace(0,1,k); R.data.foreach_set('value',np.tile(rad*(1-(1-tip)*t**2),n).astype(np.float32)); c.materials.append(m); o=bpy.data.objects.new(name,c); link(o); o.parent=h.a; o.parent_type='BONE'; o.parent_bone=bone; b=h.a.data.bones[bone]; o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted(); h.strands=getattr(h,'strands',[])+[o]; return o
nrm=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def noise3(p,f,seed=0):   # smooth pseudo noise, vectorised
    r=np.random.default_rng(seed); A_=r.normal(0,f,(6,3)); ph=r.uniform(0,6.28,(6,3)); return sum(np.sin((p@A_[i])[:,None]+ph[i]) for i in range(6))/3
def grow(H,p,n,dirf,length,k=8,grav=0,stiff=.75,off=.004,collide=True,lift=.35,step=None):   # integrate a guide field; dirf(p,n,t)->direction
    S=[p]; d=nrm(n*lift+dirf(p,n,0)); L=np.broadcast_to(length,(len(p),)).copy(); q=p.copy()
    for i in range(1,k):
        t=i/(k-1); w=dirf(q,n,t); d=nrm(d*stiff+w*(1-stiff)+np.array([0,0,-1.])*grav*t); q=q+d*(L/(k-1))[:,None]
        if collide:
            for j in range(len(q)):
                l,nn,_,ds=H.bvh.find_nearest(V(q[j]),.2)
                if l is not None:
                    x=(V(q[j])-l).dot(nn)
                    if x<off*(1+t): q[j]+=np.array(nn)*(off*(1+t)-x)
        S.append(q.copy())
    return np.stack(S,1)
def children(G,m,spread=.006,clump=.55,seed=0,frizz=.0015,lenvar=.25):   # G guides (n,k,3) -> n*m strands clumped to the guide tip
    r=np.random.default_rng(seed); n,k,_=G.shape; t=np.linspace(0,1,k)[None,:,None]; o=r.normal(0,spread,(n*m,1,3)); B=np.repeat(G,m,0); S=B+o*(1-clump*t)+np.cumsum(r.normal(0,frizz,(n*m,k,3)),1)*t
    u=1-lenvar*r.random((n*m,1)); T_=np.linspace(0,1,k)[None]*u*(k-1); i=np.minimum(T_.astype(int),k-2); f=(T_-i)[...,None]; a=np.take_along_axis(S,i[...,None].repeat(3,2),1); b=np.take_along_axis(S,(i+1)[...,None].repeat(3,2),1); return a+(b-a)*f
def scalp(H,line=.62,recede=0,bald=0,burn=-.20,nape=-.80,soft=.05):   # hairline in units of H.H above the eyes; y is -1 at the forehead, +1 at the back
    e=H.eye[2]; h=H.H
    def f(C,N):
        x=np.abs(C[:,0])/H.w; z=(C[:,2]-e)/h; y=(C[:,1]-H.c[1])/(H.back-H.c[1]); lo=np.interp(y,[-1.2,-.62,-.44,-.30,-.20,-.06,.02,.22,.34,.9],[line-.02,line-.06,.30,.16,burn,burn,.02,.02,-.40,nape]); hl=line-.08*x**2+recede*np.exp(-((x-.55)/.22)**2); lo=np.where(y<-.44,np.maximum(lo,np.where(x<.8,hl,.0)),lo)+.02*np.sin(C[:,0]*300+C[:,1]*260)
        d=np.clip((z-lo)/soft+.5,0,1)
        if bald: d*=np.clip((z<.62)+np.clip((x-.72)*5,0,1)+(1-bald)*.6*(z>=.62)+(y>.75),0,1)
        return d
    return f
def shade(h,H,fs,name='shade'):   # darkens the skin under hair and stubble: fs = [(mask,amount)]
    P=H.P[:len(h.body.data.vertices)]; N=np.zeros_like(P); np.add.at(N,H.F.ravel(),np.repeat(H.N,4,0)); N=nrm(N); v=np.zeros(len(P))
    for f,a in fs: v=np.maximum(v,np.clip(f(P,N),0,1)*a)
    v[list(i for i in H.ears if i<len(v))]=0; at=h.body.data.attributes.new(name,'FLOAT','POINT'); at.data.foreach_set('value',v.astype(np.float32)); nt=h.body.data.materials[0].node_tree; n=nt.nodes; p=[q for q in n if q.type=='BSDF_PRINCIPLED'][0]; A_=n.new('ShaderNodeAttribute'); A_.attribute_name=name; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; src=p.inputs['Base Color'].links[0].from_socket; nt.links.new(A_.outputs['Fac'],mx.inputs[0]); nt.links.new(src,mx.inputs[6]); mx.inputs[7].default_value=(*h.under,1); nt.links.new(mx.outputs[2],p.inputs['Base Color'])
def short(H,n=4200,m=14,top=.062,side=.022,seed=3,mess=.6,part=.0,col=(.012,.008,.006),forward=.5,rad=.00009,wet=0,**sc):
    p,nn,_=H.sample(scalp(H,**sc),n,seed); H.h.sc=scalp(H,**sc); z=np.clip((p[:,2]-H.eye[2])/H.H,-.6,1); L=side+(top-side)*np.clip((z-.35)/.4,0,1); cr=np.array([0,H.back-.045,H.top-.02])
    def dirf(q,N,t):
        away=q-cr; tg=away-(away*N).sum(1,keepdims=True)*N; w=nrm(tg); fr=np.clip((z-.5)*2,0,1)[:,None]; w=w*(1-fr*.4)+np.array([part,-forward,.10])*fr; return nrm(w+noise3(q,55,seed)*mess*.55*(.3+fr)+np.array([0,0,-.35])*(1-fr))
    G=grow(H,p,nn,dirf,L*(1+.25*np.random.default_rng(seed).normal(0,1,n).clip(-1.5,1.5)),k=7,stiff=.62,lift=.55,grav=.10+.25*wet); S=children(G,m,.0030,.45+.45*wet,seed,.0007); return strands(H.h,'hair',S,rad,hairmat(col,.28,wet))
def patch(H,mask,n,length,dirv,col,rad=.00006,seed=5,lift=.4,grav=.1,m=1,mess=.25,bone='head',k=5,spread=.002,rough=.35):
    p,nn,_=H.sample(mask,n,seed); L=length(p) if callable(length) else length; dv=dirv if callable(dirv) else (lambda q,N,t:np.broadcast_to(np.array(dirv,float),q.shape)); f=lambda q,N,t:nrm(dv(q,N,t)+noise3(q,90,seed)*mess); G=grow(H,p,nn,f,L*np.random.default_rng(seed).uniform(.7,1.2,n),k=k,lift=lift,grav=grav,off=.0006,collide=False); S=G if m==1 else children(G,m,spread,.5,seed,.0006); mm=hairmat(col,rough); mm.name='xhair'; return strands(H.h,'patch',S,rad,mm,bone)
def brows(H,col=(.010,.007,.005),n=900,thick=1.0,rad=.00005,arch=0,seed=2):
    e=H.eye; J=lambda k:H.P[BM['joints'][k]].mean(0); ex=abs(J('eye.L____head')[0])
    def mk(C,N): x=np.abs(C[:,0]); u=(x-ex*.38)/(ex*1.30); zc=e[2]+.0225+.0055*np.sin(np.clip(u,0,1)*2.6)+arch*.004*u; w=.0052*thick*(1-.55*np.clip(u,0,1)); return ((u>0)&(u<1)&(C[:,1]<H.c[1]))*np.exp(-((C[:,2]-zc)/w)**2)
    return patch(H,mk,n,.0095*(.8+.2*thick),lambda q,N,t:np.stack([np.sign(q[:,0])*1.0,np.full(len(q),.25),np.where(np.abs(q[:,0])<ex*.75,.75,-.10)],1),col,rad,seed,lift=.35,grav=0,mess=.18)
def beard(H,n=5000,length=.004,col=(.010,.008,.006),mous=True,dens=1,seed=4,rad=.00005,low=.105,full=True,m=1,grav=.3):
    e=H.eye[2]; P=H.P; J=P[BM['joints']['jaw____tail']].mean(0) if 'jaw____tail' in BM['joints'] else None; mz=e-.066
    def mk(C,N):
        x=np.abs(C[:,0]); z=C[:,2]-e; y=(C[:,1]-H.front); bd=(z<-.052-.028*np.clip((.052-x)/.03,0,1)*(x<.052))&(z>-low-.012)&(y<.105)&((z<-.072)|(x>.030))&(N[:,2]>-.9); lip=(x<.029)&(z<-.056)&(z>-.079); ms=(z>-.0605)&(z<-.047)&(x<.034)&(y<.03); sb=(x>.055)&(y>.055)&(y<.095)&(z<-.012)&(z>-.075); r=(bd&~lip&full)|(ms&mous)|(sb&full); return r*dens*(.75+.25*np.sin(C[:,0]*400)*np.sin(C[:,2]*350))
    H.h.bm=mk
    return patch(H,mk,n,length,lambda q,N,t:np.stack([q[:,0]*6,np.full(len(q),-.05),np.full(len(q),-1.0)],1),col,rad,seed,lift=.45,grav=grav,m=m,mess=.35)
