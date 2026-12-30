"""धुंध का घर, Part 1. film29.py <shots> <W> <spp> [secs|all] [outdir] -> f1/<shot>/%04d.png (cartoon look, 12 fps). Only 'Part 1' may ever be shown."""
from hq import *; import wave,json
from mathutils import noise as mnoise
from bpy_extras.object_utils import world_to_camera_view as wc
from edit1 import E as ED,FPS,V as VL
FST=[None]; R=math.radians; DUR={**dict(ED),'T':8.0}; s=None; CAMO=None
src=open('/home/claude/h3d/dcomic.py').read(); i_=src.index('AF=dict('); j_=src.index("if w=='01'"); q=1.; spp=8; exec(src[i_:j_])
gi=src.index('def guardwin('); exec(src[gi:src.index("if w in('05','06','07')")])
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lp(a,b,k): return a+(b-a)*k
def lv(a,b,k): return V(a).lerp(V(b),k)
def jit(u,sd=0,f=1): return mnoise.noise(V((u*f,sd*7.7,1.3)))
def blk(t,*ts): return max([0]+[max(0,1-abs(t-x)/.13) for x in ts])
ENV_={}
def talk(i,u):   # loudness of a voice at shot time u, 0..1
    if i not in ENV_:
        w_=wave.open(f'/home/claude/h3d/vo/{i}.wav'); a=np.frombuffer(w_.readframes(w_.getnframes()),'<i2').astype(float)/32768; k=w_.getframerate()//100; r=np.array([np.sqrt((a[x*k:x*k+k]**2).mean()) for x in range(len(a)//k)]); ENV_[i]=np.convolve(np.minimum(1,r/(np.percentile(r,92)+1e-6)),np.ones(7)/7,'same')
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
def build(n):
    global s
    if n=='01':
        s=V9_(); eye=(-.36,-.02,1.48); c0=V((-.02,-.02,1.50)); e,wet=cabin(aim=(c0,eye)); dark(e); drops(wet,e,900,lambda u,v:v<.35); H=Rohan(e); spill(e,1.2); a_=area((-.10,-.36,1.62),(-.34,-.04,1.50),(1,.86,.70),2.6,.08); area((-.62,-.25,1.35),(-.36,0,1.5),(.40,.66,1),2.0,.12); area((.15,-.15,1.40),(-.05,-.5,1.52),(.6,.75,1),1.2,.12); area((-.9,-1.6,1.6),(0,-.5,1.5),(.40,.62,1),14,.5); nogloss(); cam(58); lights0(); ch=[o for o in bpy.data.objects if o.name.startswith('zz')]
        def f(u):
            r=ss(1.6,3.6,u); t=.012*jit(u,5,6)*(1+r); tz=ss(4.6,5.6,u); H.set(u,head=(0,0,24),neck=(0,0,10),blink=blk(u,1.1,4.2),face=dict(mouth_open=.2),gaze=(4*jit(u,8,1.5),0),**{'reach.L':((lp(.62,.335,r)+t-.02*tz,lp(-.40,-.555,r),lp(1.42,1.715,r)+t*.7),(.6,.3,-.8),(-.10,-.42,.90),(.05,-1,-.3),(16+6*tz,10))}); aim(lv(c0+V((.01,.06,.0)),c0+V((0,-.055,.012)),ss(0,6,u)),(-.02,-.50,1.548),.05-.05*ss(0,6,u))
            return dict(fog=(.04,.07,.13),dens=.03,start=3,rain=.7,far=1.2,vig=.75,sat=1.12,grade=(1-ss(6.05,6.3,u),)*3)
    if n=='02a':   # from the sky
        s=V9_(amb=(.07,.12,.24),amb_e=1.1); rd=lambda y:(3.2*math.sin(y*.16),1.9); z=woods(road=rd,n=150,clear=1.5,seed=6,y=(2,60),ferns=40,spread=.42); e=car((0,0,0),math.pi,True); bpy.context.view_layer.update()
        with Since(e): heads(e,1500,9); [point(e.matrix_world@V((sx*.68,1.96,.80)),(1,.05,.02),24,.08) for sx in(-1,1)]
        area((-10,30,26),(0,24,0),(.42,.68,1),9000,8); lights0(); cam(30)
        def f(u):
            y=17+4.6*u; x=rd(y)[0]; dx=(rd(y+.5)[0]-rd(y-.5)[0]); e.location=(x,y,z(x,y)); e.rotation_euler=(0,0,math.pi-math.atan(dx)); fl=flash(u,2.2,2.45); aim((2.6-.6*u,y-3.5,23-1.2*u),(lp(x,0,.5),y+2.4,0),.10*math.sin(u*.4)); return dict(fog=(.050+.10*fl,.095+.13*fl,.17+.16*fl),dens=.020,start=9,rain=1.3,seed=4,glows=[(*P_(e.matrix_world@V((0,-4.5,.4))),.20,(1,.80,.52),.9)],vig=.6,grade=(1+1.0*fl,)*3)
    if n=='T':   # teaser: the car comes out of the thick forest, seen from the sky
        s=V9_(amb=(.07,.12,.24),amb_e=1.15); rd=lambda y:(3.2*math.sin(y*.16),1.75); z=woods(road=rd,n=300,clear=.55,seed=11,y=(-6,60),ferns=60,spread=.30); e=car((0,0,0),math.pi,True); bpy.context.view_layer.update()
        with Since(e): heads(e,2300,10); [point(e.matrix_world@V((sx*.68,1.96,.80)),(1,.05,.02),40,.08) for sx in(-1,1)]
        tb_=ph('bark_brown_02',1,sc=1,wet=.4,tint=(.55,.42,.34))
        for o in list(bpy.data.objects):   # close the tops of the trunks with a tapering tip
            if o.type in('MESH','CURVE') and o.dimensions.z>12.5 and o.dimensions.x<5:
                M_=o.matrix_world; B_=[M_@V(b) for b in o.bound_box]; zt=max(b.z for b in B_); vs=[M_@v.co for v in o.data.vertices if (M_@v.co).z>zt-.12] if o.type=='MESH' else []
                if vs: c=sum(vs,V())/len(vs); rr_=max((v-c).length for v in vs); lathe([(0,rr_*1.06),(.9,rr_*.62),(2.0,rr_*.16),(2.3,0)],tb_,None,tuple(c),n=14)
        area((-10,46,28),(0,34,0),(.42,.68,1),13000,10); area((8,16,24),(0,24,0),(.35,.6,1),5000,8); lights0(); cam(30)
        def f(u):
            y=6+3.0*u; x=rd(y)[0]; dx=(rd(y+.5)[0]-rd(y-.5)[0]); e.location=(x,y,z(x,y)); e.rotation_euler=(0,0,math.pi-math.atan(dx)); fl=flash(u,1.9,2.15,5.3); k=u/8; aim((lp(1.8,-1.2,k),y-lp(5.0,2.2,k),lp(26,21,k)),(x*.55,y+lp(2.2,3.0,k),0),.08*math.sin(u*.5)); bpy.context.view_layer.update()
            return dict(fog=(.050+.12*fl,.095+.15*fl,.17+.18*fl),dens=.019,start=10,rain=1.4,seed=4,glows=[(*P_(e.matrix_world@V((0,-4.5,.4))),.22,(1,.80,.52),1.0)],vig=.65,grade=(1.12+1.1*fl,)*3)
    if n=='02b':
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(74,near=[(-3.0,4.2,.30),(3.2,6.4,.28),(-3.4,9.5,.26)]); e=car((.25,5.6,z(.25,5.6)),0,True); bpy.context.view_layer.update()
        with Since(e): heads(e,900,9,sc=1.0)
        area((-3,9,5.5),(0,5,1),(.42,.70,1),700,1.5); area((3.5,2,4.5),(0,5,1),(.35,.60,1),160,1.5); lights0(); cam(30)
        def f(u):
            y=21-3.05*u; x=ROAD(y)[0]*.6+.2; e.location=(x,y,z(x,y)+.012*jit(u,3,9)); e.rotation_euler=(.006*jit(u,4,7),.008*jit(u,5,6),R(2)*math.sin(y*.2)); fl=flash(u,3.3,3.5); sh=.012*ss(3.8,5.4,u); aim((-.72+sh*jit(u,1,12),-1.4,.52+sh*jit(u,2,12)),(lp(.10,.16,u/5.4),5.2,1.35),-.06); bpy.context.view_layer.update(); return dict(fog=(.055+.10*fl,.10+.13*fl,.18+.15*fl),dens=.075,start=3.5,low=.10,rain=1.35,seed=4,grade=(1+.8*fl,)*3,glows=[(*P_(e.matrix_world@V((sx*.49,-2.05,.80))),lp(.10,.20,ss(0,5,u)),(1,.84,.58),1.7) for sx in(-1,1)])
    if n=='03a':   # over his shoulder, dashboard clock and wipers
        s=V9_(amb=(.07,.12,.24),amb_e=.9); z=road(66,near=[(-3.0,5.2,.32),(3.2,7.4,.28)],y=(2,60)); e,wet=cabin(aim=((.13,.86,1.47),(-.36,.05,1.50))); drops(wet,e,1400); H=Rohan(e); C=flip(e)
        with Since(e): heads(e,650,12); area(C(.60,.75,1.62),C(-.2,0,1.2),(.35,.55,1),9,.35); area(C(.10,.10,1.60),C(-.36,-.1,1.35),(1,.72,.42),3.2,.15); area(C(-1.6,.1,1.6),C(-.36,.1,1.4),(.40,.62,1),16,.4); area(C(.2,1.5,1.55),C(0,-.7,1.1),(.35,.55,1),3.0,.5)
        spill(e,3); lights0(); cam(24.5)
        def f(u):
            e.location=(.10*math.sin(u*.8),4.2*u,.012*jit(u,3,8)); bpy.context.view_layer.update(); H.set(u,head=(1,0,-2+8*ss(1.6,2.4,u)),neck=(3,0,0)); wipe_(-40+88*(.5-.5*math.cos(u*2*math.pi/1.8))); aim(C(.13-.05*u,.90-.05*u,1.47),C(-.125,-1.0,1.175),.01*jit(u,6,3)); return dict(fog=(.055,.10,.17),dens=.085,start=3.6,low=.05,seed=2,rain=1.2,far=2.4,vig=.45,glows=[(.52,.42,.30,(.9,.78,.56),.55)])
    if n=='03b':
        s=V9_(); e,wet=cabin(); dark(e); H=Rohan(e); k=dslr(e,(.30,-.02,.900),(R(2),0,R(10))); k.scale=(1.9,)*3; b=mat('belt',(.055,.055,.06),.6,bump=(400,.6,.0008)); tube([(.62,.40,1.42),(.52,.22,1.18),(.385,-.02,.985),(.28,-.10,.930),(.16,.10,.79)],.020,b,e); box((.14,.13,.78),(.05,.04,.06),mat('bkl',(.45,.02,.02),.4),e,.008)
        spill(e,3.0); area((.05,-.55,1.45),(.34,0,.90),(1,.76,.48),4.5,.12); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),40,.4); area((.5,-1.9,1.5),(-.3,.1,1.40),(1,.74,.46),20,.4); area((1.3,.3,1.6),(.36,.1,1.1),(.42,.64,1),18,.3); lights0(); cam(22)
        def f(u):
            a=ss(.5,1.3,u); b_=ss(1.3,1.9,u); H.set(u,head=(2+10*a,0,2+36*a),neck=(2,0,14*a),blink=blk(u,.6,2.6),face=dict(mouth_corner_puller=.95*b_,eyebrows_LR_up=.3,eyebrows_LR_inner_up=.2,eye_left_opened_up=.4,eye_right_opened_up=.4,mouth_open=.05,mouth_retraction=0,mouth_depression=0,nose_left_dilatation=0,nose_right_dilatation=0),gaze=(0,6*a)); aim(lv((.10,-.98,1.46),(.135,-.94,1.40),ss(0,3.6,u)),lv((-.03,.10,1.22),(.03,.10,1.19),ss(.4,2.6,u)),-.04); return dict(fog=(.03,.055,.10),dens=.03,start=3,rain=.5,far=2.5,vig=.6)
    if n=='04':   # road closed
        s=V9_(amb=(.07,.12,.24)); z=road(60,near=[(-3.2,6.2,.30),(3.3,8.4,.28),(-3.4,-5,.3),(3.5,-3,.28),(-3.6,0,.26)],y=(-12,44)); e,wet=cabin(aim=((-.20,.10,1.45),(0,1.2,1.25))); dark(e); drops(wet,e,1300); C=flip(e); rm=ph('rock_05',1,sc=.8,wet=.7,tint=(.85,.80,.74)); rr=np.random.default_rng(3)
        for i in range(26): x=rr.uniform(-2.6,2.9); y=rr.uniform(6.9,9.4); r=rr.uniform(.45,1.2); rock((x,y,z(x,y)+r*.35+max(0,(y-7.4))*.45),r,rm,i+1)
        for i in range(30): x=rr.uniform(-2.2,2.4); y=rr.uniform(5.4,7.0); r=rr.uniform(.05,.18); rock((x,y,z(x,y)+r*.4),r,rm,i+40)
        barricade((-.60,5.6,z(-.60,5.6)),R(8)); barricade((1.05,5.9,z(1.05,5.9)),R(-10)); area((-3,10,5),(0,8,1),(.40,.68,1),500,1.2)
        with Since(e): heads(e,520,9); area(C(-1.6,.1,1.6),C(-.2,-.5,1.2),(.40,.62,1),8,.4)
        spill(e,1); lights0(); cam(29); X=[(0,-13),(1.9,-3.6),(2.9,0)]
        def f(u):
            y=-13+5.0*u if u<1.9 else -3.5+5.0*(u-1.9)-2.5*(u-1.9)**2 if u<2.9 else -1.0+1.0*ss(2.9,3.0,u)*0; y=min(y,-1.0) if u<2.9 else -1.0; br=ss(1.9,2.05,u)*(1-ss(2.75,3.2,u)); rk=math.exp(-max(0,u-2.9)*4)*math.sin(max(0,u-2.9)*13)*(u>2.9); e.location=(0,y,.012*jit(u,3,9)*(u<2.9)); e.rotation_euler=(R(-1.6)*br+R(.8)*rk,0,math.pi); bpy.context.view_layer.update(); wipe_(-40+88*(.5-.5*math.cos(u*2*math.pi/1.7)))
            sk=br*.010; aim(C(-.20+sk*jit(u,1,14),.10-.16*br+.05*rk,1.45-.03*br),C(-.13,-3,1.33-.22*br+.06*rk),.07*(1-br)+.02*jit(u,2,3)); fl=.5+.5*math.sin(u*9); return dict(fog=(.055,.10,.17),dens=.065,start=4.0,low=.06,rain=1.3,far=2.0,seed=3,glows=[(*P_((x_,5.8,z(x_,5.8)+1.2)),.10*(1+.4*fl),(1,.14,.03),(.4+1.4*(fl if x_<0 else 1-fl))*ss(.6,1.8,u)) for x_ in(-.18,1.5)])
    if n=='05':
        s=V9_(); e,wet=cabin(); H=Rohan(e); drops(wet,e,1000,lambda u,v:v<.86); g=guardwin(e); g.root.rotation_euler=(0,0,R(66)); g.root.location=(-1.02,.13,-.20); bpy.context.view_layer.update(); tp=V((-.80,-.10,1.21)); tm=mat('tlen',(1,.85,.5),.2,emit=60); lo_=lathe([(0,.026),(.03,.026)],tm,None,tp,(0,R(90),0)); gl=[spot(tp+V((.02,0,0)),(-.36,-.05,1.42),(1,.80,.46),70,70,.02),area((-.86,-.16,1.16),(-1.0,.10,1.56),(1,.66,.32),5,.07)]
        spill(e,1.5); area((.6,-1.8,1.5),(-.3,0,1.4),(.45,.68,1),20,.5); area((-1.9,.9,2.2),(-1.1,0,1.5),(.40,.68,1),60,.5); lights0(); cam(36); T0=1.42; [setattr(o,'hide_render',True) for w_,_n in WIP for o in [w_]+list(w_.children_recursive)]; go=[o for o in bpy.data.objects if o.type!='LIGHT' and (o is g.root or o in g.root.children_recursive)]; em=[x.inputs['Emission Strength'] for x in tm.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
        def f(u):
            on=u>=T0; j=ss(T0+.05,T0+.17,u); st=j*(1-ss(T0+.3,T0+.9,u)); [setattr(o,'hide_render',not on) for o in go+[lo_]]; dim(1.0 if on else 0,gl); em.default_value=60 if on else 0; H.set(u,head=(8*(1-j)-6*st,0,lp(6,-30,j)),neck=(0,0,-10*j),face={**AF,'eyebrows_LR_up':.4+.8*j},mouth=.12+.6*st+.12*j,blink=blk(u,.7),gaze=(-10*(1-j)*ss(.8,1.3,u),0),shoulder=None) if False else H.set(u,head=(8*(1-j)-6*st,0,lp(6,-30,j)),neck=(0,0,-10*j),face={'eyebrows_LR_up':.4+.8*j},mouth=.12+.6*st+.12*j,blink=blk(u,.7),gaze=(-12*(1-j)*ss(.9,1.3,u),0)); sh=.02*st; aim((.12+sh*jit(u,1,20),-1.22+.03*j,1.46+sh*jit(u,2,20)),(-.60,.02,1.37),.06); return dict(fog=(.05,.09,.16),dens=.05,start=2,rain=.9,far=1.3,vig=.65,glows=[(*P_(tp),.20,(1,.74,.36),1.4)] if on else [])
    if n in('06a','06c','06e'):
        s=V9_(); ST=n=='06e'; e,wet=cabin(); g=guardwin(e,palm=ST,**{'head':(6,4 if not ST else -6,0),'neck01':(8,0,0)}); g.root.rotation_euler=(0,0,R(90)); g.root.location=(-1.13 if not ST else -1.08,-.12,-.20); bpy.context.view_layer.update(); H_=(g.root.matrix_world@g.B['head'].head).copy()
        tl=area((-.80,-.16,1.12),(H_.x,H_.y,H_.z+.06),(1,.72,.42),5,.08); area((-2.3,.9,2.4),(-1.1,-.1,1.5),(.42,.70,1),110,.6); area((-2.3,-1.4,2.2),(-1.1,-.1,1.5),(.42,.70,1),70,.6); area((-.3,-.3,1.7),(-1.1,-.12,1.5),(.6,.78,1),6 if not ST else 7,.3); lights0(); cam(44 if not ST else 38); vid={'06a':'g1','06c':'g2','06e':'g3'}[n]
        if ST: gl=glassm(.08); o=meshob('sg',[(-.735,-.56,1.12),(-.735,.24,1.12),(-.690,.24,1.66),(-.690,-.56,1.66)],[(0,1,2,3)],gl,None,smooth=False); o.visible_shadow=False; wetglass(lambda u,v:((-.735+.045*v,-.56+.80*u,1.12+.54*v),(1,0,.08)),700,5)
        def f(u):
            tk=talk(vid,u); D=DUR[n]; k=u/D; lk=0; bl=[1.9,3.9] if n=='06a' else [2.9,5.2] if n=='06c' else [2.2,6.2]
            if n=='06c': lk=ss(1.2,1.8,u)*(1-ss(2.9,3.5,u))   # one look at the black forest
            le=ss(4.9,6.4,u) if ST else 0
            g.rot('head',6+3*tk+2*jit(u,1)-3*lk,(4 if not ST else -6)+2*jit(u,2),38*lk+3*jit(u,3)); g.rot('neck01',8+2*le,0,16*lk); ghostface(g,u,dict(eyebrows_LR_inner_up=.6+.9*le,eyebrows_LR_down=.35*(1-le),eye_left_opened_up=.55+.7*le,eye_right_opened_up=.55+.7*le),blink=max([0]+[max(0,1-abs(u-x)/.13) for x in bl]),mouth=.06+.62*tk,gaze=(14*lk,0)); g.root.location.z=-.20+.006*math.sin(u*1.8); g.root.location.x=(-1.13 if not ST else lp(-1.10,-1.05,le)); dim(1+.10*jit(u,9,5),[tl])
            aim((-.10-.05*k,-.06,1.40+.01*k),(-1.10,-.12+.10*lk*0,H_.z),.03-.03*k,lens=lp(44,50,k) if not ST else lp(37,44,k)); fr=0
            return dict(fog=(.05,.09,.16),dens=.10,start=1.4,rain=1.0 if not(ST and 5.3<u<5.95) else 0,far=.75,vig=.6)
    if n in('06b','06d','06f'):   # Rohan at the window
        s=V9_(); e,wet=cabin(); dark(e); H=Rohan(e); drops(wet,e,900,lambda u,v:v<.86); spill(e,1.6); area((-.86,-.25,1.30),(-.36,.0,1.46),(1,.78,.50),3.6,.08); area((.6,-1.8,1.5),(-.3,0,1.4),(.45,.68,1),18,.5); area((.5,.9,1.6),(-.3,.1,1.5),(.40,.68,1),14,.3); lights0(); cam(44,5.6); vid={'06b':'r6b','06d':'r6d','06f':'r6f'}[n]
        def f(u):
            tk=talk(vid,u); k=u/DUR[n]; w3=n=='06f'; H.set(u,head=(-2+(6*ss(.4,.7,u)*(1-ss(.9,1.2,u)) if n=='06d' else 0),4*w3,-46),neck=(0,0,-16),face=dict(eyebrows_LR_inner_up=.6 if not w3 else 1.2,eyebrows_LR_down=.5*w3,eyebrows_LR_up=.2,eye_left_opened_up=.6+.7*w3*ss(.6,1.2,u),eye_right_opened_up=.6+.7*w3*ss(.6,1.2,u),mouth_corner_puller=.35*(n=='06d'),mouth_depression=.2,mouth_retraction=.2),mouth=.05+.60*tk,blink=blk(u,.25,1.6 if not w3 else 2.5)); aim(lv((-.99,-.62,1.44),(-.96,-.57,1.45),k),(-.36,.00,1.435),-.03,focus=(-.36,-.08,1.45)); return dict(fog=(.03,.055,.10),dens=.03,start=2,rain=.55,far=1.0,vig=.65)
    if n=='07':   # the road was never closed
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(74,near=[(-3.2,8.2,.30),(3.4,6.4,.28)],y=(2,60)); e=car((.35,8,0),math.pi,True); bpy.context.view_layer.update()
        with Since(e): heads(e,1800,9); [point(e.matrix_world@V((sx*.68,1.96,.80)),(1,.05,.02),40,.08) for sx in(-1,1)]
        g=dev({**STAND,'reach.R':((-.22,-.10,.86),(-.8,.3,-.6),(.0,-.3,-1),(.9,.1,-.3),(66,30)),'head':(10,0,-6),'neck01':(6,0,0)},guard=True); g.root.rotation_euler=(0,0,R(24)); g.root.location=(-.50,2.9,z(-.50,2.9)); bpy.context.view_layer.update(); br=mat('brass',(.75,.50,.12),.22,metal=1,emit=1.1); k=empty(g.root,(.0,-.245,1.27)); key(k,br,1.9); area((-3,7,4.5),(-.7,3,1.4),(.42,.72,1),420,1.0); area((2.6,.4,2.4),(-.7,3,1.3),(.42,.66,1),60,.6); tl=area((-.2,1.5,.9),(-.50,2.9,1.45),(1,.72,.42),20,.2); lights0(); cam(30); be=[x.inputs['Emission Strength'] for x in br.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
        def f(u):
            y=6.0+2.2*u+.42*u*u; x=.35; e.location=(x,y,z(x,min(y,44))); off=ss(2.6,2.7,u); pan=ss(2.2,5.2,u); dim(1-.72*off,[tl]); gl_=ss(3.6,4.0,u)*(1-.6*ss(4.4,4.9,u)); be.default_value=.25+2.6*gl_; g.rot('head',10+4*ss(4.4,5.2,u)+1.5*jit(u,1),0,lp(-60,-6,ss(3.0,4.2,u))); ghostface(g,u,dict(eyebrows_LR_inner_up=1.1,eye_left_opened_up=.2,eye_right_opened_up=.2),blink=blk(u,3.3,5.6),mouth=.05); bpy.context.view_layer.update()
            aim((lp(.62,.50,pan),-.6-.0*u,.62+.10*pan),(lp(.30,-.12,pan),5,1.40+.03*pan),-.03); q_=ss(3.2,6.2,u); return dict(fog=(.055,.10,.17),dens=.055,start=4,low=.10,rain=1.1,seed=7,glows=[(*P_(e.matrix_world@V((sx*.68,1.98,.80))),.06,(1,.08,.03),2.0*(1-.75*q_)) for sx in(-1,1)]+[(*P_((.3,max(20,y+4),1.2)),.26,(1,.78,.48),.5*(1-.8*q_)),(*P_(k.matrix_world.translation),.035,(1,.72,.20),1.3*gl_)])
    if n=='08':   # milestone 44
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(74,near=[(-3.0,5.2,.32),(3.4,9.4,.28)]); stone44((-.52,1.35),z(-.52,1.35)+.10,yaw=R(6)); e=car((.75,8.6,0),R(3),True); bpy.context.view_layer.update()
        with Since(e): heads(e,900,9)
        area((-2.2,-.6,1.6),(-.85,1.1,.5),(1,.80,.55),34,.5); area((2.5,3,3.5),(-.6,1.2,.5),(.42,.70,1),180,1.0); area((-3,12,5),(.7,8,1),(.42,.70,1),500,1.4); lights0(); cam(30,3.2)
        def f(u):
            y=19-3.7*u; x=.95; e.location=(x,y,z(x,max(y,-7))+.01*jit(u,3,9)); fo=ss(1.4,3.0,u); cl=ss(4.6,6.0,u); bpy.context.view_layer.update(); sh=.03*math.exp(-abs(u-4.95)*3); aim((-.05+sh*jit(u,1,16),-1.25,.50+sh*jit(u,2,16)),(-.05,4,1.02),.04,focus=lv((-.52,1.35,.5),(x,max(y-2,1.2),1),fo*(1-ss(4.4,5.0,u)))); vis=y>.8
            return dict(fog=(.065+.03*cl,.12+.03*cl,.19+.03*cl),dens=.10+.16*cl,start=3.0-1.4*cl,low=.16+.25*cl,rain=1.0-.65*cl,seed=9,glows=[(*P_(e.matrix_world@V((sx*.49,-2.05,.80))),.13,(1,.84,.58),1.7) for sx in(-1,1)] if vis else [])
    if n=='09a':   # the radio jumps to 1998
        s=V9_(); e,wet=cabin(); dark(e); drops(wet,e,900); LC=[o for o in bpy.data.objects if o.type=='FONT' and o.data.body=='98.4 FM'][0]; H=Rohan(e); ph_=empty(e,(.120,-.425,.835),(R(20),0,R(-10))); box((0,0,0),(.074,.010,.150),mat('phb',(.01,.01,.012),.3),ph_,.006); box((0,.0056,0),(.066,.002,.136),mat('phs',(.02,.07,.12),.2,emit=1.2),ph_,.003); text('No Service',.0125,mat('pht',(.8,.9,1),.4,emit=5),ph_,(0,.0072,.030),(math.pi/2,0,math.pi),font=FB,ext=.0002)
        spill(e,2.6); rl=area((.02,-.26,1.02),(0,-.44,.93),(.15,1,.75),.5,.06); area((.9,-.1,1.7),(0,-.4,1.0),(.40,.62,1),8,.4); area((-.5,.1,1.5),(0,-.45,.95),(1,.72,.45),2.2,.15); lights0(); cam(34); rr=np.random.default_rng(5); SEQ=[f'{x:.1f} FM' for x in rr.uniform(88,108,40)]
        def f(u):
            tu=u<1.5; LC.data.size=.021 if u<1.5 else .0185; LC.data.body='98.4 FM' if u<.35 else SEQ[int(u*12)%40] if u<1.35 else ('14.10.1998' if u>1.5 else '--.-'); fl=1+.5*jit(u,4,14)*(u<1.6)+.9*math.exp(-abs(u-1.55)*9); dim(fl); r=ss(5.4,6.3,u); H.set(u,hide=True,head=(20,0,26),**{'reach.L':((lp(-.15,.105,r),-.435+.10*(1-r),1.235),(.5,.3,-.8),(.42,-.9,.12),(0,0,-1),(40,20))}); k=ss(0,6.8,u); aim(lv((.10,.05,1.13),(.055,-.10,1.05),k),(.005,-.46,.925),.07-.05*k); return dict(fog=(.04,.07,.13),dens=.03,start=3,rain=.5,far=1.4,vig=.7)
    if n=='09b':
        s=V9_(); e,wet=cabin(); dark(e); H=Rohan(e); spill(e,1.6); gl=area((.0,-.44,1.02),(-.34,.0,1.45),(.15,1,.72),1.5,.10); area((.3,-.9,1.6),(-.34,.0,1.45),(1,.76,.5),3.0,.15); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),30,.4); lights0(); cam(50,4); 
        def f(u):
            tk=talk('r9',u); off=ss(1.45,1.5,u); dim(1-.92*off,[gl]); H.set(u,head=(14-10*ss(1.5,2.0,u),0,16-14*ss(1.5,2.0,u)),neck=(4,0,4),face=dict(eyebrows_LR_inner_up=.3,eyebrows_LR_down=1.0,eyebrows_LR_up=.1,eye_left_opened_up=.5,eye_right_opened_up=.5,mouth_retraction=.1),mouth=.05+.6*tk,blink=blk(u,.2,1.8),gaze=(6,8*(1-off))); aim(lv((-.02,-.86,1.36),(-.06,-.80,1.39),u/2.2),(-.35,.0,1.425),-.03,focus=(-.36,-.07,1.45)); return dict(fog=(.03,.055,.10),dens=.03,start=3,rain=0,vig=.7)
    if n=='10':   # one shot; every stroke of the wiper changes something
        s=V9_(amb=(.07,.12,.24)); z=road(74,near=[(-3.0,5.2,.32),(3.2,7.4,.28),(-3.3,10.5,.26)],ferns=100,y=(-14,46)); e,wet=cabin(aim=((-.10,.10,1.45),(0,1.2,1.25))); dark(e); dr_=drops(wet,e,1500); C=flip(e); M={}
        for nm,P in(('far',{**STAND,'head':(10,-10,0),'neck01':(6,0,0)}),('near',{**STAND,'head':(4,-20,0),'neck01':(6,0,0),'reach.R':((-.20,-.42,1.30),(-.6,.3,-.8),(.1,-.75,.55),(.0,-1,.1),(12,10)),'reach.L':((.20,-.42,1.26),(.6,.3,-.8),(-.1,-.75,.55),(.0,-1,.1),(12,10))})): a=set(bpy.data.objects); m=meera(P); nr_=nm=='near'; m.face(eyebrows_LR_inner_up=1.1,eye_left_opened_up=1.2 if nr_ else .7,eye_right_opened_up=1.2 if nr_ else .7,mouth_open=.75 if nr_ else .2); big_eyes(m,1.10); M[nm]=(m,[o for o in set(bpy.data.objects)-a])
        yF,yN=8.4,2.50; M['far'][0].root.location=(.20,yF,z(.20,yF)); M['near'][0].root.location=(.10,yN,z(.10,yN)); area((2.6,12,3.4),(0,yF,1.2),(.40,.70,1),300,.8); area((-2.4,12,3.0),(0,yF,1.2),(.40,.70,1),240,.8); nl=[area((2.4,6.2,3.2),(0,yN,1.2),(.40,.70,1),220,.8),area((-2.2,6.2,3.0),(0,yN,1.2),(.40,.70,1),180,.8),area((.3,2.0,1.05),(.1,yN,1.5),(1,.84,.62),34,.25)]
        with Since(e): heads(e,800,12); area(C(-1.6,.1,1.6),C(-.2,-.6,1.2),(.40,.62,1),8,.4)
        spill(e,1.2); lights0(); cam(30); P0=.9; T=[2.7,3.6,4.5]   # blade passes the middle: far, near (brake), gone
        def f(u):
            y=-7.0+2.6*u if u<3.7 else 2.62-7.0+(9.62-0)*0+0; y=min(-7+2.0*u,0) if u<3.62 else 0; y=-7.2+2.0*min(u,3.6) if u<3.6 else 0.0; sp=(u-3.6); y=y if u<3.6 else 0; stp=u>=3.6; br=ss(3.6,3.72,u)*(1-ss(4.0,4.5,u)); rk=math.exp(-max(0,u-4.1)*4)*math.sin(max(0,u-4.1)*12)*(u>4.1); e.location=(0,y,.010*jit(u,3,9)*(not stp)); e.rotation_euler=(R(-1.8)*br+R(.7)*rk,0,math.pi); bpy.context.view_layer.update(); ph_=(u%P0)/P0; per=P0; wipe_(-40+88*(.5-.5*math.cos(2*math.pi*(u-0.0)/(2*P0))))
            fa=T[0]<=u<T[1]; ne=T[1]<=u<T[2]; [setattr(o,'hide_render',not fa) for o in M['far'][1]]; [setattr(o,'hide_render',not ne) for o in M['near'][1]]; dim(1 if ne else 0,nl); lk=ss(4.9,8.8,u); sk=.012*br; aim(C(-.10+.03*lk+sk*jit(u,1,16),.10-.20*br-.05*lk,1.45),C(lp(-.09,.10*math.sin((u-4.9)*1.5),lk),-3,1.24+.05*ne-.15*br),-.05*ne+.015*jit(u,2,2)); yy=yN if ne else yF; g_=[(*P_((.15,yy+2,1.2)),.24,(1,.80,.52),1.0)] if (fa or ne) else [(*P_((.3,16,1.2)),.24,(1,.80,.52),.6)]; return dict(fog=(.055,.10,.17),dens=.085,start=3.6,low=.05,seed=2,rain=1.2 if u<4.5 else .6,far=2.2,vig=.5,glows=g_)
    if n in('11a','11c'):   # Meera at the window
        s=V9_(); e,wet=cabin(); m=meera({**STAND,'reach.R':((-.16,-.27,1.42),(-.6,.4,-.7),(.05,-.15,1),(0,-1,.05),(4,6)),'reach.L':((.17,-.30,1.24),(.6,.3,-.8),(-.2,-.45,.8),(-.1,1,.1),(30,20)),'head':(6,8,8),'neck01':(4,0,0)}); big_eyes(m,1.08); m.root.rotation_euler=(0,0,R(90)); m.root.location=(-1.06,-.12,-.14); bpy.context.view_layer.update(); H_=(m.root.matrix_world@m.B['head'].head).copy(); g=m.palmpt('L'); pp=photo(None,(g.x+.06,g.y+.0,g.z+.075),(0,R(4),R(90)),'/home/claude/h3d/signs/torn.png',(.13,.165)); pp.parent=m.root; pp.matrix_parent_inverse=m.root.matrix_world.inverted()
        gl=glassm(.07); o=meshob('sg',[(-.735,-.56,1.12),(-.735,.24,1.12),(-.690,.24,1.66),(-.690,-.56,1.66)],[(0,1,2,3)],gl,None,smooth=False); o.visible_shadow=False; wetglass(lambda u,v:((-.735+.045*v,-.56+.80*u,1.12+.54*v),(1,0,.08)),800,5)
        area((-.35,-.5,1.3),(-1.05,-.12,H_.z),(.65,.90,1),7,.25); area((-.4,.1,1.05),(-1.0,-.12,1.35),(1,.74,.48),3.0,.12); area((-2.2,.9,2.4),(-1.1,-.1,1.5),(.42,.72,1),130,.6); area((-2.2,-1.3,2.2),(-1.1,-.1,1.5),(.42,.72,1),110,.6); lights0(); cam(35)
        def f(u):
            if n=='11a':
                tk=talk('m11',u); a=ss(.0,1.5,u); m.root.location=(lp(-1.34,-1.06,a),-.12,-.14); m.rot('head',6+2*jit(u,1),8+3*jit(u,2),8+4*jit(u,3)); ghostface(m,u,dict(eyebrows_LR_inner_up=1.2,eye_left_opened_up=.9,eye_right_opened_up=.9,mouth_depression=.5),blink=blk(u,1.2),mouth=.10+.45*tk); k=u/5.8; de=lp(1.05,.26,a); fx=0
            else:
                a=ss(.5,.9,u); fe=ss(.9,1.4,u); b=ss(1.7,3.0,u); m.root.location=(-1.06-.55*b,-.12-.04*b,-.14); m.rot('head',6-8*fe+2*jit(u,1)*(1+3*fe),8,8-14*a); ghostface(m,u,dict(eyebrows_LR_inner_up=1.5,eyebrows_LR_up=.9*fe,eye_left_opened_up=.9+1.0*fe,eye_right_opened_up=.9+1.0*fe,mouth_depression=.8,mouth_retraction=.5*fe),mouth=.10+.45*fe,gaze=(-20*a,0)); k=1-.4*b; de=.26+1.7*b
            aim(lv((-.02,-.06,1.40),(-.10,-.07,1.41),k),(-1.06,-.12,H_.z-.03),-.04+.03*k); return dict(fog=(.07,.12,.18),dens=de,start=1.25 if n=='11a' else 1.25-.35*ss(1.8,3,u),low=.1,rain=.9,far=.8,vig=.65)
    if n in('11b','12a'):   # Rohan, close
        s=V9_(); e,wet=cabin(); dark(e); H=Rohan(e); spill(e,1.8); area((-.90,-.5,1.45),(-.36,.0,1.46),(.60,.86,1),12,.18); area((.1,-.55,1.62),(-.34,0,1.5),(1,.76,.48),3.2,.10); area((.5,.9,1.6),(-.3,.1,1.5),(.40,.68,1),16,.3); lights0(); cam(50,4)
        def f(u):
            k=u/DUR[n]
            if n=='11b': tk=talk('r11',u); H.set(u,breath=2.5,head=(-5+1.2*jit(u,7,9),0,-42),neck=(-3,0,-14),face=dict(eyebrows_LR_up=.9,eye_left_opened_up=1.8,eye_right_opened_up=1.8),mouth=.12+.42*tk,blink=blk(u,1.5)); aim(lv((-.93,-.66,1.45),(-.90,-.60,1.46),k),(-.36,.0,1.435),.03,focus=(-.36,-.08,1.45))
            else: t=ss(.9,1.9,u); H.set(u,breath=1.6,head=(-2,0,lp(-30,4,t)),neck=(0,0,lp(-10,2,t)),face=dict(eyebrows_LR_inner_up=1.4,mouth_open=.14),mouth=.14,blink=blk(u,.7,2.2),gaze=(10*ss(1.7,2.3,u),-9*ss(1.7,2.3,u))); aim(lv((-.27,-.92,1.44),(-.31,-.76,1.46),k),(-.36,.0,1.45),-.02,focus=(-.36,-.08,1.45))
            return dict(fog=(.03,.055,.10),dens=.03,start=3,rain=.35,far=1.0,vig=.7)
    if n=='12b':   # only in the mirror
        s=V9_(); c0=V((-.16,-.04,1.485)); e,wet=cabin(aim=(c0,(.06,1.18,1.20))); MR=[o for o in e.children if o.type=='EMPTY' and abs(o.location.y+.50)<.01 and abs(o.location.z-1.565)<.01][0]; q1=MR.rotation_euler.to_quaternion(); q0=Quaternion((0,0,1),R(16))@q1; MR.rotation_mode='QUATERNION'; dark(e); drops(wet,e,1000,lambda u,v:v<.35); H=Rohan(e)
        BL=[o for o in e.children if o is not MR and o.type in('MESH','CURVE') and (o.name.startswith(('tube','lathe','Tube')) or True) and o.parent is e]; ch=empty(e,(0,-.49,1.53)); bpy.context.view_layer.update()
        for o in BL:
            c=sum((o.matrix_world@V(b_) for b_ in o.bound_box),V())/8 if hasattr(o,'bound_box') else V(o.location)
            if abs(c.x)<.06 and abs(c.y+.485)<.035 and 1.30<c.z<1.50: M_=o.matrix_world.copy(); o.parent=ch; o.matrix_parent_inverse=ch.matrix_world.inverted()
        spill(e,1.4); area((.30,.62,1.60),(.0,1.2,1.1),(.42,.64,1),9,.15); area((-.15,.50,1.55),(.0,1.2,1.1),(1,.75,.5),2,.1); area((-.05,-.12,1.45),(0,-.5,1.52),(1,.88,.74),.8,.10); area((.8,-1.6,1.6),(0,-.5,1.5),(.40,.62,1),12,.5); nogloss(); lights0(); cam(52)
        def f(u):
            r=ss(.2,1.5,u)*.7+ss(2.2,2.9,u)*.3; tn=ss(3.0,4.4,u); aw=ss(5.0,5.9,u); t=.010*jit(u,5,7); MR.rotation_quaternion=q0.slerp(q1,tn); ch.rotation_euler=(R(5)*math.sin(u*5.2)*ss(3.4,4.4,u),R(9)*math.sin(u*4.4)*ss(3.4,4.4,u),0); H.set(u,hide=True,head=(30,0,40),**{'reach.L':((lp(.64,.455,r)+.26*aw+t,-.555+.10*aw,lp(1.36,1.710,r)-.45*aw+t*.6),(.6,.3,-.8),(-.10,-.42,.90),(.05,-1,-.3),(16,10))}); k=ss(0,6.8,u); aim(c0+V((.0,-.10*k,.02*k)),(.00,-.50,1.540-.012*k),.04-.03*k); return dict(fog=(.04,.07,.13),dens=.03,start=3,rain=.7,far=1.2,vig=.75,sat=1.05)
    if n=='13':   # one shot, no cut: relief, five fingers, the answer
        s=V9_(amb_e=.85); e,wet=cabin(); drops(wet,e,1300,lambda u,v:WIPE(u,v) or (.38<u<.72 and v<.95)); H=Rohan(e); a0=set(bpy.data.objects); k=saaya2({},arms=False); k.root.scale=(.95,)*3; KO=[o for o in set(bpy.data.objects)-a0]; KP={'spine03':(10,0,0),'spine02':(10,0,0),'spine01':(8,0,0),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0)}
        bend(k,{**KP,'neck01':(6,-16,0),'head':(-22,-20,10)}); seat(k,e,(.065,.42,1.44)); L0=k.root.location.copy(); spill(e,3.0); area((-1.7,-.6,1.6),(-.36,.1,1.4),(.38,.62,1),34,.4); area((.9,-2.4,1.5),(-.3,.1,1.40),(1,.74,.46),24,.4); KL=[area((.60,1.10,1.62),(-.1,.4,1.5),(.40,.62,1),8,.12),area((.10,.02,1.15),(.06,.40,1.50),(1,.74,.55),6.0,.08)]; tu=[]
        nr=V((0,-.555,-.48)).normalized(); fq=lambda u,v:V((-.70+1.40*u,-1.035+.48*v,1.10+.555*v))+V((0,.555,-.48)).normalized()*-.012; c=(.575,.40); HP=[]
        def bl_(cu,cv,a,b,rot=0,m_=64):
            g_=lambda t:(1+.10*mnoise.noise(V((math.cos(t)*1.7+cu*31,math.sin(t)*1.7,cv*17)))+.05*mnoise.noise(V((math.cos(t)*5,math.sin(t)*5+cu*50,2)))); w_=lambda t:(1+.16*math.sin(t)) if a>.02 else 1   # palms are wider under the fingers, edges are never clean
            return [(cu+a*g_(t)*w_(t)*math.cos(t)*math.cos(rot)-b*g_(t)*math.sin(t)*math.sin(rot),cv+(a*g_(t)*math.cos(t)*math.sin(rot)+b*g_(t)*math.sin(t)*math.cos(rot))*1.9) for t in [2*math.pi*i/m_ for i in range(m_)]]
        for i,(cu,cv,a,b,ro) in enumerate(((c[0],c[1],.027,.021,0),(c[0]-.040,c[1]+.012,.0068,.020,.95),(c[0]-.027,c[1]+.080,.0062,.025,.22),(c[0]-.009,c[1]+.103,.0066,.030,.06),(c[0]+.010,c[1]+.101,.0066,.029,-.08),(c[0]+.028,c[1]+.078,.0058,.022,-.26))):
            mm=bpy.data.materials.new(f'beam_hp{i}'); mm.use_nodes=True; N_=mm.node_tree.nodes; N_.clear(); L_=mm.node_tree.links; ou=N_.new('ShaderNodeOutputMaterial'); em=N_.new('ShaderNodeEmission'); em.inputs[0].default_value=(.55,.72,.85,1); tr=N_.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.8,.8,.8,1); ad=N_.new('ShaderNodeAddShader'); L_.new(em.outputs[0],ad.inputs[0]); L_.new(tr.outputs[0],ad.inputs[1]); L_.new(ad.outputs[0],ou.inputs[0]); al=em.inputs[1]; al.default_value=0; P=[fq(*x) for x in bl_(cu,cv,a,b,ro)]; o=meshob('hp',P,[tuple(range(len(P)))],mm,e,smooth=False); o.visible_shadow=False; HP.append((o,al))
        lights0(); cam(39,5.6)
        def f(u):
            tk=talk('r13',u); la=ss(1.3,2.0,u)*(1-ss(6.4,7.4,u)); fz=ss(7.9,8.5,u); ex=ss(.2,1.3,u)*(1-ss(1.3,1.8,u)); H.set(u,breath=lp(2.2,.2,fz),head=(lp(-6,-2,fz)+5*ex+4*la*math.sin(u*6)*.3,0,lp(4,2,fz)),neck=(-2+3*ex,0,1),face=dict(mouth_corner_puller=.9*la,eyebrows_LR_inner_up=lp(1.0,1.5,fz),eyebrows_LR_up=.9*fz,eye_left_opened_up=lp(.2,1.9,fz),eye_right_opened_up=lp(.2,1.9,fz),mouth_retraction=.3,mouth_depression=.5*fz,mouth_open=.1),mouth=.06+.10*ex+.55*tk+.20*la*(u<6)+.14*fz,blink=max(blk(u,.5,3.0,5.9,7.2),.35*la),gaze=(16*ss(9.2,9.5,u)*(1-0),0))
            [setattr(o,'hide_render',True) for o,_ in HP]; fp=[ss(5.42+.26*a,5.56+.26*a,u) for a in range(5)]; pp_=ss(6.9,7.15,u); QU=lambda:[P_(e.matrix_world@fq(a,b)) for a,b in((.486,.600),(.614,.600),(.614,.262),(.486,.262))]
            ey=ss(8.7,9.1,u); fc=ss(9.3,10.4,u); on=u>8.9; [setattr(o,'hide_render',not on) for o in KO]; dim(1,KL); dim(.10*ey+.0,[KL[0]]) if False else None; ou=ss(8.40,8.52,u)*(1-ss(9.55,10.3,u)); ou=ou*(1 if u>8.95 or int(u*12)%2 else .55); dim(1-.86*ou); KL[0].data.energy=8*fc; KL[1].data.energy=6.0*fc; rs=ss(8.6,10.2,u); tl_=ss(9.8,11.2,u); lean_=ss(11.0,12.6,u)
            if on: bend(k,{**KP,'neck01':(6,-16*tl_,0),'head':(-22+3*jit(u,4),-20*tl_-4*lean_,10-4*lean_)}); k.root.location=L0+V((.085*lean_,-.12*lean_,-.05*(1-rs)))
            z_=ss(8.0,12.9,u); aim(lv((.13,-1.34,1.44),(.165,-1.24,1.445),z_),(-.125+.012*z_,.0,1.375+.02*z_),-.05,focus=lv((-.36,0,1.45),(.03,.33,1.47),.8*ss(9.6,10.8,u))); bpy.context.view_layer.update(); bk=1-ss(12.85,12.95,u); return dict(fog=(.030,.055,.10),dens=.03,start=3,rain=.55,seed=8,vig=.65,grade=(bk,)*3,hand=(QU(),fp,pp_,ss(7.2,10.5,u),.52*(1-.85*ss(8.6,9.3,u))) if u>5.4 else None,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.012+.012*(1-fc),(1,.02,.01),2.4*ey*(1-.7*fc)) for sd in 'LR'] if on else [])
    return f
def HL(p,qu,fp,pp,dr,al): import handprint as hp; I=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB); H_,W_=I.shape[:2]; cv2.imwrite(p,cv2.cvtColor(hp.lay(I,[(x*W_,y*H_) for x,y in qu],hp.mask(fp,pp,dr),al),cv2.COLOR_RGB2BGR))
def dofk():
    if not FST[0]: return None
    d=CAMO.data; F=d.dof.focus_distance; L=d.lens/1000; return (F,min(60,L*L/(FST[0]*max(.05,F-L))/.036*1920))
if __name__=='__main__':
    CW=int(sys.argv[2]); spp_=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else '/home/claude/h3d/f1'
    for n in sys.argv[1].split(','):
        N=round(DUR[n]*FPS)+(n!='T'); os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(N) if sel=='all' else [min(N-1,int(float(x)*FPS)) for x in sel.split(',')]; fr=[i for i in fr if sel!='all' or not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        t=time.time(); f=build(n); f(0); prep(); s.render.use_persistent_data=True; s.cycles.seed=0; s.cycles.denoising_quality='BALANCED'
        for o in bpy.data.objects:
            if o.type=='MESH': o.shadow_terminator_geometry_offset=.15; o.shadow_terminator_shading_offset=.10
        print('BUILT',n,round(time.time()-t),flush=True)
        for i in fr:
            t=time.time(); k=f(i/FPS); bpy.context.view_layer.update(); p=f'{out}/{n}/_{i:04d}'; I,nn,D,Z,hm,T=shots(p,CW,spp_,1080,5); k['dof']=dofk(); hd=k.pop('hand',None); ink(lift(I,nn,D),nn,D,Z,p+'_t.png',rseed=i,**k); hd and HL(p+'_t.png',*hd); os.replace(p+'_t.png',f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
