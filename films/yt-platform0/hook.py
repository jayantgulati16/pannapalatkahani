"""PLATFORM 0 — animated HOOK test (0:00–0:38), workprint 960x540.
Shots: A wide platform push-in to the notice (flicker, swinging board, rain) · B phone in a puddle 1:17 (ripples)
· C CU Rohan under phone light, blink, lightning reveals a Nakalchi behind him · D title card.
python3 hook.py -> hook.html (window.setT(t)); node render.cjs hook.html out/hook 38 24 ; python3 hook_mix.py ; ffmpeg mux.
"""
import json, random, pathlib, re
import sets, horror, cast
from cast import shaded, flat, line, glow, OL, DEFS, FONT, uid, rohan, nakalchi, ROHAN, EXPR

HERE = pathlib.Path(__file__).parent
W, H = 1920, 1080
DUR = 38.0

# build the base sets without baked rain / grain / vignette (we animate those)
sets.rain = lambda *a, **k: ""
horror.finish = lambda *a, **k: ""
horror.page = lambda svg, html_over="", dark_html=False: svg

EXPR["blink"] = (dict(sc=1.22, iris=7, lid=1.0), (-48, -36), "open", ("sweat",))

def rain_layer(idx, n, seed, op, length=(40, 80), width=2.2, col="#a8c4f0"):
    r = random.Random(seed)
    s = f'<g id="rain{idx}">'
    for k in range(2):  # two stacked copies -> seamless loop when translated by H
        for _ in range(n):
            x, y, l = r.uniform(-200, W + 200), r.uniform(0, H), r.uniform(*length)
            s += (f'<line x1="{x:.0f}" y1="{y - k*H:.0f}" x2="{x - l*0.22:.0f}" y2="{y - k*H + l:.0f}" stroke="{col}" '
                  f'stroke-width="{width}" opacity="{op*r.uniform(0.4,1):.2f}" stroke-linecap="round"/>')
    return s + "</g>"

# ---------------------------------------------------------------- shot A: wide platform
def shotA():
    base = horror.h_platform()
    return f'<g id="A"><g id="camA">{base}</g></g>'

# ---------------------------------------------------------------- shot B: phone in the puddle
def shotB():
    s = '<g id="B" style="display:none"><g id="camB"><g filter="url(#grade)">'
    s += sets.vgrad("#1a2038", "#0c1020")
    for k in range(14):  # wet tiles in perspective
        s += line(f"M{-400 + k*220},1080 L{560 + k*70},0", 3, "#151a2c")
    s += '<ellipse cx="960" cy="600" rx="900" ry="330" fill="#3a4870" opacity="0.8" stroke="#7f95c8" stroke-width="4"/>'
    s += '<ellipse cx="960" cy="600" rx="900" ry="330" fill="none" stroke="#a8c4f0" stroke-width="2" opacity="0.4" transform="translate(0,-8)"/>'
    # phone, face up, half in water
    s += '<g transform="translate(960,560) rotate(-18)">'
    s += f'<rect x="-190" y="-340" width="380" height="680" rx="44" fill="#14161e" stroke="{OL}" stroke-width="10"/>'
    s += '<rect x="-166" y="-312" width="332" height="624" rx="28" fill="#0b1630"/>'
    s += '<rect x="-166" y="-312" width="332" height="624" rx="28" fill="url(#scr)"/>'
    s += '<text x="0" y="-240" text-anchor="middle" font-family="KalamL,Kalam" font-size="30" fill="#ff5d6a">No Service</text>'
    s += '<text id="clk" x="0" y="-60" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="150" fill="#eef4ff">1:17</text>'
    s += '<text x="0" y="-6" text-anchor="middle" font-family="KalamL,Kalam" font-size="30" fill="#9fb6e0">शुक्रवार · AM</text>'
    s += '<rect x="-120" y="120" width="240" height="70" rx="20" fill="#16233f" stroke="#2d4470" stroke-width="3"/>'
    s += '<text x="0" y="166" text-anchor="middle" font-family="KalamL,Kalam" font-size="28" fill="#9fb6e0">📞 माँ · मिस्ड कॉल (7)</text>'
    for k in range(9):  # water drops on the glass
        r = random.Random(k)
        x, y = r.uniform(-140, 140), r.uniform(-280, 280)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(6,16):.0f}" ry="{r.uniform(8,20):.0f}" fill="#cfe0ff" opacity="0.35" stroke="#eef4ff" stroke-width="1.5"/>'
    s += '</g>'
    # water covering the lower corner of the phone
    s += '<path d="M600,820 C760,760 900,800 1080,760 C1180,740 1300,780 1400,760 L1500,900 L560,900 Z" fill="#3a4870" opacity="0.72"/>'
    s += '<g id="ripples"></g>'
    s += '</g></g>'
    s += horror.darkness([(960, 520, 640, 560)], op=0.78)
    s += glow(960, 480, 420, "#8fb8ff", 0.22)
    s += '</g>'
    return s

# ---------------------------------------------------------------- shot C: Rohan close-up
def shotC():
    s = '<g id="C" style="display:none"><g id="camC">'
    # blurred platform behind
    s += f'<g filter="url(#bgblur)" transform="translate(-300,-200) scale(1.35)">{horror.h_platform()}</g>'
    s += '<rect width="1920" height="1080" fill="#02040b" opacity="0.55"/>'
    s += '<rect id="flashC" width="1920" height="1080" fill="#eef4ff" opacity="0"/>'
    # the Nakalchi behind his right shoulder: only visible in the lightning
    s += f'<g id="nak" opacity="0"><g transform="translate(1380,1180) scale(1.05)">{nakalchi()}</g></g>'
    for name, ex in (("rOpen", "scared"), ("rBlink", "blink")):
        disp = "" if name == "rOpen" else ' style="display:none"'
        s += f'<g id="{name}"{disp}><g transform="translate(780,1880) scale(2.1)">{rohan(ex)}</g></g>'
    # phone under-light
    s += '<ellipse cx="780" cy="1080" rx="520" ry="320" fill="url(#under)"/>'
    s += '<path id="sweat" d="M935,330 C925,352 927,368 937,368 C947,368 949,352 935,330Z" fill="#9fdcff" stroke="#15121c" stroke-width="4"/>'
    s += '</g>'
    s += '<g id="darkC">' + horror.darkness([(780, 520, 520, 600)], op=0.80) + '</g>'
    s += '</g>'
    return s

# ---------------------------------------------------------------- shot D: title
def shotD():
    s = '<g id="D" style="display:none"><rect width="1920" height="1080" fill="#040509"/>'
    s += '<g id="ttl" opacity="0">'
    s += '<text x="960" y="560" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="230" fill="#e9ece6" letter-spacing="14">PLATFORM 0</text>'
    for k in range(5):  # scratches through the title
        s += line(f"M{560+k*170},{380+k*12} L{640+k*170},{640-k*8}", 10, "#040509")
        s += line(f"M{566+k*170},{384+k*12} L{646+k*170},{644-k*8}", 3, "#d61f3c")
    s += '<text x="960" y="690" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="70" fill="#d61f3c">रात 1:17 की आख़िरी ट्रेन</text>'
    s += '</g>'
    s += '<rect id="ttlwipe" x="0" y="300" width="1920" height="460" fill="#040509"/>'
    s += '</g>'
    return s

EXTRA_DEFS = """
<defs>
 <radialGradient id="scr" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="#2a4a8a"/><stop offset="1" stop-color="#0b1630"/></radialGradient>
 <radialGradient id="under" cx="0.5" cy="0.9" r="0.6"><stop offset="0" stop-color="#bfe0ff" stop-opacity="0.55"/><stop offset="1" stop-color="#bfe0ff" stop-opacity="0"/></radialGradient>
 <filter id="bgblur"><feGaussianBlur stdDeviation="9"/></filter>
</defs>"""

# subtitles (estimated VO timing until the Gemini takes exist) — keyword spans get colour
SUBS = [
    (0.6, 5.6, 'प्लेटफ़ॉर्म नंबर <b class="y">ज़ीरो</b>… वैसे तो कुछ स्टेशनों पर होता है।'),
    (5.9, 11.6, 'पर रात <b class="r">एक बजकर सत्रह मिनट</b> वाला प्लेटफ़ॉर्म ज़ीरो… किसी टाइम-टेबल में नहीं है।'),
    (12.4, 17.6, 'अगर कभी तुम्हारी ट्रेन वहाँ रुके… तो <b class="y">नीचे मत उतरना</b>।'),
    (18.0, 24.4, 'और अगर उतर गए… तो वहाँ लिखे <b class="r">तीन नियम</b> कभी मत तोड़ना।'),
    (25.2, 30.2, 'वरना तुम्हारी सीट पर… <b class="r">कोई और</b> घर पहुँचेगा।'),
]

JS = r"""
const $=id=>document.getElementById(id);
const lerp=(a,b,u)=>a+(b-a)*u, clamp=(u)=>Math.max(0,Math.min(1,u)), ease=u=>u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;
const SUBS=%SUBS%;
function cam(el,z,cx,cy,shx=0,shy=0,rot=0){el.setAttribute('transform',`translate(${960+shx},${540+shy}) rotate(${rot}) scale(${z}) translate(${-cx},${-cy})`);}
function noise(t,k){return Math.sin(t*12.9898+k*78.233)*43758.5453%1;}
window.setT=function(t){
  // shot switching
  const shot = t<9.2?'A':t<14.8?'B':t<30.6?'C':'D';
  for(const s of 'ABCD') $(s).style.display = s===shot?'':'none';
  // rain falls in every night shot
  $('rain1').setAttribute('transform',`translate(${(t*240)%1080*0.22},${(t*1350)%1080})`);
  $('rain2').setAttribute('transform',`translate(${(t*300)%1080*0.22},${(t*1900)%1080})`);
  $('rainfx').style.display = shot==='D'?'none':'';
  // tube-light flicker (stutters at 2.1, 6.8, 7.0)
  let off = 0;
  for(const [a,b] of [[2.10,2.18],[2.26,2.30],[6.80,6.95],[7.02,7.06],[19.9,20.0]]) if(t>=a&&t<b) off=1;
  $('flick').setAttribute('opacity', off?0.55:0);
  // lightning (22.0 and 22.25): full white + the Nakalchi behind Rohan
  let fl=0; for(const [a,b,v] of [[22.0,22.09,0.85],[22.25,22.42,0.6],[22.42,22.6,0.25]]) if(t>=a&&t<b) fl=v;
  $('flash').setAttribute('opacity', shot==='C'? fl*0.25 : fl);
  if(shot==='A'){ const u=ease(clamp(t/9.2)); cam($('camA'), lerp(1.0,1.75,u), lerp(960,1060,u), lerp(540,500,u)); }
  if(shot==='B'){ const u=clamp((t-9.2)/5.6); cam($('camB'), lerp(1.08,1.25,u), 960, lerp(560,500,u), 0,0,lerp(-1.5,1.5,u));
    let rp=''; for(let k=0;k<7;k++){ const ph=((t*0.9+k*0.37)%1), x=500+((k*397)%920), y=640+((k*131)%220);
      rp+=`<ellipse cx="${x}" cy="${y}" rx="${10+ph*90}" ry="${3+ph*26}" fill="none" stroke="#cfe0ff" stroke-width="3" opacity="${(1-ph)*0.7}"/>`; }
    $('ripples').innerHTML=rp; }
  if(shot==='C'){ const u=clamp((t-14.8)/15.8); const beat = 1+0.006*Math.max(0,Math.sin(t*Math.PI*2*1.6));
    const shake = t>22.0&&t<23.0 ? (noise(t,1)-0.5)*24 : (noise(t,2)-0.5)*2;
    cam($('camC'), lerp(1.0,1.22,ease(u))*beat, lerp(960,820,u), lerp(540,500,u), shake, shake*0.6);
    const blink = (t>17.2&&t<17.32)||(t>26.4&&t<26.52);
    $('rOpen').style.display=blink?'none':''; $('rBlink').style.display=blink?'':'none';
    $('nak').setAttribute('opacity', fl>0? 1 : 0); $('flashC').setAttribute('opacity', fl>0? 0.95 : 0); $('darkC').setAttribute('opacity', fl>0? 0.15 : 1);
    $('sweat').setAttribute('transform',`translate(0,${clamp((t-18)/9)*120})`); }
  if(shot==='D'){ const u=clamp((t-31.2)/1.4); $('ttl').setAttribute('opacity',1);
    $('ttlwipe').setAttribute('x', lerp(0,1920,ease(u))); $('ttlwipe').setAttribute('width', 1920);
    const sh = t<32.8 ? (noise(t,3)-0.5)*14 : 0; $('D').setAttribute('transform',`translate(${sh},${sh*0.5})`); }
  $('grain').querySelector('feTurbulence').setAttribute('seed', Math.floor(t*24)%97);
  // subtitles
  let sub=''; for(const [a,b,txt] of SUBS) if(t>=a&&t<b) sub=txt;
  $('sub').innerHTML=sub; $('sub').style.display=sub?'':'none';
  // fade in from black
  $('fade').setAttribute('opacity', t<0.5?1-t/0.5 : 0);
};
"""

def build():
    body = shotA() + shotB() + shotC() + shotD()
    body += f'<g id="rainfx">{rain_layer(1, 150, 1, 0.30)}{rain_layer(2, 70, 2, 0.45, (70, 130), 3)}</g>'
    body += '<rect id="flick" width="1920" height="1080" fill="#000" opacity="0"/>'
    body += '<rect id="flash" width="1920" height="1080" fill="#eef4ff" opacity="0"/>'
    body += '<rect width="1920" height="1080" fill="url(#vig)"/>'
    body += '<rect width="1920" height="1080" filter="url(#grain)"/>'
    body += '<rect id="fade" width="1920" height="1080" fill="#000" opacity="1"/>'
    css = (FONT + '#sub{position:absolute;left:50%;bottom:70px;transform:translateX(-50%);max-width:1500px;padding:14px 34px;'
           'background:rgba(5,6,12,0.82);border-radius:16px;color:#f4f4f0;font-family:KalamL,Kalam;font-weight:700;font-size:50px;'
           'text-align:center;line-height:1.35} #sub .y{color:#ffd24a} #sub .r{color:#ff4a5a}')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#000">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">'
            f'{DEFS}{horror.HDEFS}{EXTRA_DEFS}{body}</svg><div id="sub"></div>'
            f'<script>{JS.replace("%SUBS%", json.dumps(SUBS, ensure_ascii=False))}</script></body></html>')
    (HERE / "hook.html").write_text(html)

if __name__ == "__main__":
    build()
    print("ok")
