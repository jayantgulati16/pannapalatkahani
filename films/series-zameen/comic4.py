"""Ep 27 zameen mat chhoona P4: 12 key frames. comic4.py <ids> <scale> <samples>"""
import kit; from comic2lib import *; from comic3 import cocoon,bundle,webs,store
import time
WARM=(1,.60,.28); COOL=(.42,.78,1)
def walk(T,y0,y1,z=0,w=.62,x=0,seed=3,rail=True,gap=()):   # the rope bridge we stand on, running along y
    rr=random.Random(seed); y=y0; i=0
    while y<y1:
        if not any(a<y<b for a,b in gap): tube('pk',[(x-w-rr.uniform(0,.08),y,z-.05),(x,y+rr.uniform(-.012,.012),z-.065),(x+w+rr.uniform(0,.08),y,z-.05)],.052,T.bam[i%3],ru=2,res=4)
        y+=.128; i+=1
    for sx in(-1,1):
        tube('bb',[(x+sx*w*.8,y0-.1,z-.14),(x+sx*w*.8,(y0+y1)/2,z-.14),(x+sx*w*.8,y1,z-.14)],.045,T.rope,ru=2)
        if rail:
            for h,r in((.86,.026),(.46,.016)): tube('rl',[(x+sx*(w+.10),y0+(y1-y0)*q/10,z+h-.03*math.sin(q*2.1)) for q in range(11)],r,T.rope)
            for q in range(int((y1-y0)/.62)): yy=y0+.3+q*.62; tube('rv',[(x+sx*(w*.95),yy,z-.05),(x+sx*(w+.10),yy,z+.86)],.012,T.rope,ru=1)
def night(seed=2,moon=(-3.2,5,8),e=3.0,deck=None,**k): T=Set(deck=deck,seed=seed,**k); T.moon(moon,e); return T
def creep(k,p,sc=1,yaw=0,head=-1.05,**q):   # hangs under the bridge, belly to the planks, crawling towards -y
    P=Person(k); P.pose(**{**dict(pos=p,rot=(-pi/2,0,pi+yaw),scale=sc,head=(head,.0,.0),lid=1,pupil=.35,mouth=(.12,.95,1.6),brow=(.5,-.4),hr=(-.42,-.40,1.42),hl=(.40,-.42,1.10),curl=(.9,.9),poleR=(-1,-.2,0),poleL=(1,-.2,0),feet=((-.26,-.34,.30,0),(.26,-.34,.12,0))),**q}); return P
def run(P,ph=0,**k): P.pose(**{**dict(lid=1,brow=(1.1,1.1),mouth=(.45,.5,-.5),shrug=.04,lean=(.22,0,0),head=(-.16,0,0),feet=((-.10,-.26,.20,-.3),(.10,.30,.10,.9)) if ph==0 else ((-.10,.30,.10,.9),(.10,-.26,.20,-.3)),curl=(.8,.8)),**k})
if __name__=='__main__':
    which=sys.argv[1].split(','); SC=float(sys.argv[2]); SPP=int(sys.argv[3])
    def go(n):
        s.render.resolution_x=int(1080*SC); s.render.resolution_y=int(1920*SC); s.cycles.samples=SPP; s.render.filepath=f'/home/claude/b3d/out/g{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); grade(s.render.filepath); print('SHOT',n,round(time.time()-t),flush=True)
    for n in which:
        kit.FOGD={'09':.012,'03':.034,'05':.030,'07':.034}.get(n,.040); s=reset(); cam=camera()
        if n=='01':   # she fills the doorway
            T=store(5,9); F=Person('maa'); F.pose(pos=(.10,.35,0),scale=1.42,yaw=-.04,mouth=(.18,1.05,1.9),lid=1,pupil=.28,brow=(.5,-.6),head=(.26,.24,0),gaze=(-.10,-.45),hr=(-.62,-.42,1.12),hl=(.60,-.46,1.02),curl=(.45,.45),spread=(.5,.5)); B=Person('bittu'); hide(B); B.pose(pos=(-.26,-1.25,-.10),scale=.84,yaw=pi+.12,head=(-.30,0,0),hr=(-.34,-.12,.74),hl=(.34,-.12,.74),shrug=.06,curl=(.2,.2),spread=(.4,.4))
            light('u',(.5,-1.5,.12),(.1,.2,1.7),(1,.42,.16),46,.35); light('r',(1.9,1.0,2.7),(.1,.4,1.9),COOL,140,.5); light('r2',(-1.9,.9,2.4),(-.1,.2,1.6),COOL,90,.5); light('k',(-1.4,-3.0,1.8),(0,-.6,1),(1,.70,.42),34,.6); aim(cam,(.12,-3.75,1.02),(.06,0,1.42),42,.04,focus=(.1,0,1.9),f=5.6); go(n)
        if n=='02':   # Maa swings her whole body into her
            T=store(5,9); P=Person('maa'); P.pose(pos=(.62,-.25,.16),rot=(0,-.30,-.30),scale=1.05,mouth=(.85,.55,-.5),lid=1,brow=(.5,.7),pupil=.6,gaze=(.05,-.1),head=(-.06,0,.10)); cocoon(P); W=P.root.matrix_world; a=W@V((0,.15,1.0)); tube('hang',[a,a.lerp(V((1.05,.40,3.4)),.4),V((1.05,.40,3.4))],.024,T.rope); tm=mat('tear',(.75,.85,.9),.05,coat=1)
            for sx in(-1,1): sphere('tr',(.012,.008,.020),(sx*.135,FY(.135,-.15)-.004,-.15),tm,P.hc,n=14)
            F=Person('maa'); F.pose(pos=(-.42,.55,.02),rot=(0,-.22,.15),scale=1.10,mouth=(.55,.6,-.3),lid=1,pupil=.3,brow=(.2,-1),head=(-.10,-.25,-.2),gaze=(.7,-.1),hr=(-.85,-.30,1.35),hl=(.55,-.55,1.45),curl=(.2,.2),spread=(.5,.5))
            light('k',(1.2,-2.6,1.7),(.2,0,1.3),(1,.70,.42),84,.5); light('r',(-1.9,.6,2.4),(-.5,.4,1.5),COOL,100,.5); light('t',(.3,1.1,3.2),(.1,.2,1.5),(.55,.85,1),110,.4); aim(cam,(.02,-3.9,1.38),(.0,0,1.32),45,-.06,focus=(.3,-.4,1.5),f=5.6); go(n)
        if n=='03':   # run
            T=night(e=3.6); walk(T,-2.2,9.5); vines(T,(-4,4),2,8,n=22,top=8,lo=1.8,hi=4.5); B=Person('bittu'); hide(B); run(B,0,pos=(-.22,-.35,.04),scale=.90,gaze=(.05,0),hr=(-.36,-.30,.92),hl=(.36,.05,.72)); U=Person('munni'); run(U,1,pos=(.30,.02,.03),scale=.74,mouth=(.10,.45,.0),brow=(.4,.3),pupil=.7,gaze=(-.3,.1),hr=(-.30,-.12,.92),hl=(.36,.10,.70)); [setattr(o,'hide_render',True) for o in U.doll.children]
            T.lantern((-.95,1.6,1.7),60); T.lantern((1.0,4.6,1.9),90); F=Person('maa'); F.pose(pos=(.05,6.2,.0),scale=1.25,mouth=(.1,1,1.8),lid=1,pupil=.3,head=(.05,.4,0),hr=(-.8,-.3,1.3),hl=(.8,-.3,1.3),curl=(.4,.4)); light('fl',(.2,5.2,.5),(0,6.2,1.5),(1,.4,.15),60,.4)
            light('k',(-1.4,-2.8,1.2),(0,-.2,.9),WARM,95,.6); light('r',(1.7,1.4,2.4),(0,0,1),COOL,170,.6); aim(cam,(.10,-3.35,.72),(.04,.2,.92),42,.07,focus=(-.1,-.6,1.1),f=4); go(n)
        if n=='04':   # the hand closes on the rope
            T=night(e=3.0); walk(T,-1.2,8); vines(T,(-4,4),2,8,n=16,top=8,lo=1.8,hi=4.5); B=Person('bittu'); hide(B); B.pose(pos=(-.12,.30,-.24),scale=.92,yaw=.42,lean=(.10,.20,0),lid=1,pupil=.5,brow=(1.2,1.1),mouth=(.60,.5,-.5),gaze=(-.25,-.45),head=(.10,.05,-.10),hr=(-.52,-.62,1.02),handR=(1.45,0,-.2),curl=(1.0,.2),hl=(.36,-.20,1.18),spread=(0,.5),shrug=.04,feet=((-.16,-.30,.20,0),(.18,.12,.10,.5)))
            h=B.hand[0].e.matrix_world@V((0,-.055,-.13))
            for dz,r in((0,.030),(.020,.010),(-.022,.010)): tube('main',[h+V((-2.2,.55,.30)),h+V((-.6,.12,.05+dz*3)),h+V((0,0,0)),h+V((.7,-.12,.04-dz*3)),h+V((2.2,-.45,.30))],r,T.rope)
            T.lantern((.95,.9,1.75),46); light('k',(-1.2,-2.2,1.3),(-.1,0,.9),WARM,70,.5); light('r',(1.7,1.4,2.2),(0,.2,1),COOL,150,.6); aim(cam,(-.25,-2.75,1.10),(-.02,.1,.94),45,.12,focus=h,f=2.8); go(n)
        if n=='05':   # every face turns
            T=night(e=3.2,moon=(2,6,7)); walk(T,-3.2,9); vines(T,(-4,4),3,8,n=18,top=8,lo=2.4,hi=4.5); B=Person('bittu'); hide(B); B.pose(pos=(-.26,-1.35,-.02),scale=.80,yaw=pi,head=(-.12,0,0),hr=(-.34,-.16,.80),hl=(.34,-.12,.74),curl=(.3,.3),shrug=.06); U=Person('munni'); U.pose(pos=(.30,-1.25,0),scale=.66,yaw=pi+.2,head=(-.12,0,0)); [setattr(o,'hide_render',True) for o in U.doll.children]
            g=dict(lid=1,pupil=.32,mouth=(.05,.95,1.6))
            for k_,x,y,z,sc,ro,hd,gz in(('gmaa',-.36,1.75,.35,1.05,(0,0,.05),(.02,.30,0),(0,-.2)),('v1',.40,2.1,.45,1.10,(0,0,-.05),(.02,-.30,0),(0,-.2)),('kaka',-1.05,1.7,3.15,.98,(0,pi,.25),(0,.1,0),(.1,.2)),('v2',1.08,1.6,3.10,.98,(0,pi,-.25),(0,-.1,0),(-.1,.2)),('v1',-1.75,4.6,.2,1.05,(0,.0,.3),(.05,.35,0),(.1,-.1)),('gmaa',1.85,4.6,.3,1.05,(0,0,-.3),(.05,-.35,0),(-.1,-.1)),('maa',.02,3.6,1.10,1.30,(0,0,0),(.08,.25,0),(0,-.2))): P=Person(k_); P.pose(pos=(x,y,z),rot=ro,scale=sc,head=hd,gaze=gz,hr=(-.14,-.20,.72),hl=(.14,-.20,.72),**g)
            for sx in(-1,1): tube('hr',[(-5,2.1+.3*sx,3.35),(0,2.15+.2*sx,3.10),(5,2.0+.3*sx,3.3)],.030,T.rope)
            light('u',(0,-.2,.5),(0,2.2,1.9),(1,.48,.18),230,.8); light('u2',(0,3.2,.2),(0,5,1.6),(1,.48,.18),90,.6); light('r',(2.6,5,4.4),(0,2.5,1.6),COOL,330,1); light('l',(-1.6,-3.8,2.6),(0,-1.7,1),COOL,50,.7); aim(cam,(.06,-4.9,2.25),(.02,2,1.62),42,0,focus=(0,1.8,1.8),f=8); go(n)
        if n=='06':   # Rassi Kaka feels it in his fingers
            T=night(e=2.2); vines(T,(-3,3),1.6,5,n=14,top=6,lo=1.4,hi=3.5); K=Person('kaka'); K.pose(pos=(0,.25,-.16),scale=1.14,lean=(.12,0,0),mouth=(.35,1.0,1.7),lid=1,pupil=.32,brow=(.6,-.2),gaze=(0,.05),head=(.10,.26,0),hr=(-.30,-.46,1.06),hl=(.30,-.46,1.06),curl=(1.0,1.0),handR=(1.4,0,.4),handL=(1.4,0,-.4)); a,b=[h.e.matrix_world@V((0,-.055,-.13)) for h in K.hand]
            for j,z in enumerate((.0,.035,-.03)): tube('rp',[a+V((-2.2,.5,.5)),a+V((-.5,.05,.08)),a,a.lerp(b,.5)+V((0,-.03,z)),b,b+V((.5,.05,.08)),b+V((2.2,.5,.5))],(.030,.009,.009)[j],T.rope)
            rr=random.Random(3)
            for i in range(18): q=pi*(.02+.96*i/17); R=rr.uniform(2.6,3.6); tube('web',[(0,1.05,1.5),(R*.5*math.cos(q),1.2,1.5+R*.5*math.sin(q)-.05),(R*math.cos(q),1.38,1.5+R*math.sin(q))],.013,T.rope,ru=3,res=2)
            for q in range(1,7): R=.28*q+.12; tube('wc',[(R*math.cos(c)*(1+.05*(i%2)),1.12+R*.06,1.5+R*math.sin(c)*(1+.05*(i%2))) for i,c in enumerate([pi*(.02+.96*j/21) for j in range(22)])],.009,T.rope,ru=2,res=2)
            light('u',(.3,-1.5,.2),(0,.1,1.5),(1,.46,.18),48,.35); light('k',(-1.5,-2.4,1.9),(0,0,1.5),WARM,34,.5); light('r',(1.8,1.0,2.6),(0,.2,1.6),COOL,130,.6); aim(cam,(.05,-2.7,1.28),(0,.1,1.42),43,.05,focus=(0,-.2,1.5),f=4); go(n)
        if n=='07':   # not on the bridge, under it
            T=night(e=4.2,moon=(-3,-3,6)); walk(T,-1.4,9,w=.66); B=Person('bittu'); hide(B); run(B,1,pos=(-.20,.10,0),scale=.78,hr=(-.36,-.30,.92),hl=(.34,.0,.72),gaze=(.05,-.1),mouth=(.6,.5,-.5)); U=Person('munni'); run(U,0,pos=(.28,.40,0),scale=.64,mouth=(.05,.5,.3),brow=(.3,.2),gaze=(-.2,-.3),head=(.10,0,0)); [setattr(o,'hide_render',True) for o in U.doll.children]
            creep('gmaa',(-.26,1.35,-.42),.84,yaw=.06); creep('v1',(.40,2.35,-.46),.86,yaw=-.08,mouth=(.4,1.0,1.4)); creep('v2',(-.40,3.7,-.46),.86); creep('kaka',(.30,4.9,-.46),.88)
            light('u',(.3,-1.4,-2.0),(0,1.0,-.6),(1,.50,.20),120,.6); light('u2',(-.6,1.8,-2.2),(0,3.4,-.6),(1,.50,.20),110,.6); light('k',(-1.3,-2.2,1.2),(0,.1,.8),WARM,60,.5); light('r',(1.8,1.6,1.6),(0,.4,.4),COOL,170,.6); aim(cam,(.06,-3.6,-.42),(.03,.6,.16),44,.05,focus=(0,.2,.1),f=8); go(n)
        if n=='08':   # Gopi
            T=night(e=3.0); walk(T,-2.6,8); vines(T,(-4,4),2,8,n=16,top=8,lo=1.8,hi=4.5); G=Person('gopi'); G.pose(pos=(.10,.35,0),scale=1.02,mouth=(.22,1.05,1.9),lid=1,pupil=.28,brow=(.5,-.1),head=(.06,.34,0),gaze=(-.12,-.05),hr=(-.40,-.40,1.08),hl=(.14,-.18,.66),curl=(.15,.4),handR=(1.9,0,.2),spread=(.4,0)); B=Person('bittu'); hide(B); B.pose(pos=(-.40,-1.25,.02),scale=.86,yaw=pi+.22,head=(-.02,0,-.12),hr=(-.34,-.14,.74),hl=(.34,-.12,.74),shrug=.06)
            hairs('gt',[([V((.10+.02*i,.40,1.55)),V((.12+.05*i,.45,3)),V((.15+.1*i,.5,6))],[1,1,1]) for i in(-2,-1,0,1,2)],.004,mat('silk',(.85,.88,.85),.3),None,res=1)
            T.lantern((.98,.6,1.75),40); light('u',(.35,-1.0,.15),(.1,.2,1.3),(1,.46,.18),30,.3); light('r',(1.7,1.4,2.4),(0,.3,1.2),COOL,170,.6); light('l',(-1.7,.8,2.0),(-.2,-.3,1.1),COOL,90,.6); light('k',(-1.4,-3,1.6),(0,-.4,1.1),WARM,42,.6); aim(cam,(.10,-3.35,1.26),(.0,0,1.14),43,-.04,focus=(.1,0,1.3),f=4); go(n)
        if n=='09':   # Papa, far below, arms open
            T=Set(deck=None,huts=False); ground(T); T.moon((-2,-3,8),2.0); walk(T,-3,-.40,rail=False,x=0); P=Person('papa'); P.pose(pos=(.06,.95,-GH),scale=1.30,lean=(-.14,0,0),mouth=(.75,.6,-.3),lid=1,brow=(1,1),gaze=(0,.40),head=(-.62,0,0),hr=(-.48,-.36,1.62),hl=(.50,-.34,1.66),curl=(1,.10),spread=(0,.6)); P.lamp.data.energy=30
            B=Person('bittu'); hide(B); B.pose(pos=(0,-.72,.0),yaw=pi,scale=.92,hip=-.06,feet=((-.12,-.24,0,0),(.12,-.29,.0,.10)),hr=(-.40,-.20,.70),hl=(.40,-.20,.70),curl=(.2,.2),spread=(.5,.5))
            for o in list(B.body.children_recursive)+[q.o for q in B.arm+B.slv]+[q for h in B.hand for q in h.e.children_recursive]: o.hide_render=True
            light('k',(-1.0,-.6,-GH+3.8),(0,.6,-GH+1),WARM,130,.6); light('r',(1.8,2.6,-GH+2.8),(0,.7,-GH+1),COOL,140,.7); light('b',(1.1,.5,1.5),(0,-.5,.0),(1,.72,.42),46,.5); aim(cam,(.03,-.46,1.75),(.05,.74,-2.75),50,.04,focus=(0,.5,-GH+1.4),f=11); go(n)
        if n=='10':   # sweet voice, wrong smile
            T=night(e=3.0,moon=(3,6,7)); walk(T,-1.4,9); vines(T,(-4,4),3,8,n=14,top=8,lo=2.6,hi=4.5); F=Person('maa'); F.pose(pos=(0,.45,0),scale=1.22,mouth=(.20,.85,1.5),lid=.92,pupil=.42,brow=(1.0,.7),head=(.08,.16,0),gaze=(0,-.12),hr=(-.62,-.52,1.00),hl=(.62,-.52,1.00),curl=(.15,.15),spread=(.4,.4))
            for k_,x,y,sc,hd in(('gmaa',-.62,2.1,1.0,.25),('kaka',.66,2.2,1.04,-.25),('v1',-.35,3.4,1.12,.3),('v2',.40,3.5,1.1,-.3)): Q=Person(k_); Q.pose(pos=(x,y,0),scale=sc,mouth=(.05,.95,1.6),lid=1,pupil=.32,head=(.04,hd,0),gaze=(-x*.2,-.1),hr=(-.14,-.2,.72),hl=(.14,-.2,.72))
            light('k',(-1.2,-2.4,1.2),(0,.2,1.4),WARM,58,.5); light('u',(0,-.9,.05),(0,.3,1.5),(1,.42,.16),22,.3); light('bk',(0,1.2,.2),(0,2.6,1.4),(1,.46,.18),60,.5); light('r',(1.8,1.3,2.8),(0,.4,1.6),COOL,170,.6); aim(cam,(0,-3.15,1.30),(0,.2,1.36),45,0,focus=(0,0,1.6),f=5.6); go(n)
        if n=='11':   # Munni's question
            T=night(e=3.0); walk(T,-2,7); vines(T,(-4,4),2,8,n=14,top=8,lo=2,hi=4.5); B=Person('bittu'); hide(B); B.pose(pos=(-.30,.0,0),scale=.92,yaw=.18,mouth=(.18,.4,-.6),lid=1,pupil=.5,brow=(1.1,1.1),gaze=(.70,-.05),head=(.06,0,.10),shrug=.05,hr=(-.30,-.20,.74),hl=(.18,-.30,.78),curl=(.4,.7)); U=Person('munni'); U.pose(pos=(.34,-.10,.02),scale=.84,yaw=-.62,mouth=(.16,.5,.7),lid=.86,pupil=.5,gaze=(-.35,.12),head=(-.06,.16,-.22),hr=(-.18,-.42,1.02),hl=(.22,-.24,.76),curl=(.3,.4)); [setattr(o,'hide_render',True) for o in U.doll.children]
            light('k',(-1.3,-2.4,1.3),(0,0,1.1),WARM,62,.5); light('u',(.6,-1.4,.15),(.3,-.1,1.0),(1,.45,.18),16,.3); light('r',(1.7,1.2,2.2),(.1,0,1.1),COOL,170,.6); light('l',(-1.7,.9,2.0),(-.3,0,1.2),COOL,90,.6); aim(cam,(.02,-2.75,1.16),(.02,0,1.10),46,.04,focus=(.1,-.3,1.15),f=2.8); go(n)
        if n=='12':   # one foot in the air
            T=night(e=3.0,moon=(3,6,7)); walk(T,.12,9); vines(T,(-4,4),3,8,n=14,top=8,lo=2.6,hi=4.5); B=Person('bittu'); hide(B); B.pose(pos=(0,.22,0),scale=.90,mouth=(.30,.45,-.6),lid=1,pupil=.5,brow=(1.2,1.1),gaze=(0,-.02),head=(-.04,.04,0),shrug=.06,hr=(-.42,-.18,.82),hl=(.42,-.18,.82),curl=(.2,.2),spread=(.5,.5),feet=((-.10,.02,0,0),(.12,-.36,.06,.2))); F=Person('maa'); F.pose(pos=(.40,1.0,0),scale=1.44,mouth=(.10,1.0,1.8),lid=1,pupil=.30,brow=(.5,-.3),head=(.12,.22,0),gaze=(-.10,-.40),hr=(-.34,-.78,1.06),hl=(.46,-.74,1.12),curl=(.35,.35),spread=(.4,.4))
            for k_,x,y,sc,hd in(('gmaa',-.66,2.3,1.1,.25),('kaka',-.05,3.6,1.3,-.25)): Q=Person(k_); Q.pose(pos=(x,y,0),scale=sc,mouth=(.05,.95,1.6),lid=1,pupil=.32,head=(.04,hd,0),gaze=(-x*.2,-.1),hr=(-.14,-.2,.72),hl=(.14,-.2,.72))
            light('up',(.1,-1.5,-1.9),(0,.2,.9),(1,.52,.22),120,.5); light('mu',(.75,.2,.3),(.4,1.0,2.0),(1,.35,.12),30,.3); light('r',(1.9,1.4,2.8),(0,.8,1.4),COOL,170,.6); light('k',(-1.4,-2.6,1.4),(0,.2,1.1),COOL,30,.6); aim(cam,(.10,-3.4,.80),(.12,.4,1.16),45,.04,focus=(0,0,1.0),f=5.6); go(n)
