import rig2, rig, json, pathlib
from cast import DEFS, FONT, MUMMY_BENCH
svg = (rig2.rig_tt("tt") + rig2.rig_mummy("mu") + rig2.rig_mummy("mb", MUMMY_BENCH, bindi=False) + rig2.rig_nisha("ni")
       + rig.rig_person("ro", "rohan", head_extra=rig2.tears("ro")))
js = rig.RIG_JS.replace("%POSES%", json.dumps(rig.POSES)) + """
const $=id=>document.getElementById(id); const lerp=(a,b,u)=>a+(b-a)*u, clamp=u=>Math.max(0,Math.min(1,u)), ease=u=>u;
function show(id,v){ document.querySelectorAll(`[data-a="${id}"]`).forEach(e=>e.style.display = e.dataset.v===v?'':'none'); }
rig('tt',{t:0,x:260,y:900,s:0.55,face:1,pose:blendPose([[0,'take']],0),expr:{}});
rig('mu',{t:0,x:640,y:900,s:0.62,face:1,pose:blendPose([[0,'hug']],0),expr:{brow:'raised',mouth:'smile'}});
rig('mb',{t:0,x:980,y:900,s:0.62,face:-1,pose:blendPose([[0,'idle']],0),expr:{mouth:'rest',dead:true}});
rig('ni',{t:0,x:1300,y:900,s:0.62,face:1,pose:blendPose([[0,'worried']],0),expr:{brow:'worried',mouth:'O',eyes:'wide'}});
rig('ro',{t:0,x:1650,y:900,s:0.62,face:-1,pose:blendPose([[0,'cry']],0),expr:{brow:'worried',eyes:'half',mouth:'frown',tears:true}});
"""
pathlib.Path("shots2/RS.html").write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}</style></head><body style="margin:0;background:#2a3050"><svg width="1920" height="1080">{DEFS}{svg}</svg><script>{js}</script></body></html>'.replace("url(fonts/", "url(../fonts/"))
