"""Ep 28 zameen mat chhoona P5 (last): 11 key frames (12 = replay of e11). comic5.py <ids> <scale> <samples>"""
import kit; from comic2lib import *; from comic3 import cocoon,bundle,webs,store
from comic4 import walk,night,run,creep
import time
WARM=(1,.60,.28); COOL=(.42,.78,1); G0=-GH
def nodoll(U): [setattr(o,'hide_render',True) for o in U.doll.children]
def low(moon=(-2,-3,8),e=2.2,**k): T=Set(deck=None,huts=False,**k); ground(T); T.moon(moon,e); return T
def tears(P,ys=(0,1),x=.135):
    tm=mat('tear',(.75,.85,.9),.05,coat=1)
    for y in ys:
        for sx in(-1,1): z=-.13-.06*y; sphere('tr',(.012,.008,.020),(sx*x,FY(x,z)-.004,z),tm,P.hc,n=14)
def box(c,sz,m,par=None,b=.01): X,Y,Z=[q/2 for q in sz]; o=mesh('bx',[(-X,-Y,-Z),(X,-Y,-Z),(X,Y,-Z),(-X,Y,-Z),(-X,-Y,Z),(X,-Y,Z),(X,Y,Z),(-X,Y,Z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,par,smooth=False); o.location=c; q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=2; return o
def flat(wy=1.5,x=2.6,ce=3.0,win=(-.95,.45,1.10,2.20),seed=4):   # a small rented room in the city, fourth floor
    T=Set(deck=None,huts=False,jungle=False); wl=mat('cw',(.16,.30,.33),.85,var=((.11,.22,.25),1.6,.3),bump=('noise',14,.35,.01)); lo=mat('cwl',(.30,.11,.075),.7,var=((.20,.07,.05),2,.3)); fl=mat('cfl',(.30,.24,.18),.35,checker=((.16,.12,.10),2.4,'Object'),coat=.3); cm=mat('cce',(.42,.42,.38),.95,var=((.26,.25,.22),1.4,.3),bump=('noise',10,.3,.01)); wd=mat('cwd',(.20,.10,.05),.5)
    P=[(-x,x,-.05,ce)] if not win else [(-x,win[0],-.05,ce),(win[1],x,-.05,ce),(win[0],win[1],-.05,win[2]),(win[0],win[1],win[3],ce)]
    for a,b,c,d in P: mesh('w',[(a,wy,c),(b,wy,c),(b,wy,d),(a,wy,d)],[(0,1,2,3)],wl)
    for sx in(-1,1): mesh('ws',[(sx*x,-4,0),(sx*x,wy,0),(sx*x,wy,ce),(sx*x,-4,ce)],[(0,1,2,3)],wl)
    box((0,wy-.01,.10),(2*x,.04,.20),lo); box((0,-1.2,-.05),(2*x,5.6,.1),fl); box((0,-1.2,ce+.05),(2*x,5.6,.1),cm)
    if win:
        a,b,c,d=win; X=(a+b)/2
        for p,q in(((X,wy-.02,c),(b-a+.16,.12,.07)),((X,wy-.02,d),(b-a+.16,.12,.07)),((a,wy-.02,(c+d)/2),(.07,.12,d-c)),((b,wy-.02,(c+d)/2),(.07,.12,d-c)),((X,wy-.01,(c+d)/2),(.04,.06,d-c))): box(p,q,wd)
        ir=mat('gr',(.05,.05,.05),.5,metal=.6); [tube('gr',[(a+(b-a)*i/7,wy+.05,c),(a+(b-a)*i/7,wy+.05,d)],.010,ir,ru=1) for i in range(1,7)]
        rr=random.Random(seed); C=[emis('cl%d'%i,c_,s_) for i,(c_,s_) in enumerate((((1,.62,.25),5),((1,.82,.55),4),((.55,.85,1),3)))]; bd=[emis('bd%d'%i,c_,1) for i,c_ in enumerate(((.012,.024,.038),(.018,.034,.052)))]
        for i in range(11):
            bx=-6+i*1.15+rr.uniform(-.3,.3); y=wy+7+rr.uniform(0,3); h=rr.uniform(1.4,4.0); w=rr.uniform(.8,1.3); box((bx,y,h/2-2),(w,.6,h+4),bd[i%2])
            for u in range(4):
                for v in range(int((h+1)/.42)):
                    if rr.random()<.42: box((bx-w/2+w*(u+.5)/4,y-.32,h-.3-v*.42),(w*.12,.02,.17),C[rr.choice((0,0,1,2))],None,.001)
    return T
def bed(c=(0,0,.45),L=2.0,W=1.05,yaw=0):
    e=empty('bed',None,c); e.rotation_euler=(0,0,yaw); wd=mat('bwd',(.22,.105,.045),.45,var=((.12,.055,.025),5,.3),coat=.3); mt=mat('mtr',(.52,.47,.40),.95); box((0,0,-.06),(W+.08,L+.08,.12),wd,e); box((0,0,.06),(W,L,.16),mt,e,.05); box((0,L/2+.06,.22),(W+.12,.07,.75),wd,e)
    for sx in(-1,1):
        for sy in(-1,1): box((sx*W/2,sy*L/2,-.28),(.08,.08,.36),wd,e)
    return e,weave(mat('quilt2',(.12,.20,.42),.9,sheen=.3,checker=((.55,.42,.20),6,'UV'),bump=('noise',25,.5,.01)),(170,170))
if __name__=='__main__':
    which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3])
    def go(n):
        s.render.resolution_x=int(1080*SC); s.render.resolution_y=int(1920*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/h{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t),flush=True)
    for n in which:
        kit.FOGD={'01':.030,'05':.022,'08':.006,'09':.01,'10':.01}.get(n,.036); s=reset(); cam=camera()
        if n=='01':   # the jump, Munni on his back
            T=night(e=3.2,moon=(-2,-4,6)); walk(T,.55,8); vines(T,(-4,4),2,8,n=18,top=8,lo=1.8,hi=4.5)
            B=Person('bittu'); hide(B); B.pose(pos=(-.12,-.80,-1.30),scale=.92,lean=(.10,0,0),lid=1,pupil=.5,brow=(1.2,1.1),mouth=(.85,.55,-.5),head=(-.02,.05,0),gaze=(0,-.35),hr=(-.62,-.22,1.22),hl=(.62,-.22,1.20),curl=(.1,.1),spread=(.6,.6),feet=((-.15,-.28,.20,.5),(.15,-.10,.08,.7)),shrug=.05)
            U=Person('munni'); nodoll(U); U.pose(pos=(.30,-.52,-.78),scale=.74,lean=(.10,.10,0),lid=1,pupil=.45,mouth=(.02,.75,1.3),brow=(.5,.1),head=(.05,.16,0),gaze=(0,0),hr=(-.40,-.40,.72),hl=(.18,-.42,.80),curl=(.9,.9),feet=((-.24,-.35,.25,.3),(.24,-.35,.25,.3)))
            F=Person('maa'); F.pose(pos=(-.12,.95,.0),scale=1.22,lean=(.40,0,0),lid=1,pupil=.26,mouth=(.65,1.0,1.4),brow=(.4,-.9),head=(-.10,-.22,0),gaze=(.05,-.3),hr=(-.62,-.85,.92),hl=(.62,-.85,.98),curl=(.35,.35),spread=(.6,.6))
            light('u',(.3,-2.2,-3.0),(0,-.5,-.4),(1,.55,.24),190,.6); light('k',(-1.6,-3.0,.2),(0,-.6,-.2),WARM,90,.6); light('r',(1.9,.6,1.6),(0,-.3,.1),COOL,180,.6); aim(cam,(.10,-4.7,-1.15),(.02,-.2,.12),43,.08,focus=(0,-.9,0),f=8); go(n)
        if n=='02':   # bare feet on the ground
            T=low(); B=Person('bittu'); hide(B); B.pose(pos=(0,0,G0),scale=.95,hip=-.30,lean=(.40,0,0),lid=1,pupil=.62,brow=(1.2,.9),mouth=(.28,.45,-.3),head=(-.02,.04,0),gaze=(.10,-.50),hr=(-.30,-.52,.10),hl=(.32,-.50,.10),handR=(1.35,0,.1),handL=(1.35,0,-.1),curl=(.1,.1),spread=(.6,.6),feet=((-.17,-.22,0,0),(.17,-.18,0,0)))
            rr=random.Random(5); dm=mat('dust',(.12,.09,.055),1)
            for i in range(60): a=rr.uniform(0,6.28); R=rr.uniform(.35,.9); sphere('d',(.008,.008,.006),(R*math.cos(a),R*math.sin(a)*.8-.2,G0+rr.uniform(.02,.35)),dm,n=8)
            U=Person('munni'); nodoll(U); U.pose(pos=(.40,.22,G0+.42),scale=.76,lean=(.28,.0,0),lid=1,pupil=.42,mouth=(.0,.6,1.0),brow=(.4,.0),head=(-.12,.20,0),gaze=(-.05,-.05),hr=(-.42,-.42,.66),hl=(.10,-.46,.70),curl=(.8,.8),feet=((-.2,-.3,.3,.3),(.2,-.3,.3,.3))); light('k',(-1.3,-2.0,G0+2.0),(0,0,G0+.6),WARM,85,.5); light('r',(1.7,1.4,G0+2.2),(0,0,G0+.7),COOL,150,.6); light('f',(.9,-2.2,G0+.5),(0,-.3,G0+.3),COOL,16,.6); aim(cam,(.14,-3.35,G0+.62),(.06,-.1,G0+.66),42,.05,focus=(0,-.4,G0+.6),f=4); go(n)
        if n=='03':   # Papa never died
            T=low(moon=(3,-3,8)); P=Person('papa'); P.pose(pos=(.12,.42,G0),scale=1.22,lean=(.08,0,0),mouth=(.20,.6,.4),lid=.95,brow=(.9,1.1),gaze=(-.25,-.40),head=(.12,.0,-.06),hr=(-.34,-.44,.88),hl=(.40,-.22,.90),curl=(1,.25),pupil=1); P.lamp.data.energy=22; tears(P,(0,)); B=Person('bittu'); hide(B); B.pose(pos=(-.36,-.30,G0),scale=.78,yaw=.40,mouth=(.40,.5,-.5),lid=.95,brow=(1.1,1.2),gaze=(.30,.35),head=(-.16,.05,.10),hr=(-.18,-.30,.95),hl=(.30,-.12,1.02),curl=(.5,.5)); tears(B)
            U=Person('munni'); nodoll(U); U.pose(pos=(.60,.30,G0+.62),scale=.70,yaw=-.10,lean=(0,-.10,0),mouth=(0,.45,.7),lid=.95,pupil=.42,gaze=(.0,.0),brow=(.2,.1),hr=(-.42,-.30,.90),hl=(-.10,-.44,.84),curl=(.8,.8),feet=((-.12,-.2,.25,.3),(.12,-.2,.25,.3)))
            light('k',(-1.4,-2.5,G0+2.0),(0,0,G0+1.2),WARM,95,.6); light('r',(1.8,1.3,G0+2.7),(0,.1,G0+1.3),COOL,170,.6); aim(cam,(.0,-3.75,G0+1.30),(.02,0,G0+1.14),43,.02,focus=(0,-.3,G0+1.2),f=4); go(n)
        if n=='04':   # her hand touches the ground, and burns
            T=low(moon=(-3,3,6)); F=Person('fake'); F.pose(pos=(.10,.35,G0+2.62),rot=(0,pi,.0),scale=1.15,lean=(.10,0,0),lid=1,mouth=(1.1,1.4,-.6),brow=(1.0,-1),head=(-.12,.15,0),gaze=(0,-.2),hr=(-.42,-.52,2.18),hl=(.62,-.38,1.72),curl=(.05,.4),spread=(.6,.5))
            h=F.hand[0].e.matrix_world@V((0,-.02,-.16)); em=emis('emb',(1,.22,.03),9); rr=random.Random(3); print('hand',h,G0)
            for i in range(120): u=rr.random(); a=rr.uniform(0,6.28); R=rr.uniform(.02,.32)*(1+u); sphere('e',(q:=rr.uniform(.004,.012),q,q),(h.x+R*math.cos(a),h.y+R*math.sin(a),G0+.03+u*u*1.6),em,n=8)
            hairs('ln',[([V((.10+.03*i,.5,G0+2.3)),V((.12+.06*i,.55,G0+4)),V((.15+.1*i,.6,G0+8)) ],[1,1,1]) for i in range(-4,5)],.006,mat('silk',(.85,.88,.85),.3),None,res=1)
            light('b',(h.x,h.y-.25,G0+.18),(h.x+.1,.2,G0+1.0),(1,.30,.06),120,.25); light('k',(-1.4,-2.8,G0+1.6),(0,.2,G0+1.0),WARM,42,.5); light('r',(1.8,1.2,G0+2.6),(0,.3,G0+1.3),COOL,170,.6); aim(cam,(.05,-3.7,G0+.75),(.04,.1,G0+1.02),42,-.05,focus=(0,0,G0+1),f=5.6); go(n)
        if n=='05':   # none of them can come down
            T=Set(deck=(-3.4,3.4,.4,3.2)); ground(T); T.moon((2,6,7),2.4)
            for k_,x,sc,hd in(('v2',-1.62,1.05,.25),('kaka',-.82,1.10,.2),('gmaa',.02,1.10,-.15),('gopi',.80,.98,.2),('v1',1.55,1.14,-.25)): P=Person(k_); P.pose(pos=(x,.60,0),scale=sc,yaw=-x*.10,lean=(.30,0,0),mouth=(.55,.75,-.8),lid=1,pupil=.34,brow=(.5,-1),gaze=(-x*.12,-.45),head=(.10,hd,0),hr=(-.40,-.62,.62),hl=(.40,-.62,.66),curl=(.45,.45),spread=(.6,.6))
            B=Person('bittu'); hide(B); B.pose(pos=(-.22,-2.0,-2.62),yaw=pi+.10,scale=.92,head=(-.42,0,0),hr=(-.30,-.1,.62),hl=(.30,-.1,.62)); P=Person('papa'); P.pose(pos=(.46,-1.85,-2.75),yaw=pi-.15,scale=1.12,head=(-.42,0,0)); P.lamp.data.energy=16
            light('u',(0,-1.6,-1.2),(0,.7,1.0),(1,.46,.18),170,1.2); light('r',(2.4,2.8,3.4),(0,.6,1.2),COOL,260,1.2); light('g',(-1.4,-3.6,.4),(0,-2.0,-1.3),COOL,55,.6); aim(cam,(.10,-5.6,-1.75),(.0,.6,.30),36,0,focus=(0,.5,1.2),f=8); go(n)
        if n=='06':   # the real Maa
            T=low(moon=(2,-3,8)); M=Person('maa'); M.pose(pos=(.14,.20,G0),scale=1.08,lean=(.22,0,0),mouth=(.20,.6,.5),lid=.86,brow=(.9,1.2),gaze=(-.20,-.45),head=(.14,.10,-.10),hr=(-.40,-.46,.80),hl=(.26,-.52,.86),curl=(.35,.35),pupil=1); tears(M); B=Person('bittu'); hide(B); B.pose(pos=(-.34,-.40,G0),scale=.80,yaw=.62,mouth=(.30,.6,.8),lid=.86,brow=(1,1.2),gaze=(.3,.3),head=(-.10,.12,.10),hr=(-.10,-.34,1.0),hl=(.26,-.22,1.04),curl=(.5,.5)); tears(B); rr=random.Random(2)
            hairs('th',[([V((.14+.36*math.cos(a+q),.12+.30*math.sin(a+q),G0+.45+.09*i+.04*math.cos(q*2+i))) for q in(0,.6,1.2,1.8)],[1,1,1,.4]) for i in range(7) for a in(rr.uniform(0,6),)],.008,mat('cth',(.78,.76,.70),.6),None,res=2); P=Person('papa'); P.pose(pos=(.74,.70,G0),scale=1.18,yaw=-.30,mouth=(.05,.6,.8),lid=.8,brow=(.8,1),gaze=(-.3,-.3),head=(.12,0,-.1)); P.lamp.data.energy=18
            light('k',(-1.4,-2.5,G0+1.9),(0,0,G0+1.1),WARM,105,.6); light('r',(1.8,1.4,G0+2.6),(.1,.1,G0+1.3),COOL,170,.6); aim(cam,(.04,-3.75,G0+1.25),(.12,0,G0+1.10),43,-.02,focus=(0,-.3,G0+1.2),f=4); go(n)
        if n=='07':   # Munni will not be put down
            T=low(moon=(-3,-2,7),e=2.6); P=Person('papa'); P.pose(pos=(0,.15,G0),scale=1.20,mouth=(.10,.6,.7),lid=.85,brow=(.6,.6),gaze=(0,-.02),head=(-.02,.0,0),hr=(-.30,-.34,1.10),hl=(.30,-.34,1.10),curl=(.8,.8),feet=((-.10,-.22,.12,-.2),(.12,.20,.05,.5))); [setattr(o,'hide_render',True) for o in P.lan.children_recursive]; P.lamp.hide_render=True
            U=Person('munni'); nodoll(U); U.pose(pos=(.0,.36,G0+1.60),scale=.80,mouth=(.02,.85,1.5),lid=1,pupil=.34,brow=(.5,-.1),gaze=(0,-.02),head=(.10,.24,0),hr=(-.18,-.34,.66),hl=(.18,-.34,.66),curl=(.7,.7),feet=((-.20,-.55,.22,.4),(.20,-.55,.22,.4)))
            M=Person('maa'); M.pose(pos=(.78,.75,G0),scale=1.02,yaw=-.15,mouth=(.0,.55,.8),lid=.8,gaze=(-.3,.1)); B=Person('bittu'); hide(B); B.pose(pos=(-.62,-.10,G0),scale=.84,yaw=.35,mouth=(.04,.45,.1),lid=.95,brow=(.8,.6),gaze=(.35,.55),head=(-.30,0,.15),feet=((-.10,-.22,.10,0),(.10,.2,.06,.5)))
            light('k',(-1.6,-2.8,G0+2.2),(0,0,G0+1.5),WARM,120,.6); light('u',(.3,-1.3,G0+1.7),(0,.3,G0+2.5),(1,.45,.18),16,.2); light('r',(1.8,1.6,G0+3.1),(0,.2,G0+1.6),COOL,190,.6); aim(cam,(.06,-4.9,G0+1.42),(.06,.1,G0+1.46),42,0,focus=(0,0,G0+1.7),f=5.6); go(n)
        if n=='08':   # the city: concrete, a bulb, everybody together
            T=flat(win=(-.80,.50,1.55,2.45)); e,q=bed((.0,.55,.45),yaw=pi/2); mesh('qq',[(-.52+.104*i,-.98+.15*j,.155+.018*math.sin(i*1.7)*math.sin(j*1.3)) for j in range(14) for i in range(11)],[(j*11+i,j*11+i+1,j*11+i+12,j*11+i+11) for j in range(13) for i in range(10)],q,e,solid=.02,uvs=[(i/10,j/13) for j in range(14) for i in range(11)],sub=1)
            bl=emis('blb',(1,.80,.50),30); sphere('bl',(.05,.05,.065),(.70,-.1,2.35),bl); tube('wr',[(.70,-.1,2.40),(.70,-.1,3.0)],.008,mat('wr',(.03,.03,.03),.6),ru=1); l=bpy.data.lights.new('b','POINT'); l.energy=70; l.color=(1,.70,.38); l.shadow_soft_size=.08; o=link(bpy.data.objects.new('b',l)); o.location=(.70,-.1,2.26)
            M=Person('maa'); M.pose(pos=(.90,-.05,0),scale=1.08,yaw=-.25,mouth=(.05,.65,.95),lid=.72,gaze=(-.3,-.15),head=(.08,.04,-.12),hr=(-.30,-.36,.92),hl=(.30,-.12,.66)); P=Person('papa'); P.pose(pos=(-.88,.0,0),scale=1.12,yaw=.25,mouth=(.12,.7,.95),lid=.8,gaze=(.25,-.1),head=(.06,0,.1),hl=(.42,-.32,.92)); [setattr(o,'hide_render',True) for o in P.lan.children_recursive]; P.lamp.hide_render=True
            B=Person('bittu'); hide(B); B.pose(pos=(-.30,-.42,.02),scale=.84,yaw=.10,mouth=(.35,.8,1),lid=.9,gaze=(.2,.2),head=(-.06,0,.1)); U=Person('munni'); U.pose(pos=(.30,.42,.62),scale=.72,mouth=(.02,.6,1.1),lid=1,pupil=.5,gaze=(0,0),head=(.02,.10,0),hr=(-.16,-.32,.86),hl=(.20,-.33,.92),curl=(.6,1))
            light('k',(-1.4,-3.2,2.2),(0,0,1.1),(1,.75,.48),85,.8); light('w',(-.3,1.35,1.7),(0,0,1.0),COOL,40,.7); aim(cam,(.03,-5.3,1.45),(.0,0,1.26),37,0,focus=(0,-.1,1.2),f=8); go(n)
        if n=='09':   # the drop again
            T=flat(win=None,ce=6); e,q=bed((0,0,.62-.10)); quilt(q); B=Person('bittu'); hide(B); lying(B,mouth=(.05,.3,-.6),lid=1,brow=(1.1,1),pupil=.6,gaze=(.10,.55),head=(0,0,-.05)); dm=mat('drop',(.72,.78,.74),.05,coat=1); bpy.context.view_layer.update()
            c=B.hc.matrix_world; x,z=.185,-.095; p=c@V((x,FY(x,z)-.012,z)); sphere('dr',None,p,dm,fn=lambda v:V((v.x*.042,v.y*.036,v.z*.020)),n=24)
            for i,(a,l) in enumerate(((.3,.05),(1.4,.06),(2.6,.045),(3.8,.055),(5.1,.05))): sphere('ds',(.006,.006,.006),p+V((math.cos(a)*l,math.sin(a)*l,.030+.01*i%2)),dm,n=10)
            sphere('df',None,p+V((-.02,.03,.42)),dm,fn=lambda v:V((v.x*.030*(1-.5*max(0,v.z)),v.y*.030*(1-.5*max(0,v.z)),v.z*.048)),n=24); tube('th',[p+V((-.02,.03,.45)),p+V((-.02,.03,3))],.0022,mat('silk',(.85,.88,.85),.3),res=1,ru=1)
            light('m',(-1.4,.9,2.8),(0,0,.9),COOL,130,.6); light('k',(1.3,-.4,1.7),(0,.1,1.0),WARM,20,.25); aim(cam,(.10,-.36,3.0),(.03,.0,1.0),45,-.08,focus=p,f=4); go(n)
        if n=='10':   # Munni on the ceiling
            CE=3.0; T=flat(ce=CE,win=None); U=Person('munni'); nodoll(U); U.pose(pos=(.10,.10,CE),rot=(0,pi,0),scale=.98,lean=(.10,0,0),head=(-.10,pi-.30,0),lid=1,pupil=.22,mouth=(.34,1.75,2.1),brow=(.7,-.9),gaze=(0,-.10),hr=(-.52,-.42,1.02),hl=(.52,-.42,1.06),curl=(.45,.45),spread=(.5,.5))
            em=mat('silk',(.85,.88,.85),.3); rr=random.Random(4); hairs('st',[([V((.10+rr.uniform(-.2,.2),.1,CE-.4)),V((rr.uniform(-1,1.2),rr.uniform(-.4,1),CE-.02)),V((rr.uniform(-1.6,1.8),rr.uniform(-.6,1.2),CE))],[1,1,1]) for i in range(26)],.004,em,None,res=1)
            legs8(U,(.10,CE-.95),1.25,.45,mat('sk8',(0,0,0),1)); [setattr(o,'hide_render',True) for o in U.hc.children_recursive+U.body.children_recursive if o.name.split('.')[0] in('nk','neck')]
            d=bpy.data.lights.new('sp','SPOT'); d.color=(1,.70,.40); d.energy=330; d.shadow_soft_size=.02; d.spot_size=.95; d.spot_blend=.6; o=link(bpy.data.objects.new('sp',d)); o.location=(-.55,-3.2,1.15); o.rotation_euler=(V(o.location)-V((.15,1.4,CE-1.35))).to_track_quat('Z','Y').to_euler(); light('r',(1.6,1.0,CE-.7),(.1,0,CE-1.2),COOL,60,.5); aim(cam,(.06,-3.5,CE-1.72),(.06,0,CE-.98),40,.05,focus=(.1,-.3,CE-1.2),f=4); go(n)
        if n=='11':   # the small bundle: the real Munni
            T=store(5,10); U=Person('munni'); nodoll(U); U.pose(pos=(0,.25,.52),scale=.95,rot=(.02,.06,.05),mouth=(.30,.42,-.8),lid=.88,brow=(.8,1.3),gaze=(.0,.05),pupil=.9,head=(-.02,.08,.05)); U.body.scale=(.74,.74,1); cocoon(U,z1=1.0); tears(U,(0,1,2)); W=U.root.matrix_world; a=W@V((0,.12,.9)); tube('hang',[a,a.lerp(V((0,.30,3.4)),.5),V((0,.30,3.4))],.022,T.rope); rr=random.Random(8)
            S=[]
            for i in range(9): z=(-.30,-.24,.10,.16,.22,.27,-.27,.13,.25)[i]; X=[-.30+.06*j for j in range(11)]; ti=rr.uniform(-.05,.05); S.append(([V((x,FY(max(-.27,min(.27,x)),max(-.28,min(.28,z+ti*x*4)))-.012,z+ti*x*4)) for x in X],[1]*11))
            hairs('fc',S,.007,mat('cth',(.78,.76,.70),.6),U.hc,res=2)
            light('k',(-1.2,-2.2,2.0),(0,0,1.5),(1,.70,.42),55,.4); light('t',(.3,.9,3.2),(0,.2,1.5),(.55,.85,1),110,.4); light('r',(1.6,.9,2.0),(0,.2,1.5),COOL,70,.5); aim(cam,(.0,-3.0,1.42),(.0,.2,1.42),44,.03,focus=(0,-.1,1.6),f=4); go(n)
