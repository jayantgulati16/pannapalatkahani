"""Realistic people for धुंध का घर. Base body, shapes, skins, clothes, hair: MakeHuman data, CC0. Pose: Blender armature."""
import sys,math,os; sys.path[:0]=['/home/claude/h3d']
import bpy,numpy as np; from mathutils import Vector as V,Matrix,Euler,Quaternion
from pack import load,A
import json
BM,BA=load('base.pack'); TM,TA=load('targets.pack'); CAT=json.load(open(A+'catalog.json')); T=TM['targets']; BP=BA['positions'].reshape(-1,3).astype(np.float64); FACE=dict(zip(range(1),[0]))
def tgt(k):
    o,n,s=T[k]; i=np.cumsum(TA['idx'][o:o+n].astype(np.int64)); f=lambda a:np.cumsum(TA[a+'lo'][o:o+n].astype(np.int64)|(TA[a+'hi'][o:o+n].astype(np.int64)<<8)).astype(np.uint16).astype(np.int16).astype(np.float64)*s; return i,np.stack([f('x'),f('y'),f('z')],1)
def shape(gender=1,age=.5,muscle=.5,weight=.5,height=.5,prop=.6,race=(.55,.25,.20),extra={}):   # race = caucasian, asian, african
    P=BP.copy(); w={}
    G={'male':gender,'female':1-gender}; old=max(0,(age-.5)*2); AG={'young':1-old if age>=.5 else (age-.1875)/.3125,'old':old,'child':0 if age>=.5 else 1-(age-.1875)/.3125}
    tri=lambda x,a,b,c:{a:max(0,1-2*x),b:1-abs(2*x-1),c:max(0,2*x-1)}; MU=tri(muscle,'minmuscle','averagemuscle','maxmuscle'); WE=tri(weight,'minweight','averageweight','maxweight'); HE={'minheight':max(0,1-2*height),'maxheight':max(0,2*height-1)}; PR={'idealproportions':max(0,2*prop-1),'uncommonproportions':max(0,1-2*prop)}
    for g,a in G.items():
        for y,b in AG.items():
            for r,c in zip(('caucasian','asian','african'),race): w[f'macrodetails/{r}-{g}-{y}']=a*b*c
            for m,d in MU.items():
                for q,e in WE.items():
                    w[f'macrodetails/universal-{g}-{y}-{m}-{q}']=a*b*d*e
                    for h,f in HE.items(): w[f'macrodetails/height/{g}-{y}-{m}-{q}-{h}']=a*b*d*e*f
                    for h,f in PR.items(): w[f'macrodetails/proportions/{g}-{y}-{m}-{q}-{h}']=a*b*d*e*f
    for k,v in extra.items():
        for kk in ([k] if k in T else [k.replace('/*-','/l-'),k.replace('/*-','/r-')]): w[kk]=w.get(kk,0)+v
    for k,v in w.items():
        if v>1e-4 and k in T: i,d=tgt(k); np.add.at(P,i,d*v)
        elif v>1e-4: print('missing',k)
    return P
Z=lambda P: np.stack([P[:,0],-P[:,2],P[:,1]],1)*.1   # y-up decimetres -> z-up metres, facing -y
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def quads(sz,v):
    out=[];k=0
    for n in map(int,sz): out.append(tuple(int(x) for x in v[k:k+n])); k+=n
    return out
def tex(name,cs='sRGB'):
    im=bpy.data.images.load(A+'textures/'+name,check_existing=True); im.colorspace_settings.name=cs; return im
def newmat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; p=[x for x in N if x.type=='BSDF_PRINCIPLED'][0]; return m,N,m.node_tree.links,p
def skinmat(img,tint=(1,1,1),sss=.12,rough=.48,pale=None,wet=0):
    m,N,L,p=newmat('skin'); t=N.new('ShaderNodeTexImage'); t.image=tex(img); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1); L.new(t.outputs[0],mx.inputs[6]); c=mx.outputs[2]
    if pale: mx2=N.new('ShaderNodeMix'); mx2.data_type='RGBA'; mx2.inputs[0].default_value=pale[3]; mx2.inputs[7].default_value=(*pale[:3],1); L.new(c,mx2.inputs[6]); c=mx2.outputs[2]
    L.new(c,p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(1,.35,.2); p.inputs['Subsurface Scale'].default_value=.012; p.inputs['Specular IOR Level'].default_value=.42; p.inputs['Coat Weight'].default_value=wet; p.inputs['Coat Roughness'].default_value=.12
    tc=N.new('ShaderNodeTexCoord'); n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=420; n1.inputs['Detail'].default_value=4; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.18; b.inputs['Distance'].default_value=.0012; bw=N.new('ShaderNodeRGBToBW'); L.new(t.outputs[0],bw.inputs[0]); b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.35; b2.inputs['Distance'].default_value=.004; L.new(bw.outputs[0],b2.inputs['Height'])
    L.new(tc.outputs['Object'],n1.inputs[0]); L.new(n1.outputs[0],b.inputs['Height']); L.new(b2.outputs[0],b.inputs['Normal']); L.new(b.outputs[0],p.inputs['Normal']); return m
def texmat(mt,tint=None,rough=None,hair=False,alpha=False,normal=True,sat=1,dye=None,bright=1):
    m,N,L,p=newmat(mt.get('name','x')); f=mt['diffuse']; d=f.rsplit('.',1); im=f
    if dye and os.path.exists(A+f'textures/{d[0]}_dye.{d[1]}'): im=f'{d[0]}_dye.{d[1]}'
    t=N.new('ShaderNodeTexImage'); t.image=tex(im); c=t.outputs[0]
    if sat!=1 or bright!=1: h=N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=bright; L.new(c,h.inputs['Color']); c=h.outputs[0]
    tn=dye or tint
    if tn: mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tn,1); L.new(c,mx.inputs[6]); c=mx.outputs[2]
    L.new(c,p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough if rough is not None else mt.get('roughness',.7); p.inputs['Specular IOR Level'].default_value=.3
    if alpha or mt.get('alpha') in('mask','blend'):
        t2=N.new('ShaderNodeTexImage'); t2.image=tex(f); L.new(t2.outputs[1],p.inputs['Alpha'])
    if normal and mt.get('normal'): tn_=N.new('ShaderNodeTexImage'); tn_.image=tex(mt['normal'],'Non-Color'); nm=N.new('ShaderNodeNormalMap'); L.new(tn_.outputs[0],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal'])
    if hair: p.inputs['Anisotropic'].default_value=.6
    return m
class Human:
    def __init__(s,name='h',skin='skin_young_caucasian_male.jpg',tint=(1,1,1),eyes='darkbrown',brow='eyebrow006',browc=(.10,.07,.05),lash='eyelashes02',teeth='teeth_base',skinkw={},**sh):
        s.n=name; s.P=shape(**sh); z0=s.P[:13380,1].min(); s.P[:,1]-=z0; s.obs=[]; s.root=link(bpy.data.objects.new(name,None)); W=np.zeros((len(s.P),163),np.float32); off=BA['wOff'].astype(int); r=np.repeat(np.arange(len(s.P)),np.diff(off)); W[r,BA['wBone']]=BA['wVal']; s.W=W; s.hide=set()
        s.arm(); f=quads([4]*(len(BA['faceVerts'])//4),BA['faceVerts']); s.bf=f; s.body=s.mesh('body',Z(s.P)[:max(max(q) for q in f)+1],f,quads([4]*len(f),BA['faceUVs']),BA['uvs'].reshape(-1,2),W,skinmat(skin,tint,**skinkw))
        s.eye=s.proxy('proxies/eyes_high-poly.pack',s.eyemat(eyes)); it=lambda g,i:next(x for x in CAT[g] if x['id']==i)
        for g,i,c in(('eyebrows',brow,browc),('eyelashes',lash,(.02,.02,.02))):
            if i: x=it(g,i); s.proxy(x['file'],texmat(x['material'],tint=c if g=='eyelashes' else None,rough=.8,alpha=True,bright=.35 if g=='eyebrows' else 1))
        x=it('teeth',teeth); s.proxy(x['file'],texmat(x['material'],rough=.25)); x=CAT['tongue']; s.proxy(x['file'],texmat(x['material'],rough=.35)); s.units={}; s.under=(.02,.014,.011)
    def eyemat(s,i): x=next(q for q in CAT['eyes'] if q['id']==i); m=texmat(x['material'],rough=.08,alpha=True); p=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; p.inputs['Coat Weight'].default_value=1; p.inputs['Coat Roughness'].default_value=.02; p.inputs['Specular IOR Level'].default_value=.6; return m
    def arm(s):
        J=lambda k:V(Z(s.P[BM['joints'][k]].mean(0)[None])[0]); a=bpy.data.armatures.new(s.n+'_a'); s.a=link(bpy.data.objects.new(s.n+'_a',a),s.root); bpy.context.view_layer.objects.active=s.a; bpy.ops.object.mode_set(mode='EDIT'); E={}
        for b in BM['bones']:
            e=a.edit_bones.new(b['name']); e.head=J(b['head']); e.tail=J(b['tail']); 
            if (e.tail-e.head).length<1e-4: e.tail=e.head+V((0,0,.02))
            e.align_roll(V((0,-1,0))) if abs((e.tail-e.head).normalized().y)<.95 else e.align_roll(V((0,0,1))); E[b['name']]=e
        for b in BM['bones']:
            if b.get('parent'): E[b['name']].parent=E[b['parent']]
        bpy.ops.object.mode_set(mode='OBJECT'); s.B=s.a.pose.bones; [setattr(q,'rotation_mode','QUATERNION') for q in s.B]
    def mesh(s,n,P,f,fuv,uv,W,m,sub=1,solid=0):
        me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in P],[],f); u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.concatenate([uv[list(q)] for q in fuv]).astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(m); me.update(); o=link(bpy.data.objects.new(n,me),s.root)
        for j,b in enumerate(BM['bones']):
            i=np.nonzero(W[:,j]>1e-3)[0]
            if len(i):
                g=o.vertex_groups.new(name=b['name'])
                for q in i: g.add([int(q)],float(W[q,j]),'REPLACE')
        am=o.modifiers.new('a','ARMATURE'); am.object=s.a; am.use_deform_preserve_volume=True
        if solid: so=o.modifiers.new('s','SOLIDIFY'); so.thickness=solid; so.offset=0
        if sub: ss=o.modifiers.new('ss','SUBSURF'); ss.levels=ss.render_levels=sub
        s.obs.append(o); return o
    def fit(s,m,a,P=None):
        P=s.P if P is None else P; R=a['refs'].reshape(-1,3).astype(int); w=a['weights'].reshape(-1,3); of=a['offsets'].reshape(-1,3).astype(np.float64); sc=np.array([abs(P[q[0],k]-P[q[1],k])/q[2] if q else 1. for k,q in zip((0,1,2),m['scale'])]) if m.get('scale') else np.ones(3); return (P[R]*w[...,None]).sum(1)+of*sc
    def proxy(s,f,mt,sub=0,push=0,**k):
        m,a=load(f); P=s.fit(m,a); R=a['refs'].reshape(-1,3).astype(int); W=(s.W[R]*np.clip(a['weights'].reshape(-1,3),0,None)[...,None]).sum(1); W/=np.maximum(W.sum(1,keepdims=True),1e-6); o=s.mesh(m['id'],Z(P),quads(a['faceSizes'],a['faceVerts']),quads(a['faceSizes'],a['faceUVs']),a['uvs'].reshape(-1,2),W,mt,sub=sub,**k); o['pk']=f; s.hide|=set(int(x) for x in a['deleteVerts']); return o
    def wear(s,g,i,sub=1,**mk): x=next(q for q in CAT[g] if q['id']==i); mt=x['material'] if 'material' in x else x['materials'][0]; return s.proxy(x['file'],texmat(mt,**mk),sub=sub)
    def done(s):   # drop skin under the clothes
        if s.hide:
            g=s.body.vertex_groups.new(name='hid'); g.add([i for i in s.hide if i<len(s.body.data.vertices)],1,'REPLACE'); m=s.body.modifiers.new('m','MASK'); m.vertex_group='hid'; m.invert_vertex_group=True
            while s.body.modifiers[0].name!='m': bpy.context.view_layer.objects.active=s.body; bpy.ops.object.modifier_move_up(modifier='m')
        return s
    def face(s,**u):   # expression units: name -> weight (l/r shorthand: 'eyebrows-*-up')
        P=s.P.copy()
        for k,v in u.items():
            k=k.replace('_','-')
            for q in ([k] if 'expression/units/caucasian/'+k in T else [k.replace('LR',x) for x in('left','right')]): i,d=tgt('expression/units/caucasian/'+q); np.add.at(P,i,d*v)
        for o in s.obs:
            if o.name.startswith('body'): Q=Z(P)[:len(o.data.vertices)]
            elif 'pk' in o and any(t in o['pk'] for t in('eyebrow','eyelash','teeth','tongue','eyes_','hair')): m,a=load(o['pk']); Q=Z(s.fit(m,a,P))
            else: continue
            o.data.vertices.foreach_set('co',Q.astype(np.float32).ravel()); o.data.update()
    def rot(s,b,x=0,y=0,z=0):   # degrees, in WORLD axes at rest: x = nod forward(+), y = roll, z = turn
        pb=s.B[b]; R=pb.bone.matrix_local.to_3x3(); q=Euler([math.radians(v) for v in(x,y,z)]).to_matrix(); pb.rotation_quaternion=(R.inverted()@q@R).to_quaternion()
def _rb(a,b): return V(a).normalized().rotation_difference(V(b).normalized())
def _frame(x,y): x=V(x).normalized(); z=x.cross(V(y)).normalized(); y=z.cross(x); return Matrix((x,y,z)).transposed()
def _setw(s,b,Q):   # Q: absolute rotation (root space) applied to the rest bone
    pb=s.B[b]; R=pb.bone.matrix_local.to_quaternion(); p=pb.parent; bpy.context.view_layer.update(); PQ=(p.matrix.to_quaternion()@p.bone.matrix_local.to_quaternion().inverted()) if p else Quaternion(); pb.rotation_quaternion=R.inverted()@(PQ.inverted()@Q)@R; bpy.context.view_layer.update()
def reach(s,sd,target,pole=None,fdir=None,palm=None):   # hand to a point (root space); fdir = where the fingers point, palm = where the palm faces
    J=lambda b:s.a.data.bones[b+'.'+sd].head_local.copy(); S0,E0,W0=J('upperarm01'),J('lowerarm01'),J('wrist'); l1,l2=(E0-S0).length,(W0-E0).length
    for b in('upperarm01','upperarm02','lowerarm01','lowerarm02','wrist'): s.B[b+'.'+sd].rotation_quaternion=(1,0,0,0)
    bpy.context.view_layer.update(); S=s.B['upperarm01.'+sd].head.copy(); t=V(target); d=t-S; L=min(d.length,(l1+l2)*.995); d.normalize(); a=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-a*a)); x=1 if sd=='L' else -1; pl=V(pole or (x*.5,.5,-.8)); pl=(pl-d*pl.dot(d)).normalized(); E=S+d*a+pl*h; W=S+d*L
    _setw(s,'upperarm01.'+sd,_rb(E0-S0,E-S)); _setw(s,'lowerarm01.'+sd,_rb(W0-E0,W-E))
    if fdir is not None:
        k=s.a.data.bones; f0=k['finger3-1.'+sd].head_local-W0; ac=k['finger2-1.'+sd].head_local-k['finger5-1.'+sd].head_local; p0=f0.cross(ac)*(-x); Q=(_frame(fdir,palm)@_frame(f0,p0).transposed()).to_quaternion(); q0=_rb(W0-E0,W-E); _setw(s,'lowerarm02.'+sd,q0.slerp(Q,.45) if q0.dot(Q)>0 else q0.slerp(-Q,.45)); _setw(s,'wrist.'+sd,Q)
def grip(s,sd,a=60,thumb=25,fs=(2,3,4,5),each=None):
    for f in fs:
        for j in(1,2,3): s.curl(f'finger{f}-{j}.{sd}',(each or {}).get(f,a)*(1 if j<3 else .7))
    for j in(2,3): s.curl(f'finger1-{j}.{sd}',thumb)
def foot(s,sd,target,pole=(0,-1,0)):   # ankle to a point
    J=lambda b:s.a.data.bones[b+'.'+sd].head_local.copy(); S0,E0,W0=J('upperleg01'),J('lowerleg01'),J('foot'); l1,l2=(E0-S0).length,(W0-E0).length
    for b in('upperleg01','upperleg02','lowerleg01','lowerleg02','foot'): s.B[b+'.'+sd].rotation_quaternion=(1,0,0,0)
    bpy.context.view_layer.update(); S=s.B['upperleg01.'+sd].head.copy(); d=V(target)-S; L=min(d.length,(l1+l2)*.998); d.normalize(); a=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-a*a)); pl=V(pole); pl=(pl-d*pl.dot(d)).normalized(); E=S+d*a+pl*h; W=S+d*L; _setw(s,'upperleg01.'+sd,_rb(E0-S0,E-S)); _setw(s,'lowerleg01.'+sd,_rb(W0-E0,W-E)); _setw(s,'foot.'+sd,Quaternion())
def hand(s,sd,p): b=s.B['wrist.'+sd]; m=s.a.matrix_world@b.matrix; return m.to_translation()   # wrist, world
def palmpt(s,sd): return (s.a.matrix_world@s.B['finger3-1.'+sd].matrix).to_translation()
for _f in(reach,grip,foot,palmpt): setattr(Human,_f.__name__,_f)
