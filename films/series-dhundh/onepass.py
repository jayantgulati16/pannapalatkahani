"""One render per frame: colour + AOVs (normals+id, distance+height). Replaces the three passes of toon.shoot for film work."""
from toon import *; import OpenEXR
def prep_aov():
    s=bpy.context.scene; vl=bpy.context.view_layer; have={a.name for a in vl.aovs}
    for n in('NX','DX','MX'):
        if n not in have: a=vl.aovs.add(); a.name=n; a.type='COLOR'
    r=np.random.default_rng(7)
    for m in bpy.data.materials:
        if not m.node_tree or m.get('aov'): continue
        N,L=m.node_tree.nodes,m.node_tree.links; ou=[q for q in N if q.type=='OUTPUT_MATERIAL']
        if not ou or not ou[0].inputs[0].links: continue
        pr=[q for q in N if q.type=='BSDF_PRINCIPLED']; m['aov']=1; idv=float(.12+.8*r.random()) if not m.name.startswith(('hair','xhair')) else .06
        if m.name.startswith(('drop','xhair')):   # marker: a water drop, to be filled from its surroundings
            o=N.new('ShaderNodeOutputAOV'); o.aov_name='MX'; o.inputs[0].default_value=(1,1,1,1); continue
        if m.name.startswith(('beam','flm','cgl')) or (pr and pr[0].inputs['Transmission Weight'].default_value>.5): continue
        flat=m.name.startswith(('leaf','hair','xhair','mud','ground','forrest')); al=pr[0].inputs['Alpha'].links[0].from_socket if pr and pr[0].inputs['Alpha'].links else None
        def M(op,a,b): q=N.new('ShaderNodeMath'); q.operation=op; [L.new(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x) for i,x in enumerate((a,b))]; return q.outputs[0]
        g=N.new('ShaderNodeNewGeometry'); k=N.new('ShaderNodeCombineXYZ')
        if flat: k.inputs[0].default_value=k.inputs[1].default_value=.5
        else:
            v=N.new('ShaderNodeVectorTransform'); v.vector_type='NORMAL'; v.convert_from='WORLD'; v.convert_to='CAMERA'; x=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],v.inputs[0]); L.new(v.outputs[0],x.inputs[0])
            for a in(0,1): L.new(M('ADD',M('MULTIPLY',x.outputs[a],.5),.5),k.inputs[a])
        k.inputs[2].default_value=idv; c=N.new('ShaderNodeCameraData'); p=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],p.inputs[0]); d=N.new('ShaderNodeCombineXYZ'); L.new(M('EXPONENT',M('MULTIPLY',c.outputs['View Distance'],-.05),0),d.inputs[0]); L.new(M('ADD',p.outputs[2],10.0),d.inputs[1]); d.inputs[2].default_value=1
        if m.name.startswith('hair'): o=N.new('ShaderNodeOutputAOV'); o.aov_name='MX'; o.inputs[0].default_value=(0,1,0,1)
        for nm,src in(('NX',k.outputs[0]),('DX',d.outputs[0])):
            o=N.new('ShaderNodeOutputAOV'); o.aov_name=nm
            if al: sc=N.new('ShaderNodeVectorMath'); sc.operation='SCALE'; L.new(src,sc.inputs[0]); L.new(al,sc.inputs['Scale']); src=sc.outputs[0]
            L.new(src,o.inputs[0])
def frame(path):   # path: .../0001 -> _c.png + npy
    s=bpy.context.scene; bpy.ops.render.render(); im=bpy.data.images['Render Result']; f=s.render.image_settings; f.media_type='IMAGE'; f.file_format='PNG'; im.save_render(path+'_c.png',scene=s); f.media_type='MULTI_LAYER_IMAGE'; f.color_depth='32'; im.save_render(path+'_m.exr',scene=s); f.media_type='IMAGE'
    with OpenEXR.File(path+'_m.exr',separate_channels=True) as e: C={k_:c for p_ in e.parts for k_,c in p_.channels.items()}; G=lambda n:np.stack([[c.pixels for k_,c in C.items() if k_.endswith(f'{n}.{q}')][0] for q in 'RGB'],-1).astype(np.float32); nx,dx,mx=G('NX'),G('DX'),G('MX'); hc=mx[...,1]; mx=mx[...,0]
    w=dx[...,2]; W_=np.maximum(w[...,None],.05); a=np.where(w[...,None]>.05,dx/W_,0); nn=np.where(w[...,None]>.05,nx/W_,0); drop=(w<.12)&(mx>.35); sky=(w+mx<.5)&~drop
    if drop.any():
        from scipy.ndimage import distance_transform_edt as edt
        dr2=drop; ix=edt(dr2,return_distances=False,return_indices=True); a[sky]=0; nn[sky]=0
        for q in(a,nn): q[dr2]=q[tuple(i[dr2] for i in ix)]
        sky=(a[...,0]<1e-5)
    a[sky]=0; nn[sky]=0; ho=cv2.boxFilter(hc.astype(np.float32),-1,(5,5)); hm=(ho>.42)&~sky; sp=(hc>.015)&~hm&~sky
    if sp.any():   # single strands over skin: draw the skin, not the strand
        from scipy.ndimage import distance_transform_edt as edt
        ix=edt((hc>.015)|sky,return_distances=False,return_indices=True); nn[sp]=nn[tuple(i[sp] for i in ix)]
    nn[hm]=(.5,.5,.06); dist=np.where(a[...,0]<1e-5,200,-np.log(np.maximum(a[...,0],1e-6))/.05); np.save(path+'_d.npy',np.stack([dist,a[...,1]],-1).astype(np.float32)); np.save(path+'_n.npy',nn); os.path.exists(path+'_m.exr') and os.remove(path+'_m.exr'); os.replace(path+'_c.png',path+'.png')
