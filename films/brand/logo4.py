"""Panna Palat Kahani, premium mark: an open book whose middle pages turn into a heart (love), an eclipsed planet in it (sci-fi) that looks back like an eye (horror).
sh run.sh logo4.py <mode full|mark|wide|tall> <w> <h> <spp> <out>"""
from vehicles import *; import time
MODE=sys.argv[1]; PW,PH,spp=map(int,sys.argv[2:5]); OUT=sys.argv[5]; R=math.radians
s=setup(PW,PH,spp,amb=(.004,.005,.009),amb_e=1); s.view_settings.look='AgX - High Contrast'; s.cycles.max_bounces=8; TR=True; s.render.film_transparent=TR
def foil(n,c1,c2,met=.75,ro=.26,em=.05):   # satin foil: colour runs from the spine (uv x=0) to the page's edge
    m,N,L,p=newmat(n); u=N.new('ShaderNodeUVMap'); u.uv_map='uv'; x=N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs[0],x.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); L.new(x.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); L.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=em; p.inputs['Metallic'].default_value=met; p.inputs['Roughness'].default_value=ro; p.inputs['Coat Weight'].default_value=.6; p.inputs['Coat Roughness'].default_value=.08; return m
gold=mat('gld',(1,.66,.26),.16,metal=1); gold2=mat('gld2',(1,.62,.24),.2,metal=1,emit=.35); blk=mat('blk',(.006,.006,.008),.18,coat=1)
D=.86; ROOT=empty(None,(0,0,0))
def sheet_(c,m,edge=.0055,th=.006,d=D):   # a page: curve (x,z) pulled along y, with gilded edges
    c=np.asarray(c,float); k=len(c); ny=8; t=np.linspace(0,1,ny); P=[(c[i,0],-d/2+d*t[j],c[i,1]) for i in range(k) for j in range(ny)]; o=meshob('pg',P,[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(k-1) for j in range(ny-1)],m,ROOT); u=o.data.uv_layers.new(name='uv'); uv=np.array([(i/(k-1),t[j]) for i in range(k) for j in range(ny)],np.float32); u.data.foreach_set('uv',uv[[l.vertex_index for l in o.data.loops]].ravel()); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=0
    tube([(x,-d/2,z) for x,z in c],edge,gold,ROOT,poly=True); tube([(c[-1,0],-d/2+d*v,c[-1,1]) for v in t],edge,gold,ROOT,poly=True); return o
def fan(th,cv,L,n=44,x0=.012,z0=.02,sx=1):
    x,z=x0,z0; o=[(sx*x,z)]
    for i in range(1,n): a=R(th)+R(cv)*(i/(n-1))**1.25; x+=math.cos(a)*L/(n-1); z+=math.sin(a)*L/(n-1); o.append((sx*x,z))
    return o
hs=.0415; hz=.03+17*hs
def heart(sx,k=1.0,t1=.16): return [(sx*(16*math.sin(t)**3)*hs*k+sx*.004,hz+(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*hs*k-(1-k)*17*hs*0) for t in np.linspace(math.pi,t1,70)]
red=[foil(f'red{i}',c1,c2) for i,(c1,c2) in enumerate((((.10,.002,.012),(.62,.010,.030)),((.09,.002,.010),(.46,.006,.020)),((.07,.001,.008),(.32,.004,.014)),((.05,.001,.006),(.20,.003,.010))))]
blu=[foil(f'blu{i}',c1,c2) for i,(c1,c2) in enumerate((((.002,.03,.12),(.008,.30,.85)),((.002,.024,.10),(.006,.20,.66)),((.001,.018,.08),(.004,.13,.48)),((.001,.012,.05),(.003,.08,.32))))]
hl=foil('hl',(.55,.008,.05),(1,.14,.24),.6,.20,.16); hr=foil('hr',(.26,.02,.50),(1,.16,.52),.6,.20,.16)
sheet_(heart(-1),hl,.0075); sheet_(heart(1),hr,.0075)
for i,(th,cv,L) in enumerate(((50,-40,1.30),(40,-36,1.34),(30.5,-31,1.37),(21.5,-25,1.385),(13,-19,1.39),(5.5,-11,1.38))): c=lambda a,b:tuple(x+(y-x)*i/5 for x,y in zip(a,b)); sheet_(fan(th,cv,L,sx=-1),foil(f'red{i}',(.12,.002,.012),c((.80,.012,.030),(.16,.002,.008)),.7,.24,.07)); sheet_(fan(th,cv,L),foil(f'blu{i}',(.004,.03,.16),c((.010,.36,1.0),(.002,.05,.26)),.7,.24,.07))
for sx in(-1,1): o=box((sx*.71,0,-.030),(1.40,D+.05,.026),blk,ROOT,.010); tube([(sx*.03,-D/2-.026,-.030),(sx*1.408,-D/2-.026,-.030),(sx*1.408,D/2+.02,-.030)],.007,gold,ROOT,poly=True)
lathe([(-D/2-.03,.034),(D/2+.03,.034)],gold,ROOT,(0,0,-.022),(math.pi/2,0,0))
# the eclipse
ez=hz+.012; ey=-.10; b=lathe([(-.150*math.cos(a),max(1e-6,.150*math.sin(a))) for a in np.linspace(0,math.pi,60)],mat('ecl',(.004,.004,.006),.24,coat=1),ROOT,(0,ey,ez),n=96)
def ringd(r0,r1,m,y,n=120): V_=[(r*math.cos(2*math.pi*i/n),y,ez+r*math.sin(2*math.pi*i/n)) for r in(r0,r1) for i in range(n)]; return meshob('rg',V_,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,ROOT,smooth=False)
def corona():
    m,N,L,p=newmat('cor'); N.remove(p); g=N.new('ShaderNodeNewGeometry'); d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=(0,0,0); tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],d.inputs[0]); d.inputs[1].default_value=(0,ey+.03,ez); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; r.color_ramp.interpolation='EASE'; e[0].position=.150; e[0].color=(1,.80,.55,1); e[1].position=.300; e[1].color=(0,0,0,1); q=r.color_ramp.elements.new(.158); q.color=(.80,.34,.13,1); q=r.color_ramp.elements.new(.180); q.color=(.16,.030,.020,1); q=r.color_ramp.elements.new(.225); q.color=(.028,.003,.006,1); L.new(d.outputs['Value'],r.inputs[0]); em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=4.5; L.new(r.outputs[0],em.inputs[0]); t=N.new('ShaderNodeBsdfTransparent'); a=N.new('ShaderNodeAddShader'); L.new(em.outputs[0],a.inputs[0]); L.new(t.outputs[0],a.inputs[1]); L.new(a.outputs[0],[x for x in N if x.type=='OUTPUT_MATERIAL'][0].inputs[0]); return m
orb=empty(ROOT,(0,ey,ez),(R(-24),R(-24),0)); n=160; tube([(.385*math.cos(2*math.pi*i/n),.385*math.sin(2*math.pi*i/n),0) for i in range(n)],.0062,gold2,orb,cyc=True,poly=True); a=R(-28); lathe([(-.026*math.cos(q),max(1e-6,.026*math.sin(q))) for q in np.linspace(0,math.pi,30)],mat('pln',(.10,.62,1),.2,emit=2.2),orb,(.385*math.cos(a),.385*math.sin(a),0),n=40)
o=point((0,ey-.02,ez+.19),(1,.62,.34),5,.03); o.parent=ROOT; o=point((0,ey-.02,ez-.20),(1,.50,.40),4,.03); o.parent=ROOT
# letters: our own drawing, cut in metal
def L_(ch):
    S=21; arc=lambda cx,cy,r,a,b_,n=26:[(cx+r*math.cos(q),cy+r*math.sin(q)) for q in np.linspace(a,b_,n)]; h=math.pi/2
    return dict(P=([[(0,0),(42,0)]+arc(42,31.5,31.5,-h,h)+[(S,63),(S,89),(0,100)],[(S,20),(S,43)]+arc(41,31.5,11.5,h,-h,18)],73.5),A=([[(0,100),(35,0),(57,0),(92,100),(69.5,100),(46,27),(22.5,100)]],92),N=([[(0,0),(22,0),(59,62),(59,0),(80,0),(80,100),(59,100),(21,37),(21,100),(0,100)]],80),L=([[(0,0),(S,0),(S,80),(62,80),(56,100),(0,100)]],60),T=([[(0,0),(76,0),(76,20),(48.5,20),(48.5,100),(27.5,100),(27.5,20),(0,20)]],76))[ch]
KN={'PA':-4,'AL':8,'LA':8,'AT':-4,'AN':11,'NA':11,'NN':16}
def word3(w,H,m,x=0): 
    out=[]; k=H/100
    for i,c in enumerate(w): pl,ad_=L_(c); out+=[[((px+x)*k,(100-py)*k) for px,py in p] for p in pl]; x+=ad_+KN.get(w[i:i+2],14)*(i<len(w)-1)
    return out,x
def cast_(splines,m,H,par,ex=.045,bv=.0065):
    c=bpy.data.curves.new('w','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ex; c.bevel_depth=bv; c.bevel_resolution=4
    for p in splines: sp=c.splines.new('POLY'); sp.points.add(len(p)-1); [setattr(sp.points[i],'co',(a,b_,0,1)) for i,(a,b_) in enumerate(p)]; sp.use_cyclic_u=True
    c.materials.append(m); o=link(bpy.data.objects.new('w',c),par); o.rotation_euler=(math.pi/2,0,0); return o
def steel_():
    m,N,L,p=newmat('stl'); t=N.new('ShaderNodeTexCoord'); x=N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Generated'],x.inputs[0]); q=N.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].color=(.42,.33,.25,1); e[1].color=(1,.97,.92,1); w=e.new(.46); w.color=(.70,.58,.46,1); w=e.new(.52); w.color=(.98,.92,.84,1); L.new(x.outputs[1],q.inputs[0]); L.new(q.outputs[0],p.inputs['Base Color']); p.inputs['Metallic'].default_value=.55; p.inputs['Roughness'].default_value=.24; p.inputs['Coat Weight'].default_value=.5; p.inputs['Coat Roughness'].default_value=.05; return m
steel=steel_()
def name(H,par,two=False):
    if two:
        a,xa=word3('PANNA',H,steel); b_,xb=word3('PALAT',H,steel); o=cast_(a,steel,H,par); o.location=(-xa*H/200,0,H*1.24); o=cast_(b_,steel,H,par); o.location=(-xb*H/200,0,0); return max(xa,xb)*H/100
    a,xa=word3('PANNA',H,steel); b_,xb=word3('PALAT',H,steel,xa+40); o=cast_(a+b_,steel,H,par); o.location=(-xb*H/200,0,0); return xb*H/100
def small(w,H,par,z,tr=1.9): t=text(w,H,gold,par,(0,0,z),font='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf' if os.path.exists('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf') else FB,ext=.010); t.data.space_character=tr; return t
def floor(z=0): m=mat('flr',(.004,.004,.006),.16,coat=0); p=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; p.inputs['Specular IOR Level'].default_value=.8; box((0,4,z-.02),(40,30,.04),m,None,0)
if MODE=='full': ROOT.location=(0,.2,1.06); nm=empty(None,(0,-.55,.40)); wd=name(.345,nm); small('KAHANI',.135,nm,-.265); camera((0,-7.6,2.05),(0,0,1.07),76)
if MODE=='mark': ROOT.location=(0,.2,0); camera((0,-7.0,1.75),(0,.05,.655),84)
if MODE=='wide': ROOT.location=(-1.42,.2,.36); nm=empty(None,(1.42,-.2,.74)); name(.46,nm,True); small('KAHANI',.20,nm,-.42); camera((0,-9.6,1.70),(0,0,.86),70)
if MODE=='tall': ROOT.location=(0,.2,1.62); nm=empty(None,(0,-.75,.52)); name(.50,nm,True); small('KAHANI',.20,nm,-.40); camera((0,-11.0,1.70),(0,0,1.30),62)
cx,cz=ROOT.location.x,ROOT.location.z
area((cx-3.2,-2.2,cz+1.8),(cx-.5,0,cz+.4),(1,.16,.14),150,1.6); area((cx+3.2,-2.2,cz+1.8),(cx+.5,0,cz+.4),(.16,.50,1),190,1.6); area((cx,-1.0,cz+3.6),(cx,0,cz+.5),(1,.90,.80),75,2.2); area((cx,2.6,cz+1.6),(cx,0,cz+.6),(1,.55,.40),90,1.2); area((cx,-5.0,cz+.9),(cx,0,cz+.5),(1,.92,.86),34,2.0)
if MODE!='mark':
    n_=nm.location; area((n_.x,-4.6,n_.z+2.3),(n_.x,n_.y,n_.z+.2),(1,.95,.90),120,2.4); area((n_.x-3.4,-2.4,n_.z+.5),(n_.x-.8,n_.y,n_.z+.2),(1,.12,.12),70,.8); area((n_.x+3.4,-2.4,n_.z+.5),(n_.x+.8,n_.y,n_.z+.2),(.14,.48,1),80,.8)
s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if TR else 'RGB'; s.render.filepath=OUT; t=time.time(); upd_=bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wc; c0=ROOT.matrix_world@V((0,ey,ez)); c1=ROOT.matrix_world@V((.15,ey,ez)); print('ORB',[round(v,4) for v in (wc(s,s.camera,c0).x,1-wc(s,s.camera,c0).y,wc(s,s.camera,c1).x-wc(s,s.camera,c0).x)]); bpy.ops.render.render(write_still=True); print('OK',round(time.time()-t))
