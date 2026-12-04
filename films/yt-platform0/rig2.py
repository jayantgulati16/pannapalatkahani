"""More rigged characters for PLATFORM 0 (second half): Mummy (saree), Nisha (raincoat), TT (floating, void face), + tears.
Same ids/joints as rig.py so the same rig() runtime drives them."""
from cast import shaded, flat, line, tube, hand, sneaker, OL, MUMMY, NISHA, cap_tt
import rig
from rig import arm, leg, head34, _limb

def tears(n):
    g = f'<g id="{n}_tears" style="display:none">'
    for x, s in ((44, 1.0), (-12, 0.8)):
        g += f'<path d="M{x},10 C{x+4},34 {x},54 {x+6},74" fill="none" stroke="#6ec6ff" stroke-width="{7*s}" stroke-linecap="round" opacity="0.9"/>'
        g += f'<path d="M{x+1},14 C{x+4},30 {x+1},44 {x+4},56" fill="none" stroke="#e8f8ff" stroke-width="2"/>'
    return g + "</g>"

def _with_head_extra(hd, extra):
    return hd[:hd.rfind("</g></g>")] + f'<g>{extra}</g>' + "</g></g>"

def hair_mummy34(P):
    h = P["hair"]
    back = shaded("M-70,-60 C-120,-84 -150,-40 -128,-4 C-110,22 -74,14 -64,-14 Z", h, "#0b0a10", dx=4, dy=-6, sw=5)  # low bun at the nape
    g = shaded("M-82,-20 C-96,-110 -30,-150 14,-142 C60,-146 100,-110 88,-24 C80,-62 62,-88 36,-98 C24,-100 16,-100 10,-96 "
               "C4,-100 -16,-100 -34,-96 C-58,-84 -74,-58 -82,-20 Z", h, "#0b0a10", dx=-5, dy=-8, sw=5)
    g += line("M10,-142 L12,-98", 3.5, "#3a3550")
    g += line("M-20,-136 C-44,-124 -62,-102 -72,-70", 4.5, P["hairS"])
    return back, g

def hair_nisha34(P):
    h = P["hair"]
    back = shaded("M-66,-80 C-140,-70 -142,20 -112,96 C-104,40 -92,0 -66,-30 Z", h, "#0b0a10", dx=6, dy=-6, sw=5)
    back += f'<circle cx="-70" cy="-62" r="10" fill="{P["accent"]}" stroke="{OL}" stroke-width="3"/>'
    g = shaded("M-84,-10 C-100,-110 -24,-156 26,-140 C82,-132 104,-92 92,-30 C80,-70 44,-90 14,-86 "
               "C-6,-60 -36,-44 -66,-40 C-72,-30 -78,-18 -84,-10 Z", h, "#0b0a10", dx=-5, dy=-8, sw=5)
    g += line("M-24,-122 C6,-136 40,-132 62,-114", 4.5, P["hairS"])
    return back, g

def rig_mummy(n, P=None, glasses=True, bindi=True):
    P = P or MUMMY
    g = f'<g id="{n}"><g id="{n}_flip"><ellipse cx="0" cy="4" rx="130" ry="14" fill="#000" opacity="0.38"/><g id="{n}_bob">'
    for x in (-30, 26):
        g += f'<path d="M{x-22},-6 L{x+30},-6 L{x+32},2 L{x-24},2Z" fill="#7a3a1c" stroke="{OL}" stroke-width="3"/>'
    g += f'<g id="{n}_torso" data-p="0,-330">' + arm(n, "F", -84, -520, P, P["shawlS"], "#8a6418") + "</g>"
    g += f'<g id="{n}_torso2" data-p="0,-330">'
    saree = ("M-56,-560 C-92,-552 -110,-532 -112,-500 L-118,-330 C-124,-200 -128,-80 -124,-6 L124,-6 C128,-80 122,-200 114,-330 "
             "L110,-500 C106,-532 86,-552 52,-560 Z")
    g += shaded(saree, P["saree"], P["sareeS"], dx=-20, dy=-6, sw=5.5)
    g += flat("M-124,-6 L124,-6 L126,-46 C40,-38 -40,-38 -126,-46 Z", P["border"], 4)
    g += line("M-126,-48 C-40,-40 40,-40 126,-48", 4, "#e8c04a")
    for x in range(-96, 110, 30):
        g += f'<circle cx="{x}" cy="-150" r="4" fill="#e8c04a" opacity="0.8"/><circle cx="{x+15}" cy="-240" r="4" fill="#e8c04a" opacity="0.8"/>'
    for x in (16, 40, 64):
        g += line(f"M{x},-300 C{x+6},-200 {x+2},-120 {x+8},-50", 4, P["sareeS"])
    g += shaded("M-100,-540 C-40,-540 60,-470 112,-330 L80,-320 C30,-430 -40,-500 -104,-500 Z", P["border"], P["borderS"], sw=4.5)
    g += line("M-100,-532 C-40,-532 58,-462 104,-334", 3, "#e8c04a")
    shawl = "M-56,-566 C-104,-560 -130,-536 -136,-500 L-140,-420 L-96,-430 L-80,-500 C-40,-520 40,-520 80,-500 L96,-430 L140,-420 L134,-500 C128,-536 100,-560 50,-566 Z"
    g += shaded(shawl, P["shawl"], P["shawlS"], dx=-12, dy=-6, sw=5)
    extra = ""
    if glasses:
        extra += '<circle cx="-12" cy="-2" r="20" fill="#bfe3ff" fill-opacity="0.12" stroke="#5a3a24" stroke-width="4"/><circle cx="44" cy="-2" r="24" fill="#bfe3ff" fill-opacity="0.12" stroke="#5a3a24" stroke-width="4"/>' + line("M8,-4 C14,-8 18,-8 20,-4", 4, "#5a3a24")
    if bindi:
        extra += '<circle cx="18" cy="-40" r="5" fill="#d61f3c" stroke="#7a0f1f" stroke-width="1.5"/>'
    hd = _with_head_extra(head34(n, P, hair_mummy34(P)), extra + tears(n))
    g += f'<g id="{n}_neck" data-p="8,-566"><g transform="translate(8,-560) scale(0.95)">{hd}</g></g>'
    g += arm(n, "N", 90, -520, P, P["shawl"], P["shawlS"])
    return g + "</g></g></g></g>"

def rig_nisha(n, P=None):
    P = P or NISHA
    boot = (f'<g>' + shaded("M-30,-80 L30,-80 L32,-40 C52,-30 54,-6 50,0 L-32,0 Z", P["boots"], P["bootsS"], sw=4.5) + '</g>')
    g = f'<g id="{n}"><g id="{n}_flip"><ellipse cx="0" cy="4" rx="130" ry="14" fill="#000" opacity="0.38"/><g id="{n}_bob">'
    g += leg(n, "F", -24, -330, P, P["jeansS"], "#1e2b52", boot)
    g += f'<g id="{n}_torso" data-p="0,-330">' + arm(n, "F", -80, -520, P, P["coatS"], "#a07a10") + "</g>"
    g += leg(n, "N", 20, -330, P, P["jeans"], P["jeansS"], boot)
    g += f'<g id="{n}_torso2" data-p="0,-330">'
    coat = "M-56,-560 C-92,-554 -110,-536 -112,-506 L-124,-246 C-60,-228 70,-226 124,-246 L112,-506 C106,-540 84,-556 50,-562 Z"
    g += shaded(coat, P["coat"], P["coatS"], dx=-20, dy=-6, sw=5.5)
    g += flat("M-56,-566 C-46,-604 62,-604 72,-566 C48,-550 -36,-550 -56,-566 Z", P["coatS"], 4.5)
    g += line("M26,-548 L26,-246", 4, P["coatS"])
    for y in (-500, -430, -360, -290):
        g += f'<rect x="16" y="{y}" width="20" height="8" rx="4" fill="#5a3a1a" stroke="{OL}" stroke-width="2.5"/>'
    g += flat("M44,-560 L66,-556 L60,-420 L42,-420 Z", P["bag"], 4)
    g += line("M76,-640 C70,-590 50,-540 30,-470", 2.5, "#f4f4f4")
    hd = _with_head_extra(head34(n, P, hair_nisha34(P)), '<circle cx="-70" cy="10" r="7" fill="#f4f4f4" stroke="#15121c" stroke-width="2.5"/>' + tears(n))
    g += f'<g id="{n}_neck" data-p="8,-566"><g transform="translate(8,-560) scale(0.93)">{hd}</g></g>'
    g += arm(n, "N", 88, -520, P, P["coat"], P["coatS"])
    return g + "</g></g></g></g>"

def rig_tt(n):
    """very tall, floats (no walk cycle: glides), void face under the cap, long grey fingers, lantern in the near hand"""
    COAT, COATS, GREY, GREYS = "#22252f", "#15171f", "#9a9ca6", "#74768a"
    P = dict(skin=GREY, skinS=GREYS)
    def long_arm(side, sx, sy, col, shade, prop=""):
        L1, L2 = 150, 140
        fingers = ""
        for fx in (-14, -5, 5, 14):
            fingers += tube([(sx + fx * 0.9, sy + L1 + L2 + 14), (sx + fx * 1.05, sy + L1 + L2 + 40), (sx + fx * 1.1, sy + L1 + L2 + 66)], 9, GREY)
        hnd = (f'<g id="{n}_hand{side}" data-p="{sx},{sy+L1+L2}">' + prop + fingers
               + shaded(f"M{sx-18},{sy+L1+L2-10} C{sx-20},{sy+L1+L2+12} {sx+20},{sy+L1+L2+12} {sx+18},{sy+L1+L2-10} Z", GREY, GREYS, sw=4) + "</g>")
        fore = _limb(n, f"fore{side}", [(sx, sy + L1), (sx, sy + L1 + L2)], 50, col, shade, hnd)
        return _limb(n, f"arm{side}", [(sx, sy), (sx, sy + L1)], 56, col, shade, fore)
    lx, ly = 100, -170
    lantern = (f'<g><line x1="{lx}" y1="{ly-96}" x2="{lx}" y2="{ly-50}" stroke="#2b2b33" stroke-width="4"/>'
               f'<circle cx="{lx}" cy="{ly}" r="150" fill="url(#lantern)"/>'
               f'<path d="M{lx-26},{ly-50} L{lx+26},{ly-50} L{lx+32},{ly-38} L{lx-32},{ly-38}Z" fill="#2b2b33" stroke="{OL}" stroke-width="3.5"/>'
               f'<rect x="{lx-28}" y="{ly-38}" width="56" height="80" rx="8" fill="#ffd24a" stroke="{OL}" stroke-width="4"/>'
               f'<path d="M{lx},{ly-22} C{lx-11},{ly} {lx-7},{ly+20} {lx},{ly+22} C{lx+7},{ly+20} {lx+11},{ly} {lx},{ly-22}Z" fill="#ff7a1a"/>'
               f'<rect x="{lx-32}" y="{ly+40}" width="64" height="10" rx="3" fill="#2b2b33" stroke="{OL}" stroke-width="3"/></g>')
    g = f'<g id="{n}"><g id="{n}_flip"><ellipse id="{n}_shadow" cx="0" cy="4" rx="90" ry="10" fill="#000" opacity="0.0"/><g id="{n}_bob">'
    g += f'<g id="{n}_torso" data-p="0,-330">' + long_arm("F", -110, -800, COATS, "#0b0c10") + "</g>"
    g += f'<g id="{n}_torso2" data-p="0,-330">'
    for x in (-34, 30):
        g += shaded(f"M{x-24},-140 L{x+24},-140 L{x+22},-46 L{x-22},-46 Z", "#1b1d26", "#101118", sw=4.5)
        g += shaded(f"M{x-26},-50 L{x+40},-50 C{x+56},-40 {x+58},-14 {x+52},-4 L{x-28},-4 Z", "#0f1016", "#08080c", sw=4.5)
    coat = "M-70,-820 C-120,-814 -150,-792 -156,-756 L-170,-150 C-90,-128 100,-128 176,-150 L160,-756 C152,-792 122,-816 76,-822 Z"
    g += shaded(coat, COAT, COATS, dx=-26, dy=-6, sw=6)
    g += line("M24,-760 L24,-140", 4, "#0b0c10")
    for y in (-720, -640, -560, -480, -400):
        g += f'<circle cx="6" cy="{y}" r="8" fill="#d4a542" stroke="{OL}" stroke-width="3"/>'
    g += flat("M-60,-822 L0,-712 L-36,-690 L-90,-800 Z", COATS, 4.5) + flat("M70,-822 L24,-712 L56,-690 L100,-800 Z", COATS, 4.5)
    g += f'<rect x="-160" y="-470" width="330" height="22" fill="#0b0c10" stroke="{OL}" stroke-width="3"/>'
    head = (f'<g id="{n}_head" data-p="0,0">' + shaded("M-22,-70 L-22,6 L26,6 L26,-70 Z", "#0c0c12", "#06060a", sw=4.5)
            + '<g transform="translate(8,-150) scale(0.86)">'
            + shaded("M-76,-40 C-80,-122 80,-122 82,-40 L84,20 C82,72 46,104 14,108 C-24,104 -70,72 -74,20 Z", "#0c0c12", "#05050a", sw=5)
            + cap_tt() + f'<g id="{n}_face"></g></g></g>')
    g += f'<g id="{n}_neck" data-p="8,-822"><g transform="translate(8,-822)">{head}</g></g>'
    g += f'<g id="{n}_sweat" style="display:none"></g>'
    g += long_arm("N", 120, -800, COAT, COATS, lantern)
    return g + "</g></g></g></g>"

# runtime: tears toggle
rig.RIG_JS = rig.RIG_JS.replace("document.getElementById(n+'_sweat').style.display = ex.sweat?'':'none';",
    "document.getElementById(n+'_sweat').style.display = ex.sweat?'':'none'; const te=document.getElementById(n+'_tears'); if(te) te.style.display = ex.tears?'':'none';")
rig.POSES.update({
    "float":  dict(armN=-6, foreN=-14, handN=10, armF=8, foreF=-10, lean=-2, neck=6),
    "take":   dict(armN=-6, foreN=-14, handN=10, armF=-40, foreF=-30, handF=-20, lean=8, neck=24),
    "bang":   dict(armN=-150, foreN=-20, handN=0, armF=-140, foreF=-30, lean=10, neck=4),
    "cry":    dict(armN=10, foreN=150, handN=30, armF=-20, foreF=-140, lean=6, neck=16),
    "hug":    dict(armN=-90, foreN=-60, armF=-70, foreF=-70, lean=8, neck=6),
    "hips":   dict(armN=20, foreN=-110, handN=20, armF=-20, foreF=110, lean=-2, neck=-4),
    "beckon": dict(armN=-70, foreN=-80, handN=-30, armF=6, foreF=-8, lean=4, neck=6),
})

# ------------------------------------------------------------------------------------------------ BRUNO (side view, faces left)
def rig_dog(n):
    C, CS, W = "#c98a4b", "#9c6532", "#f3e6d2"
    def legp(part, x, col=C):
        return (f'<g id="{n}_{part}" data-p="{x},-120">' + tube([(x, -120), (x + 2, -66), (x, -18)], 30, col, CS)
                + flat(f"M{x-18},-20 L{x+22},-20 L{x+24},0 L{x-20},0 Z", W, 4) + "</g>")
    g = f'<g id="{n}"><g id="{n}_flip"><ellipse cx="0" cy="4" rx="130" ry="14" fill="#000" opacity="0.35"/><g id="{n}_bob">'
    g += f'<g id="{n}_tail" data-p="108,-180">' + shaded("M104,-176 C150,-220 160,-280 128,-290 C118,-262 126,-222 96,-190 Z", C, CS, sw=4.5) + "</g>"
    g += legp("legBF", 66) + legp("legFF", -84)
    g += f'<g id="{n}_body" data-p="0,-160">' + shaded("M-120,-190 C-120,-250 120,-250 130,-180 C136,-120 100,-100 0,-100 C-100,-100 -126,-130 -120,-190 Z", C, CS, sw=5)
    g += f'<g id="{n}_hack" style="display:none">' + "".join(line(f"M{x},-238 L{x+6},-262", 4, CS) for x in range(-60, 100, 16)) + "</g>"
    g += flat("M-130,-200 C-120,-150 -100,-130 -80,-124 C-90,-170 -100,-200 -130,-200Z", W, 4) + "</g>"
    g += legp("legBN", 96) + legp("legFN", -54)
    # head (pivot at the neck), ears, snout, jaw variants, eye variants
    h = f'<g id="{n}_head" data-p="-112,-205"><g transform="translate(-150,-250)">'
    for s in (-1, 1):
        h += f'<g data-a="{n}_ears" data-v="up">' + shaded(f"M{30*s},-40 L{50*s},-104 L{66*s},-34 Z", C, CS, sw=4.5) + '</g>'
        h += f'<g data-a="{n}_ears" data-v="flat" style="display:none">' + shaded(f"M{30*s},-40 L{76*s},-62 L{66*s},-26 Z", C, CS, sw=4.5) + '</g>'
    h += shaded("M-64,-10 C-70,-70 70,-70 64,-10 C60,30 30,50 0,50 C-30,50 -60,30 -64,-10 Z", C, CS, sw=5)
    h += f'<g data-a="{n}_jaw" data-v="shut">' + shaded("M-74,10 C-90,10 -96,40 -80,56 C-60,66 -30,60 -20,40 C-30,20 -50,10 -74,10 Z", W, "#d8c8b0", sw=4.5) + '</g>'
    h += (f'<g data-a="{n}_jaw" data-v="open" style="display:none">' + shaded("M-74,4 C-92,2 -100,26 -86,34 C-60,36 -30,30 -20,24 C-30,8 -50,2 -74,4 Z", W, "#d8c8b0", sw=4.5)
          + flat("M-88,40 C-70,44 -40,40 -24,30 L-20,50 C-40,70 -76,78 -96,62 Z", "#5c1d26", 4)
          + "".join(flat(f"M{x},36 L{x+4},46 L{x+8},36 Z", "#fff", 2) for x in (-84, -66, -48)) + flat("M-80,58 C-66,66 -50,64 -40,56 L-46,72 C-60,78 -76,74 -80,58Z", "#ff7a8a", 3) + '</g>')
    h += '<ellipse cx="-88" cy="18" rx="11" ry="8" fill="#1b1416"/>'
    for x in (-24, 24):
        h += f'<g data-a="{n}_eye" data-v="happy"><circle cx="{x}" cy="-10" r="8" fill="#1b1416"/><circle cx="{x+2}" cy="-13" r="2.6" fill="#fff"/></g>'
        h += (f'<g data-a="{n}_eye" data-v="angry" style="display:none"><circle cx="{x}" cy="-8" r="7" fill="#1b1416"/>'
              + line(f"M{x-12},{-22 + (6 if x < 0 else -6)} L{x+12},{-22 - (6 if x < 0 else -6)}", 4) + '</g>')
        h += f'<g data-a="{n}_eye" data-v="sad" style="display:none"><circle cx="{x}" cy="-6" r="7" fill="#1b1416"/>' + line(f"M{x-12},{-18 - (6 if x < 0 else -6)} L{x+12},{-18 + (6 if x < 0 else -6)}", 4) + '</g>'
    h += "</g></g>"
    g += h
    g += flat("M-104,-190 C-80,-170 -60,-180 -50,-200 L-58,-212 C-70,-196 -86,-190 -100,-204 Z", "#d61f3c", 3.5)
    g += '<circle cx="-78" cy="-184" r="7" fill="#e8c04a" stroke="#15121c" stroke-width="2.5"/>'
    return g + "</g></g></g></g>"

rig.RIG_JS += r"""
function dog(n, o){ // o: {t,x,y,s,face(1=left),mood:'growl'|'bark'|'whimper'|'happy', lunge:0..1, trot:phase|0}
  const t=o.t, bark = o.mood==='bark' && (Math.floor(t*5)%2===0);
  show(n+'_jaw', bark ? 'open' : (o.mood==='growl' && Math.floor(t*3)%3===0 ? 'open':'shut'));
  show(n+'_eye', o.mood==='whimper' ? 'sad' : (o.mood==='happy' ? 'happy' : 'angry'));
  show(n+'_ears', o.mood==='whimper' ? 'flat' : 'up');
  document.getElementById(n+'_hack').style.display = (o.mood==='bark'||o.mood==='growl') ? '' : 'none';
  rot(n+'_head', bark ? -14 : (o.mood==='whimper' ? 18 : -4 + Math.sin(t*3)*2));
  rot(n+'_tail', o.mood==='happy' ? Math.sin(t*14)*20 : (o.mood==='whimper' ? 40 : -10 + Math.sin(t*20)*4));
  const L = o.lunge||0, tr = o.trot||0, sw = tr ? Math.sin(tr*Math.PI*2)*24 : 0;
  rot(n+'_legFN', -L*30 + sw); rot(n+'_legFF', -L*24 - sw); rot(n+'_legBN', L*20 - sw); rot(n+'_legBF', L*16 + sw);
  rot(n+'_body', -L*6);
  const jerk = bark ? -6 : 0, crouch = o.mood==='whimper' ? 18 : 0;
  document.getElementById(n+'_bob').setAttribute('transform', `translate(${-L*60},${jerk + crouch - (tr? Math.abs(Math.sin(tr*Math.PI*2))*6 : 0)})`);
  document.getElementById(n).setAttribute('transform', `translate(${o.x},${o.y}) scale(${o.s*(o.face||1)},${o.s})`);
}
"""
