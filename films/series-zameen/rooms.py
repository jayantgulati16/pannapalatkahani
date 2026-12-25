from stilts import *
def pots(T,x,y,z=0,n=3,seed=1):
    rr=random.Random(seed); cl=[mat('cl%d'%i,c,.75,var=(d,5,.2),bump=('noise',30,.5,.008)) for i,(c,d) in enumerate((((.42,.16,.07),(.26,.09,.04)),((.30,.12,.06),(.18,.07,.035)),((.08,.07,.065),(.14,.12,.10))))]
    for i in range(n):
        k=rr.uniform(.75,1.15); e=empty('pt',None,(x+i*.36-.18*n+rr.uniform(-.04,.04),y+rr.uniform(-.08,.08),z)); e.scale=(k,)*3
        loft('po',dense([(0,.07,.07,0,0),(.06,.14,.14,0,0),(.17,.175,.175,0,0),(.27,.12,.12,0,0),(.31,.075,.075,0,0),(.36,.105,.105,0,0),(.375,.098,.098,0,0)],6),cl[i%3],e,n=40,fold=lambda t,z:.006*math.sin(z*160),cap=False,solid=.01); tube('pr',[(.150*math.cos(a),.150*math.sin(a),.225) for a in [2*pi*q/12 for q in range(12)]],.006,T.rope,e,cyc=True)
def cot(T,c=(0,0,.62),L=1.75,W=.95,top=3.4,yaw=0,sheet=True):
    e=empty('cot',None,c); e.rotation_euler=(0,0,yaw); X,Y=W/2,L/2
    for sx in(-1,1): tube('cf',[(sx*X,-Y-.1,0),(sx*X,Y+.1,0)],.045,T.bam[0],e,ru=2)
    for sy in(-1,1): tube('cf',[(-X-.1,sy*Y,.03),(X+.1,sy*Y,.03)],.045,T.bam[2],e,ru=2)
    hairs('wv',[([(-X,-Y+i*L/34,.0),(0,-Y+i*L/34,-.03+.012*(-1)**i),(X,-Y+i*L/34,0)],[1,1,1]) for i in range(1,34)]+[([(-X+i*W/16,-Y,.03),(-X+i*W/16,0,-.03-.012*(-1)**i),(-X+i*W/16,Y,.03)],[1,1,1]) for i in range(1,16)],.011,T.rope,e,res=2)
    for sx in(-1,1):
        for sy in(-1,1): tube('cr',[(sx*X,sy*Y,.03),(sx*X*.8,sy*Y*.92,top-c[2])],.016,T.rope,e,ru=2)
    if sheet:
        q=weave(mat('quilt',(.30,.09,.07),.9,sheen=.3,checker=((.10,.16,.24),7,'UV'),var=((.36,.24,.10),3,.25),bump=('noise',25,.5,.01)),(170,170)); return e,q
    return e,None
def pillow(m,loc,par=None,sc=1): return sphere('pil',None,loc,m,par,fn=lambda v:V((math.copysign(abs(v.x)**.6,v.x)*.27,math.copysign(abs(v.y)**.6,v.y)*.17,v.z*.075*(1-.3*v.x*v.x)))*sc,n=40)
def interior(T,wy=1.5,x=2.6,ce=3.0,win=None,props=True):
    wm=mat('wall',(.27,.185,.095),.9,checker=((.20,.135,.065),24,'Object'),var=((.15,.10,.05),2,.25),bump=('noise',30,.7,.015)); cols=[(-x,win[0]),(win[1],x)] if win else [(-x,x)]
    for a,b in cols: mesh('w',[(a,wy,-.3),(b,wy,-.3),(b,wy,ce),(a,wy,ce)],[(0,1,2,3)],wm)
    if win: mesh('w',[(win[0],wy,-.3),(win[1],wy,-.3),(win[1],wy,win[2]),(win[0],wy,win[2])],[(0,1,2,3)],wm); mesh('w',[(win[0],wy,win[3]),(win[1],wy,win[3]),(win[1],wy,ce),(win[0],wy,ce)],[(0,1,2,3)],wm); [tube('wf',P,.035,T.bam[1],ru=1) for P in ([(win[0],wy-.03,win[2]-.05),(win[0],wy-.03,win[3]+.05)],[(win[1],wy-.03,win[2]-.05),(win[1],wy-.03,win[3]+.05)],[(win[0]-.05,wy-.03,win[2]),(win[1]+.05,wy-.03,win[2])],[(win[0]-.05,wy-.03,win[3]),(win[1]+.05,wy-.03,win[3])])]
    for i in range(7): q=-x+.1+i*(2*x-.2)/6; (not win or not win[0]-.08<q<win[1]+.08) and tube('wp',[(q,wy-.04,-.2),(q,wy-.04,ce)],.045,T.bam[i%3],ru=1)
    for z in(.9,2.2): (not win) and tube('wh',[(-x,wy-.07,z),(x,wy-.07,z)],.028,T.bam[1],ru=1)
    for i in range(8): y=wy-.2-i*.55; tube('cb',[(-x-.4,y,ce+.05),(x+.4,y,ce+.05)],.075,T.bam[i%3],ru=1)
    mesh('ce',[(-x-1,-3,ce+.13),(x+1,-3,ce+.13),(x+1,wy+.3,ce+.13),(-x-1,wy+.3,ce+.13)],[(3,2,1,0)],mat('cem',(.15,.105,.05),.95,bump=('noise',30,1,.03)))
    if props:
        ch=mat('chl',(.50,.03,.015),.4,coat=.4); on=mat('oni',(.40,.13,.11),.4,coat=.3); rr=random.Random(7)
        for q in range(16): a=rr.uniform(0,6.28); z=2.35-q*.035; tube('ch',[(x*.62,wy-.14,z),(x*.62+.05*math.cos(a),wy-.14+.04*math.sin(a),z-.03),(x*.62+.075*math.cos(a),wy-.14+.05*math.sin(a),z-.12)],.012,ch,rad=[.6,1.1,.1],res=2)
        tube('cht',[(x*.62,wy-.14,2.6),(x*.62,wy-.14,1.8)],.006,T.rope)
        for q in range(7): sphere('on',(.055,.055,.058),(-x*.70+.045*math.cos(q*2.4),wy-.15+.03*math.sin(q*2.4),2.3-q*.075),on,n=18)
        tube('ont',[(-x*.70,wy-.15,2.62),(-x*.70,wy-.15,1.9)],.007,T.rope)
def chappal(T,loc,rot,broken=True,par=None):
    e=empty('chp',par,loc); e.rotation_euler=rot; ch=mat('chap',(.22,.10,.045),.65,var=((.11,.05,.02),9,.2),bump=('noise',50,.5,.006)); st=mat('chs',(.30,.05,.03),.6)
    loft('sole',dense([(-.02,.068,.155,0,0),(.006,.072,.160,0,0)],3),ch,e,n=40); tube('s1',[(-.066,.03,.006),(-.05,-.02,.075),(0,-.085,.055)],.012,st,e); tube('s2',[(.066,.03,.006),(.055,-.02,.07),(.045,-.05,.10),(.075,-.02,.125)] if broken else [(.066,.03,.006),(.05,-.02,.075),(0,-.085,.055)],.012,st,e,rad=[1,1,.9,.6] if broken else [1,1,1]); tube('s3',[(0,-.085,.055),(0,-.10,.0)],.010,st,e); return e
def vines(T,xs,y0,y1,seed=3,n=26,top=6,lo=-1.5,hi=3):
    rr=random.Random(seed); vm=mat('vine',(.045,.075,.03),.8,var=((.09,.07,.035),6,.2)); lm=mat('vl',(.035,.11,.035),.7); S=[]; vs=[];fs=[]
    for i in range(n):
        x=rr.uniform(*xs); y=rr.uniform(y0,y1); b=rr.uniform(lo,hi); P=[V((x,y,top)),V((x+rr.uniform(-.12,.12),y,(top+b)/2)),V((x+rr.uniform(-.1,.1),y,b))]; S.append((P,[1,1,.5]))
        for q in range(18):
            u=rr.random(); p=P[0].lerp(P[2],u)+V((rr.uniform(-.05,.05),rr.uniform(-.05,.05),0)); L=rr.uniform(.05,.10); d=V((rr.gauss(0,1),rr.gauss(0,1),-.7)).normalized(); c=d.cross(V((rr.gauss(0,1),rr.gauss(0,1),.3))).normalized(); k=len(vs); vs+=[p,p+d*L*.5+c*L*.4,p+d*L,p+d*L*.5-c*L*.4]; fs.append((k,k+1,k+2,k+3))
    hairs('vn',S,.014,vm,None,res=2); mesh('vlv',vs,fs,lm,smooth=False)
def clothesline(T,a,b,seed=2):
    a,b=V(a),V(b); g=lambda u:a.lerp(b,u)-V((0,0,.16*4*u*(1-u))); tube('cl',[g(i/8) for i in range(9)],.012,T.rope); rr=random.Random(seed); C=((.45,.05,.10),(.60,.50,.32),(.06,.20,.26),(.55,.30,.04))
    for i in range(4):
        u=.14+i*.22; w=.12; m=weave(mat('ct%d'%i,C[i],.9,sheen=.3,bump=('noise',30,.4,.008)),(90,90)); vs=[];uv=[];fs=[]; h=rr.uniform(.45,.8)
        for r_ in range(9):
            for c in range(13): q=(c/12-.5); vs.append(g(u+q*w*1.4)+V((0,.035*math.sin(c*1.5+i)*(r_/8)+.02,-h*r_/8))); uv.append((c/12*.6,r_/8))
        for r_ in range(8):
            for c in range(12): k=r_*13+c; fs.append((k,k+1,k+14,k+13))
        mesh('cloth',vs,fs,m,uvs=uv,solid=.01)
def dawn(T):
    s=bpy.context.scene; F=(.30,.235,.17)
    for m in bpy.data.materials:
        if m.node_tree and any(x.type=='CAMERA' for x in m.node_tree.nodes):
            for x in m.node_tree.nodes:
                if x.type=='EMISSION': x.inputs[0].default_value=(*F,1)
    for x in s.world.node_tree.nodes:
        if x.type=='VALTORGB': x.color_ramp.elements[0].color=(*F,1); x.color_ramp.elements[1].color=(.55,.50,.42,1)
        if x.type=='BACKGROUND' and not x.inputs[0].links: x.inputs[0].default_value=(.60,.55,.50,1); x.inputs[1].default_value=.8
def ground(T,seed=4):   # leaves, roots, tufts under the village
    rr=random.Random(seed); lm=[mat('gl%d'%i,c,.9) for i,c in enumerate(((.10,.065,.025),(.055,.065,.022),(.14,.075,.025)))]
    for q in range(3):
        vs=[];fs=[]
        for i in range(1500):
            p=V((rr.gauss(0,2.6),rr.uniform(-6,6),-GH+.012+rr.random()*.02)); a=rr.uniform(0,6.28); L=rr.uniform(.05,.13); d=V((math.cos(a),math.sin(a),rr.uniform(-.1,.35))); c=V((-math.sin(a),math.cos(a),rr.uniform(-.2,.2))); k=len(vs); vs+=[p-d*L,p+c*L*.45,p+d*L,p-c*L*.45]; fs.append((k,k+1,k+2,k+3))
        mesh('gl',vs,fs,lm[q],smooth=False)
    gm=mat('gt',(.05,.095,.035),.8); S=[]
    for i in range(170):
        x,y=rr.gauss(0,3),rr.uniform(-5,7)
        if abs(x)<.8 and abs(y)<1.2: continue
        for b in range(9): a=rr.uniform(0,6.28); h=rr.uniform(.12,.34); S.append(([V((x+.03*math.cos(a),y+.03*math.sin(a),-GH)),V((x+.07*math.cos(a),y+.07*math.sin(a),-GH+h*.7)),V((x+.16*math.cos(a),y+.16*math.sin(a),-GH+h))],[1,.8,.1]))
    hairs('gt',S,.008,gm,None)
