"""Milestone 44, Part 2 comic: sh run.sh dcomic2.py <id> <scale> <spp> -> out/q<id>_t.png"""
src=open('/home/claude/h3d/dcomic.py').read(); exec(src[:src.index("if w=='01':")])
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
def cup(par,p,tea=True,s_=1):   # white tin cup with a blue rim
    e=empty(par,p); e.scale=(s_,)*3; c=mat('cupw',(.80,.77,.68),.25,coat=.6); b=mat('cupb',(.03,.07,.22),.3); lathe([(0,.0),(.0,.030),(.006,.034),(.075,.040),(.080,.041),(.080,.037),(.010,.031),(.008,0)],c,e); lathe([(.077,.0415),(.082,.0415),(.082,.0375)],b,e); tube([(.040,0,.066),(.062,0,.062),(.066,0,.040),(.056,0,.022),(.037,0,.018)],.0045,c,e); tea and lathe([(.066,.0368),(.067,.0)],mat('tea',(.30,.11,.030),.08,coat=1),e); return e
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
def hud(p,zoom,date='14.10.1998',shot=None):   # what his camera shows
    from PIL import ImageDraw,ImageFont
    I=PI.open(p).convert('RGB'); W,H_=I.size; k=W/1080; ly=PI.new('RGBA',I.size,(0,0,0,0)); d=ImageDraw.Draw(ly); c=(235,240,235,235); m=int(70*k); L=int(95*k); wd=max(2,int(5*k)); F=lambda s_:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',int(s_*k)); Y0,Y1=int(230*k),int(H_-420*k)
    for x,sx in((m,1),(W-m,-1)):
        for y,sy in((Y0,1),(Y1,-1)): d.line((x,y,x+sx*L,y),fill=c,width=wd); d.line((x,y,x,y+sy*L),fill=c,width=wd)
    cx,cy=W//2,(Y0+Y1)//2; d.text((m+24*k,Y0+20*k),zoom,font=F(38),fill=c); d.text((m+24*k,Y1+18*k),date,font=F(42),fill=(255,150,40,255)); d.rectangle((W-m-92*k,Y0+26*k,W-m-32*k,Y0+54*k),outline=c,width=wd); d.rectangle((W-m-86*k,Y0+32*k,W-m-66*k,Y0+48*k),fill=(255,60,40,255)); I.paste(ly,(0,0),ly); a=np.asarray(I).astype(float); a[::max(2,int(4*k))]*=.93; PI.fromarray(a.astype('uint8')).save(p)
RAIN=dict(fog=(.055,.10,.17),dens=.050,start=4.0,low=.06,rain=1.25); IN=dict(fog=(.045,.035,.030),dens=.02,start=3,rain=0,vig=.6,glows=[])
post=None
if w=='01':   # he talks to an empty chair
    s=V9_(amb=(.07,.12,.24),amb_e=1.0); z,c,t,k=yard(cx=.92,kp={'reach.R':((-.02,-.50,1.02),(-.8,.3,-.5),(.05,-1,-.1),(0,.2,-1),(66,26)),'reach.L':((.24,-.22,.98),(.8,.4,-.4),(-.4,-.8,.2),(-.3,0,-1),(30,16))}); g=k.palmpt('R'); q_=kettle(None,(g.x+.0,g.y,g.z-.10),(0,R(30),R(0))); upd(); sp_=q_.matrix_world@V((.158,0,-.030)); t.location.x+=sp_.x+.045+.09; t.location.y+=sp_.y-.04; upd(); tube([sp_,sp_+V((.025,0,-.03)),V((sp_.x+.040,sp_.y,z(0,0)+.60))],.0045,mat('teaf',(.40,.16,.04),.1,emit=.25),None,poly=True)
    area((-2.6,2.2,3.4),(-.2,0,1.1),(.42,.70,1),420,.9); area((2.6,2.0,3.2),(.4,0,.8),(.42,.70,1),360,.9); area((0,-2.4,1.0),(-.2,0,1.0),(1,.70,.40),26,.5)
    point((-1.8,7.4,2.0),(1,.55,.22),60,.3); area((0,1.5,6),(0,8,3),(.42,.70,1),900,3); camera((.30,-3.10,.72),(.27,.4,1.02),28.5,None,None,.05); upd(); K=dict(RAIN,seed=5,glows=[(*P_((-.02,-.42,z(0,-.4)+.13)),.22,(1,.60,.26),1.3),(*P_((-1.8,8.1,1.9)),.10,(1,.55,.20),.8)])
if w=='02':   # the voice at his ear
    s=V9_(amb_e=.55); e,wet=cabin(); drops(wet,e,1300); h=hero(e,face={**AF,'eye_left_opened_up':1.9,'eye_right_opened_up':1.9,'mouth_open':.18},**{'head':(-3,0,6),'neck01':(0,0,2)}); k=saaya2({'spine03':(14,0,0),'spine02':(14,0,0),'spine01':(10,0,0),'neck01':(8,-10,0),'head':(-26,-8,24),'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0)},arms=False); k.root.scale=(.95,)*3; seat(k,e,(-.115,.225,1.465))
    spill(e,3.4); area((-1.5,-.7,1.6),(-.36,.1,1.4),(.38,.62,1),22,.3); area((.25,-.30,1.22),(-.08,.12,1.52),(1,.42,.20),2.6,.10); area((.65,.65,1.62),(-.08,.25,1.5),(.40,.62,1),6,.12)
    camera((-.20,-.86,1.45),(-.235,.05,1.435),46,None,None,.03); upd(); K=dict(fog=(.03,.05,.09),dens=.03,start=3,rain=.4,far=1.6,vig=.8,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.014,(1,.02,.01),1.0) for sd in 'LR'])
if w=='03':   # the lights come back
    s=V9_(amb=(.07,.12,.24)); z=road(60,near=[(-3.2,8.2,.30)]); bk=scan('knotted_pine_bark',sc=1.1,wet=.5,bright=1.15); trunk(.05,4.05,z(0,4.0),.62,9,bk,3,lean=.02); e,wet=cabin(aim=((-.20,.10,1.45),(0,1.2,1.25))); dark(e); drops(wet,e,1500); C=flip(e); [spot(C(sx*.49,-2.6,.9),C(sx*.2,-8,1.2),(1,.88,.66),900,60,.05,.7) for sx in(-1,1)]; area((-1.2,1.6,3.6),(.05,3.6,2.4),(.60,.78,1),130,.5); spill(e,1.2); area(C(-1.6,.1,1.6),C(-.2,-.5,1.2),(.40,.62,1),8,.4)
    camera(C(-.24,.06,1.46),C(-.10,-3,1.38),27,None,None,.10); upd(); K=dict(fog=(.08,.12,.17),dens=.06,start=4.5,low=.05,rain=1.5,far=2.0,seed=3,vig=.55,glows=[(*P_((.05,3.4,1.3)),.34,(1,.86,.60),.9)])
if w=='04':   # the crash; the back door stands open
    s=V9_(amb=(.07,.12,.24),amb_e=1.0); z=road(60,near=[(3.2,8.4,.30),(-3.0,9.2,.28)]); bk=scan('knotted_pine_bark',sc=1.1,wet=.5,bright=1.0); trunk(.30,6.35,z(.3,6.3),.50,10,bk,3,lean=.02); e=car((.05,3.45,z(.05,3.4)),R(176),True); C=lambda *p:e.matrix_world@V(p); upd(); [point(C(sx*.68,2.0,.80),(1,.05,.02),46,.08) for sx in(-1,1)]; heads(e,520,2.2)
    pc=carpaint('hood',(.30,.028,.018),h_=-.6); dk=mat('dki',(.02,.02,.022),.6); D_=empty(e,(.90,.30,0),(0,0,R(-62))); box((0,.42,.86),(.06,.84,.62),pc,D_,.03); box((0,.42,1.52),(.045,.84,.05),mat('drw',(.70,.68,.64),.35),D_,.012); [box((0,y_,1.34),(.045,.05,.36),mat('drw',(.70,.68,.64),.35),D_,.012) for y_ in(.02,.82)]; box((-.03,.42,.88),(.03,.72,.50),dk,D_,.02); vd=mat('void',(.002,.002,.003),1); box((.885,.72,1.16),(.05,.80,.80),vd,e,.03)
    area((-3.2,1.2,3.0),(0,3.4,1.0),(.42,.70,1),420,.8); area((3.0,5.4,3.6),(.2,5,1.4),(.42,.70,1),380,.8); area((-1.6,-.4,1.0),(-.5,3,1),(.9,.8,.7),18,.6)
    camera((-3.0,-.75,1.25),(-.35,4.0,1.35),24,None,None,-.07); upd(); K=dict(fog=(.065,.11,.18),dens=.06,start=4.5,low=.10,rain=1.25,seed=7,glows=[(*P_(C(sx*.68,2.02,.80)),.09,(1,.08,.03),1.8) for sx in(-1,1)]+[(*P_((.2,5.6,1.5)),.26,(.75,.85,1),.75)])
if w=='05':   # he may not turn: the camera looks back for him
    s=V9_(amb=(.07,.12,.24),amb_e=.9); z=road(80,seed=11,near=[(-2.0,2.6,.26),(2.3,3.4,.30),(-2.6,5.2,.28)]); h=rohan(cam=False); bend(h,{**STAND,'reach.R':((-.27,-.02,1.56),(-.9,.2,-.3),(.05,.15,1),(.2,1,.1),(40,18)),'reach.L':((.19,-.40,1.10),(.8,.4,-.6),(-.05,-1,.05),(-.9,.1,-.3),(66,30)),'head':(0,0,-10),'neck01':(6,0,-4)}); h.face(**{**AF,'mouth_open':.25}); big_eyes(h,1.12); place(h,(0,0,z(0,0)),6); g=h.palmpt('R'); c=dslr(None,(g.x+.01,g.y+.02,g.z+.055),(0,0,R(186))); g2=h.palmpt('L'); tm=mat('tor',(.03,.03,.034),.35,metal=.6); q_=empty(None,g2,(R(96),0,R(4))); lathe([(-.10,.019),(.06,.019),(.075,.030),(.10,.031)],tm,q_); lathe([(.099,.027),(.101,0)],mat('tl_',(.9,.95,1),.2,emit=40),q_)
    spot((g.x,g.y+.10,g.z+.07),(-.3,6,1.4),(.85,.92,1),2600,80,.05); area((.55,-1.0,1.35),(0,-.05,1.55),(1,.76,.52),12,.3); area((-1.8,1.4,2.6),(0,0,1.5),(.42,.70,1),170,.6); area((1.9,1.2,2.4),(0,0,1.4),(.42,.70,1),150,.6); hh=head_(h)
    camera((.10,-1.42,1.52),(-.05,0,1.44),38,None,None,.04); upd(); K=dict(fog=(.065,.11,.18),dens=.10,start=2.0,low=.06,rain=1.2,far=.9,seed=8,glows=[(*P_((g.x+.03,g.y+.12,g.z+.10)),.20,(.85,.93,1),2.0)])
if w=='06':   # the photo: right behind his shoulder
    s=V9_(amb=(.06,.10,.20),amb_e=.6); z=road(80,seed=11,near=[(-1.9,3.6,.28),(2.1,4.6,.26)]); k=saaya2({'head':(-6,-20,-6),'neck01':(14,-8,0),'spine02':(8,0,0)},arms=False); hd=head_(k); k.root.location=V((.10,0,1.66))-hd; upd(); c=head_(k)
    sh=rohan(cam=False); bend(sh,STAND); place(sh,(-.36,-.42,-.02),180)
    spot((.02,-1.2,1.62),(.10,0,1.66),(.92,.95,1),46,60,.03); area((1.7,1.6,2.7),(0,0,1.7),(.42,.70,1),110,.6); area((-1.6,1.3,2.5),(0,0,1.7),(.42,.70,1),70,.6)
    camera((.0,-.98,1.60),(.06,0,1.60),36,None,None,-.09); upd(); K=dict(fog=(.05,.085,.14),dens=.16,start=1.4,rain=1.4,far=.5,seed=6,vig=.8,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.016,(1,.02,.01),1.3) for sd in 'LR']); post=lambda p:hud(p,'PHOTO 2')
if w=='07':   # one lit window
    s=V9_(amb=(.07,.12,.24),amb_e=1.0); rd=lambda y:(.4*math.sin(y*.13+.4),1.3); z=woods(road=rd,n=56,near=[(-2.6,5.4,.32),(2.9,7.0,.28)],clear=1.3,seed=4,y=(3,44),keep=lambda x,y:not(-6.5<x-.6<7.5 and y>13)); bungalow((.4,19,z(.4,19)-.05),R(-6),lit=(1,)); h=rohan(cam=False); bend(h,{'reach.L':((.24,-.34,1.18),(.6,.6,-.5),(-.2,-.6,.8),(-1,0,0),(60,30)),'reach.R':((-.27,.22,1.02),(-.5,.8,.3),(.1,-.7,-.7),(1,0,0),(60,30)),'upperleg01.L':(-46,0,0),'lowerleg01.L':(62,0,0),'upperleg01.R':(20,0,0),'lowerleg01.R':(24,0,0),'spine01':(8,0,0),'spine02':(6,0,0)}); place(h,(.18,4.1,z(.2,4.1)+.02),180)
    area((-10,9,13),(0,18,4),(.45,.72,1),5200,5); area((8,8,10),(1,18,3),(.40,.70,1),1500,4); point((-1.6,16.6,2.0),(1,.55,.22),70,.3); area((-2.0,6.4,3.2),(.2,4.1,1.1),(.42,.70,1),260,.7); area((2.2,5.6,2.8),(.2,4.1,1.1),(1,.72,.45),60,.6)
    camera((-.55,.3,1.15),(.30,14,2.6),31,None,None,-.03); upd(); K=dict(RAIN,dens=.045,start=6,low=.12,seed=11,glows=[(*P_((-1.45,18.6,2.0)),.16,(1,.58,.22),1.1)])
if w=='08':   # the door opens before he knocks
    s=V9_(amb=(.03,.035,.05),amb_e=.35); hall(fp=.95,firee=150,stairs=False); bpy.context.view_layer.update(); wd=ph('mossy_rock',1,sc=.75,wet=.5,tint=(.85,.82,.78),bump=1.6); [box((sx*2.2,-1.35,1.6),(3.2,.30,3.4),wd,None,.02) for sx in(-1,1)]; box((0,-1.35,2.85),(1.4,.30,1.2),wd,None,.02); door2((0,-1.28,0),0,72)
    h=harikaka({**STAND,'reach.L':((.20,-.38,1.24),(.8,.4,-.6),(.1,-.75,.65),(-1,0,0),(72,30)),'reach.R':((-.20,-.34,1.02),(-.7,.5,-.5),(.3,-.9,.2),(.1,.2,1),(20,8)),'head':(2,6,-4),'neck01':(8,2,0),'spine02':(5,0,0)}); h.face(**SM); teeth(9); big_eyes(h,1.08); place(h,(.03,-1.02,0),0); g=h.palmpt('L'); lantern(None,(g.x,g.y-.015,g.z-.01),(0,0,.4),e=11); hh=head_(h).z
    area((-.45,-2.0,1.05),(0,-1.1,hh+.05),(1,.52,.22),9,.25); area((-1.4,-3.0,2.4),(0,-1.1,1.4),(.42,.66,1),44,.6); area((-1.0,.6,1.7),(0,-.9,1.5),(1,.42,.14),40,.5)
    camera((-.02,-2.62,1.40),(.10,-1.0,1.36),40,None,None,-.03); upd(); K=dict(fog=(.05,.045,.045),dens=.04,start=2.4,rain=1.0,far=.2,seed=4,vig=.65,glows=[(*P_((g.x,g.y,g.z-.24)),.16,(1,.60,.24),1.2)])
if w in('09','09b'):   # two cups
    s=V9_(amb=(.03,.035,.05),amb_e=.35); hall(fp=-.95,firee=170,stairs=False); [frame(None,(1.15+.75*i,3.16,1.75),.42,.52) for i in range(2)]; wd=ph('brown_planks_04',1,sc=1.6,wet=.2,tint=(.55,.36,.25)); box((0,-.30,.74),(1.25,.75,.05),wd,None,.012); [box((sx*.55,-.30+sy*.30,.36),(.07,.07,.72),wd,None,.01) for sx in(-1,1) for sy in(-1,1)]; cup(None,(-.17,-.50,.767),s_=1.25); cup(None,(.19,-.47,.767),s_=1.25); kettle(None,(-.02,-.22,.93),(0,0,R(30)),1.0)
    k=harikaka({**STAND,'reach.L':((.24,-.36,.92),(.8,.4,-.4),(.0,-1,-.1),(0,0,-1),(12,6)),'reach.R':((-.22,-.36,.92),(-.8,.4,-.4),(0,-1,-.1),(0,0,-1),(12,6)),'head':(2,-6,12),'neck01':(10,-2,6),'spine01':(10,0,0),'spine02':(10,0,0)}); k.face(**SM); teeth(9); big_eyes(k,1.08); place(k,(.06,.36,0),0); hh=head_(k)
    area((-.7,-1.0,1.05),(hh.x,hh.y,hh.z+.05),(1,.52,.22),13,.25); area((-1.5,1.7,1.4),(0,.3,1.4),(1,.42,.14),80,.6); area((1.7,1.4,2.5),(0,.3,1.4),(.42,.62,1),70,.6); area((.3,-1.5,1.7),(0,-.4,.8),(1,.70,.45),12,.4)
    camera((.0,-1.50,1.42),(.03,.3,.99),31,None,None,.04); upd(); K=dict(IN,glows=[(*P_((-.95,2.8,.5)),.22,(1,.45,.12),.5)])
if w=='10':   # two pairs of wet feet
    s=V9_(amb=(.03,.035,.05),amb_e=.4); hall(fp=-.2,firee=200,stairs=False); wm=mat('wetp',(.010,.010,.012),.03,coat=1); wm2=mat('wetp2',(.012,.006,.005),.03,coat=1)
    def bl(x,y,a,b,m,rot=0,z_=.004): P=[(x+a*math.cos(t)*math.cos(rot)-b*math.sin(t)*math.sin(rot),y+a*math.cos(t)*math.sin(rot)+b*math.sin(t)*math.cos(rot),z_) for t in [2*math.pi*i/26 for i in range(26)]]; meshob('wp',P,[tuple(range(26))],m,None,smooth=False)
    for i in range(5):   # his shoes
        sx=(-1,1)[i%2]; y=-1.9+.52*i; x=-.36+.10*sx; bl(x,y,.050,.080,wm); bl(x,y-.135,.036,.045,wm)
    for i in range(5):   # bare, far too long
        sx=(-1,1)[(i+1)%2]; y=-1.72+.55*i; x=.24+.12*sx; bl(x,y,.050,.085,wm2); bl(x-.01*sx,y-.13,.030,.10,wm2); bl(x,y-.25,.036,.05,wm2); [bl(x+(-.045+.0225*t)*1.0,y+.135+.018*math.sin(t*.8),.0095,.040,wm2) for t in range(5)]
    rr=np.random.default_rng(3); [bl(rr.uniform(-.6,.6),rr.uniform(-2.0,.8),rr.uniform(.006,.022),rr.uniform(.006,.02),wm) for _ in range(46)]
    area((-.2,1.9,1.1),(0,-.9,0),(1,.55,.24),130,.9); area((0,-.8,2.7),(0,-.9,0),(1,.66,.38),50,.7); area((1.5,-2.4,1.6),(0,-1.2,0),(.42,.62,1),30,.5)
    camera((-.02,-3.0,1.42),(-.04,-.55,.12),30,None,None,.05); upd(); K=dict(IN,glows=[(*P_((-.2,2.8,.4)),.30,(1,.45,.12),.7)])
if w=='11':   # his smile is gone; the shadow keeps smiling
    s=V9_(amb=(.03,.035,.05),amb_e=.35); fl=acg('WoodFloor041',sc=.7,tint=(.50,.36,.26),wet=.25); wl=ph('brown_planks_04',1,sc=.55,tint=(.70,.50,.36),wet=.1,bump=1.2); dk=paint('beam',(.10,.05,.026),(.03,.02,.013),.55,wet=.2); box((0,1.05,2),(8,.1,8),wl,None,0)
    for i in range(12): box((-1.5+.29*i,.45,-.10+.19*i),(.33,1.15,.05),fl,None,.01); box((-1.5+.29*i-.15,.45,-.20+.19*i),(.03,1.15,.19),wl,None,0); box((-1.5+.29*i,-.12,.34+.19*i),(.04,.04,.85),dk,None,.008)
    tube([(-1.7,-.12,.65),(-1.5+.29*12,-.12,.76+.19*12)],.035,dk,None,poly=True)
    h=harikaka({**STAND,'reach.L':((.20,-.36,1.14),(.8,.4,-.6),(.1,-.75,.65),(-1,0,0),(72,30)),'head':(4,0,-14),'neck01':(6,0,-8)}); h.face(mouth_depression=.9,eyebrows_LR_down=.8,mouth_corner_puller=-.2,eye_left_opened_up=.5,eye_right_opened_up=.5); big_eyes(h,1.08); place(h,(-.16,.42,.80),0); g=h.palmpt('L'); lantern(None,(g.x,g.y-.015,g.z-.01),(0,0,.4),e=7); hh=head_(h)
    # the shadow: longer than any man, thin arms, and a row of teeth
    sm_=mat('beam_sh',(.008,.005,.005),1); f=lambda x,z_:(x,.985,z_); sil=[(-.30,1.0),(-.34,1.7),(-.40,2.20),(-.36,2.38),(-.16,2.50),(-.07,2.56),(-.085,2.66),(-.15,2.76),(-.17,2.94),(-.12,3.10),(0,3.17),(.12,3.10),(.17,2.94),(.15,2.76),(.085,2.66),(.07,2.56),(.16,2.50),(.36,2.38),(.40,2.20),(.34,1.7),(.30,1.0)]; ox=.36; o=meshob('shd',[f(ox+x,z_) for x,z_ in sil],[tuple(range(len(sil)))],sm_,None,smooth=False); 
    wt=mat('beam_gr',(1,.62,.30),1,emit=1.0); n=12; [meshob('gr',[(ox-.118+.236*i/n+.004,.975,2.80+1.6*((i/n-.5)**2)*.30),(ox-.118+.236*(i+1)/n-.004,.975,2.80+1.6*(((i+1)/n-.5)**2)*.30),(ox-.118+.236*(i+1)/n-.004,.975,2.765+1.6*(((i+1)/n-.5)**2)*.42),(ox-.118+.236*i/n+.004,.975,2.765+1.6*((i/n-.5)**2)*.42)],[(0,1,2,3)],wt,None,smooth=False) for i in range(n)]; [meshob('ey',[(ox+sx*.066+.020*math.cos(t),.975,2.945+.012*math.sin(t)+sx*.3*.020*math.cos(t)) for t in [2*math.pi*i/14 for i in range(14)]],[tuple(range(14))],wt,None,smooth=False) for sx in(-1,1)]
    area((.2,-1.2,1.55),(hh.x,hh.y,hh.z+.05),(1,.60,.32),20,.2); area((-1.6,-1.3,2.4),(0,.5,1.8),(.42,.62,1),16,.5); area((.6,-.6,1.5),(.3,1,2.5),(1,.55,.25),20,.4)
    camera((-.02,-1.62,1.80),(.08,.6,2.28),30,None,None,-.05); upd(); K=dict(IN,glows=[(*P_((g.x,g.y,g.z-.24)),.16,(1,.60,.24),1.0)])
if w in('12','13'):   # the room; the knock
    s=V9_(amb=(.05,.08,.14),amb_e=.55); room(); door2((.98,3.06,0),0); h=rohan(cam=True); 
    if w=='12': bend(h,{**STAND,'reach.L':((.33,-.42,1.17),(.8,.4,-.4),(.1,-1,.1),(-.2,0,-1),(30,16)),'head':(4,0,16),'neck01':(4,0,6)}); h.face(**{**AF,'mouth_open':.12}); big_eyes(h,1.1); place(h,(.72,2.50,0),168)
    else: bend(h,{**STAND,'reach.L':((.33,-.42,1.17),(.8,.4,-.4),(.1,-1,.1),(-.2,0,-1),(30,16)),'head':(0,0,50),'neck01':(4,0,34),'spine01':(0,0,10)}); h.face(**{**AF,'mouth_open':.35,'eye_left_opened_up':1.9,'eye_right_opened_up':1.9}); big_eyes(h,1.1); place(h,(.72,2.50,0),168)
    area((-2.2,6.0,3.6),(-.2,1.6,1.0),(.45,.70,1),900,.9); area((-.9,1.9,2.3),(.6,2.8,1.4),(1,.66,.38),70,.4); area((.2,.6,2.1),(.6,2.9,1.5),(1,.70,.44),60,.5)
    if w=='12': camera((-.62,1.02,1.46),(.58,2.95,1.52),29,None,None,.03)
    else: hh=head_(h); camera((-.42,1.62,1.58),(hh.x-.05,hh.y,hh.z+.0),40,None,None,-.05)
    upd(); K=dict(IN,fog=(.04,.06,.09),glows=[])
if w=='14':   # rain falls on shoulders nobody can see
    s=V9_(amb=(.07,.12,.24),amb_e=1.1); z,c,t,k=yard(house=False,oy=16,kp={'head':(6,0,0),'reach.R':((-.20,-.44,1.18),(-.8,.3,-.5),(.1,-.8,.5),(.6,0,.8),(20,10))}); r_=rohan(cam=False); seatpose(r_); hp=(r_.root.matrix_world@r_.B['upperleg01.L'].head).z; place(r_,(.62,16.0,z(.6,16)+.55-hp),-84); dg=bpy.context.evaluated_depsgraph_get(); rr=np.random.default_rng(4); P=[]
    for o in list(r_.root.children_recursive):
        if o.type!='MESH': continue
        ev=o.evaluated_get(dg); me=ev.to_mesh(); M_=o.matrix_world; N3=M_.to_3x3(); P+=[M_@v.co for v in me.vertices if (N3@v.normal).normalized().z>.18]; ev.to_mesh_clear()
    P=[P[i] for i in rr.choice(len(P),min(1500,len(P)),replace=False)]; [setattr(o,'hide_render',True) for o in [r_.root]+list(r_.root.children_recursive)]; wt=mat('beam_dr',(.75,.88,1),.3,emit=1.4)
    V_,F=[],[]
    for p in P:
        d=V((rr.normal(0,.5),rr.normal(0,.5),rr.uniform(.3,1))).normalized(); l=rr.uniform(.012,.050); a=.0022; b_=len(V_); q_=d.orthogonal().normalized()*a; u_=d.cross(q_).normalized()*a; V_+=[p+q_,p+u_,p-q_,p-u_,p+d*l]; F+=[(b_,b_+1,b_+4),(b_+1,b_+2,b_+4),(b_+2,b_+3,b_+4),(b_+3,b_,b_+4)]
    meshob('spl',V_,F,wt,None,smooth=False)
    area((-2.6,13.4,3.4),(0,16,.9),(.42,.70,1),420,.9); area((2.8,14.6,2.6),(.6,16,.9),(.55,.78,1),320,.8); area((0,18.6,3.0),(0,16,.9),(.55,.72,1),120,.8)
    camera((.10,20.5,3.55),(.10,15.88,.86),46,None,None,.04); upd(); K=dict(RAIN,dens=.04,start=6.5,seed=9,glows=[(*P_((-.02,16.42,z(0,16)+.13)),.14,(1,.60,.26),1.0)])
if w=='15':   # at the window, the camera comes up
    s=V9_(amb=(.05,.09,.17),amb_e=.8); wd=ph('brown_planks_04',1,sc=.9,wet=.35,tint=(.55,.42,.33),bump=1.3); fr=paint('fr',(.10,.045,.028),(.03,.025,.02),.6); [box((sx*1.55,.0,1.5),(2.0,.12,4),wd,None,.01) for sx in(-1,1)]; box((0,0,.30),(1.2,.12,1.2),wd,None,.01); box((0,0,3.1),(1.2,.12,1.4),wd,None,.01); window_(None,0,-.02,1.62,1.08,1.42,fr,glassm(.05),rows=1,cols=1,curt=fabric('cu',(.16,.045,.03))); box((0,2.4,1.6),(6,.02,5),mat('bkd',(.05,.028,.018),1),None,0); wetglass(lambda u,v:((-.5+1.0*u,-.012,.95+1.3*v),(0,-1,0)),500,5,clear=lambda u,v:.18<u<.82 and .18<v<.80)
    h=rohan(cam=False); bend(h,{**STAND,'reach.R':((-.105,-.25,1.40),(-.8,.35,-.6),(.42,-.55,.70),(1,-.2,-.1),(56,20)),'reach.L':((.115,-.25,1.40),(.8,.35,-.6),(-.42,-.55,.70),(-1,-.2,-.1),(56,20)),'head':(12,0,0),'neck01':(8,0,0)}); h.face(**{**AF,'eye_left_opened_up':1.9,'eye_right_opened_up':1.9,'mouth_open':.45}); big_eyes(h,1.12); place(h,(0,.44,0),0); dslr(None,(.005,.17,1.44),(R(6),0,0)); area((0,.20,1.47),(0,.40,1.62),(.55,.80,1),1.6,.05)
    area((-1.0,-1.6,2.4),(0,.3,1.5),(.45,.70,1),60,.5); area((1.2,1.4,1.9),(0,.4,1.6),(1,.55,.25),40,.4); area((.5,-1.2,1.5),(0,.4,1.6),(1,.74,.50),20,.3)
    camera((.12,-1.75,1.36),(0,.2,1.56),40,None,None,.03); upd(); K=dict(fog=(.05,.09,.15),dens=.03,start=2.5,rain=1.1,far=.1,seed=12,vig=.6,glows=[])
if w=='16':   # on the screen the chair is not empty
    s=V9_(amb=(.07,.12,.24),amb_e=1.1); z,c,t,k=yard(house=False,oy=16,kp={'neck01':(-8,0,34),'head':(-20,0,44),'spine01':(4,0,12)}); r_=rohan(cam=False); seatpose(r_,**{'neck01':(-8,0,-34),'head':(-20,0,-44),'spine01':(0,0,-14)}); r_.face(**{**SM,'eye_left_opened_up':1.4,'eye_right_opened_up':1.4}); teeth(9); big_eyes(r_,1.12); hp=(r_.root.matrix_world@r_.B['upperleg01.L'].head).z; place(r_,(.62,16.0,z(.6,16)+.55-hp),-84); hr=head_(r_)
    area((-2.6,13.4,3.4),(0,16,.9),(.42,.70,1),420,.9); area((2.8,14.6,2.6),(.6,16,.9),(.55,.78,1),300,.8); area((.5,18.0,1.5),(hr.x,hr.y,hr.z),(1,.82,.60),46,.3); area((-.7,18.0,1.4),(-.5,16,1.4),(1,.72,.45),30,.3)
    camera((.10,20.5,3.45),(.13,15.98,1.06),64,None,None,.04); upd(); K=dict(RAIN,dens=.04,start=6.5,seed=9,vig=.7,glows=[]); post=lambda p:hud(p,'ZOOM 12x')
shoot('q'+w,**K); post and post(O+'q'+w+'_t.png'); print('P',w,round(time.time()-t0))
