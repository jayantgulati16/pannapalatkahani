const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});
 for(const [id,t] of [['C',23.6]]){ const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8123/films/yt-platform0/shots2/'+id+'.html?s=1');
  if(await p.$('#gl')) await p.waitForFunction(()=>window.READY3D===true,null,{timeout:90000});
  await p.evaluate(t=>{ window.setT(t); for (const k of ['sub','card']) { const e=document.getElementById(k); if(e) e.style.visibility='hidden'; } }, t);
  await p.screenshot({path:`out/thumb/${id}_${t}.png`}); if(errs.length) console.log(id, errs.slice(0,2)); await p.close(); }
 await b.close(); })().catch(e=>{console.log('ERR', e.message); process.exit(1);});
