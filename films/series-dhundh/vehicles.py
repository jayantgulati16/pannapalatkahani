"""Our own car, truck and hill bus (no maker's names or badges). Each faces -y, standing on z=0."""
from world import *
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; HF='/home/claude/h3d/lib/noto-dev.ttf'
def sign(n,w,par,p,rot=(math.pi/2,0,0),emit=0):   # Hindi lettering painted on (shaped by the browser)
    im=img(f'/home/claude/h3d/signs/{n}.png'); h_=w*im.size[1]/im.size[0]; m,N,L,q=newmat('sg'+n); t=N.new('ShaderNodeTexImage'); t.image=im; L.new(t.outputs[0],q.inputs['Base Color']); L.new(t.outputs[1],q.inputs['Alpha']); q.inputs['Roughness'].default_value=.5
    if emit: L.new(t.outputs[0],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=emit
    o=meshob('sign',[(-w/2,-h_/2,0),(w/2,-h_/2,0),(w/2,h_/2,0),(-w/2,h_/2,0)],[(0,1,2,3)],m,par,smooth=False); u=o.data.uv_layers.new(name='uv'); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o.location=p; o.rotation_euler=rot; return o
def prism(pr,w,m,par=None,bevel=.03,x=0,taper=None,seg=4):   # side profile [(y,z)] pulled to width w; taper(z)->width factor
    k=len(pr); V_=[(x+s_*w/2*(taper(z) if taper else 1),y,z) for s_ in(-1,1) for y,z in pr]; o=meshob('prism',V_,[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)],m,par,bevel=bevel,seg=seg)
    bpy.context.view_layer.objects.active=o; me=o.data; import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return o
def cut(o,p,r,L=.6,axis='X'):   # wheel arch
    c=lathe([(-L/2,r),(L/2,r)],o.data.materials[0],None,p,(0,math.pi/2,0),n=48); c.hide_render=True; c.hide_viewport=False; m=o.modifiers.new('bo','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; m.solver='EXACT'; c.display_type='WIRE'; bpy.context.view_layer.objects.active=o
    while o.modifiers[0].name!=m.name: bpy.ops.object.modifier_move_up(modifier=m.name)
    c.parent=o.parent; return c
def wheel(par,p,r=.36,w=.24,rim=.60,steel=(.30,.30,.31),side=1,spokes=0,mud=.5):
    e=empty(par,p,(0,math.pi/2*side,0)); ty=mat('tyre',(.022,.021,.020),.6,bump=(120,.3,.002)); dm=mat('tmud',(.085,.062,.042),.9,bump=(30,.8,.006)); st=mat('rim',steel,.38,metal=.85,bump=(80,.2,.001)); dk=mat('rimd',(.035,.03,.028),.6); R=r*rim
    lathe([(-w/2,R),(-w/2-.004,r*.80),(-w*.44,r*.955),(-w*.34,r),(w*.34,r),(w*.44,r*.955),(w/2+.004,r*.80),(w/2,R)],ty,e,n=72); n=36
    for i in range(n): a=2*math.pi*i/n; [box((r*.985*math.cos(a+q),r*.985*math.sin(a+q),z_),(.035,.040,w*.36),ty,e,.004,(0,0,a+q)) for q,z_ in((0,-w*.24),(math.pi/n,w*.24))]
    lathe([(-w*.40,R*.98),(w*.30,R*.98),(w*.46,R*1.02),(w*.48,R*.98),(w*.40,R*.90),(w*.10,R*.86),(w*.12,R*.55),(w*.22,R*.42),(w*.24,R*.20),(w*.24,0)],st,e,n=60)
    for i in range(5): a=2*math.pi*i/5; lathe([(0,.010),(.018,.010),(.020,.006)],dk,e,(R*.30*math.cos(a),R*.30*math.sin(a),w*.235),n=8)
    for i in range(10): a=2*math.pi*i/10; box((R*.70*math.cos(a),R*.70*math.sin(a),w*.115),(R*.20,R*.13,.02),dk,e,.02,(0,0,a))
    lathe([(0,R*.18),(.05,R*.15),(.055,0)],dk,e,(0,0,w*.22),n=24); return e
def lampmat(on,c=(1,.86,.62),e=30): return mat('hl_on',c,.2,emit=e) if on else mat('hl_off',(.55,.56,.56),.08,metal=.6,coat=1)
def headlamp(par,p,r,on=True,e=30,ring=None): 
    k=empty(par,p,(math.pi/2,0,0)); lathe([(-.02,r*1.12),(.02,r*1.12),(.028,r*1.02),(.02,r*.98)],ring or mat('chr',(.7,.7,.7),.12,metal=1),k); lathe([(.004,r),(.018,r*.7),(.024,0)],lampmat(on,e=e),k); return k
def plate(par,p,txt,yaw=0,col=(.80,.80,.78)): e=empty(par,p,(0,0,yaw)); box((0,0,0),(.50,.012,.115),mat('pl',col,.4),e,.006); text(txt,.074,mat('plt',(.01,.01,.01),.5),e,(0,-.0075,0),font=FB); return e
def glassm(t=.55): m=mat('cgl',(.012,.018,.020),.03,coat=1); p=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; p.inputs['Alpha'].default_value=t; return m
def carpaint(n,c,mud=(.085,.062,.042),h_=.55):   # lacquer with mud thrown up from below
    m=paint(n,c,mud,.32,sc=5,lo=.60,hi=.75,wet=.8); N=m.node_tree.nodes; L=m.node_tree.links; p=[q for q in N if q.type=='BSDF_PRINCIPLED'][0]; src=p.inputs['Base Color'].links[0].from_socket; g=N.new('ShaderNodeTexCoord'); x=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Object'],x.inputs[0]); n_=N.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value=7; n_.inputs['Detail'].default_value=8; L.new(g.outputs['Object'],n_.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.9; L.new(n_.outputs[0],a.inputs[0]); L.new(x.outputs[2],a.inputs[2]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=h_+.62; r.inputs[2].default_value=h_+.25; L.new(a.outputs[0],r.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[6]); mx.inputs[7].default_value=(*mud,1); L.new(mx.outputs[2],p.inputs['Base Color']); r2=N.new('ShaderNodeMapRange'); r2.inputs[3].default_value=.28; r2.inputs[4].default_value=.85; L.new(r.outputs[0],r2.inputs[0]); L.new(r2.outputs[0],p.inputs['Roughness']); return m
def car(p=(0,0,0),yaw=0,on=True,col=(.30,.028,.018),rust=False,seats=True):   # Rohan's old square 4x4
    e=empty(None,p,(0,0,yaw)); b=carpaint('carb',col) if not rust else paint('carr',(.16,.055,.025),(.055,.022,.012),.9,sc=2.5,lo=.38,hi=.60,wet=0); cr=carpaint('carc',(.62,.58,.48)) if not rust else b; bk=mat('trim',(.014,.014,.015),.55,bump=(200,.3,.001)); gl=glassm(.45); ch=mat('chr',(.55,.55,.55),.16,metal=1); W=1.62; y0,y1=-1.95,1.85; ya,yb=-1.18,1.12; r=.365
    body=prism([(y0+.03,.42),(y0,.60),(y0+.02,.98),(y0+.10,1.03),(-.72,1.08),(y1-.02,1.08),(y1,.95),(y1,.45),(y1-.08,.38),(y0+.12,.38)],W,b,e,.045,taper=lambda z:1-.035*max(0,(z-.7)/.4)); [cut(body,(s_*W/2,y_,.40),.475,.62) for s_ in(-1,1) for y_ in(ya,yb)]
    cab=prism([(-.60,1.06),(-.22,1.68),(-.10,1.735),(1.72,1.735),(1.80,1.68),(1.83,1.06)],W*.955,cr,e,.05,taper=lambda z:1-.12*max(0,(z-1.06)/.68))
    tp=lambda z:W*.955/2*(1-.12*(z-1.06)/.68)
    for s_ in(-1,1):   # side glass
        for a,c_,d_ in(((-.40,1.14),(-.115,1.60),.50),((.58,1.14),(.58,1.60),1.12),((1.20,1.14),(1.20,1.60),1.72)):
            q=[(a[0],1.14),(c_[0],1.62),(d_,1.62),(d_,1.14)]; meshob('sg',[(s_*(tp(z)+.006),y,z) for y,z in q],[(0,1,2,3) if s_>0 else (3,2,1,0)],gl,e,smooth=False); tube([(s_*(tp(z)+.006),y,z) for y,z in q],.011,bk,e,cyc=True,poly=True)
        [tube([(s_*(W/2+.002),y,.52),(s_*(W/2*.975+.002),y,1.06)],.0035,bk,e,poly=True) for y in(-.60,.54,1.16)]; [box((s_*(W/2+.012),y,.93),(.022,.13,.026),ch,e,.006) for y in(.38,1.05)]
        box((s_*(W/2+.02),-.03,.42),(.10,1.55,.05),bk,e,.012); 
        for y_ in(ya,yb): n=22; pr=[(y_+.50*math.cos(a),.40+.50*math.sin(a)) for a in np.linspace(-.05,math.pi+.05,n)]; meshob('flare',[(s_*(W/2-.02+dx),y_+(y-y_)*k,.40+(z-.40)*k) for dx,k in((0,1.0),(.075,1.0),(.075,.93),(0,.93)) for y,z in pr],[(j*n+i,j*n+i+1,((j+1)%4)*n+i+1,((j+1)%4)*n+i) for j in range(4) for i in range(n-1)],bk,e)
        m_=empty(e,(s_*(W/2+.10),-.36,1.18)); box((0,0,0),(.17,.07,.12),bk,m_,.02); box((0,.037,0),(.14,.004,.095),mat('mir',(.6,.65,.7),.02,metal=1),m_,.002); tube([(-s_*.10,.02,-.05),(0,0,0)],.012,bk,m_)
    ws=[(-.60,1.10),(-.215,1.665)]; w1,w2=tp(1.10)-.05,tp(1.665)-.05; meshob('ws',[(-w1,-.60+.012,1.12),(w1,-.60+.012,1.12),(w2,-.245,1.655),(-w2,-.245,1.655)],[(0,1,2,3)],gl,e,smooth=False).location=(0,-.022,.006); tube([(-w1,-.612,1.12),(w1,-.612,1.12),(w2,-.268,1.66),(-w2,-.268,1.66)],.012,bk,e,cyc=True,poly=True); [tube([(x,-.625,1.115),(x+.30,-.50,1.30)],.006,bk,e) for x in(-.42,.10)]
    # face
    box((0,y0-.005,.80),(1.26,.03,.27),bk,e,.02); [box((x,y0-.025,.80),(.030,.02,.20),cr,e,.006) for x in np.linspace(-.27,.27,7)]; [headlamp(e,(s_*.49,y0-.02,.80),.092,on) for s_ in(-1,1)]; [box((s_*.70,y0+.02,.80),(.09,.05,.12),mat('ind',(.80,.25,.02),.3,emit=.4 if on else 0),e,.012) for s_ in(-1,1)]
    box((0,y0-.10,.50),(W+.04,.16,.15),bk,e,.03); [lathe([(0,.055),(.02,.055),(.024,0)],lampmat(on,(1,.72,.30),8),e,(s_*.52,y0-.18,.52),(math.pi/2,0,0)) for s_ in(-1,1)]; plate(e,(0,y0-.19,.51),'UK 07 R 1998'); tube([(-.40,y0-.12,.55),(-.40,y0-.17,.92),(.40,y0-.17,.92),(.40,y0-.12,.55)],.022,bk,e)
    box((0,-1.25,1.065),(.50,.75,.03),b,e,.012); [tube([(s_*.70,y0+.12,1.045),(s_*.70,-.72,1.095)],.004,bk,e,poly=True) for s_ in(-1,1)]
    # back
    wheel(e,(.18,y1+.16,.92),r*.96,.20,side=1).rotation_euler=(-math.pi/2,0,0); [box((s_*.68,y1+.01,.80),(.11,.03,.24),mat('tl',(.5,.01,.01),.25,emit=3 if on else 0),e,.012) for s_ in(-1,1)]; box((0,y1+.06,.50),(W,.13,.13),bk,e,.03); meshob('rg',[(-.62,y1-.01,1.16),(.62,y1-.01,1.16),(.56,y1-.035,1.60),(-.56,y1-.035,1.60)],[(3,2,1,0)],gl,e,smooth=False).location=(0,.012,0)
    # roof rack
    [tube([(s_*.60,-.05,1.83),(s_*.60,1.66,1.83)],.014,bk,e) for s_ in(-1,1)]; [tube([(-.60,y,1.83),(.60,y,1.83)],.010,bk,e) for y in np.linspace(-.05,1.66,8)]; [tube([(s_*.60,y,1.73),(s_*.60,y,1.83)],.010,bk,e) for s_ in(-1,1) for y in(.02,.80,1.60)]
    if not rust: box((-.22,1.12,1.96),(.52,.72,.22),fabric('bag',(.10,.085,.05),weave=300),e,.07); [tube([(-.50,y,1.85),(-.22,y,2.085),(.06,y,1.85)],.008,mat('str',(.02,.02,.02),.8),e) for y in(.95,1.30)]; box((.36,.62,1.98),(.17,.36,.30),mat('jer',(.10,.12,.05),.5),e,.03)
    if seats: [box((s_*.36,.22,1.05),(.48,.14,.62),mat('seat',(.05,.035,.028),.8),e,.05,(math.radians(-10),0,0)) for s_ in(-1,1)]; lathe([(-.012,.175),(0,.187),(.012,.175),(0,.163)],bk,e,(.36,-.22,1.16),(math.radians(62),0,0))
    [wheel(e,(s_*(W/2-.02),y_,r),r,.235,side=s_) for s_ in(-1,1) for y_ in(ya,yb)]; return e
def art(par,p,s,cols,seed=0):   # hand-painted truck panel: border, lotus, birds of colour
    e=empty(par,p); r=np.random.default_rng(seed); w,h_=s; [box((0,-.001*i,0),(w-.03*i,.004,h_-.03*i),mat('ar%d%d'%(seed,i),cols[i%len(cols)],.35,coat=.6),e,.001) for i in range(3)]; c=mat('arw',(.85,.80,.65),.4); y=mat('ary',(.85,.50,.04),.4); rd=mat('arr',(.60,.03,.03),.4)
    for cx in([0] if w<.8 else [-w*.30,0,w*.30]):
        for k,(n,R,m) in enumerate(((10,min(h_,.5)*.36,c),(10,min(h_,.5)*.25,rd),(8,min(h_,.5)*.14,y))):
            for i in range(n): a=2*math.pi*(i+.5*k)/n; q=lathe([(0,.001)],m) if 0 else meshob('pet',[(0,0,0),(R*.22,0,R*.5),(0,0,R),(-R*.22,0,R*.5)],[(0,1,2,3)],m,e,smooth=False,sub=2); q.location=(cx,-.006-.0015*k,0); q.rotation_euler=(0,a,0)
    return e
def truck(p=(0,0,0),yaw=0,on=True):   # Dev's painted hill truck
    e=empty(None,p,(0,0,yaw)); or_=carpaint('trk',(.55,.145,.015),h_=.75); bl=carpaint('tbl',(.02,.10,.22),h_=.7); ye=paint('tye',(.78,.44,.03),wet=.5); gr=paint('tgr',(.03,.22,.10),wet=.5); bk=mat('trim',(.014,.014,.015),.55,bump=(200,.3,.001)); gl=glassm(.5); ch=mat('chr',(.6,.6,.6),.15,metal=1); wd=ph('brown_planks_04',1,sc=1.1,wet=.3,tint=(.62,.40,.28)); W=2.34; F=-3.0
    prism([(F+.02,.62),(F,1.15),(F+.02,1.70),(F+.16,2.52),(F+.25,2.62),(F+1.62,2.62),(F+1.68,2.55),(F+1.70,.62)],W,or_,e,.06)
    box((0,F+.35,2.80),(W+.10,.95,.36),ye,e,.05); box((0,F-.14,2.80),(W-.25,.03,.24),bl,e,.01); sign('shubh',.86,e,(0,F-.158,2.80),emit=.12); [lathe([(0,.045),(.03,.040),(.04,.0)],mat('mk%d'%(i%2),((.9,.12,.02),(.9,.55,.05))[i%2],.3,emit=4 if on else 0),e,(x,F-.02,3.0),n=20) for i,x in enumerate(np.linspace(-1.0,1.0,7))]
    x1,x2=1.02,.96; wsz=((1.72,F-.005),(2.44,F+.125)); 
    for a,b_ in((-1,-.03),(.03,1)): meshob('tws',[(x1*a,wsz[0][1],1.72),(x1*b_,wsz[0][1],1.72),(x2*b_,wsz[1][1],2.44),(x2*a,wsz[1][1],2.44)],[(0,1,2,3)],gl,e,smooth=False).location=(0,-.012,0); tube([(x1*a,wsz[0][1]-.014,1.72),(x1*b_,wsz[0][1]-.014,1.72),(x2*b_,wsz[1][1]-.014,2.44),(x2*a,wsz[1][1]-.014,2.44)],.016,bk,e,cyc=True,poly=True)
    [tube([(x,F-.03,1.71),(x+.42,F+.03,2.02)],.008,bk,e) for x in(-.75,.20)]
    # tassels and a lemon-chilli charm over the windscreen
    for i in range(21): x=-1.0+.1*i; tube([(x,F+.07,2.46),(x,F+.045,2.36-.03*(i%2))],.010,mat('ts%d'%(i%3),((.6,.02,.05),(.8,.5,.03),(.03,.30,.12))[i%3],.8),e,rad=[.5,1.6])
    [tube([(.02*k,F-.05,1.62-.05*k),(.02*k+.01,F-.06,1.52-.05*k)],.008,mat('chi',(.05,.25,.03),.3),e,rad=[1,.2]) for k in range(4)]; lathe([(-.03,.0),(-.02,.018),(0,.024),(.02,.018),(.03,.0)],mat('lem',(.8,.65,.05),.4),e,(0,F-.055,1.66))
    box((0,F-.02,1.27),(1.55,.05,.52),bk,e,.02); [box((0,F-.05,z),(1.45,.025,.035),ch,e,.008) for z in np.linspace(1.08,1.46,6)]; [headlamp(e,(s_*.88,F-.04,1.20),.115,on,40) for s_ in(-1,1)]; [box((s_*1.05,F-.01,1.48),(.16,.05,.10),mat('ind',(.80,.25,.02),.3,emit=2 if on else 0),e,.015) for s_ in(-1,1)]; [art(e,(s_*.93,F-.028,.93),(.36,.26),((.03,.18,.10),(.75,.42,.03),(.45,.02,.03)),5+s_) for s_ in(-1,1)]
    box((0,F-.16,.70),(W+.06,.20,.26),ye,e,.04); text('HORN  OK  PLEASE',.135,mat('hop',(.45,.02,.02),.4),e,(0,F-.265,.71),font=FB,ext=.002); plate(e,(0,F-.24,.50),'UA 12 1998',col=(.80,.55,.05))
    for s_ in(-1,1):
        tube([(s_*(W/2),F+.25,2.35),(s_*(W/2+.28),F+.02,2.30),(s_*(W/2+.28),F+.02,1.75),(s_*(W/2),F+.12,1.65)],.014,ch,e); box((s_*(W/2+.28),F+.02,2.03),(.22,.05,.40),bk,e,.02); q=[(F+.30,1.72),(F+.40,2.36),(F+1.28,2.36),(F+1.28,1.72)]; meshob('tsg',[(s_*(W/2+.004),y,z) for y,z in q],[(0,1,2,3) if s_>0 else (3,2,1,0)],gl,e,smooth=False); tube([(s_*(W/2+.006),y,z) for y,z in q],.014,bk,e,cyc=True,poly=True); art(empty(e,(s_*(W/2+.012),F+.80,1.18),(0,0,s_*math.pi/2)),(0,0,0),(.95,.62),((.02,.10,.22),(.75,.42,.03),(.55,.03,.03)),1); box((s_*(W/2+.03),F+.80,.52),(.20,.55,.05),bk,e,.01)
    y0,y1=F+1.85,4.2; L=y1-y0; box((0,(y0+y1)/2,1.02),(W,L,.16),bk,e,.02); 
    for s_ in(-1,1):
        for i in range(6): box((s_*W/2,(y0+y1)/2,1.22+.215*i),(.05,L,.20),(wd,or_,bl,wd,ye,wd)[i],e,.012)
        for y in np.linspace(y0+.05,y1-.05,8): box((s_*(W/2+.04),y,1.75),(.05,.08,1.42),gr,e,.012)
        [art(empty(e,(s_*(W/2+.030),y,1.76),(0,0,s_*math.pi/2)),(0,0,0),(.62,.46),((.75,.42,.03),(.03,.20,.10),(.55,.03,.03)),20+i) for i,y in enumerate(np.linspace(y0+.60,y1-.60,5))]
    box((0,y0,1.85),(W,.06,1.60),wd,e,.012); box((0,y1,1.75),(W,.06,1.40),wd,e,.012); tp_=fabric('tarp',(.055,.075,.06),weave=120,wet=.5,rough=.6); n=26; k=34; T_=[]
    for j in range(k):
        for i in range(n): u=-1+2*i/(n-1); y=y0-.06+(L+.12)*j/(k-1); a=abs(u); T_.append((u*(W/2+.09),y,2.52+.42*math.sqrt(max(0,1-a**2.6))-.10*(a>.97)+.045*math.cos(y*4.4)*(1-a)+.012*math.sin(u*22+y*9)))
    meshob('tarp',T_,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(k-1) for i in range(n-1)],tp_,e,sub=1); [tube([(s_*(W/2+.10),y,2.44),(s_*(W/2+.10),y+.35,1.95),(s_*(W/2+.10),y+.7,2.44)],.008,mat('rope',(.35,.27,.15),.9),e) for s_ in(-1,1) for y in np.arange(y0,y1-.6,.7)]
    for y in(F+.92,2.3,3.35): [wheel(e,(s_*(W/2-.14),y,.50),.50,.28,rim=.56,steel=(.40,.05,.03),side=s_) for s_ in(-1,1)]
    return e
def bus(p=(0,0,0),yaw=0,on=True):   # hill-road bus, our own colours: cream, green band, marigolds
    e=empty(None,p,(0,0,yaw)); cr=carpaint('bcr',(.66,.60,.46),h_=.75); gn=carpaint('bgn',(.012,.20,.13),h_=.30); rd=paint('brd',(.42,.035,.02),wet=.5); bk=mat('trim',(.014,.014,.015),.55,bump=(200,.3,.001)); gl=glassm(.5); wl=mat('wl',(1,.70,.36),.5,emit=1.1 if on else 0); ch=mat('chr',(.6,.6,.6),.15,metal=1); W=2.42; F=-4.4; B=4.4
    prism([(F+.03,.55),(F,1.0),(F+.02,1.55),(F+.13,2.75),(F+.30,2.98),(B-.20,2.98),(B-.03,2.80),(B,.62),(B-.06,.52)],W,cr,e,.09,seg=6); box((0,.02,1.12),(W+.014,B-F-.12,.30),gn,e,.02); box((0,.02,1.32),(W+.018,B-F-.14,.045),rd,e,.008); box((0,F+.012,1.10),(W-.12,.05,.30),gn,e,.02)
    for a,b_ in((-1,-.02),(.02,1)): x1,x2=1.10,1.05; q=[(x1*a,F-.006,1.58),(x1*b_,F-.006,1.58),(x2*b_,F+.084,2.50),(x2*a,F+.084,2.50)]; meshob('bws',q,[(0,1,2,3)],gl,e,smooth=False).location=(0,-.012,0); tube([(x,y-.014,z) for x,y,z in q],.016,bk,e,cyc=True,poly=True)
    [tube([(x,F-.03,1.57),(x+.45,F+.02,1.95)],.008,bk,e) for x in(-.85,.20)]; box((0,F+.10,2.70),(1.75,.05,.27),bk,e,.02); sign('dest',1.60,e,(0,F+.072,2.70),emit=3 if on else 0)
    for i in range(27): u=i/13-1; [lathe([(-.03,.012),(-.015,.034),(.01,.036),(.03,.012)],mat('mg%d'%(i%2),((.85,.30,.01),(.85,.55,.03))[i%2],.8,bump=(160,1,.01)),e,(u*1.04,F-.035,2.44-.20*(1-(2*(abs(u)%.5)/.5-1)**2)),n=14)]
    [headlamp(e,(s_*.90,F-.03,.86),.105,on,40) for s_ in(-1,1)]; [headlamp(e,(s_*.64,F-.03,.86),.075,on,18) for s_ in(-1,1)]; box((0,F-.02,.86),(.80,.04,.20),bk,e,.015); box((0,F-.10,.60),(W+.04,.18,.22),ch,e,.04); plate(e,(0,F-.20,.60),'UK 07 PA 4410',col=(.80,.55,.05)); [box((s_*1.08,F+.02,1.05),(.12,.06,.09),mat('ind',(.80,.25,.02),.3,emit=2 if on else 0),e,.015) for s_ in(-1,1)]
    for s_ in(-1,1):
        tube([(s_*(W/2-.05),F+.12,2.55),(s_*(W/2+.26),F-.12,2.45),(s_*(W/2+.26),F-.12,2.25)],.014,bk,e); box((s_*(W/2+.26),F-.12,2.05),(.20,.06,.38),bk,e,.03)
        for i in range(7):
            y=F+.95+i*1.12
            if s_<0 and i==0: box((s_*(W/2+.006),y,1.60),(.02,.86,1.95),gn,e,.02); box((s_*(W/2+.012),y,2.0),(.02,.66,.80),gl,e,.01); continue
            box((s_*(W/2-.02),y,2.02),(.02,.92,.74),wl,e,.01); box((s_*(W/2+.006),y,2.02),(.012,.94,.76),gl,e,.02); tube([(s_*(W/2+.014),y+a,2.02+b_) for a,b_ in((-.47,-.38),(.47,-.38),(.47,.38),(-.47,.38))],.012,ch,e,cyc=True,poly=True); [tube([(s_*(W/2+.018),y-.47,z),(s_*(W/2+.018),y+.47,z)],.007,ch,e,poly=True) for z in(1.78,1.90,2.02)]
        t_=empty(e,(s_*(W/2+.012),.3,1.12),(0,0,s_*math.pi/2)); sign('seva',2.5,t_,(0,-.005,0))
    [tube([(s_*.95,F+1.3,3.10),(s_*.95,B-1.0,3.10)],.016,ch,e) for s_ in(-1,1)]; r=np.random.default_rng(4)
    for i in range(9): box((r.uniform(-.55,.55),F+1.8+i*.62,3.13+.12),(r.uniform(.4,.8),r.uniform(.35,.55),r.uniform(.22,.36)),(fabric('lg%d'%(i%4),((.10,.03,.03),(.04,.07,.12),(.14,.11,.05),(.03,.06,.04))[i%4],weave=300)),e,.06,(0,0,r.uniform(-.2,.2)))
    [wheel(e,(s_*(W/2-.14),y,.48),.48,.27,rim=.56,steel=(.50,.48,.42),side=s_) for s_ in(-1,1) for y in(F+1.95,2.6)]; return e
