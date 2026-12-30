"""Panna Palat Kahani, book logo: an open book, pages in flight, the night story stands up out of it like a paper theatre. sh run.sh logo3.py <px> <spp> [out]"""
from vehicles import *; import time
PX=int(sys.argv[1]); spp=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else '/home/claude/logo/b/book.png'; R=math.radians; r=np.random.default_rng(4)
s=setup(PX,PX,spp,amb=(.02,.03,.07),amb_e=.55); s.render.film_transparent=True; s.view_settings.view_transform='AgX' if 'AgX' in [i.identifier for i in s.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
W,DD=1.18,1.55; pap=mat('pap',(.74,.56,.34),.75,sss=0); edg=mat('edg',(.55,.40,.22),.85); lea=mat('lea',(.16,.028,.018),.42,bump=(90,.6,.003),coat=.3); gold=mat('gld',(.95,.58,.16),.24,metal=1)
def glow(n,c,e): m=mat(n,c,.6,emit=e); return m
def surf(P,m,par=None,smooth=True):   # grid of points (a,b,3)
    P=np.asarray(P); a,b=P.shape[:2]; o=meshob('sf',[tuple(p) for p in P.reshape(-1,3)],[(i*b+j,i*b+j+1,i*b+b+j+1,i*b+b+j) for i in range(a-1) for j in range(b-1)],m,par,smooth=smooth); return o
def tex_page(n,seed,ink=True):   # old paper with lines of writing
    from PIL import ImageDraw; I=PI.new('RGB',(900,1200),(214,184,132)); a=np.asarray(I).astype(float); q=np.random.default_rng(seed); no=nz2(900,1200,160,seed)*.6+nz2(900,1200,28,seed+1)*.4; Y,X=np.mgrid[0:1200,0:900]; ed=np.minimum(np.minimum(X,899-X),np.minimum(Y,1199-Y))/160.; a*=(.80+.32*no)[...,None]; a*=(.55+.45*np.clip(ed,0,1)**.6)[...,None]; I=PI.fromarray(np.clip(a,0,255).astype('uint8')); d=ImageDraw.Draw(I)
    if ink:
        for i in range(24):
            y=120+i*40; x=95
            while x<790: w_=q.uniform(26,92); (d.line((x,y,min(x+w_,805),y),fill=(70,38,20),width=3),[d.line((x+k,y,x+k+q.uniform(-4,4),y+q.uniform(9,19)),fill=(78,42,22),width=3) for k in np.arange(4,w_-4,q.uniform(9,14))]); x+=w_+18
    p=f'/home/claude/logo/b/{n}.png'; I.save(p); return p
def pmat(n,p,tr=0):
    m,N,L,b=newmat(n); t=N.new('ShaderNodeTexImage'); t.image=img(p); u=N.new('ShaderNodeUVMap'); u.uv_map='uv'; L.new(u.outputs[0],t.inputs[0]); L.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.8
    if tr: b.inputs['Emission Strength'].default_value=tr; L.new(t.outputs[0],b.inputs['Emission Color'])
    return m
def page(curve,m,y0=-DD/2,y1=DD/2,ny=14,curl=0):   # curve: (x,z) from the spine outwards
    c=np.asarray(curve); k=len(c); P=np.zeros((k,ny,3)); t=np.linspace(0,1,ny)
    for j in range(ny): P[:,j,0]=c[:,0]; P[:,j,1]=y0+(y1-y0)*t[j]; P[:,j,2]=c[:,1]+curl*(np.linspace(0,1,k)**2)*(t[j]-.5)**2
    o=surf(P,m); uv=o.data.uv_layers.new(name='uv'); g=[(i/(k-1),t[j]) for i in range(k) for j in range(ny)]; uv.data.foreach_set('uv',np.array([g[l.vertex_index] for l in o.data.loops],np.float32).ravel()); return o
prof=lambda T,n=40:[(x,T*(min(1,(x/.16))**.55)*(1-.42*max(0,x-.16)/(W-.16))+.03) for x in np.linspace(0,W,n)]
mp=[pmat(f'pg{i}',tex_page(f'pg{i}',i)) for i in range(3)]; mg=pmat('pgl',tex_page('pgl',9),.25)
# covers, page blocks
for sx in(-1,1):
    box((sx*(W/2+.03),0,-.02),(W+.10,DD+.12,.045),lea,None,.018); [box((sx*(W+.045),sy*(DD/2+.03),.006),(.13,.13,.02),gold,None,.012) for sy in(-1,1)]
    for i in range(9): T=.05+.026*i; c=[(sx*x*(1-.006*(8-i)),z) for x,z in prof(T)]; page(c,edg if i<8 else mp[0 if sx<0 else 1])
    c=np.array(prof(.258)); P=np.zeros((40,2,3)); P[:,0]=np.stack([sx*c[:,0],0*c[:,0]-DD/2,0*c[:,0]+.012],1); P[:,1]=np.stack([sx*c[:,0],0*c[:,0]-DD/2,c[:,1]],1); surf(P,edg)
lathe([(-DD/2-.06,.05),(DD/2+.06,.05)],lea,None,(0,0,-.015),(math.pi/2,0,0))
def fly(th,cv,L=W,n=40): a=R(th); x=z=0; o=[(0,.24)]; ds=L/(n-1); [(lambda q:(o.append((o[-1][0]+math.cos(q)*ds,o[-1][1]+math.sin(q)*ds))))(a+R(cv)*(i/(n-1))**1.3) for i in range(1,n)]; return o
for th,cv,m,cu in((22,-34,mp[2],.10),(40,-46,mg,.16),(60,-62,mp[1],.22),(150,42,mp[2],.12)): page(fly(th,cv),m,curl=cu)
# the paper theatre at the back of the book
def cut(pts,y,m,th=.012): n=len(pts); return meshob('cut',[(x,y,z) for x,z in pts]+[(x,y+th,z) for x,z in pts],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,None,smooth=False)
dk=[mat(f'dk{i}',c,.85) for i,c in enumerate(((.030,.045,.095),(.016,.024,.055),(.008,.010,.024)))]; lit=glow('lit',(1,.50,.12),7); red=glow('red',(1,.03,.015),16)
moon=mat('moon',(1,.36,.05),.9,emit=1.25); mx,mz,mr=.10,1.42,.60; cut([(mx+mr*math.cos(a),mz+mr*math.sin(a)) for a in np.linspace(0,2*math.pi,90,endpoint=False)],.72,moon)
def round_(p,k=2):   # soften corners
    for _ in range(k): p=[q for a,b in zip(p,p[1:]+p[:1]) for q in((a[0]*.78+b[0]*.22,a[1]*.78+b[1]*.22),(a[0]*.22+b[0]*.78,a[1]*.22+b[1]*.78))]
    return p
m2=mat('moon2',(1,.27,.02),.9,emit=.95)
for x,z,q in((-.20,.16,.13),(.16,.30,.085),(.30,-.02,.10),(-.05,-.14,.07),(-.38,-.10,.06),(.02,.44,.05)): cut([(mx+x+q*math.cos(a),mz+z+q*math.sin(a)) for a in np.linspace(0,2*math.pi,40,endpoint=False)],.712,m2,.003)
def pine(x,z0,h,y,m,lean=0):
    L_,k=[],7
    for i in range(k): t=i/k; w=.30*h*(1-t)*.62+.012; L_+=[(-w*(.35 if i else .10),z0+h*(.12+.86*t)),(-w,z0+h*(.085+.86*t)-.01)] if i else [(-.02*h,z0),(-.02*h,z0+.10*h),(-w,z0+.075*h)]
    q=[(a,b) for a,b in L_]; q=[(-.02*h,z0),(-.02*h,z0+.1*h)]+[p for i in range(k) for p in((-(.30*h*(1-i/k)*.62+.012),z0+h*(.10+.86*i/k)),(-(.30*h*(1-i/k)*.62+.012)*.42,z0+h*(.10+.86*(i+.92)/k)))]+[(0,z0+h)]; full=q+[(-a,b) for a,b in q[:-1][::-1]]; cut([(x+a+lean*(b-z0),b) for a,b in full],y,m)
zb=.16
for x,h in((-1.02,1.25),(-.80,1.52),(.98,1.38),(.80,1.10),(1.16,1.0),(-1.2,.95)): pine(x,zb,h,.60,dk[0],r.uniform(-.03,.03))
# the bungalow
hy=.42; hx=.13; cut([(hx-.52,zb),(hx-.52,.92),(hx-.62,.90),(hx-.30,1.24),(hx-.02,1.24),(hx-.02,1.36),(hx+.09,1.36),(hx+.09,1.24),(hx+.30,1.24),(hx+.62,.90),(hx+.52,.92),(hx+.52,zb)],hy,dk[1])
for x,z,w,h in((-.34,.74,.13,.20),(-.10,.74,.13,.20),(.14,.74,.13,.20),(.36,.74,.13,.20),(-.34,.42,.13,.18),(.36,.42,.13,.18)):
    on=(x,z) in((.14,.74),(-.34,.42),(.36,.42)); box((hx+x,hy-.004,z),(w,.012,h),lit if on else dk[2],None,.002); [box((hx+x,hy-.013,z+q),(w+.02,.012,.012),dk[2],None,0) for q in(-h/2,0,h/2)]; [box((hx+x+q,hy-.013,z),(.012,.012,h),dk[2],None,0) for q in(-w/2,0,w/2)]
box((hx,hy-.004,.36),(.17,.012,.34),lit,None,.002); cut([(hx-.66,.60),(hx+.66,.60),(hx+.58,.545),(hx-.58,.545)],hy-.10,dk[2])
for x in(-.56,-.28,.28,.56): box((hx+x,hy-.09,.36),(.026,.02,.42),dk[2],None,.002)
for x,h in((-.86,1.02),(-1.10,.80),(1.05,.92)): pine(x,zb,h,.22,dk[2],r.uniform(-.03,.03))
# the tall one with the smile, and a boy with a lantern who has not seen it
sx_=-.50; S_=[(-.10,zb),(-.085,.72),(-.17,.50),(-.20,.30),(-.225,.31),(-.20,.62),(-.15,.98),(-.05,1.06),(-.035,1.10),(-.085,1.17),(-.090,1.28),(-.055,1.36),(0,1.385)]; cut(round_([(sx_+a,b) for a,b in S_]+[(sx_-a,b) for a,b in S_[:-1][::-1]]),.10,dk[2])
for q in(-1,1): cut([(sx_+q*.036+.017*math.cos(a),1.275+.009*math.sin(a)+q*.18*.017*math.cos(a)) for a in np.linspace(0,2*math.pi,14,endpoint=False)],.086,red)
gt=glow('grt',(1,.80,.55),3.2); [cut([(sx_+a,z1),(sx_+b,z2),(sx_+b,z2-.018),(sx_+a,z1-.018)],.086,gt,.006) for a,b in [(-.056+.0125*i,-.056+.0125*i+.0095) for i in range(9)] for z1,z2 in [(1.200+6*a*a,1.200+6*b*b)]]
bx=.0; by=-.72; zo=.10; B_=[(-.075,zb),(-.075,.30),(-.095,.33),(-.105,.47),(-.07,.525),(-.030,.535),(-.030,.55),(-.062,.58),(-.066,.645),(-.03,.69),(0,.695)]; cut(round_([(bx+a,b+zo) for a,b in B_]+[(bx-a,b+zo) for a,b in B_[:-1][::-1]]),by,dk[2]); box((bx+.13,by,.47+zo),(.13,.014,.024),dk[2],None,.003); box((bx+.19,by,.35+zo),(.060,.03,.095),lit,None,.008); [box((bx+.19,by,.35+zo+q),(.078,.036,.018),dk[2],None,.003) for q in(-.055,.055)]; tube([(bx+.17,by,.41+zo),(bx+.19,by,.45+zo),(bx+.21,by,.41+zo)],.005,dk[2],None); point((bx+.19,by-.07,.36+zo),(1,.52,.16),7,.03)
# loose pages and light
for i,(x,y,z,a,b,c,q) in enumerate(((1.12,.0,1.62,60,20,30,.26),(.92,-.2,2.02,20,50,-20,.20),(-.98,.1,1.92,40,-40,10,.22),(-1.22,-.1,1.50,70,-20,40,.17),(.48,.1,2.26,30,30,60,.15),(-.38,.2,2.20,50,-10,-30,.13))):
    o=page([(t*q*.75-q*.37,.10*q*math.sin(t*3.2)) for t in np.linspace(0,1,10)],(mp+[mg])[i%4],-q/2,q/2,6); o.location=(x,y,z); o.rotation_euler=(R(a),R(b),R(c))
point((0,.30,.30),(1,.50,.14),46,.10); point((.0,-.05,.34),(1,.55,.2),20,.08); area((0,.66,.9),(0,-.6,.3),(1,.62,.28),60,.9); area((-2.2,-2.2,2.6),(0,0,.4),(1,.70,.42),62,1.0); area((2.6,1.0,2.6),(0,0,.8),(.35,.55,1),150,.9); area((-2.6,1.2,2.4),(0,0,.8),(.35,.55,1),120,.9); area((.3,-2.6,.6),(0,-.5,.2),(1,.62,.32),20,.7)
camera((0,-5.2,2.55),(0,.10,.985),62); s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.filepath=OUT; t=time.time(); s.view_settings.look='High Contrast'; s.cycles.max_bounces=6; bpy.ops.render.render(write_still=True); print('OK',round(time.time()-t))
