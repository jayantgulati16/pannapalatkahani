"""ज़मीन मत छूना: our own cast. Everything is posed in root-local space, so a root can be scaled, or turned upside down on a ceiling."""
import sys; sys.path.insert(0,'/home/claude/b3d')
from kit import *
def hf(v):
    z=v.z; w=1-.27*max(0,-z)**1.5+.06*math.exp(-((z+.22)/.22)**2); return V((v.x*.335*w,v.y*.325*(1-.16*max(0,-z)**1.5)-(.030*max(0,-z)**2),z*.400))
def FY(x,z):   # front of the face at (x,z)
    q=max(-.98,min(.98,z/.400)); w=1-.27*max(0,-q)**1.5+.06*math.exp(-((q+.22)/.22)**2); a=x/(.335*w); return -math.sqrt(max(.02,1-a*a-q*q))*.325*(1-.16*max(0,-q)**1.5)-.030*max(0,-q)**2
MZ=-.218
def hairs(name,strands,depth,m,parent,res=1,ru=4):   # many strands in ONE curve object
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=depth; cu.bevel_resolution=res; cu.resolution_u=ru; cu.materials.append(m)
    for pts,rad in strands:
        sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
        for b,p,q in zip(sp.bezier_points,pts,rad): b.handle_left_type=b.handle_right_type='AUTO'; b.co=p; b.radius=q
    return link(bpy.data.objects.new(name,cu),parent)
def weave(m,scale=(150,90),st=.35,dist=.004):   # real cloth weave on top of a loft material (UV)
    nt=m.node_tree; N=nt.nodes; L=nt.links; p=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]; tc=[n for n in N if n.type=='TEX_COORD'][0]; hs=[]
    for d,s_ in(('X',scale[0]),('Y',scale[1])):
        w=N.new('ShaderNodeTexWave'); w.bands_direction=d; w.inputs['Scale'].default_value=s_/6.28; w.inputs['Distortion'].default_value=.6; L.new(tc.outputs['UV'],w.inputs['Vector']); hs.append(w.outputs['Fac'])
    x=N.new('ShaderNodeMath'); x.operation='MULTIPLY'; L.new(hs[0],x.inputs[0]); L.new(hs[1],x.inputs[1]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=dist; L.new(x.outputs[0],b.inputs['Height'])
    if p.inputs['Normal'].links: L.new(p.inputs['Normal'].links[0].from_socket,b.inputs['Normal'])
    L.new(b.outputs[0],p.inputs['Normal']); return m
VAR={'gopi':('bittu',dict(skin=(.36,.165,.080),shirt=(.62,.20,.045),shirt2=(.46,.13,.03),low=(.09,.12,.20),fat=1.17,cap=1)),
 'kaka':('papa',dict(skin=(.37,.185,.105),hair=(.62,.60,.56),vest=(.46,.40,.30),lungi=(.42,.36,.26),lungi2=(.36,.30,.21),gamcha=(.10,.25,.16),gamcha2=(.45,.42,.28),turban=(.50,.20,.03),nobeard=1,nolan=1)),
 'gmaa':('maa',dict(skin=(.40,.185,.095),sari=(.03,.19,.15),sari2=(.02,.12,.10),blouse=(.40,.20,.03),fat=1.10)),
 'v1':('papa',dict(skin=(.42,.21,.12),vest=(.12,.20,.26),lungi=(.30,.10,.08),lungi2=(.20,.06,.05),gamcha=(.45,.30,.05),nobeard=1,nolan=1)),
 'v2':('maa',dict(skin=(.44,.22,.13),sari=(.30,.17,.03),sari2=(.20,.11,.02),blouse=(.20,.03,.05)))}
class Person:
    def __init__(s,k):
        s.n=k; k,O=VAR.get(k,(k,{})); OG=O.get; s.k=k; c=dict(bittu=((.43,.205,.105),(.55,.24,.15)),munni=((.47,.235,.13),(.60,.27,.18)),maa=((.45,.215,.115),(.52,.22,.13)),fake=((.38,.235,.17),(.30,.20,.17)),papa=((.33,.155,.085),(.24,.11,.06)))[k]
        c=(OG('skin',c[0]),tuple(x*1.12 for x in OG('skin',c[1]))); kid=k in('bittu','munni'); fem=k in('munni','maa','fake'); F=k=='fake'; s.F=F
        skin=s.skin=mat('skin',tuple(min(.8,x*1.22) for x in c[0]),.56,sss=.30,var=(tuple(min(.8,x*1.18) for x in c[1]),7,.22),bump=('noise',130,.16,.0035)); lipm=mat('lip',(.36,.06,.05) if k in('maa','fake') else (.34,.115,.08),.4,sss=.2)
        white=mat('eyew',(.84,.82,.77),.16,coat=1); iris=mat('iris',(.012,.010,.010) if F else (.17,.065,.018),.2,coat=1); blk=mat('blk',(.003,.003,.004),.12,coat=1)
        hair=s.hair=mat('hair',OG('hair',(.012,.009,.009)),.42,var=((.05,.045,.045),30,.2) if k=='papa' and not OG('hair') else None,bump=('noise',70,.5,.008)); dark=mat('md',(.05,.006,.006),.6); tooth=mat('tooth',(.62,.55,.38) if F else (.86,.82,.72),.28)
        red=mat('rib',(.55,.015,.02),.6,sheen=.3); gold=mat('gold',(.85,.55,.16),.28,metal=.9)
        s.root=empty('root'); s.body=empty('body',s.root); B=s.body; s.neck=1.235; s.head=empty('head',B,(0,-.02,s.neck)); H=s.hc=empty('hc',s.head,(0,0,.33)); H.scale=(1.06,1.06,1.0) if kid else (.86,.86,.90)
        s.lim=dict(a=(.30,.29),l=(.27,.27)); s.sh=(.185,1.10); s.hip=.58
        if F: s.lim['a']=(.62,.66)
        # ---- clothes
        def wob(n,a,z0,z1): return lambda th,z: a*max(0,min(1,(z1-z)/(z1-z0)))*(math.sin(n*th+1)+.4*math.sin((2*n-1)*th))+.012*math.sin(3*th+z*19)
        sl=None; low=None
        if k=='bittu':
            sh=mat('shirt',OG('shirt',(.035,.235,.240)),.8,sheen=.3,var=(OG('shirt2',(.025,.15,.165)),4,.25),bump=('noise',90,.35,.005)); weave(sh); low=mat('short',OG('low',(.19,.105,.05)),.85,bump=('noise',80,.4,.005)); sl=sh
            loft('sh',dense([(.52,.262,.215,0,0),(.62,.245,.195,0,0),(.85,.225,.175,0,0),(1.05,.228,.170,0,0),(1.15,.185,.145,0,0),(1.22,.105,.105,0,-.005)],7),sh,B,n=64,fold=wob(6,.03,.5,.9)); loft('hipb',dense([(.47,.20,.17,0,0),(.62,.225,.18,0,0)],3),low,B,n=40)
            for R0,z in((.262,.522),): tube('hem',[(R0*1.03*math.cos(a),.215*1.03*math.sin(a),z+.006*math.sin(3*a)) for a in [2*pi*i/24 for i in range(24)]],.0075,sh,B,cyc=True)
            thd=mat('thd',(.80,.62,.25),.6); hairs('stz',[([(x+.020*q,-.198-.02*max(0,.9-z)*.7,z),(x-.020*q+.012,-.198-.02*max(0,.9-z)*.7,z-.02)],[1,1]) for x in(-.034,.034) for z in [1.13-.028*i for i in range(14)] for q in(-.4,.4)],.0022,thd,B)
            tube('plk',[(0,-.178,1.15),(0,-.186,1.0),(0,-.190,.85),(0,-.205,.70)],.010,sh,B)
            for z in(1.09,.97,.85): sphere('bt',(.016,.010,.016),(0,-.198,z),mat('btn',(.75,.70,.58),.4),B,n=12)
            pm=mat('patch',(.62,.30,.06),.85,checker=((.35,.12,.03),26,'Object')); q=mesh('patch',[(-.055,0,-.05),(.055,0,-.05),(.05,0,.055),(-.05,0,.05)],[(0,1,2,3)],pm,B,solid=.012,smooth=False); q.location=(.115,-.192,.72); q.rotation_euler=(0,.12,.32)
            tube('thr',[(.112*math.cos(a),-.01+.112*math.sin(a),1.215-.03*math.sin(a)*-1*(math.sin(a)<0)) for a in [2*pi*i/14 for i in range(14)]],.007,blk,B,cyc=True); sphere('tav',(.030,.018,.036),(0,-.150,1.155),mat('tin',(.6,.6,.62),.3,metal=.9),B,n=18)
        elif k=='munni':
            fr=mat('frock',(.86,.46,.035),.75,sheen=.35,dots=((.90,.84,.70),(15,9,1),.24),bump=('noise',80,.3,.004)); weave(fr); sl=fr
            loft('fr',dense([(.36,.40,.36,0,0),(.55,.33,.29,0,0),(.76,.215,.175,0,0),(.82,.205,.165,0,0),(1.02,.215,.165,0,0),(1.13,.180,.14,0,0),(1.21,.10,.10,0,-.005)],7),fr,B,n=90,fold=wob(9,.075,.36,.78),cap=True); loft('sash',[(.765,.216,.176,0,0),(.775,.228,.188,0,0),(.815,.224,.184,0,0),(.825,.212,.172,0,0)],red,B,cap=False,n=48)
            loft('ped',dense([(.34,.36,.32,0,0),(.60,.24,.20,0,0)],4),mat('ped',(.75,.70,.60),.8),B,n=60,fold=wob(9,.07,.34,.7))
        elif k in('maa','fake'):
            sa=mat('sari',OG('sari',(.36,.012,.075) if not F else (.27,.010,.055)),.58,sheen=.4,dots=((.85,.55,.16),(38,13,1),.11),var=(OG('sari2',(.22,.008,.045)),3,.22),bump=('noise',28,.25,.008)); bl=mat('blouse',OG('blouse',(.05,.16,.10)),.7,bump=('noise',90,.3,.004)); weave(sa,(260,120),.3,.003); weave(bl); sl=bl
            loft('sari',dense([(.03,.345,.31,0,.02),(.30,.30,.26,0,.01),(.62,.265,.215,0,0),(.80,.205,.165,0,0),(.92,.195,.155,0,0),(1.05,.215,.165,0,0),(1.14,.180,.140,0,0),(1.215,.095,.095,0,0)],8),sa,B,n=120,fold=wob(8,.055,.03,.8)); loft('bord',dense([(.025,.352,.317,0,.02),(.095,.338,.303,0,.018)],3),gold,B,cap=False,n=120,fold=wob(8,.055,.03,.8))
            # pallu
            pts=[(-.20,-.17,.80),(-.10,-.205,.92),(.04,-.200,1.04),(.150,-.130,1.150),(.190,.02,1.185),(.175,.17,1.09),(.165,.235,.85),(.17,.27,.52)]; vs=[];fs=[];uv=[]
            for i,p in enumerate(pts):
                a=V(pts[max(0,i-1)]);b=V(pts[min(len(pts)-1,i+1)]); d=(b-a).normalized(); nrm=V((p[0]*.8,p[1],.05 if i not in(3,4) else 1.4)).normalized(); w=d.cross(nrm).normalized()*(.095 if i<6 else .13)
                for j in range(9): u=j/4-1; vs.append(V(p)+w*u+nrm*(.022*math.cos(u*7)+.012)); uv.append((j/8*.4,i*.12))
            for i in range(len(pts)-1):
                for j in range(8): q=i*9+j; fs.append((q,q+1,q+10,q+9))
            mesh('pallu',vs,fs,sa,B,uvs=uv,solid=.012,sub=2)
            for e in(0,8): tube('pb',[vs[i*9+e] for i in range(len(pts))],.011,gold,B,ru=8)
            tube('mang',[(.125*math.sin(a),-.05-.115*math.cos(a),1.20-.10*math.cos(a)) for a in [-1.5+3*i/10 for i in range(11)]],.008,blk,B); sphere('mp',(.026,.014,.030),(0,-.175,1.085),gold,B,n=16)
        else:
            ve=mat('vest',OG('vest',(.40,.36,.28)),.9,var=((.15,.105,.06),3.2,.2),bump=('noise',70,.5,.006)); low=lu=mat('lungi',OG('lungi',(.13,.15,.20)),.85,checker=(OG('lungi2',(.055,.07,.12)),13,'Object'),var=((.09,.065,.04),2.4,.16),bump=('noise',70,.4,.006))
            weave(ve); weave(lu)
            loft('vest',dense([(.62,.232,.185,0,0),(.85,.222,.172,0,0),(1.02,.235,.172,0,0),(1.13,.185,.142,0,0),(1.20,.105,.10,0,0)],7),ve,B,n=60,fold=wob(5,.02,.6,.9)); loft('lungi',dense([(.22,.275,.245,0,0),(.45,.262,.225,0,0),(.66,.245,.198,0,0),(.72,.236,.19,0,0)],7),lu,B,n=90,fold=wob(7,.055,.22,.65))
            ga=mat('gamcha',OG('gamcha',(.50,.030,.025)),.9,sheen=.4,checker=(OG('gamcha2',(.62,.50,.36)),15,'Object'),bump=('noise',90,.5,.006))
            tube('g1',[(-.13,-.165,.78),(-.135,-.185,.98),(-.13,-.12,1.16),(0,.10,1.235),(.13,-.12,1.16),(.14,-.185,.92),(.15,-.175,.66)],.052,ga,B,rad=[1.15,1,.9,1.1,.9,1,1.2])
        # neck
        tube('neck',[(0,0,1.10),(0,-.005,1.33)],.082 if not kid else .072,skin,B)
        # ---- head
        o=sphere('skull',None,(0,0,0),skin,H,fn=hf,n=64)
        for sx in(-1,1):
            hairs('br_',[([(sx*(.075+.10*u),-.312+.045*u*u,.183+.020*math.sin(pi*u)+q*.006),(sx*(.098+.10*u),-.316+.05*u*u,.202+.018*math.sin(pi*u)-.012*u+q*.006)],[1,.2]) for u in [i/9 for i in range(0)] for q in(-1,0,1)] or [([(0,0,0),(0,.001,0)],[.01,.01])],.003,hair,H)
            sphere('ear',None,(sx*.325,.035,-.015),skin,H,fn=lambda v,sx=sx:V((v.x*.030+sx*.02,v.y*.052,v.z*.085*(1-.18*(v.z<0)))),n=24)
            if fem: sphere('jh',(.020,.020,.030),(sx*.350,.005,-.115),gold,H,n=14)
        R=s.R=.118 if kid else .104; s.eyes=[]; ex=.130 if kid else .125
        for sx in(-1,1):
            e=empty('eye',H,(sx*ex,-.225,.02)); sphere('ball',(R,R,R*1.10),(0,0,0),white if not F else iris,e,n=48); g=empty('gz',e); capm('iris',R*1.035,.60 if kid else .54,iris,g); capm('pup',R*1.05,.36,blk,g)
            sphere('gl',(.018,.008,.022),(-.034,-R*1.045,.046),emis('gl',(1,.95,.85),5 if not F else 9),e,n=16); 
            if not F: sphere('gl2',(.008,.005,.008),(.032,-R*1.07,-.034),emis('gl',(1,.9,.7),2),e,n=12)
            up=sphere('lidu',(R*1.10,R*1.10,R*1.20),(0,0,0),skin,e,n=48,keep=lambda v:v.z>-.001); lo=sphere('lidl',(R*1.09,R*1.09,R*1.18),(0,0,0),skin,e,n=48,keep=lambda v:v.z<.001)
            tube('lash',[(R*1.12*math.sin(a),-R*1.12*math.cos(a),0) for a in [-1.35+2.7*i/8 for i in range(9)]],.0095 if fem else .0055,blk,up,rad=[1.4 if (sx<0 and fem) else .4,.8,1,1,1,1,1,.8,1.4 if (sx>0 and fem) else .4])
            br=tube('brow',[(-sx*.080,0,-.006),(-sx*.03,-.016,.014),(sx*.04,-.010,.016),(sx*.100,.030,-.008)],.0125 if fem else (.018 if kid else .024),hair,H,rad=[.8,1.15,1.0,.35]); s.eyes.append((sx,g,up,lo,br,ex))
        if F:
            for x,z,r in((-.045,.185,.026),(.045,.185,.026),(-.115,.225,.019),(.115,.225,.019)): sphere('x8',(r,r*.8,r),(x,-.325*math.sqrt(max(0,1-(x/.335)**2-(z/.40)**2))-.004,z),blk,H,n=20); sphere('xg',(r*.22,r*.2,r*.22),(x-r*.3,-.325*math.sqrt(max(0,1-(x/.335)**2-(z/.40)**2))-r*.80,z+r*.3),emis('gl',(1,.95,.85),7),H,n=10)
        ns=.85 if kid else 1.05 if k=='papa' else .9
        tube('nose',[(0,-.285,.0),(0,-.322,-.055),(0,-.350,-.098)],.030*ns,skin,H,rad=[.4,.8,1.0]); sphere('nt',(.040*ns,.036*ns,.034*ns),(0,-.350,-.102),skin,H,n=24)
        for sx in(-1,1): sphere('nw',(.021*ns,.024*ns,.018*ns),(sx*.033*ns,-.325,-.108),skin,H,n=16)
        if k in('maa','fake'): sphere('nath',(.009,.007,.009),(.042,-.340,-.106),gold,H,n=10); sphere('bindi',(.021,.008,.021),(0,-.322,.115),mat('bin',(.62,.01,.015),.4),H,n=18)
        s.m=empty('mouth',H,(0,0,MZ)); fs=[(0,1+j,1+(j+1)%24) for j in range(24)]
        for i in range(4):
            for j in range(24): a=1+i*24+j; b=1+i*24+(j+1)%24; fs.append((a,a+24,b+24,b))
        s.mi=mesh('mi',[(0,0,0)]*121,fs,dark,s.m); s.ton=sphere('ton',(1,.022,1),(0,-.012,0),mat('tng',(.42,.07,.06),.4),s.m,n=24); s.lip=Tube('lip',12,.0115,lipm,s.m,cyc=True); s.teeth=[]
        if F:
            for r in(1,-1):
                for i in range(11): u=(i-5)/5; o=loft('fg',[(0,.0125,.010,0,0),(-.030*r,.009,.008,0,0),(-.062*r*(1-.35*abs(u)),.0012,.0012,0,0)],tooth,s.m,n=10); s.teeth.append((o,u,r))
        else:
            for x,w in (((-.024,.0205),(.024,.0205)) if k!='bittu' else ((-.030,.021),(.024,.021))): s.teeth.append((sphere('tt',None,(0,0,0),tooth,s.m,n=20,fn=lambda v,w=w,x=x:V((x+math.copysign(abs(v.x)**.6,v.x)*w,v.y*.013,math.copysign(abs(v.z)**.6,v.z)*.025))),x,1))
        # ---- hair
        rr=random.Random(5)
        def shell(gr,keep,ridge=.0055,nr=64): 
            def f(v):
                p=hf(v); th=math.atan2(v.x,max(1e-6,v.z+.6)) if fem else math.atan2(v.y,v.x); return p*(1+gr+ridge*math.sin(nr*th)*min(1,abs(v.x)*6 if fem else 1))+V((0,.012,.012))
            return sphere('hs',None,(0,0,0),hair,H,fn=f,n=200,keep=keep,solid=-.02)
        def face(v,cx=.292,top=.30): p=hf(v); return p.y<.06 and (p.x/cx)**2+((p.z+.10)/(top+.10))**2<1
        if k in('bittu','papa'):
            shell(.055,lambda v: (not OG('turban') or v.z<.45) and hf(v).z>-.20+.10*(v.y<.1) and not face(v,.300,.27) and not(abs(v.x)>.86 and v.z<.05 and v.y<.25))
            N=150 if k=='bittu' else 110
            for i in range(N):
                a=rr.uniform(0,2*pi); ph=rr.uniform(.05,1.45); v=V((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph)))
                if face(v,.29,.25) or (OG('turban') and v.z>-.05) or (OG('cap') and v.z>.24): continue
                p=hf(v)*1.03; sw=V((.25*math.sin(a*2+1),-.55 if v.y<.2 else .35,.25 if k=='bittu' else -.25)); d=(v*.8+sw+V((rr.gauss(0,.25),rr.gauss(0,.2),rr.gauss(0,.15)))).normalized(); l=rr.uniform(.09,.17)
                tube('tf',[p,p+d*l*.55+v*.01,p+d*l+V((0,-.01,-.045))],.030,hair,H,rad=[1,.85,.05],res=2,ru=5)
            for i in range(0 if OG('turban') or OG('cap') else 13 if k=='bittu' else 9):
                x=(i/(12 if k=='bittu' else 8)-.5)*.50; y=-.325*math.sqrt(max(.05,1-(x/.36)**2-.35)); L=rr.uniform(.09,.17); tube('bg',[(x*.85,y+.05,.315),(x+.02,y-.055,.275),(x+.055+rr.uniform(-.02,.02),y-.050,.275-L)],.033,hair,H,rad=[1,.95,.05],res=3,ru=6)
            if k=='bittu' and OG('cap'): pass
            elif k=='bittu': tube('cow',[(.03,.05,.38),(.05,.03,.50),(.12,-.03,.55)],.026,hair,H,rad=[1,.8,.05]); tube('cow',[(-.02,.06,.38),(-.04,.05,.48),(-.10,.02,.53)],.022,hair,H,rad=[1,.8,.05])
            else:
                def bf(v): n=noise.noise(v*9)*.05+.02*math.sin(60*math.atan2(v.x,-v.y)); p=hf(v); return V((p.x*(1.02+n),p.y*(1.085+n),p.z*(1.05+n)))+V((0,-.004,-.020*max(0,-v.z)))
                sphere('beard',None,(0,0,0),hair,H,fn=bf,n=170,keep=lambda v:(lambda p:p.z<-.115-.20*max(0,.26-abs(p.x))*1.2 and p.y<-.02 and not((p.x/.088)**2+((p.z+.222)/.046)**2<1))(hf(v)),solid=-.02).hide_render=bool(OG('nobeard'))
                for sx in(-1,1): tube('mus',[(sx*.008,-.340,-.152),(sx*.060,-.335,-.160),(sx*.118,-.290,-.200)],.020,hair,H,rad=[.8,1.15,.15])
        else:
            shell(.055,lambda v: hf(v).z>-.26 and not face(v,.300,.285) and not(abs(v.x)>.90 and v.z<-.02 and v.y<.12)); 
            hl=[]
            for i in range(25):
                a=pi*i/24; x=.300*math.cos(a); z=-.10+.385*math.sin(a); t=max(.02,1-(x/.345)**2-(z/.41)**2); hl.append((x,-.325*math.sqrt(t)-.010+(.02 if abs(x)>.27 else 0),z))
            tube('hline',hl,.020,hair,H,rad=[.7]+[1]*23+[.7])
            P=[(0,-.325*math.sqrt(max(.0,1-(z/.402)**2))*1.075+.004,z*1.05+.012) for z in(.285,.33,.37,.395)]+[(0,.08,.435),(0,.2,.37)]
            tube('part',P,.0085 if k!='munni' else .006,mat('sind',(.55,.012,.012),.7) if k!='munni' else skin,H)
            if k=='munni':
                for sx in(-1,1):
                    pth=[V((sx*.300,.10,-.10)),V((sx*.375,.03,-.22)),V((sx*.375,-.10,-.40)),V((sx*.330,-.185,-.58)),V((sx*.315,-.195,-.74))]
                    for i in range(13):
                        u=i/12*3.999; j=int(u); t=u-j; p=pth[j].lerp(pth[j+1],t); w=.052*(1-.25*i/12); sphere('bd',(w*1.05,w*.85,w*.95),p+V((sx*.018*(-1)**i,0,0)),hair,H,n=20,rot=(0,.6*(-1)**i,0))
                    e=pth[-1]; tube('btail',[e,e+V((0,-.01,-.07)),e+V((sx*.02,-.01,-.14))],.034,hair,H,rad=[.8,1.1,.1])
                    for q in(e+V((0,-.02,-.005)),V((sx*.325,.05,-.13))):
                        sphere('kn',(.026,.024,.026),q+V((0,-.03,0)),red,H,n=14)
                        for t in(-1,1): sphere('bow',None,q+V((t*.058,-.03,.012)),red,H,fn=lambda v,t=t:V((v.x*.055,v.y*.018,v.z*.040*(.55+.45*v.x*t))),n=20)
            else:
                if not F:
                    sphere('bun',None,(0,.36,-.03),hair,H,fn=lambda v:v*.150*(1+.05*math.sin(14*math.atan2(v.z,v.x)+6*v.y)),n=50)
                    for sx in(-1,1):
                        for i in range(4): x=sx*(.255+.02*i); tube('ls',[(x*.9,-.20,.16),(x*1.10,-.255,-.02-.03*i),(x*1.16+.02*rr.uniform(-1,1),-.235,-.22-.04*i),(x*1.08,-.225,-.34-.05*i)],.0085,hair,H,rad=[1,1,.8,.1])
                else:
                    s.fl=[]
                    for i in range(120):   # long loose hair; hangs along +z (world-down when she is on the ceiling)
                        a=rr.uniform(.12*pi,.88*pi) if i%5 else rr.choice((rr.uniform(-.10*pi,.1*pi),rr.uniform(.9*pi,1.1*pi))); x=.30*math.cos(a); y=.27*math.sin(a); L=rr.uniform(.65,1.25); q=rr.uniform(-.04,.04)
                        tube('lh',[(x,y,.12),(x*1.08,y*1.05+.02,.36),(x*1.0+q,y*.9+.05,.36+L*.5),(x*.85+2*q,y*.7+.06,.36+L)],.016,hair,H,rad=[1,1,.8,.08],res=2,ru=6)
        fs_=[]; q_=520 if k in('bittu','papa') else 420
        for i in range(q_):      # fine strands over everything
            if k in('bittu','papa'):
                a=rr.uniform(0,2*pi); ph=math.acos(rr.uniform(.02,1)); v=V((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph)))
                if face(v,.29,.26) or (OG('turban') and v.z>-.1) or (OG('cap') and v.z>.24): continue
                p=hf(v)*1.065; d=(v*.75+V((.3*math.sin(a*2+1)+rr.gauss(0,.3),-.45 if v.y<.2 else .3,rr.gauss(.1,.3)))).normalized(); l=rr.uniform(.07,.16); fs_.append(([p,p+d*l*.5+v*.012,p+d*l+V((0,-.005,-.035))],[1,.9,.1]))
            else:
                x=rr.uniform(-1,1); y0=rr.uniform(-.75,.8); v=V((x*.05,y0,1)).normalized(); sd=1 if x>0 else -1; P_=[]
                for q in range(5): an=sd*(.05+q/4*1.45); w_=V((math.sin(an)*math.cos(math.asin(min(.95,abs(y0)*.8))),y0*.85*(1-.1*q/4),math.cos(an))).normalized(); 
                if y0<-.45: continue
                for q in range(5): an=sd*(.05+q/4*1.45); w_=V((math.sin(an),y0*(1+.12*q),math.cos(an))).normalized(); P_.append(hf(w_)*(1.074+rr.uniform(-.004,.012))+V((0,.012,.012)))
                fs_.append((P_,[.6,1,1,1,.3]))
        hairs('fine',fs_,.0036 if k in('bittu','papa') else .0026,hair,H)
        if OG('turban'):
            tm=weave(mat('turb',OG('turban'),.85,sheen=.4,var=((.36,.12,.02),6,.2),bump=('noise',50,.5,.008))); 
            for i,(R_,z,d_,ti) in enumerate(((.325,.20,.066,.10),(.325,.255,.070,-.12),(.300,.32,.072,.14),(.250,.385,.070,-.1),(.170,.435,.066,.08),(.07,.46,.06,0))): tube('tw',[(R_*math.cos(a),R_*.97*math.sin(a)+.02,z+ti*.5*math.cos(a+i)) for a in [2*pi*j/14 for j in range(14)]],d_,tm,H,cyc=True)
            tube('twt',[(.16,.28,.25),(.24,.34,.02),(.22,.33,-.30)],.045,tm,H,rad=[.8,1.1,1.3])
        if k=='papa' and OG('hair'):  # big old moustache
            for sx in(-1,1): tube('mus2',[(sx*.008,-.352,-.150),(sx*.075,-.350,-.170),(sx*.150,-.295,-.195),(sx*.205,-.255,-.150)],.026,hair,H,rad=[.8,1.2,.9,.1])
        if OG('cap'): 
            cm=weave(mat('capm',(.45,.03,.03),.8,bump=('noise',60,.4,.005))); s.cap=[sphere('cp',None,(0,.01,.02),cm,H,fn=lambda v:hf(v)*1.15,n=60,keep=lambda v:v.z>.40),sphere('cv',None,(0,-.300,.235),cm,H,fn=lambda v:V((v.x*.215,v.y*.17-.04,v.z*.018-.10*abs(v.x)**2)),n=40)]
        if s.n=='papa':
            sc_=mat('scar',(.30,.05,.035),.5); tube('scr',[(.16,-.292,-.02),(.185,-.272,-.075),(.20,-.255,-.115)],.006,sc_,H,rad=[.3,1,.2]); md=mat('mud',(.075,.045,.022),.95,bump=('noise',40,1,.01))
            for i in range(26): x=rr.uniform(-.2,.2); z=rr.uniform(.66,1.08); q=rr.uniform(.008,.026); sphere('md',(q,.005,q*rr.uniform(.6,1.8)),(x,-.180*math.sqrt(max(.1,1-(x/.24)**2))-.004,z),md,B,n=10)
        s.body.scale=(OG('fat',1),OG('fat',1),1); s.fat=OG('fat',1)
        # ---- limbs
        rA=.052 if kid else .055; s.arm=[Tube('arm',5,rA,skin,s.root,ru=12,res=6) for _ in(0,1)]; s.slv=[Tube('slv',4,rA*1.42,sl or skin,s.root,ru=10,res=6) for _ in(0,1)] if sl else None
        s.leg=[Tube('leg',5,.062,skin,s.root,ru=12,res=6) for _ in(0,1)]; s.sht=[Tube('sht',3,.098,low,s.root,ru=8,res=6) for _ in(0,1)] if k=='bittu' else None
        s.hand=[Hand('hR',-1,skin,1.0 if not F else 1.15),Hand('hL',1,skin,1.0 if not F else 1.15)]
        for h in s.hand: h.e.parent=s.root
        if F: 
            for h in s.hand: h.e.scale=(1.0,1.0,1.75)
        s.ban=[]
        if k in('maa','fake'): s.ban=[[tube('bg',[(.066*math.cos(a),.066*math.sin(a),0) for a in [2*pi*q/12 for q in range(12)]],.0085,(gold,red)[j%2],s.root,cyc=True) for j in range(4)] for _ in(0,1)]
        s.foot=[]
        for i,sx in enumerate((-1,1)):
            e=empty('foot',s.root); sphere('ft',None,(0,0,0),skin,e,fn=lambda v:V((v.x*.060*(1+.18*max(0,-v.y)),v.y*.118-.035,v.z*.045*(1-.25*max(0,-v.y))+.045)),n=30)
            for t in range(5): r=(.022,.017,.016,.015,.014)[t]; sphere('toe',(r,r*1.25,r*.9),(-sx*(.044-.022*t),-.155+.009*t*t*.6,.022),skin,e,n=14)
            if k in('munni','maa','fake'): tube('pay',[(.058*math.cos(a),.012+.062*math.sin(a),.110) for a in [2*pi*q/12 for q in range(12)]],.008,mat('sil',(.75,.75,.78),.25,metal=.95),e,cyc=True)
            if k=='papa' and i==0:
                ch=mat('chap',(.16,.07,.03),.7); loft('sole',[(-.022,.072,.150,0,-.04),(.004,.075,.153,0,-.04)],ch,e,n=36); tube('st',[(-.066,-.02,.01),(-.045,-.055,.085),(0,-.115,.062),(.045,-.055,.085),(.066,-.02,.01)],.011,ch,e)
            s.foot.append(e)
        s.extra(k)
        if OG('nolan'):
            for o in [s.lan]+list(s.lan.children): o.hide_render=True
            s.lamp.data.energy=0
        if s.n=='gopi': 
            for o in s.cat.children: o.hide_render=True
    def extra(s,k):
        if k=='munni':   # rag doll
            d=s.doll=empty('doll',s.root); cl=mat('dcl',(.62,.45,.30),.95,sheen=.4,bump=('noise',60,.6,.006)); fr=mat('dfr',(.06,.22,.30),.9,checker=((.60,.55,.45),30,'Object'),bump=('noise',80,.5,.004)); th=mat('dth',(.02,.015,.012),.8)
            sphere('dh',(.075,.062,.080),(0,0,-.02),cl,d,n=28); loft('db',dense([(-.30,.092,.070,0,0),(-.18,.062,.05,0,0),(-.09,.040,.036,0,0)],4),fr,d,n=30,fold=lambda t,z:.08*math.sin(6*t)*max(0,(-.1-z)/.2))
            for sx in(-1,1): tube('da',[(sx*.04,0,-.12),(sx*.10,-.01,-.17),(sx*.125,0,-.235)],.021,cl,d); tube('dl',[(sx*.035,0,-.28),(sx*.045,-.01,-.35),(sx*.05,0,-.42)],.024,cl,d); sphere('de',(.012,.008,.012),(sx*.028,-.058,-.005),th,d,n=10)
            tube('dm',[(-.022,-.058,-.045),(0,-.062,-.052),(.022,-.058,-.045)],.004,th,d)
            for i in range(9): a=pi*i/8; tube('dhr',[(.06*math.cos(a),.0,.035+.02*math.sin(a)),(.095*math.cos(a),0,.03+.05*math.sin(a)),(.105*math.cos(a),0,-.05)],.013,th,d,rad=[1,1,.4])
        if k=='bittu':   # wooden catapult
            c=s.cat=empty('cat',s.root); w=mat('cw',(.24,.12,.05),.6,var=((.13,.06,.025),16,.2)); rb=mat('rb',(.03,.02,.02),.7); tube('c1',[(0,0,-.12),(0,0,.03)],.017,w,c); 
            for sx in(-1,1): tube('c2',[(0,0,.02),(sx*.04,0,.065),(sx*.055,0,.13)],.013,w,c); tube('c3',[(sx*.055,-.012,.115),(sx*.05,-.05,.03),(0,-.055,-.07)],.0055,rb,c)
            sphere('c4',(.022,.008,.016),(0,-.058,-.072),rb,c,n=12)
        if k=='papa':    # lantern
            L=s.lan=empty('lan',s.root); ir=mat('iron',(.09,.075,.06),.5,metal=.6,var=((.16,.07,.03),14,.2)); s.glass=emis('lglass',(1,.45,.12),7)
            loft('lb',dense([(-.36,.062,.062,0,0),(-.30,.066,.066,0,0),(-.285,.04,.04,0,0)],3),ir,L,n=28); loft('lt',dense([(-.145,.046,.046,0,0),(-.125,.050,.050,0,0),(-.09,.022,.022,0,0),(-.07,.03,.03,0,0)],3),ir,L,n=28); g=loft('lg',dense([(-.285,.036,.036,0,0),(-.235,.058,.058,0,0),(-.145,.036,.036,0,0)],5),s.glass,L,n=28,cap=False); g.visible_shadow=False
            for sx in(-1,1): tube('lw',[(sx*.062,0,-.33),(sx*.085,0,-.23),(sx*.045,0,-.12)],.007,ir,L).o.visible_shadow=False
            tube('lh',[(-.075,0,-.17),(-.07,0,-.05),(0,0,.0),(.07,0,-.05),(.075,0,-.17)],.005,ir,L).o.visible_shadow=False
            d=bpy.data.lights.new('lamp','POINT'); d.color=(1,.50,.20); d.energy=14; d.shadow_soft_size=.05; s.lamp=link(bpy.data.objects.new('lamp',d),L); s.lamp.location=(0,0,-.22)
    def pose(s,pos=(0,0,0),yaw=0,rot=None,scale=1,lean=(0,0,0),hip=0,head=(0,0,0),gaze=(0,0),lid=.9,lidl=None,brow=(0,0),mouth=(.0,.45,.6),hr=(-.27,-.10,.62),hl=(.27,-.10,.62),feet=((-.10,0,0,0),(.10,0,0,0)),curl=(.35,.35),spread=(0,0),handR=None,handL=None,poleR=(-.4,.5,-.6),poleL=(.4,.5,-.6),pupil=1,shrug=0):
        s.root.location=pos; s.root.scale=(scale,)*3; s.root.rotation_euler=rot or (0,0,yaw)
        s.body.location=(0,0,hip); s.body.rotation_euler=lean; M=Matrix.Translation((0,0,hip))@Euler(lean).to_matrix().to_4x4()@Matrix.Diagonal((s.fat,s.fat,1,1)); s.head.rotation_euler=head
        for sx,g,up,lo,br,ex in s.eyes:
            g.rotation_euler=(-gaze[1]*.6,0,gaze[0]*.75)
            for c in g.children:
                if c.name.startswith('pup'): c.scale=(pupil,1,pupil)
            for c in up.parent.children:
                if c.name.startswith('gl'): c.hide_render=lid<.42
            up.rotation_euler=(math.radians(20-78*lid),0,0); ll=lid if lidl is None else lidl; lo.rotation_euler=(math.radians(-12+58*ll),0,0); br.o.location=(sx*ex,-.300,.178+brow[0]*.045); br.o.rotation_euler=(0,sx*brow[1]*.45,0)
        op,w,sm=mouth; ww=.030+.080*w; hh=.0045+.080*op; s.ton.hide_render=op<.14 or s.F
        zf=lambda x,v: v*hh+sm*.040*(x/ww)**2
        co=[(0,FY(0,MZ)-.004,0)]
        for i in range(5):
            for j in range(24): a=2*pi*j/24; k=(i+1)/5; x=ww*k*math.cos(a); z=zf(x,k*math.sin(a)); co.append((x,FY(x,MZ+z)-.004,z))
        s.mi.data.vertices.foreach_set('co',[q for c in co for q in c]); s.mi.data.update()
        s.lip.set([(lambda x,z:V((x,FY(x,MZ+z)-.008,z)))(ww*1.03*math.cos(a),zf(ww*1.03*math.cos(a),1.05*math.sin(a))) for a in [2*pi*i/12 for i in range(12)]],[.6,1,1.1,1.1,1.1,1,.6,1,1.2,1.3,1.2,1])
        s.ton.scale=(ww*.55,.6,hh*.40); s.ton.location=(0,FY(0,MZ-hh*.5)-.002,-hh*.55)
        if s.F:
            for o,u,r in s.teeth: x=u*ww*.90; q=math.sqrt(max(0,1-(u*.90)**2)); z=zf(x,r*.98*q); o.location=(x,FY(x,MZ+z)-.010,z)
        else:
            for t,x,_ in s.teeth: z=zf(x,.98*math.sqrt(max(0,1-(x/ww)**2)))-.018; t.location=(0,FY(x,MZ+z)-.006,z); t.scale=(1,1,1) if op>.10 else (.001,)*3
        a1,a2=s.lim['a']; l1,l2=s.lim['l']
        for i,sx in enumerate((-1,1)):
            sh=M@V((sx*s.sh[0],0,s.sh[1]+shrug)); el,wr=ik(sh,V((hr,hl)[i]),a1,a2,V((poleR,poleL)[i])); ins=M@V((sx*.09,0,s.sh[1]+.02+shrug*.6))
            s.arm[i].set([ins,sh,el,el.lerp(wr,.55),wr],[1.05,1.1,.92,.85,.78])
            if s.slv: q=.62 if s.k!='munni' else .38; s.slv[i].set([ins,sh,sh.lerp(el,q*.6),sh.lerp(el,q)],[.95,1.08,1.0,1.02] if s.k!='munni' else [.9,1.3,1.45,.95])
            h=s.hand[i].e; hm=(handR,handL)[i]; align(h,el,wr)
            if hm is not None: h.rotation_quaternion=Euler(hm).to_quaternion()
            s.hand[i].curl(curl[i],spread[i])
            d=(wr-el).normalized()
            for j,b in enumerate(s.ban[i] if s.ban else []): b.o.location=wr-d*(.045+j*.026); b.o.rotation_mode='QUATERNION'; b.o.rotation_quaternion=d.to_track_quat('Z','Y')
            fx,fy,fz,fr=feet[i]; an=V((fx,fy+.02,fz+.085)); hp=M@V((sx*.095,.0,s.hip)); kn,an2=ik(hp,an,l1,l2,V((sx*.15,-1,0))); s.leg[i].set([hp,hp.lerp(kn,.5),kn,kn.lerp(an2,.5),an2],[1.25,1.15,.98,.95,.72]); s.foot[i].location=an2-V((0,.02,.085)); s.foot[i].rotation_euler=(fr,0,sx*.20)
            if s.sht: s.sht[i].set([hp+V((0,0,.02)),hp.lerp(kn,.55),hp.lerp(kn,1.02)],[1.1,1.05,1.12])
            if s.k in('maa','fake'): s.leg[i].o.hide_render=True
        bpy.context.view_layer.update(); W=s.root.matrix_world.inverted()
        g=lambda i,p: W@(s.hand[i].e.matrix_world@V(p))
        if s.k=='munni': s.doll.location=g(1,(0,-.03,-.16)); s.doll.rotation_euler=(.1,.12,.2)
        if s.k=='bittu': s.cat.location=g(0,(0,-.045,-.125)); s.cat.rotation_euler=(.15,-.25,.2)
        if s.k=='papa': s.lan.location=g(0,(0,-.045,-.135)); s.lan.rotation_euler=(.0,.05,.4)
        bpy.context.view_layer.update()
