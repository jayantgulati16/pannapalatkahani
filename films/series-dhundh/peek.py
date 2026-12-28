from vehicles import *; import time
q=float(sys.argv[1]); spp=int(sys.argv[2]); t0=time.time(); R=math.radians
s=setup(int(1080*q),int(1350*q),spp,amb=(.02,.035,.05),amb_e=.10)
W_=ph('brown_planks_04',1,sc=.9,tint=(.50,.42,.36),wet=.25) ; J=paint('jamb',(.075,.040,.024),(.02,.015,.010),.5); K=mat('void',(.0015,.0015,.002),1)
D=.47; T=2.30
box((-D-1.5,.06,1.6),(3,.12,3.2),W_,None,0); box((D+1.5,.06,1.6),(3,.12,3.2),W_,None,0); box((0,.06,T+.6),(2*D,.12,1.2),W_,None,0)
for x in(-D-.045,D+.045): box((x,.03,T/2),(.11,.20,T+.02),J,None,.006)
box((0,.03,T+.05),(2*D+.24,.21,.12),J,None,.006); box((0,3.2,1.6),(6,.02,6.4),K,None,0)
TG=V((.21,.10,1.86)); h=saaya2({'head':(-4,-20,-8),'neck01':(10,-42,0),'neck02':(4,-6,0),'neck03':(-2,-2,0)},arms=False); [(setattr(h.a.data.bones[k],'inherit_scale','NONE'),setattr(h.B[k],'scale',s_)) for k,s_ in(('neck01',(.86,2.3,.86)),('neck02',(.78,2.2,.78)),('neck03',(.86,1.5,.86)),('head',(1,1,1)))]; h.root.rotation_euler=(0,R(-4),R(4)); bpy.context.view_layer.update(); c=h.root.matrix_world@h.B['head'].head; h.root.location=TG-c; bpy.context.view_layer.update()
Mi=h.root.matrix_world.inverted(); loc=lambda p:Mi@V(p); dr=lambda d:(Mi.to_3x3()@V(d)).normalized()
W0=V((D-.070,.075,1.50)); tg=W0.copy()
for _ in range(6):
    reach(h,'R',loc(tg),dr((-.5,.7,-.6)),dr((.05,-1,.10)),dr((1,.05,.05))); bpy.context.view_layer.update(); tg+=(W0-hand(h,'R',None))*.8
[h.curl(f'finger{f}-{j}.R',a) for f,k in((2,.9),(3,1),(4,1.05),(5,.9)) for j,a in((1,56*k),(2,30*k),(3,26*k))]; h.curl('finger1-2.R',10); bpy.context.view_layer.update()
print('wrist',hand(h,'R',None),'head',h.root.matrix_world@h.B['head'].head)
fc=h.root.matrix_world@((h.B['eye.L'].head+h.B['eye.R'].head)/2); print('eyes',fc)
area((-.62,-.95,1.28),fc,(1,.66,.38),15,.10); area((-.1,1.5,2.5),fc,(.42,.66,1),7,.5,spread=50); area((-1.5,-2.4,2.4),(.3,0,1.4),(.40,.62,1),6,.9); area((-.1,-.9,1.1),(D,0,1.55),(1,.66,.38),5.0,.10)
camera((-.14,-1.55,1.60),(.215,0,1.735),58,2.8,fc,R(0)); render(O+'peek.png'); comp(O+'peek.png',O+'peek_f.png',fog=(.01,.014,.02),dens=.01,start=2,rain=0,vig=.75,sat=.9,grain=.02); print(round(time.time()-t0))
