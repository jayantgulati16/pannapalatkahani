"""stage.py: everything a shot needs (set helpers, actors that act, camera, 1080p render loop).
Do not import it: exec it inside the film file, so that both share one set of globals (s = scene, CAMO = camera):
    from hq import *; from edit import E as ED,FPS,V as VL
    VO=ROOT+'vo/'; OUTDIR=ROOT+'f'; exec(open(ROOT+'stage.py').read())"""
import wave,json,math,os,time
from mathutils import noise as mnoise
from bpy_extras.object_utils import world_to_camera_view as wc
FST=[None]; R=math.radians; DUR=dict(ED); s=None; CAMO=None; q=1.; spp=8
# --- car, road, drops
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
def guardwin(e,face={},palm=False,torch=True,**P):   # the forest guard at the driver's window
    p={**STAND,'reach.R':((-.20,-.40,1.17),(-.8,.3,-.6),(.05,-1,.15),(.9,.1,-.3),(66,30)),**P}
    if palm: p['reach.L']=((.10,-.30,1.40),(.7,.4,-.6),(-.05,-.15,1),(0,-1,.05),(4,4))
    h=dev(p,guard=True); h.face(**{**dict(eyebrows_LR_inner_up=.5,eye_left_opened_up=.8,eye_right_opened_up=.8),**face}); big_eyes(h,1.10); return h
# --- movement, voice envelope, camera
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lp(a,b,k): return a+(b-a)*k
def lv(a,b,k): return V(a).lerp(V(b),k)
def jit(u,sd=0,f=1): return mnoise.noise(V((u*f,sd*7.7,1.3)))
def blk(t,*ts): return max([0]+[max(0,1-abs(t-x)/.13) for x in ts])
ENV_={}
def talk(i,u):   # loudness of a voice at shot time u, 0..1
    if not os.path.exists(VO+i+'.wav'): return 0
    if i not in ENV_:
        w_=wave.open(VO+i+'.wav'); a=np.frombuffer(w_.readframes(w_.getnframes()),'<i2').astype(float)/32768; k=w_.getframerate()//100; r=np.array([np.sqrt((a[x*k:x*k+k]**2).mean()) for x in range(len(a)//k)]); ENV_[i]=np.convolve(np.minimum(1,r/(np.percentile(r,92)+1e-6)),np.ones(7)/7,'same')
    t0=[t for n,_,t in VL if n==i][0]; x=int((u-t0)*100)+3; e=ENV_[i]; return float(e[x]) if 0<=x<len(e) else 0
def cam(lens,f=None):
    global CAMO; FST[0]=f; CAMO=camera((0,0,0),(0,1,0),lens,f,(0,1,0) if f else None); return CAMO
def aim(p,t,roll=0,focus=None,lens=None):
    p,t=V(p),V(t); z=(p-t).to_track_quat('Z','Y'); CAMO.location=p; CAMO.rotation_euler=(z@Quaternion((0,0,1),roll)).to_euler()
    if focus is not None: CAMO.data.dof.focus_distance=(V(focus)-p).length
    if lens: CAMO.data.lens=lens
class Since:   # everything made inside the block rides along with the car
    def __init__(s_,e): s_.e=e
    def __enter__(s_): s_.o=set(bpy.data.objects); return s_
    def __exit__(s_,*a):
        bpy.context.view_layer.update(); M=s_.e.matrix_world.inverted()
        for o in set(bpy.data.objects)-s_.o:
            if o.parent is None and o is not s_.e: o.parent=s_.e; o.matrix_parent_inverse=M
class Rohan:
    def __init__(s_,e,k=1.14,**kw): s_.h=rohan(cam=False); s_.e=e; big_eyes(s_.h,k); s_.k=k; s_.h.root.parent=e
    def set(s_,u,head=(0,0,0),neck=(0,0,0),face=None,blink=0,mouth=None,gaze=(0,0),wheel=True,breath=1,hide=False,**P):
        b=.8*breath*math.sin(u*2.1); D=driver(s_.h,wheel=wheel,**{'head':tuple(a+c for a,c in zip(head,(1.2*jit(u,1),1.0*jit(u,2),1.5*jit(u,3)))),'neck01':neck,'spine01':(2.4+b,0,0),'spine02':(2.4+b*.6,0,0),**P}); bend(s_.h,{**D,**P}); h=s_.h
        F={**AF,**(face or {})}; 
        if mouth is not None: F['mouth_open']=mouth
        if blink>.02: F['eye_left_closure']=F['eye_right_closure']=blink*1.0; F['eye_left_opened_up']*=1-blink; F['eye_right_opened_up']*=1-blink
        h.face(**F); [h.rot('eye.'+sd,gaze[1],0,gaze[0]) for sd in 'LR']; h.B['head'].scale=(.01 if hide else s_.k,)*3
def ghostface(h,u,base,blink=0,mouth=0,gaze=(0,0)): h.face(**{**base,'mouth_open':mouth,**({'eye_left_closure':blink,'eye_right_closure':blink} if blink>.02 else {})}); [h.rot('eye.'+sd,gaze[1],0,gaze[0]) for sd in 'LR']
def flash(u,*ts): return sum(math.exp(-max(0,u-t)*7)*(u>=t)*(1 if int((u-t)*24)%3 else .5) for t in ts)
LG={}
def lights0(): LG.clear(); LG.update({o:o.data.energy for o in bpy.data.objects if o.type=='LIGHT'})
def dim(k,only=None):
    for o,e in LG.items():
        if only is None or o in only: o.data.energy=e*k
def sleeve(e): return None
def dofk():
    if not FST[0]: return None
    d=CAMO.data; F=d.dof.focus_distance; L=d.lens/1000; return (F,min(60,L*L/(FST[0]*max(.05,F-L))/.036*1920))
# --- yard, room, door, chair, cups, what a camera screen shows
SM=dict(mouth_corner_puller=1.5,mouth_retraction=1.1,mouth_parling=2.1,mouth_open=.36,mouth_elevation=.5,eyebrows_LR_up=.6,eye_left_opened_up=.7,eye_right_opened_up=.7)
import world as W0_; c2_=W0_.clock2; W0_.clock2=lambda par,p,hh=1,mm=20:c2_(par,p,hh,mm)
upd=lambda:bpy.context.view_layer.update()
def place(h,p,yaw=0): h.root.location=p; h.root.rotation_euler=(0,0,R(yaw)); upd(); return h
def head_(h): return h.root.matrix_world@h.B['head'].head
def chair(par=None,p=(0,0,0),yaw=0):   # old straight wooden chair, front = -y
    e=empty(par,p,(0,0,R(yaw))); m=ph('brown_planks_04',1,sc=2.2,wet=.45,tint=(.62,.40,.25),bump=1.2); box((0,0,.45),(.46,.44,.045),m,e,.012)
    for sx in(-1,1): box((sx*.20,-.19,.22),(.045,.045,.45),m,e,.008); box((sx*.20,.20,.52),(.045,.045,1.04),m,e,.008,(R(-4),0,0)); box((sx*.20,0,.20),(.03,.36,.03),m,e,.006)
    for z_ in(.66,.80,.96): box((0,.212+.07*(z_-.52)*.5,z_),(.38,.022,.07 if z_<.9 else .10),m,e,.010)
    box((0,-.19,.22),(.38,.03,.03),m,e,.006); return e
def kettle(par,p,rot=None,s_=1):
    e=empty(par,p,rot); e.scale=(s_,)*3; m=mat('ktl',(.32,.31,.29),.28,metal=1,bump=(40,.35,.002)); lathe([(-.16,.0),(-.16,.075),(-.13,.092),(-.08,.090),(-.035,.060),(-.03,.045),(-.022,.044),(-.005,.018),(.006,.012),(.012,0)],m,e); tube([(.080,0,-.115),(.125,0,-.085),(.150,0,-.035)],.013,m,e,rad=[1.25,.95,.7]); tube([(-.062,0,-.045),(-.055,0,.045),(0,0,.075),(.055,0,.045),(.062,0,-.045)],.006,mat('ktb',(.03,.02,.015),.6),e); return e
def steam(p,h_=.35,s_=1): pass
def seatpose(h,z=.46,**P):   # sitting on a chair, front -y
    bend(h,{**STAND,'upperleg01.L':(-84,0,0),'upperleg01.R':(-84,0,0),'lowerleg01.L':(82,0,0),'lowerleg01.R':(82,0,0),'reach.L':((.13,-.42,.96),(.8,.4,-.4),(-.1,-1,-.1),(0,0,-1),(20,10)),'reach.R':((-.13,-.42,.96),(-.8,.4,-.4),(.1,-1,-.1),(0,0,-1),(20,10)),**P}); upd(); return h
def yard(house=True,kaka=True,kp=None,face=SM,cx=.62,kx=-.50,n=56,oy=0):   # oy: how far down the clearing (views towards the wood need trees behind)
    z=woods(road=lambda y:(0,3.2),n=n,clear=1.6,seed=9,y=(-18,24),keep=lambda x,y:not(-6.8<x<6.8 and 4<y<18) and abs(y)>2.6 or abs(x)>5,ferns=40) if not oy else woods(road=lambda y:(0,1.6),n=110,clear=.9,seed=9,y=(-7,oy-4.0),keep=lambda x,y:y<oy-4.0 and abs(x)<9,ferns=60)
    house and bungalow((0,8.2,z(0,8)-.05),0,lit=(1,)); c=chair(None,(cx,oy,z(cx,oy)+.01),-82)
    wd=ph('brown_planks_04',1,sc=2.0,wet=.5,tint=(.50,.33,.22)); t=empty(None,(.06,oy-.02,z(0,oy))); lathe([(.50,.21),(.53,.21),(.535,.20),(.535,0)],wd,t); [tube([(.15*math.cos(a),.15*math.sin(a),.50),(.19*math.cos(a),.19*math.sin(a),0)],.016,wd,t) for a in(.5,2.6,4.7)]; cup(t,(.09,-.02,.535)); cup(t,(-.09,.04,.535)); lantern(None,(-.02,oy-.42*(1 if not oy else -1),z(0,oy-.4)+.36),(0,0,.4),e=26)
    k=None
    if kaka: k=place(harikaka({**STAND,'spine01':(10,0,0),'spine02':(10,0,0),'neck01':(4,0,0),'head':(4,0,0),**(kp or {})}),(kx,oy+.02,z(kx,oy)),88); k.face(**face); teeth(7); big_eyes(k,1.10)
    return z,c,t,k
def room(window=True,dr=True,mm=38):   # the upstairs room: bed, window, clock
    hall(fp=None,stairs=False,window=(-1.75,-.55,.85,2.25)); W_=paint('fr',(.10,.045,.028),(.03,.025,.02),.6); window_(None,-1.15,3.2,1.55,1.2,1.4,W_,glassm(.25),curt=fabric('cu',(.16,.045,.03))); box((-1.15,5.4,1.6),(5,.02,5),mat('skyb',(.16,.30,.42),.9,emit=.45),None,0); clock2(None,(.02,3.10,1.95),1,mm)
def door2(p,yaw,open_=0): 
    e=empty(None,p,(0,0,R(yaw))); wd=ph('brown_planks_04',1,sc=1.0,tint=(.50,.33,.23),wet=.15,bump=1.3); fr=paint('fr',(.10,.045,.028),(.03,.025,.02),.6); [box((sx*.52,0,1.08),(.11,.16,2.2),fr,e,.01) for sx in(-1,1)]; box((0,0,2.20),(1.16,.16,.12),fr,e,.01); h_=empty(e,(-.46,0,0),(0,0,R(open_))); box((.46,0,1.06),(.92,.05,2.10),wd,h_,.008); [box((.46,-.032,z_),(.74,.02,.08),fr,h_,.008) for z_ in(.45,1.05,1.65)]; ir=mat('ir',(.10,.085,.07),.35,metal=.9); box((.80,-.045,1.18),(.20,.022,.034),ir,h_,.006); box((.80,-.060,1.18),(.03,.05,.03),ir,h_,.006); lathe([(0,.026),(.03,.030),(.04,.0)],ir,h_,(.84,-.03,1.02),(math.pi/2,0,0)); return e
def hud(p,zoom,date='14.10.1987',shot=None):   # what his camera shows
    from PIL import ImageDraw,ImageFont
    I=PI.open(p).convert('RGB'); W,H_=I.size; k=W/1080; ly=PI.new('RGBA',I.size,(0,0,0,0)); d=ImageDraw.Draw(ly); c=(235,240,235,235); m=int(70*k); L=int(95*k); wd=max(2,int(5*k)); F=lambda s_:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',int(s_*k)); Y0,Y1=int(230*k),int(H_-420*k)
    for x,sx in((m,1),(W-m,-1)):
        for y,sy in((Y0,1),(Y1,-1)): d.line((x,y,x+sx*L,y),fill=c,width=wd); d.line((x,y,x,y+sy*L),fill=c,width=wd)
    cx,cy=W//2,(Y0+Y1)//2; d.text((m+24*k,Y0+20*k),zoom,font=F(38),fill=c); d.text((m+24*k,Y1+18*k),date,font=F(42),fill=(255,150,40,255)); d.rectangle((W-m-92*k,Y0+26*k,W-m-32*k,Y0+54*k),outline=c,width=wd); d.rectangle((W-m-86*k,Y0+32*k,W-m-66*k,Y0+48*k),fill=(255,60,40,255)); I.paste(ly,(0,0),ly); a=np.asarray(I).astype(float); a[::max(2,int(4*k))]*=.93; PI.fromarray(a.astype('uint8')).save(p)
RAIN=dict(fog=(.055,.10,.17),dens=.050,start=4.0,low=.06,rain=1.25); IN=dict(fog=(.045,.035,.030),dens=.02,start=3,rain=0,vig=.6,glows=[])
post=None
# --- hand-held camera, wind, a man on his own feet, running, rain on an unseen body
def hh(u,a=.006,f=1.3,s_=0): return V((a*jit(u,31+s_,f)+a*.35*jit(u,41+s_,f*3.1),a*jit(u,32+s_,f),a*jit(u,33+s_,f)+a*.35*jit(u,43+s_,f*3.1)))   # a hand holds the camera
_aim0=aim
def aim(*a,**k): _aim0(*a,**k); bpy.context.view_layer.update()
def FACE(h,u,F,blink=0,mouth=0,gaze=(0,0)): ghostface(h,u,F,blink=blink,mouth=mouth,gaze=gaze)
def SMk(k,**kw): return {**{a:b*k for a,b in SM.items() if a!='mouth_open'},**kw}
WND=[]
def cup(par,p,tea=True,s_=1):   # enamel cup: open, blue rim, tea inside
    e=empty(par,p); e.scale=(s_,)*3; c=mat('cupw',(.80,.77,.68),.25,coat=.6); b=mat('cupb',(.03,.07,.22),.3); n=48; ring=lambda pr:[(r_*math.cos(2*math.pi*i/n),r_*math.sin(2*math.pi*i/n),z_) for z_,r_ in pr for i in range(n)]; q4=lambda k:[(j*n+i,j*n+(i+1)%n,j*n+n+(i+1)%n,j*n+n+i) for j in range(k-1) for i in range(n)]
    pr=[(.0,.030),(.006,.034),(.075,.040),(.080,.0408),(.080,.0372),(.058,.0352)]; meshob('cup',ring(pr),q4(len(pr)),c,e); pb=[(.0755,.0402),(.0770,.0418),(.0815,.0420),(.0830,.0398),(.0815,.0372),(.0770,.0368)]; meshob('rim',ring(pb),q4(len(pb)),b,e); tube([(.040,0,.066),(.062,0,.062),(.066,0,.040),(.056,0,.022),(.037,0,.018)],.0045,c,e); T_=mat('tea',(.30,.11,.030),.08,coat=1); meshob('teas',[(.0368*math.cos(2*math.pi*i/n),.0368*math.sin(2*math.pi*i/n),.066) for i in range(n)],[tuple(range(n))],T_,e,smooth=False); return e
def flutter(h,amp=.010):   # wet cloth never hangs still: a slow ripple through shawl and kurta
    WND.clear(); t=bpy.data.textures.new('wnd','CLOUDS'); t.noise_scale=.22; e=empty(None,(0,0,0))
    for o in h.root.children:
        if o.type=='MESH' and o.name.split('.')[0] in('shawl','kurta','sh','cape','dupatta') or (o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('shawl','ku'))): m=o.modifiers.new('w','DISPLACE'); m.texture=t; m.texture_coords='OBJECT'; m.texture_coords_object=e; m.strength=amp; m.mid_level=.5
    WND.append(e)
def wind(u,v=.35): 
    if WND: WND[0].location=(v*u,.12*math.sin(u*1.3),-.25*u)
class Man:   # an actor on his own feet (Rohan, or any maker: Man(make=nisha))
    def __init__(s_,k=1.12,cam=False,make=None): s_.h=make() if make else rohan(cam=cam); big_eyes(s_.h,k); s_.k=k
    def set(s_,u,head=(0,0,0),neck=(0,0,0),face=None,blink=0,mouth=None,gaze=(0,0),breath=1,hide=False,**P):
        b=.9*breath*math.sin(u*2.6); h=s_.h; bend(h,{**STAND,'spine01':(2+b,0,0),'spine02':(2+b*.6,0,0),'neck01':neck,**P,'head':tuple(a+c for a,c in zip(head,(1.2*jit(u,1),1.0*jit(u,2),1.5*jit(u,3))))}); F={**AF,**(face or {})}
        if mouth is not None: F['mouth_open']=mouth
        if blink>.02: F['eye_left_closure']=F['eye_right_closure']=blink; F['eye_left_opened_up']*=1-blink; F['eye_right_opened_up']*=1-blink
        h.face(**F); [h.rot('eye.'+sd,gaze[1],0,gaze[0]) for sd in 'LR']; h.B['head'].scale=(.01 if hide else s_.k,)*3
    def at(s_,p,yaw): place(s_.h,p,yaw)
def gait(p,run=1.0):   # legs and arms of a run at phase p
    s1,s2=math.sin(p),math.sin(p+math.pi); L=lambda q,sn:(-12*run-34*run*sn,0,0); K=lambda q:(18+58*run*max(0,math.sin(q+2.0))**1.2,0,0)
    return {'upperleg01.L':L(p,s1),'upperleg01.R':L(p,s2),'lowerleg01.L':K(p+math.pi*.0),'lowerleg01.R':K(p+math.pi),'reach.L':((.25,-.10-.26*run*s2,1.10+.12*run*max(0,s2)),(.6,.7,-.4),(-.15,-.6,.75),(-1,0,0),(56,28)),'reach.R':((-.25,-.10-.26*run*s1,1.10+.12*run*max(0,s1)),(-.6,.7,-.4),(.15,-.6,.75),(1,0,0),(56,28)),'spine01':(9*run,0,0),'spine02':(6*run,0,0)}
HUD=[None]; SUB=[None]   # SUB: something that travels with the camera, for the in-betweens: (place, kind)
def pendulum(e):   # the clock's bob and rod, so it can swing
    k=empty(e,(0,-.070,-.12)); upd()
    for o in list(e.children):
        if o is k or o.type not in('MESH','CURVE'): continue
        z_=[(o.matrix_world@V(b)).z-e.matrix_world.translation.z for b in o.bound_box]
        if max(z_)<-.10 and min(z_)<-.30 and max(z_)-min(z_)<.24 and (max((o.matrix_world@V(b)).x for b in o.bound_box)-min((o.matrix_world@V(b)).x for b in o.bound_box))<.10: M_=o.matrix_world.copy(); o.parent=k; o.matrix_parent_inverse=k.matrix_world.inverted(); o.matrix_world=M_
    return k
def splash(h,n=6,m_=1000):   # rain breaking on a body nobody can see: n different bursts
    dg=bpy.context.evaluated_depsgraph_get(); P=[]
    for o in list(h.root.children_recursive):
        if o.type!='MESH': continue
        ev=o.evaluated_get(dg); me=ev.to_mesh(); M_=o.matrix_world; N3=M_.to_3x3(); P+=[(M_@v.co,(N3@v.normal).normalized()) for v in me.vertices]; ev.to_mesh_clear()
    P=[p for p in P if p[1].z>.12]; w_=np.array([p[1].z for p in P]); w_/=w_.sum(); wt=mat('beam_dr',(.75,.88,1),.3,emit=1.5); O_=[]
    for j in range(n):
        rr=np.random.default_rng(40+j); V_,F=[],[]
        for i in rr.choice(len(P),min(m_,len(P)),replace=False,p=w_):
            p,nn=P[i]; d=(nn+V((rr.normal(0,.45),rr.normal(0,.45),rr.uniform(.1,.9)))).normalized(); l=rr.uniform(.007,.034); a=.0020; b_=len(V_); q_=d.orthogonal().normalized()*a; u_=d.cross(q_).normalized()*a; o_=d*rr.uniform(0,.03); V_+=[p+o_+q_,p+o_+u_,p+o_-q_,p+o_-u_,p+o_+d*l]; F+=[(b_,b_+1,b_+4),(b_+1,b_+2,b_+4),(b_+2,b_+3,b_+4),(b_+3,b_,b_+4)]
        O_.append(meshob('spl',V_,F,wt,None,smooth=False))
    [setattr(o,'hide_render',True) for o in [h.root]+list(h.root.children_recursive)]; return O_
def hud_draw(p,label,soft=0):
    if soft>.02: I=cv2.imread(p); cv2.imwrite(p,cv2.GaussianBlur(I,(0,0),.6+9*soft))
    hud(p,label)
# --- render loop
def main(build):   # python film.py <shots> <W> <spp> [secs|all] [outdir]   W>=700 -> 1080x1920 output, below -> quick 540 preview
    global s
    CW=int(sys.argv[2]); spp_=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else OUTDIR; GW=1080 if CW>=700 else 540
    for n in sys.argv[1].split(','):
        N=round(DUR[n]*FPS)+1; os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(N) if sel=='all' else [min(N-1,int(float(x)*FPS)) for x in sel.split(',')]; fr=[i for i in fr if sel!='all' or not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        t=time.time(); HUD[0]=None; SUB[0]=None; WND.clear(); f=build(n); f(0); prep(); s.render.use_persistent_data=True; s.cycles.seed=0; s.cycles.denoising_quality='BALANCED'
        for o in bpy.data.objects:
            if o.type=='MESH': o.shadow_terminator_geometry_offset=.15; o.shadow_terminator_shading_offset=.10
        print('BUILT',n,round(time.time()-t),flush=True)
        for i in fr:
            t=time.time(); k=f(i/FPS); upd(); p=f'{out}/{n}/_{i:04d}'; soft=k.pop('soft',0); I,nn,D,Z,hm,T=shots(p,CW,spp_,GW,5); k['dof']=dofk(); ink(lift(I,nn,D),nn,D,Z,p+'_t.png',rseed=i,**k); HUD[0] and hud_draw(p+'_t.png',HUD[0],soft)
            M=np.array(CAMO.matrix_world); np.savez(f'{out}/{n}/c{i:04d}.npz',d=np.clip(D[::4,::4],0,200).astype(np.float16),M=M,l=CAMO.data.lens,s=np.array([*SUB[0][0],SUB[0][1]] if SUB[0] else [0,0,0,-1.])); os.replace(p+'_t.png',f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
