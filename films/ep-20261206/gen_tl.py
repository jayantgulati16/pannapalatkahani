import json
T = json.load(open('/home/claude/ep19/work/timeline.json')); VO = json.load(open('/home/claude/ep19/work/voice.json'))
D = lambda k: VO[k]['dur']
WHO = {'P': ('पापा', '#ffb199'), 'A': ('आरव', '#ffd36a'), 'X': ('Erase-X', '#5ee7ff')}
S = [('p0', 'P', ['<span class="r">आप कौन हैं?</span>']),
     ('n1', None, ['एक ऐप ने आरव को… <span class="r">पापा की यादों</span> से मिटा दिया था']),
     ('x1', 'X', ['<span class="c">चेतावनी:</span> जिस याद में <span class="r">गुस्सा</span> था…', '…उसी में <span class="y">फ़िक्र</span> भी थी', 'गुस्से के साथ… <span class="r">आरव की हर याद</span> मिट गई']),
     ('a1', 'A', ['नहीं… <span class="r">नहीं-नहीं-नहीं!</span>']),
     ('p1', 'P', ['<span class="y">बेटा</span>, मैं सैर पर जा रहा हूँ…', 'जाते वक़्त दरवाज़ा बंद कर दीजिएगा']),
     ('n2', None, ['आरव के पास सिर्फ़ <span class="r">पाँच मिनट</span> थे']),
     ('n3', None, ['जिन पेंटिंग्स को आरव समझता था कि <span class="r">पापा ने फेंक दीं</span>…', 'वो सब <span class="y">यहाँ</span> थीं', 'और सबसे ऊपर… कल रात वाली — <span class="c">टेप से जोड़ी हुई</span>']),
     ('x2', 'X', ['रीस्टोर की क़ीमत… <span class="y">आपकी एक याद</span>', 'कौन-सी?']),
     ('a2', 'A', ['जिस दिन मैंने <span class="y">ये ऐप डाउनलोड</span> किया']),
     ('p3', 'P', ['आरव! फिर पेंटिंग? <span class="r">पढ़ाई कब करेगा?</span>']),
     ('n5', None, ['अगली कहानी देखने के लिए… <span class="y">सब्सक्राइब और फ़ॉलो करो!</span>'])]
items = []
for vid, who, lines in S:
    t0, d = T[vid], D(vid); n = len(lines)
    for i, l in enumerate(lines):
        a = t0 + d * i / n - (0.05 if i == 0 else 0); b = t0 + d * (i + 1) / n + (0.25 if i == n - 1 else 0)
        items.append((round(a, 3), round(b, 3), who, l))
# p2 (diary) only once we cut away from the page (cry close-up)
items.append((T['cry'], round(T['p2'] + D('p2') + 0.25, 3), 'P', '…ताकि दुनिया उसे <span class="y">तोड़ न सके</span>'))
js = ['const T = ' + json.dumps(T) + ';', 'const SUBS = ' + json.dumps(items, ensure_ascii=False) + ';', 'const WHO = ' + json.dumps(WHO, ensure_ascii=False) + ';']
js.append(r'''
const subs = document.getElementById('subs');
SUBS.forEach((s, i) => { const d = document.createElement('div'); d.className = 'sub'; d.id = 'sub' + i;
  d.innerHTML = (s[2] ? `<span class="who" style="background:${WHO[s[2]][1]}">${WHO[s[2]][0]}</span><br>` : '') + `<span class="box">${s[3]}</span>`; subs.appendChild(d); });
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const inn = (sel, t, from = { x: -320 }, d = 0.35) => tl.fromTo(sel, { opacity: 0, ...from }, { opacity: 1, x: 0, y: 0, scale: 1, duration: d, ease: 'power3.out' }, t);
const out = (sel, t, d = 0.25) => tl.to(sel, { opacity: 0, duration: d, ease: 'power1.in' }, t);
const glitch = (sel, t, n = 5, amp = 18) => { for (let k = 0; k < n; k++) tl.set(sel, { x: (k % 2 ? 1 : -1) * amp * (1 - k / n), skewX: (k % 2 ? 6 : -6) * (1 - k / n) }, t + k * 0.042); tl.set(sel, { x: 0, skewX: 0 }, t + n * 0.042); };
// subtitles
SUBS.forEach((s, i) => { tl.fromTo('#sub' + i, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.18, ease: 'power2.out' }, s[0]); tl.to('#sub' + i, { opacity: 0, duration: 0.12 }, s[1] - 0.12); });
tl.fromTo('#badge', { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2)' }, 0.25);
// recap card
inn('#c0', 0.2); glitch('#c0', 0.6); out('#c0', T.app - 0.1);
// red phone: 'kaam poora hua ✓' -> glitch -> memories counter falls to 0 -> warning lines
tl.fromTo('#redphone', { opacity: 0, scale: 0.92, rotation: -2 }, { opacity: 1, scale: 1, rotation: -1, duration: 0.35, ease: 'power3.out' }, T.app);
glitch('#redphone', T.app + 1.2, 6, 24); tl.to('#okline', { opacity: 0, duration: 0.1 }, T.app + 1.25);
const mem = { v: 2847 }; tl.fromTo('#meter', { opacity: 0 }, { opacity: 1, duration: 0.2 }, T.app + 1.3);
tl.to(mem, { v: 0, duration: 2.6, ease: 'power2.in', onUpdate: () => { document.getElementById('memnum').textContent = Math.round(mem.v).toLocaleString('en-IN'); } }, T.app + 1.4);
glitch('#meter', T.app + 4.1, 6, 30); tl.to('#meter', { opacity: 0, duration: 0.15 }, T.x1 - 0.3);
tl.to(['#rtitle', '#tri'], { opacity: 1, duration: 0.2 }, T.x1 - 0.25); glitch('#tri', T.x1 - 0.2, 4, 20);
tl.fromTo('#w1', { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.25 }, T.x1);
tl.fromTo('#w2', { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.25 }, T.x1 + 1.2);
tl.fromTo('#w3', { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.25 }, T.x1 + 3.6);
tl.fromTo('#w4', { opacity: 0, scale: 1.25 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2)' }, T.x1 + 6.4); glitch('#w4', T.x1 + 6.7, 6, 22);
tl.to('#redphone', { opacity: 0, duration: 0.1 }, T.cu_panic); tl.to('#redphone', { opacity: 1, duration: 0.1 }, T.app_b); glitch('#redphone', T.app_b, 5, 26); out('#redphone', T.s1b - 0.05, 0.1);
tl.to('#redpulse', { opacity: 1, duration: 0.2 }, T.cu_panic); for (let k = 0; k < 6; k++) tl.to('#redpulse', { opacity: k % 2 ? 1 : 0.35, duration: 0.25 }, T.cu_panic + 0.25 + k * 0.5);
tl.to('#redpulse', { opacity: 1, duration: 0.1 }, T.a1); out('#redpulse', T.s2 - 0.1);
// Papa leaves
inn('#c1', T.s2 + 0.2); out('#c1', T.doorclose);
// 5 minutes
tl.fromTo('#i5', { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.25, ease: 'power4.out' }, T.n2 + 0.5); glitch('#i5', T.n2 + 0.8, 4, 16); out('#i5', T.n2 + 1.8);
tl.fromTo('#clock', { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.3 }, T.n2);
const clk = { s: 300 }; const fmt = s => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(Math.floor(s % 60)).padStart(2, '0');
tl.to(clk, { s: 7, duration: T.flash - T.n2 - 0.1, ease: 'power1.in', onUpdate: () => { const e = document.getElementById('clk'); e.textContent = fmt(clk.s); e.style.color = clk.s < 60 ? '#ff3b52' : '#ffffff'; document.getElementById('clock').style.borderColor = clk.s < 60 ? '#ff3b52' : '#ffffff'; } }, T.n2 + 0.05);
tl.to('#clock', { borderColor: '#ffd36a', duration: 0.1, onComplete: () => {}, onUpdate: () => { const e = document.getElementById('clk'); e.textContent = '✓'; e.style.color = '#ffd36a'; } }, T.flash);
out('#clock', T.flash + 1.0);
inn('#c2', T.s4 + 0.2); out('#c2', T.paint - 0.1);
// painting insert
tl.to('#shade1', { opacity: 1, duration: 0.2 }, T.paint); tl.fromTo('#paint', { opacity: 0, scale: 0.8, rotation: -8 }, { opacity: 1, scale: 1, rotation: -3, duration: 0.5, ease: 'power3.out' }, T.paint);
tl.to('#paint', { scale: 1.12, duration: T.diary - T.paint - 0.5, ease: 'none' }, T.paint + 0.5);
inn('#c3', T.paint + 0.6); glitch('#c3', T.paint + 1.0);
tl.fromTo('#ring', { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2)' }, T.n3 + 6.9);
out(['#paint', '#ring', '#c3', '#shade1'], T.diary - 0.05, 0.12);
// diary: handwriting wipes in with Papa's voice, a tear falls on the page
tl.to('#shade2', { opacity: 1, duration: 0.2 }, T.diary); tl.fromTo('#diary', { opacity: 0, y: 60, rotation: 2 }, { opacity: 1, y: 0, rotation: 1, duration: 0.45, ease: 'power3.out' }, T.diary);
[['#h1', 0.1, 1.2], ['#h2', 1.35, 0.9], ['#h3', 2.4, 0.9], ['#h3b', 3.35, 0.8], ['#h4', 4.5, 0.9], ['#h4b', 5.45, 0.8], ['#sig', 6.4, 0.5]].forEach(([s, a, d]) => tl.fromTo(s, { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: d, ease: 'none' }, T.p2 + a));
tl.to('#diary', { scale: 1.06, duration: T.cry - T.diary, ease: 'none' }, T.diary + 0.45);
tl.to('#blot', { scale: 1, duration: 0.35, ease: 'power2.out' }, T.cry - 0.6);
out(['#diary', '#shade2'], T.cry - 0.05, 0.15);
// gold restore
tl.fromTo('#goldphone', { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.35, ease: 'power3.out' }, T.s6);
tl.fromTo('#gbtn', { scale: 1 }, { scale: 0.86, duration: 0.12, yoyo: true, repeat: 1 }, T.x2 - 0.1);
tl.fromTo('#price', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3 }, T.x2 + 0.3);
tl.fromTo('#field', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3 }, T.x2 + 3.0);
for (let k = 0; k < 6; k++) tl.set('#caret', { opacity: k % 2 }, T.x2 + 3.0 + k * 0.4);
out('#goldphone', T.s6c - 0.05, 0.12);
// flash
tl.fromTo('#flash', { opacity: 0 }, { opacity: 1, duration: 0.18 }, T.flash); tl.to('#flash', { opacity: 0, duration: 0.6 }, T.flash + 0.25);
tl.fromTo('#iok', { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: 0.25 }, T.flash + 0.05); out('#iok', T.s7 + 0.1);
// Papa is back
tl.fromTo('#iaarav', { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: 0.2, ease: 'power4.out' }, T.p3); glitch('#iaarav', T.p3 + 0.2, 4, 14); out('#iaarav', T.p3 + 1.0);
tl.fromTo('#ilove', { opacity: 0, scale: 0.7, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: 'back.out(1.8)' }, T.n4); out('#ilove', T.end - 0.1);
// end card
tl.to('#endbg', { opacity: 1, duration: 0.4 }, T.end);
tl.fromTo('#e1', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35 }, T.end + 0.1);
tl.fromTo('#e2', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35 }, T.end + 0.5);
tl.fromTo('#e3', { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.35, ease: 'back.out(2)' }, T.end + 0.9);
tl.fromTo('#e4', { opacity: 0 }, { opacity: 1, duration: 0.35 }, T.end + 1.3);
tl.set({}, {}, 66.43);
window.__timelines['main'] = tl;
''')
open('/home/claude/ep19/hf/timeline.js', 'w').write('\n'.join(js))
print(len(items), 'subtitle lines')
