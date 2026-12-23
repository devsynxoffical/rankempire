const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const paths = process.argv.slice(2);
  for (const p of paths) for (const [w,h,n] of [[390,844,'m'],[1366,900,'d']]) {
    const pg = await b.newPage({ viewport: { width: w, height: h } });
    const errs = []; pg.on('console', m => { if (m.type()==='error' && !/calendar\.google|ERR_TUNNEL|net::ERR/.test(m.text())) errs.push(m.text().slice(0,120)); });
    pg.on('pageerror', e => errs.push('JS '+String(e).slice(0,120)));
    const r = await pg.goto('https://www.rankempire.us'+p, { waitUntil: 'load', timeout: 60000 });
    const d = await pg.evaluate(() => { let bad=0, faq=0; const ld=[...document.querySelectorAll('script[type="application/ld+json"]')]; for (const s of ld) { try { const j=JSON.parse(s.textContent); if (j['@type']==='FAQPage') faq=j.mainEntity.length; } catch(e){ bad++; } }
      return { title: document.title, canon: document.querySelector('link[rel=canonical]')?.href, ld: ld.length, bad, faq, overflow: document.documentElement.scrollWidth > innerWidth+1, links: [...new Set([...document.querySelectorAll('a[href^="/"]')].map(a=>a.getAttribute('href').split('#')[0].split('?')[0]))] }; });
    let broken = [];
    if (n==='d') for (const l of d.links) { const x = await pg.request.get('https://www.rankempire.us'+l, { maxRedirects: 0 }).catch(()=>null); if (!x || x.status()!==200) broken.push(l+':'+(x?x.status():'err')); }
    console.log(n, p, r.status(), '|', d.title, '| canon', d.canon===('https://www.rankempire.us'+p)?'ok':d.canon, '| ld', d.ld, 'bad', d.bad, 'faq', d.faq, '| overflow', d.overflow, '| links', d.links.length, 'broken', broken.join(',')||0, '| console', errs.length?errs.join(' ; '):0);
    await pg.close();
  }
  await b.close();
})();
