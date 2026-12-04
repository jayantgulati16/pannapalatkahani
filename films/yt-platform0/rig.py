"""PLATFORM 0 — 3/4-view CUT-OUT RIG (Jayant 4 Dec: "character move he nhi kr rahe ... jese stickers").
Every limb is its own group rotating about its joint (shoulder, elbow, wrist, hip, knee, ankle, neck, spine);
face parts are switchable (eyes open/half/closed/wide + iris look, brows, mouth visemes for lip-sync).
Characters face screen-right; JS flips them with scale(-1,1) to face left.
rig_person(name, kind) -> svg ; RIG_JS -> the runtime (poses, walk cycle, lip-sync, blinks)."""
import json
from cast import shaded, flat, line, tube, hand, sneaker, glow, OL, HEAD, uid, ROHAN, VICKY, cap_tt

def _eye(n, side, cx, sx, P, iris_c):
    """one eye with variants open / half / closed / wide; iris in its own class for look-at"""
    al = "M20,0 C14,-21 -12,-23 -20,-3 C-12,12 12,11 20,0Z"
    i = uid()
    def open_(k, lid=0.0, sc=1.0, irr=10):
        g = f'<g data-a="{n}_eye{side}" data-v="{k}"{"" if k == "open" else " style=\"display:none\""} transform="scale({sc})">'
        g += f'<clipPath id="{i}{k}"><path d="{al}"/></clipPath><path d="{al}" fill="#fbfbf7"/>'
        g += f'<g clip-path="url(#{i}{k})"><g class="{n}_iris"><circle cx="0" cy="-2" r="{irr}" fill="{iris_c}"/><circle cx="0" cy="-2" r="{irr*0.5}" fill="#0d0b10"/>'
        g += f'<circle class="{n}_hl" cx="3" cy="-6" r="3.4" fill="#fff"/></g>'
        if lid: g += f'<rect x="-24" y="-26" width="48" height="{26*lid}" fill="{P["skin"]}"/>' + line(f"M-22,{-26+26*lid} L22,{-26+26*lid}", 4.5)
        g += '</g>'
        g += line("M23,1 C14,-24 -12,-26 -23,-4", 6) + line("M21,-1 L28,-7", 4)
        g += line("M12,9 C4,11 -6,10 -12,6", 2, OL, 0.4)
        return g + "</g>"
    g = f'<g transform="translate({cx},-2) scale({sx},1)">'
    g += open_("open") + open_("half", 0.45) + open_("wide", 0, 1.22, 7)
    g += f'<g data-a="{n}_eye{side}" data-v="closed" style="display:none">' + line("M22,2 C12,10 -12,10 -22,2", 5) + '</g>'
    return g + "</g>"

def _brows(n, col):
    out = ""
    for k, (a, b, c, d) in {"neutral": (-34, -38, -36, -38), "worried": (-46, -34, -44, -34), "angry": (-28, -40, -28, -40),
                            "raised": (-48, -50, -48, -50)}.items():
        # far brow (x -30..2), near brow (x 26..64); a,b = far inner/outer y, c,d = near inner/outer y
        g = f'<g data-a="{n}_brow" data-v="{k}"{"" if k == "neutral" else " style=\"display:none\""}>'
        g += line(f"M-34,{b} C-24,{b-6} -8,{a-6} 2,{a}", 8, col)
        g += line(f"M24,{c} C36,{c-6} 52,{d-6} 66,{d}", 9, col)
        out += g + "</g>"
    return out

MOUTHS = {
    "rest": lambda: line("M6,63 C14,67 26,67 36,62", 4.5),
    "smile": lambda: line("M2,58 C12,70 28,70 38,58", 4.5),
    "frown": lambda: line("M4,68 C14,60 28,60 38,68", 4.5),
    "M": lambda: flat("M8,62 C16,66 28,66 34,62 C28,68 16,68 8,62Z", "#5c1d26", 3.5),
    "A": lambda: flat("M4,56 C6,44 34,44 38,56 C36,76 8,78 4,56Z", "#5c1d26", 4.5) + '<rect x="8" y="47" width="26" height="6" fill="#fff"/>' + '<ellipse cx="21" cy="70" rx="10" ry="5" fill="#e07a8a"/>',
    "E": lambda: flat("M0,58 C10,52 32,52 42,58 C34,68 8,68 0,58Z", "#5c1d26", 4.5) + '<rect x="6" y="55" width="30" height="4" fill="#fff"/>',
    "O": lambda: flat("M12,60 C12,48 32,48 32,60 C32,74 12,74 12,60Z", "#5c1d26", 4.5),
    "grin": lambda: flat("M-6,52 C8,84 36,84 46,52 Z", "#5c1d26", 4.5) + '<rect x="-2" y="52" width="44" height="8" fill="#fff"/>' + '<ellipse cx="22" cy="74" rx="12" ry="7" fill="#e07a8a"/>',
    "wide": lambda: flat("M-30,48 C-6,90 46,90 66,48 C40,58 -6,58 -30,48Z", "#f4f1e6", 4.5) + "".join(line(f"M{x},50 L{x},{78 - abs(x-18)*0.4}", 2.2) for x in range(-20, 62, 10)),
    "scream": lambda: flat("M2,50 C2,36 40,36 40,50 C40,90 2,92 2,50Z", "#3c0d16", 4.5) + '<rect x="6" y="40" width="30" height="6" fill="#fff"/>',
}

def head34(n, P, hair):
    """3/4 head facing right, pivot at the neck base (0,0) ; head centre at (8,-100)"""
    g = f'<g id="{n}_head" data-p="0,0">'
    g += shaded("M-24,-40 L-24,8 L28,8 L28,-40 Z", P["skin"], P["skinS"], dx=-10, dy=0, sw=4.5)
    g += f'<g transform="translate(8,-100)">'
    g += hair[0]
    g += shaded("M-78,-12 C-98,-20 -102,20 -80,34 Z", P["skin"], P["skinS"], dx=4, dy=-3, sw=4.5)  # back ear
    g += shaded("M-76,-40 C-80,-122 80,-122 82,-40 L84,20 C82,72 46,104 14,108 C-24,104 -70,72 -74,20 Z", P["skin"], P["skinS"], dx=-16, dy=-10, sw=5)
    g += f'<g id="{n}_face">'
    g += _eye(n, "F", -12, 0.78, P, P.get("iris", "#4a2e1f")) + _eye(n, "N", 44, 1.05, P, P.get("iris", "#4a2e1f"))
    g += _brows(n, P.get("brow", OL))
    g += '<path d="M28,8 C40,22 46,30 34,36 C30,38 24,36 22,33" fill="none" stroke="#15121c" stroke-width="4" stroke-linecap="round"/>'
    g += f'<path d="M30,12 C40,22 42,30 34,34 Z" fill="{P["skinS"]}" opacity="0.8"/>'
    for k, fn in MOUTHS.items():
        g += f'<g data-a="{n}_mouth" data-v="{k}"{"" if k == "rest" else " style=\"display:none\""}>{fn()}</g>'
    if P.get("stubble"):
        for (x, y) in [(-46, 56), (-38, 70), (-26, 82), (-12, 90), (4, 96), (20, 94), (34, 88), (48, 78), (58, 64)]:
            g += f'<circle cx="{x}" cy="{y}" r="1.8" fill="{P["skinS"]}"/>'
    g += f'<g id="{n}_sweat" style="display:none">' + flat("M76,-50 C68,-34 70,-22 78,-22 C86,-22 88,-34 76,-50Z", "#6ec6ff", 3.5) + '</g>'
    g += '</g>'
    g += hair[1]
    g += '</g></g>'
    return g

def hair_rohan34(P):
    h = P["hair"]
    d = ("M-86,-24 C-102,-112 -40,-156 12,-146 C76,-140 104,-96 90,-26 L82,-54 L70,-80 L58,-52 L42,-84 L26,-56 L8,-88 "
         "L-10,-58 L-28,-84 L-44,-54 L-60,-78 L-72,-30 L-78,-56 Z")
    g = shaded(d, h, "#0b0a10", dx=-6, dy=-10, sw=5)
    g += line("M-36,-118 C-10,-134 28,-134 56,-116", 5, P["hairS"])
    g += flat("M-80,-40 L-70,-36 L-72,4 L-80,-4 Z", h, 3.5)
    for x, l in ((-20, 14), (46, 16)):
        g += line(f"M{x},-58 C{x+3},{-58+l*0.5} {x-2},{-58+l*0.8} {x+1},{-58+l}", 3.2, h)
    return "", g

def hair_vicky34(P):
    cap, capS = P["cap"], P["capS"]
    g = flat("M-74,-70 L-94,-48 L-82,-46 L-92,-24 L-78,-30 L-80,-6 L-72,-20 Z", P["hair"], 4)
    g += flat("M74,-66 L88,-46 L80,-44 L86,-26 L76,-32 Z", P["hair"], 4)
    g += shaded("M-82,-56 C-90,-136 90,-136 86,-56 C40,-70 -40,-70 -82,-56 Z", cap, capS, dx=-8, dy=-10, sw=5)
    g += flat("M-82,-60 C-108,-64 -126,-56 -124,-44 C-106,-48 -92,-46 -84,-44 Z", capS, 4)  # brim pointing back (cap is backwards)
    g += f'<circle cx="20" cy="-100" r="11" fill="{P["accent"]}" stroke="{OL}" stroke-width="3"/>'
    return "", g

def _limb(n, part, pts, w, col, shade, child=""):
    (x0, y0), (x1, y1) = pts
    return (f'<g id="{n}_{part}" data-p="{x0},{y0}">' + tube([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2), (x1, y1)], w, col, shade)
            + child + "</g>")

def arm(n, side, sx, sy, P, col, shade, prop=""):
    L1, L2 = 118, 108
    hand_g = f'<g id="{n}_hand{side}" data-p="{sx},{sy+L1+L2}">' + prop + \
             f'<g data-a="{n}_hand{side}" data-v="open">{hand(sx, sy+L1+L2+22, P["skin"], P["skinS"], 1 if side == "N" else -1)}</g>' + \
             f'<g data-a="{n}_hand{side}" data-v="fist" style="display:none">' + shaded(f"M{sx-18},{sy+L1+L2+4} C{sx-22},{sy+L1+L2+34} {sx+22},{sy+L1+L2+34} {sx+18},{sy+L1+L2+4} Z", P["skin"], P["skinS"], sw=4.5) + '</g></g>'
    cuff = flat(f"M{sx-27},{sy+L1+L2-14} L{sx+27},{sy+L1+L2-14} L{sx+26},{sy+L1+L2+4} L{sx-26},{sy+L1+L2+4} Z", shade, 4)
    fore = _limb(n, f"fore{side}", [(sx, sy + L1), (sx, sy + L1 + L2)], 46, col, shade, cuff + hand_g)
    return _limb(n, f"arm{side}", [(sx, sy), (sx, sy + L1)], 50, col, shade, fore)

def leg(n, side, hx, hy, P, col, shade, shoe):
    L1, L2 = 155, 140
    foot = f'<g id="{n}_foot{side}" data-p="{hx},{hy+L1+L2}"><g transform="translate({hx},{hy+L1+L2+40})">{shoe}</g></g>'
    shin = _limb(n, f"shin{side}", [(hx, hy + L1), (hx, hy + L1 + L2)], 60, col, shade, foot)
    return _limb(n, f"thigh{side}", [(hx, hy), (hx, hy + L1)], 64, col, shade, shin)

def rig_person(n, kind, pal=None, light=True, head_extra=""):
    if kind in ("rohan", "tiwari"):
        P = pal or ROHAN; top, topS = P["jacket"], P["jacketS"]; pants, pantsS = P["jeans"], P["jeansS"]
        shoe = sneaker(0, 1, P["shoe"], P["shoeStripe"]).replace('transform="translate(0,0) scale(1,1)"', '')
        hair = hair_rohan34(P)
    else:
        P = pal or VICKY; top, topS = P["hoodie"], P["hoodieS"]; pants, pantsS = P["pants"], P["pantsS"]
        shoe = sneaker(0, 1.08, "#f2f2ee", P["accent"], sole=P["accent"])
        hair = hair_vicky34(P)
    g = f'<g id="{n}" data-x="0"><g id="{n}_flip"><ellipse cx="0" cy="4" rx="140" ry="15" fill="#000" opacity="0.38"/>'
    g += f'<g id="{n}_bob">'
    # far leg (behind), far arm (behind torso)
    g += leg(n, "F", -26, -330, P, pantsS, "#1a2440" if kind != "vicky" else "#6c5f40", shoe)
    g += f'<g id="{n}_torso" data-p="0,-330">'
    prop_far = ""
    if kind in ("rohan", "tiwari"):
        g += shaded("M-128,-548 C-150,-500 -150,-420 -130,-370 L-60,-370 L-60,-548 Z", P["bag"], P["bagS"], sw=5)  # backpack seen from 3/4
    g += arm(n, "F", -84, -526, P, topS, P.get("jacketS", "#0f3a44") if kind != "vicky" else "#4a2a8a")
    g += "</g>"
    g += leg(n, "N", 22, -330, P, pants, pantsS, shoe)
    g += f'<g id="{n}_torso2" data-p="0,-330">'
    g += shaded("M-96,-345 L92,-345 L88,-262 C40,-250 -40,-250 -90,-262 Z", pants, pantsS)
    body = "M-60,-566 C-96,-560 -112,-540 -114,-510 L-120,-322 C-60,-306 70,-304 120,-322 L114,-512 C108,-546 86,-562 52,-568 Z"
    g += shaded(body, top, topS, dx=-22, dy=-6, sw=5.5)
    if kind in ("rohan", "tiwari"):
        g += flat("M-4,-566 L28,-506 L58,-566 Z", P["tee"], 4)
        g += line("M28,-506 L28,-322", 4, P["jacketL"])
        g += flat("M-50,-566 C-40,-596 64,-596 70,-566 C50,-552 -30,-552 -50,-566 Z", topS, 4.5)
        g += flat("M46,-562 L70,-558 L66,-410 L48,-410 Z", P["bag"], 4)  # near strap
        g += line("M60,-400 L94,-374", 4, topS)
    else:
        g += flat("M-60,-570 C-50,-606 66,-606 76,-570 C50,-552 -40,-552 -60,-570 Z", topS, 4.5)
        g += flat("M-50,-420 L88,-420 L96,-340 L-58,-340 Z", topS, 4)
        g += flat("M-120,-330 C-60,-312 70,-310 120,-330 L120,-312 C70,-294 -60,-294 -120,-312 Z", topS, 4)
        for x in (14, 44):
            g += line(f"M{x},-552 L{x+4},-470", 4, "#f2f2ee")
    hd = head34(n, P, hair)
    if head_extra:  # e.g. Tiwari's cap, moustache, glasses (head-local, centre at (8,-100))
        hd = hd[:hd.rfind("</g></g>")] + f'<g transform="translate(8,-100)">{head_extra}</g>' + "</g></g>"
    g += f'<g id="{n}_neck" data-p="8,-566"><g transform="translate(8,-566)">{hd}</g></g>'
    prop = ""
    if kind == "vicky":
        lc = "#fffbe6" if light else "#4a4a55"
        prop = (f'<g id="{n}_stick"><line x1="96" y1="-290" x2="96" y2="40" stroke="#15121c" stroke-width="13"/><line x1="96" y1="-290" x2="96" y2="40" stroke="#4a4a55" stroke-width="6"/>'
                + (f'<circle cx="96" cy="86" r="74" fill="url(#ringglow)"/>' if light else '') + f'<circle cx="96" cy="86" r="42" fill="none" stroke="#15121c" stroke-width="20"/>'
                + f'<circle cx="96" cy="86" r="42" fill="none" stroke="{lc}" stroke-width="12"/>'
                + f'<rect x="80" y="58" width="32" height="54" rx="6" fill="#20202a" stroke="#15121c" stroke-width="4"/><rect x="85" y="63" width="22" height="42" rx="4" fill="{"#7ed957" if light else "#1a1a22"}"/></g>')
    g += arm(n, "N", 92, -526, P, top, topS, prop)
    g += "</g></g></g></g>"
    return g

POSES = {
    # angles in degrees; arm: + swings the hand to screen-left (behind for a right-facing character), - forward/up
    "idle":    dict(armN=-4, foreN=-8, handN=0, armF=6, foreF=-6, handF=0, lean=0, neck=0, thighN=0, shinN=0, thighF=0, shinF=0),
    "worried": dict(armN=10, foreN=118, handN=20, armF=-14, foreF=-100, handF=-10, lean=-2, neck=-4),
    "vlog":    dict(armN=-160, foreN=-6, handN=0, armF=8, foreF=-14, lean=-2, neck=-3),
    "laugh":   dict(armN=-168, foreN=-10, armF=-26, foreF=-86, handF=-20, lean=-7, neck=-10),
    "gesture": dict(armN=-160, foreN=-6, armF=-38, foreF=-58, handF=-30, lean=2, neck=4),
    "listen":  dict(armN=-146, foreN=6, armF=10, foreF=-10, lean=-4, neck=8),
    "reach":   dict(armN=-84, foreN=-8, handN=-10, armF=-20, foreF=-40, lean=9, neck=6, thighN=-14, shinN=10, thighF=8, shinF=6),
    "recoil":  dict(armN=-24, foreN=136, handN=30, armF=-30, foreF=-128, lean=-8, neck=-8),
    "mouth":   dict(armN=4, foreN=166, handN=30, armF=-14, foreF=-90, lean=-3, neck=-4),
    "sit":     dict(armN=-14, foreN=-60, handN=-10, armF=-8, foreF=-60, lean=4, neck=4, thighN=-84, shinN=86, footN=0, thighF=-80, shinF=82),
    "doze":    dict(armN=-30, foreN=-40, armF=-22, foreF=-44, lean=10, neck=22, thighN=-84, shinN=86, thighF=-80, shinF=82),
    "sitvlog": dict(armN=-150, foreN=-10, armF=-26, foreF=-50, lean=0, neck=-2, thighN=-84, shinN=86, thighF=-80, shinF=82),
    "phone":   dict(armN=-36, foreN=-104, handN=-20, armF=4, foreF=-10, lean=2, neck=12),
}

RIG_JS = r"""
const POSES=%POSES%;
function piv(e){ const p=(e.dataset.p||'0,0').split(','); return [ +p[0], +p[1] ]; }
function rot(id,a){ const e=document.getElementById(id); if(!e) return; const [x,y]=piv(e); e.setAttribute('transform',`rotate(${a} ${x} ${y})`); }
function blendPose(track,t){ // track: [[t,poseName],...] with 0.35 s blends
  let a=POSES.idle, b=null, u=0;
  for(let i=0;i<track.length;i++){ if(t>=track[i][0]){ a=POSES[track[i][1]]; b=null;
      if(i>0 && t<track[i][0]+0.35){ b=a; a=POSES[track[i-1][1]]; u=ease(clamp((t-track[i][0])/0.35)); } } }
  const out={}; const keys=new Set([...Object.keys(POSES.idle),...Object.keys(a),...(b?Object.keys(b):[])]);
  for(const k of keys){ const va=(a[k]??POSES.idle[k]??0), vb=b?(b[k]??POSES.idle[k]??0):va; out[k]=lerp(va,vb,u); }
  return out; }
function rig(n, o){ // o: {x,y,s,face:+1|-1,pose,walk,lip,expr,look,blink,headTurn}
  const p=o.pose;
  if(o.walk){ const ph=o.walk*Math.PI*2; const sw=Math.sin(ph);
    p.thighN=-24*sw; p.thighF=24*sw; p.shinN=Math.max(0,-Math.cos(ph))*34; p.shinF=Math.max(0,Math.cos(ph))*34;
    p.footN=-p.thighN*0.4; p.footF=-p.thighF*0.4; p.armF=(p.armF??0)-14*sw; if((p.armN??0)>-60) p.armN=(p.armN??0)+14*sw;
    p.bob=-Math.abs(Math.cos(ph))*10; }
  rot(n+'_thighN',p.thighN||0); rot(n+'_shinN',p.shinN||0); rot(n+'_footN',p.footN||0);
  rot(n+'_thighF',p.thighF||0); rot(n+'_shinF',p.shinF||0); rot(n+'_footF',p.footF||0);
  rot(n+'_torso',p.lean||0); rot(n+'_torso2',p.lean||0);
  rot(n+'_armN',p.armN||0); rot(n+'_foreN',p.foreN||0); rot(n+'_handN',p.handN||0);
  rot(n+'_armF',p.armF||0); rot(n+'_foreF',p.foreF||0); rot(n+'_handF',p.handF||0);
  const br = 1+0.012*Math.sin(o.t*2.1+(o.seed||0));
  rot(n+'_neck',(p.neck||0)+(o.nod||0));
  document.getElementById(n+'_bob').setAttribute('transform',`translate(0,${(p.bob||0)+(o.hop||0)}) scale(1,${br}) translate(0,${-(br-1)*0})`);
  document.getElementById(n).setAttribute('transform',`translate(${o.x},${o.y}) scale(${o.s*(o.face||1)},${o.s})`);
  // face
  const ex=o.expr||{}; show(n+'_brow', ex.brow||'neutral');
  let eyes = ex.eyes||'open'; if(o.blink) eyes='closed';
  show(n+'_eyeN',eyes); show(n+'_eyeF',eyes);
  const lk=o.look||[0,0]; document.querySelectorAll('.'+n+'_iris').forEach(e=>e.setAttribute('transform',`translate(${lk[0]},${lk[1]})`));
  document.querySelectorAll('.'+n+'_hl').forEach(e=>e.style.display = ex.dead?'none':'');
  document.getElementById(n+'_sweat').style.display = ex.sweat?'':'none';
  show(n+'_mouth', o.lip || ex.mouth || 'rest');
  show(n+'_handN', ex.handN||'open'); show(n+'_handF', ex.handF||'open');
}
function lipAt(L, t){ // L: [startTime, fps, levels[]] -> viseme
  if(!L) return null; const i=Math.floor((t-L[0])*L[1]); if(i<0||i>=L[2].length) return null;
  const v=L[2][i]; if(v<0.10) return 'M'; const h=(i*7919)%5;
  if(v<0.35) return h<2?'E':'M'; if(v<0.65) return h<2?'O':(h<4?'E':'A'); return h<3?'A':'O'; }
function autoBlink(t,seed){ const p=(t*0.37+seed)%3.1; return p<0.11; }
"""

def lip_levels(wav_path, fps=24):
    import soundfile as sf, numpy as np
    x, sr = sf.read(wav_path)
    if x.ndim > 1: x = x.mean(1)
    hop = int(sr / fps)
    lv = [float(np.sqrt(np.mean(x[i:i + hop] ** 2))) for i in range(0, len(x) - hop, hop)]
    m = max(lv) or 1
    lv = [min(1.0, v / (0.6 * m)) for v in lv]
    # 12 fps "on twos" feel: hold every other frame
    return [round(lv[i - (i % 2)], 2) for i in range(len(lv))]

def rig_js():
    return RIG_JS.replace("%POSES%", json.dumps(POSES))
