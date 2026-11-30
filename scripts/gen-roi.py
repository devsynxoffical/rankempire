# Builds /seo-tools/seo-roi-calculator/ from the SERP checker page structure.
# Note: after generation the calculator JS was moved to public/assets/roi.js (loaded with next/script lazyOnload); Section.tsx is now maintained by hand. Do not re-run this script.
import json, re, os
SRC = 'seo-tools__serp-checker'; SLUG = 'seo-tools/seo-roi-calculator'; D = 'components/pages/seo-tools__seo-roi-calculator'
SITE = 'https://www.rankempire.us'; URL = f'{SITE}/{SLUG}/'
def nd(t):
    assert '—' not in t and '–' not in t, t[:60]; return t
J = lambda t: '{' + json.dumps(nd(t), ensure_ascii=False) + '}'
os.makedirs(D, exist_ok=True)
TITLE = 'SEO ROI Calculator: Free Return on SEO Tool | RankEmpire'
DESC = 'Free SEO ROI calculator: enter your monthly SEO cost, extra leads, close rate and customer value to see revenue, ROI and break-even leads.'
assert len(TITLE) <= 60 and len(DESC) <= 155, (len(TITLE), len(DESC))
FAQ = [
 ('How do you calculate SEO ROI?', 'SEO ROI is the revenue SEO brings in, minus what you pay for SEO, divided by what you pay, times 100. Revenue is extra organic leads multiplied by your close rate and the value of a customer. This calculator does the math as you type, using numbers from your own business.'),
 ('What is a good ROI for SEO?', 'Any ROI above 0 percent means SEO earns more than it costs in that month. Because rankings keep working after the work is done, many businesses judge SEO over 6 to 12 months rather than one month. Use your own lead and sales numbers from Search Console and your CRM instead of averages.'),
 ('How long does it take for SEO to pay for itself?', 'It depends on how fast extra leads arrive. Google Maps and long-tail searches often move within 60 to 90 days, while competitive searches take four to six months. Use the break-even number in this calculator to see how many extra leads a month you need before SEO pays for itself.'),
 ('Should I use customer value or lifetime value?', 'Use the gross profit from a typical first job if you want a cautious number, or lifetime value if customers come back and you know that figure. Whichever you choose, use the same basis every month so the results stay comparable over time.'),
 ('Where do I find my extra organic leads?', 'Count calls, forms and bookings that came from organic search, using call tracking, form source fields or GA4 key events. Compare a month before SEO started with a month after to estimate the extra leads. Search Console shows the clicks that led to those leads.'),
]
for q, a in FAQ: assert 40 <= len(a.split()) <= 80, (q, len(a.split()))
ANSWER = ('SEO ROI is the revenue that SEO brings in, minus its cost, divided by its cost. Enter your monthly SEO cost, the extra leads organic search brings each month, your close rate and the value of a customer, and this free calculator shows monthly revenue, ROI and how many leads you need to break even.')
assert 40 <= len(ANSWER.split()) <= 60, len(ANSWER.split())

hero = open(f'components/pages/{SRC}/PageHero.tsx').read()
hero = hero.replace('{"SERP Checker"}', J('SEO ROI Calculator'), 1)  # breadcrumb
hero = re.sub(r'<h1 data-r="">.*?</h1>', '<h1 data-r="">\n          {"Free "}\n          <span className="acc">\n            {"SEO ROI Calculator"}\n          </span>\n        </h1>', hero, count=1, flags=re.S)
hero = re.sub(r'(<p className="lead" data-r="">\s*)\{"[^"]*"\}', lambda m: m.group(1) + J('See what SEO is worth to your business: enter four numbers and get monthly revenue, return on investment and the leads you need to break even.'), hero, count=1)
assert 'SERP' not in hero, 'serp left'
open(f'{D}/PageHero.tsx', 'w').write(hero)

section = '''import Script from 'next/script';

export default function Section() {
  const js = `(function(){var r=document.getElementById('roi');if(!r)return;var $=function(i){return document.getElementById(i)};var f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
function calc(){var c=parseFloat($('r-cost').value)||0,l=parseFloat($('r-leads').value)||0,cr=(parseFloat($('r-close').value)||0)/100,v=parseFloat($('r-value').value)||0;
var cust=l*cr,rev=cust*v,roi=c>0?(rev-c)/c*100:0,be=(cr*v)>0?c/(cr*v):0;
$('r-out').innerHTML='<div class="res" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px;width:100%;box-sizing:border-box"><p><b>'+cust.toFixed(1)+'</b> new customers a month</p><p><b>'+f(rev)+'</b> revenue from SEO a month</p><p><b>'+(c>0?Math.round(roi)+'%':'n/a')+'</b> return on SEO spend</p><p><b>'+(be>0?be.toFixed(1):'n/a')+'</b> extra leads a month to break even</p><p><b>'+f(rev*12-c*12)+'</b> net return over 12 months at this rate</p></div>';}
['r-cost','r-leads','r-close','r-value'].forEach(function(i){$(i).addEventListener('input',calc)});calc();})();`;
  return (
    <section style={{paddingBottom: "clamp(60px,7vw,100px)"} as React.CSSProperties}>
      <div className="wrap" style={{maxWidth: "1060px"} as React.CSSProperties}>
        <div className="tool xtool" id="roi" data-r="">
          <div className="form">
            <label>
              {"Monthly SEO cost ($)"}
              <input id="r-cost" type="number" min="0" inputMode="decimal" defaultValue="599" />
            </label>
            <label>
              {"Extra leads from organic search per month"}
              <input id="r-leads" type="number" min="0" inputMode="decimal" defaultValue="10" />
            </label>
            <label>
              {"Close rate (%)"}
              <input id="r-close" type="number" min="0" max="100" inputMode="decimal" defaultValue="20" />
            </label>
            <label>
              {"Average value of a customer ($)"}
              <input id="r-value" type="number" min="0" inputMode="decimal" defaultValue="1000" />
            </label>
          </div>
          <div className="out" id="r-out" aria-live="polite" dangerouslySetInnerHTML={{ __html: "" }} />
        </div>
        <div className="note" style={{marginTop: "16px"} as React.CSSProperties}>
          <span>
            {"The starting numbers are example inputs, not results. Replace them with your own. Runs in your browser, nothing is stored. Want a plan for your numbers? "}
            <a className="tlink" href="/seo-audit/">
              {"Get a free SEO audit"}
            </a>
          </span>
        </div>
      </div>
      <Script id="roi-calc" strategy="lazyOnload" dangerouslySetInnerHTML={{ __html: js }} />
    </section>
  );
}
'''
open(f'{D}/Section.tsx', 'w').write(section)

how = open(f'components/pages/{SRC}/How.tsx').read()
rep = [('How to use the SERP Checker', 'How to use the SEO ROI Calculator'), ('Three steps, under a minute.', 'Three steps, under a minute.'),
       ('Enter your title and keyword', 'Enter your monthly SEO cost'), ('Type the page title with the keyword you want to rank for. The preview updates as you type.', 'Use the fee you pay or are quoted for SEO each month, without ad spend.'),
       ('Enter your page URL and description', 'Add leads, close rate and customer value'), ('Add the URL and a description that gives a clear reason to click, within about 920 pixels.', 'Use the extra organic leads a month and your own close rate and customer value.'),
       ('See your Google preview and ranking position', 'Read revenue, ROI and break-even'), ('Check the result on desktop and mobile, then find your position with the free keyword rank checker.', 'The results update as you type, including the leads you need each month to break even.')]
for a, b in rep:
    assert json.dumps(a) in how, a; how = how.replace('{' + json.dumps(a) + '}', J(b), 1)
open(f'{D}/How.tsx', 'w').write(how)
open(f'{D}/More.tsx', 'w').write(open(f'components/pages/{SRC}/More.tsx').read())

faq = open(f'components/pages/{SRC}/Faq.tsx').read()
m = re.search(r'__html: ("(?:[^"\\]|\\.)*")', faq); raw = json.loads(m.group(1))
pre, arr = raw.split('window.FXDATA=', 1); data, rest = arr.split(';window.FXMAIL', 1)
tags = json.loads(data)[0].get('t', [])
fx = [{'c': 'general', 'q': nd(q), 'a': nd(a), 't': tags} for q, a in FAQ]
faq = faq.replace(m.group(1), json.dumps(pre + 'window.FXDATA=' + json.dumps(fx, ensure_ascii=False) + ';window.FXMAIL' + rest, ensure_ascii=False), 1)
faq = re.sub(r'\{"SERP Checker FAQ"\}|\{"SERP Checker "\}', lambda mm: J('SEO ROI Calculator ') if 'FAQ"' not in mm.group(0) else J('SEO ROI Calculator FAQ'), faq)
open(f'{D}/Faq.tsx', 'w').write(faq)

sj = lambda o: json.dumps(json.dumps(o, ensure_ascii=False), ensure_ascii=False)
crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'SEO Tools', 'item': SITE + '/seo-tools/'}, {'@type': 'ListItem', 'position': 3, 'name': 'SEO ROI Calculator', 'item': URL}]}
app = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'SEO ROI Calculator', 'url': URL, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'provider': {'@id': SITE + '/#org'}}
fq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
page = f'''import type {{ Metadata }} from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import PageHero from '@/components/pages/seo-tools__seo-roi-calculator/PageHero';
import Section from '@/components/pages/seo-tools__seo-roi-calculator/Section';
import How from '@/components/pages/seo-tools__seo-roi-calculator/How';
import More from '@/components/pages/seo-tools__seo-roi-calculator/More';
import Faq from '@/components/pages/seo-tools__seo-roi-calculator/Faq';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {{
  title: {{ absolute: {json.dumps(TITLE)} }},
  description: {json.dumps(DESC)},
  alternates: {{ canonical: {json.dumps(URL)} }},
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: {{ type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: {json.dumps(TITLE)}, description: {json.dumps(DESC)}, url: {json.dumps(URL)}, images: ["https://www.rankempire.us/img/x-price.webp"] }},
  twitter: {{ card: 'summary_large_image', title: {json.dumps(TITLE)}, description: {json.dumps(DESC)} }},
}};

export default function Page() {{
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(crumbs)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(app)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(fq)} }}}} />
      <SkipLink />
      <Preloader />
      <Header active="free" />
      <MobileMenu />
      <main id="main">
        <PageHero />
        <Section />
        <QuickAnswer slug="{SLUG}" />
        <How />
        <DeepGuide slug="{SLUG}" />
        <More />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}}
'''
os.makedirs(f'app/{SLUG}', exist_ok=True); open(f'app/{SLUG}/page.tsx', 'w').write(page)
A = json.load(open('content/answers.json')); A[SLUG] = {'q': 'How do you calculate SEO ROI?', 'a': nd(ANSWER), 'description': DESC}
json.dump(A, open('content/answers.json', 'w'), indent=2, ensure_ascii=False); open('content/answers.json', 'a').write('\n')
G = json.load(open('content/guides.json'))
G[SLUG] = {'title': 'SEO ROI: the formula, a worked example and how to improve it', 'intro': nd('How the calculator works, so you can check the math and use it with your own numbers.'), 'sections': [
 {'h': 'The SEO ROI formula', 'p': nd('New customers = extra organic leads x close rate. Revenue from SEO = new customers x average customer value. SEO ROI (%) = (revenue from SEO - monthly SEO cost) / monthly SEO cost x 100. Break-even leads = monthly SEO cost / (close rate x average customer value).')},
 {'h': 'A worked example', 'p': nd('With example inputs of $599 a month for SEO, 10 extra leads a month, a 20% close rate and $1,000 per customer: 10 x 20% = 2 new customers; 2 x $1,000 = $2,000 revenue; ($2,000 - $599) / $599 x 100 = 234% ROI. Break-even is $599 / (20% x $1,000) = 3 extra leads a month. These are example inputs, not a forecast. Use numbers from your own business.')},
 {'h': 'How to improve your SEO ROI', 'p': nd('Raise the close rate by answering calls fast and following up every form the same day. Raise lead volume by ranking for the searches with buying intent first, such as service plus city, before broad informational topics. Track leads by page so you put more work into the pages that bring customers. Our guide to [how to tell if SEO is working](/blog/how-to-tell-if-seo-is-working/) shows what to measure each month.')},
 {'h': 'What to compare it with', 'p': nd('Paid ads stop bringing leads when spend stops, while rankings keep working after the work is done, so compare SEO ROI over 6 to 12 months, not one. Our guide to [how much SEO costs](/blog/how-much-does-seo-cost/) explains typical budgets, and our [SEO packages](/seo-packages/) list published prices. When you are ready, our [SEO services](/seo-services/) team can plan the work for your numbers.')},
]}
json.dump(G, open('content/guides.json', 'w'), indent=2, ensure_ascii=False); open('content/guides.json', 'a').write('\n')
R = json.load(open('content/routes.json'))
if SLUG not in R: R.append(SLUG)
json.dump(R, open('content/routes.json', 'w'), indent=1); open('content/routes.json', 'a').write('\n')
KT = json.load(open('content/keyword-targets.json')); KT[f'/{SLUG}/'] = ['seo roi calculator', ['seo roi', 'how to calculate seo roi', 'seo return on investment']]
json.dump(KT, open('content/keyword-targets.json', 'w'), indent=1, ensure_ascii=False); open('content/keyword-targets.json', 'a').write('\n')
print('built', SLUG)
