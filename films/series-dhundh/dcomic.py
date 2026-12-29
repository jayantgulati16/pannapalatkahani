"""धुंध का घर, Part 1 comic: 16 frames. sh run.sh dcomic.py <id> <scale> <spp> -> out/p<id>_t.png"""
from toon import *; import time
from bpy_extras.object_utils import world_to_camera_view as wc
R=math.radians; t0=time.time(); w=sys.argv[1]; q=float(sys.argv[2]); spp=int(sys.argv[3]); s=None
AF=dict(eyebrows_LR_inner_up=1.3,eyebrows_LR_up=.5,eye_left_opened_up=1.5,eye_right_opened_up=1.5,mouth_open=.30,mouth_retraction=.5,mouth_depression=.5,nose_left_dilatation=.6,nose_right_dilatation=.6)
ROAD=lambda y:(.55*math.sin(y*.10),1.75)
def put(h,e): h.root.parent=e; bpy.context.view_layer.update()
def seat(k,e,p): b=k.B['head'].head*k.root.scale[0]; k.root.location=V(p)-b; put(k,e)
def spill(e,f=1,col=((.20,1,.75),(.10,1,.75))):
    for p,t,c,en,s_ in(((-.36,-.62,1.12),(-.36,.05,1.42),col[0],1.1,.10),((.0,-.42,.94),(-.2,.1,1.3),col[1],.5,.08)): o=area(p,t,c,en*f,s_); o.parent=e
def heads(e,power=1700,L=11,w_=.49,y=-2.05,z=.80,tg=.45,sc=1):
    for sx in(-1,1): a=e.matrix_world@V((sx*w_,y,z)); b=e.matrix_world@V((sx*w_*1.3,y-10,tg)); spot(a,b,(1,.86,.60),power,46,.05,.7); beam(a,b,L,9,(1,.80,.50),1.5*sc,.09)
WIPE=lambda u,v: (min(math.hypot((u-.10)*1.44,(v+.05)*.72),math.hypot((u-.52)*1.44,(v+.05)*.72))<.60 and v<.80 and u<.93 and u>.07)
def V9_(**k): return V9(q,spp,**{**dict(amb=(.06,.10,.22),amb_e=.95),**k})
def P_(p): a=wc(s,s.camera,V(p)); return a.x,1-a.y
def road(n=62,seed=6,**k): return woods(road=ROAD,n=n,clear=.75,seed=seed,**{**dict(y=(2,44),ferns=80),**k})
def drops(wet,e,n=1300,clear=WIPE): d=wetglass(wet,n,clear=clear); d.parent=e; return d
def flip(e,p=(0,0,0)): e.rotation_euler=(0,0,math.pi); e.location=p; bpy.context.view_layer.update(); return lambda *a:e.matrix_world@V(a)
def hero(e,face=AF,k=1.14,wheel=True,**P): h=rohan(cam=False); bend(h,{**driver(h,wheel=wheel,**P),**P}); h.face(**face); big_eyes(h,k); put(h,e); return h
def rock(p,r,m,seed): 
    import mathutils; b=bpy.data.meshes.new('rock'); import bmesh; B=bmesh.new(); bmesh.ops.create_icosphere(B,subdivisions=4,radius=1)
    for v in B.verts: n=mathutils.noise.noise(v.co*1.1+V((seed*3.1,0,0)))*.45+mathutils.noise.noise(v.co*2.7+V((0,seed*2.3,0)))*.18; v.co=v.co*(1+n); v.co.z*=.78
    B.to_mesh(b); B.free(); o=link(bpy.data.objects.new('rock',b)); b.materials.append(m); o.location=p; o.scale=(r,r*.9,r); o.rotation_euler=(seed,seed*.7,seed*1.3); return o
def dark(e): b=box((0,1.62,1.35),(7,.02,4),mat('bkd',(.004,.006,.010),1),e,0); b.visible_shadow=False; return b
def nogloss():
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.visible_glossy=False
def barricade(p,yaw=0):
    e=empty(None,p,(0,0,yaw)); y=mat('bry',(.75,.45,.02),.4); k=mat('brk',(.015,.015,.016),.5); wh=mat('brw',(.75,.73,.68),.4)
    for sx in(-1,1): box((sx*.62,0,.55),(.06,.06,1.10),k,e,.008); box((sx*.62,0,.04),(.08,.62,.06),k,e,.01)
    for z,h_ in((.95,.24),(.52,.20)):
        for i in range(8): box((-.70+.20*i,-.035,z),(.20,.04,h_),(y,k)[i%2] if z<.8 else y,e,.002)
    text('POLICE',.17,k,e,(0,-.062,.89),font=FB); lathe([(0,.045),(.07,.04),(.09,.0)],mat('bll',(1,.10,.02),.3,emit=16),e,(.45,0,1.10)); return e
if w=='01':   # his own eyes in the mirror
    s=V9_(); cam=(-.02,-.02,1.50); hd=(-.36,.06,1.45); e,wet=cabin(aim=(cam,(hd[0],hd[1]-.08,hd[2]+.03))); dark(e); drops(wet,e,900,lambda u,v:v<.35); h=hero(e,**{'head':(0,0,24),'neck01':(0,0,10),'reach.L':((.340,-.555,1.715),(.6,.3,-.8),(-.10,-.42,.90),(.05,-1,-.3),(16,10))})
    spill(e,1.2); area((-.10,-.36,1.62),(-.34,-.04,1.50),(1,.78,.55),3.4,.08); area((-.62,-.25,1.35),(-.36,0,1.5),(.40,.66,1),2.0,.12); area((.15,-.15,1.40),(-.05,-.5,1.52),(.6,.75,1),1.2,.12); area((-.9,-1.6,1.6),(0,-.5,1.5),(.40,.62,1),14,.5); nogloss()
    camera(cam,(-.02,-.50,1.548),62,None,None,.05); K=dict(fog=(.04,.07,.13),dens=.03,start=3,rain=.7,far=1.2,vig=.75)
if w=='02':   # alone on the hill road
    s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(74,near=[(-3.0,4.2,.30),(3.2,6.4,.28),(-3.4,9.5,.26)]); e=car((.25,5.6,z(.25,5.6)),0,True); bpy.context.view_layer.update(); heads(e,900,9,sc=1.0); area((-3,9,5.5),(0,5,1),(.42,.70,1),700,1.5); area((3.5,2,4.5),(0,5,1),(.35,.60,1),160,1.5)
    camera((-.72,-1.4,.52),(.10,5.2,1.35),30,None,None,-.06); bpy.context.view_layer.update(); K=dict(fog=(.055,.10,.18),dens=.075,start=3.5,low=.10,rain=1.35,seed=4,glows=[(*P_(e.matrix_world@V((sx*.49,-2.05,.80))),.17,(1,.84,.58),1.7) for sx in(-1,1)])
if w=='03':   # the camera wears the seat belt
    s=V9_(); e,wet=cabin(); dark(e); h=hero(e,face=dict(mouth_corner_puller=.85,eyebrows_LR_up=.3),**{'head':(12,0,38),'neck01':(4,0,14)}); k=dslr(e,(.30,-.02,.900),(R(2),0,R(10))); k.scale=(1.9,)*3; b=mat('belt',(.055,.055,.06),.6,bump=(400,.6,.0008))
    tube([(.62,.40,1.42),(.52,.22,1.18),(.385,-.02,.985),(.28,-.10,.930),(.16,.10,.79)],.020,b,e,rad=[1,1,1,1,1]); box((.14,.13,.78),(.05,.04,.06),mat('bkl',(.45,.02,.02),.4),e,.008)
    spill(e,3.0); area((.05,-.55,1.45),(.34,0,.90),(1,.76,.48),4.5,.12); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),40,.4); area((.5,-1.9,1.5),(-.3,.1,1.40),(1,.74,.46),20,.4); area((1.3,.3,1.6),(.36,.1,1.1),(.42,.64,1),18,.3)
    camera((.12,-.98,1.44),(.015,.10,1.205),22,None,None,-.04); K=dict(fog=(.03,.055,.10),dens=.03,start=3,rain=.5,far=2.5,vig=.6,glows=[])
if w=='04':   # road closed
    s=V9_(amb=(.07,.12,.24)); z=road(60,near=[(-3.2,6.2,.30),(3.3,8.4,.28)]); e,wet=cabin(aim=((-.20,.10,1.45),(0,1.2,1.25))); dark(e); drops(wet,e,1300); C=flip(e); rm=ph('rock_05',1,sc=.8,wet=.7,tint=(.85,.80,.74)); rr=np.random.default_rng(3)
    for i in range(26): x=rr.uniform(-2.6,2.9); y=rr.uniform(6.9,9.4); r=rr.uniform(.45,1.2); rock((x,y,z(x,y)+r*.35+max(0,(y-7.4))*.45),r,rm,i+1)
    for i in range(30): x=rr.uniform(-2.2,2.4); y=rr.uniform(5.4,7.0); r=rr.uniform(.05,.18); rock((x,y,z(x,y)+r*.4),r,rm,i+40)
    barricade((-.60,5.6,z(-.60,5.6)),R(8)); barricade((1.05,5.9,z(1.05,5.9)),R(-10)); heads(e,520,7); area((-3,10,5),(0,8,1),(.40,.68,1),500,1.2); spill(e,1); area(C(-1.6,.1,1.6),C(-.2,-.5,1.2),(.40,.62,1),8,.4)
    camera(C(-.20,.10,1.45),C(-.13,-3,1.33),29,None,None,.07); bpy.context.view_layer.update(); K=dict(fog=(.055,.10,.17),dens=.065,start=4.0,low=.06,rain=1.3,far=2.0,seed=3,glows=[(*P_((x_,5.8,z(x_,5.8)+1.2)),.10,(1,.14,.03),1.5) for x_ in(-.18,1.5)])
def guardwin(e,face={},palm=False,torch=True,**P):   # the forest guard at the driver's window
    p={**STAND,'reach.R':((-.20,-.40,1.17),(-.8,.3,-.6),(.05,-1,.15),(.9,.1,-.3),(66,30)),**P}
    if palm: p['reach.L']=((.10,-.30,1.40),(.7,.4,-.6),(-.05,-.15,1),(0,-1,.05),(4,4))
    h=dev(p,guard=True); h.face(**{**dict(eyebrows_LR_inner_up=.5,eye_left_opened_up=.8,eye_right_opened_up=.8),**face}); big_eyes(h,1.10); return h
if w in('05','06','07'):
    s=V9_(); e,wet=cabin(); 
    if w=='05':   # torch behind the dark window
        h=hero(e,face={**AF,'mouth_open':.7,'eyebrows_LR_up':1.0},**{'head':(-4,0,-30),'neck01':(0,0,-10)}); drops(wet,e,1000,lambda u,v:v<.86); g=guardwin(e); g.root.rotation_euler=(0,0,R(66)); g.root.location=(-1.02,.13,-.20); bpy.context.view_layer.update(); tp=V((-.80,-.10,1.21)); lathe([(0,.026),(.03,.026)],mat('tlen',(1,.85,.5),.2,emit=60),None,tp,(0,R(90),0)); spot(tp+V((.02,0,0)),(-.36,-.05,1.42),(1,.80,.46),70,70,.02); area((-.86,-.16,1.16),(-1.0,.10,1.56),(1,.66,.32),5,.07)
        spill(e,1.5); area((.6,-1.8,1.5),(-.3,0,1.4),(.45,.68,1),20,.5); area((-1.9,.9,2.2),(-1.1,0,1.5),(.40,.68,1),60,.5); camera((.12,-1.22,1.46),(-.60,.02,1.37),36,None,None,.06); bpy.context.view_layer.update(); K=dict(fog=(.05,.09,.16),dens=.05,start=2,rain=.9,far=1.3,vig=.65,glows=[(*P_(tp),.20,(1,.74,.36),1.4)])
    else:
        ST=w=='07'; g=guardwin(e,face=dict(mouth_open=.22 if not ST else .30,eye_left_opened_up=.9,eye_right_opened_up=.9,eyebrows_LR_inner_up=.9),palm=ST,**{'head':(6,4 if not ST else -6,0),'neck01':(8,0,0)}); g.root.rotation_euler=(0,0,R(90)); g.root.location=(-1.13 if not ST else -1.08,-.12,-.20); bpy.context.view_layer.update(); H=g.root.matrix_world@g.B['head'].head
        area((-.80,-.16,1.12),(H.x,H.y,H.z+.06),(1,.72,.42),5,.08); area((-2.3,.9,2.4),(-1.1,-.1,1.5),(.42,.70,1),110,.6); area((-2.3,-1.4,2.2),(-1.1,-.1,1.5),(.42,.70,1),70,.6); area((-.3,-.3,1.7),(-1.1,-.12,1.5),(.6,.78,1),6 if not ST else 7,.3)
        if ST:   # wet glass with his palm on it
            gl=glassm(.08); o=meshob('sg',[(-.735,-.56,1.12),(-.735,.24,1.12),(-.690,.24,1.66),(-.690,-.56,1.66)],[(0,1,2,3)],gl,None,smooth=False); o.visible_shadow=False; d=wetglass(lambda u,v:((-.735+.045*v,-.56+.80*u,1.12+.54*v),(1,0,.08)),700,5)
        camera((-.10,-.06,1.40),(-1.10,-.12,H.z+.00),44 if not ST else 38,None,None,.03); K=dict(fog=(.05,.09,.16),dens=.10,start=1.4,rain=1.0,far=.75,vig=.6,glows=[])
if w=='08':   # the road was never closed
    s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(74,near=[(-3.2,8.2,.30),(3.4,6.4,.28)]); e=car((.35,15,z(.35,15)),math.pi,True); C=lambda *p:e.matrix_world@V(p); bpy.context.view_layer.update(); heads(e,1800,9); [point(C(sx*.68,1.96,.80),(1,.05,.02),40,.08) for sx in(-1,1)]
    g=dev({**STAND,'reach.R':((-.22,-.10,.86),(-.8,.3,-.6),(.0,-.3,-1),(.9,.1,-.3),(66,30)),'head':(10,0,-6),'neck01':(6,0,0)},guard=True); g.root.rotation_euler=(0,0,R(24)); g.root.location=(-.72,2.9,z(-.72,2.9)); bpy.context.view_layer.update(); br=mat('brass',(.75,.50,.12),.22,metal=1,emit=1.1); 
    k=empty(g.root,(.0,-.245,1.27)); key(k,br,1.9); area((-3,7,4.5),(-.7,3,1.4),(.42,.72,1),420,1.0); area((2.6,.4,2.4),(-.7,3,1.3),(.42,.66,1),60,.6); area((-.2,1.5,.9),(-.72,2.9,1.45),(1,.72,.42),12,.2)
    camera((.55,-.6,.62),(-.05,5,1.42),30,None,None,-.03); bpy.context.view_layer.update(); K=dict(fog=(.055,.10,.17),dens=.055,start=4,low=.10,rain=1.1,seed=7,glows=[(*P_(C(sx*.68,1.98,.80)),.06,(1,.08,.03),2.0) for sx in(-1,1)]+[(*P_((.3,20,1.2)),.26,(1,.78,.48),.5)])
if w=='09':   # milestone 44
    s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(74,near=[(-3.0,5.2,.32),(3.4,9.4,.28)]); stone44((-.52,1.35),z(-.52,1.35)+.10,yaw=R(6)); e=car((.75,8.6,z(.75,8.6)),R(3),True); bpy.context.view_layer.update(); heads(e,900,9); area((-2.2,-.6,1.6),(-.85,1.1,.5),(1,.80,.55),34,.5); area((2.5,3,3.5),(-.6,1.2,.5),(.42,.70,1),180,1.0); area((-3,12,5),(.7,8,1),(.42,.70,1),500,1.4)
    camera((-.05,-1.25,.50),(-.05,4,1.02),30,4,(-.52,1.35,.5),.04); bpy.context.view_layer.update(); K=dict(fog=(.065,.12,.19),dens=.10,start=3.0,low=.16,rain=1.0,seed=9,glows=[(*P_(e.matrix_world@V((sx*.49,-2.05,.80))),.13,(1,.84,.58),1.7) for sx in(-1,1)])
if w=='10':   # radio: the date is 1998
    s=V9_(); e,wet=cabin(); dark(e); drops(wet,e,900)
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body=='98.4 FM': o.data.body='14.10.1998'; o.data.size=.0185
        if o.name.startswith('Cube') and False: pass
    h=hero(e,**{'reach.L':((.105,-.435,1.235),(.5,.3,-.8),(.42,-.9,.12),(0,0,-1),(40,20)),'head':(20,0,26)}); h.B['head'].scale=(.01,)*3
    ph_=empty(e,(.120,-.425,.835),(R(20),0,R(-10))); box((0,0,0),(.074,.010,.150),mat('phb',(.01,.01,.012),.3),ph_,.006); box((0,.0056,0),(.066,.002,.136),mat('phs',(.02,.07,.12),.2,emit=1.2),ph_,.003); text('No Service',.0125,mat('pht',(.8,.9,1),.4,emit=4),ph_,(0,.0072,.030),(math.pi/2,0,math.pi),font=FB,ext=.0002)
    spill(e,2.6); area((.02,-.26,1.02),(0,-.44,.93),(.15,1,.75),.5,.06); area((.9,-.1,1.7),(0,-.4,1.0),(.40,.62,1),8,.4); area((-.5,.1,1.5),(0,-.45,.95),(1,.72,.45),2.2,.15); camera((.075,-.02,1.10),(.005,-.46,.925),34,None,None,.07); K=dict(fog=(.04,.07,.13),dens=.03,start=3,rain=.5,far=1.4,vig=.7,glows=[])
if w in('11','12'):   # wiper: far, then right in front
    s=V9_(amb=(.07,.12,.24)); z=road(74,near=[(-3.0,5.2,.32),(3.2,7.4,.28),(-3.3,10.5,.26)],ferns=100); e,wet=cabin(aim=((-.10,.10,1.45),(0,1.2,1.25))); dark(e); drops(wet,e,1500); C=flip(e); near=w=='12'; y=8.4 if not near else 2.80; m=meera({**STAND,'head':(10,-10,0) if not near else (4,-20,0),'neck01':(6,0,0),**({'reach.R':((-.20,-.42,1.30),(-.6,.3,-.8),(.1,-.75,.55),(.0,-1,.1),(12,10)),'reach.L':((.20,-.42,1.26),(.6,.3,-.8),(-.1,-.75,.55),(.0,-1,.1),(12,10))} if near else {})}); m.face(eyebrows_LR_inner_up=1.1,eye_left_opened_up=1.2 if near else .7,eye_right_opened_up=1.2 if near else .7,mouth_open=.75 if near else .2); big_eyes(m,1.10); x=.10 if near else .20; m.root.location=(x,y,z(x,y)); bpy.context.view_layer.update()
    heads(e,700 if near else 900,12); area((2.6,y+4,3.4),(0,y,1.2),(.40,.70,1),300,.8); area((-2.4,y+4,3.0),(0,y,1.2),(.40,.70,1),240,.8); spill(e,1.2); area(C(-1.6,.1,1.6),C(-.2,-.6,1.2),(.40,.62,1),8,.4)
    if near: area((.3,2.2,1.05),(x,y,1.5),(1,.84,.62),18,.25)
    camera(C(-.10,.10,1.45),C(-.09,-3,1.22) if not near else C(-.09,-3,1.33),26 if not near else 30,None,None,.0 if not near else -.07); bpy.context.view_layer.update(); K=dict(fog=(.055,.10,.17),dens=.085,start=3.6,low=.05,seed=2 if near else 12,rain=1.2,far=2.2,vig=.5,glows=[(*P_((x,y+2,1.2)),.24,(1,.80,.52),1.0)])
if w=='13':   # Suraj, andar hai kya?
    s=V9_(); e,wet=cabin(); m=meera({**STAND,'reach.R':((-.16,-.27,1.42),(-.6,.4,-.7),(.05,-.15,1),(0,-1,.05),(4,6)),'reach.L':((.17,-.30,1.24),(.6,.3,-.8),(-.2,-.45,.8),(-.1,1,.1),(30,20)),'head':(6,8,8),'neck01':(4,0,0)}); m.face(eyebrows_LR_inner_up=1.2,mouth_open=.22,eye_left_opened_up=1.0,eye_right_opened_up=1.0,mouth_depression=.5); big_eyes(m,1.08); m.root.rotation_euler=(0,0,R(90)); m.root.location=(-1.06,-.12,-.14); bpy.context.view_layer.update(); H=m.root.matrix_world@m.B['head'].head; g=m.palmpt('L'); photo(None,(g.x+.06,g.y+.0,g.z+.075),(0,R(4),R(90)),'/home/claude/h3d/signs/torn.png',(.13,.165))
    gl=glassm(.07); o=meshob('sg',[(-.735,-.56,1.12),(-.735,.24,1.12),(-.690,.24,1.66),(-.690,-.56,1.66)],[(0,1,2,3)],gl,None,smooth=False); o.visible_shadow=False; wetglass(lambda u,v:((-.735+.045*v,-.56+.80*u,1.12+.54*v),(1,0,.08)),800,5)
    area((-.35,-.5,1.3),(-1.05,-.12,H.z),(.65,.90,1),7,.25); area((-.4,.1,1.05),(-1.0,-.12,1.35),(1,.74,.48),3.0,.12); area((-2.2,.9,2.4),(-1.1,-.1,1.5),(.42,.72,1),130,.6); area((-2.2,-1.3,2.2),(-1.1,-.1,1.5),(.42,.72,1),110,.6)
    camera((-.02,-.06,1.40),(-1.06,-.12,H.z-.03),35,None,None,-.04); K=dict(fog=(.07,.12,.18),dens=.26,start=1.25,low=.1,rain=.9,far=.8,vig=.65,glows=[])
if w=='14':   # only in the mirror: empty seat
    s=V9_(); cam=(-.16,-.04,1.485); e,wet=cabin(aim=(cam,(.06,1.18,1.20))); dark(e); drops(wet,e,1000,lambda u,v:v<.35); h=hero(e,**{'reach.L':((.455,-.555,1.710),(.6,.3,-.8),(-.10,-.42,.90),(.05,-1,-.3),(16,10)),'head':(30,0,40)}); h.B['head'].scale=(.01,)*3
    spill(e,1.4); area((.30,.62,1.60),(.0,1.2,1.1),(.42,.64,1),9,.15); area((-.15,.50,1.55),(.0,1.2,1.1),(1,.75,.5),2,.1); area((-.05,-.12,1.45),(0,-.5,1.52),(1,.78,.55),1.4,.10); area((.8,-1.6,1.6),(0,-.5,1.5),(.40,.62,1),12,.5); nogloss(); camera(cam,(.00,-.50,1.540),52,None,None,.04); K=dict(fog=(.04,.07,.13),dens=.03,start=3,rain=.7,far=1.2,vig=.75,glows=[])
if w=='15':   # relief; five fingers on the inside of the glass
    s=V9_(); e,wet=cabin(); drops(wet,e,1300); h=hero(e,face=dict(mouth_corner_puller=1.0,mouth_open=.55,eyebrows_LR_inner_up=1.0,eye_left_closure=.4,eye_right_closure=.4,mouth_retraction=.4),**{'head':(-6,0,4),'neck01':(-2,0,2)}); spill(e,3); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),46,.4); area((.9,-2.4,1.5),(-.3,.1,1.40),(1,.74,.46),34,.4); area((1.2,1.5,1.62),(.2,1.0,1.35),(.35,.60,1),16,.25)
    mm=mat('beam_hp',(.62,.74,.82),.9,emit=.05); [setattr(q_.inputs['Alpha'],'default_value',.30) for q_ in mm.node_tree.nodes if q_.type=='BSDF_PRINCIPLED']; nr=V((0,-.555,-.48)).normalized(); f=lambda u,v:V((-.70+1.40*u,-1.035+.48*v,1.10+.555*v))+V((0,.555,-.48)).normalized()*-.012; c=(.60,.36)
    def bl(cu,cv,a,b,rot=0,n=26): return [(cu+a*math.cos(t)*math.cos(rot)-b*math.sin(t)*math.sin(rot),cv+(a*math.cos(t)*math.sin(rot)+b*math.sin(t)*math.cos(rot))*1.9) for t in [2*math.pi*i/n for i in range(n)]]
    for cu,cv,a,b,ro in((c[0],c[1],.036,.032,0),(c[0]-.038,c[1]+.115,.0085,.034,.28),(c[0]-.013,c[1]+.150,.009,.040,.08),(c[0]+.014,c[1]+.148,.009,.039,-.08),(c[0]+.040,c[1]+.115,.008,.031,-.28),(c[0]-.056,c[1]+.02,.0095,.028,.95)): P=[f(*x) for x in bl(cu,cv,a,b,ro)]; o=meshob('hp',P,[tuple(range(len(P)))],mm,e,smooth=False); o.visible_shadow=False
    camera((.20,-1.60,1.44),(-.165,.0,1.285),39,5.6,(-.36,0,1.45),-.05); K=dict(fog=(.030,.055,.10),dens=.03,start=3,rain=.55,seed=8,vig=.6,glows=[])
if w=='16':   # the answer
    s=V9_(amb_e=.8); e,wet=cabin(); drops(wet,e,1300); h=hero(e,face={**AF,'mouth_open':.30,'eye_left_opened_up':1.9,'eye_right_opened_up':1.9},**{'head':(-2,0,2),'neck01':(0,0,0)}); k=saaya2({'spine03':(10,0,0),'spine02':(10,0,0),'spine01':(8,0,0),'neck01':(6,-16,0),'head':(-22,-20,10),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0)},arms=False); k.root.scale=(.95,)*3; seat(k,e,(.065,.42,1.44))
    spill(e,3.0); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),34,.4); area((.9,-2.4,1.5),(-.3,.1,1.40),(1,.74,.46),24,.4); area((.60,1.10,1.62),(-.1,.4,1.5),(.40,.62,1),8,.12); area((.10,.02,1.15),(.06,.40,1.50),(1,.74,.55),6.0,.08)
    camera((.13,-1.30,1.44),(-.125,.0,1.375),39,5.6,(-.36,0,1.45),-.05); bpy.context.view_layer.update(); K=dict(fog=(.030,.055,.10),dens=.03,start=3,rain=.55,seed=8,vig=.65,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.012,(1,.02,.01),.7) for sd in 'LR'])
shoot('p'+w,**K); print('P',w,round(time.time()-t0))
