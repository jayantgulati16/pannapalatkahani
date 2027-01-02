from mk import *
import sys
import json,subprocess
P9='poppins-devanagari-900-normal'
DEFS="""<defs>
<linearGradient id=red x1=0 y1=0 x2=.35 y2=1><stop offset=0 stop-color='#ff4a3d'/><stop offset=.55 stop-color='#e0161f'/><stop offset=1 stop-color='#a30014'/></linearGradient>
<linearGradient id=wh x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color='#ffffff'/><stop offset=1 stop-color='#f0e6da'/></linearGradient>
<linearGradient id=redt x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color='#ff4134'/><stop offset=1 stop-color='#d3101c'/></linearGradient><radialGradient id=eye cx=.5 cy=.42 r=.6><stop offset=0 stop-color='#fff3b0'/><stop offset=.35 stop-color='#ffd02a'/><stop offset=.8 stop-color='#ff8a00'/><stop offset=1 stop-color='#e85a00'/></radialGradient>
<filter id=gl x=-150% y=-150% width=400% height=400%><feGaussianBlur stdDeviation=26 /></filter><filter id=gs x=-100% y=-100% width=300% height=300%><feGaussianBlur stdDeviation=18 /></filter></defs>"""
def eye(x,y,r,look=(.0,.0),glow=1,ring=1.27):   # amber eye, slit pupil, black socket
    lx,ly=look; gid=f'e{int(x*7+y*13)%99991}{int(r*9)}'; o=f"<circle cx={x} cy={y} r={r*1.5} fill='#ff7a00' opacity={.55*glow} filter='url(#gl)'/>" if glow else ''
    return o+f"<circle cx={x} cy={y} r={r*ring} fill='#0a0304'/><circle cx={x} cy={y} r={r} fill='url(#eye)'/><ellipse cx={x+lx*r} cy={y+ly*r} rx={r*.23} ry={r*.66} fill='#140503'/><circle cx={x+lx*r+r*.32} cy={y+ly*r-r*.40} r={r*.15} fill='#fffbe6'/>"
def word(mode='line',eyes=True,c1='url(#wh)',c2='url(#redt)'):   # font units
    a=text('पन्ना',P9); b=text('पलट',P9); ex=[(972,-266),(1494,-266)]; R=128; w=a.bounds[2]-a.bounds[0]
    if mode=='line': b=AF.translate(b,2403+150,0)
    else: k=w/(b.bounds[2]-b.bounds[0]); b=AF.scale(b,k,k,origin=(b.bounds[0],b.bounds[3])); b=AF.translate(b,a.bounds[0]-b.bounds[0],0); b=AF.translate(b,0,150-b.bounds[1])
    s=f"<path d='{d(a)}' fill='{c1}' fill-rule=evenodd /><path d='{d(b)}' fill='{c2}' fill-rule=evenodd />"+(''.join(eye(x,y,R*.80,(.16,.08),.0,1.25) for x,y in ex) if eyes else ''); return s,unary_union([a,b]).bounds
def page(w=600,h=740,r=74,f=330):   # the page with its corner turned; 0,0 = centre
    x0,y0,x1,y1=-w/2,-h/2,w/2,h/2; A=(x1,y1-f); B=(x1-f*.94,y1)
    body=f"M{x0+r} {y0}H{x1-r}Q{x1} {y0} {x1} {y0+r}V{A[1]}C{A[0]-40} {A[1]+70} {B[0]+120} {B[1]-95} {B[0]} {B[1]}H{x0+r}Q{x0} {y1} {x0} {y1-r}V{y0+r}Q{x0} {y0} {x0+r} {y0}Z"
    tip=(x1-f*.86,y1-f*.90); curl=f"M{A[0]} {A[1]}C{A[0]-40} {A[1]+70} {B[0]+120} {B[1]-95} {B[0]} {B[1]}C{B[0]+34} {B[1]-90} {B[0]+18} {B[1]-190} {tip[0]} {tip[1]}C{tip[0]+120} {tip[1]+34} {A[0]-110} {A[1]+22} {A[0]} {A[1]}Z"
    return body,curl,A,B,tip
def icon(kind='page'):   # 'page': the red page as an app icon; 'dp': the page fills a round profile picture
    if kind=='page': w,h,r,f,k,lx,ly,E,er=700,800,96,350,.545,-62,-98,((196,338),(290,262)),45
    else: w,h,r,f,k,lx,ly,E,er=1080,1080,1,560,.66,-96,-138,((250,388),(386,262)),56
    b,c,A,B,t=page(w,h,r,f); g=text('प',P9); gg=AF.scale(g,k,k,origin=(0,0)); gb=gg.bounds; gg=AF.translate(gg,lx-(gb[0]+gb[2])/2,ly-(gb[1]+gb[3])/2); u=kind
    gid=f"<linearGradient id=cu{u} gradientUnits=userSpaceOnUse x1={t[0]} y1={t[1]} x2={(A[0]+B[0])/2+14} y2={(A[1]+B[1])/2+14}><stop offset=0 stop-color='#fff1cf'/><stop offset=.42 stop-color='#ffd98c'/><stop offset=.75 stop-color='#d99a4a'/><stop offset=1 stop-color='#6a2f12'/></linearGradient><radialGradient id=hole cx=.7 cy=.7 r=.5><stop offset=0 stop-color='#2a0a04'/><stop offset=1 stop-color='#050203'/></radialGradient>"
    W,H=w/2,h/2; full=f"M{-W+r} {-H}H{W-r}Q{W} {-H} {W} {-H+r}V{H-r}Q{W} {H} {W-r} {H}H{-W+r}Q{-W} {H} {-W} {H-r}V{-H+r}Q{-W} {-H} {-W+r} {-H}Z"
    return f"<defs>{gid}<clipPath id=cp{u}><path d='{b}'/></clipPath><clipPath id=cf{u}><path d='{full}'/></clipPath></defs><g clip-path='url(#cf{u})'><path d='{full}' fill='url(#hole)'/>{''.join(eye(x,y,er,(.0,-.10),.9,1.0) for x,y in E)}</g><path d='{b}' fill='url(#red)'/><path d='{d(gg)}' fill='url(#wh)' fill-rule=evenodd clip-path='url(#cp{u})'/><g clip-path='url(#cp{u})'><path d='{c}' transform='translate(-16 -12)' fill='#2a0006' opacity=.6 filter='url(#gs)'/></g><path d='{c}' fill='url(#cu{u})'/>"
def render(items): json.dump([DEFS,items],open('/home/claude/logo5/_i.json','w')); subprocess.run(['python3','/home/claude/logo5/shot.py'],check=True)
def put(s,b,x,y,w): k=w/(b[2]-b[0]); return f"<g transform='translate({x-b[0]*k} {y-b[1]*k}) scale({k})'>{s}</g>",(b[3]-b[1])*k
K=lambda x,y,sz,ls,c='#ffb52e',a='middle':f"<text x={x+ls/2} y={y} font-family=MT font-size={sz} letter-spacing={ls} text-anchor={a} fill='{c}'>KAHANI</text>"
BG="<defs><radialGradient id=bg cx=.5 cy=.45 r=.75><stop offset=0 stop-color='#2a070b'/><stop offset=.55 stop-color='#120407'/><stop offset=1 stop-color='#070204'/></radialGradient></defs>"
R=lambda w,h:BG+f"<rect width={w} height={h} fill='url(#bg)'/>"
G=lambda x,y,k,t:f"<g transform='translate({x} {y}) scale({k})'>{icon(t)}</g>"
O='/home/claude/outputs/Panna_Palat_Hindi_'
if __name__=='__main__':
    s,b=word('line'); q,bq=word('stack'); it=[]
    it.append((O+'DP.png',1080,1080,'#a30014',G(540,540,1,'dp')))
    a,h=put(s,b,640,370,1140); it.append((O+'Logo.png',1920,1080,'#070204',R(1920,1080)+G(385,540,.62,'page')+put(s,b,660,432,1120)[0]+K(1220,720,58,36)))
    it.append((O+'Vertical.png',1080,1920,'#070204',R(1080,1920)+G(540,620,.72,'page')+put(q,bq,190,1040,700)[0]+K(540,1640,64,42)))
    k=1120/(b[2]-b[0]); it.append((O+'Transparent.png',1760,620,None,G(260,310,.66,'page')+put(s,b,560,200,1120)[0]+K(1120,490,58,36)))
    it.append((O+'YouTube_Banner.png',2560,1440,'#070204',R(2560,1440)+G(760,720,.44,'page')+put(s,b,960,632,860)[0]+K(1390,862,46,30)))
    ci=lambda x,y,k,n:f"<clipPath id=q{n}><circle r=540 /></clipPath><g transform='translate({x} {y}) scale({k})'><g clip-path='url(#q{n})'>{icon('dp')}</g></g>"
    it.append(('/tmp/l3.png',1600,1000,'#070204',R(1600,1000)+ci(330,330,.45,1)+put(q,bq,760,110,640)[0]+K(1080,640,50,34)+ci(150,820,.15,2)+ci(350,820,.10,3)+ci(500,820,.06,4)+put(s,b,760,770,640)[0]))
    render(it)
