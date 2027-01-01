"""Milestone 44, Part 3 "1998 Ki Diary Aur No Service". film31.py <shots> <W> <spp> [secs|all] [outdir] -> f3/<shot>/%04d.png"""
import os
src30=open('/home/claude/h3d/film30.py').read().replace('from edit30 import','from edit31 import').replace('h3d/vo2/{i}.wav','h3d/vo3/{i}.wav').replace("'/home/claude/h3d/f2'","'/home/claude/h3d/f3'")
exec(src30[:src30.index('\ndef build(n):')])
_talk=talk; _cam=cam
def cam(*a): _cam(*a); CAMO.data.clip_start=.02; return CAMO
def talk(i,u): return _talk(i,u) if os.path.exists(f'/home/claude/h3d/vo3/{i}.wav') else 0
SG='/home/claude/h3d/signs/'
# --- papers, phone, diary
def imat(n,emit=0,rough=.6,alpha=False,tint=1):
    m,N,L,q=newmat('pic'+n); i=N.new('ShaderNodeTexImage'); i.image=img(SG+n+'.png'); L.new(i.outputs[0],q.inputs['Base Color']); q.inputs['Roughness'].default_value=rough
    if alpha: L.new(i.outputs[1],q.inputs['Alpha'])
    if emit: L.new(i.outputs[0],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=emit
    return m
def grid(n,m,par,nx=10,ny=2):   # a sheet with uv, shaped later
    V_=[(x/nx,y/ny,0) for y in range(ny+1) for x in range(nx+1)]; F=[(y*(nx+1)+x,y*(nx+1)+x+1,(y+1)*(nx+1)+x+1,(y+1)*(nx+1)+x) for y in range(ny) for x in range(nx)]; o=meshob(n,V_,F,m,par); u=o.data.uv_layers.new(name='uv'); u.data.foreach_set('uv',[c for f in F for i in f for c in V_[i][:2]]); o['g']=[c for v in V_ for c in v[:2]]; return o
def shape(o,fn):
    g=np.array(o['g']).reshape(-1,2); o.data.vertices.foreach_set('co',np.array([fn(a,b) for a,b in g],np.float32).ravel()); o.data.update()
def flat(par,n,w,h,p=(0,0,0),rot=(0,0,0),**k): o=grid('pic',imat(n,**k),par,2,2); shape(o,lambda a,b:((a-.5)*w,(b-.5)*h,0)); o.location=p; o.rotation_euler=rot; return o
class Phone:   # lies in its own xy plane, screen up (+z), top = +y
    def __init__(s_,scr=('scr0','scra','scrb'),emit=2.4):
        s_.e=empty(None,(0,0,0)); box((0,0,-.0045),(.076,.158,.0085),mat('phb',(.012,.013,.016),.25,coat=1),s_.e,.0035); s_.s=[flat(s_.e,n,.070,.147,(0,0,.0004),emit=emit,rough=.2) for n in scr]; s_.k=flat(s_.e,'scr0',.070,.147,(0,0,.0003),rough=.1); s_.k.data.materials.clear(); s_.k.data.materials.append(mat('phk',(.004,.004,.006),.06,coat=1)); s_.l=area((0,0,.02),(0,0,1),(.62,.80,1),1.5,.07); s_.l.parent=s_.e
    def show(s_,i,lv_=1.0,base=1.5):   # i<0: dark
        for j,o in enumerate(s_.s): o.hide_render=(j!=i)
        for o in s_.s: [setattr(q.inputs['Emission Strength'],'default_value',2.4*lv_) for q in o.data.materials[0].node_tree.nodes if q.type=='BSDF_PRINCIPLED']
        s_.l.data.energy=base*lv_ if i>=0 else 0
PW,PH_=.150,.210
class Diary:   # open book: spine along y at x=0, pages to both sides, top = +y
    def __init__(s_,L='dia1',R_='dia2',turn=None,back=None):
        s_.e=empty(None,(0,0,0)); lt=paint('lthr',(.15,.055,.028),(.05,.02,.012),.55,wet=.2); [box((sx*(PW/2+.006),0,.004),(PW+.018,PH_+.016,.006),lt,s_.e,.003) for sx in(-1,1)]; tube([(0,-PH_/2-.008,.004),(0,PH_/2+.008,.004)],.009,lt,s_.e)
        ed=mat('edge',(.55,.46,.30),.9); s_.z=lambda x:.010+.016*math.sin(min(1,x/PW)*math.pi*.86+.25)
        for sx in(-1,1):
            n=10; pr=[(sx*PW*i/n,s_.z(PW*i/n)-.001) for i in range(n+1)]; vv=[(x,y,z_) for y in(-PH_/2,PH_/2) for x,z_ in pr]+[(x,y,.006) for y in(-PH_/2,PH_/2) for x,_ in pr]; m_=n+1
            meshob('blk',vv,[(i,i+1,i+1+2*m_,i+2*m_) for i in range(n)]+[(m_+i,m_+i+1,m_+i+1+2*m_,m_+i+2*m_) for i in range(n)]+[(n,n+m_,n+3*m_,n+2*m_)],ed,s_.e,smooth=False)
        s_.p={}
        for sx,n in((-1,L),(1,R_)): o=grid('page',imat(n,rough=.75),s_.e,12,2); shape(o,lambda a,b,sx=sx:((sx*PW*(a if sx>0 else 1-a)),(b-.5)*PH_,s_.z(PW*(a if sx>0 else 1-a)))); s_.p[sx]=o
        s_.t=[]
        for n,fl in((turn,0),(back,1)):
            if n: o=grid('page',imat(n,rough=.75),s_.e,14,2); s_.t.append((o,fl))
        s_.turn(0)
    def turn(s_,k):   # 0: the loose page lies right, 1: it lies left
        for o,fl in s_.t:
            def fn(a,b):
                r=PW*(a if not fl else 1-a); th=math.pi*k; bend_=.9*math.sin(math.pi*k); t=th+bend_*(.5-r/PW)*(1 if k<.98 else 0); x=r*math.cos(t); z_=r*math.sin(t); return (x,(b-.5)*PH_+.004*math.sin(math.pi*k)*(b-.5),z_+s_.z(r)*(1-math.sin(math.pi*k)*.6)+(.0016 if not fl else .0010)+(.0008*(k>.5) if fl else 0))
            shape(o,fn)
# --- the store room under the stairs
def cover(p,yaw,kind='chair',seed=0,sc=1):   # furniture under an old sheet
    rr=np.random.default_rng(seed); m=fabric('sheet',(.42,.40,.35),weave=300,rough=.95,sheen=.1,nstr=.4); pr={'chair':[(1.02,.02,.20,.17),(1.00,.12,.24,.17),(.80,.22,.25,.14),(.56,.24,.26,.02),(.50,.26,.29,0),(.25,.30,.33,0),(.0,.35,.38,0)],'tall':[(1.62,.02,.02,0),(1.58,.22,.18,0),(1.2,.27,.23,0),(.6,.32,.28,0),(.0,.38,.34,0)],'table':[(.80,.02,.02,0),(.79,.42,.28,0),(.70,.47,.33,0),(.35,.50,.37,0),(0,.56,.43,0)]}[kind]
    n=72; V_=[]; ph0=rr.uniform(0,6.28,5)
    for k,(z_,a,b,oy) in enumerate(pr):
        f=1-z_/pr[0][0]
        for i in range(n): t=2*math.pi*i/n; c_,s__=math.cos(t),math.sin(t); q=1+.10*f*(math.sin(7*t+ph0[0])+.6*math.sin(12*t+ph0[1]))+.05*f*math.sin(3*t+ph0[2]); V_.append((a*q*math.copysign(abs(c_)**.62,c_)*sc,(oy+b*q*math.copysign(abs(s__)**.62,s__))*sc,z_*sc+(.012*math.sin(5*t+ph0[3]) if 0<k<len(pr)-1 else 0)))
    F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)]+[tuple(range(n))[::-1]]; o=meshob('cover',V_,F,m,None,sub=1); o.location=p; o.rotation_euler=(0,0,R(yaw)); return o
def bag(p,yaw,col,i):   # an old canvas rucksack with a name tag
    e=empty(None,p,(0,0,R(yaw))); m=fabric('bg%d'%i,col,weave=260,rough=.95,sheen=.05,nstr=.6); lt=paint('lthr',(.15,.055,.028),(.05,.02,.012),.55,wet=.2); br=mat('brs2',(.45,.32,.12),.35,metal=1)
    b=box((0,0,.23),(.34,.20,.44),m,e,.075,seg=6); box((0,-.115,.17),(.25,.09,.22),m,e,.035,seg=5); fl_=box((0,-.035,.43),(.35,.27,.075),m,e,.035,seg=5); [box((sx*.085,-.168,.31),(.022,.008,.24),lt,e,.002) for sx in(-1,1)]; [box((sx*.085,-.174,.245),(.030,.006,.024),br,e,.002) for sx in(-1,1)]; tube([(-.05,.02,.46),(-.03,.02,.51),(.03,.02,.51),(.05,.02,.46)],.010,lt,e); r_=tube([(-.19,-.02,.50),(.19,-.02,.50)],.048,fabric('rl%d'%i,tuple(c*.6 for c in col),weave=200),e)
    t=flat(e,f'tag{i}',.150,.086,(.0,-.186,.115),(R(86),0,R((-4,5,-3,4,-6)[i])),rough=.8); return e
def store(ajar=9,desk=True,gap=60):   # x -1.7..1.7, y -1.9..1.9; the door is in the wall y=-1.9
    fl=acg('WoodFloor041',sc=.7,tint=(.34,.25,.19),wet=.15); wl=ph('brown_planks_04',1,sc=.6,tint=(.46,.34,.26),wet=.05,bump=1.3); dk=paint('beam',(.08,.045,.026),(.03,.02,.013),.6,wet=.1)
    box((0,0,-.05),(3.6,4.0,.1),fl,None,0); [box((sx*1.75,0,1.2),(.1,4,2.5),wl,None,0) for sx in(-1,1)]; box((0,1.95,1.2),(3.6,.1,2.5),wl,None,0); cl=box((0,0,2.32),(3.7,4.1,.08),wl,None,0); cl.rotation_euler=(0,R(-7),0); [setattr(box((0,y,2.24),(3.7,.12,.14),dk,None,.01),'rotation_euler',(0,R(-7),0)) for y in(-1.2,0,1.2)]
    dx=.55; [box((x,-1.95,1.2),(w_,.1,2.5),wl,None,0) for x,w_ in((-.70,1.72),(1.42,.96))]; box((dx,-1.95,2.02),(.80,.1,.90),wl,None,0)
    D_=door2((dx,-1.93,0),180); D_.scale=(.72,1,.72); lf=[o for o in D_.children if o.type=='EMPTY'][0]; lf.rotation_euler=(0,0,R(-ajar))
    g=[area((dx-.10,-3.1,.9),(dx-.1,0,.3),(1,.55,.25),gap,.35)]; box((dx,-3.6,1.2),(3,.05,2.5),mat('hallg',(.10,.045,.018),1,emit=.25),None,0)
    if desk:
        wd=ph('brown_planks_04',1,sc=1.4,wet=.1,tint=(.50,.33,.22),bump=1.2); box((-.12,-.42,.865),(1.05,.52,.05),wd,None,.008); [box((-.12+sx*.46,-.42+sy*.20,.42),(.06,.06,.84),wd,None,.006) for sx in(-1,1) for sy in(-1,1)]; box((-.12,-.63,.77),(.95,.03,.14),wd,None,.005)
        rg=paint('reg',(.09,.13,.10),(.03,.03,.02),.7); q=box((-.50,-.40,.915),(.24,.32,.05),rg,None,.006); q.rotation_euler=(0,0,R(12)); q=box((-.49,-.41,.955),(.20,.28,.03),paint('reg2',(.20,.06,.04),(.05,.03,.02),.7),None,.005); q.rotation_euler=(0,0,R(-6)); lantern(None,(.29,-.33,.89),(0,0,.4),e=0,on=False)
    return dict(door=lf,gap=g,fl=fl,dk=dk)
DZ=.8915   # top of the desk
def tor(o,p,t): o.location=V(p); o.rotation_euler=(V(p)-V(t)).to_track_quat('Z','Y').to_euler()
def torch(e=60,ang=50): o=spot((0,0,1),(0,1,1),(1,.93,.80),e,ang,.02,.55); return o
def holdL(z_=1.20,y=-.30,x=.10): return ((x,y,z_),(.8,.4,-.6),(-.28,-.62,.72),(-.75,.55,.25),(50,34))
def dustfall(n=70,seed=3,area_=((-.25,.25),(-.62,-.10)),z0=2.15,z1=.90,k_=1):
    rr=np.random.default_rng(seed); m=mat('dustp',(.75,.62,.46),.9,emit=.25); O_=[]
    for i in range(n): o=box((0,0,0),(1,1,1),m,None,0); r=rr.uniform(.0012,.0042)*k_; o.scale=(r,r*rr.uniform(.4,1),r*rr.uniform(.3,1.2)); o.rotation_euler=tuple(rr.uniform(0,3,3)); o['a']=[rr.uniform(*area_[0]),rr.uniform(*area_[1]),rr.uniform(0,1),rr.uniform(.8,1.3)]; O_.append(o)
    def st(u,hits):
        for o in O_:
            x,y,q,v=o['a']; h_=hits[int(q*997)%len(hits)]; t=u-h_-q*.25; o.hide_render=t<0; o.location=(x+.03*math.sin(t*3+q*9),y+.02*math.sin(t*2+q*7),max(z1,z0-(v*t*.75+.45*t*t)))
    return st
_bn=[0]
def blot(x,y,a,b,m,rot=0,z_=.004): _bn[0]=(_bn[0]+1)%9; z_=z_+.00035*_bn[0]; return meshob('wp',[(x+a*math.cos(t)*math.cos(rot)-b*math.sin(t)*math.sin(rot),y+a*math.cos(t)*math.sin(rot)+b*math.sin(t)*math.cos(rot),z_) for t in [2*math.pi*i/26 for i in range(26)]],[tuple(range(26))],m,None,smooth=False)
def footpr(x,y,rot,m,z_=.004,k=1.0):   # one long bare foot, toes towards +y turned by rot
    c_,s__=math.cos(rot),math.sin(rot); q=lambda a,b:(x+(a*c_-b*s__)*k,y+(a*s__+b*c_)*k); f=lambda a,b,ra,rb:blot(*q(a,b),ra*k,rb*k,m,rot,z_)
    return [f(0,0,.050,.085),f(-.008,-.13,.030,.10),f(0,-.25,.036,.05)]+[f(-.045+.0225*t,.135+.018*math.sin(t*.8),.0095,.040) for t in range(5)]
# --- the five of 1998
def kabir(pose=STAND): h,H,C=base('kabir',brow=None,gender=1,age=.53,muscle=.62,weight=.56,height=.62,race=(.80,.03,.17),tint=(.55,.385,.29),skin='skin_young_caucasian_male2.jpg',extra={'chin/chin-width-incr':.6,'head/head-square':.5}); short(H,top=.045,side=.02,mess=.3); brows(H,n=1900,thick=1.4,rad=.00007); beard(H,17000,.010,dens=1,rad=.00006); shade(h,H,[(h.sc,.85),(h.bm,.65)]); h.wear('outfits','male_casualsuit01',bright=.8); h.wear('shoes','shoes02',bright=.6); h.done(); bend(h,pose); upd(); return h
def aman(pose=STAND): h,H,C=base('aman',brow=None,gender=1,age=.5,muscle=.45,weight=.74,height=.42,race=(.80,.05,.15),tint=(.64,.47,.365),skin='skin_young_caucasian_male.jpg',extra={'head/head-round':.7}); short(H,top=.075,side=.035,mess=.9,seed=9); brows(H,n=1500,thick=1.2,rad=.00006); shade(h,H,[(h.sc,.85)]); h.wear('outfits','male_casualsuit01',bright=.9,dye=(.42,.20,.12)); h.wear('shoes','shoes01',bright=.6); h.done(); bend(h,pose); upd(); return h
def neha(pose=STAND): h,H,C=base('neha',brow=None,gender=0,age=.5,muscle=.42,weight=.46,height=.46,race=(.80,.05,.15),tint=(.66,.48,.38),skin='skin_young_caucasian_female.jpg',extra={'eyes/*-eye-scale-incr':.5,'mouth/mouth-lowerlip-volume-incr':.3}); longhair(H,L=.22,part=.006,n=1300,seed=12,curl=.05); brows(H,n=1000,thick=.8); shade(h,H,[(h.sc,.9)]); kn=C.J('lowerleg01.L____head')[2]; ka=C.obj('kameez',*C.kurta(kn+.06,ease=.022,flare=.34,vneck=.05,sleeve=.55,sl_ease=.016,pleat=.010),fabric('kan',(.035,.12,.16),(.45,.40,.28),'check',weave=300)); sa=C.obj('salwar',*C.pants(wide=.018,narrow=.012,ankle=.06),fabric('san',(.42,.38,.30))); h.done(); dress(h,[[(ka,dict(shrink=-.04,bend=.08)),(sa,dict(shrink=-.05,bend=.08,pin=pinz(sa,.05,.02)))]],pose); upd(); return h
HAP=dict(mouth_corner_puller=.9,mouth_open=.10,mouth_retraction=.25,eyebrows_LR_up=.25)
def gang(six=False):
    AR={'upperarm01.L':(4,46,0),'upperarm01.R':(4,-46,0),'lowerarm01.L':(-8,4,-10),'lowerarm01.R':(-8,-4,10)}
    z=woods(road=lambda y:(0,3.2),n=50,clear=1.6,seed=9,y=(-6,24),keep=lambda x,y:not(-6.8<x<6.8 and 2<y<18) or abs(x)>5,ferns=30); bungalow((0,6.4,z(0,6)-.05),0,lit=(0,1,2)); G=[]
    arm=lambda sx:{'upperarm01.L':(6,30 if sx!=1 else 34,0)}
    for mk,x,y,yaw in((lambda:suraj(ghost=False,pose=AR),-.74,.10,8),(lambda:meera(ghost=False,photo=False,pose=AR),-.38,-.16,4),(lambda:kabir(AR),.0,.16,0),(lambda:neha(AR),.38,-.14,-5),(lambda:aman(AR),.76,.08,-9)): h=mk(); place(h,(x,y,z(x,y)),yaw); big_eyes(h,1.06); h.face(**HAP); G.append(h)
    if six: h=suraj(ghost=False,pose=AR); place(h,(.31,.52,z(.31,.52)+.12),-3); big_eyes(h,1.08); h.face(**{**SM,'eye_left_opened_up':1.5,'eye_right_opened_up':1.5}); h.rot('head',4,-9,0); G.append(h)
    area((-3.2,-4.0,3.2),(0,0,1.4),(1,.74,.46),520,1.2); area((3.0,-3.4,2.4),(0,0,1.3),(1,.80,.58),200,1.2); area((0,3.4,3.4),(0,0,1.6),(.55,.72,1),260,1.5); area((0,1.5,6),(0,6,3),(.45,.62,1),700,3); return G,z
def build(n):
    global s
    HUD[0]=None; SUB[0]=None; WND.clear()
    if n in('01a','01b','10'):   # black; a phone wakes up on the floor
        s=V9_(amb=(.05,.07,.11),amb_e=.10 if n!='01a' else .55); S_=store(ajar=0,desk=n!='01a',gap=0); P=Phone(); M=None
        if n=='01a': cover((-.62,1.05,0),20,'chair',3); cover((.75,1.3,0),-15,'tall',5); P.e.location=(.05,.0,.0095); P.e.rotation_euler=(0,0,R(14)); area((.9,.75,.20),(.05,0,0),(.45,.66,1),5,.25); area((-1.1,.5,.16),(.0,.0,0),(1,.50,.22),3.0,.2); lights0(); cam(30,3.0)
        else: M=Man(); lights0(); cam(50,2.6)
        def f(u):
            if n=='10': P.show(-1); aim((0,-1,1.5),(0,0,1.5)); return dict(IN,glows=[],grade=(0,)*3)
            on=ss(-.08,.04,u) if n=='01a' else 1; fl_=on*(1+.03*jit(u,4,9)); bz=(u<1.5 or 2.1<u<3.7) if n=='01a' else False; P.show(1 if on>0 else -1,fl_,16.0 if n=='01a' else 5.0)
            if n=='01a':
                P.e.rotation_euler=(0,0,R(14+4*ss(0,1.5,u)+(.8*math.sin(u*150) if bz else 0))); P.e.location=(.05+.012*ss(0,1.5,u)+(.0012*math.sin(u*170) if bz else 0),.0,.0095); a=ss(-.5,3.2,u)
                aim(lv((-.12,-.34,.085),(.05,-.115,.215),a)+hh(u,.0015),lv((.05,.06,.012),(.062,.020,.0),a),.10-.10*a,focus=(.05,0,.01),lens=lp(34,40,a)); return dict(IN,fog=(.02,.03,.05),dens=.05,start=1.0,glows=[(*P_((.05,0,.02)),.45,(.45,.68,1),.35*fl_)] if on>0 else [],vig=.8)
            M.set(u,breath=2.4,head=(16-3*ss(1.6,2.4,u),0,4*math.sin(u*1.1)),neck=(12,0,0),face=dict(eye_left_opened_up=1.0+.7*ss(1.4,1.8,u),eye_right_opened_up=1.0+.7*ss(1.4,1.8,u)),mouth=.12+.08*jit(u,6,2),blink=blk(u,.9,2.9),gaze=(0,-14),**{'reach.L':holdL(1.24,-.30,.06)}); M.at((0,0,0),0); g=M.h.palmpt('L'); P.e.location=(.02,-.40,1.24); P.e.rotation_euler=(R(40),0,R(180)); upd(); h=head_(M.h); a=ss(-.3,3.7,u); aim(lv((-.22,-1.02,1.40),(-.06,-.66,1.46),a)+hh(u,.004),lv((h.x,h.y,h.z-.02),(h.x+.01,h.y,h.z+.02),a),.05-.08*a,focus=(h.x,h.y-.09,h.z+.02),lens=lp(40,46,a)); return dict(IN,fog=(.03,.045,.07),dens=.03,start=2,glows=[],vig=.8)
    if n=='02a':   # the camera lies where it fell; he goes back to the window
        s=V9_(amb=(.05,.08,.14),amb_e=.5); room(); M=Man(); dc=dslr(None,(-.50,.55,.046),(0,0,R(155))); ck=[o for o in bpy.data.objects if o.type=='EMPTY' and o.parent is None and abs(o.location.x-.02)<.01 and abs(o.location.z-1.95)<.01][0]; pn=pendulum(ck)
        area((-1.15,4.8,2.6),(-.9,1.6,.6),(.45,.70,1),420,.8); area((-1.6,.2,1.9),(-1.0,2.4,1.4),(1,.62,.34),16,.4); area((.6,.2,1.2),(-.5,.6,0),(1,.66,.40),14,.4); lights0(); cam(26,4)
        def f(u):
            fl=flash(u,2.5,2.72); dim(1); dim(1+3*fl,list(LG)[:1]); pn.rotation_euler=(0,R(9)*math.sin(math.pi*u),0); w_=ss(.0,.4,u)*(1-ss(1.7,2.2,u)); y=lp(1.55,2.48,ss(0,2.1,u)); p=u*2*math.pi*.8; M.set(u,breath=1.8,head=(lp(0,20,ss(2.0,2.8,u)),0,0),neck=(lp(0,12,ss(2,2.8,u)),0,0),**{'spine01':(3+10*ss(2,2.8,u),0,2*math.sin(p)*w_),'upperleg01.L':(-14*math.sin(p)*w_,0,0),'upperleg01.R':(14*math.sin(p)*w_,0,0)}); M.at((-1.10,y,.015*abs(math.sin(p))*w_),180); a=ss(.2,3.8,u)
            aim(lv((-.30,-.12,.11),(-.72,.36,.52),a)+hh(u,.003),lv((-.70,1.1,.52),(-1.08,2.4,1.36),a),.09-.08*a,focus=lv((-.50,.55,.05),(-1.1,y,1.4),ss(.9,2.0,u)),lens=lp(21,30,a)); return dict(IN,fog=(.05,.075,.12),glows=[],grade=(1.12+.8*fl,)*3)
    if n=='02b':   # from above: the rain hits bare wood; and Kaka points up here
        s=V9_(amb=(.07,.12,.24),amb_e=1.1); z,c,t,k=yard(house=False,oy=16,kp={'spine01':(4,0,0)}); wt=mat('beam_dr',(.75,.88,1),.3,emit=1.5); rr=np.random.default_rng(5); SP=[]
        for j in range(5):
            V_,F=[],[]
            for q in range(170):
                a_,b_=rr.uniform(-.21,.21),rr.uniform(-.20,.20); p=c.matrix_world@(V((a_,b_,.476)) if q<130 else V((a_*.9,.235,1.03))); d=V((rr.normal(0,.5),rr.normal(0,.5),rr.uniform(.6,1.2))).normalized(); l=rr.uniform(.006,.022); r_=.0011; bb=len(V_); q_=d.orthogonal().normalized()*r_; u_=d.cross(q_).normalized()*r_; o_=d*rr.uniform(0,.03); V_+=[p+o_+q_,p+o_+u_,p+o_-q_,p+o_-u_,p+o_+d*l]; F+=[(bb,bb+1,bb+4),(bb+1,bb+2,bb+4),(bb+2,bb+3,bb+4),(bb+3,bb,bb+4)]
            SP.append(meshob('spl',V_,F,wt,None,smooth=False))
        flutter(k); area((-2.6,13.4,3.4),(0,16,.9),(.42,.70,1),420,.9); area((2.8,14.6,2.6),(.6,16,.6),(.55,.78,1),420,.8); area((0,18.6,3.0),(0,16,.9),(.55,.72,1),120,.8); kf=area((-.7,18.0,1.4),(-.5,16,1.4),(1,.72,.45),40,.3); lights0(); cam(44)
        def f(u):
            wind(u,.5); [setattr(o,'hide_render',i!=int(u*12)%5) for i,o in enumerate(SP)]; tK=ss(2.4,3.1,u); r=ss(3.0,4.1,u); fl=flash(u,3.55,3.75); bend(k,{**STAND,'spine01':(4,0,0),'reach.R':(C0((-.24,-.10,.86),(-.36,-.42,1.62),r),(-.8,.5,-.5),C0((0,-.2,-1),(-.25,-.72,.62),r),(0,.3,-1),(lp(30,18,r),20)),'neck01':(lp(4,-8,tK),0,34*tK),'head':(lp(6,-20,tK),0,44*tK)}); [k.curl(f'finger{q}-{j}.R',lp(20,78,r)) for q in(3,4,5) for j in(1,2,3)]; FACE(k,u,SMk(1.1),blink=0,mouth=.24); a=ss(-.2,2.6,u); b=ss(2.5,5.2,u)
            aim(lv(lv((.42,20.6,4.1),(.30,18.7,2.30),a),(-.22,19.3,2.75),b)+hh(u,.006,.9),lv(lv((.05,15.95,.70),(.58,16.0,.55),a),(-.46,15.98,1.28),b),.06-.09*b,lens=lp(lp(33,46,a),58,b)); return dict(RAIN,dens=.04,start=6.0,seed=9,fog=(.055+.08*fl,.10+.1*fl,.17+.12*fl),glows=[(*P_((-.02,16.42,z(0,16)+.13)),.14,(1,.60,.26),1.0)],grade=(1+.7*fl,)*3)
    if n in('03a','03b','07a'):   # the hall: down the stairs; the prints; and then the prints on the stairs
        s=V9_(amb=(.03,.04,.065),amb_e=.38); hall(fp=-.75,firee=120); box((0,-3.4,1.5),(8,.1,3.4),mat('hbk',(.02,.014,.010),1),None,0); wm=mat('wetp2',(.010,.006,.005),.03,coat=1); wl=ph('brown_planks_04',1,sc=.6,tint=(.50,.37,.28),wet=.05,bump=1.2)
        meshob('side',[(2.02,2.25,0),(2.02,-1.25,0),(2.02,-1.25,2.42),(2.02,1.98,.10)],[(0,1,2,3)],wl,None,smooth=False); D_=door2((1.985,-.62,0),-90); D_.scale=(.70,.8,.70); lf=[o for o in D_.children if o.type=='EMPTY'][0]; box((2.0,-.62,.74),(.02,.66,1.46),mat('blk0',(.001,.001,.001),1),None,0)
        fo=area((-.75,2.0,.8),(1.5,-.4,.7),(1,.52,.22),120 if n!='07a' else 260,.8); up=area((2.6,-2.6,3.4),(2.6,.4,1.2),(.42,.64,1),70,.6); PR=[]
        if n=='03a': M=Man(); tr=torch(120,46); P=Phone(('scr0',)); P.show(-1); area((1.2,2.4,1.8),(2.6,.6,1.6),(1,.62,.34),46,.6); area((3.0,-1.6,3.2),(2.6,.6,1.8),(.45,.68,1),60,.3)
        if n=='03b':
            tr=torch(170,54); path=[(-1.30,-2.35),(-.95,-2.10),(-.62,-1.78),(-.22,-1.58),(.16,-1.30),(.55,-1.12),(.92,-.92),(1.30,-.80),(1.62,-.66)]
            for i,(x,y) in enumerate(path): d=V((path[min(i+1,8)][0]-path[max(i-1,0)][0],path[min(i+1,8)][1]-path[max(i-1,0)][1],0)).normalized(); sd=(-1)**i*.10; footpr(x-d.y*sd,y+d.x*sd,math.atan2(-d.x,d.y),wm,.004,.86)
            rr=np.random.default_rng(3); [blot(rr.uniform(-1.4,1.7),rr.uniform(-2.3,-.4),rr.uniform(.006,.022),rr.uniform(.006,.02),wm) for _ in range(50)]
        if n=='07a':
            for i in range(9,-1,-1): PR.append(footpr(2.58+(-1)**i*.13,1.9-.27*i+.20,math.pi+.10*(-1)**i,wm,.10+.20*i+.027,.98))
            if 1: area((2.2,2.6,2.8),(2.6,.9,.8),(.62,.76,1),60,.5); area((1.2,2.9,1.6),(2.6,1.6,.5),(1,.62,.34),40,.5)
            for q,(x,y) in enumerate(((2.45,2.55),(2.15,2.75))): PR.append(footpr(x,y,math.pi/2*(.35+.4*q),wm,.004,.9))
            sm_=bpy.data.materials.new('beam_sh'); sm_.use_nodes=True; nn_=sm_.node_tree.nodes; nn_.clear(); oo=nn_.new('ShaderNodeOutputMaterial'); em=nn_.new('ShaderNodeEmission'); em.inputs[0].default_value=(.004,.002,.002,1); tr_=nn_.new('ShaderNodeBsdfTransparent'); mx=nn_.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.88; lk=sm_.node_tree.links; lk.new(tr_.outputs[0],mx.inputs[1]); lk.new(em.outputs[0],mx.inputs[2]); lk.new(mx.outputs[0],oo.inputs[0]); sh_=empty(None,(3.135,0,0),(0,0,R(90))); hf=[(.05,1.90),(.05,1.80),(.10,1.73),(.25,1.63),(.31,1.35),(.36,1.02),(.40,.72),(.46,.50),(.41,.56),(.43,.38),(.375,.52),(.36,.36),(.335,.54),(.30,.44),(.315,.72),(.27,1.02),(.21,1.32),(.17,1.05),(.18,.75),(.15,.40),(.12,.0)]
            for _ in range(2): hf=[hf[0]]+[q for a,b in zip(hf,hf[1:]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]+[hf[-1]]
            hd_=[(.020+.115*math.cos(t)*(1-.22*(math.sin(t)<0)*abs(math.sin(t))),2.02+.20*math.sin(t)) for t in [math.radians(-62+304*i/40) for i in range(41)]]; bod=hd_[::-1][:0]+[(-x,z_) for x,z_ in hf[::-1]]+hd_[::-1]+hf; meshob('shd',[(x,0,z_) for x,z_ in bod],[tuple(range(len(bod)))],sm_,sh_,smooth=False)
        lights0(); cam(28,3.6)
        def f(u):
            fk=1+.13*jit(u,9,5); dim(fk,[fo]); g=[(*P_((-.75,2.9,.4)),.26,(1,.45,.12),.6*fk)]
            if n=='03a':
                k=u*1.55; st=k%1; i=9.2-k; yy=1.9-.27*i+.12; zz=.13+.20*(9.2-math.floor(k)-ss(.35,.95,st)); q=ss(0,1,st); L_=math.floor(k)%2; sw=math.sin(math.pi*q); M.set(u,breath=1.4,head=(14,0,10*math.sin(u*1.3)),neck=(8,0,0),mouth=.10,blink=blk(u,1.6,3.4),**{'reach.L':((.16,-.40,1.18),(.8,.4,-.6),(-.05,-1,-.10),(-1,0,.2),(46,26)),'reach.R':((-.42,-.18,.98),(-.8,.5,-.2),(-.1,-.9,-.4),(0,0,-1),(26,10)),('upperleg01.L' if L_ else 'upperleg01.R'):(-34*sw-8,0,0),('lowerleg01.L' if L_ else 'lowerleg01.R'):(46*sw,0,0)}); M.at((2.60,yy,zz),180); h=M.h.palmpt('L'); P.e.location=h+V((-.01,.03,.01)); P.e.rotation_euler=(R(90),0,0); tg=V((1.6+.7*math.sin(u*1.1),3.0,.35)); tor(tr,h+V((0,.07,.03)),tg); a=ss(-.2,4.6,u); hz=head_(M.h)
                aim(lv((1.02,2.55,.34),(1.34,2.72,.86),a)+hh(u,.004),lv((2.6,.0,2.35),(hz.x,hz.y,hz.z-.10),ss(.0,2.6,u)),.08-.06*a,focus=(hz.x,hz.y,hz.z),lens=lp(24,31,a)); return dict(IN,fog=(.04,.045,.06),dens=.05,start=1.8,glows=g+[(*P_(h+V((0,.07,.03))),.13,(1,.93,.80),1.3)])
            if n=='03b': a=ss(-.2,3.9,u); b=ss(2.4,4.6,u); c_=lv((-1.75,-2.75,.80),(-.10,-1.62,1.02),a)+hh(u,.010*(1-b)+.004,1.8); T_=lv(lv((-1.0,-2.1,0),(1.30,-.80,0),a),(1.98,-.62,.80),b); lf.rotation_euler=(0,0,R(8+20*ss(3.2,4.6,u))); tor(tr,c_+V((.14,-.02,-.12)),T_+V((.05*jit(u,2),.05*jit(u,3),0))); aim(c_,T_,.04-.05*a,focus=T_,lens=lp(28,33,a)); return dict(IN,fog=(.03,.035,.05),dens=.05,start=2.2,glows=[],vig=.75)
            ST=[.25+.42*i for i in range(10)]+[4.45,4.75]; [setattr(o,'hide_render',u<ST[i]) for i,gp in enumerate(PR) for o in gp]; k=sum(ss(t-.18,t+.10,u) for t in ST[:10]); i=10-k; sh_.location=(3.135,1.9-.27*i+.45,.16+.20*i-.095*i); sh_.rotation_euler=(0,0,R(90)); sh_.scale=(1.55,1,.68+.02*math.sin(u*7)); a=ss(.2,4.8,u)
            aim(lv((2.02,2.72,1.78),(1.62,3.02,1.02),a)+hh(u,.004),lv((2.72,.55,1.16),(2.74,1.45,.62),a),-.07+.05*a,focus=(2.6,1.9-.27*i+.2,.2+.2*i),lens=lp(27,25,a)); return dict(IN,fog=(.04,.04,.05),dens=.04,start=2.5,glows=g,vig=.7)
    if n=='04a':   # the little door opens, seen from the dark
        s=V9_(amb=(.03,.045,.08),amb_e=.30); S_=store(ajar=0,desk=False,gap=150); cover((-.80,-.05,0),35,'chair',3); cover((1.18,.55,0),-20,'tall',5); M=Man(); tr=torch(110,50); P=Phone(('scr0',)); P.show(-1); area((-.3,-.2,1.5),(.55,-1.7,1.2),(1,.72,.46),16,.4); area((.9,-.9,2.1),(.55,-1.7,1.3),(.45,.66,1),10,.3); lights0(); cam(26,3.6)
        def f(u):
            op=ss(.4,2.0,u); S_['door'].rotation_euler=(0,0,R(-78*op)); y=lp(-3.0,-1.62,ss(1.2,3.8,u)); p=u*2*math.pi*.75; w_=ss(1.2,1.5,u)*(1-ss(3.4,3.8,u)); M.set(u,breath=1.6,head=(12,0,16*math.sin(u*1.4)),neck=(12,0,0),mouth=.12,blink=blk(u,2.2),**{'spine01':(26,0,2*math.sin(p)*w_),'spine02':(16,0,0),'reach.L':((.14,-.58,.98),(.8,.4,-.6),(-.05,-1,-.05),(-1,0,.2),(46,26))}); M.at((.55,y,-.02),180); h=M.h.palmpt('L'); P.e.location=h+V((-.01,.03,.01)); P.e.rotation_euler=(R(90),0,0); a=ss(-.2,4.4,u); c_=lv((.10,1.35,.62),(-.28,1.62,.98),a); T_=lv(lv((1.4,.8,.8),(-.8,.2,.6),ss(1.4,2.8,u)),c_+V((.5,0,.1)),ss(2.9,3.6,u)); tor(tr,h+V((0,.07,.03)),T_)
            aim(c_+hh(u,.003),lv((.55,-1.9,.75),(.45,-1.6,1.10),a),.08-.07*a,focus=(.55,max(y,-2.2),1.2),lens=lp(28,42,a)); return dict(IN,fog=(.045,.04,.04),dens=.055,start=1.4,glows=[(*P_(h+V((0,.07,.03))),.075,(1,.93,.80),1.2*op),(*P_((.55,-3.0,.9)),.30,(1,.52,.22),.5*op)],vig=.75)
    if n=='04b':   # five bags, five names
        s=V9_(amb=(.03,.045,.08),amb_e=.32); S_=store(ajar=20,gap=40); wd=ph('brown_planks_04',1,sc=1.4,wet=.1,tint=(.50,.33,.22),bump=1.2); box((-.05,1.62,.40),(3.1,.42,.05),wd,None,.006); [box((x,1.62,.19),(.06,.36,.38),wd,None,.005) for x in(-1.4,0,1.35)]
        for i,(x,c_) in enumerate(zip((-1.22,-.64,-.06,.52,1.10),((.20,.17,.08),(.30,.07,.05),(.07,.12,.17),(.26,.15,.05),(.10,.14,.08)))): bag((x,1.60,.425),(4,-5,3,-4,6)[i],c_,i)
        tr=torch(85,56); lights0(); cam(30,2.6)
        def f(u): a=ss(-.2,4.6,u); x=lp(-1.15,1.05,a); c_=V((x+.12,.62-.10*a,.80))+hh(u,.005); T_=V((x,1.42,.60-.02*a)); tor(tr,c_+V((.16,-.06,-.10)),T_+V((.10+.06*jit(u,2),0,.05*jit(u,3)))); aim(c_,T_,.03*math.sin(u),focus=T_,lens=29); return dict(IN,fog=(.03,.03,.035),dens=.05,start=2,glows=[],vig=.75)
    if n in('05a','06a','08a','09b'):   # the diary, close
        s=V9_(amb=(.03,.045,.08),amb_e=.30); S_=store(ajar=9 if n!='09b' else 0,gap=40 if n!='09b' else 0); Q={'05a':('blank','dia1',None,None),'06a':('dia1','dia2',None,None),'08a':('dia2','dia3','blank','blank'),'09b':('dia2','dia4','dia3','blank')}[n]; B=Diary(*Q); B.e.location=(0,-.40,DZ); B.e.rotation_euler=(0,0,R(176)); M=Man(); tr=torch(15,58); tr.data.shadow_soft_size=.03; P=Phone(('scrb',)); P.show(-1); ph_=None
        if n=='06a': ph_=flat(None,'grp',.118,.150,rough=.35); bd=flat(None,'blank',.126,.158,rough=.5)
        dr=meshob('drp',[(math.cos(t)*.0032,math.sin(t)*.0045,0) for t in [2*math.pi*i/18 for i in range(18)]],[tuple(range(18))],mat('wink',(.004,.004,.008),.02,coat=1),B.e,smooth=False); tl=meshob('drt',[(-.0009,0,0),(.0009,0,0),(.0009,1,0),(-.0009,1,0)],[(0,1,2,3)],mat('wink',(.004,.004,.008),.02,coat=1),B.e,smooth=False); dst=dustfall(90,3,((-.30,.25),(-.62,-.18)),1.14,.90,.36) if n=='08a' else None; lights0(); cam(50,3.4)
        def f(u):
            C=lambda *p:B.e.matrix_world@V(p); M.at((0,.02,0),0); dr.hide_render=tl.hide_render=n!='09b' or u<2.0; sx=.012*jit(u,5,2.5); tor(tr,V((.30+sx,-.42,DZ+.46)),C(.05+.5*sx,.0,0)); g=[]
            RH=lambda x,y,z_,gr=24:((x,y-.02,z_),(-.8,.5,-.3),(.25,-1,-.30),(.1,.25,-1),(gr,14)); hide=dict(hide=False)
            if n=='05a':
                M.set(u,breath=1,**{'reach.R':RH(-.235,-.30-.01*u,DZ+.035)}); a=ss(-.2,4.6,u); aim(lv(C(.03,-.23,.36),C(.078,-.10,.29),a)+hh(u,.0016),lv(C(.045,.02,.0),C(.078,.022-.045*a,.02),a),.12-.10*a,focus=lv(C(.05,.03,.02),C(.08,-.02,.02),a),lens=lp(40,50,a))
            if n=='06a':
                if u==0: [setattr(o,'hide_render',True) for o in [M.h.root]+list(M.h.root.children_recursive)]
                a=ss(.0,.7,u); pz=C(.075,.0,.032); ph_.location=pz; ph_.rotation_euler=(R(3),0,R(181)); bd.location=pz-V((0,0,.0006)); bd.rotation_euler=ph_.rotation_euler; W=lambda x,y:ph_.matrix_world@V((x*.118,y*.150,0)); upd(); M.set(u,breath=1,**{'reach.R':RH(-.235,-.30,DZ+.035)}); b=ss(.5,3.5,u); c=ss(3.9,5.6,u); T_=lv(W(lp(-.34,.36,b),.10),W(.11,.21),c); aim(T_+lv(lv((0,.10,.30),(.0,.045,.175),ss(0,1.2,u)),(.0,.022,.092),c)+hh(u,.0010),T_,.05-.10*c,focus=T_,lens=lp(52,58,c))
            if n=='08a':
                dst(u+.4,(0,.5)); B.turn(ss(.15,.95,u)); M.set(u,breath=1,**{'reach.R':RH(-.22+.10*math.sin(math.pi*ss(.15-.2,.95-.15,u)),-.32,DZ+.035+.05*math.sin(math.pi*ss(.15-.2,.95-.15,u)))}); a=ss(.5,2.8,u); aim(lv(C(.02,-.20,.34),C(.062,-.075,.30),a)+hh(u,.0045,2.2),C(.05+.012*a,.0,.02),.10-.18*a,focus=C(.07,0,.02),lens=lp(40,46,a))
            if n=='09b':
                dim(0,[tr]); k_=1+.05*jit(u,4,9); P.show(0,k_,6); P.e.location=(.24,-.36,DZ+.30); P.e.rotation_euler=(R(180),R(34),0); B.turn(ss(.25,1.25,u)); M.set(u,breath=1,**{'reach.R':RH(-.22+.10*math.sin(math.pi*ss(.25-.2,1.25-.15,u)),-.32,DZ+.035+.05*math.sin(math.pi*ss(.25-.2,1.25-.15,u)))}); q=ss(2.0,5.0,u); y0=-.035; zp=B.z(.118)+.0012; dr.location=(.111,y0-.045*q,zp); tl.location=(.111,y0-.045*q,zp-.0002); tl.scale=(1,max(.0005,.045*q),1); a=ss(.9,5.6,u); aim(lv(C(.01,-.22,.33),C(.074,-.115,.225),a)+hh(u,.0022,1.8),lv(C(.05,.01,.02),C(.063,.004,.02),a),.08-.12*a,focus=lv(C(.07,.02,.02),C(.095,-.01,.02),a),lens=lp(40,50,a))
            return dict(IN,fog=(.02,.022,.03),dens=.02,start=2,glows=g,vig=.7)
    if n in('05b','grp'):   # 1998: five friends
        s=V9_(amb=(.16,.17,.22),amb_e=.9); G,z=gang(n=='grp'); lights0(); cam(40,3.2 if n=='05b' else None)
        def f(u):
            if n=='grp': aim((0,-3.3,1.46),(0,0,1.24),0,lens=31); return dict(fog=(.30,.28,.26),dens=.03,start=5,rain=0,vig=.3,glows=[])
            for i,h in enumerate(G):
                lg=.5+.5*jit(u,20+i,.7); tn=(8,14,-6,-12,-16)[i]*ss(.4+.5*i,1.2+.5*i,u); h.rot('head',3*jit(u,30+i,.9)-3*lg,4*jit(u,40+i,.6),tn+5*jit(u,50+i,.7)); h.face(**{**HAP,'mouth_open':.08+.22*max(0,lg-.4)*(1+.6*math.sin(u*9+i)),'mouth_corner_puller':.7+.4*lg,'eye_left_closure':blk(u,.9+.7*i,3.6+.5*i),'eye_right_closure':blk(u,.9+.7*i,3.6+.5*i)}) if u<5.0 else h.face(**{**HAP,'mouth_corner_puller':lp(.7,-.0,ss(5,6,u)),'mouth_open':.05,'eyebrows_LR_inner_up':ss(5,6,u)})
            a=ss(-.3,5.4,u); b=ss(4.8,8.4,u); dk=ss(5.0,7.4,u); aim(lv(lv((-1.25,-1.45,1.50),(.95,-1.65,1.48),a),(0,-2.7,1.40),b)+hh(u,.006),lv(lv((-.80,0,1.50),(.80,0,1.46),a),(0,0,1.40),b),.03-.05*a,focus=lv((lp(-.85,.85,a),-.05,1.5),(0,0,1.5),b),lens=lp(42,34,b)); return dict(fog=(lp(.30,.10,dk),lp(.26,.14,dk),lp(.22,.22,dk)),dens=lp(.035,.09,dk),start=lp(4,2.2,dk),rain=1.1*dk,far=.4,seed=4,vig=.45+.3*dk,sat=lp(1.05,.75,dk),glows=[(.75,.10,.5,(1,.72,.40),.35*(1-dk))],grade=(lp(1.18,.62,dk),lp(1.0,.68,dk),lp(.76,.86,dk)))
    if n in('06b','07b','08b','09a','09c'):   # he, at the desk
        s=V9_(amb=(.03,.045,.08),amb_e=.30); S_=store(ajar=17 if n=='07b' else 9 if n!='09a' and n!='09c' else 0,gap=900 if n=='07b' else 70 if n not in('09a','09c') else 0); cover((-1.05,1.15,0),30,'chair',3); cover((1.05,1.2,0),-20,'tall',5); B=Diary('dia2','dia3' if n in('08b','09a') else 'dia4' if n=='09c' else 'dia2'); B.e.location=(0,-.40,DZ); B.e.rotation_euler=(0,0,R(176)); M=Man(); tr=torch(13,60); bn=area((.10,-.62,DZ+.16),(0,-.02,1.60),(1,.86,.66),8.5,.18); P=Phone(('scra','scrb')); P.show(-1); rim=area((.9,1.1,2.0),(0,0,1.6),(.42,.62,1),14,.4); dst=dustfall(110,6,((-.45,.45),(-.65,.15)),2.2,.90) if n in('06b',) else None; W2=None
        if n=='07b': sb=[box((.47,-2.35,.95),(.34,.10,1.9),mat('blk0',(.001,.001,.001),1),None,.05)]
        if n=='09c': W2=rohan(cam=False); big_eyes(W2,1.12); pen=tube([(0,0,0),(0,0,.14)],.0042,mat('pen',(.02,.03,.08),.2,coat=1)); bl=area((.36,-.62,DZ+.12),(.34,.0,1.5),(.62,.80,1),6,.12); G2=[W2.root,*W2.root.children_recursive,pen]
        lights0(); cam(44,2.8)
        def f(u):
            M.at((0,.02,0),0); tor(tr,V((.32,-.42,DZ+.44)),(0.03,-.40,DZ)); PG={'reach.R':((-.10,-.36,DZ+.05),(-.8,.5,-.3),(.25,-1,-.3),(.1,.25,-1),(24,14)),'reach.L':((.20,-.20,DZ+.38),(.8,.4,-.5),(-.2,-.8,-.4),(-.9,0,-.3),(46,24)),'spine01':(9,0,0),'spine02':(5,0,0)}
            if n=='06b':   # steps in his own room above
                HT=(1.0,1.75,2.5,3.25); up_=ss(1.1,1.7,u); sh=sum(math.exp(-max(0,u-t)*10)*(u>=t) for t in HT); dst(u,HT); dim(1+.12*jit(u,8,4)-.25*sh,[tr,bn]); M.set(u,breath=2.2,head=(lp(14,-7,up_),0,lp(0,5,up_)+8*ss(2.6,3.2,u)-10*ss(3.4,3.9,u)),neck=(lp(10,-3,up_),0,0),face=dict(eye_left_opened_up=.9+.9*up_,eye_right_opened_up=.9+.9*up_),mouth=.10+.16*up_,blink=blk(u,.6,2.9),gaze=(0,lp(-8,9,up_)),**PG); h=head_(M.h); a=ss(-.2,4.8,u); aim(lv((-.12,-1.32,1.30),(.05,-.90,1.56),a)+hh(u,.004)+V((0,0,.006*sh)),lv((h.x,h.y,h.z-.05),(h.x,h.y,h.z+.05),a),.04-.09*a,focus=(h.x,h.y-.08,h.z),lens=lp(36,40,a)); return dict(IN,fog=(.03,.032,.04),dens=.04,start=1.8,glows=[],vig=.75)
            if n=='07b':   # the strip of light at the door, and then no light
                sx=lp(1.6,0,ss(1.1,2.2,u)); sb[0].location=(.47+sx,-2.35,.95); M.set(u,breath=2.0,head=(lp(8,0,ss(.4,.9,u)),0,-10),neck=(6,0,-6),**PG); dim(lp(1,.6,ss(1.6,2.4,u))*(1+.1*jit(u,8,4)),[tr,bn]); a=ss(-.2,4.0,u); aim(lv((-.98,1.10,1.74),(-.86,.84,1.66),a)+hh(u,.004),lv((.25,-1.2,.95),(.45,-1.9,.75),a),-.04-.05*a,focus=lv((0,0,1.6),(.5,-1.8,.9),ss(.3,1.2,u)),lens=lp(27,33,a)); return dict(IN,fog=(.03,.032,.04),dens=.04,start=1.8,glows=[(*P_((.18,-1.9,.8)),.12,(1,.52,.20),.8*(1-ss(1.4,2.2,u)))],vig=.75,grade=(1+.35*ss(1.6,2.6,u),)*3)
            if n=='08b':   # slam, bolt, dark
                t0=.75; im=ss(t0-.03,t0+.02,u); S_['door'].rotation_euler=(0,0,R(-9*(1-im))); up_=ss(.1,.5,u); q=math.exp(-max(0,u-t0)*5)*(u>=t0); lt=1-ss(1.15,1.2,u) if not(1.32<u<1.42) else .5; dim(lt*(1-.6*q*(jit(u,3,20)>0)),[tr,bn]); dim(1-im,S_['gap']); dim(lt,[rim]); M.set(u,breath=1,head=(lp(18,-2,up_)-6*q,0,10*q),neck=(8,0,0),face=dict(eye_left_opened_up=1.2+.8*up_,eye_right_opened_up=1.2+.8*up_),mouth=.10+.35*q+.15*im,gaze=(0,-4),**PG); h=head_(M.h); a=ss(0,2.2,u); aim(lv((.24,-1.10,1.42),(.14,-.82,1.50),a)+hh(u,.004+.05*q,7),(h.x,h.y,h.z),.03+.10*q*jit(u,9,12),focus=(h.x,h.y-.08,h.z),lens=40); return dict(IN,fog=(.03,.032,.04),dens=.04,start=1.8,glows=[],vig=.8,grade=(1-ss(1.42,1.5,u),)*3)
            if n=='09a':   # over his shoulder: his own name on the screen
                dim(0,[tr,bn]); dim(.25,[rim]); on=ss(.28,.36,u); two=u>=2.9; k_=on*(1+.03*jit(u,4,9)+.35*math.exp(-abs(u-2.95)*9)*(u>2.9)); M.set(u,breath=2.2,head=(20,0,4*math.sin(u)),neck=(12,0,0),mouth=.14,**{'reach.L':((.045,-.358,1.192),(.8,.4,-.6),(-.16,-.68,.71),(-.10,.72,.69),(14,26)),'spine01':(4,0,0)}); P.show((1 if two else 0) if on>0 else -1,k_,1.3); P.e.location=(.012,-.385,1.29); P.e.rotation_euler=(R(46),0,R(177+.6*math.sin(u*170)*(((.3<u<1.0) or (2.9<u<3.5)) and 1))); p=V(P.e.location); a=ss(-.2,5.2,u); aim(lv((-.27,.05,1.86),(-.13,-.13,1.60),a)+hh(u,.004),lv(p+V((-.02,0,.02)),p+V((0,.0,.006)),a),-.05+.07*a,focus=p,lens=lp(38,62,a)); return dict(IN,fog=(.03,.045,.07),dens=.03,start=1.6,glows=[(*P_(p),.34,(.45,.68,1),.35*k_)],vig=.8)
            # 09c: the light dies three times; the third time somebody sits beside him
            lv_=1.0 if u<1.2 else .0 if u<1.38 else .9 if u<2.1 else 0 if u<2.45 else .75 if u<2.62 else 0 if u<2.80 else .62 if u<3.35 else 0; two=u>=2.45; dim(0,[tr]); dim(1.0*lv_,[bn]); bn.data.color=(.55,.76,1); dim(.8*lv_,[rim]); P.show(1 if lv_>0 else -1,lv_,2.0); P.e.location=(.13,-.545,DZ+.010); P.e.rotation_euler=(0,0,R(168)); PG['reach.L']=((.13,-.34,DZ+.05),(.8,.5,-.3),(-.25,-1,-.3),(-.1,.25,-1),(24,14)); bl.data.energy=4.5*lv_*two
            M.set(u,breath=2.6,head=(18-6*ss(.4,1.0,u),0,2),neck=(12,0,0),face=dict(eye_left_opened_up=1.8,eye_right_opened_up=1.8),mouth=.20+.10*jit(u,6,2),blink=blk(u,.5),gaze=(0,-10),**PG)
            for o in G2: o.hide_render=not two
            if two:
                w_=.012*math.sin(u*17); bend(W2,{**STAND,'spine01':(16,0,0),'spine02':(12,0,0),'neck01':(14,0,-6),'head':(lp(14,-4,ss(2.8,3.3,u)),0,lp(-2,-26,ss(2.8,3.3,u))),'reach.R':((-.27+w_,-.42,DZ+.05),(-.8,.4,-.3),(.25,-1,-.30),(.1,.25,-1),(46,30))}); W2.face(**{**SMk(1.25),'eye_left_opened_up':1.2,'eye_right_opened_up':1.2}); place(W2,(.355,.07,0),-6); g=W2.palmpt('R'); pen.location=g+V((-.02,-.05,-.05)); pen.rotation_euler=(R(28),R(-14),0)
            h=head_(M.h); a=ss(0,3.4,u); aim(lv((.02,-1.05,1.42),(.19,-1.24,1.44),ss(1.2,2.6,u))+hh(u,.004),lv((h.x,h.y,h.z-.02),(.18,-.08,1.33),ss(1.2,2.4,u)),.03-.07*a,focus=(h.x,h.y-.09,h.z),lens=lp(46,36,a)); return dict(IN,fog=(.02,.03,.05),dens=.03,start=1.6,glows=[],vig=.85,grade=(1 if lv_>0 else 0,)*3)
    return f
DUR['grp']=.1
exec(src30[src30.index('\ndef hud_draw('):])
