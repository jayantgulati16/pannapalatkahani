from world import *; import time
q=float(sys.argv[1]); spp=int(sys.argv[2]); t=time.time(); s=setup(int(1080*q),int(1350*q),spp,amb=(.045,.085,.12),amb_e=.7)
road=lambda y:(.55*math.sin(y*.13+.4)-.05*y,1.15); g=terrain(ph('forrest_ground_03',1,sc=.55,wet=.7,tint=(.80,.72,.62)),road=road,bank=.25); z=zat(g)
bungalow((.6,17,z(.6,17)-.05),math.radians(-9),lit=(2,)); keep=lambda x,y: not(-6.5<x-.6<7.5 and y>11.5)
forest(z,road,n=46,near=[(-2.7,3.4,.30),(3.1,5.0,.26)],clear=1.6,keep=keep,y=(3,44),spread=.75); stone44((1.75,2.5),z(1.75,2.5)+.02,yaw=math.radians(-20))
area((-14,8,14),(0,16,4),(.45,.72,1),5200,5); area((9,6,11),(1,16,3),(.40,.70,1),1500,4); point((2.3,15.3,2.1),(1,.55,.22),60,.3); area((-.5,-2,2.2),(1.6,2.5,.4),(1,.86,.66),40,.5); L=lantern(None,(.75,14.6,2.55),e=40)
camera((-.55,-2.2,1.35),(.55,14,3.35),30); render('/home/claude/h3d/out/c8.png'); comp('/home/claude/h3d/out/c8.png','/home/claude/h3d/out/bungalow_f.png',fog=(.060,.105,.13),dens=.050,start=5,low=.05,glows=[(.62,.52,.16,(1,.58,.22),.45)],rain=.8); print(time.time()-t)
