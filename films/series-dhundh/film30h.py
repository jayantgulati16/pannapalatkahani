"""Milestone 44, Part 2. film30.py <shots> <W> <spp> [secs|all] [outdir] -> f2/<shot>/%04d.png + depth and camera for the 24 fps in-betweens (tween.py).
Camera language: every shot moves for a reason (crane, dolly, rack focus, handheld POV, dolly zoom, over the shoulder)."""
src9=open('/home/claude/h3d/film29.py').read().replace('from edit1 import','from edit30 import').replace("h3d/vo/{i}.wav","h3d/vo2/{i}.wav"); exec(src9[:src9.index('def build(n):')])
c2=open('/home/claude/h3d/dcomic2.py').read(); exec(c2[c2.index('SM=dict('):c2.index("\nif w=='01':")])
i9=src9.index('def dofk():'); exec(src9[i9:src9.index('if __name__',i9)])
C0=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b))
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
class Man:   # Rohan on his own feet
    def __init__(s_,k=1.12,cam=False): s_.h=rohan(cam=cam); big_eyes(s_.h,k); s_.k=k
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
def build(n):
    global s
    HUD[0]=None; SUB[0]=None; WND.clear()
    if n in('01a','01b'):   # he pours tea for an empty chair
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); z,c,t,k=yard(cx=.92,kp={'reach.R':((-.06,-.50,1.03),(-.8,.3,-.5),(.92,-.30,-.18),(0,.05,-1),(84,36)),'reach.L':((.24,-.22,.98),(.8,.4,-.4),(-.4,-.8,.2),(-.3,0,-1),(30,16))}); g=k.palmpt('R'); q_=kettle(None,(g.x+.004,g.y,g.z-.080),(0,R(30),0)); upd(); sp_=q_.matrix_world@V((.158,0,-.030)); t.location.x=sp_.x+.040+.09; t.location.y=sp_.y-.04; upd(); zc=z(0,0)+.595; hf=sp_.z-zc; st_=[tube([sp_+V((-.004,0,-.001)),sp_+V((.010,0,-.004)),sp_+V((.022+.001*j,.0006*(j-1),-.13*hf-.004)),sp_+V((.031+.001*j,.001*(j-1),-.36*hf)),V((sp_.x+.036+.001*(j-1),sp_.y+.001*(j-1),zc+.32*hf)),V((sp_.x+.0375+.0015*(j-1),sp_.y,zc))],.0030,mat('teaf',(.34,.13,.035),.06,emit=.12,coat=1),None,rad=[1.35,1.25,1.0,.85,.66+.12*(j%2),.60]) for j in range(3)]; flutter(k); Hh=head_(k).copy(); cp=V((sp_.x+.04,sp_.y,z(0,0)+.60))
        area((-2.6,2.2,3.4),(-.2,0,1.1),(.42,.70,1),420,.9); area((2.6,2.0,3.2),(.4,0,.8),(.42,.70,1),360,.9); lt=area((0,-2.4,1.0),(-.2,0,1.0),(1,.70,.40),26,.5); point((-1.8,7.4,2.0),(1,.55,.22),60,.3); area((0,1.5,6),(0,8,3),(.42,.70,1),900,3); fk=area((.35,-.35,1.15),Hh,(1,.60,.30),7,.12); lights0(); cam(34,2.8); cz=c.rotation_euler.copy(); c0=c.location.copy()
        def f(u):
            wind(u); U=u if n=='01a' else u+3.4; j=int(u*12)%3; [setattr(o,'hide_render',i!=j) for i,o in enumerate(st_)]; dim(1+.14*jit(u,9,5),[lt,fk]); pour=n=='01a' or u<.5
            if not pour: [setattr(o,'hide_render',True) for o in st_]
            la=ss(1.3,2.2,u) if n=='01b' else 0; k.rot('head',4+3*jit(u,1)-7*la+5*la*abs(math.sin(u*9)),0,6*jit(u,3)+(10*ss(2.0,3.0,u) if n=='01a' else 0)); FACE(k,u,SMk(.75+.35*ss(1.8,2.8,u) if n=='01a' else 1.1),blink=blk(u,1.2,3.6),mouth=.22+.35*la*abs(math.sin(u*9)),gaze=(0,-6)); fl=flash(u,3.95,4.2) if n=='01b' else 0
            if n=='01a':   # from the cup, close to the ground, up to his smile
                a=ss(.9,3.2,u); aim(lv(cp+V((.26,-.62,.10)),cp+V((.42,-1.08,-.05)),a)+hh(u,.004),lv(cp+V((-.02,0,.04)),V((lp(cp.x,Hh.x,.62),0,lp(cp.z,Hh.z,.62))),a),.05-.04*a,focus=lv(cp,Hh,ss(1.5,2.3,u)),lens=lp(46,33,a))
            else:   # behind the chair; nobody sits there; then it moves
                a=ss(0,5.0,u); tl=ss(3.95,4.08,u)*math.exp(-max(0,u-4.0)*1.6)*math.cos(max(0,u-4.0)*9); c.rotation_euler=(cz[0]+R(-7)*tl,cz[1],cz[2]+R(2)*ss(4.0,4.2,u)); c.location=c0+V((.02*ss(4.0,4.2,u),0,.028*abs(tl)))
                aim(lv((2.35,.02,1.30),(1.50,-2.35,1.04),a)+hh(u,.006),lv((.0,.02,1.08),(.50,.0,.90),a),-.02+.05*a,focus=lv((.95,0,.9),Hh,ss(.5,1.4,u)*(1-ss(3.5,3.9,u))),lens=lp(34,31,a))
            return dict(RAIN,seed=5,dens=.05 if n=='01a' else .085,start=4.0 if n=='01a' else 3.4,fog=(.055+.10*fl,.10+.13*fl,.17+.16*fl),glows=[(*P_((-.02,-.42,z(0,-.4)+.13)),.20,(1,.60,.26),1.1*(1+.15*jit(u,9,5)))]+([(*P_((-1.8,8.1,1.9)),.10,(1,.55,.20),.8)] if n=='01a' else []),grade=(1+.8*fl,)*3)
    if n in('01c','07'):   # the only lit window
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); rd=lambda y:(.4*math.sin(y*.13+.4),1.3); z=woods(road=rd,n=64,near=[(-2.6,5.4,.32),(2.9,7.0,.28)],clear=1.3,seed=4,y=(3,44),keep=lambda x,y:not(-6.5<x-.6<7.5 and y>13)); bungalow((.4,19,z(.4,19)-.05),R(-6),lit=(1,)); M=Man() if n=='07' else None
        area((-10,9,13),(0,18,4),(.45,.72,1),5200,5); area((8,8,10),(1,18,3),(.40,.70,1),1500,4); wl=point((-1.6,16.6,2.0),(1,.55,.22),70,.3); fo_=[area((-2.0,6.4,3.2),(.2,4.1,1.1),(.42,.70,1),260,.7),area((2.2,5.6,2.8),(.2,4.1,1.1),(1,.72,.45),40,.6)]; lights0(); cam(30)
        def f(u):
            fl=flash(u,.9,1.1) if n=='01c' else flash(u,2.6,2.85); ho=1-.7*(abs(jit(u,12,3))>.62)
            if n=='01c': a=ss(-.4,3.8,u); aim(lv((1.9,3.4,7.4),(.45,7.6,4.3),a),lv((.3,19,2.0),(.3,19,3.2),a),.07-.05*a,lens=28)
            else:   # low behind him, then the crane lifts and he becomes small
                y=3.2+1.75*u+.04*u*u; x=rd(y)[0]+.10*math.sin(u*1.1); p=u*2*math.pi*1.45; b=abs(math.sin(p))*.045; M.set(u,breath=0,head=(4,0,10*math.sin(u*2)),**gait(p,.92)); M.at((x,y,z(x,y)+b),180+4*math.sin(p)); SUB[0]=((x,y,z(x,y)+b),1); a=ss(1.7,6.0,u); c_=V((x-.55*(1-a)-.2,y-2.35-.55*a,lp(.55,3.3,a)+z(x,y-2)))+hh(u,.018*(1-a)+.004,2.4); aim(c_,lv((x+.05,y+1.0,1.25),(.35,19,2.4),a),-.04+.05*a,lens=lp(27,31,a)); [setattr(o,'location',V(o0)+V((x-.2,y-4.1,0))) for o,o0 in zip(fo_,((-2.0,6.4,3.2),(2.2,5.6,2.8)))]
            return dict(RAIN,dens=.045,start=6,low=.12,seed=11,fog=(.055+.12*fl,.10+.15*fl,.17+.18*fl),glows=[(*P_((-1.45,18.6,2.0)),.16,(1,.58,.22),1.1*ho)],grade=(1+1.0*fl,)*3)
    if n=='02a':   # black; breath; the voice at his ear
        s=V9_(amb_e=.55); e,wet=cabin(); drops(wet,e,1300,lambda u,v:.12<u<.62); H=Rohan(e,k=1.10); a0=set(bpy.data.objects); k=saaya2({},arms=False); k.root.scale=(.95,)*3; KO=[o for o in set(bpy.data.objects)-a0]; KP={'spine03':(14,0,0),'spine02':(14,0,0),'spine01':(10,0,0),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0)}; bend(k,{**KP,'neck01':(8,-10,0),'head':(-26,-8,24)}); upd(); seat(k,e,(-.115,.225,1.465)); L0=k.root.location.copy()
        spill(e,3.4); ds=[o for o in bpy.data.objects if o.type=='LIGHT']; area((-1.5,-.7,1.6),(-.36,.1,1.4),(.38,.62,1),22,.3); kl=area((.25,-.30,1.22),(-.08,.12,1.52),(1,.42,.20),2.6,.10); area((.65,.65,1.62),(-.08,.25,1.5),(.40,.62,1),6,.12); lights0(); cam(58,2.8)
        def f(u):
            on=ss(.9,1.0,u)*(.55+.45*(int(u*12)%2 or u>1.35)); dim(1); dim(.04+.96*on,ds); r=ss(1.7,3.2,u); dim(r,[kl]); tk=talk('s2',u); [setattr(o,'hide_render',u<1.6) for o in KO]
            bend(k,{**KP,'neck01':(8,-10+4*jit(u,14),0),'head':(-26+3*jit(u,15,1.6)-3*tk,-8-10*ss(4.2,5.8,u),24+5*jit(u,16,1.3))}); k.root.location=L0+V((.34*(1-r)+.0,.30*(1-r),-.07*(1-r)-.012*tk))
            H.set(u,breath=2.6,head=(-3,0,6),neck=(0,0,2),face=dict(eye_left_opened_up=1.7,eye_right_opened_up=1.7),mouth=.14+.06*math.sin(u*5),blink=blk(u,1.15,4.0),gaze=(16*ss(2.7,3.2,u)*(1-ss(3.9,4.2,u)),0)); a=ss(.8,6.2,u); aim(lv((-.29,-1.02,1.47),(-.215,-.80,1.45),a)+hh(u,.0035),lv((-.35,.03,1.455),(-.225,.05,1.44),ss(1.8,3.4,u)),.06*ss(2,6,u)-.02,focus=lv((-.36,-.07,1.45),(-.13,.12,1.46),ss(4.0,4.6,u)*(1-ss(5.2,5.6,u))),lens=lp(60,52,ss(1.8,3.4,u)))
            ey=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.014,(1,.02,.01),1.0*r) for sd in 'LR'] if u>1.6 else []; return dict(fog=(.03,.05,.09),dens=.03,start=3,rain=.4,far=1.6,vig=.85,glows=ey,grade=(ss(.0,.5,u)*(.42+.58*ss(.9,1.4,u)),)*3)
    if n=='03':   # lights, tree
        s=V9_(amb=(.07,.12,.24)); T_=16.5; z=road(80,near=[(-3.2,8.2,.30),(3.1,12.5,.28),(-3.0,14.6,.3)],y=(-4,46)); bk=scan('knotted_pine_bark',sc=1.1,wet=.5,bright=1.25); trunk(.08,T_,z(.05,T_),.62,9,bk,3,lean=.02); e,wet=cabin(aim=((-.20,.10,1.45),(0,1.2,1.25))); dark(e); drops(wet,e,1500); C=flip(e)
        with Since(e): hl=[spot(C(sx*.49,-2.6,.9),C(sx*.25,-9,1.15),(1,.88,.66),2400,60,.05,.7) for sx in(-1,1)]
        tl=area((-1.2,T_-2.4,3.6),(.05,T_-.4,2.4),(.60,.78,1),130,.5); spill(e,1.2); lights0(); cam(26)
        def f(u):
            on=0 if u<.33 else (1 if u>.42 or int(u*24)%2 else .2); dim(on,hl); dim(on,[tl]); v=8.6; y=v*u; hit=(T_-.62-2.62)/v; y=min(y,T_-.62-2.62); im=ss(hit-.02,hit+.05,u); e.location=(0,y,.02*jit(u,3,14)); SUB[0]=((0,y,.02*jit(u,3,14)),0); e.rotation_euler=(R(-3)*im,0,math.pi); upd(); wipe_(-40+88*(.5-.5*math.cos(2*math.pi*u/1.6))); sh=.012+.10*im*math.exp(-max(0,u-hit)*5); a=ss(.4,hit,u)
            aim(C(-.24+sh*jit(u,1,18),.10-.34*im,1.46+sh*jit(u,2,18)),C(-.12,-3,1.40-.10*im),.02+.16*a,lens=lp(31,21,a)); g=[(*P_((.08,min(T_-.7,y+6),1.3)),.34,(1,.86,.60),.9*on)]; return dict(fog=(.08,.12,.17),dens=.075,start=4.5,low=.05,rain=1.5,far=2.0,seed=3,vig=.6,glows=g,grade=(lp(1,0,ss(hit+.05,hit+.10,u)),)*3)
    if n=='04':   # the crash, and the open back door
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(60,near=[(3.2,8.4,.30),(-3.6,9.2,.28)]); bk=scan('knotted_pine_bark',sc=1.1,wet=.5,bright=1.0); trunk(.30,6.35,z(.3,6.3),.50,10,bk,3,lean=.02); e=car((.05,3.45,z(.05,3.4)),R(176),True); C=lambda *p:e.matrix_world@V(p); upd(); [point(C(sx*.68,2.0,.80),(1,.05,.02),46,.08) for sx in(-1,1)]; a0=set(bpy.data.objects); heads(e,520,2.2); hl=[o for o in set(bpy.data.objects)-a0 if o.type=='LIGHT']
        pc=carpaint('hood',(.30,.028,.018),h_=-.6); dk=mat('dki',(.02,.02,.022),.6); D_=empty(e,(.90,.30,0),(0,0,R(-62))); box((0,.42,.86),(.06,.84,.62),pc,D_,.03); dw=mat('drw',(.70,.68,.64),.35); box((0,.42,1.52),(.045,.84,.05),dw,D_,.012); [box((0,y_,1.34),(.045,.05,.36),dw,D_,.012) for y_ in(.02,.82)]; box((-.03,.42,.88),(.03,.72,.50),dk,D_,.02); vd=mat('void',(.002,.002,.003),1); box((.858,.72,1.06),(.03,.80,.84),vd,e,.03)
        area((-3.2,1.2,3.0),(0,3.4,1.0),(.42,.70,1),420,.8); area((3.0,5.4,3.6),(.2,5,1.4),(.42,.70,1),380,.8); area((-1.6,-.4,1.0),(-.5,3,1),(.9,.8,.7),18,.6); area((-2.4,6.6,2.6),(.2,5.6,1.0),(.55,.75,1),160,.5); lights0(); cam(26)
        def f(u):
            fk=1 if u<.5 else (.25+.75*(jit(u,8,6)>-.1)); dim(fk,hl); D_.rotation_euler=(0,0,R(-60+7*math.sin(u*1.7)*math.exp(-u*.12))); a=ss(.6,5.6,u); m1=ss(0,.5,a*1.0); aim(lv(lv((-1.55,6.35,.95),(-3.7,4.3,1.15),ss(0,.55,a)),(-2.75,.55,1.30),ss(.45,1,a))+hh(u,.006),lv((.12,5.55,1.05),(-.78,3.05,1.08),ss(.15,.85,a)),.03-.05*a,lens=lp(25,29,a)); st=.65+.25*jit(u,6,1.4)
            return dict(fog=(.065,.11,.18),dens=.06,start=4.5,low=.10,rain=1.25,seed=7,glows=[(*P_(C(sx*.68,2.02,.80)),.09,(1,.08,.03),1.5) for sx in(-1,1) if 0<P_(C(sx*.68,2.02,.80))[0]<1.3]+([(*P_((.1,5.45,1.35+.1*jit(u,7,2))),.42,(.75,.85,1),.45*st)] if P_((.1,5.45,1.35))[0]<1.1 else []))
    if n in('05a','05b','05c'):   # he may not turn round
        s=V9_(amb=(.07,.12,.24),amb_e=.9); z=road(90,seed=11,near=[(-2.0,2.6,.26),(2.3,3.4,.30),(-2.6,5.2,.28)],y=(-3,40)); M=Man(cam=n=='05a'); h=M.h; tm=mat('tor',(.03,.03,.034),.35,metal=.6); q_=empty(None,(0,0,0),(R(96),0,R(4))); lathe([(-.10,.019),(.06,.019),(.075,.030),(.10,.031)],tm,q_); lathe([(.099,.027),(.101,0)],mat('tl_',(.9,.95,1),.2,emit=40),q_); dc=dslr(None,(0,0,0),(0,0,R(186))); sp=spot((0,.2,1.6),(-.3,6,1.4),(.85,.92,1),5200,95,.05); sb=area((0,1.2,2.2),(0,-.1,1.6),(.85,.93,1),60,.4)
        lr=[area((.55,-1.0,1.35),(0,-.05,1.55),(1,.84,.68),8,.3),area((-1.8,1.4,2.2),(0,0,1.4),(.42,.70,1),90,.8),area((1.9,1.2,2.0),(0,0,1.3),(.42,.70,1),90,.8)]; l0=[o.location.copy() for o in lr]; K_=None
        if n=='05b': a0=set(bpy.data.objects); K_=saaya2({'neck01':(10,-10,0),'head':(-6,-18,0)},arms=False); place(K_,(.55,4.6,z(.55,4.6)-.1),0); KO=[o for o in set(bpy.data.objects)-a0]
        lights0(); cam(36,2.8)
        def f(u):
            fl=0; g=[]
            if n=='05a':   # he walks into the lens; the second pair of steps stops late
                go=min(u,2.95); y=5.2-1.05*go+.0; w_=1-ss(2.7,3.05,u); p=go*2*math.pi*.85; b=.022*abs(math.sin(p)); lk=ss(3.35,3.8,u); M.set(u,breath=1.8,head=(2+4*lk,0,14*math.sin(go*1.2)*w_),neck=(4,0,0),face=dict(eye_left_opened_up=1.0+.8*lk,eye_right_opened_up=1.0+.8*lk),mouth=.12+.12*lk,blink=blk(u,1.1,2.9),gaze=(-20*lk,0),**{'reach.L':((.17,-.44,1.20+.02*math.sin(p)),(.8,.4,-.6),(-.10,-1,.02),(-.9,.1,-.3),(66,30)),'reach.R':((-.27,-.06-.12*math.sin(p),.98),(-.8,.6,-.2),(0,-.3,-1),(1,0,0),(34,18)),'spine01':(4,0,3*math.sin(p))}); x=.10*math.sin(go*.9); M.at((x,y,z(x,y)+b),2*math.sin(p)); SUB[0]=((x,y,z(x,y)+b),1); c_=V((x+.10,y-1.75+.32*ss(2.9,4.4,u),1.42+z(x,y)))+hh(u,.010*w_+.003,2.0); [setattr(o,'hide_render',True) for o in [dc]+list(dc.children_recursive)]; aim(c_,(x-.02,y,1.53+z(x,y)),.02+.05*lk,focus=(x,y-.08,1.5),lens=lp(39,46,ss(2.9,4.4,u)))
            else:
                y=0; cl=2.15 if n=='05b' else 1.0; up_=ss(.35,1.5,u) if n=='05b' else 1; fl=math.exp(-max(0,u-cl)*9)*(u>=cl); ps=ss(1.5,1.9,u) if n=='05b' else 1; M.set(u,breath=2.4,head=(0+2*fl,0,-8*up_),neck=(6,0,-4*up_),face=dict(eye_left_opened_up=1.6,eye_right_opened_up=1.6),mouth=.18+.10*jit(u,6,2),blink=max(blk(u,.3),.55*fl),gaze=(-22*ps*(1-fl),0),**{'reach.R':(C0((-.20,-.24,1.16),(-.27,-.02,1.56),up_),C0((-.8,.35,-.6),(-.9,.2,-.3),up_),C0((.42,-.55,.70),(.05,.15,1),up_),C0((1,-.2,-.1),(.2,1,.1),up_),(44,18)),'reach.L':((.19,-.40,1.10),(.8,.4,-.6),(-.05,-1,.05),(-.9,.1,-.3),(66,30))}); M.at((0,0,z(0,0)),6); a=ss(0,3.4,u)
                if n=='05b': aim(lv((.24,-1.62,1.30),(.08,-1.16,1.47),a)+hh(u,.005),lv((-.04,0,1.42),(-.09,0,1.56),a),.02+.05*a,focus=(0,-.1,1.6),lens=36)
                else: aim(lv((.03,-.78,1.60),(-.02,-.60,1.62),ss(0,1.6,u))+hh(u,.004),(-.03,0,lp(1.612,1.668,ss(.4,1.5,u))),-.05,focus=(0,-.1,1.62),lens=lp(52,48,ss(.2,1.5,u)))
                if K_: [setattr(o,'hide_render',not(0<=u-cl<.30)) for o in KO]
            gR=h.palmpt('R'); gL=h.palmpt('L'); up2=1 if n!='05a' else 0; U_=up_ if n!='05a' else 0; dc.location=(gR.x+.01,gR.y+lp(-.02,.02,U_),gR.z+.055); dc.rotation_euler=(0,0,R(lp(0,186,U_))); q_.location=gL; upd(); sp.location=(gR.x,gR.y+.12,gR.z+.07); dim(1); dim(9*fl,[sp]); dim(4*fl,[sb]); [setattr(o,'location',l+V((0,y,0))) for o,l in zip(lr,l0)]; sp.data.energy=5200*3*fl
            tp=gL+V((0,-.11,.0)); g=[(*P_(tp),.10,(.85,.93,1),.9)]+([(*P_((gR.x+.03,gR.y+.12,gR.z+.10)),.30,(.85,.93,1),3.2*fl)] if fl>.02 else [])
            return dict(fog=(.065+.16*fl,.11+.18*fl,.18+.2*fl),dens=.10,start=2.0,low=.06,rain=1.2,far=.9 if n!='05c' else .4,seed=8,glows=g,grade=(1+.7*fl,)*3)
    if n in('06a','06b'):   # what the camera saw
        s=V9_(amb=(.06,.10,.20),amb_e=.6); z=road(90,seed=11,near=[(-1.9,3.6,.28),(2.1,4.6,.26)]); far_=n=='06a'; k=saaya2({**(STAND if far_ else {}),'head':(-6,-20,-6),'neck01':(14,-8,0),'spine02':(8,0,0)},arms=far_); hd=head_(k); k.root.location=(V((.10,0,1.66))-hd) if not far_ else V((.62,6.4,z(.62,6.4)))-V((hd.x,hd.y,0)); upd(); c=head_(k)
        if far_: spot((.0,-1.0,1.7),(.2,6,1.5),(.92,.95,1),900,70,.03)
        else: sh=rohan(cam=False); bend(sh,STAND); place(sh,(-.36,-.42,-.02),180); spot((.02,-1.2,1.62),(.10,0,1.66),(.92,.95,1),46,60,.03)
        area((1.7,1.6,2.7),(0,0,1.7),(.42,.70,1),110,.6); area((-1.6,1.3,2.5),(0,0,1.7),(.42,.70,1),70,.6); lights0(); cam(36)
        def f(u):
            zz=ss(.75,.95,u); 
            if far_: aim((.0,-.98,1.60),lv((.06,3,1.55),(.36,6,1.72),zz),-.06,lens=lp(30,62,zz)); hud_='PHOTO 1'
            else: tw=ss(1.05,1.18,u); bend(k,{'spine02':(8,0,0),'neck01':(14+4*tw,-8,0),'head':(-6-6*tw,-20+34*tw,-6)}); q=1+0*u; zz=ss(.0,.10,u); aim((.02*jit(u,1,16)*(1-ss(.1,.6,u)),-.98+.16*ss(1.05,1.9,u),1.60),(.06,0,1.60),-.09,lens=lp(30,37,zz)); hud_='PHOTO 2'
            HUD[0]=hud_; ey=.016 if not far_ else .012; return dict(fog=(.05,.085,.14),dens=.16 if not far_ else .17,start=1.4,rain=1.4,far=.5,seed=6,vig=.8,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),ey,(1,.02,.01),1.3 if not far_ else 2.6) for sd in 'LR'],grade=(ss(-.05,.08,u),)*3)
    if n=='08':   # the door opens before he knocks
        s=V9_(amb=(.03,.035,.05),amb_e=.35); hall(fp=.95,firee=150,stairs=False); wd=ph('mossy_rock',1,sc=.75,wet=.5,tint=(.85,.82,.78),bump=1.6); [box((sx*2.7,-1.35,2.0),(4.2,.30,5),wd,None,.02) for sx in(-1,1)]; box((0,-1.35,3.45),(1.4,.30,2.4),wd,None,.02); fr=paint('fr',(.10,.045,.028),(.03,.025,.02),.6); [box((sx*1.55,-3.0,1.4),(.15,.15,3.2),fr,None,.015) for sx in(-1,1)]; box((0,-3.0,2.75),(5,.14,.18),fr,None,.02); D8=door2((0,-1.28,0),0,0); dl=[o for o in D8.children if o.type=='EMPTY'][0]; dl.location.y=-.02
        h=harikaka({**STAND,'reach.L':((.20,-.38,1.24),(.8,.4,-.6),(.1,-.75,.65),(-1,0,0),(72,30)),'reach.R':((-.20,-.34,1.02),(-.7,.5,-.5),(.3,-.9,.2),(.1,.2,1),(20,8)),'head':(2,6,-4),'neck01':(8,2,0),'spine02':(5,0,0)}); h.face(**SM); teeth(9); big_eyes(h,1.08); place(h,(.03,-.86,0),0); flutter(h,.006); g=h.palmpt('L'); ln=lantern(None,(g.x,g.y-.015,g.z-.01),(0,0,.4),e=11); Hh=head_(h).copy()
        kl=[area((-.45,-2.0,1.05),(0,-.95,Hh.z+.05),(1,.52,.22),9,.25)]+[o for o in ln.children if o.type=='LIGHT']; area((-1.4,-3.6,2.4),(0,-1.1,1.4),(.42,.66,1),60,.6); area((1.2,-3.4,2.8),(0,-1.4,1.8),(.42,.66,1),40,.6); area((-1.0,.6,1.7),(0,-.9,1.5),(1,.42,.14),40,.5); lights0(); cam(27,3.2)
        def f(u):
            wind(u,.1); op=ss(1.5,3.3,u); dl.rotation_euler=(0,0,R(82*op+1.2*math.sin(u*7)*op*(1-op))); lit=ss(2.6,3.4,u)*(1+.08*jit(u,9,6)); dim(lit,kl); tk=talk('k8',u); sw=.05*math.sin(u*2.1); ln.rotation_euler=(sw,sw*.6,.4); h.rot('head',2+3*tk+1.5*jit(u,1),6+4*ss(4.2,5.6,u),-4+3*jit(u,3)); FACE(h,u,SMk(.7+.45*ss(4.9,5.9,u)),blink=blk(u,3.55),mouth=.18+.5*tk); a=ss(0,3.0,u); b=ss(3.3,6.6,u); w_=1-ss(2.6,3.2,u)
            c_=lv(lv((-.25,-6.2,1.46),(-.10,-3.15,1.46),a),(.04,-1.95,1.50),b)+hh(u,.016*w_+.004,2.1); aim(c_,lv((0,-1.2,1.42),(.03,-.95,Hh.z+.02),ss(2.4,4.0,u)),.02*math.sin(u*2.4)*w_-.03*b,focus=lv((0,-1.3,1.4),(Hh.x,Hh.y-.1,Hh.z),ss(2.6,3.4,u)),lens=lp(27,37,b)); lp_=V((g.x,g.y,g.z-.24))
            return dict(fog=(.05,.055,.07),dens=.04,start=2.4,rain=1.1*(1-.7*b),far=.2,seed=4,vig=.7,glows=[(*P_(lp_),.16,(1,.60,.24),1.2*lit)] if u>2.4 else [])
    if n in('09a','09b','09d'):   # two cups
        s=V9_(amb=(.03,.035,.05),amb_e=.35); hall(fp=-.95,firee=170,stairs=False); [frame(None,(1.15+.75*i,3.16,1.75),.42,.52) for i in range(2)]; wd=ph('brown_planks_04',1,sc=1.6,wet=.2,tint=(.55,.36,.25)); box((0,-.30,.74),(1.25,.75,.05),wd,None,.012); [box((sx*.55,-.30+sy*.30,.36),(.07,.07,.72),wd,None,.01) for sx in(-1,1) for sy in(-1,1)]; cup(None,(-.17,-.50,.767),s_=1.25); cup(None,(.19,-.47,.767),s_=1.25); kettle(None,(-.02,-.22,.93),(0,0,R(30)),1.0)
        k=harikaka({**STAND,'reach.L':((.24,-.36,.92),(.8,.4,-.4),(.0,-1,-.1),(0,0,-1),(12,6)),'reach.R':((-.22,-.36,.92),(-.8,.4,-.4),(0,-1,-.1),(0,0,-1),(12,6)),'head':(2,-6,12),'neck01':(10,-2,6),'spine01':(10,0,0),'spine02':(10,0,0)}); k.face(**SM); teeth(9); big_eyes(k,1.08); place(k,(.06,.36,0),0); flutter(k,.004); Hh=head_(k).copy()
        fl_=[area((-.7,-1.0,1.05),(Hh.x,Hh.y,Hh.z+.05),(1,.52,.22),13,.25),area((-1.5,1.7,1.4),(0,.3,1.4),(1,.42,.14),80,.6)]; area((1.7,1.4,2.5),(0,.3,1.4),(.42,.62,1),70,.6); area((.3,-1.5,1.7),(0,-.4,.8),(1,.70,.45),12,.4); lights0(); cam(36,2.8); VO={'09b':'k9','09d':'k9b'}
        def f(u):
            wind(u,.06); dim(1+.10*jit(u,9,5)+.05*jit(u,10,11),fl_); tk=talk(VO[n],u) if n in VO else 0
            if n=='09a':   # one cup, two cups, then who poured them
                a=ss(0,2.4,u); b=ss(2.3,4.4,u); k.rot('head',8-20*b+1.5*jit(u,1),-4,8*(1-b)); FACE(k,u,SMk(.9),blink=blk(u,3.9),mouth=.2,gaze=(0,10*(1-b))); aim(lv(lv((-.62,-1.02,.99),(.36,-1.12,1.05),a),(.05,-1.58,1.44),b)+hh(u,.003),lv(lv((-.17,-.50,.82),(.16,-.46,.82),a),(.03,.20,1.03),b),.05-.03*a,focus=lv(lv((-.17,-.5,.82),(.19,-.47,.82),a),Hh,ss(2.7,3.4,u)),lens=lp(44,31.5,b))
            else:
                if n=='09b': sl=ss(.7,1.5,u); k.rot('head',-14+3*tk+1.5*jit(u,1),-6-3*sl,4+10*sl); FACE(k,u,SMk(lp(.8,1.15,ss(3.4,4.4,u))),blink=blk(u,.5),mouth=.16+.5*tk,gaze=(13*sl,-5-5*sl)); a=ss(0,4.6,u); aim(lv((-.06,-.92,1.42),(-.02,-.60,1.44),a)+hh(u,.003),(Hh.x,Hh.y,Hh.z+.02),.02+.05*a,focus=(Hh.x,Hh.y-.09,Hh.z),lens=46)
                else: lu=ss(.2,.5,u)*(1-ss(1.4,1.9,u)); k.rot('head',-13-7*lu+4*lu*abs(math.sin(u*13))+3*tk,-4,2+4*jit(u,3)); k.root.location.z=.012*lu*abs(math.sin(u*13)); FACE(k,u,SMk(1.05-.75*ss(2.9,3.5,u)),blink=blk(u,.6,2.6),mouth=.18+.45*max(tk,lu*abs(math.sin(u*13)))); a=ss(0,3.6,u); aim(lv((.36,-1.12,1.34),(.28,-1.02,1.38),a)+hh(u,.003),(.04,.25,1.27),-.03,focus=(Hh.x,Hh.y-.09,Hh.z),lens=38)
            return dict(IN,glows=[(*P_((-.95,2.8,.5)),.22,(1,.45,.12),.5*(1+.2*jit(u,9,5)))])
    if n=='09c':   # what stands behind him, out of focus
        s=V9_(amb=(.03,.04,.06),amb_e=.4); fl=acg('WoodFloor041',sc=.7,tint=(.50,.36,.26),wet=.25); wl=ph('brown_planks_04',1,sc=.55,tint=(.62,.44,.32),wet=.1,bump=1.2); box((0,-1.5,-.05),(8,8,.1),fl,None,0); [box((sx*2.7,-3.9,1.6),(3.6,.12,3.4),wl,None,0) for sx in(-1,1)]; box((0,-3.9,2.9),(1.9,.12,1.4),wl,None,0); box((0,-1.5,3.1),(8,8,.1),wl,None,0); box((0,-7,1.6),(6,.02,5),mat('skyb',(.10,.20,.32),.9,emit=.16),None,0); [box((x,-1.5,2.96),(.16,8,.20),wl,None,.02) for x in(-1.6,0,1.6)]
        M=Man(k=1.10); a0=set(bpy.data.objects); k=saaya2({'neck01':(10,-14,0),'head':(-8,-16,0)},arms=False); place(k,(-.62,-2.9,-.05),180); KO=[o for o in set(bpy.data.objects)-a0]; area((.7,.7,1.15),(0,-.8,1.55),(1,.70,.44),13,.25); fk=area((-.9,.5,1.0),(0,-.8,1.5),(1,.56,.26),9,.3); area((-1.4,-2.0,2.2),(0,-.9,1.6),(.42,.62,1),30,.4); area((.5,-3.6,2.2),(-.6,-2.6,1.8),(.42,.62,1),70,.4); area((-1.6,-1.2,1.0),(-.5,-2.2,1.8),(1,.30,.12),16,.3); lights0(); cam(50,3.4)
        def f(u):
            dim(1+.14*jit(u,9,5),[fk]); tk=talk('r9b',u); ap=ss(1.4,2.6,u); M.set(u,breath=1.4,head=(-1+2*tk,0,6*math.sin(u*.9)),neck=(3,0,0),face=dict(eyebrows_LR_inner_up=1.2,eyebrows_LR_up=.3,eye_left_opened_up=.8+.6*ss(3.6,4.2,u),eye_right_opened_up=.8+.6*ss(3.6,4.2,u),mouth_corner_puller=.25*(1-ss(3.4,4.0,u))),mouth=.06+.5*tk,blink=blk(u,.6,3.3),gaze=(-15*ss(3.7,4.3,u),0),**{'reach.R':((-.10,-.32,1.18),(-.8,.35,-.6),(.42,-.55,.50),(.6,.6,-.1),(50,20)),'reach.L':((.12,-.32,1.16),(.8,.35,-.6),(-.42,-.55,.50),(-.6,.6,-.1),(50,20))}); M.at((.06,-.85,-.10),180); bend(k,{'neck01':(10,-14+20*ss(3.2,4.6,u),0),'head':(-8,-16+30*ss(3.2,4.6,u),0)}); upd(); k.root.location+=lv((-.36,-3.5,1.80),(-.16,-2.0,1.70),ss(1.0,4.7,u))-head_(k); hz=head_(M.h); a=ss(0,5,u); aim(lv((-.10,.42,1.50),(-.17,.22,1.52),a)+hh(u,.003),lv((-.02,-.85,hz.z+.02),(.02,-.9,hz.z+.06),a),.03*a,focus=(hz.x,hz.y+.09,hz.z),lens=44)
            return dict(IN,fog=(.03,.045,.07),dens=.05,start=2.0,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.040,(1,.03,.015),1.2*ap) for sd in 'LR'])
    if n=='10':   # two pairs of wet feet, and the second pair is still walking
        s=V9_(amb=(.03,.035,.05),amb_e=.4); hall(fp=-.2,firee=200,stairs=False); wm=mat('wetp',(.010,.010,.012),.03,coat=1); wm2=mat('wetp2',(.012,.006,.005),.03,coat=1); PR=[]
        def bl(x,y,a,b,m,rot=0,z_=.004): P=[(x+a*math.cos(t)*math.cos(rot)-b*math.sin(t)*math.sin(rot),y+a*math.cos(t)*math.sin(rot)+b*math.sin(t)*math.cos(rot),z_) for t in [2*math.pi*i/26 for i in range(26)]]; return meshob('wp',P,[tuple(range(26))],m,None,smooth=False)
        for i in range(6): sx=(-1,1)[i%2]; y=-2.3+.50*i; x=-.36+.10*sx; bl(x,y,.050,.080,wm); bl(x,y-.135,.036,.045,wm)
        for i in range(6): sx=(-1,1)[(i+1)%2]; y=-2.15+.52*i; x=.24+.12*sx; PR.append([bl(x,y,.050,.085,wm2),bl(x-.01*sx,y-.13,.030,.10,wm2),bl(x,y-.25,.036,.05,wm2)]+[bl(x+(-.045+.0225*t),y+.135+.018*math.sin(t*.8),.0095,.040,wm2) for t in range(5)])
        rr=np.random.default_rng(3); [bl(rr.uniform(-.6,.6),rr.uniform(-2.4,.8),rr.uniform(.006,.022),rr.uniform(.006,.02),wm) for _ in range(52)]
        fl_=[area((-.2,1.9,1.1),(0,-.9,0),(1,.55,.24),130,.9),area((0,-.8,2.7),(0,-.9,0),(1,.66,.38),50,.7)]; area((1.5,-2.4,1.6),(0,-1.2,0),(.42,.62,1),30,.5); lights0(); cam(30,4)
        def f(u):
            dim(1+.12*jit(u,9,5),fl_); T3=(2.55,3.15,3.75); [setattr(o,'hide_render',i>=3 and u<T3[i-3]) for i,g in enumerate(PR) for o in g]; a=ss(-.3,4.9,u); aim(lv((-.30,-3.55,.46),(.02,-2.45,1.02),a)+hh(u,.004),lv((-.28,-1.9,.0),(.10,-.55,.0),a),.06-.09*a,focus=lv((-.3,-2.2,0),(.2,-.6,0),a),lens=30); return dict(IN,glows=[(*P_((-.2,2.8,.4)),.30,(1,.45,.12),.7*(1+.2*jit(u,9,5)))])
    if n in('11a','11b'):   # his smile goes out; the shadow keeps it
        s=V9_(amb=(.03,.035,.05),amb_e=.35); fl=acg('WoodFloor041',sc=.7,tint=(.50,.36,.26),wet=.25); wl=ph('brown_planks_04',1,sc=.55,tint=(.70,.50,.36),wet=.1,bump=1.2); dk=paint('beam',(.10,.05,.026),(.03,.02,.013),.55,wet=.2); box((0,1.05,2),(8,.1,8),wl,None,0)
        for i in range(12): box((-1.5+.29*i,.45,-.10+.19*i),(.33,1.15,.05),fl,None,.01); box((-1.5+.29*i-.15,.45,-.20+.19*i),(.03,1.15,.19),wl,None,0); box((-1.5+.29*i,-.12,.34+.19*i),(.04,.04,.85),dk,None,.008)
        tube([(-1.7,-.12,.65),(-1.5+.29*12,-.12,.76+.19*12)],.035,dk,None,poly=True)
        h=harikaka({**STAND,'reach.L':((.20,-.36,1.14),(.8,.4,-.6),(.1,-.75,.65),(-1,0,0),(72,30)),'head':(4,0,-14),'neck01':(6,0,-8)}); teeth(9); big_eyes(h,1.08); place(h,(-.16,.42,.80),0); flutter(h,.004); g=h.palmpt('L'); ln=lantern(None,(g.x,g.y-.015,g.z-.01),(0,0,.4),e=7); Hh=head_(h).copy()
        sm_=mat('beam_sh',(.008,.005,.005),1); ox=.36; sc_=empty(None,(ox,.985,2.60)); hd_=empty(None,(ox,.980,2.62)); bod=[(-.30,1.0),(-.34,1.7),(-.40,2.20),(-.36,2.38),(-.16,2.50),(-.07,2.56),(-.07,2.70),(.07,2.70),(.07,2.56),(.16,2.50),(.36,2.38),(.40,2.20),(.34,1.7),(.30,1.0)]; meshob('shd',[(x,0,z_-2.60) for x,z_ in bod],[tuple(range(len(bod)))],sm_,sc_,smooth=False); hdp=[(.175*math.cos(t)*(1-.18*(math.sin(t)<0)*abs(math.sin(t))),.0,.27+.275*math.sin(t)) for t in [2*math.pi*i/28 for i in range(28)]]; meshob('shh',hdp,[tuple(range(28))],sm_,hd_,smooth=False)
        wt=mat('beam_gr',(1,.62,.30),1,emit=1.0); we=[x.inputs['Emission Strength'] for x in wt.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]; nT=14; GT=[]
        for i in range(nT): o=meshob('gr',[(0,0,0)]*4,[(0,1,2,3)],wt,hd_,smooth=False); GT.append(o)
        ey=[meshob('ey',[(sx*.066+.020*math.cos(t),-.006,.325+.012*math.sin(t)+sx*.3*.020*math.cos(t)) for t in [2*math.pi*i/14 for i in range(14)]],[tuple(range(14))],wt,hd_,smooth=False) for sx in(-1,1)]
        def grin_(w_,o_):
            for i,o in enumerate(GT):
                a,b=(2*i/nT-1)*w_+.004,(2*(i+1)/nT-1)*w_-.004; up=lambda x:.165+.48*x*x*(w_/.13)*1.9; lo=lambda x:up(x)-o_*(1-(x/w_)**2*.55)
                for v,p in zip(o.data.vertices,((a,-.008,up(a)),(b,-.008,up(b)),(b,-.008,lo(b)),(a,-.008,lo(a)))): v.co=p
                o.data.update()
        kl=area((.2,-1.2,1.55),(Hh.x,Hh.y,Hh.z+.05),(1,.60,.32),20,.2); area((-1.6,-1.3,2.4),(0,.5,1.8),(.42,.62,1),16,.5); wl_=area((.6,-.6,1.5),(.3,1,2.5),(1,.55,.25),20,.4); lights0(); cam(44,2.8)
        def f(u):
            wind(u,.05); U=u if n=='11a' else u+5.0; w_=ss(4.6,6.6,U-5.0); tk=talk('k11',U) if False else talk('k11',u if n=='11a' else u+DUR['11a']); fk=1+.13*jit(U,9,5); dim(fk,[kl,wl_]); off=ss(.1,1.0,U); h.rot('head',4+3*tk+1.2*jit(U,1),0,lp(6,-8,off)+2*jit(U,3)); FACE(h,U,{**SMk(1-off),**{a:b*off for a,b in dict(mouth_depression=.9,eyebrows_LR_down=.8,eye_left_opened_up=.5,eye_right_opened_up=.5).items()}} if off>0 else SM,blink=blk(U,.9,3.6,6.8),mouth=.04+.42*tk); ln.rotation_euler=(.03*math.sin(U*1.8),.02*math.sin(U*1.4),.4)
            grin_(lp(.105,.150,w_),lp(.026,.070,w_)); we.default_value=lp(.0,1.0,ss(1.0,2.2,U-5.0)) if n=='11b' else 0; [setattr(o,'hide_render',n=='11a' or u<.9) for o in GT+ey]; sc_.scale=(1,1,1+.03*w_); hd_.location=(ox-.05*w_,.980,2.62+.05*w_); hd_.rotation_euler=(0,R(26)*ss(5.6,7.4,U-5.0)+R(3)*jit(U,20),0)
            if n=='11a': a=ss(0,5,u); aim(lv((-.02,-1.12,2.12),(-.10,-.55,2.24),a)+hh(u,.003),(Hh.x+.03,Hh.y,Hh.z-.05),-.02-.04*a,focus=(Hh.x,Hh.y-.09,Hh.z),lens=42)
            else: a=ss(.6,6.4,u); aim(lv((-.10,-1.05,2.10),(.10,-1.85,1.55),a)+hh(u,.003),lv((Hh.x+.12,.5,Hh.z-.02),(.20,.9,2.62),a),-.05+.02*a,focus=lv((Hh.x,Hh.y-.09,Hh.z),(.36,.98,2.8),ss(3.6,5.0,u)),lens=lp(36,31,a))
            return dict(IN,glows=[(*P_((g.x,g.y,g.z-.24)),.16,(1,.60,.24),1.0*fk)] if n=='11b' else [])
    if n in('12a','13'):   # 1:38
        s=V9_(amb=(.05,.08,.14),amb_e=.55); room(); ck=[o for o in bpy.data.objects if o.type=='EMPTY' and o.parent is None and abs(o.location.x-.02)<.01 and abs(o.location.z-1.95)<.01][0]; pn=pendulum(ck); D8=door2((.98,3.06,0),0); dl=[o for o in D8.children if o.type=='EMPTY'][0]; M=Man(k=1.10)
        area((-2.2,6.0,3.6),(-.2,1.6,1.0),(.45,.70,1),900,.9); area((-.9,1.9,2.3),(.6,2.8,1.4),(1,.66,.38),70,.4); area((.2,.6,2.1),(.6,2.9,1.5),(1,.70,.44),60,.5); lights0(); cam(40,2.8)
        KN=(3.0,3.28,7.5,7.78)
        def f(u):
            pn.rotation_euler=(0,R(9)*math.sin(math.pi*(u+.0)),0); sh=sum(math.exp(-max(0,u-t)*14)*(u>=t) for t in KN) if n=='12a' else 0; dl.rotation_euler=(0,0,R(.5*sh)); dl.location.y=.012*sh; rl=ss(6.6,8.2,u) if n=='12a' else 1
            LAT=dict(P=((.33,-.42,1.17),(.8,.4,-.4),(.1,-1,.1),(-.2,0,-1),(30,16)))['P']
            if n=='12a':
                w_=ss(4.9,5.4,u)*(1-ss(7.0,7.4,u)); y=lp(1.72,2.42,ss(4.8,7.4,u)); x=lp(.58,.70,ss(4.8,7.4,u)); st=ss(3.0,3.3,u); p=u*2*math.pi*.8; M.set(u,breath=1.4,head=(2,0,lp(40,6,st)+6*math.sin(u*.8)*(1-st)),neck=(2,0,lp(14,2,st)),face=dict(eye_left_opened_up=.8+.7*st,eye_right_opened_up=.8+.7*st),mouth=.10+.08*st,blink=blk(u,2.2,5.8),**{'reach.L':((.24,-.12,.92),(.8,.4,-.6),(0,-.4,-1),(-1,0,0),(30,16)),'spine01':(3,0,2*math.sin(p)*w_)}); M.at((x,y,.018*abs(math.sin(p))*w_),172)
                if rl>0: Mi=M.h.root.matrix_world.inverted(); w0=Mi@hand(M.h,'R',None); tg=w0.lerp(Mi@V((1.22,2.86,1.20)),rl); bend(M.h,{'reach.R':(tuple(tg),(-.8,.4,-.4),C0((0,-.2,-1),(-.1,-1,.15),rl),C0((1,0,0),(.3,0,-1),rl),(30,16))}); upd()
                a=ss(1.5,3.4,u); b=ss(5.0,8.4,u); aim(lv(lv((-.10,2.30,1.86),(-.72,.72,1.56),a),(-.38,1.10,1.50),b)+hh(u,.003),lv(lv(lv((.03,3.05,1.90),(.58,2.7,1.50),a),(.66,2.95,1.42),b),(.84,2.95,1.36),rl),.05-.03*a,focus=lv((.02,3.02,1.98),(x,y,1.5),ss(1.9,3.0,u)),lens=lp(lp(48,27,a),32,b))
            else:   # the laugh is outside: the wall runs away behind him
                t=ss(.45,1.35,u); M.set(u,breath=2.2,head=(0,0,lp(6,50,t)),neck=(4,0,lp(2,34,t)),face=dict(eye_left_opened_up=lp(1.0,1.9,t),eye_right_opened_up=lp(1.0,1.9,t)),mouth=.10+.25*t,blink=blk(u,.7),gaze=(10*ss(1.8,2.4,u),0),**{'reach.L':LAT,'spine01':(2,0,10*t)}); M.at((.72,2.50,0),168); hz=head_(M.h); a=ss(1.2,4.4,u); d0=lp(1.75,.72,a); dr=(V((-.42,1.62,1.58))-V((hz.x,hz.y,hz.z))).normalized(); aim(V((hz.x,hz.y,hz.z))+dr*d0+hh(u,.002),(hz.x-.03,hz.y,hz.z),-.05-.05*a,focus=(hz.x-.05,hz.y-.05,hz.z),lens=72*d0/1.75)
            return dict(IN,fog=(.04,.06,.09),glows=[])
    if n=='12b':   # the latch
        s=V9_(amb=(.05,.08,.14),amb_e=.5); room(); D8=door2((.98,3.06,0),0); dl=[o for o in D8.children if o.type=='EMPTY'][0]; M=Man(cam=False); area((-.9,1.9,2.3),(.6,2.8,1.4),(1,.66,.38),90,.4); area((1.9,1.9,1.9),(1.3,3,1.15),(1,.74,.50),60,.3); area((-2.2,6.0,3.6),(-.2,1.6,1.0),(.45,.70,1),500,.9); lights0(); cam(52,2.2); KN=(.25,.53); LC=V((1.32,2.97,1.18))
        def f(u):
            sh=sum(math.exp(-max(0,u-t)*12)*(u>=t) for t in KN); dl.location.y=.014*sh; dl.rotation_euler=(0,0,R(.6*sh)); r=ss(-.3,1.0,u); bk=ss(1.15,1.5,u); M.set(u,hide=True,head=(0,0,0)); M.at((.98,2.33,0),176); Mi=M.h.root.matrix_world.inverted(); tg=Mi@(LC+V((-.02,-.10+.05*(1-r)-.05*bk,-.02-.10*(1-r)-.03*bk))+hh(u,.006,3)); bend(M.h,{**STAND,'reach.R':(tuple(tg),(-.8,.4,-.4),(-.1,-1,.25),(.3,0,-1),(lp(26,44,r)-18*bk,18))}); upd(); a=ss(0,2.4,u); aim(lv((1.80,2.36,1.36),(1.66,2.46,1.31),a)+hh(u,.002),LC+V((-.04,0,.01)),.05,focus=LC,lens=50); return dict(IN,fog=(.04,.06,.09),glows=[])
    if n in('14a','15'):   # at the window
        s=V9_(amb=(.05,.09,.17),amb_e=.8); wd=ph('brown_planks_04',1,sc=.9,wet=.35,tint=(.55,.42,.33),bump=1.3); fr=paint('fr',(.10,.045,.028),(.03,.025,.02),.6); [box((sx*1.55,.0,1.5),(2.0,.12,4),wd,None,.01) for sx in(-1,1)]; box((0,0,.30),(1.2,.12,1.2),wd,None,.01); box((0,0,3.1),(1.2,.12,1.4),wd,None,.01); window_(None,0,-.02,1.62,1.08,1.42,fr,glassm(.05),rows=1,cols=1,curt=fabric('cu',(.16,.045,.03))); box((0,2.4,1.6),(6,.02,5),mat('bkd',(.05,.028,.018),1),None,0); wetglass(lambda u,v:((-.5+1.0*u,-.012,.95+1.3*v),(0,-1,0)),520,5,clear=lambda u,v:.18<u<.82 and .18<v<.86)
        M=Man(); dc=dslr(None,(0,0,0),(0,0,0)); cl_=area((0,.20,1.47),(0,.40,1.62),(.55,.80,1),1.6,.05); area((-1.0,-1.6,2.4),(0,.3,1.5),(.45,.70,1),60,.5); area((1.2,1.4,1.9),(0,.4,1.6),(1,.55,.25),40,.4); area((.5,-1.2,1.5),(0,.4,1.6),(1,.74,.50),20,.3); lights0(); cam(38,3.2)
        def f(u):
            up_=0 if n=='14a' else ss(.5,1.5,u); y=lp(1.25,.44,ss(.0,1.0,u)) if n=='14a' else .44; dn=ss(1.0,1.6,u) if n=='14a' else 1; zc=lp(1.36,1.585,up_); M.set(u,breath=2.0,head=(lp(0,14,dn)-6*up_,0,(8*math.sin(u*1.6)) if n=='14a' else 0),neck=(8*dn,0,0),face=dict(eye_left_opened_up=1.2+.7*dn,eye_right_opened_up=1.2+.7*dn),mouth=.14+.22*dn*(1-up_),blink=blk(u,.8,2.9 if n=='14a' else .25),**{'reach.R':((lp(-.105,-.112,up_),lp(-.25,-.20,up_),zc-.030*up_),(-.8,.35,-.6),C0((.42,-.55,.70),(.42,-.62,.52),up_),(1,-.2,-.1),(56,20)),'reach.L':((lp(.115,.120,up_),lp(-.25,-.20,up_),zc-.030*up_),(.8,.35,-.6),C0((-.42,-.55,.70),(-.42,-.62,.52),up_),(-1,-.2,-.1),(56,20))}); M.at((0,y,0),0); dc.location=(.005,y-.27,zc+.04-.016*up_); dc.rotation_euler=(R(8),0,0); dim(up_,[cl_]); fl=flash(u,2.7,2.95) if n=='14a' else 0; dim(1+1.6*fl,[o for o in LG if o is not cl_])
            if n=='14a': a=ss(-.3,3.9,u); aim(lv((-.62,-2.45,.86),(.05,-1.75,1.30),a)+hh(u,.004),lv((0,.2,1.36),(0,.3,1.54),a),.07-.05*a,focus=(0,y-.08,1.62),lens=36)
            else: a=ss(.2,3.1,u); aim(lv((.10,-1.72,1.36),(.012,-.62,1.60),a)+hh(u,.003),lv((0,.2,1.54),(.006,.1,1.62),a),.03-.03*a,focus=lv((0,.36,1.62),(.012,.07,1.62),up_),lens=lp(38,46,a))
            return dict(fog=(.05,.09,.15),dens=.03,start=2.5,rain=1.1*(1-.6*(ss(1,3,u) if n=='15' else 0)),far=.1,seed=12,vig=.65,glows=[],grade=(1+.5*fl,)*3)
    if n=='14b':   # from above: the rain finds somebody on the chair
        s=V9_(amb=(.07,.12,.24),amb_e=1.1); z,c,t,k=yard(house=False,oy=16,kp={'head':(6,0,0),'reach.R':((-.20,-.44,1.18),(-.8,.3,-.5),(.1,-.8,.5),(.6,0,.8),(20,10))}); r_=rohan(cam=False); seatpose(r_); hp=(r_.root.matrix_world@r_.B['upperleg01.L'].head).z; place(r_,(.62,16.0,z(.6,16)+.55-hp),-84); SP=splash(r_); flutter(k)
        area((-2.6,13.4,3.4),(0,16,.9),(.42,.70,1),420,.9); area((2.8,14.6,2.6),(.6,16,.9),(.55,.78,1),320,.8); area((0,18.6,3.0),(0,16,.9),(.55,.72,1),120,.8); lights0(); cam(40)
        def f(u):
            wind(u,.5); tk=talk('k14',u); la=(1-ss(.9,1.2,u)); k.rot('head',6+3*tk-6*la+5*la*abs(math.sin(u*11)),0,-6+4*jit(u,3)+8*ss(3.9,4.4,u)); k.root.location.z=z(-.5,16)+.012*la*abs(math.sin(u*11)); FACE(k,u,SMk(1.1),mouth=.2+.4*max(tk,la*abs(math.sin(u*11)))); j=int(u*12)%len(SP); show=u>.0; [setattr(o,'hide_render',i!=j and i!=(j+3)%len(SP)) for i,o in enumerate(SP)]; a=ss(.2,6.8,u); b=ss(2.6,5.0,u); fl=flash(u,3.0,3.2)
            aim(lv((-.65,20.9,4.0),(.25,19.4,2.85),a)+hh(u,.008,.9),lv((.05,15.95,.70),(.42,15.95,.95),b),.06-.05*a,lens=lp(33,52,ss(1.2,6.6,u))); return dict(RAIN,dens=.04,start=6.0,seed=9,fog=(.055+.08*fl,.10+.1*fl,.17+.12*fl),glows=[(*P_((-.02,16.42,z(0,16)+.13)),.14,(1,.60,.26),1.0)],grade=(1+.7*fl,)*3)
    if n=='16':   # his camera; the chair is not empty
        s=V9_(amb=(.07,.12,.24),amb_e=1.1); z,c,t,k=yard(house=False,oy=16,kp={'spine01':(4,0,12)}); r_=rohan(cam=False); RP={'spine01':(0,0,-14)}; seatpose(r_,**RP); teeth(9); big_eyes(r_,1.12); hp=(r_.root.matrix_world@r_.B['upperleg01.L'].head).z; place(r_,(.62,16.0,z(.6,16)+.55-hp),-84); hr=head_(r_).copy(); flutter(k)
        area((-2.6,13.4,3.4),(0,16,.9),(.42,.70,1),420,.9); area((2.8,14.6,2.6),(.6,16,.9),(.55,.78,1),300,.8); area((.5,18.0,1.5),(hr.x,hr.y,hr.z),(1,.82,.60),46,.3); area((-.7,18.0,1.4),(-.5,16,1.4),(1,.72,.45),30,.3); lights0(); cam(40)
        def f(u):
            wind(u,.5); tK=ss(3.0,3.7,u); tR=ss(4.4,5.9,u); g=ss(5.7,6.6,u); k.rot('neck01',lp(4,-8,tK),0,34*tK); k.rot('head',lp(6,-20,tK)+1.5*jit(u,1),0,44*tK+2*jit(u,3)); FACE(k,u,SMk(1.1),blink=blk(u,2.7),mouth=.24)
            r_.rot('neck01',lp(6,-8,tR),0,-34*tR); r_.rot('head',lp(10,-20,tR)+1.2*jit(u,4),0,-44*tR); r_.face(**{**SMk(.15+1.1*g),'mouth_open':.05+.30*g,'eye_left_opened_up':.2+1.3*g,'eye_right_opened_up':.2+1.3*g}); Z_=1 if u<.95 else 4 if u<1.75 else 12; pu=ss(6.4,8.4,u); sk=.010 if u<2.6 else .005
            l_={1:30,4:44,12:64}[Z_]*(1+.05*math.exp(-abs(u-(0,.95,1.75)[(1,4,12).index(Z_)])*16))*(1+1.9*pu); hz=head_(r_); aim(V((.10,20.5,3.45))+hh(u,.004,1.5),lv(V((.13,15.98,1.06)),V((hz.x-.02,hz.y,hz.z+.03)),pu)+hh(u,sk*2.2,1.9,5),.04-.03*pu,lens=l_); HUD[0]=f'ZOOM {Z_}x'; bl_=max(ss(.95,1.0,u)*(1-ss(1.1,1.35,u)),ss(1.75,1.8,u)*(1-ss(2.0,2.5,u)))
            return dict(RAIN,dens=.04,start=6.5,seed=9,vig=.7,glows=[],grade=(1-ss(8.30,8.40,u),)*3,soft=bl_)
    return f
def hud_draw(p,label,soft=0):
    if soft>.02: I=cv2.imread(p); cv2.imwrite(p,cv2.GaussianBlur(I,(0,0),.6+9*soft))
    hud(p,label)
if __name__=='__main__':
    CW=int(sys.argv[2]); spp_=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else '/home/claude/h3d/f2h'; FPS=24; GW=1080 if CW>=700 else 540
    for n in sys.argv[1].split(','):
        N=round(DUR[n]*FPS)+1; os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(1,N-1,2) if sel=='all' else [min(N-1,int(float(x)*FPS)) for x in sel.split(',')]; fr=[i for i in fr if sel!='all' or not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        t=time.time(); f=build(n); f(0); prep(); s.render.use_persistent_data=True; s.cycles.seed=0; s.cycles.denoising_quality='BALANCED'
        for o in bpy.data.objects:
            if o.type=='MESH': o.shadow_terminator_geometry_offset=.15; o.shadow_terminator_shading_offset=.10
        print('BUILT',n,round(time.time()-t),flush=True)
        for i in fr:
            t=time.time(); k=f(i/FPS); upd(); p=f'{out}/{n}/_{i:04d}'; soft=k.pop('soft',0); I,nn,D,Z,hm,T=shots(p,CW,spp_,GW,5); k['dof']=dofk(); ink(lift(I,nn,D),nn,D,Z,p+'_t.png',rseed=i,**k); HUD[0] and hud_draw(p+'_t.png',HUD[0],soft)
            M=np.array(CAMO.matrix_world); np.savez(f'{out}/{n}/c{i:04d}.npz',d=np.clip(D[::4,::4],0,200).astype(np.float16),M=M,l=CAMO.data.lens,s=np.array([*SUB[0][0],SUB[0][1]] if SUB[0] else [0,0,0,-1.])); os.replace(p+'_t.png',f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
