from rooms import *
def hide(P): [setattr(o,'hide_render',True) for o in P.cat.children]
def room(ce=3.0,props=False,**k): T=Set(deck=(-3,3,-2.5,1.6),huts=False,jungle=False); interior(T,props=props,ce=ce,**k); return T
def lying(B,**k): B.pose(**{**dict(pos=(0,-.98,.86),rot=(-pi/2,0,0),scale=.86,hr=(-.17,-.30,1.02),hl=(.17,-.30,1.02),curl=(1.05,1.05)),**k}); [setattr(o,'hide_render',True) for f in B.foot for o in f.children]
def quilt(q):
    g=lambda i,j: (-.60+.10*i,-1.05+.085*j,.64+.55*math.exp(-((i-6)/4.3)**4)*(1-.05*math.sin(j*.7))*min(1,.55+.12*j)+.018*math.sin(i*2.1+j*.8)+.012*math.sin(j*1.9)); mesh('qq',[g(i,j) for j in range(13) for i in range(13)],[(j*13+i,j*13+i+1,j*13+i+14,j*13+i+13) for j in range(12) for i in range(12)],q,None,solid=.03,uvs=[(i/12,j/12) for j in range(13) for i in range(13)],sub=2); pillow(mat('pilm',(.55,.48,.38),.9,bump=('noise',30,.6,.01)),(0,.42,.72),sc=1.15)
def legs8(P,b,sc,y,m,cam=False):   # the eight legs exist only as a shadow
    for sx in(-1,1):
        for a,l in((1.05,1.0),(.45,1.12),(-.15,1.08),(-.65,.95)):
            l*=sc; p=V((b[0]+sx*.10,y,b[1])); el=p+V((sx*math.cos(a+.55)*.52*l,0,math.sin(a+.55)*.52*l)); tp=el+V((sx*math.cos(a-.75)*.66*l,0,math.sin(a-.75)*.66*l)); o=tube('sl',[p,p.lerp(el,.6)+V((0,0,.03)),el,el.lerp(tp,.55),tp],.040*sc,m,rad=[1.1,.8,.9,.55,.12]).o; o.visible_camera=o.visible_diffuse=o.visible_glossy=False
def bowl(T,p,food=True):
    m=mat('bw',(.45,.27,.10),.35,metal=.85); e=empty('bw',None,p); loft('bwl',dense([(0,.05,.05,0,0),(.02,.12,.12,0,0),(.07,.17,.17,0,0)],5),m,e,n=36,cap=False,solid=.008)
    if food: rc=mat('rice',(.75,.70,.58),.8,bump=('noise',60,1,.02)); sphere('rc',None,(0,0,.045),rc,e,fn=lambda v:V((v.x*.13,v.y*.13,max(0,v.z)*.075*(1+.2*noise.noise(v*6)))),n=36)
    return e
