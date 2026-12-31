"""Demo film: three shots that show the camera language. Copy the pattern: build(n) sets the stage once, f(u) moves everything at shot time u (seconds).
sh run.sh film.py <shot,shot> <W> <spp> [secs|all] [outdir]   test: 432 4 0.5,2   final: 864 4"""
from hq import *
from edit import E as ED,FPS,V as VL
VO=ROOT+'vo/'; OUTDIR=ROOT+'f'; exec(open(ROOT+'stage.py').read())
def nisha(pose=STAND):   # A NEW CHARACTER: body numbers, skin, hair, ready-made clothes. See references/engine.md for the lists
    h,H,C=base('nisha',gender=0,age=.5,muscle=.42,weight=.44,height=.45,race=(.72,.04,.24),tint=(.70,.52,.42),skin='skin_young_caucasian_female.jpg',eyes='darkbrown',brow=None,extra={'eyes/*-eye-scale-incr':.45,'mouth/mouth-lowerlip-volume-incr':.25})
    longhair(H,L=.40,part=.008); brows(H,n=1100,thick=.85); shade(h,H,[(h.sc,.9)]); h.wear('outfits','toigo_female_suit',bright=.8); h.wear('shoes','shoes02',bright=.6); h.done(); bend(h,pose); upd(); return h
def build(n):
    global s
    if n=='chase':      # LOW TRACKING -> CRANE: at his heels, then the camera lifts and he becomes small in front of the house
        s=V9_(amb=(.07,.12,.24),amb_e=1.0); rd=lambda y:(.4*math.sin(y*.13+.4),1.3)
        z=woods(road=rd,n=64,near=[(-2.6,5.4,.32),(2.9,7.0,.28)],clear=1.3,seed=4,y=(3,44),keep=lambda x,y:not(-6.5<x-.6<7.5 and y>13)); bungalow((.4,19,z(.4,19)-.05),R(-6),lit=(1,)); M=Man()
        area((-10,9,13),(0,18,4),(.45,.72,1),5200,5); area((8,8,10),(1,18,3),(.40,.70,1),1500,4); point((-1.6,16.6,2.0),(1,.55,.22),70,.3); near_=[area((-2.0,6.4,3.2),(.2,4.1,1.1),(.42,.70,1),260,.7),area((2.2,5.6,2.8),(.2,4.1,1.1),(1,.72,.45),40,.6)]; lights0(); cam(30)
        def f(u):
            y=3.2+1.75*u+.04*u*u; x=rd(y)[0]+.10*math.sin(u*1.1); p=u*2*math.pi*1.45; b=abs(math.sin(p))*.045; M.set(u,breath=0,head=(4,0,10*math.sin(u*2)),**gait(p,.92)); M.at((x,y,z(x,y)+b),180+4*math.sin(p)); SUB[0]=((x,y,z(x,y)+b),1)
            a=ss(1.2,3.9,u); aim(V((x-.55*(1-a)-.2,y-2.35-.55*a,lp(.55,3.3,a)+z(x,y-2)))+hh(u,.018*(1-a)+.004,2.4),lv((x+.05,y+1.0,1.25),(.35,19,2.4),a),-.04+.05*a,lens=lp(27,31,a)); [setattr(o,'location',V(o0)+V((x-.2,y-4.1,0))) for o,o0 in zip(near_,((-2.0,6.4,3.2),(2.2,5.6,2.8)))]
            fl=flash(u,2.6,2.85); return dict(RAIN,dens=.045,start=6,low=.12,seed=11,fog=(.055+.12*fl,.10+.15*fl,.17+.18*fl),glows=[(*P_((-1.45,18.6,2.0)),.16,(1,.58,.22),1.1)],grade=(1+1.0*fl,)*3)
    if n=='behind':     # RACK FOCUS with a secret: his face sharp, something in the blur walks closer
        s=V9_(amb=(.03,.04,.06),amb_e=.4); fl=acg('WoodFloor041',sc=.7,tint=(.50,.36,.26),wet=.25); wl=ph('brown_planks_04',1,sc=.55,tint=(.62,.44,.32),wet=.1,bump=1.2); box((0,-1.5,-.05),(8,8,.1),fl,None,0); [box((sx*2.7,-3.9,1.6),(3.6,.12,3.4),wl,None,0) for sx in(-1,1)]; box((0,-3.9,2.9),(1.9,.12,1.4),wl,None,0); box((0,-7,1.6),(6,.02,5),mat('skyb',(.10,.20,.32),.9,emit=.16),None,0)
        M=Man(k=1.10); k=saaya2({'neck01':(10,-14,0),'head':(-8,-16,0)},arms=False); place(k,(-.62,-2.9,-.05),180); area((.7,.7,1.15),(0,-.8,1.55),(1,.70,.44),13,.25); fk=area((-.9,.5,1.0),(0,-.8,1.5),(1,.56,.26),9,.3); area((-1.4,-2.0,2.2),(0,-.9,1.6),(.42,.62,1),30,.4); area((.5,-3.6,2.2),(-.6,-2.6,1.8),(.42,.62,1),70,.4); lights0(); cam(50,3.4)
        def f(u):
            dim(1+.14*jit(u,9,5),[fk]); tk=talk('v2',u); M.set(u,breath=1.4,head=(-1+2*tk,0,6*math.sin(u*.9)),neck=(3,0,0),face=dict(eye_left_opened_up=.8+.6*ss(2.8,3.4,u),eye_right_opened_up=.8+.6*ss(2.8,3.4,u)),mouth=.06+.5*tk,blink=blk(u,.6,2.7),gaze=(-15*ss(3.0,3.5,u),0)); M.at((.06,-.85,-.10),180)
            upd(); k.root.location+=lv((-.36,-3.5,1.80),(-.16,-2.0,1.70),ss(.6,3.9,u))-head_(k); h=head_(M.h); a=ss(0,4,u); aim(lv((-.10,.42,1.50),(-.17,.22,1.52),a)+hh(u,.003),lv((-.02,-.85,h.z+.02),(.02,-.9,h.z+.06),a),.03*a,focus=(h.x,h.y+.09,h.z),lens=44)
            return dict(IN,fog=(.03,.045,.07),dens=.05,start=2.0,glows=[(*P_(k.root.matrix_world@k.B['eye.'+sd].head),.040,(1,.03,.015),1.2*ss(.8,2.0,u)) for sd in 'LR'])
    if n=='zoom':       # DOLLY ZOOM: the camera comes closer while the lens goes wider; he stays, the wall runs away
        s=V9_(amb=(.05,.08,.14),amb_e=.55); room(); door2((.98,3.06,0),0); M=Man(k=1.10); area((-2.2,6.0,3.6),(-.2,1.6,1.0),(.45,.70,1),900,.9); area((-.9,1.9,2.3),(.6,2.8,1.4),(1,.66,.38),70,.4); area((.2,.6,2.1),(.6,2.9,1.5),(1,.70,.44),60,.5); lights0(); cam(40,2.8)
        def f(u):
            t=ss(.45,1.35,u); M.set(u,breath=2.2,head=(0,0,lp(6,50,t)),neck=(4,0,lp(2,34,t)),face=dict(eye_left_opened_up=lp(1.0,1.9,t),eye_right_opened_up=lp(1.0,1.9,t)),mouth=.10+.25*t,blink=blk(u,.7),gaze=(10*ss(1.8,2.4,u),0),**{'spine01':(2,0,10*t)}); M.at((.72,2.50,0),168); h=head_(M.h)
            a=ss(1.0,3.8,u); d=lp(1.75,.72,a); dr=(V((-.42,1.62,1.58))-h).normalized(); aim(h+dr*d+hh(u,.002),(h.x-.03,h.y,h.z),-.05-.05*a,focus=(h.x-.05,h.y-.05,h.z),lens=72*d/1.75); return dict(IN,fog=(.04,.06,.09),glows=[])
    if n=='meet':       # SLOW ORBIT: a quiet, warm picture; the camera drifts round her until the blue window is behind her face
        s=V9_(amb=(.05,.08,.14),amb_e=.55); room(); M=Man(k=1.06,make=nisha); area((-1.4,2.9,2.0),(-.2,1.6,1.5),(.42,.68,1),60,.6); lp_=area((.75,.55,1.55),(-.2,1.5,1.5),(1,.62,.34),26,.35); area((-.9,.2,1.9),(-.2,1.5,1.5),(.9,.75,.7),10,.8); lights0(); cam(50,2.4)
        def f(u):
            dim(1+.05*jit(u,9,4),[lp_]); a=ss(-.4,4.4,u); M.set(u,breath=1,head=(2,0,14-20*a),neck=(2,0,8-12*a),face=dict(eyebrows_LR_inner_up=.35,eyebrows_LR_up=.1,eye_left_opened_up=.25,eye_right_opened_up=.25,mouth_open=.05,mouth_retraction=0,mouth_depression=0,mouth_corner_puller=.35+.3*a),blink=blk(u,.9,2.9),gaze=(8-14*a,0)); M.at((-.2,1.6,0),10); upd(); h=head_(M.h); w=R(lp(28,-8,a)); aim(V((h.x+1.05*math.sin(w),h.y-1.05*math.cos(w),h.z+.02))+hh(u,.003),(h.x,h.y,h.z-.09),.01,focus=(h.x,h.y-.08,h.z+.03),lens=lp(46,52,a)); return dict(IN,fog=(.04,.05,.08),glows=[])
    return f
if __name__=='__main__': main(build)
