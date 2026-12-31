"""Full-HD cartoon frames: colour at a small size, geometry (normals, id, distance) at 1080 with free shaders, colour lifted to 1080 along the geometry, then ink and paint at 1080."""
from toon import *; import toon,OpenEXR,time
from scipy.ndimage import distance_transform_edt as edt
SW=[]
def prep():
    s=bpy.context.scene; vl=bpy.context.view_layer; have={a.name for a in vl.aovs}; SW.clear()
    for n in('NX','DX','MX'):
        if n not in have: a=vl.aovs.add(); a.name=n; a.type='COLOR'
    r=np.random.default_rng(7)
    for m in bpy.data.materials:
        if not m.node_tree: continue
        N,L=m.node_tree.nodes,m.node_tree.links; ou=[q for q in N if q.type=='OUTPUT_MATERIAL']
        if not ou or not ou[0].inputs[0].links: continue
        src=ou[0].inputs[0].links[0].from_socket; pr=[q for q in N if q.type=='BSDF_PRINCIPLED']; hair=m.name.startswith('hair'); idv=float(.12+.8*r.random()) if not hair else .06; tr=N.new('ShaderNodeBsdfTransparent')
        if m.name.startswith(('beam','drop','flm','xhair','cgl')) or (pr and pr[0].inputs['Transmission Weight'].default_value>.5): SW.append((m,ou[0],src,tr.outputs[0])); continue
        em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=0; ch=em.outputs[0]; al=pr[0].inputs['Alpha'].links[0].from_socket if pr and pr[0].inputs['Alpha'].links else None
        def M(op,a,b): q=N.new('ShaderNodeMath'); q.operation=op; [L.new(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x) for i,x in enumerate((a,b))]; return q.outputs[0]
        if al: mx=N.new('ShaderNodeMixShader'); L.new(al,mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(ch,mx.inputs[2]); ch=mx.outputs[0]
        flat=hair or m.name.startswith(('leaf','mud','ground','forrest')); g=N.new('ShaderNodeNewGeometry'); k=N.new('ShaderNodeCombineXYZ')
        if flat: k.inputs[0].default_value=k.inputs[1].default_value=.5
        else:
            v=N.new('ShaderNodeVectorTransform'); v.vector_type='NORMAL'; v.convert_from='WORLD'; v.convert_to='CAMERA'; x=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],v.inputs[0]); L.new(v.outputs[0],x.inputs[0])
            for a in(0,1): L.new(M('ADD',M('MULTIPLY',x.outputs[a],.5),.5),k.inputs[a])
        k.inputs[2].default_value=idv; c=N.new('ShaderNodeCameraData'); p=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],p.inputs[0]); d=N.new('ShaderNodeCombineXYZ'); L.new(M('EXPONENT',M('MULTIPLY',c.outputs['View Distance'],-.05),0),d.inputs[0]); L.new(M('ADD',p.outputs[2],10.0),d.inputs[1]); d.inputs[2].default_value=1; O_=[]
        for nm,sr in(('NX',k.outputs[0]),('DX',d.outputs[0]))+((('MX',None),) if hair else ()):
            o=N.new('ShaderNodeOutputAOV'); o.aov_name=nm; o.mute=True
            if sr is None: o.inputs[0].default_value=(0,1,0,1)
            else:
                if al: sc=N.new('ShaderNodeVectorMath'); sc.operation='SCALE'; L.new(sr,sc.inputs[0]); L.new(al,sc.inputs['Scale']); sr=sc.outputs[0]
                L.new(sr,o.inputs[0])
        SW.append((m,ou[0],src,ch))
def geo(on): 
    for m,o,a,b in SW: m.node_tree.links.new(b if on else a,o.inputs[0])
_g=None
def shots(path,CW,cs,GW,gs):
    s=bpy.context.scene; f=s.render.image_settings; c=s.cycles; cam=s.camera.data; cam.dof.use_dof=False; T=[time.time()]
    geo(False); s.render.resolution_x=CW; s.render.resolution_y=CW*16//9; c.samples=cs; c.use_denoising=True; c.max_bounces=4; bpy.ops.render.render(); im=bpy.data.images['Render Result']; f.media_type='IMAGE'; f.file_format='PNG'; f.color_depth='16'; im.save_render(path+'_c.png',scene=s); T.append(time.time())
    geo(True); s.render.resolution_x=GW; s.render.resolution_y=GW*16//9; c.samples=gs; c.use_denoising=False; bpy.ops.render.render(); f.media_type='MULTI_LAYER_IMAGE'; f.color_depth='32'; im.save_render(path+'_m.exr',scene=s); f.media_type='IMAGE'; T.append(time.time())
    with OpenEXR.File(path+'_m.exr',separate_channels=True) as e: C={k_:x for p_ in e.parts for k_,x in p_.channels.items()}; G=lambda n:np.stack([[x.pixels for k_,x in C.items() if k_.endswith(f'{n}.{q}')][0] for q in 'RGB'],-1).astype(np.float32); nx,dx,mx=G('NX'),G('DX'),G('MX')
    os.remove(path+'_m.exr'); I=cv2.cvtColor(cv2.imread(path+'_c.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGR2RGB).astype(np.float32)/65535; os.remove(path+'_c.png'); w=dx[...,2]; W_=np.maximum(w[...,None],.05); a=dx/W_; n=nx/W_; hc=mx[...,1]; sky=w<.5
    ho=cv2.boxFilter(hc,-1,(7,7)); hm=(ho>.42)&~sky; sp=(hc>.015)&~hm&~sky
    a[sky]=0; n[sky]=0
    if sp.any(): ix=edt(hc>.015,return_distances=False,return_indices=True); q=tuple(i[sp] for i in ix); n[sp]=n[q]; a[sp]=a[q]   # loose strands take the look of what is behind them
    n[hm]=(.5,.5,.06); D=np.where(a[...,0]<1e-5,200,-np.log(np.maximum(a[...,0],1e-6))/.05).astype(np.float32); return I,n,D,a[...,1].astype(np.float32),hm,T
def lift(I,n,D):   # joint upsampling: every sharp pixel takes colour only from small pixels of the same surface
    H,W=D.shape; h,w=I.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); fx=(xx+.5)*w/W-.5; fy=(yy+.5)*h/H-.5; x0=np.floor(fx).astype(np.int32); y0=np.floor(fy).astype(np.int32); lx=np.clip(((np.arange(w)+.5)*W/w).astype(int),0,W-1); ly=np.clip(((np.arange(h)+.5)*H/h).astype(int),0,H-1); nl=n[ly][:,lx]; Dl=np.log(np.clip(D,.2,200))[ly][:,lx]; LD=np.log(np.clip(D,.2,200)); A=np.zeros((H,W,3),np.float32); S_=np.zeros((H,W),np.float32)
    for dy in(-1,0,1,2):
        for dx in(-1,0,1,2):
            X=np.clip(x0+dx,0,w-1); Y=np.clip(y0+dy,0,h-1); i=Y*w+X; e=((x0+dx-fx)**2+(y0+dy-fy)**2)*1.1; q=nl.reshape(-1,3).take(i,0); e+=((q[...,0]-n[...,0])**2+(q[...,1]-n[...,1])**2)*26+np.minimum(np.abs(q[...,2]-n[...,2])*60,9)+np.minimum(np.abs(Dl.ravel().take(i)-LD)*22,9); g=np.exp(-e); A+=I.reshape(-1,3).take(i,0)*g[...,None]; S_+=g
    return A/np.maximum(S_[...,None],1e-12)
def edges(n,D,k):
    sob=lambda c:np.hypot(cv2.Sobel(c,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(c,cv2.CV_32F,0,1,ksize=3)); n=n.astype(np.float32); nb=cv2.GaussianBlur(n,(0,0),.7); en=np.clip((np.hypot(sob(nb[...,0]),sob(nb[...,1]))-.55)/.9,0,1); hr=(np.abs(n[...,2]-.06)<.004).astype(np.uint8); ha=cv2.GaussianBlur(cv2.dilate(hr,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),2.0); en*=1-np.clip(ha*3,0,1); ei=np.clip((sob(nb[...,2])-.10)/.22,0,1)*np.clip(1.1-ha*2.2,0,1); ld=np.log(np.clip(D,.2,200)).astype(np.float32); ed=np.clip((sob(cv2.GaussianBlur(ld,(0,0),.7))-.16)/.30,0,1)*(1-np.clip(ha*1.6-.2,0,1)); E=np.maximum(np.maximum(en*.75,ei),ed)
    c,lb,st,_=cv2.connectedComponentsWithStats((E>.18).astype(np.uint8),connectivity=8); sm=st[:,4]<60; sm[0]=False; E=np.where(sm[lb],0,E).astype(np.float32); E=cv2.GaussianBlur(cv2.dilate(E,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2,2))),(0,0),.8); return np.clip(E*1.3,0,1)
def ink(I,n,D,Z,out,ink_=(.012,.016,.030),line=1.0,fog=(.10,.16,.19),dens=.035,start=2,low=0,glows=(),rain=0,seed=1,rseed=0,vig=.5,sat=1.30,bands=6,grade=(1,1,1),bloom=.8,contrast=1.05,far=0,lift_=(.010,.018,.042),dof=None):
    H,W=D.shape; k=W/1080; I8=(np.clip(I,0,1)*255).astype(np.uint8); I8=cv2.bilateralFilter(I8,7,18,2.4); I8=cv2.addWeighted(I8,1.75,cv2.GaussianBlur(I8,(0,0),2.2),-.75,0); L=(I8.astype(np.float32)/255)**2.2; g0=np.clip(L.mean(2,keepdims=True),1e-4,None); g=g0**(1/2.2); qn=g*bands; fl=np.floor(qn); t=qn-fl; st=(fl+np.clip((t-.5)/.42+.5,0,1))/bands; st=.50*st+.50*g; L=L*np.clip(st**2.2/g0,.4,2.4); L=L+np.array(lift_,np.float32)*np.exp(-L.mean(2,keepdims=True)*9)*(.35+.65*np.clip(n[...,1:2],0,1)); m=L.mean(2,keepdims=True); L=np.clip(m+(L-m)*sat,0,None)
    d=np.where(D<.05,200,D); z=np.where(d>=200,6,Z-10); E=edges(n,D,k)*line/(1+np.clip(d-3,0,60)*.035); L=L*(1-.92*E[...,None])+np.minimum(L,np.array(ink_,np.float32))*.9*E[...,None]
    no=.55*nz2(W,H,W/3,seed)+.3*nz2(W,H,W/7,seed+1)+.15*nz2(W,H,W/16,seed+2); n2=np.floor(no*7)/7*.35+no*.65; dn=dens*(.5+1.0*n2)+low*np.exp(-np.clip(z,0,9)/.55)*(.3+1.3*n2); T_=np.exp(-np.clip(d-start,0,None)*dn)[...,None].astype(np.float32); F=(np.array(fog)[None,None]*(.70+.6*n2[...,None])).astype(np.float32); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    for gx,gy,r,c,s_ in glows: q=np.hypot(X-gx*W,Y-gy*H)/(r*W); F=F+np.array(c,np.float32)*s_*np.exp(-q*2.2)[...,None]
    L=L*T_+F*(1-T_)
    for gx,gy,r,c,s_ in glows: q=np.hypot(X-gx*W,Y-gy*H)/(r*W); L=L+np.array(c,np.float32)*s_*.20*np.exp(-q*3.0)[...,None]
    L=L.astype(np.float32)
    if dof:   # focus distance, blur in pixels for things infinitely far
        co=np.clip(dof[1]*np.abs(d-dof[0])/d-7,0,34).astype(np.float32); co=cv2.GaussianBlur(co,(0,0),3); lv_=[0,4,9,18,36]; ims=[L]+[cv2.GaussianBlur(L,(0,0),v/3.2) for v in lv_[1:] if v/2<co.max()+2]; R_=L.copy()
        for i in range(1,len(ims)): t=np.clip((co-lv_[i-1])/(lv_[i]-lv_[i-1]),0,1)[...,None]; R_=R_*(1-t)+ims[i]*t
        L=R_
    if rain: L0=L; L=toon._rf0(L,rain,1000+rseed,k); L=np.where((d>far)[...,None],L,L0)
    L=L.astype(np.float32); b=np.clip(L-.50,0,1.5); sm=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA); bl=.45*cv2.GaussianBlur(sm,(0,0),W/70/4)+.35*cv2.GaussianBlur(sm,(0,0),W/22/4); L=L+bloom*cv2.resize(bl,(W,H))
    q=np.hypot((X-W/2)/(W*.78),(Y-H/2)/(H*.72)); L=L*(1-vig*np.clip(q-.35,0,1)**1.4)[...,None]*np.array(grade,np.float32); I=np.clip(L,0,1)**(1/2.2); I=np.clip((I-.5)*contrast+.5,0,1); cv2.imwrite(out,cv2.cvtColor((I*255).astype(np.uint8),cv2.COLOR_RGB2BGR))
toon._rf0=toon.rainfall
