import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs';
const pages = process.argv.slice(2); const b = await chromium.launch();
for (const path of pages) for (const [n, w, h] of [['m',390,844],['d',1366,900]]) {
  const p = await b.newPage({ viewport: {width:w,height:h} }); const errs=[]; p.on('pageerror', e=>errs.push(e.message.slice(0,80)));
  await p.route(/googletagmanager|facebook|google-analytics/, r=>r.abort());
  await p.goto('http://localhost:3200'+path, {waitUntil:'domcontentloaded'}); await p.waitForTimeout(5000);
  const r = await p.evaluate(async () => {
    const W = innerWidth; const over=[];
    for (const e of document.querySelectorAll('main *, footer *')) { const b=e.getBoundingClientRect(); if (b.width>0 && b.right > W+4 && getComputedStyle(e).position!=='fixed') { let a=e, clip=false; while(a=a.parentElement){const s=getComputedStyle(a); if(/hidden|auto|scroll|clip/.test(s.overflowX)){clip=true;break}} if(!clip) over.push(e.tagName+'.'+String(e.className).slice(0,30)); } }
    const imgs=[...document.images].filter(i=>i.complete && i.naturalWidth===0 && i.loading!=='lazy').map(i=>i.src.slice(-40));
    return { h1: document.querySelectorAll('h1').length, sw: document.documentElement.scrollWidth, W, over: over.slice(0,5), nOver: over.length, imgs };
  });
  const bad = r.h1!==1 || r.sw>r.W || r.nOver || r.imgs.length || errs.length;
  console.log(bad?'ISSUE':'ok   ', n, path, bad?JSON.stringify(r)+JSON.stringify(errs):'');
  await p.close();
}
await b.close();
