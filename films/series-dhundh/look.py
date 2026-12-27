from toon import *; import time
w=sys.argv[1]; q=float(sys.argv[2]); spp=int(sys.argv[3]); t0=time.time(); R=math.radians
AF=dict(eyebrows_LR_inner_up=1.3,eyebrows_LR_up=.5,eye_left_opened_up=1.5,eye_right_opened_up=1.5,mouth_open=.30,mouth_retraction=.5,mouth_depression=.5,nose_left_dilatation=.6,nose_right_dilatation=.6)
def put(h,e): h.root.parent=e; bpy.context.view_layer.update()
def seat(k,e,p):   # put a head exactly where we want it
    b=k.B['head'].head*k.root.scale[0]; k.root.location=V(p)-b; put(k,e)
def spill(e,f=1): # dash light on his face
    for p,t,c,en,s_ in(((-.36,-.62,1.12),(-.36,.05,1.42),(.20,1,.75),1.1,.10),((.0,-.42,.94),(-.2,.1,1.3),(.10,1,.75),.5,.08)): o=area(p,t,c,en*f,s_); o.parent=e
def heads(e,power=1700,L=11,w_=.49,y=-2.05,z=.80,tg=.45,sc=1):
    for sx in(-1,1): a=e.matrix_world@V((sx*w_,y,z)); b=e.matrix_world@V((sx*w_*1.3,y-10,tg)); spot(a,b,(1,.86,.60),power,46,.05,.7); beam(a,b,L,9,(1,.80,.50),1.5*sc,.09)
if w in('under','rear'):
    s=V9(q,spp,amb=(.07,.12,.24),amb_e=.9); z=woods(road=lambda y:(.55*math.sin(y*.10),1.75),n=74,clear=.75,seed=6,y=(2,44),near=[(-3.0,5.2,.32),(3.2,7.4,.28),(-3.3,10.5,.26),(2.9,12.5,.24)],ferns=110)
if w=='under':
    e,wet=cabin(); h=rohan(cam=False); bend(h,driver(h,**{'head':(1,0,-2),'neck01':(3,0,0)})); big_eyes(h); put(h,e); wipe=lambda u,v: (min(math.hypot((u-.10)*1.44,(v+.05)*.72),math.hypot((u-.52)*1.44,(v+.05)*.72))<.60 and v<.80 and u<.93 and u>.07); d=wetglass(wet,1500,clear=wipe); d.parent=e; e.rotation_euler=(0,0,math.pi); e.location=(0,0,.0); bpy.context.view_layer.update(); C=lambda *p:e.matrix_world@V(p); spill(e); heads(e,650,12); area((.5,2.6,1.9),(.16,4.9,1.5),(1,.86,.66),26,.3)
    m=meera({**STAND,'reach.R':((-.12,-.42,1.12),(-.6,.3,-.8),(.05,-.6,.8),(.1,-1,.4),(18,14)),'head':(10,-8,0),'neck01':(6,0,0)}); m.face(eyebrows_LR_inner_up=1.1,eye_left_opened_up=.7,eye_right_opened_up=.7,mouth_open=.2); big_eyes(m,1.08); m.root.location=(.12,4.5,z(.12,4.5)); area((2.6,8.4,3.4),(0,5.6,1.2),(.40,.70,1),260,.8); area((-2.4,8.2,3.0),(0,5.6,1.2),(.40,.70,1),200,.8)
    area(C(.60,.75,1.62),C(-.2,0,1.2),(.35,.55,1),3.2,.35); area(C(-1.6,.1,1.6),C(-.36,.1,1.4),(.40,.62,1),16,.4); area(C(.2,1.5,1.55),C(0,-.7,1.1),(.35,.55,1),3.0,.5)
    camera(C(.13,.86,1.47),C(-.125,-1.0,1.175),24.5,9,C(0,-3,1.2)); bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wc; a=wc(s,s.camera,V((.16,6,1.25))); shoot(w,fog=(.055,.10,.17),dens=.085,start=3.6,low=.05,seed=2,glows=[(a.x,1-a.y,.22,(1,.80,.52),.9)],rain=1.2,far=2.4,vig=.45)
if w=='rear':
    e=car((0,0,0),math.pi,True); heads(e,2200,12); C=lambda *p:e.matrix_world@V(p); [point(C(sx*.68,1.96,.80),(1,.05,.02),26,.08) for sx in(-1,1)]
    m=meera({**STAND,'head':(8,-6,0)}); big_eyes(m,1.08); m.root.location=(-1.35,6.2,z(-1.35,6.2)); area((-3.5,3,5.5),(0,0,1),(.40,.68,1),520,1.5); area((3.5,-1.5,4.5),(0,0,1),(.35,.60,1),240,1.5); stone44((1.72,-.75),z(1.72,-.75)+.12,yaw=R(-24))
    camera((-1.55,-5.1,.66),(-.10,1.6,1.42),25,None,None,.060); u=[]; from bpy_extras.object_utils import world_to_camera_view as wc; bpy.context.view_layer.update(); G=[(wc(s,s.camera,C(sx*.68,1.98,.80)).x,1-wc(s,s.camera,C(sx*.68,1.98,.80)).y,.13,(1,.08,.03),1.5) for sx in(-1,1)]; a=wc(s,s.camera,V((0,6,1.0))); G.append((a.x,1-a.y,.30,(1,.78,.48),.75))
    shoot(w,fog=(.050,.095,.17),dens=.062,start=3.5,low=.10,glows=G,rain=1.0,seed=5)
if w=='front':   # something sits behind him
    s=V9(q,spp,amb=(.06,.10,.22),amb_e=1.0); e,wet=cabin(); h=rohan(cam=False); bend(h,driver(h,**{'head':(-2,0,6),'neck01':(0,0,4)})); h.face(**{**AF,'mouth_open':.42}); big_eyes(h,1.14); put(h,e); wipe=lambda u,v: (min(math.hypot((u-.10)*1.44,(v+.05)*.72),math.hypot((u-.52)*1.44,(v+.05)*.72))<.60 and v<.80 and u<.93 and u>.07); d=wetglass(wet,1300,clear=wipe); d.parent=e
    k=saaya({'spine03':(10,0,0),'spine02':(10,0,0),'spine01':(8,0,0),'neck01':(0,4,0),'head':(-10,16,0),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0),'reach.L':((.30,-.62,1.10),(.7,.3,.4),(-.1,-1,-.2),(0,0,-1),(20,8))}); teeth(16); k.root.scale=(.95,)*3; seat(k,e,(.050,.74,1.315))
    spill(e,3.5); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),46,.4); area((.9,-2.4,1.5),(-.3,.1,1.40),(1,.74,.46),34,.4); area((1.2,1.5,1.62),(.2,1.0,1.35),(.35,.60,1),20,.25); area((.62,1.20,1.62),(.05,.74,1.45),(.36,.62,1),16,.12); area((-.45,1.25,1.60),(.05,.74,1.45),(.36,.62,1),9,.12)
    for sd in 'LR': c=k.root.matrix_world@k.B['eye.'+sd].head; o=lathe([(-.004,.0),(0,.0085),(.004,.0)],mat('glint',(1,.80,.50),.2,emit=14),None,(c.x,c.y-.035,c.z),n=12)
    camera((.20,-1.60,1.44),(-.165,.0,1.285),39,5.6,(-.36,0,1.45),-.05); bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wc; G=[(lambda a:(a.x,1-a.y,.020,(1,.45,.10),3.2))(wc(s,s.camera,k.root.matrix_world@k.B['eye.'+sd].head)) for sd in 'LR']; shoot(w,fog=(.030,.055,.10),dens=.03,start=3,rain=.55,seed=8,vig=.6,glows=G)
if w=='mirror':   # he looks into the mirror
    s=V9(q,spp,amb=(.06,.10,.22),amb_e=.9); hd=(.10,.86,1.40); eye=(-.36,.05,1.47); z=woods(road=lambda y:(.55*math.sin(y*.10),1.75),n=50,clear=.75,seed=6,y=(2,34),ferns=50); e,wet=cabin(aim=(eye,(hd[0]-.005,hd[1]-.10,hd[2]-.055))); d=wetglass(wet,1300,clear=lambda u,v:v<.72); d.parent=e
    k=harikaka({**STAND,'head':(2,10,0),'neck01':(4,4,0),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0)}); k.face(mouth_corner_puller=1.35,mouth_retraction=1.0,mouth_parling=1.7,mouth_open=.22,mouth_elevation=.5,eyebrows_LR_up=.6,eye_left_opened_up=.7,eye_right_opened_up=.7); teeth(2.5); seat(k,e,(hd[0],hd[1],hd[2]-.08)); spill(e,1); L1=area((hd[0]-.16,hd[1]-.45,hd[2]-.30),(hd[0],hd[1],hd[2]+.03),(1,.50,.20),2.6,.10); L2=area((hd[0]+.5,hd[1]+.35,1.62),(hd[0],hd[1],1.45),(.40,.66,1),12,.12); L1.parent=L2.parent=e; o=area((-.6,.2,1.60),(0,-.5,1.56),(.45,.68,1),1.6,.15); o.parent=e; o=area((.5,-.1,1.2),(0,-.5,1.52),(.2,1,.8),.7,.1); o.parent=e
    e.rotation_euler=(0,0,math.pi); bpy.context.view_layer.update(); C=lambda *p:e.matrix_world@V(p); heads(e,1500,12); camera(C(*eye),C(.005,-.50,1.520),62,None,None,.05); shoot(w,fog=(.055,.10,.17),dens=.085,start=2.6,low=.05,seed=2,glows=[],rain=1.2,far=2.0,vig=.6)
print(w,round(time.time()-t0))
