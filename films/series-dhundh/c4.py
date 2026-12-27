from world import *; import time
q=float(sys.argv[1]); spp=int(sys.argv[2]); t=time.time(); s=setup(int(1080*q),int(1350*q),spp,amb=(.03,.035,.05),amb_e=.25)
hall(fp=-1.15,firee=150); [frame(None,(1.0+.75*i,3.16,1.75+.05*(i%2)),.42,.52,tilt=.02*(i-1)) for i in range(2)]
P={**STAND,'reach.L':((.27,-.40,1.02),(.8,.4,-.6),(.1,-.75,.65),(-1,0,0),(72,30)),'reach.R':((-.13,-.17,.98),(-.7,.5,-.5),(.8,-.5,-.1),(.2,1,.1),(35,10)),'head':(3,0,-7),'neck01':(4,3,-4),'spine02':(4,0,0)}
h=harikaka(P); h.face(mouth_corner_puller=.62,mouth_retraction=.35,eyebrows_LR_up=.15,eye_left_closure=.10,eye_right_closure=.10); h.root.location=(.05,.1,0); h.root.rotation_euler=(0,0,math.radians(6)); bpy.context.view_layer.update(); g=h.palmpt('L'); L=lantern(None,(g.x,g.y-.015,g.z-.01),(0,0,.4),e=13)
area((-1.9,-1.8,2.1),(0,0,1.4),(1,.62,.34),34,.6); area((1.9,1.6,2.6),(0,0,1.5),(.42,.62,1),70,.7); area((-1.2,1.9,1.4),(0,.1,1.4),(1,.42,.14),70,.7); 
hh=h.H.top; camera((-.12,-2.35,1.40),(.10,0,1.12),50,2.8,(0,-.1,hh-.15)); render('/home/claude/h3d/out/c4.png'); comp('/home/claude/h3d/out/c4.png','/home/claude/h3d/s.png',fog=(.07,.045,.028),dens=.03,start=2,rain=0,sat=1.05,vig=.6); dust('/home/claude/h3d/s.png'); print(time.time()-t)
