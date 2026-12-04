// node check.cjs outdir : renders 3 stills per shot from timeline.json, reports JS errors
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{ const tl=JSON.parse(fs.readFileSync('timeline.json')); const out=process.argv[2]||'out/chk'; fs.mkdirSync(out,{recursive:true});
 const only=process.argv.slice(3); const b=await chromium.launch();
 for(const s of tl.shots){ if(only.length && !only.includes(s.id)) continue;
  const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:0.25}); const errs=[];
  p.on('pageerror',e=>errs.push(e.message)); await p.goto('file://'+path.resolve('shots/'+s.id+'.html')); await p.evaluate(()=>document.fonts.ready);
  for(const [k,t] of [[0,s.t0+0.4],[1,(s.t0+s.t1)/2],[2,s.t1-0.4]]){ try{ await p.evaluate(t=>window.setT(t),t);}catch(e){errs.push(String(e).slice(0,200));}
    await p.screenshot({path:`${out}/${String(s.t0).padStart(6,'0')}_${s.id}_${k}.jpg`,type:'jpeg',quality:70}); }
  if(errs.length) console.log(s.id, errs.slice(0,3)); await p.close(); }
 await b.close(); })();
