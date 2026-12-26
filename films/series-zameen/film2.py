"""Ep 25 zameen mat chhoona P2. film2.py <shots> <W> <spp> [secs|all] [outdir] -> f2/<shot>/%04d.png, 12 poses/s"""
import film1 as F1; from film1 import *; from comic2lib import *
O='/home/claude/b3d/f2'; DUR={'01':4.2,'02':7.9,'03':7.2,'04':7.2,'05':4.6,'06':4.3,'07':4.7,'08':3.7,'09':6.3,'10':3.4,'11':4.5,'12':8.8}
F1.DUR=DUR; F1.VO=json.load(open('/home/claude/b3d/vo2.json')); D3=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b))
def build(n):
    global s
    kit.FOGD={'03':.036,'12':.008}.get(n,.045); s=reset(); cam=camera(); E=F1.env(n); talk=lambda sp,u: float(E[sp][min(len(E[sp])-1,int(u*100)+4)]) if sp in E else 0
    if n=='01':
        T=room(); M=Person('maa'); B=Person('bittu'); hide(B); K=light('k',(-1.3,-2.0,.9),(0,0,1.8),(1,.50,.20),52,.35); light('r',(1.9,1.1,2.6),(0,.1,1.9),COOL,130,.6); light('b',(-1.9,-1.4,2.2),(-.5,-1,1.6),COOL,40,.5)
        def f(u):
            tk=talk('maa',u); g=ss(2.6,4.0,u); k=u/DUR[n]; M.pose(pos=(.10,lp(.22,-.06,ss(0,3.6,u)),0),scale=1.36,mouth=(.03+.45*tk,lp(.75,1.05,g)-.15*tk,lp(1.1,1.8,g)),lid=blk(u,.25),pupil=lp(.6,.32,ss(1,4,u)),brow=(.5,-.3),head=(.16+.03*math.sin(u*1.3),lp(.05,.36,ss(.3,3.8,u)),-.08),gaze=(-.25,-.30))
            B.pose(pos=(-.40,-1.02,.34),scale=.86,yaw=pi-.55,head=(-.32+tr(u,.01),0,-.10),shrug=.06+.02*ss(1,2,u),lid=1); K.data.energy=52*flk(u*.8); aim(cam,(.18,-2.55+.22*k,1.62),(.02,0,1.80),40,.05*k,focus=(.1,-.3,2.0),f=2.8)
    if n=='02':
        T=room(); M=Person('maa'); B=Person('bittu'); hide(B); K=light('k',(-1.5,-2.6,1.5),(0,0,1.2),WARM,90,.6); light('r',(1.9,1.1,2.5),(.2,.2,1.5),COOL,120,.6)
        def f(u):
            tk=talk('maa',u); bt=talk('bittu',u); a=ss(2.2,2.8,u); pat=.05*max(0,math.sin((u-2.9)*4.2))*(ss(2.9,3.1,u)-ss(4.9,5.2,u)); to=ss(2.75,2.9,u); cold=ss(4.2,4.6,u)
            M.pose(pos=(lp(.42,.30,a),lp(.38,.10,a),0),scale=1.30,yaw=-.15,mouth=(.02+.40*tk,.9-.15*tk,1.3),lid=.75*blk(u,1.4,5.6),pupil=.5,head=(.24,.16+.10*a,-.25),gaze=(-.35,-.5),hr=D3((-.27,-.10,.62),(-.33,-.50,1.36+pat),a),curl=(lp(.35,.25,a),.35),handR=(1.30,0,.45) if a>.5 else None)
            B.pose(pos=(-.22,-.42,0),scale=.86,mouth=(.02+.55*bt,lp(.45,.32,to),-.7),lid=lp(1,.35,to*(1-cold))*blk(u,.9,6.4),brow=(1,1),gaze=(lp(.35,.75,cold)*(1-.6*ss(0,.2,u)*(1-to)),.45*(1-to)+.2),head=(.02+.10*to-1.2*pat,lp(0,-.06,to),.06+tr(u,.012)*cold),shrug=.04+.05*to,hr=(-.10+tr(u,.008)*cold,-.30,.86),hl=(.12+tr(u,.008)*cold,-.30,.84),curl=(1,1)); K.data.energy=90*flk(u*.8)*(1-.25*cold); k=u/DUR[n]; aim(cam,(lp(.05,-.12,cold),lp(-3.9,-2.9,ss(3.8,7.6,u)),lp(1.35,1.42,cold)),(lp(.06,-.10,cold),0,lp(1.24,1.30,cold)),40,-.02,focus=(-.2,-.6,1.3),f=4)
    if n=='03':
        T=room(ce=6); e,q=cot(T,(0,0,.62),top=6); st=mat('stn',(.16,.16,.155),.85,var=((.07,.08,.075),6,.25),bump=('noise',20,.8,.02)); sphere('stone',None,(-.02,-.16,.73),st,fn=lambda v:V((v.x*.17,v.y*.13,v.z*.10))*(1+.25*noise.noise(v*1.7)),n=40); tube('sr',[(-.02+.175*math.cos(a),-.14,.73+.108*math.sin(a)) for a in [2*pi*j/14 for j in range(14)]],.008,T.rope,cyc=True)
        g=pic('note','/home/claude/b3d/tex/note.png',.78,.52,rough=.9,emit=.04,fog=False); g.rotation_mode='XYZ'; lu=light('u',(.7,.6,-.7),(0,.1,.7),WARM,50,.3); K=light('k',(-1.0,-1.0,2.2),(0,0,.7),WARM,40,.3); light('m',(1.6,.9,3.0),(0,0,.7),COOL,70,.7)
        def f(u):
            k=u/DUR[n]; op=ss(2.3,3.3,u); g.scale=(1,1,lp(.16,1,op)); g.location=(.02,lp(-.02,.14,op),.70+.02*math.sin(u*3)*(1-op)); g.rotation_euler=(-pi/2+.25*(1-op),0,.10+.02*math.sin(u*2)); lu.data.energy=50*(1-ss(.5,3,u))*flk(u); K.data.energy=40*flk(u*.8); z=ss(3.4,6.9,u); aim(cam,(lp(.10,.02,z),lp(-.95,-.10,z),lp(2.95,2.42,z)),(.02,lp(-.05,.13,z),.68),50,lp(.16,.05,z),focus=(0,.12,.72),f=5.6)
    if n=='04':
        T=room(props=True); L=T.lantern((0,.55,2.30),34); pots(T,-1.6,1.05,n=3); mt=weave(mat('matt',(.42,.17,.06),.9,checker=((.60,.44,.20),9,'UV'),bump=('noise',30,.5,.01)),(140,140)); mesh('mat',[(-1.35,-1.1,.012),(1.35,-1.1,.012),(1.35,.55,.012),(-1.35,.55,.012)],[(0,1,2,3)],mt,uvs=[(0,0),(1,0),(1,.6),(0,.6)],solid=.01)
        sit=dict(feet=((-.20,-.34,.40,.6),(.20,-.34,.40,.6))); M=Person('maa'); B=Person('bittu'); hide(B); U=Person('munni'); [setattr(o,'hide_render',True) for o in U.doll.children]; bowl(T,(-.36,-.62,.03)); bowl(T,(.36,-.62,.03)); bowl(T,(0,-.38,.03),False)
        light('k',(-1.6,-3.0,2.0),(0,0,.8),WARM,85,.8); light('f',(1.6,-2.8,1.4),(0,0,.8),(1,.8,.65),28,1.2); light('r',(2.1,.9,2.4),(0,0,1.1),COOL,60,.7)
        def f(u):
            tk=talk('maa',u); bt=talk('bittu',u); tn=ss(2.7,3.0,u); eat=math.sin(u*3.2)*(1-ss(2.7,2.9,u)); lk=ss(5.3,5.6,u); g=ss(6.0,6.9,u)
            M.pose(pos=(0,.35,-.34),scale=1.12,mouth=(.02+.42*tk,lp(.7,.95,g)-.15*tk,lp(1.0,1.5,g)),lid=lp(.85,1,tn)*blk(u,1.6),pupil=lp(.6,.42,tn),head=(lp(.16,.10,tn),.10*tn,lp(.05,-.34,tn)),gaze=(lp(0,-.30,tn),-.15),hr=(-.12,-.34,.80),hl=(.12,-.34,.80))
            B.pose(pos=(-.80,-.30,-.32),scale=.84,yaw=.65,mouth=(.04+.5*bt,.42,-.3),lid=blk(u,3.1),brow=(.5,.8),gaze=(.55,.25),head=(-.10,0,.25),hr=(-.20,-.42,.72+.05*eat),hl=(.16,-.42,.70),curl=(.8,.8),**sit); U.pose(pos=(.80,-.30,-.24),scale=.70,yaw=-.65,mouth=(0,.4,.2),lid=lp(.75,1,lk),gaze=(-.5,lp(-.4,.10,lk)),head=(lp(.16,-.02,lk),0,-.1-.15*lk),hr=(-.16,-.40,.74+.05*math.sin(u*3.6)*(1-lk)),hl=(.16,-.40,.74),curl=(.8,.8),**sit)
            sway(L,(0,.55,2.30),.03*math.sin(u*1.3)); L.lamp.data.energy=34*flk(u); k=u/DUR[n]; aim(cam,(0,-4.5+.8*k,1.80-.1*k),(0,0,.98+.10*k),40,0,focus=(0,0,1.2),f=5.6)
    if n=='05':
        T=room(); U=Person('munni'); [setattr(o,'hide_render',True) for o in U.doll.children]; B=Person('bittu'); hide(B); K=light('k',(-1.4,-2.4,1.5),(0,0,1.1),WARM,72,.5); light('r',(1.8,1.1,2.2),(.2,0,1.1),COOL,110,.6)
        def f(u):
            tk=talk('munni',u); a=ss(0,.4,u); z=ss(3.65,3.85,u); U.pose(pos=(lp(.46,.34,a),-.05,0),scale=.80,yaw=lp(-.55,-.75,a)+.45*z,mouth=(.02+.40*tk*(1-z),lp(.35,.75,z),lp(.1,1.4,z)),lid=lp(.80,1,z)*blk(u,2.2),pupil=lp(.7,.42,z),gaze=(lp(-.25,.10,z),.05),head=(-.02,.10-.08*z,lp(-.30,.10,z)),hr=(-.10,-.40,lp(.80,1.22,a)-.10*z),hl=(.20,-.22,.70),curl=(.3,.4),handR=(.2,pi,.5) if a>.4 else None)
            B.pose(pos=(-.40,.02,0),scale=.88,yaw=.20,mouth=(.05+.12*ss(2.6,3.0,u),.4,-.5),lid=blk(u,1.3),brow=(.5+.5*ss(2.0,2.6,u),.8),gaze=(lp(.55,.72,ss(2.5,2.8,u)),-.15),head=(.10,.12,.10),shrug=.03); K.data.energy=72*flk(u*.8); k=u/DUR[n]; aim(cam,(.02+.10*k,-3.15+.35*k,1.22),(.0+.10*k,0,1.14),46,.03,focus=(.2,-.3,1.1),f=2.8)
    if n in('06','08','09'):
        T=room(ce=6); e,q=cot(T,(0,0,.62),top=6); quilt(q); B=Person('bittu'); hide(B); light('m',(-1.7,.8,2.9),(0,0,.9),COOL,145,.7); K=light('k',(1.4,-.4,1.75),(0,.15,1.05),WARM,22,.28)
        if n=='06':
            def f(u):
                a=ss(1.5,1.8,u); sc=.75*math.sin((u-1.8)*1.5)*a; lying(B,mouth=(0,.35,-.4),lid=0,brow=(.3+.3*a,.8*a),gaze=(.2+.6*sc,.1),head=(0,0,.10+.10*a),hr=(-.17,-.30,1.02+.012*math.sin(u*2)),hl=(.17,-.30,1.02+.012*math.sin(u*2))); up,lo=B.eyes[1][2:4]; o_=.60*a*blk(u,3.0); up.rotation_euler=(math.radians(20-78*o_),0,0); lo.rotation_euler=(math.radians(-12+58*o_),0,0)
                for o in up.parent.children:
                    if o.name.startswith('gl'): o.hide_render=o_<.42
                k=u/DUR[n]; aim(cam,(.12,-.25,3.30-.35*k),(.02,.03,.90),45,.10+.05*k,focus=(.1,.1,1.25),f=4)
        if n=='08':
            dm=mat('drop',(.72,.78,.74),.05,coat=1); B.pose(pos=(0,0,0)); dr=sphere('dr',None,(0,0,0),dm,fn=lambda v:V((v.x*.042,v.y*.036,v.z*.020)),n=24); ds=[sphere('ds',(.006,.006,.006),(0,0,0),dm,n=10) for _ in range(6)]; df=sphere('df',None,(0,0,0),dm,fn=lambda v:V((v.x*.030*(1-.5*max(0,v.z)),v.y*.030*(1-.5*max(0,v.z)),v.z*.048)),n=24); TL=1.45
            def f(u):
                h=ss(TL,TL+.08,u); x=ss(TL+.35,TL+.7,u); lying(B,mouth=(lp(.02,.12,h),.32,-.5),lid=lp(.62,1,h)*(1-.95*(ss(TL-.02,TL+.03,u)-ss(TL+.12,TL+.22,u))),brow=(lp(.3,1.1,h),1),gaze=(lp(.1+.4*math.sin(u*2),.45,h),lp(0,-.35,h)+.9*x),head=(0,0,.05-.12*h),pupil=lp(1,.6,h)); c=B.hc.matrix_world; p=c@V((.185,FY(.185,-.095)-.012,-.095)); dr.location=p; dr.scale=(h,h,h+.001) if h>0 else (.001,)*3
                for i,o in enumerate(ds): a=i*1.05; o.location=p+V((math.cos(a)*(.03+.06*ss(TL,TL+.3,u)),math.sin(a)*(.03+.06*ss(TL,TL+.3,u)),.02+.10*math.sin(pi*min(1,max(0,(u-TL)/.35))))); o.hide_render=u<TL
                z=max(0,2.6*(1-max(0,(u-TL+.55)/.55)**2)) if u<TL else 0; df.location=p+V((0,0,z)); df.hide_render=u>=TL or u<TL-.55; k=u/DUR[n]; aim(cam,(.14,-.28,2.95-.33*ss(0,3.4,u)),(.03,.02,1.0),46,.10,focus=p,f=4)
        if n=='09':
            sk=mat('silk',(.86,.90,.87),.2,coat=1); S1=[Tube('sk',3,.0028,sk,res=1) for _ in range(9)]; S2=[Tube('s2',4,.0026,sk,res=1,ru=4) for _ in range(7)]
            def f(u):
                a=ss(.2,.8,u); pull=ss(1.0,2.0,u); sp=lp(.05,.6,pull); lying(B,mouth=(.10+.08*math.sin(u*7)*pull,.4,-.5),lid=blk(u,.35),brow=(1.1,1),gaze=(lp(.3,-.70,a)+.65*ss(4.2,4.6,u),lp(-.3,.10,a)+.75*ss(4.2,4.6,u)),head=(0,0,lp(0,-.16,a)-.0),hr=(lp(-.10,-.54,pull),lp(-.44,-.40,pull),lp(1.20,1.42,pull)+.01*math.sin(u*9)*pull) if a>.3 else D3((-.17,-.30,1.02),(-.10,-.44,1.20),a/.3),handR=(.15,pi,-.5) if a>.3 else None,curl=(lp(.7,.28,a),1.05),spread=(sp,0),pupil=.6); h=B.hand[0].e.matrix_world
                fn=lambda i,d: h@V(((-.047+.031*i)*(1+sp*1.6),-.04,-.20-d)); vis=pull>.02
                for j,t_ in enumerate(S1): i=j%4; m=(i+1+j//4)%4; A_,B_=fn(i,-.05*(j//4)),fn(m,-.03*(j%3)); t_.set([A_,A_.lerp(B_,.5)+V((0,0,-.02*(1-pull))),B_]); t_.o.hide_render=not vis
                for j,t_ in enumerate(S2): A_=fn(j%4,.0); t_.set([A_,A_+V((.015*(j-3),.05,.45)),A_+V((.03*(j-3)+.03*math.sin(u*2+j),.10,1.4)),A_+V((.05*(j-3),.16,3.0))]); t_.o.hide_render=not vis
                k=u/DUR[n]; aim(cam,(.02,-.30,3.40-.55*k),(-.10+.10*k,.10,1.05),44,.08+.04*k,focus=h@V((0,0,-.12)),f=5.6)
    if n=='07':
        T=room(win=(.35,1.55,1.15,2.10)); T.moon((3,6,5),3.0); mn=sphere('mo',(1.1,1.1,1.1),(1.9,14,2.6),emis('mom',(.75,.92,1),1.6),n=40); mn.visible_shadow=False; e,q=cot(T,(.25,.25,.70),top=3.0,yaw=pi/2-.10); mesh('qq',[(-.44+.088*i,-.55+.09*j,.07+.035*math.sin(i*1.7)*math.sin(j*1.3)+.05*math.exp(-((i-8)/2)**2)) for j in range(14) for i in range(11)],[(j*11+i,j*11+i+1,j*11+i+12,j*11+i+11) for j in range(13) for i in range(10)],q,e,solid=.02,uvs=[(i/10,j/13) for j in range(14) for i in range(11)],sub=1); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.62,.10),e)
        gl=mat('bgl',(.55,.015,.02),.3); gd=mat('bgd',(.85,.55,.16),.3,metal=.9); bn=[]
        for i in range(5): o=empty('bn',None,(.05+.05*i,-.55-.03*i,.012+.012*i)); tube('bn',[(.075*math.cos(a),.075*math.sin(a),0) for a in [2*pi*j/12 for j in range(12)]],.0095,(gl,gd)[i%2],o,cyc=True); bn.append(o)
        light('m',(2.2,1.3,2.6),(.2,.2,.8),COOL,150,.5); light('k',(-1.8,-2.2,.9),(.2,.2,.7),WARM,22,.4); light('t',(0,-1.5,2.5),(.2,-.4,0),COOL,40,.5)
        def f(u):
            a=math.exp(-u*.18); w=math.sin(u*2.6); e.location=(.25+.16*a*w,.25,.70+.02*a*w*w); e.rotation_euler=(0,.05*a*w,pi/2-.10+.03*a*w); r=bn[4]; j=ss(0,1.6,u); r.location=(lp(.75,.25,j),lp(-.35,-.70,j),.012+.06*(1-j)); r.rotation_euler=(1.35*(1-j)*math.cos(u*9),1.2*(1-j)*math.sin(u*9),0); k=u/DUR[n]; z=ss(2.4,4.6,u); aim(cam,(-.35+.2*k,-4.1+.9*k,1.55),(.15,.1,lp(1.0,.86,z)),40,-.05,focus=(.2,0,.8),f=5.6)
    if n in('10','11'):
        CE=3.05; T=room(ce=CE); F=Person('fake'); base=dict(rot=(0,pi,0),lid=1,brow=(.5,-.9))
        if n=='10':
            e,q=cot(T,(0,-.15,.50),top=CE,L=1.9,W=1.0,yaw=pi/2); B=Person('bittu'); hide(B); g=lambda i,j: (-.92+.11*j,-.60+.075*i,.55+.46*math.exp(-((i-6)/4.2)**4)*min(1,.5+.1*j)+.016*math.sin(i*2+j)); mesh('qq',[g(i,j) for j in range(9) for i in range(13)],[(j*13+i,j*13+i+13,j*13+i+14,j*13+i+1) for j in range(8) for i in range(12)],q,None,solid=.03,uvs=[(i/12,j/12) for j in range(9) for i in range(13)],sub=2)
            K=light('k',(1.5,-2.4,.6),(.2,.2,CE-.8),(1,.55,.24),105,.4); R=light('r',(2.2,1.3,1.9),(0,.4,CE-.6),COOL,110,.6); light('b',(-1.6,-2.2,2.4),(.4,-.2,.9),COOL,46,.6)
            def f(u):
                u+=1.75; a=1; g_=ss(2.6,3.4,u); cr=ss(3.0,4.9,u); F.pose(**base,pos=(.18,.45-.10*cr,CE),scale=1.0,hip=-.02,lean=(.95,0,0),head=(-.98,.10*math.sin(u*1.1),lp(.5,-.12,ss(1.9,2.5,u))),mouth=(lp(.05,.45,g_),lp(1.0,1.5,g_),1.9),hr=(-.98,-.62-.14*cr,.06),hl=(.95,-.95+.10*cr,.06),handR=(1.45,0,-.5),handL=(1.45,0,.5),curl=(.25+.1*math.sin(u*7)*cr,.25),spread=(.55,.55),poleR=(-.7,.25,1.2),poleL=(.7,.25,1.2))
                B.pose(pos=(-.80,-.15,.74),rot=(-pi/2,0,-pi/2),scale=.80,lid=1,mouth=(lp(.05,.45,ss(1.7,2.0,u)),.4,-.5),brow=(1.1,1),gaze=(0,.15),pupil=.5,head=(tr(u,.008)*a,0,0),hr=(-.17,-.30,1.02),hl=(.17,-.30,1.02),curl=(1.05,1.05)); [setattr(o,'hide_render',True) for f_ in B.foot for o in f_.children]
                K.data.energy=lp(26,105,a)*flk(u); R.data.energy=lp(30,110,a); k=ss(1.8,4.9,u); aim(cam,(lp(.45,.10,a),lp(-2.7,-4.5,a)+.75*k,lp(1.35,1.45,a)),(lp(.40,.08,a),lp(-.1,.1,a),lp(.95,1.62,a)+.18*k),38,.03+.03*k,focus=D3((.4,-.2,.95),(.2,.2,CE-.8),a),f=5.6)
        else:
            K=light('k',(-.9,-1.7,.75),(0,0,CE-1.75),(1,.50,.20),44,.35); light('r',(1.4,.9,CE-1.0),(0,0,CE-1.6),COOL,95,.5); light('r2',(-1.5,.8,CE-1.4),(0,0,CE-1.6),(.35,.75,1),50,.5)
            def f(u):
                d=ss(0,1.0,u); tk=talk('maa',u); g_=ss(3.0,4.2,u); F.pose(**base,pos=(0,0,lp(CE+.55,CE,d)),scale=1.12,head=(-.05,lp(-.15,.22,ss(.6,3.4,u)),.05*math.sin(u*1.5)),mouth=(.16+.5*tk+.55*g_,lp(1.35,1.6,g_),2.0),hr=(-.75,-.42-.1*g_,1.05),hl=(.75,-.42-.1*g_,1.10),curl=(.5-.2*g_,.5-.2*g_),spread=(.4,.4)); K.data.energy=44*flk(u); k=ss(1.0,4.4,u); aim(cam,(.02,-2.75+.55*k,CE-2.05),(0,0,CE-1.80),44,.05+.05*k,focus=(0,-.3,CE-1.7),f=2.8)
    if n=='12':
        T=room(); M=Person('maa'); bk=mat('sk8',(0,0,0),1); pots(T,-1.7,1.1,n=2,seed=5); LG=[]
        for sx in(-1,1):
            for q,(a,l) in enumerate(((1.05,1.0),(.45,1.12),(-.15,1.08),(-.65,.95))): t_=Tube('sl',5,.046,bk); o=t_.o; o.visible_camera=o.visible_diffuse=o.visible_glossy=False; LG.append((t_,sx,q,a,l*1.15))
        d=bpy.data.lights.new('sp','SPOT'); d.color=(1,.78,.50); d.energy=950; d.shadow_soft_size=.02; d.spot_size=1.4; o=link(bpy.data.objects.new('sp',d)); o.location=(-.25,-3.6,.75); o.rotation_euler=(V(o.location)-V((.05,.4,1.45))).to_track_quat('Z','Y').to_euler(); dawn(T); light('r',(1.9,.8,2.3),(0,0,1.3),(1,.85,.65),60,.6)
        def f(u):
            tk=talk('maa',u); g_=ss(7.4,8.4,u); M.pose(pos=(.02,-.10,0),scale=1.10,mouth=(.03+.42*tk,lp(.7,.95,g_)-.15*tk,lp(1.1,1.75,g_)),lid=.95*blk(u,1.4,4.6),pupil=lp(.9,.45,g_),head=(.04,lp(.03,.14,ss(2.7,3.2,u))+.10*g_,.05*math.sin(u*1.2)*(1-g_)),hip=.004*math.sin(u*2),hr=(-.10,-.32,.84),hl=(.10,-.32,.82))
            for t_,sx,q,a,l in LG:
                x=ss(5.3+.16*q+(.08 if sx>0 else 0),6.2+.16*q,u); w=.10*math.sin(u*2.3+q*1.3+sx)*x; al=lp(-1.35,a,x)+w; l=l*lp(.05,1,x); b=V((sx*.10,.16,.95)); el=b+V((sx*math.cos(al+.55)*.52*l,0,math.sin(al+.55)*.52*l)); tp=el+V((sx*math.cos(al-.75)*.66*l,0,math.sin(al-.75)*.66*l)); t_.set([b,b.lerp(el,.6)+V((0,0,.03*x)),el,el.lerp(tp,.55),tp],[1.1,.8,.9,.55,.12]); t_.o.hide_render=x<.02
            z=ss(4.9,6.2,u); aim(cam,(0,lp(-2.75,-4.15,z)+.35*ss(6.6,8.8,u),lp(1.62,1.38,z)),(.03,.3,lp(1.62,1.46,z)),38,0,focus=(0,-.3,1.5),f=5.6)
    return f
if __name__=='__main__':
    W=int(sys.argv[2]); spp=int(sys.argv[3]); sel=sys.argv[4] if len(sys.argv)>4 else 'all'; out=sys.argv[5] if len(sys.argv)>5 else O
    for n in sys.argv[1].split(','):
        N=int(DUR[n]*FPS); os.makedirs(f'{out}/{n}',exist_ok=True); fr=range(N) if sel=='all' else [int(float(x)*FPS) for x in sel.split(',')]; fr=[i for i in fr if i<N and not os.path.exists(f'{out}/{n}/{i:04d}.png')]
        if not fr: continue
        f=build(n); s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.cycles.samples=spp
        for i in fr:
            t=time.time(); f(i/FPS); bpy.context.view_layer.update(); s.cycles.seed=i; q=f'{out}/{n}/_t.png'; s.render.filepath=q; bpy.ops.render.render(write_still=True); grade(q); os.replace(q,f'{out}/{n}/{i:04d}.png'); print('FR',n,i,round(time.time()-t,1),flush=True)
