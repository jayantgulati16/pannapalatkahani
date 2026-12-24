import sys,time,os; HERE='/home/claude/e23'; sys.path.insert(0,HERE)
from kit import *
def build(W=540,spp=16):
    global s,fog,G,B,H,D,C,cam,key,rim,fill,sun,mehndi,cardF,cardB,skinm
    s=reset(); s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.cycles.samples=spp
    fog=world(trees=((-3.3,7.2,1.05,4),(3.5,8.0,1.1,9),(-1.2,14,1.2,12,.6),(3.0,16,1.3,5,.5),(-5.2,10,1.2,15,.5),(-4.4,1.5,1.0,21,.7),(4.6,.8,1.0,31,.7)),moonpos=(5.0,42,17.5),fogy=((3.6,1.0),(5.6,2.2),(8.5,3.0),(11,3.8)),bend=.0)
    sun=bpy.data.objects['moon']; G=Garden(HERE+'/tex'); B=baraat(); H=Hero(); D=Hero('dulha'); C=Churel(); cam=camera()
    key=light('key',(-1.6,-3.2,2.6),(0,0,1.4),(.62,.80,1),55,1.6); rim=light('rim',(1.8,2.4,3.0),(0,0,1.5),(.45,.80,1),150,1.0); fill=light('fill',(.9,-2.4,1.0),(0,0,1.6),(1,.62,.36),10,.8)
    for o in (key,rim,fill): o['e']=o.data.energy; o['l']=o.location.copy(); o['r']=o.rotation_euler.copy()
    skinm=H.skin
    mehndi=mat('mehndi',(.40,.185,.095),.5,sss=.2); N=mehndi.node_tree.nodes; L=mehndi.node_tree.links; p=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]; tc=[n for n in N if n.type=='TEX_COORD'][0]
    v=N.new('ShaderNodeTexVoronoi'); v.feature='F1'; v.inputs['Scale'].default_value=34; v.inputs['Randomness'].default_value=.35; L.new(tc.outputs['Object'],v.inputs['Vector']); m=N.new('ShaderNodeMath'); m.operation='SINE'; mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=19; L.new(v.outputs['Distance'],mm.inputs[0]); L.new(mm.outputs[0],m.inputs[0])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.30; r.color_ramp.elements[0].color=(.40,.185,.095,1); r.color_ramp.elements[1].position=.42; r.color_ramp.elements[1].color=(.10,.018,.006,1); L.new(m.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color'])
    cardF=pic('cardF',HERE+'/tex/card.png',.42,.56,solid=0,rough=.5,emit=.10,fog=False); cardB=pic('cardB',HERE+'/tex/back.png',.42,.56,rough=.5,emit=.10,fog=False)
def lights(org=(0,0,0),k=1,r=1,f=1,yaw=0):
    q=Euler((0,0,yaw)).to_matrix()
    for o,m in ((key,k),(rim,r),(fill,f)):
        o.location=q@V(o['l'])+V(org); o.rotation_euler=(q@Euler(o['r']).to_matrix()).to_euler(); o.data.energy=o['e']*m
def mood(n):
    F,a,ae,sc,se,top={'night':((.024,.082,.115),(.10,.26,.36),.28,(.50,.76,1),3.0,(.004,.014,.028)),'warm':((.034,.078,.118),(.13,.26,.36),.30,(.50,.76,1),2.8,(.005,.015,.032)),'dawn':((.33,.30,.30),(.55,.55,.62),.75,(1,.74,.48),2.6,(.30,.38,.50)),'dead':((.012,.040,.060),(.07,.20,.30),.16,(.45,.72,1),2.0,(.002,.008,.016))}[n]
    for m in bpy.data.materials:
        if m.node_tree and any(x.type=='CAMERA' for x in m.node_tree.nodes):
            for x in m.node_tree.nodes:
                if x.type=='EMISSION': x.inputs[0].default_value=(*F,1)
    for x in s.world.node_tree.nodes:
        if x.type=='VALTORGB': x.color_ramp.elements[0].color=(*F,1); x.color_ramp.elements[1].color=(*top,1)
        if x.type=='BACKGROUND' and not x.inputs[0].links: x.inputs[0].default_value=(*a,1); x.inputs[1].default_value=ae
    sun.data.color=sc; sun.data.energy=se; bpy.data.objects['moond'].hide_render=n=='dawn'
    for f in bpy.data.materials['sheet'].node_tree.nodes:
        if f.type=='EMISSION': f.inputs[0].default_value=(*[min(1,c*2.0) for c in F],1)
FAR=(0,-90,-40)
def clear(night=True):
    H.pose(pos=FAR); D.pose(pos=FAR); D.lan.location=FAR; C.pose(pos=FAR)
    for o in [D.lan]+list(D.lan.children): o.hide_render=True
    for i,b in enumerate(B): b.pose((i*3,-90,-40))
    cardF.location=cardB.location=(0,-80,-40); G.set(0,0,0); front(True); hands(skinm); lights(); mood('night')
def hands(m):
    for h in H.hand:
        for o in h.e.children: o.data.materials[0]=m
SC=dict(feet=((-.14,.02,0,0),(.14,-.05,0,0)),hr=(-.36,-.36,1.02),hl=(.45,-.27,.98),lathi='grip',handL=(0,pi/2+.13,0),curl=(1,1))
NL=dict(feet=SC['feet'],hr=(-.36,-.42,1.12),hl=(.17,-.36,1.04),lathi=None)

def front(show):
    for y,o in G.bulbs+G.wires:
        if y<.5: o.hide_render=not show
def cctv(src,dst,stamp):
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    im=Image.open(src).convert('L'); a=np.asarray(im).astype(np.float32)/255; h,w=a.shape; a=np.clip(a*1.9+.05,0,1)**.85; r=np.random.default_rng(2); a+=r.normal(0,.045,a.shape); a[::3]*=.80
    y,x=np.mgrid[0:h,0:w]; a*=1-.7*np.clip(((x/w-.5)**2+(y/h-.5)**2)**.5-.38,0,1)*2
    a[int(h*.71):int(h*.725)]=np.roll(a[int(h*.71):int(h*.725)],int(w*.06),1)
    o=Image.fromarray((np.clip(np.stack([a*.80,a,a*.86],-1),0,1)*255).astype('uint8')); d=ImageDraw.Draw(o); k=w/540
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',int(24*k)); d.text((26*k,60*k),'CAM 02',font=f,fill=(235,255,240)); d.text((26*k,92*k),stamp,font=f,fill=(235,255,240)); d.ellipse((w-120*k,66*k,w-102*k,84*k),fill=(255,50,40)); d.text((w-92*k,60*k),'REC',font=f,fill=(255,235,230)); o.save(dst,quality=94)
def leaf_notice():
    bpy.context.view_layer.update(); return G.notice.matrix_world.translation.copy()
def lamp(p,f):
    bpy.context.view_layer.update(); H.lan.location=p; H.lan.rotation_euler=(0,0,.4); H.lamp.data.energy=26*f
    for o in [H.lan]+list(H.lan.children): o.hide_render=False
