"""PLATFORM 0 — full WORKPRINT (YouTube long #1). One HTML page per shot (window.setT(global t)), rendered by render_all.sh.
python3 film.py  -> shots/*.html + timeline.json (shots, voice cues, subtitles, sfx cues for film_mix.py)
"""
import json, random, pathlib, re
import sets, horror, cast
from cast import (shaded, flat, line, glow, OL, DEFS, FONT, uid, rohan, vicky, mummy, nisha, nakalchi, tt, bruno, hand,
                  ROHAN, VICKY, MUMMY, MUMMY_BENCH, VICKY_FAKE, ROHAN_COLD, EXPR, NISHA)

HERE = pathlib.Path(__file__).parent
W, H = 1920, 1080
sets.rain = lambda *a, **k: ""
sets.char = lambda *a, **k: ""          # backgrounds without the baked cast
horror.finish = lambda *a, **k: ""
horror.page = lambda svg, html_over="", dark_html=False: (svg, html_over)
darkness, eyes, poster, damp = horror.darkness, horror.eyes, horror.poster, horror.damp

EXPR["blink"] = (dict(sc=1.0, lid=1.0), (-36, -36), "neutral", ())
EXPR["blinkS"] = (dict(sc=1.22, iris=7, lid=1.0), (-48, -36), "open", ("sweat",))
EXPR["shout"] = (dict(sc=1.25, iris=7), (-50, -36), "open", ("sweat",))
ROHAN_TRAP = dict(ROHAN, skin="#8b8fa6", skinS="#6d7088", jacket="#2e4652", jacketS="#22343e", jacketL="#3e5a66",
                  bag="#7a7460", bagS="#5c5848", tee="#4a3a44", jeans="#2c3448", jeansS="#20283a")
DUR = json.load(open(HERE / "voice/proc/durations.json"))

# ------------------------------------------------------------------------------------------------ helpers
def actor(name, variants, x, y, sc):
    inner = ""
    for i, (k, svg) in enumerate(variants.items()):
        hid = "" if i == 0 else ' style="display:none"'
        inner += f'<g data-a="{name}" data-v="{k}"{hid}>{svg}</g>'
    return f'<g id="{name}" transform="translate({x},{y}) scale({sc})">{inner}</g>'

def plat_bg(extra="", holes=None, eye_pairs=True, after="", posters=True):
    base, _ = sets.platform(with_cast=False)
    s = f'<g filter="url(#grade)">{base}'
    s += damp(450, 570, 1400, 110, 4)
    for x, nm, dt, rot, bl in ((660, "सुरेश यादव", "1:17 AM · 2011", -4, False), (780, "मीना", "1:17 AM · 2016", 3, False),
                               (1180, "प्रकाश", "1:17 AM · 2019", -2, False), (1290, "???", "1:17 AM · कल", 5, True)):
        if posters: s += poster(x, 568, nm, dt, rot, bl, seed=x)
    for hx, hy in ((290, 470), (350, 500)):
        s += f'<g transform="translate({hx},{hy}) scale(0.5)" opacity="0.8"><path d="M0,40 C-10,10 0,-20 10,-30 L12,10 L20,-40 L24,8 L32,-38 L34,10 L44,-30 L42,20 C46,40 30,60 10,60 C0,60 0,50 0,40Z" fill="#cfe0ff" opacity="0.45"/></g>'
    s += line("M1160,176 C1180,230 1170,270 1190,300", 4, "#15121c")
    s += '<circle cx="1190" cy="302" r="5" fill="#fff6c4"/>' + glow(1190, 302, 30, "#bfe0ff", 0.8)
    s += extra + "</g>"
    s += f'<g id="dark">{darkness(holes or [(1060, 260, 560, 520), (1845, 340, 90, 90), (560, 300, 110, 110)], op=0.82)}</g>'
    s += '<g id="tube">' + glow(1060, 222, 380, "#d8f07a", 0.28) + '<rect x="970" y="210" width="180" height="22" fill="#f6ffd0"/></g>'
    s += '<circle cx="1845" cy="340" r="16" fill="#ff2a3a"/>' + '<ellipse cx="1845" cy="340" rx="120" ry="120" fill="url(#redg)"/>'
    if eye_pairs:
        for x, y, sc in ((380, 640, 0.45), (1300, 660, 0.4), (1720, 600, 0.5), (90, 760, 0.55), (1880, 740, 0.45)):
            s += eyes(x, y, sc)
    s += after
    s += sets.fog(600, 320, 0.10, "#7f95c0")
    return s

def raw(fn):
    out = fn()
    return out if isinstance(out, tuple) else (out, "")

def cu_bg(blur=True, dim=0.55):
    """blurred platform for close-ups"""
    bg = plat_bg(eye_pairs=False)
    return (f'<g filter="url(#bgblur)" transform="translate(-300,-200) scale(1.35)">{bg}</g>'
            f'<rect width="1920" height="1080" fill="#02040b" opacity="{dim}"/>')

def rohan_cu(variants, x=900, y=1880, sc=2.1, pal=None):
    v = {k: rohan(e, pal) for k, e in variants.items()}
    return actor("rcu", v, x, y, sc)

UNDER = '<ellipse cx="900" cy="1080" rx="560" ry="320" fill="url(#under)"/>'

# ------------------------------------------------------------------------------------------------ cues
VO = [  # (id, start)
    ("h1", 0.6), ("h2", 12.0), ("h3", 24.6),
    ("n3a", 39.0), ("v1", 54.2), ("n3b", 58.4),
    ("n4a", 70.5), ("n4b", 84.5), ("n4c", 98.3),
    ("n5", 107.5), ("v2", 120.5),
    ("k1", 129.0), ("r1", 134.6), ("v3", 137.0), ("v4", 146.5), ("v5", 152.5), ("n6", 158.5),
    ("t1", 178.5), ("n7a", 181.5), ("n7b", 191.0),
    ("m1", 204.0), ("n8", 216.5),
    ("g1", 233.5), ("n9a", 236.5), ("n9b", 256.5),
    ("n10a", 265.0), ("n10b", 275.5),
    ("m2", 289.0), ("m3", 295.0), ("r2", 298.5),
    ("n12a", 305.5), ("n12b", 314.5), ("n12c", 329.0),
    ("w1", 349.0), ("n14", 359.0),
]
TEXT = {
    "h1": "प्लेटफ़ॉर्म नंबर <y>ज़ीरो</y>… वैसे तो कुछ स्टेशनों पर होता है।|पर रात <r>एक बजकर सत्रह मिनट</r> वाला प्लेटफ़ॉर्म ज़ीरो… किसी टाइम-टेबल में नहीं है।",
    "h2": "अगर कभी तुम्हारी ट्रेन वहाँ रुके… तो <y>नीचे मत उतरना</y>।|और अगर उतर गए… तो वहाँ लिखे <r>तीन नियम</r> कभी मत तोड़ना।",
    "h3": "वरना तुम्हारी सीट पर… <r>कोई और</r> घर पहुँचेगा।",
    "n3a": "मैं दिल्ली से देहरादून जा रहा था।|रात सवा एक बजे ट्रेन अचानक रुकी…|बाहर एक <y>सुनसान स्टेशन</y> था।|ना चायवाला, ना कोई मुसाफ़िर… बस एक पीली लाइट।",
    "v1": "विकी: भाई, चाय मिलेगी क्या?",
    "n3b": "हम दोनों नीचे उतरे…|और हमारे पीछे ट्रेन के <r>सारे दरवाज़े</r> एक साथ बंद हुए।|ट्रेन बिना हॉर्न दिए… कोहरे में गायब हो गई।",
    "n4a": "मेरे फ़ोन में नेटवर्क नहीं था। विकी के फ़ोन में भी <r>1:17</r>।|स्टेशन की घड़ी भी वहीं अटकी थी…|जैसे यहाँ <y>समय आगे बढ़ना भूल गया</y> हो।",
    "n4b": "स्टेशन मास्टर के केबिन पर ताला था।|अंदर एक पुराना <y>रजिस्टर</y> खुला पड़ा था…|नाम, समय, और एक कॉलम — <r>'लौटा?'</r>",
    "n4c": "और आख़िरी लाइन में… <r>मेरा आधा लिखा नाम</r>।|स्याही अभी गीली थी।",
    "n5": "पिलर पर एक पुराना रेलवे नोटिस था।|तीन नियम… और नीचे एक छोटा सा नोट।|मैंने जितना पढ़ पाया, उतना याद कर लिया —|<y>'सिर्फ़ कोच नंबर ज़ीरो में चढ़ना।'</y>",
    "v2": "विकी: भाई, ये तो <y>कंटेंट</y> है! 'हॉन्टेड प्लेटफ़ॉर्म के नियम' — मिलियन व्यूज़!",
    "k1": "(कोहरे से) <r>विकी… विकी… इधर आ।</r>",
    "r1": "रोहन: विकी… रुक! वहाँ <r>मत जा</r>!",
    "v3": "विकी: हाँ? कौन है?",
    "v4": "विकी: चल भाई… ट्रेन आने वाली है।",
    "v5": "(फ़ोन में) <r>रोहन… मत आना…</r>",
    "n6": "विकी ने <r>नियम नंबर दो</r> तोड़ा था।|और जो लौटकर आया… <r>वो विकी नहीं था</r>।|उस रात मुझे समझ आया — ये नियम मज़ाक नहीं थे।",
    "t1": "TT: <r>टिकट… दिखाओ।</r>",
    "n7a": "मैंने अपनी नज़रें ज़मीन पर गड़ा दीं।|पर उसके जूते… <y>ज़मीन को छू ही नहीं रहे थे</y>।|और उसकी परछाईं का <r>सिर नहीं था</r>।",
    "n7b": "एक पल को मन किया ऊपर देखूँ… बस एक पल।",
    "m1": "(बेंच से) रोहन… बेटा… इतनी रात को बाहर?|ठंड लग जाएगी… <r>इधर आ, मेरे पास बैठ।</r>",
    "n8": "वो आवाज़ बिल्कुल <y>मम्मी जैसी</y> थी।|मैंने मुँह पर हाथ दबा लिया… और बिना पलटे आगे बढ़ गया।",
    "g1": "(डिब्बे से) <r>बचाओ! कोई दरवाज़ा खोलो!</r>",
    "n9a": "एक बजकर सत्रह मिनट पर ट्रेन आई।|सारे डिब्बे रोशनी से चमक रहे थे… सिवाय पीछे के दो डिब्बों के।|नियम तीन — <y>लाइट बंद वाला डिब्बा</y>।|और नोट में लिखा था — <y>कोच नंबर ज़ीरो</y>।|मैंने नंबर देखा… <r>ज़ीरो-ज़ीरो</r>। और मैं चढ़ गया।",
    "n9b": "फिर दो <r>ठंडे हाथों</r> ने मेरे कंधे पकड़े…|और सब काला हो गया।",
    "n10a": "सुबह पौने सात बजे… मैं सही-सलामत <y>देहरादून</y> पहुँच गया।",
    "n10b": "रास्ते में एक सुरंग आई…",
    "m2": "मम्मी: अरे ब्रूनो! रोहन है, पहचाना नहीं?",
    "m3": "मम्मी: तू तो चाय में <y>चीनी</y> लेता ही नहीं था…",
    "r2": "रोहन: अब लेने लगा हूँ, मम्मी।",
    "n12a": "अब तक मैं <r>'मैं'</r> कह रहा था… आदत हो गई है।|उसकी सारी यादें <r>अब मेरी हैं</r>।",
    "n12b": "सच ये है — रोहन ने तीनों नियम माने थे।|बस उस नोट पर चिपके कचरे ने <y>एक नंबर छुपा दिया</y> था।|बचने का रास्ता डिब्बा <y>ज़ीरो-वन</y> था… और वो <r>ज़ीरो-ज़ीरो</r> में चढ़ गया।",
    "n12c": "<r>असली रोहन</r>… आज भी प्लेटफ़ॉर्म ज़ीरो पर है।|और मैं? मैं उसकी शक्ल में… <r>घर आ गया</r>।",
    "w1": "(बेंच से, एक औरत की आवाज़) <r>निशा… बेटा… इधर आ।</r>",
    "n14": "अगली कहानी देखने के लिए… <y>सब्सक्राइब और फ़ॉलो करो!</y>",
}

def subs():
    out = []
    for vid, t0 in VO:
        d = DUR[vid]
        parts = TEXT[vid].split("|")
        lens = [len(re.sub("<[^>]+>", "", p)) for p in parts]
        tot = sum(lens); t = t0
        for p, l in zip(parts, lens):
            dt = d * l / tot
            html = p.replace("<y>", '<b class="y">').replace("</y>", "</b>").replace("<r>", '<b class="r">').replace("</r>", "</b>")
            out.append((round(t, 2), round(t + dt + 0.15, 2), html))
            t += dt
    return out

LIGHTNING = [22.0, 92.0, 143.0, 213.0]
CARDS = [  # HUD cards (HyperFrames-style), top-left
    (39.4, 44.0, "01:12 AM · दिल्ली → देहरादून", "#7ed957"),
    (70.6, 75.0, "NO SERVICE · 1:17 AM", "#ff4a5a"),
    (98.4, 103.0, "रजिस्टर · 'लौटा?'", "#ffd24a"),
    (109.5, 112.0, "नियम #1 · TT का चेहरा मत देखना", "#ff4a5a"),
    (112.2, 114.7, "नियम #2 · बेंच से बात मत करना", "#ff4a5a"),
    (114.9, 117.4, "नियम #3 · लाइट बंद वाला डिब्बा", "#ff4a5a"),
    (178.6, 182.0, "नियम #1 · नीचे देखो", "#ffd24a"),
    (204.2, 208.0, "नियम #2 · जवाब मत देना", "#ffd24a"),
    (240.5, 245.0, "नियम #3 · लाइट बंद वाला डिब्बा", "#ffd24a"),
    (265.2, 269.5, "6:45 AM · देहरादून", "#7ed957"),
    (305.6, 310.0, "उसी रात · प्लेटफ़ॉर्म 0", "#ff4a5a"),
]

# ------------------------------------------------------------------------------------------------ shots
SHOTS = []
def shot(sid, t0, t1, svg, js="", html="", rain=True, vig=0.92, flashmul=1.0, flick=False):
    SHOTS.append(dict(id=sid, t0=t0, t1=t1, svg=svg, js=js, html=html, rain=rain, vig=vig, flashmul=flashmul, flick=flick))

# 1 HOOK ----------------------------------------------------------------------------------------
plat_full_rohan = plat_bg(extra=horror.cast_shadow(820, 800, 280, 120, -260, 0.6) + horror.phone_light_rohan(820, 800, 0.62)
                           + f'<g transform="translate(1500,792) scale(0.52)">{nakalchi()}</g>',
                           holes=[(1060, 260, 560, 520), (836, 540, 170, 200), (1845, 340, 90, 90), (560, 300, 110, 110)],
                           after=glow(836, 560, 150, "#a8d4ff", 0.35) + eyes(1500, 445, 0.7))
shot("A", 0.0, 9.2, plat_full_rohan, "const u=ease(clamp(lt/9.2)); camera(lerp(1,1.75,u), lerp(960,1060,u), lerp(540,500,u));", flick=True)

import hook as _hook  # reuse the phone-in-puddle + title compositions
_hook_B = re.sub(r'^<g id="B" style="display:none"><g id="camB">', '', _hook.shotB())
_hook_B = _hook_B[: _hook_B.rfind("</g>")]
shot("B", 9.2, 14.8, '<g>' + _hook_B, """const u=clamp(lt/5.6); camera(lerp(1.08,1.25,u),960,lerp(560,500,u),0,0,lerp(-1.5,1.5,u));
 let rp=''; for(let k=0;k<7;k++){ const ph=((t*0.9+k*0.37)%1), x=500+((k*397)%920), y=640+((k*131)%220);
 rp+=`<ellipse cx="${x}" cy="${y}" rx="${10+ph*90}" ry="${3+ph*26}" fill="none" stroke="#cfe0ff" stroke-width="3" opacity="${(1-ph)*0.7}"/>`; }
 $('ripples').innerHTML=rp;""")

def cu_scene(variants, nak=False, extra_after="", pal=None, x=780, y=1880, sc=2.1):
    s = cu_bg()
    s += '<rect id="flashC" width="1920" height="1080" fill="#eef4ff" opacity="0"/>'
    if nak:
        s += f'<g id="nak" opacity="0"><g transform="translate(1380,1180) scale(1.05)">{nakalchi()}</g></g>'
    s += rohan_cu(variants, x, y, sc, pal)
    s += f'<ellipse cx="{x}" cy="1080" rx="520" ry="320" fill="url(#under)"/>'
    s += extra_after
    s += f'<g id="darkC">{darkness([(x, 520, 520, 600)], op=0.80)}</g>'
    return s

CU_FLASH_JS = "$('flashC').setAttribute('opacity', fl>0?0.95:0); $('darkC').setAttribute('opacity', fl>0?0.15:1); if($('nak')) $('nak').setAttribute('opacity', fl>0?1:0);"
shot("C", 14.8, 30.6, cu_scene({"o": "scared", "b": "blinkS"}, nak=True),
     """const u=clamp(lt/15.8); const beat=1+0.006*Math.max(0,Math.sin(t*Math.PI*2*1.6));
 const sh = t>22.0&&t<23.0 ? (noise(t,1)-0.5)*24 : (noise(t,2)-0.5)*2;
 camera(lerp(1.0,1.22,ease(u))*beat, lerp(960,820,u), lerp(540,500,u), sh, sh*0.6);
 show('rcu', blinkAt(t,[17.2,26.4])?'b':'o');""" + CU_FLASH_JS, flashmul=0.25)

title = re.sub(r'^<g id="D" style="display:none">', '<g id="D">', _hook.shotD())
shot("D", 30.6, 38.0, title, """const u=clamp((t-31.2)/1.4); $('ttl').setAttribute('opacity', t>31.2?1:0);
 $('ttlwipe').setAttribute('x', lerp(0,1920,ease(u))); const sh = t>31.2&&t<32.8 ? (noise(t,3)-0.5)*14 : 0; camera(1,960-sh,540-sh*0.5);""", rain=False)

# 3 TRAIN ---------------------------------------------------------------------------------------
coach, _ = sets.coach_night()
coach_cast = actor("ro", {"n": rohan("worried"), "s": rohan("scared"), "b": rohan("blink")}, 760, 1060, 0.62) + \
             actor("vi", {"g": vicky("grin")}, 1180, 1060, 0.6)
shot("S3a", 38.0, 58.0, f'<g filter="url(#grade)">{coach}{coach_cast}</g>' + darkness([(960, 470, 520, 360), (760, 700, 300, 380), (1180, 700, 300, 380)], op=0.55),
     """const u=clamp(lt/20); const jolt = t>44.4&&t<45.4 ? (noise(t,5)-0.5)*40*(45.4-t) : 0;
 camera(lerp(1.0,1.12,u), lerp(960,980,u), 560, jolt, jolt*0.3, jolt*0.05);
 show('ro', t<44.5 ? (blinkAt(t,[41.0])?'b':'n') : (blinkAt(t,[50.3])?'b':'s'));""", rain=False, vig=0.8)

shot("S3b", 58.0, 70.0, plat_bg(extra=actor("ro", {"s": rohan("scared")}, 700, 800, 0.62) + actor("vi", {"g": vicky("grin")}, 980, 800, 0.6)
     + '<g id="trainx">' + "".join(f'<rect x="{x}" y="380" width="480" height="430" fill="#17191f" stroke="#15121c" stroke-width="6"/>'
                                   + "".join(f'<rect x="{x+30+k*110}" y="440" width="80" height="110" rx="8" fill="#0a0b10" stroke="#15121c" stroke-width="5"/>' for k in range(4))
                                   + f'<rect x="{x+200}" y="600" width="90" height="200" fill="#0a0b10" stroke="#15121c" stroke-width="5"/>'
                                   for x in (-500, 0, 500, 1000, 1500)) + '</g>',
     holes=[(1060, 260, 560, 520), (840, 600, 420, 360), (1845, 340, 90, 90)]),
     """const u=clamp((t-62.8)/5.2); $('trainx').setAttribute('transform',`translate(${-ease(u)*2600},0)`);
 $('trainx').setAttribute('opacity', t<62.8?1:1-u*0.6);
 const hop = clamp((t-58.0)/1.2); tf('ro', 700, 800-Math.sin(hop*Math.PI)*30, 0.62); tf('vi', 980, 800-Math.sin(clamp((t-58.6)/1.2)*Math.PI)*30, 0.6);
 const sl = t>61.4&&t<62.2 ? (noise(t,6)-0.5)*16 : 0; camera(lerp(1.0,1.08,clamp(lt/12)), 900, 560, sl, 0);""", flick=True)

# 4 TIME + REGISTER -----------------------------------------------------------------------------
clock_cu = f'<g filter="url(#grade)">{sets.vgrad("#0b1020", "#1a2240")}' + \
    shaded("M860,0 L1060,0 L1060,1080 L860,1080 Z", "#6a7388", "#525a6e", dx=-20, dy=0, sw=6) + \
    f'<g transform="translate(960,470) scale(5.2) translate(-560,-300)">{sets.clock(560, 300, 50)}</g>' + \
    '<g id="sec"><line x1="960" y1="470" x2="960" y2="250" stroke="#d61f3c" stroke-width="6" stroke-linecap="round"/></g>' + \
    '<g transform="translate(1450,560) rotate(8)"><rect x="-120" y="-220" width="240" height="440" rx="34" fill="#14161e" stroke="#15121c" stroke-width="8"/>' + \
    '<rect x="-104" y="-200" width="208" height="400" rx="22" fill="#0b1630"/><text x="0" y="-150" text-anchor="middle" font-family="KalamL,Kalam" font-size="26" fill="#ff5d6a">No Service</text>' + \
    '<text x="0" y="-20" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="92" fill="#eef4ff">1:17</text>' + \
    '<text x="0" y="40" text-anchor="middle" font-family="KalamL,Kalam" font-size="24" fill="#9fb6e0">विकी का फ़ोन</text></g></g>' + \
    darkness([(960, 470, 520, 520), (1450, 560, 300, 360)], op=0.75)
shot("S4a", 70.0, 84.0, clock_cu, """camera(lerp(1.0,1.15,clamp(lt/14)), 1100, 520);
 const tw = (Math.floor(t*2)%2)? 6 : 0; $('sec').setAttribute('transform',`rotate(${102+tw} 960 470)`);""")

cabin_reg = ('<g id="reg" opacity="0"><rect x="280" y="500" width="100" height="44" fill="#e9e2c8" stroke="#15121c" stroke-width="3"/>'
             '<line x1="330" y1="500" x2="330" y2="544" stroke="#15121c" stroke-width="3"/>'
             + "".join(f'<line x1="{288 + (k%2)*48}" y1="{510+(k//2)*9}" x2="{322 + (k%2)*48}" y2="{510+(k//2)*9}" stroke="#5a4a3a" stroke-width="2"/>' for k in range(8)) + '</g>')
shot("S4b", 84.0, 98.0, plat_bg(extra=cabin_reg, holes=[(330, 500, 300, 260), (1060, 260, 400, 400)]),
     """const u=ease(clamp(lt/14)); camera(lerp(1.8,3.6,u), lerp(240,330,u), lerp(520,500,u), 0,0);
 $('reg').setAttribute('opacity', (fl>0||t>92.6)?1:0); $('dark').setAttribute('opacity', fl>0?0.2:1);""", flashmul=0.6)

REG_HTML = """<div class="ov" style="left:360px;top:110px;width:1200px;height:860px;background:#e9e2c8;border:6px solid #15121c;border-radius:10px;
 box-shadow:0 0 0 2000px rgba(0,0,0,0.0);font-family:KalamL,Kalam;color:#2a2030;transform:rotate(-1.5deg)">
 <div style="text-align:center;font-size:44px;font-weight:700;margin-top:18px;color:#7a0f1f">प्लेटफ़ॉर्म नं. 0 · यात्री रजिस्टर</div>
 <table style="width:1100px;margin:18px auto;border-collapse:collapse;font-size:38px">
 <tr style="border-bottom:4px solid #2a2030"><th style="text-align:left">नाम</th><th>समय</th><th>लौटा?</th></tr>
 <tr><td>सुरेश यादव</td><td>1:17</td><td style="color:#a1253d;text-align:center">नहीं</td></tr>
 <tr><td>मीना</td><td>1:17</td><td style="color:#a1253d;text-align:center">नहीं</td></tr>
 <tr><td>प्रकाश</td><td>1:17</td><td style="color:#2f7a4a;text-align:center">लौटा ✓</td></tr>
 <tr><td>विकी शर्मा</td><td>1:17</td><td style="text-align:center">____</td></tr>
 <tr id="lastrow"><td style="color:#0d0a14">रोहन मेह<span id="ink">—</span></td><td>1:17</td><td style="text-align:center">____</td></tr>
 </table><div id="drip" style="position:absolute;left:300px;top:640px;width:8px;height:0;background:#0d0a14;border-radius:4px"></div></div>"""
shot("S4c", 98.0, 107.0, '<rect width="1920" height="1080" fill="#0a0c14"/>', """camera(lerp(1.0,1.25,ease(clamp(lt/9))), lerp(960,700,clamp(lt/9)), lerp(540,640,clamp(lt/9)));
 document.getElementById('drip').style.height = (clamp((t-101)/5)*120)+'px';""",
     html=REG_HTML + '<svg width="1920" height="1080" style="position:absolute;left:0;top:0">' + darkness([(800, 600, 700, 500)], op=0.55) + '</svg>', rain=False)

# 5 BOARD ---------------------------------------------------------------------------------------
nsvg, nhtml = sets.notice()
nhtml = nhtml.replace('<svg width="420" height="130"', '<svg id="bag" width="420" height="130"')
dark_top = f'<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{horror.HDEFS}<g id="darkN">{darkness([(900, 520, 560, 520)], op=0.86)}</g></svg>'
NOTICE_SVG = f'<g filter="url(#grade)">{nsvg}</g>'
shot("S5a", 107.0, 120.0, NOTICE_SVG, """// camera reads down the board
 let cy = t<109.4? lerp(380,380,0) : t<117.4? lerp(380,520,clamp((t-109.4)/8)) : lerp(520,760,clamp((t-117.4)/2.6));
 let z = t<117.4? 1.25 : lerp(1.25,1.9,ease(clamp((t-117.4)/2.6)));
 camera(z, 960, cy);""", html=nhtml + dark_top, rain=False)

vlog = plat_bg(extra=actor("vi", {"g": vicky("grin")}, 1000, 800, 0.62) + actor("ro", {"w": rohan("worried"), "b": rohan("blink")}, 640, 800, 0.62),
               holes=[(1060, 260, 560, 520), (1000, 520, 330, 380), (1845, 340, 90, 90)], after=glow(1180, 300, 200, "#fffbe0", 0.35))
shot("S5b", 120.0, 128.0, vlog, """camera(lerp(1.15,1.3,clamp(lt/8)), 860, 520); tf('vi',1000,800-Math.abs(Math.sin(t*5))*6,0.62); show('ro', blinkAt(t,[124.2])?'b':'w');""", flick=True)

# 6 VICKY ---------------------------------------------------------------------------------------
v_cast = (actor("ro", {"w": rohan("worried"), "s": rohan("shout")}, 560, 800, 0.62)
          + actor("vi", {"g": vicky("grin"), "w": vicky("worried"), "f": vicky("fakegrin", VICKY_FAKE, light=False)}, 900, 800, 0.62)
          + f'<g transform="translate(1500,792) scale(0.52)">{nakalchi()}</g>')
v_after = eyes(1500, 445, 0.7) + '<g id="ring">' + glow(1046, 260, 160, "#fffbe0", 0.35) + '</g>'
shot("S6a", 128.0, 146.0, plat_bg(extra=v_cast, holes=[(1060, 260, 560, 520), (760, 560, 420, 380), (1845, 340, 90, 90), (1500, 600, 220, 300)], after=v_after),
     """// k1 call, Rohan shouts, Vicky walks into the fog to the bench, lightning, gone
 show('ro', t>134.6&&t<136.8 ? 's' : 'w'); show('vi', t<137 ? 'g' : 'w');
 const wk = clamp((t-138.0)/5.0); const vx = lerp(900,1450,wk); tf('vi', vx, 800-(wk>0&&wk<1? Math.abs(Math.sin(t*6))*8:0), lerp(0.62,0.5,wk));
 $('vi').setAttribute('opacity', t<143.0 ? 1 - clamp((t-141.5)/1.5)*0.7 : 0);
 $('ring').setAttribute('transform',`translate(${(vx-900)*0.62},0)`); $('ring').setAttribute('opacity', t<143?1:0);
 camera(lerp(1.0,1.1,clamp(lt/18)), lerp(860,1100,clamp((t-137)/6)), 540, 0, 0);""", flick=True, flashmul=1.0)

shot("S6c", 146.0, 152.0, plat_bg(extra=actor("vi", {"f": vicky("fakegrin", VICKY_FAKE, light=False)}, 1500, 800, 0.62) + actor("ro", {"s": rohan("scared")}, 640, 800, 0.62),
     holes=[(1060, 260, 560, 520), (1100, 560, 520, 400)]),
     """const wk=clamp((t-146.0)/5.6); tf('vi', lerp(1500,700,wk), 800-Math.abs(Math.sin(t*4.2))*6, 0.62);
 camera(1.15, lerp(1300,900,wk), 520);""", flick=True)

phone_rec = ('<g filter="url(#grade)">' + sets.vgrad("#151a2c", "#0b0e18")
             + '<ellipse cx="960" cy="640" rx="760" ry="240" fill="#2a3456" opacity="0.8"/>'
             + '<g transform="translate(960,560) rotate(-8)"><rect x="-300" y="-430" width="600" height="860" rx="60" fill="#14161e" stroke="#15121c" stroke-width="12"/>'
             + '<clipPath id="scrc"><rect x="-276" y="-404" width="552" height="808" rx="40"/></clipPath><g clip-path="url(#scrc)">'
             + '<rect x="-276" y="-404" width="552" height="808" fill="#0d1222"/>'
             + f'<g transform="translate(-60,330) scale(0.62)">{nakalchi()}</g><g transform="translate(140,330) scale(0.62)">{nakalchi()}</g>'
             + f'<g id="vrec" transform="translate(40,360) scale(0.6)">{vicky("scared", light=False)}</g>'
             + '<rect x="-276" y="200" width="552" height="40" fill="#5a3a22" stroke="#15121c" stroke-width="4"/>'
             + '<rect x="-276" y="-404" width="552" height="808" fill="#7fa0ff" opacity="0.08"/></g>'
             + '<circle cx="-230" cy="-360" r="12" fill="#ff2a3a"/><text x="-206" y="-350" font-family="KalamL,Kalam" font-weight="700" font-size="30" fill="#ff2a3a">REC · LIVE</text>'
             + '<text x="200" y="-350" font-family="KalamL,Kalam" font-size="26" fill="#eef4ff">1:17</text></g></g>'
             + darkness([(960, 520, 520, 560)], op=0.7))
shot("S6d", 152.0, 158.0, phone_rec, """camera(lerp(1.0,1.35,ease(clamp(lt/6))), 990, lerp(560,600,clamp(lt/6)));
 const sh=(noise(t,8)-0.5)*6; $('vrec').setAttribute('transform',`translate(${40+sh},${360+sh}) scale(0.6)`);""")

shot("S6e", 158.0, 171.0, cu_scene({"o": "scared", "b": "blinkS"}), """camera(lerp(1.0,1.18,ease(clamp(lt/13))), 820, 520); show('rcu', blinkAt(t,[161.3,166.8])?'b':'o');""", flashmul=0.25)

# 7 TT ------------------------------------------------------------------------------------------
tt_far = plat_bg(extra=f'<g id="ttg" transform="translate(1700,800) scale(0.3)">{tt()}</g>' + actor("ro", {"s": rohan("scared")}, 560, 800, 0.62),
                 holes=[(1060, 260, 560, 520), (560, 560, 260, 360)], after='<g id="lant"></g>')
shot("S7a", 171.0, 178.0, tt_far, """const u=clamp(lt/7); tf('ttg', lerp(1750,1000,u), 800, lerp(0.3,0.62,u));
 camera(lerp(1.0,1.15,u), lerp(960,860,u), 540); $('lant').innerHTML = `<ellipse cx="${lerp(1750,1000,u)+lerp(62,128,u)}" cy="${800-lerp(110,230,u)}" rx="${lerp(60,140,u)}" ry="${lerp(60,140,u)}" fill="url(#lantern)"/>`;""", flick=True)

tts, _ = raw(horror.h_tt)
tts = tts.replace('<g transform="translate(640,640) rotate(-38)">', '<g id="tkt"><g transform="translate(640,640) rotate(-38)">', 1)
tts = tts.replace("s += hand(612, 668", "")
tts = re.sub(r'(टिकट · ₹ 185</text>.*?देहरादून</text></g>)', r'\1</g>', tts, count=1, flags=re.S)
shot("S7b", 178.0, 198.0, tts, """let tilt = t>193.6&&t<195.6 ? -ease(clamp((t-193.6)/1.4))*120 : 0;   // he almost looks up...
 if(t>195.6&&t<195.9) tilt = -120*(1-clamp((t-195.6)/0.3));          // ...and snaps back down
 camera(lerp(1.0,1.08,clamp(lt/20)), 980, 600+tilt, (noise(t,9)-0.5)*3, 0);
 const up = clamp((t-196.0)/1.4); $('tkt').setAttribute('transform',`translate(${up*60},${-up*120}) rotate(${up*10} 640 640)`);""", flashmul=1.0)

shot("S7c", 198.0, 203.0, plat_bg(extra=f'<g id="ttg" transform="translate(1000,800) scale(0.62)">{tt()}</g>' + actor("ro", {"s": rohan("scared")}, 560, 800, 0.62),
     holes=[(1060, 260, 560, 520), (560, 560, 260, 360)], after='<g id="lant"></g>'),
     """const u=clamp(lt/5); tf('ttg', lerp(1000,1780,u), 800, lerp(0.62,0.3,u)); $('ttg').setAttribute('opacity',1-u*0.7);
 $('lant').innerHTML = `<ellipse cx="${lerp(1128,1780+62,u)}" cy="${lerp(570,690,u)}" rx="${lerp(140,60,u)}" ry="${lerp(140,60,u)}" fill="url(#lantern)"/>`; camera(1.1,900,540);""", flick=True)

# 8 MUMMY BENCH ---------------------------------------------------------------------------------
mouth_hand = f'<g id="mh" transform="translate(800,1060) rotate(170) scale(4.2)">{hand(0, 0, ROHAN["skin"], ROHAN["skinS"], 1)}</g>'
bench_m = plat_bg(extra=f'<g id="bm" opacity="0"><g transform="translate(1495,760) scale(0.5)">{mummy("blank", MUMMY_BENCH)}</g></g>'
                  + actor("ro", {"c": rohan("cry")}, 400, 800, 0.62), holes=[(1060, 260, 560, 520), (700, 560, 300, 360)])
shot("S8a", 203.0, 216.0, bench_m, """const wk=clamp((t-203)/13); tf('ro', lerp(380,980,wk), 800-Math.abs(Math.sin(t*4))*6, 0.62);
 $('bm').setAttribute('opacity', (fl>0 || (t>213.0&&t<213.8))?1:0); $('dark').setAttribute('opacity', fl>0?0.25:1);
 camera(1.2, lerp(560,1200,clamp((t-210)/3.0)), 520, 0,0);""", flick=True)
shot("S8c", 216.0, 226.0, cu_scene({"c": "cry"}, extra_after=mouth_hand), """camera(lerp(1.0,1.15,clamp(lt/10)), 820, 520, (noise(t,4)-0.5)*4, 0);
 $('mh').setAttribute('transform',`translate(800,${1060+Math.sin(t*9)*4}) rotate(170) scale(4.2)`);""", flashmul=0.25)

# 9 THE 1:17 TRAIN ------------------------------------------------------------------------------
shot("S9a", 226.0, 233.0, plat_bg(holes=[(1060, 260, 560, 520)], after='<g id="hl"></g>'),
     """const u=clamp(lt/7); $('hl').innerHTML=`<ellipse cx="${lerp(-200,300,u)}" cy="560" rx="${lerp(60,900,u*u)}" ry="${lerp(60,600,u*u)}" fill="url(#hlg)"/>`;
 const sh = (noise(t,10)-0.5)*u*20; camera(1.05, 900, 540, sh, sh*0.5);""")
trs, _ = raw(horror.h_train)
trs = trs.replace("<g filter=\"url(#grade)\">", "<g filter=\"url(#grade)\">", 1)
train_cast = actor("ro", {"s": rohan("scared"), "b": rohan("blinkS")}, 1000, 1050, 0.6)
trs = trs.replace("</g>" + '<mask', train_cast + "</g><mask", 1) if ("</g><mask" in trs) else trs + train_cast
shot("S9b", 233.0, 256.0, trs, """// pan from the lit coaches to 00/01, Rohan runs to 00 and climbs in
 let cx = t<240 ? lerp(600,700,clamp((t-233)/7)) : t<247 ? lerp(700,1400,ease(clamp((t-240)/7))) : 1420;
 let z = t<247 ? 1.15 : lerp(1.15,1.6,ease(clamp((t-247)/4)));
 const settle = t<235 ? (noise(t,11)-0.5)*14*(235-t)/2 : 0;
 camera(z, cx, lerp(520,560,clamp((t-247)/4)), settle, 0);
 const run = clamp((t-248)/4.5); tf('ro', lerp(1000,1420,run), 1050-(run>0&&run<1?Math.abs(Math.sin(t*9))*14:0) - clamp((t-253.2)/1.6)*90, 0.6);
 $('ro').setAttribute('opacity', t<254.6?1:1-clamp((t-254.6)/0.8));""", rain=True)

grab = cu_scene({"s": "scared"}) + ('<g id="hands">' + "".join(
    f'<g transform="translate({x},0) scale({s},1)"><path d="M0,-200 C10,120 30,220 60,330" stroke="#15121c" stroke-width="40" fill="none" stroke-linecap="round"/>'
    f'<path d="M0,-200 C10,120 30,220 60,330" stroke="#20222c" stroke-width="30" fill="none" stroke-linecap="round"/>'
    + "".join(f'<path d="M{50+k*14},330 C{70+k*14},380 {80+k*14},420 {70+k*16},470" stroke="#15121c" stroke-width="16" fill="none" stroke-linecap="round"/>'
              f'<path d="M{50+k*14},330 C{70+k*14},380 {80+k*14},420 {70+k*16},470" stroke="#9a9ca6" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(4))
    + '</g>' for x, s in ((470, 1), (1090, -1))) + '</g>')
shot("S9c", 256.0, 264.0, grab, """const d = clamp((t-257.6)/1.4); $('hands').setAttribute('transform',`translate(0,${lerp(-520,200,ease(d))})`);
 camera(lerp(1.05,1.2,clamp(lt/4)), 820, 520, t>259&&t<260.5?(noise(t,12)-0.5)*18:0, 0);
 $('blk').setAttribute('opacity', t>260.5 && t<262.2 ? 1 : (t>=262.2? 1-clamp((t-262.2)/0.6)*0.4 : 0));
 show('rcu','s');""", html='<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><rect id="blk" width="1920" height="1080" fill="#000" opacity="0"/></svg>', flashmul=0.25)

# 10 MORNING ------------------------------------------------------------------------------------
morn, _ = sets.morning()
shot("S10a", 264.0, 275.0, morn + actor("ro", {"c": rohan("cold", ROHAN_COLD), "r": rohan("relief")}, 960, 1060, 0.6),
     """camera(lerp(1.0,1.12,clamp(lt/11)), 960, 560); show('ro', t<268?'r':'c');""", rain=False, vig=0.55, flashmul=0)
tunnel = morn + ('<g id="tun" opacity="0"><rect x="160" y="230" width="420" height="330" rx="26" fill="#05060a" stroke="#15121c" stroke-width="7"/>'
                 f'<clipPath id="wcl"><rect x="160" y="230" width="420" height="330" rx="26"/></clipPath><g clip-path="url(#wcl)" opacity="0.85">'
                 f'<g transform="translate(370,1160) scale(1.05)">{rohan("shout")}</g>'
                 '<g id="bang">' + "".join(f'<g transform="translate({x},420) scale(0.9)"><path d="M0,40 C-10,10 0,-20 10,-30 L12,10 L20,-40 L24,8 L32,-38 L34,10 L44,-30 L42,20 C46,40 30,60 10,60 C0,60 0,50 0,40Z" fill="#c98a5e" stroke="#15121c" stroke-width="4"/></g>' for x in (230, 470)) + '</g>'
                 '<rect x="160" y="230" width="420" height="330" fill="#7fa0ff" opacity="0.12"/></g></g>') + \
    actor("ro", {"c": rohan("cold", ROHAN_COLD)}, 960, 1060, 0.6)
shot("S10b", 275.0, 287.0, tunnel, """const inT = t>277.5&&t<284.5; $('tun').setAttribute('opacity', inT?1:0);
 $('bang').setAttribute('transform',`translate(0,${Math.abs(Math.sin(t*7))*-14})`);
 camera(inT? lerp(1.0,1.9,ease(clamp((t-277.5)/2))) : 1.05, inT? lerp(960,420,ease(clamp((t-277.5)/2))) : 960, inT? lerp(560,420,ease(clamp((t-277.5)/2))) : 560);
 $('tdark').setAttribute('opacity', inT? 0.75 : 0);""", html='<svg width="1920" height="1080" style="position:absolute;left:0;top:0;pointer-events:none"><rect id="tdark" width="1920" height="1080" fill="#000" opacity="0"/></svg>',
     rain=False, vig=0.6, flashmul=0)

# 11 HOME ---------------------------------------------------------------------------------------
home, _ = sets.home()
home_cast = (actor("mu", {"w": mummy("warm"), "p": mummy("worried")}, 1250, 1020, 0.6) + actor("ro", {"c": rohan("cold", ROHAN_COLD)}, 300, 1030, 0.6)
             + actor("br", {"g": bruno("growl"), "h": bruno("happy")}, 1700, 1030, 0.55))
shot("S11a", 287.0, 305.0, home + home_cast, """const inn = clamp((t-287.5)/3); tf('ro', lerp(260,640,inn), 1030-(inn>0&&inn<1?Math.abs(Math.sin(t*6))*8:0), 0.6);
 const hug = clamp((t-288.4)/1.6); tf('mu', lerp(1250,820,hug)+(t>292? lerp(0,430,clamp((t-292)/2)):0), 1020, 0.6);
 show('mu', t>296 ? 'p' : 'w'); tf('br', 1700 + (t>289.5? Math.sin(t*20)*3 : 0), 1030, 0.55);
 camera(t<293? 1.0 : lerp(1.0,1.35,ease(clamp((t-293)/3))), t<293? 960 : lerp(960,900,clamp((t-293)/3)), t<293? 540 : 600);""", rain=False, vig=0.5, flashmul=0)

# 12 REVEAL -------------------------------------------------------------------------------------
shot("S12a", 305.0, 314.0, plat_bg(holes=[(1060, 260, 560, 520), (1845, 340, 90, 90)]), "camera(lerp(1.0,1.4,ease(clamp(lt/9))), lerp(960,1060,clamp(lt/9)), lerp(540,500,clamp(lt/9)));", flick=True)
shot("S12b", 314.0, 328.0, NOTICE_SVG, """camera(lerp(1.6,1.9,clamp(lt/14)), 960, 760, t>317.8&&t<318.6?(noise(t,13)-0.5)*10:0, 0);
 const g = clamp((t-318.0)/1.6); document.getElementById('bag').style.transform=`translate(${g*900}px,${-g*260}px) rotate(${g*70}deg)`;
 document.getElementById('bag').style.opacity = 1-clamp((t-319.0)/0.8);
 const lf = clamp((t-318.4)/1.2); const leaf = document.querySelector('#bag').previousElementSibling; """, html=nhtml + dark_top, rain=True)
last_coach = ('<g id="lc"><rect x="900" y="380" width="760" height="430" fill="#17191f" stroke="#15121c" stroke-width="6"/>'
              + "".join(f'<rect x="{930+k*170}" y="440" width="120" height="120" rx="10" fill="#0a0b10" stroke="#15121c" stroke-width="5"/>' for k in range(4))
              + '<text x="1280" y="700" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="110" fill="#e9ece6" opacity="0.7">00</text></g>')
shot("S12c", 328.0, 341.0, plat_bg(extra=last_coach + actor("ro", {"c": rohan("cry"), "s": rohan("shout")}, 760, 800, 0.62), holes=[(1060, 260, 560, 520), (900, 560, 520, 400)]),
     """const go = clamp((t-329)/9); $('lc').setAttribute('transform',`translate(${ease(go)*1500},0)`);
 const run = clamp((t-329.5)/6); tf('ro', lerp(760,1500,run*0.7), 800-(run<1?Math.abs(Math.sin(t*8))*12:0), 0.62);
 show('ro', t<336?'s':'c'); camera(1.1, lerp(1000,1300,clamp((t-329)/8)), 540, 0,0);""", flick=True)

# 13 LOOP ---------------------------------------------------------------------------------------
loop = plat_bg(extra=actor("ni", {"w": nisha("worried")}, 300, 800, 0.62)
               + f'<g transform="translate(1440,792) scale(0.5)">{nakalchi()}</g><g transform="translate(1580,792) scale(0.5)">{nakalchi()}</g>'
               + actor("rt", {"f": rohan("blank" if "blank" in EXPR else "neutral", ROHAN_TRAP), "o": rohan("scared", ROHAN_TRAP)}, 1505, 790, 0.5),
               holes=[(1060, 260, 560, 520), (380, 560, 300, 380), (1505, 560, 240, 320)])
shot("S13", 341.0, 356.0, loop, """const u=clamp(lt/15); camera(t<347? 1.1 : lerp(1.1,2.0,ease(clamp((t-347)/3))), t<347? lerp(500,700,u) : lerp(700,1505,ease(clamp((t-347)/3))), t<347? 540 : lerp(540,470,clamp((t-347)/3)));
 const talk = t>349 && t<353.1 && (Math.floor(t*7)%2==0); show('rt', talk?'o':'f');""", flick=True)

# 14 END ----------------------------------------------------------------------------------------
END_HTML = """<div class="ov" style="left:0;top:330px;width:1920px;text-align:center;font-family:KalamL,Kalam">
 <div style="font-size:92px;font-weight:700;color:#e9ece6">तुम्हारी नज़र <span style="color:#ff2a3a">'01'</span> पर पड़ी थी?</div>
 <div style="font-size:70px;font-weight:700;color:#ffd24a;margin-top:10px">कमेंट में लिखो <span style="color:#ff2a3a">'00'</span> 👇</div>
 <div id="sub2" style="font-size:44px;color:#aab3d6;margin-top:60px">Subscribe &amp; Follow करो · @pannapalatkahani</div></div>"""
shot("S14", 356.0, 369.0, '<rect width="1920" height="1080" fill="#040509"/>', "camera(1,960,540);", html=END_HTML, rain=False, flashmul=0)

# ================================================================================================ EXTRA SCENES (design times 1000+)
# Jayant 4 Dec ("jesa tume thek lage kro"): all four additions -> ~8 min. They are spliced in by SEGMENTS below.
VO += [("nf1", 1000.6), ("tw1", 1018.0), ("nf2", 1036.0),
       ("v6", 1100.5), ("v7", 1107.0), ("v8", 1112.6), ("nv2", 1118.0),
       ("t2", 1200.6), ("nt1", 1202.4), ("nt2", 1208.6),
       ("nh1", 1300.6), ("mh1", 1307.0), ("rh1", 1313.0), ("nh2", 1319.4)]
TEXT.update({
    "nf1": "<y>उन्नीस सौ सत्तासी</y>। उसी स्टेशन पर स्टेशन मास्टर तिवारी की ड्यूटी थी।|एक रात उनके सामने <r>चौदह लोग</r> उतरे…|और सुबह <r>सिर्फ़ तीन</r> लौटे।",
    "tw1": "तिवारी: जो भी यहाँ उतरे… वो <y>ये नियम</y> पढ़ ले।|किसी एक को भी बचा सकूँ… तो बहुत है।",
    "nf2": "उस रात के बाद… तिवारी जी भी <r>कभी घर नहीं लौटे</r>।",
    "v6": "विकी: हैलो दोस्तों! <r>लाइव</r> आ गए हैं… प्लेटफ़ॉर्म नंबर ज़ीरो से!|देखो, कोई नहीं है यहाँ।",
    "v7": "विकी: लोग लिख रहे हैं… <r>'भाई पीछे देख'</r>…|अरे यार, पीछे कुछ नहीं है!",
    "nv1": "पर कमेंट्स रुक ही नहीं रहे थे…|और हर कमेंट में <r>एक ही बात</r> थी।",
    "v8": "विकी: एक मिनट… यहाँ तो <r>नेटवर्क ही नहीं है</r>…|फिर ये लाइव देख कौन रहा है?",
    "nv2": "और कमेंट करने वालों के नाम…|वही थे, जो उस <r>रजिस्टर</r> में लिखे थे।",
    "t2": "TT: <r>नाम…?</r>",
    "nt1": "नियम में <y>ये सवाल नहीं था</y>।|मेरा मुँह अपने आप खुलने लगा…",
    "nt2": "फिर मुझे रजिस्टर याद आया… <r>मेरा आधा लिखा नाम</r>।|मैंने होंठ दबा लिए… और चुप रहा।",
    "nh1": "उस रात घर में सब सो गए… सिवाय <y>ब्रूनो</y> के।",
    "mh1": "मम्मी: रोहन…? इतनी रात को अंधेरे में क्या कर रहा है, बेटा?",
    "rh1": "रोहन: कुछ नहीं, मम्मी… बस <r>ख़ुद को देख रहा था</r>।",
    "nh2": "आईने में मेरी परछाईं… एक पल… <r>देर से मुड़ी</r>।",
})
CARDS += [(1000.8, 1006.0, "FLASHBACK · 1987 · स्टेशन मास्टर आर. के. तिवारी", "#ffd24a"),
          (1100.4, 1104.5, "● LIVE · विकी · No Service?!", "#ff4a5a"),
          (1200.5, 1203.5, "ये नियम में नहीं था…", "#ff4a5a"),
          (1300.5, 1305.0, "उसी रात · घर, देहरादून · 2:40 AM", "#7f95c0")]
LIGHTNING += [1009.0, 1022.5]

SEPIA = '<defs><filter id="sepia"><feColorMatrix type="matrix" values="0.393 0.769 0.189 0 0  0.349 0.686 0.168 0 0  0.272 0.534 0.131 0 0  0 0 0 1 0"/></filter>' \
        '<filter id="silh"><feColorMatrix type="matrix" values="0.08 0 0 0 0.02  0 0.08 0 0 0.025  0 0 0.1 0 0.05  0 0 0 1 0"/></filter></defs>'
TIWARI = dict(ROHAN, skin="#b9875e", skinS="#946646", hair="#7a7a86", hairS="#a8a8b4", brow="#9a9aa6", stubble=False,
              jacket="#22252f", jacketS="#15171f", jacketL="#3a3f55", tee="#e8e6e0", bag="#22252f", bagS="#15171f",
              jeans="#2a2d38", jeansS="#1e2029", shoe="#1a1a20", shoeStripe="#1a1a20")
def tiwari(expr="worried"):
    over = ('<g transform="translate(0,-668)">' + cast.cap_tt()
            + '<path d="M-34,46 C-16,34 16,34 34,46 C20,54 8,52 0,46 C-8,52 -20,54 -34,46Z" fill="#c9c9d2" stroke="#15121c" stroke-width="3"/>'
            + "".join(f'<circle cx="{34*s}" cy="-2" r="25" fill="none" stroke="#3a2a1a" stroke-width="4"/>' for s in (-1, 1))
            + line("M-9,-4 C-4,-8 4,-8 9,-4", 4, "#3a2a1a") + "</g>")
    return rohan(expr, TIWARI) + over

# F1: 1987, fourteen passengers step down, eleven fade away
pas = ""
r_ = random.Random(87)
for k in range(14):
    x = 300 + k * 105 + r_.uniform(-20, 20); hgt = r_.uniform(0.85, 1.1); col = r_.choice(["#5a4a3a", "#4a4a5a", "#6a5a4a", "#3a3a4a"])
    pas += (f'<g id="p{k}" transform="translate({x:.0f},800) scale({hgt:.2f})"><ellipse cx="0" cy="4" rx="36" ry="8" fill="#000" opacity="0.4"/>'
            f'<rect x="-26" y="-210" width="52" height="210" rx="22" fill="{col}" stroke="#15121c" stroke-width="4"/>'
            f'<circle cx="0" cy="-236" r="24" fill="{col}" stroke="#15121c" stroke-width="4"/></g>')
cover_notice = '<rect x="1000" y="425" width="120" height="150" fill="#6a7388"/>'
f1 = f'<g filter="url(#sepia)">{plat_bg(extra=cover_notice + pas, holes=[(1060, 260, 700, 600), (900, 620, 900, 300)], eye_pairs=False, posters=False)}</g>'
shot("F1", 1000.0, 1016.0, f1, """const gone=[0,1,2,4,5,7,8,9,11,12,13]; gone.forEach((k,i)=>{ const a=1006.0+i*0.62; $('p'+k).setAttribute('opacity', t<a?1:Math.max(0,1-(t-a)/0.35)); });
 camera(lerp(1.0,1.12,clamp(lt/16)), 960, 560);""", flick=True)

# F2: inside the cabin, Tiwari writes the rules by lantern light
cabin_in = (sets.vgrad("#2a3a34", "#1a241f") + '<rect x="0" y="760" width="1920" height="320" fill="#3a2a1e"/>'
            + '<rect x="1240" y="170" width="480" height="380" rx="12" fill="#0b0f1c" stroke="#15121c" stroke-width="10"/>'
            + '<line x1="1480" y1="170" x2="1480" y2="550" stroke="#15121c" stroke-width="8"/><line x1="1240" y1="360" x2="1720" y2="360" stroke="#15121c" stroke-width="8"/>'
            + '<g transform="translate(250,170)"><rect width="180" height="240" fill="#d8cfa8" stroke="#15121c" stroke-width="4"/>'
            + '<text x="90" y="40" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="24" fill="#5a2a1a">समय सारणी</text>'
            + "".join(f'<line x1="20" y1="{70+k*24}" x2="160" y2="{70+k*24}" stroke="#7a6a4a" stroke-width="3"/>' for k in range(7)) + '</g>'
            + '<text x="360" y="520" font-family="KalamL,Kalam" font-weight="700" font-size="40" fill="#c8b890">1987</text>')
cabin_desk = (shaded("M300,700 L1620,700 L1660,780 L260,780 Z", "#6b4a2e", "#4e341f", sw=6) + '<rect x="300" y="780" width="1320" height="300" fill="#4e341f" stroke="#15121c" stroke-width="6"/>'
              + '<g transform="translate(980,700) rotate(-4)"><rect x="-200" y="-24" width="400" height="30" fill="#f4e08a" stroke="#15121c" stroke-width="4"/></g>')
lantern_d = ('<g id="lan" transform="translate(1380,640)"><circle cx="0" cy="0" r="260" fill="url(#lantern)"/>'
             '<rect x="-30" y="-40" width="60" height="90" rx="8" fill="#ffd24a" stroke="#15121c" stroke-width="5"/><path d="M0,-20 C-12,4 -8,26 0,30 C8,26 12,4 0,-20Z" fill="#ff7a1a"/>'
             '<rect x="-36" y="48" width="72" height="12" rx="4" fill="#2b2b33" stroke="#15121c" stroke-width="3"/><path d="M-20,-40 C-20,-74 20,-74 20,-40" fill="none" stroke="#2b2b33" stroke-width="5"/></g>')
paper = ('<g id="paper" transform="translate(1010,590) rotate(-3)"><rect x="-260" y="-150" width="520" height="300" fill="#f4e08a" stroke="#15121c" stroke-width="5"/>'
         '<text x="0" y="-100" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="34" fill="#15121c">सूचना</text>'
         '<clipPath id="wclip"><rect id="wrect" x="-240" y="-80" width="0" height="230"/></clipPath><g clip-path="url(#wclip)" font-family="KalamL,Kalam" font-size="25" fill="#2a2030">'
         '<text x="-240" y="-50">नियम 1: TT का चेहरा मत देखना…</text><text x="-240" y="-10">नियम 2: बेंच से बात मत करना…</text>'
         '<text x="-240" y="30">नियम 3: लाइट बंद वाला डिब्बा…</text><text x="-240" y="80" fill="#a1253d">नोट: सिर्फ़ कोच नंबर 01 में — 00 में कभी नहीं।</text></g></g>')
tiw = actor("tw", {"w": tiwari("worried"), "b": tiwari("blink")}, 500, 1335, 1.25)
pen = '<g id="pen"><line x1="0" y1="0" x2="40" y2="-90" stroke="#15121c" stroke-width="12" stroke-linecap="round"/><line x1="0" y1="0" x2="40" y2="-90" stroke="#a1253d" stroke-width="6" stroke-linecap="round"/></g>'
f2 = (f'<g filter="url(#sepia)">{cabin_in}{tiw}{cabin_desk}{paper}{pen}{lantern_d}</g>'
      + darkness([(1100, 620, 760, 520)], op=0.72))
shot("F2", 1016.0, 1034.0, f2, """const w=clamp((t-1017.0)/14); $('wrect').setAttribute('width', w*500);
 const px = 1010-240 + (w*4%1)*480, py = 590-50 + Math.floor(w*4)*42; $('pen').setAttribute('transform',`translate(${px+Math.sin(t*20)*4},${py})`);
 show('tw', blinkAt(t,[1020.2,1027.6])?'b':'w'); $('lan').setAttribute('transform',`translate(1380,640) rotate(${Math.sin(t*1.3)*2})`);
 camera(lerp(1.0,1.18,clamp(lt/18)), lerp(960,900,clamp(lt/18)), 560);""", rain=True)
f3 = (f'<g filter="url(#sepia)">{cabin_in}{cabin_desk}'
      '<g transform="translate(980,560) rotate(-3)"><rect x="-260" y="-150" width="520" height="300" fill="#f4e08a" stroke="#15121c" stroke-width="5"/>'
      '<text x="0" y="-100" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="34" fill="#15121c">सूचना</text></g>'
      f'{lantern_d}</g>' + darkness([(1100, 620, 760, 520)], op=0.78))
shot("F3", 1034.0, 1044.0, f3, """$('lan').setAttribute('transform',`translate(1380,640) rotate(${Math.sin(t*3.2)*16*Math.max(0,1-(t-1034)/10)})`);
 camera(lerp(1.0,1.1,clamp(lt/10)), 1100, 560);""", rain=True)

# V1: Vicky's live stream, comments flood in, something gets closer behind him
live = (sets.vgrad("#05060c", "#0a0d18")
        + '<g transform="translate(960,540)"><rect x="-300" y="-520" width="600" height="1040" rx="60" fill="#14161e" stroke="#15121c" stroke-width="12"/>'
        + '<clipPath id="lcl"><rect x="-280" y="-500" width="560" height="1000" rx="42"/></clipPath><g clip-path="url(#lcl)">'
        + f'<g transform="translate(-960,-540)">{cu_bg(dim=0.35)}</g>'
        + f'<g id="behind" transform="translate(150,300) scale(0.4)">{nakalchi()}</g>'
        + f'<g transform="translate(-20,980) scale(1.5)">{vicky("grin", light=True)}</g>'
        + '<rect x="-280" y="-500" width="560" height="1000" fill="#fffbe0" opacity="0.06"/></g>'
        + '<rect x="-250" y="-470" width="110" height="44" rx="8" fill="#ff2a3a"/><text x="-195" y="-438" text-anchor="middle" font-family="KalamL,Kalam" font-weight="700" font-size="28" fill="#fff">LIVE</text>'
        + '<text id="viewers" x="-120" y="-438" font-family="KalamL,Kalam" font-weight="700" font-size="28" fill="#fff">👁 2</text>'
        + '<text x="250" y="-438" text-anchor="end" font-family="KalamL,Kalam" font-weight="700" font-size="24" fill="#ff5d6a">No Service ✕</text></g>')
COMMENTS = [(1102.0, "suresh_yadav", "bhai kahan hai ye 🙂"), (1103.5, "meena", "aaja… yahin baith ja"), (1105.0, "prakash", "bhai peeche dekh 😨"),
            (1106.2, "suresh_yadav", "PEECHE DEKH"), (1107.6, "meena", "bench pe koi baitha hai"), (1109.0, "prakash", "uske honth nahi hil rahe"),
            (1110.4, "tiwari_sm_1987", "niyam padho!! bhaag jao"), (1111.6, "meena", "wo paas aa raha hai"), (1113.4, "suresh_yadav", "network nahi chahiye 🙂"),
            (1114.6, "prakash", "hum toh yahin hain"), (1115.8, "meena", "peeche peeche peeche"), (1118.4, "rohan_meh", "विकी… इधर आ"),
            (1119.4, "rohan_meh", "विकी… इधर आ"), (1120.2, "rohan_meh", "विकी… इधर आ"), (1120.9, "rohan_meh", "विकी… इधर आ")]
shot("V1", 1100.0, 1125.0, live, """const n = Math.min(14, 2 + Math.floor(clamp((t-1100.5)/9)*12)); $('viewers').textContent = '👁 ' + n;
 const c = clamp((t-1103)/18); $('behind').setAttribute('transform',`translate(${lerp(150,60,c)},${lerp(300,560,c)}) scale(${lerp(0.4,1.25,c*c)})`);
 let h=''; const shown = COM.filter(x=>x[0]<=t).slice(-7);
 for(const [a,u,txt] of shown){ const red = u==='rohan_meh' || /PEECHE|peeche|भाग|bhaag|yahin|nahi chahiye/.test(txt);
   h += `<div style="opacity:${clamp((t-a)/0.25)};margin-top:10px;background:rgba(10,12,20,0.85);padding:8px 18px;border-radius:12px;border-left:6px solid ${red?'#ff2a3a':'#7f95c0'}"><b style="color:#9fb6e0">@${u}</b> <span style="color:${red?'#ff6a74':'#f4f4f0'}">${txt}</span></div>`; }
 document.getElementById('com').innerHTML=h;
 camera(lerp(1.0,1.08,clamp(lt/22)), 960, 540, t>1117? (noise(t,14)-0.5)*10 : 0, 0);""".replace("COM", json.dumps(COMMENTS, ensure_ascii=False)),
     html='<div id="com" class="ov" style="left:1290px;top:180px;width:560px;font-size:30px;font-family:KalamL,Kalam;font-weight:700"></div>', rain=False)

# T1: the TT asks a question that is not in the rules
tts_taken = tts.replace('<g id="tkt">', '<g id="tkt" transform="translate(60,-120) rotate(10 640 640)">', 1)
shot("T1a", 1200.0, 1206.0, tts_taken, "camera(1.1, 980, 560, (noise(t,9)-0.5)*3, 0);", flashmul=1.0)
shot("T1b", 1206.0, 1220.0, cu_scene({"s": "scared", "o": "shout"}, extra_after=mouth_hand.replace('id="mh"', 'id="mh2"')),
     """show('rcu', t<1208.4 && t>1206.6 ? 'o' : 's'); $('mh2').setAttribute('opacity', t>1212.6?1:0);
 $('mh2').setAttribute('transform',`translate(800,${1060+Math.sin(t*9)*4}) rotate(170) scale(4.2)`);
 camera(lerp(1.05,1.3,ease(clamp(lt/14))), 800, lerp(520,560,clamp(lt/14)), (noise(t,15)-0.5)*3, 0);""", flashmul=0.25)

# N1: night at home, Bruno barks, the mirror turns late
mirror = ('<g transform="translate(980,250)"><rect x="-150" y="0" width="300" height="420" rx="140" fill="#5a3a22" stroke="#15121c" stroke-width="8"/>'
          '<clipPath id="mcl"><rect x="-130" y="20" width="260" height="380" rx="124"/></clipPath><rect x="-130" y="20" width="260" height="380" rx="124" fill="#1a2238"/>'
          f'<g clip-path="url(#mcl)"><g id="mface" transform="translate(0,781) scale(0.9)">{rohan("cold", ROHAN_COLD)}</g>'
          f'<g id="mback" style="display:none" transform="translate(0,781) scale(0.9)" filter="url(#silh)">{rohan("neutral")}</g>'
          '<rect x="-130" y="20" width="260" height="380" fill="#9fb6e0" opacity="0.10"/></g></g>')
home_n, _ = sets.home()
night_cast = (actor("brn", {"g": bruno("growl")}, 300, 1030, 0.55)
              + f'<g id="rsil" filter="url(#silh)"><g transform="translate(980,1040) scale(0.62)">{rohan("neutral")}</g></g>'
              + f'<g id="rturn" style="display:none"><g transform="translate(980,1040) scale(0.62)">{rohan("cold", ROHAN_COLD)}</g></g>'
              + actor("mun", {"p": mummy("worried")}, 2100, 1020, 0.6))
n1 = (f'<g filter="url(#grade)">{home_n}{mirror}{night_cast}</g>'
      + '<g id="ndark">' + darkness([(980, 460, 260, 320), (1500, 650, 260, 340), (1690, 380, 220, 220)], op=0.9) + '</g>'
      + '<g id="mlight"></g>' + glow(1690, 380, 260, "#7f95c0", 0.25))
shot("N1", 1300.0, 1328.0, n1, """// Bruno barks at the hallway; Mummy comes with her phone light; the mirror turns late
 tf('brn', 300 + (t<1306? Math.sin(t*22)*3 : 0), 1030, 0.55);
 const mi = clamp((t-1305.5)/2.5); tf('mun', lerp(2100,1500,ease(mi)), 1020, 0.6);
 $('mlight').innerHTML = t>1305.5? `<ellipse cx="${lerp(2100,1500,ease(mi))-40}" cy="660" rx="230" ry="300" fill="url(#under)"/>` : '';
 const turned = t>1317.6; $('rsil').style.display = turned?'none':''; $('rturn').style.display = turned?'':'none';
 const late = t>1318.4; $('mface').style.display = late?'none':''; $('mback').style.display = late?'':'none';
 camera(t<1317? lerp(1.0,1.15,clamp(lt/17)) : lerp(1.15,1.6,ease(clamp((t-1317)/3))), t<1317? 1100 : lerp(1100,980,clamp((t-1317)/3)), t<1317? 560 : lerp(560,480,clamp((t-1317)/3)));""",
     rain=False, vig=0.95, flashmul=0)

SEGMENTS = [(0, 107), (1000, 1044), (107, 128), (1100, 1125), (128, 198), (1200, 1220), (198, 305), (1300, 1328), (305, 369)]

def out_time(td):
    """design time -> output time"""
    acc = 0.0
    for a, b in SEGMENTS:
        if a <= td < b or (td == b and (a, b) == SEGMENTS[-1]):
            return acc + td - a
        acc += b - a
    return None

TOTAL = 369.0

# ------------------------------------------------------------------------------------------------ page template
EXTRA_DEFS = SEPIA + _hook.EXTRA_DEFS + """<defs><radialGradient id="hlg"><stop offset="0" stop-color="#fffbe0" stop-opacity="0.95"/><stop offset="0.4" stop-color="#fff4c0" stop-opacity="0.45"/><stop offset="1" stop-color="#fff4c0" stop-opacity="0"/></radialGradient></defs>"""

JS_CORE = r"""
const $=id=>document.getElementById(id);
const lerp=(a,b,u)=>a+(b-a)*u, clamp=u=>Math.max(0,Math.min(1,u)), ease=u=>u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;
function noise(t,k){const x=Math.sin(t*12.9898+k*78.233)*43758.5453; return x-Math.floor(x);}
function camera(z,cx,cy,shx=0,shy=0,rot=0){ $('cam').style.transform=`translate(${960+shx}px,${540+shy}px) rotate(${rot}deg) scale(${z}) translate(${-cx}px,${-cy}px)`; }
function tf(id,x,y,s=1,r=0){const e=$(id); if(e) e.setAttribute('transform',`translate(${x},${y}) rotate(${r}) scale(${s})`);}
function show(id,v){ document.querySelectorAll(`[data-a="${id}"]`).forEach(e=>e.style.display = e.dataset.v===v?'':'none'); }
function blinkAt(t,arr){ return arr.some(a=>t>a&&t<a+0.12); }
const SUBS=%SUBS%, CARDS=%CARDS%, LIGHT=%LIGHT%, T0=%T0%, T1=%T1%, FLASHMUL=%FM%, FLICK=%FLICK%;
window.setT=function(t){
  const lt=t-T0;
  let fl=0; for(const a of LIGHT){ if(t>=a&&t<a+0.09) fl=0.85; else if(t>=a+0.25&&t<a+0.42) fl=0.6; else if(t>=a+0.42&&t<a+0.6) fl=0.25; }
  $('flash').setAttribute('opacity', fl*FLASHMUL);
  let off=0; if(FLICK){ for(const [a,b] of [[0.0,0.08],[0.16,0.2]]) { const ph=(t%7.3); if(ph>=a+2.1&&ph<b+2.1) off=1; } }
  $('flick').setAttribute('opacity', off?0.55:0);
  if($('rain1')){ $('rain1').setAttribute('transform',`translate(${(t*240)%1080*0.22},${(t*1350)%1080})`); $('rain2').setAttribute('transform',`translate(${(t*300)%1080*0.22},${(t*1900)%1080})`); }
  %SHOTJS%
  $('grainf').setAttribute('seed', Math.floor(t*24)%97);
  let sub=''; for(const [a,b,txt] of SUBS) if(t>=a&&t<b) sub=txt;
  $('sub').innerHTML=sub; $('sub').style.display=sub?'':'none';
  let card=''; for(const [a,b,txt,col] of CARDS) if(t>=a&&t<b){ const k=clamp((t-a)/0.25), o=clamp((b-t)/0.25);
     card=`<div style="transform:translateX(${(1-k)*-60}px);opacity:${Math.min(k,o)};border-left:8px solid ${col}">${txt}</div>`; }
  $('card').innerHTML=card;
  // 0.25 s dip to black around hard cuts is handled by the shot list; fade in/out of the whole film:
  $('fade').setAttribute('opacity', t<0.5?1-t/0.5 : (t>%TOTAL%-1.2 && t<%TOTAL%+0.5)? clamp((t-(%TOTAL%-1.2))/1.2) : 0);
};
"""

def page(sh):
    rain = sets_rain = ""
    if sh["rain"]:
        rain = f'<g id="rainfx">{_hook.rain_layer(1, 150, 1, 0.30)}{_hook.rain_layer(2, 70, 2, 0.45, (70, 130), 3)}</g>'
    grain = ('<defs><filter id="grain2" x="0" y="0" width="100%" height="100%"><feTurbulence id="grainf" type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7"/>'
             '<feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.16"/></feComponentTransfer></filter></defs>')
    over = (f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">{DEFS}{horror.HDEFS}{grain}{rain}'
            f'<rect id="flick" width="{W}" height="{H}" fill="#000" opacity="0"/><rect id="flash" width="{W}" height="{H}" fill="#eef4ff" opacity="0"/>'
            f'<rect width="{W}" height="{H}" fill="url(#vig)" opacity="{sh["vig"]}"/><rect width="{W}" height="{H}" filter="url(#grain2)"/>'
            f'<rect id="fade" width="{W}" height="{H}" fill="#000" opacity="0"/></svg>')
    css = (FONT + '.ov{position:absolute;font-family:KalamL,Kalam} #cam{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}'
           '#sub{position:absolute;left:50%;bottom:64px;transform:translateX(-50%);max-width:1560px;padding:12px 32px;background:rgba(5,6,12,0.84);'
           'border-radius:16px;color:#f4f4f0;font-family:KalamL,Kalam;font-weight:700;font-size:48px;text-align:center;line-height:1.35}'
           '#sub .y{color:#ffd24a} #sub .r{color:#ff4a5a}'
           '#card{position:absolute;left:56px;top:48px;font-family:KalamL,Kalam;font-weight:700;font-size:38px;color:#f4f4f0}'
           '#card div{background:rgba(5,6,12,0.85);padding:10px 26px;border-radius:10px;letter-spacing:1px}')
    js = (JS_CORE.replace("%SUBS%", json.dumps(subs(), ensure_ascii=False)).replace("%CARDS%", json.dumps(CARDS, ensure_ascii=False))
          .replace("%LIGHT%", json.dumps(LIGHTNING)).replace("%T0%", str(sh["t0"])).replace("%T1%", str(sh["t1"]))
          .replace("%FM%", str(sh["flashmul"])).replace("%FLICK%", "true" if sh["flick"] else "false")
          .replace("%SHOTJS%", sh["js"]).replace("%TOTAL%", str(TOTAL)))
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#000;margin:0">'
            f'<div id="cam"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;overflow:visible">'
            f'{DEFS}{horror.HDEFS}{EXTRA_DEFS}{sh["svg"]}</svg>{sh["html"]}</div>{over}<div id="card"></div><div id="sub"></div>'
            f'<script>{js}</script></body></html>')

if __name__ == "__main__":
    (HERE / "shots").mkdir(exist_ok=True)
    # fonts path relative to shots/
    for sh in SHOTS:
        (HERE / "shots" / f'{sh["id"]}.html').write_text(page(sh).replace("url(fonts/", "url(../fonts/"))
    tl = dict(total=TOTAL, out_total=sum(b - a for a, b in SEGMENTS), segments=SEGMENTS,
              shots=[dict(id=s["id"], t0=s["t0"], t1=s["t1"], out0=out_time(s["t0"])) for s in SHOTS],
              vo=[(v, t, out_time(t)) for v, t in VO], dur=DUR, lightning=[(l, out_time(l)) for l in LIGHTNING])
    json.dump(tl, open(HERE / "timeline.json", "w"), ensure_ascii=False, indent=1)
    print(len(SHOTS), "shots ok")
