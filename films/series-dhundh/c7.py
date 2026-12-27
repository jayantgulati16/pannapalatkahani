from vehicles import *; import time
w=sys.argv[1]; q=float(sys.argv[2]); spp=int(sys.argv[3]); t=time.time(); s=setup(int(1080*q),int(620*q),spp,amb=(.045,.085,.12),amb_e=.7)
road=lambda y:(0,2.6); g=terrain(ph('forrest_ground_03',1,sc=.55,wet=.7,tint=(.80,.72,.62)),road=road,bank=.35); z=zat(g); forest(z,road,n=44,clear=1.4,y=(5,40),spread=.9,ferns=90)
yaw=math.radians(32); d=dict(car=(4.9,.95,38),truck=(8.8,1.75,38),bus=(10.2,1.7,38))[w]; dict(car=car,truck=truck,bus=bus)[w]((0,2 if w!='car' else .6,-.02),yaw)
area((-5,-4,5),(0,0,1),(.62,.80,1),(520 if w=='car' else 1100),3); area((5,5,6),(0,2,1),(.40,.70,1),1400,3); area((3.5,-4,2.5),(0,0,1),(1,.72,.45),160,1.5)
camera((-.35*d[0],-d[0],d[1]*.80),(0,.9,d[1]*.86),d[2]); 
fw=lambda x,y,z:V((math.cos(yaw)*x-math.sin(yaw)*y,(2 if w!='car' else .6)+math.sin(yaw)*x+math.cos(yaw)*y,z))
hx,hy,hz=dict(car=(.49,-2.05,.80),truck=(.88,-3.15,1.2),bus=(.90,-4.5,.86))[w]; G=[]; bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wc
for sx in(-1,1): a=fw(sx*hx,hy,hz); spot(a,fw(sx*hx*1.2,hy-8,.1),(1,.84,.58),900,52,.10,.6); u=wc(s,s.camera,a); G.append((u.x,1-u.y,.10,(1,.80,.50),1.3))
render(f'/home/claude/h3d/out/c7{w}.png'); comp(f'/home/claude/h3d/out/c7{w}.png',f'/home/claude/h3d/out/{w}_f.png',fog=(.060,.105,.13),dens=.045,start=4,low=.05,rain=.7,glows=G); print(time.time()-t)
