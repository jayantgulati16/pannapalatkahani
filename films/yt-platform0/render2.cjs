// node render2.cjs queue.json worker  : renders shots assigned to this worker; frame name = output frame index
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{ const [qf, w] = process.argv.slice(2); const Q = JSON.parse(fs.readFileSync(qf))[+w]; const fps=24, out='out/wp';
 fs.mkdirSync(out,{recursive:true}); const b = await chromium.launch();
 for (const s of Q) { const p = await b.newPage({ viewport:{width:1920,height:1080}, deviceScaleFactor:0.5 });
   await p.goto('file://'+path.resolve('shots/'+s.id+'.html')); await p.evaluate(()=>document.fonts.ready);
   const o0 = Math.round(s.out0*fps), n = Math.round((s.t1-s.t0)*fps);
   for (let i=0;i<n;i++){ const f=`${out}/f${String(o0+i).padStart(5,'0')}.jpg`; if (fs.existsSync(f)) continue;
     await p.evaluate(t=>window.setT(t), s.t0 + i/fps); await p.screenshot({path:f,type:'jpeg',quality:88}); }
   await p.close(); console.log('done', s.id); }
 await b.close(); })();
