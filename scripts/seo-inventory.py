#!/usr/bin/env python3
"""Page inventory for seo-ops: reads the built site in out/, writes seo-ops/pages.csv and prints audit findings.
Run after: STATIC_EXPORT=1 npx next build"""
import os, re, csv, json, html, sys, collections
OUT='out'; B='https://www.rankempire.us'
last=json.load(open('content/lastmod.json'))
def text_of(h):
    m=re.search(r'<main[^>]*>(.*?)</main>',h,re.S); b=m.group(1) if m else h
    b=re.sub(r'<(script|style|noscript|svg|form)[^>]*>.*?</\1>',' ',b,flags=re.S)
    b=re.sub(r'<[^>]+>',' ',b); return re.sub(r'\s+',' ',html.unescape(b)).strip()
def ptype(u):
    if u=='/': return 'home'
    for p,t in (('/locations/','location'),('/seo-for-','industry'),('/seo-tools/','tool'),('/blog/','blog'),('/case-studies/','case study'),('/white-label','white label'),('/seo-packages/','package')):
        if u.startswith(p): return t
    if u in ('/marketing-agency-fulfillment-partner/','/digital-marketing-outsourcing/'): return 'white label'
    if u in ('/privacy/','/terms/','/contact-us/','/book-a-call/','/about-us/','/our-team/','/thank-you/'): return 'company'
    return 'service'
sm=set()
for f in os.listdir(OUT):
    if f.startswith('sitemap') and f.endswith('.xml'):
        sm|=set(x.replace(B,'') for x in re.findall(r'<loc>([^<]+)</loc>',open(f'{OUT}/{f}').read()) if not x.endswith('.xml'))
pages={}
for d,_,fs in os.walk(OUT):
    if 'index.html' in fs and '/_next' not in d:
        u='/'+os.path.relpath(d,OUT).replace('.','').strip('/'); u=(u+'/').replace('//','/')
        h=open(f'{d}/index.html',encoding='utf8').read()
        g=lambda p:(re.search(p,h,re.S) or [None,''])[1]
        t=text_of(h)
        pages[u]=dict(url=u,type=ptype(u),title=html.unescape(g(r'<title>(.*?)</title>')),h1=html.unescape(re.sub('<[^>]+>','',g(r'<h1[^>]*>(.*?)</h1>'))),
          robots=g(r'<meta name="robots" content="([^"]*)"'),canonical=g(r'<link rel="canonical" href="([^"]*)"'),text=t,words=len(t.split()),
          links=set(re.sub(r'[#?].*','',x) for x in re.findall(r'href="(/[^"]*)"',h)),in_sitemap=u in sm,
          lastmod=last.get(u) or last.get(u.strip('/')) or '')
def sents(t): return [s.strip().lower() for s in re.split(r'(?<=[.!?:])\s+',t) if len(s.split())>=6]
groups=collections.defaultdict(list)
for u,p in pages.items():
    k=p['type']
    if k=='location': k='location-intl' if u.count('/')>3 else 'location-us'
    groups[k].append(u)
for k,us in groups.items():
    if k not in ('location-us','location-intl','industry','tool','white label','case study','package'): continue
    cnt=collections.Counter()
    for u in us:
        for s in set(sents(pages[u]['text'])): cnt[s]+=1
    for u in us:
        ss=sents(pages[u]['text']); tot=sum(len(s.split()) for s in ss) or 1
        sh=sum(len(s.split()) for s in ss if cnt[s]>1)
        pages[u]['shared']=round(100*sh/tot); pages[u]['unique_words']=tot-sh
kw={}
try:
    for r in json.load(open('content/keyword-targets.json')).items() if isinstance(json.load(open('content/keyword-targets.json')),dict) else []: kw['/'+r[0].strip('/')+'/']=r[1] if isinstance(r[1],str) else (r[1].get('primary') or r[1].get('keyword') or '')
except Exception as e: pass
os.makedirs('seo-ops',exist_ok=True)
with open('seo-ops/pages.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['url','type','main_keyword','title','word_count','unique_words','shared_text_pct','indexable','in_sitemap','last_seo_edit','status'])
    for u in sorted(pages):
        p=pages[u]; idx='no' if 'noindex' in p['robots'] else 'yes'
        st=[]
        if idx=='no': st.append('noindex')
        if p.get('shared',0)>40: st.append('over 40% shared text')
        if 'unique_words' in p and p['unique_words']<600: st.append('under 600 unique words')
        w.writerow([u,p['type'],kw.get(u.replace('//','/'),''),p['title'],p['words'],p.get('unique_words',''),p.get('shared',''),idx,'yes' if p['in_sitemap'] else 'no',p['lastmod'],'; '.join(st) or 'ok'])
print('pages',len(pages),'sitemap urls',len(sm))
noidx={u for u,p in pages.items() if 'noindex' in p['robots']}
print('noindex pages',len(noidx)); print('noindex in sitemap',sorted(noidx&sm)); print('sitemap not a page',sorted(sm-set(pages))); print('indexable not in sitemap',sorted(set(pages)-noidx-sm))
bad=collections.defaultdict(set)
for u,p in pages.items():
    for l in p['links']:
        if l.startswith(('/_next','/assets','/img','/wa/')) or re.search(r'\.\w{2,5}$',l): continue
        l2=l if l.endswith('/') else l+'/'
        if l2 not in pages: bad['404 '+l].add(u)
        elif l!=l2: bad['no trailing slash '+l].add(u)
        elif l2 in noidx and u not in noidx: bad['to noindex '+l].add(u)
for k in sorted(bad): print(k,len(bad[k]),sorted(bad[k])[:4])
for k,us in sorted(groups.items()):
    v=[(pages[u].get('shared'),pages[u].get('unique_words'),u) for u in us if 'shared' in pages[u]]
    if v: print(k,len(v),'avg shared',round(sum(x[0] for x in v)/len(v)),'min unique',min(x[1] for x in v),'flagged',sum(1 for x in v if x[0]>40 or x[1]<600))
nc=[u for u,p in pages.items() if p['canonical']!=B+u and u not in ('/404/',)]; print('canonical mismatch',nc[:10])
