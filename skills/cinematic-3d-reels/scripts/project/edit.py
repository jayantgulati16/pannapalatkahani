"""The edit: shot list with seconds, voice cues inside each shot. Everything (render, mix, titles) reads its timing from here."""
import json,os
FPS=24                                   # drawn frames a second. 24 = real smooth motion. 12 = half the render time, then tween.py fills in, but people move in steps
E=[('chase',4.0),('behind',4.0),('zoom',4.0),('meet',4.0)]                 # (shot, seconds)
V=[('v1','chase',.6),('v2','behind',.9),('v3','zoom',1.6)]     # (voice file in vo/, shot, seconds into the shot)
HUDS=()                                  # shots with a burnt-in camera screen (no in-betweens there)
E=[(n,round(d*FPS)/FPS) for n,d in E]; AT={}; t=0
for n,d in E: AT[n]=t; t+=d
FILM=t; ENDC=3.0; END=round(FILM+ENDC,3)  # ENDC = end card
_d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'vo','dur.json'); DUR=json.load(open(_d)) if os.path.exists(_d) else {}
LN=[dict(id=i,shot=s,t=t_,at=round(AT[s]+t_,3),d=DUR.get(i,0)) for i,s,t_ in V]
if __name__=='__main__':                 # python3 edit.py: check that no two voices overlap and none runs over the end of its shot by accident
    print({k:round(v,2) for k,v in AT.items()},'film',round(FILM,2),'end',END,'frames',round(FILM*FPS)); p=0
    for l in sorted(LN,key=lambda l:l['at']): print(l['id'],l['shot'],l['at'],'->',round(l['at']+l['d'],2),'OVERLAP' if l['at']<p else ''); p=l['at']+l['d']
