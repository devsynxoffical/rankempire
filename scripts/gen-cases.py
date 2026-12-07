# Adds client Search Console reports 10 to 13 to the case studies hub and builds one page per report
# (/case-studies/<slug>/). Every number comes from the client's own Search Console screenshot.
# Client names and business types are not published.
# Run from the repo root: python3 scripts/gen-cases.py
import json, os, re
SITE = 'https://www.rankempire.us'


def nd(t):
    assert '—' not in t and '–' not in t, t[:60]
    return t


PROGRAM = ('Every RankEmpire account runs on the same program. It starts with a full [SEO audit](/seo-audit/) and a 90-day roadmap that ranks the work by impact. '
           'Then comes the work itself: [technical SEO](/technical-seo/) so Google can crawl and index every important page, [content SEO](/content-seo/) that matches each page to the words buyers type, '
           'and answer-first sections and schema so the pages can be quoted by answer boxes and AI search (see our [AEO experts](/aeo-experts/) and [GEO experts](/geo-experts/)). '
           'Results are reviewed every month in Search Console. We do not publish this client\'s name or the page-level details of the account.')
VERIFY = ('The image on this page is the client\'s own Google Search Console performance report, shown as Search Console displays it. Nothing has been edited, cropped to hide a period, or estimated. '
          'Clicks and impressions are counted by Google, not by us. We share Search Console access or screenshots only with the client\'s permission. You can see the other reports on our [case studies](/case-studies/) page.')

CASES = [
 dict(num='10', slug='149k-clicks-16-months', src='2.webp', img='r-gsc11.webp', name='149K clicks, 16 months',
  title='Case Study: 149K Clicks in 16 Months', card='149K Clicks and 1.03M Impressions in 16 Months',
  desc='Verified Google Search Console report from a client account: 149K clicks, 1.03M impressions, 14.5% CTR and 11.3 average position across 16 months.',
  h1='149K clicks and 1.03M impressions across 16 months',
  lead='A client account tracked in Google Search Console from August 2025 to December 2026, with a 14.5% average click-through rate.',
  metrics=[('149', 'K', 'Total clicks from Google'), ('1.03', 'M', 'Total impressions'), ('14.5', '%', 'Average click-through rate'), ('11.3', '', 'Average position')],
  tags=['Client account', 'Search type: Web', '16 months, Aug 2025 to Dec 2026'],
  badgeA=('14.5% CTR', '16-month average'), badgeB=('149K clicks', 'counted by Google'),
  q='What did this 16-month SEO account achieve?',
  answer='Across 16 months, from August 2025 to December 2026, this client account earned 149K clicks and 1.03M impressions from Google Search, with a 14.5% average click-through rate and an average position of 11.3. The numbers come straight from the client\'s Google Search Console performance report, shared with permission.',
  sections=[
   ('The result in numbers', 'Between 6 August 2025 and early December 2026 the site received 149,000 clicks from 1.03 million impressions in Google Search. That is an average click-through rate of 14.5%, at an average position of 11.3. Put simply, about one in every seven times the site appeared in Google, the searcher clicked through to it.'),
   ('What the graph shows', 'The report covers three phases. In the first two months, August and September 2025, the site had its highest traffic, peaking near 1,800 clicks and 12,000 impressions in a single day. From October 2025 traffic settled to a lower, steadier level, mostly between 150 and 500 clicks a day. Through 2026 that base held, rose gradually over the summer, and showed two sharp peaks of around 600 clicks a day in October and November 2026. We show the whole period, including the drop after the early peak, because a full report is more useful than a flattering slice of one.'),
   ('What these numbers mean', 'A 14.5% click-through rate is unusually high for an average position of 11.3. Pages that sit around the bottom of page one normally earn a few percent at most. A rate this high means the site ranks at the very top for the searches that matter most to it, typically searches for the brand or for exact topics it is known for, while also appearing lower down for many broader searches. The steady 2026 base shows that this demand is durable and not tied to one short event.'),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
   ('What a similar site can expect', 'Results depend on the market, the starting point and the competition, so no report is a promise. What this one shows is that search traffic is rarely a straight line: peaks come and go, and the number to watch is the base level a site holds month after month. A free audit will show where your own base sits today and what would lift it. [Book a free call](/book-a-call/) or see our [SEO packages](/seo-packages/).'),
  ]),
 dict(num='11', slug='468k-impressions-6-months', src='3.webp', img='r-gsc12.webp', name='Growth account, 6 months',
  title='Case Study: 468K Impressions in 6 Months', card='From Near Zero to 468K Impressions in 6 Months',
  desc='Verified Google Search Console report from a client account: 6.91K clicks, 468K impressions and 8.6 average position, grown from near zero in 6 months.',
  h1='From near zero to 468K impressions in 6 months',
  lead='A client account that started with almost no search visibility in August 2025 and was earning its highest clicks and impressions ever by early February 2026.',
  metrics=[('6.91', 'K', 'Total clicks from Google'), ('468', 'K', 'Total impressions'), ('1.5', '%', 'Average click-through rate'), ('8.6', '', 'Average position')],
  tags=['Client account', 'Search type: Web', '6 months, Aug 2025 to Feb 2026'],
  badgeA=('468K impressions', 'from near zero'), badgeB=('Avg. position 8.6', 'page one average'),
  q='How fast did this site grow in Google Search?',
  answer='In six months, from August 2025 to early February 2026, this client account grew from almost no search visibility to 6.91K clicks and 468K impressions, with an average position of 8.6. Growth was slow for the first three months, then climbed steadily. The numbers come from the client\'s Google Search Console report.',
  sections=[
   ('The result in numbers', 'Between 8 August 2025 and early February 2026 the site received 6,910 clicks from 468,000 impressions in Google Search, at an average position of 8.6 and an average click-through rate of 1.5%. Both clicks and impressions were at their highest point of the whole period in the final weeks of the report.'),
   ('What the graph shows', 'The shape of this graph is the classic shape of SEO work. For the first three months, August to October 2025, clicks and impressions barely move off the baseline. In November they begin to lift. In December there is a clear step up, and from January 2026 both lines climb steeply, ending the report at their peak. The average position line settles early and stays level, which means Google found a stable place for the site and then showed it for more and more searches.'),
   ('What these numbers mean', 'An average position of 8.6 puts the site on page one for its typical search. The 1.5% click-through rate is lower than in some of our other reports, and that is expected: when a site grows this quickly, most new impressions come from broad searches where it ranks in the lower half of page one. The next stage of work on an account like this is moving those rankings from the bottom of page one toward the top three, where most clicks go.'),
   ('Why the first three months look flat', 'Almost every new SEO programme has a quiet start. Google first has to crawl and index the fixed and new pages, then test them for small numbers of searches before it trusts them with more. The flat months are when the foundations are laid, and they are also when many businesses give up. This report shows what follows when the work continues. Our guide on [how long SEO takes to work](/blog/how-long-does-seo-take/) explains the timeline.'),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
 dict(num='12', slug='74k-clicks-16-percent-ctr', src='4.webp', img='r-gsc13.webp', name='High-CTR account, 12 months',
  title='Case Study: 74.7K Clicks at a 16% CTR', card='74.7K Clicks at a 16% CTR Over 12 Months',
  desc='Verified Google Search Console report from a client account: 74.7K clicks, 465K impressions, 16% CTR and an average position of 8 across 12 months.',
  h1='74.7K clicks at a 16% click-through rate over 12 months',
  lead='A client account tracked from December 2025 to December 2026, where roughly one in six Google impressions became a visit.',
  metrics=[('74.7', 'K', 'Total clicks from Google'), ('465', 'K', 'Total impressions'), ('16', '%', 'Average click-through rate'), ('8', '', 'Average position')],
  tags=['Client account', 'Search type: Web', '12 months, Dec 2025 to Dec 2026'],
  badgeA=('16% CTR', '12-month average'), badgeB=('Avg. position 8', 'page one average'),
  q='What does a 16% click-through rate over a year look like?',
  answer='Over 12 months, from December 2025 to December 2026, this client account earned 74.7K clicks from 465K impressions in Google Search. That is a 16% average click-through rate at an average position of 8, so about one in six appearances in Google became a visit. The figures come from the client\'s Search Console report.',
  sections=[
   ('The result in numbers', 'Between 6 December 2025 and early December 2026 the site received 74,700 clicks from 465,000 impressions in Google Search. The average click-through rate was 16% and the average position was 8. On a typical day that meant between 150 and 300 visits from Google.'),
   ('What the graph shows', 'Traffic was steady for most of the year. Clicks ran between about 150 and 300 a day, with a dip in late March 2026 and a recovery within days. From June through August both clicks and impressions rose, reaching around 350 clicks a day. Two short peaks stand out, in early October and early November 2026, when clicks touched 600 in a day before returning to the normal range.'),
   ('What these numbers mean', 'The headline here is efficiency. Many sites need millions of impressions to earn 75,000 clicks; this one did it with 465,000. A 16% click-through rate at an average position of 8 means the pages rank near the top for the searches that drive most of the traffic, and that the titles and descriptions shown in Google give searchers a clear reason to click. High click-through rates like this are also a healthy signal for the future, because pages that satisfy searchers tend to hold their rankings.'),
   ('How click-through rate is improved', 'Three things raise click-through rate without any change in ranking. First, titles that state exactly what the page gives the searcher. Second, descriptions that answer the question in a sentence and invite the click. Third, structured data that earns extra detail in the result, such as FAQs, ratings or breadcrumbs. Our [on-page SEO](/on-page-seo/) work covers all three, and our free [meta tag checker](/seo-tools/meta-tag-checker/) shows how your own pages appear.'),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
 dict(num='13', slug='1-97k-clicks-7-months', src='5.webp', img='r-gsc14.webp', name='Early-stage account, 7 months',
  title='Case Study: 1.97K Clicks in 7 Months', card='1.97K Clicks and 34.9K Impressions in Under 7 Months',
  desc='Verified Google Search Console report from a client account: 1.97K clicks, 34.9K impressions and a 5.6% CTR, grown from a few clicks a week in 7 months.',
  h1='From a few clicks a week to 1.97K clicks in under 7 months',
  lead='A client account that began in May 2026 with a handful of clicks a week and was earning 10 to 25 clicks a day by the autumn.',
  metrics=[('1.97', 'K', 'Total clicks from Google'), ('34.9', 'K', 'Total impressions'), ('5.6', '%', 'Average click-through rate'), ('7', ' mo', 'Reporting period')],
  tags=['Client account', 'Search Console report', 'Under 7 months, May to Dec 2026'],
  badgeA=('5.6% CTR', 'above typical levels'), badgeB=('About 10x impressions', 'May to November'),
  q='What can a small site achieve in its first 7 months of SEO?',
  answer='In under seven months, from 18 May to early December 2026, this client account grew from a few clicks a week to 1.97K clicks and 34.9K impressions, with a 5.6% average click-through rate. Daily impressions rose about tenfold, from around 30 to around 300. The figures come from the client\'s Google Search Console report.',
  sections=[
   ('The result in numbers', 'Between 18 May 2026 and early December 2026 the site received 1,970 clicks from 34,900 impressions, an average click-through rate of 5.6%. These are small numbers next to some of our other reports, and that is the point of publishing them: this is what honest early growth looks like for a site starting from almost nothing.'),
   ('What the graph shows', 'In May and June 2026 the site earned between zero and five clicks a day from about 30 daily impressions. By late July that had risen to 10 to 15 clicks a day. August brought the first peaks above 25 clicks in a day. After a quieter September, October and November held a new, higher base of 10 to 25 clicks a day, with daily impressions around 300, roughly ten times the starting level.'),
   ('What these numbers mean', 'A 5.6% click-through rate is strong for a young site. It shows that the pages are being shown for the right searches and that searchers find the results relevant. For a small business, 10 to 25 extra visitors a day from people actively searching for what it offers can be worth far more than the raw number suggests, because search visitors arrive with intent. Our [SEO ROI calculator](/seo-tools/seo-roi-calculator/) turns visits like these into expected leads and revenue.'),
   ('Why growth comes in steps', 'The graph does not rise in a smooth line. It climbs, pauses, dips and climbs again. That pattern is normal. Google tests pages at higher positions, measures how searchers respond, and then either keeps them there or moves them back. Each step up in the base level, here from under 5 clicks a day to 10 to 25, is a set of rankings that passed that test. Our guide on [how long SEO takes to work](/blog/how-long-does-seo-take/) explains the stages.'),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
]

G = json.load(open('content/guides.json')); A = json.load(open('content/answers.json'))
R = json.load(open('content/routes.json'))
IMGDIR = os.environ.get('CASE_IMG_DIR', '')
from PIL import Image

mr_path = 'components/pages/case-studies/MoreResults.tsx'
mr = open(mr_path).read()
if 'href?: string' not in mr and 'cs.href' not in mr:
    # link each card that has its own page
    anchor = '                  {/* CTA Buttons */}\n'
    assert anchor in mr
    mr = mr.replace(anchor, '                  {"href" in cs && cs.href ? (\n                    <p style={{marginTop: "18px"} as React.CSSProperties}>\n                      <a className="tlink" href={cs.href as string}>{"Read the full case study"}</a>\n                    </p>\n                  ) : null}\n\n' + anchor, 1)

for C in CASES:
    route = f'case-studies/{C["slug"]}'; url = f'{SITE}/{route}/'; full = C['title'] + ' | RankEmpire'
    assert len(full) <= 60, (route, len(full)); assert len(C['desc']) <= 155, (route, len(C['desc']))
    assert 40 <= len(C['answer'].split()) <= 62, (route, len(C['answer'].split()))
    dst = f'public/img/{C["img"]}'
    if IMGDIR:
        im = Image.open(os.path.join(IMGDIR, C['src'])); im.save(dst, 'WEBP', quality=88)
    w, h = Image.open(dst).size
    alt = nd(f'Google Search Console performance report for a client account: {C["desc"].split(": ", 1)[1]}')
    for hd, p in C['sections']:
        nd(p)
        for href in re.findall(r'\]\((/[^)]*)\)', p):
            assert href.strip('/') in R, ('dead link', href)
    # hub card
    if f'id: "case-{C["slug"]}"' not in mr:
        m = C['metrics']
        entry = f''',
    {{
      id: "case-{C['slug']}",
      num: "{C['num']}",
      name: {json.dumps(C['name'])},
      eyebrow: "Verified client result · Case {C['num']}",
      title: {json.dumps(C['card'])},
      description: {json.dumps(C['desc'])},
      clicksCount: "{m[0][0]}", clicksNum: "{m[0][0]}", clicksSuffix: "{m[0][1]}", clicksLabel: "{m[0][2]}",
      impressionsCount: "{m[1][0]}", impressionsNum: "{m[1][0]}", impressionsSuffix: "{m[1][1]}", impressionsLabel: "{m[1][2]}",
      ctrCount: "{m[2][0]}", ctrNum: "{m[2][0]}", ctrSuffix: "{m[2][1]}", ctrLabel: "{m[2][2]}",
      posCount: "{m[3][0]}", posNum: "{m[3][0]}", posSuffix: "{m[3][1]}", posLabel: "{m[3][2]}",
      tags: {json.dumps(C['tags'])},
      image: "/img/{C['img']}",
      alt: {json.dumps(alt)},
      width: {w},
      height: {h},
      badgeA: {{ title: {json.dumps(C['badgeA'][0])}, subtitle: {json.dumps(C['badgeA'][1])} }},
      badgeB: {{ title: {json.dumps(C['badgeB'][0])}, subtitle: {json.dumps(C['badgeB'][1])} }},
      href: "/{route}/"
    }}'''
        i = mr.index('\n  ];\n\n  return ('); mr = mr[:i] + entry + mr[i:]
    # page
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Case Studies', 'item': SITE + '/case-studies/'},
        {'@type': 'ListItem', 'position': 3, 'name': C['title'], 'item': url}]}
    art = {'@context': 'https://schema.org', '@type': 'Article', 'headline': C['title'], 'description': C['desc'], 'image': f'{SITE}/img/{C["img"]}', 'url': url,
           'mainEntityOfPage': url, 'author': {'@type': 'Person', '@id': SITE + '/our-team/#gaurav', 'name': 'Gaurav Kapoor', 'url': SITE + '/our-team/'}, 'publisher': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'RankEmpire', 'logo': {'@type': 'ImageObject', 'url': SITE + '/img/logo.png'}}, 'datePublished': '2026-12-07', 'dateModified': '2026-12-07'}
    sj = lambda o: json.dumps(json.dumps(o, ensure_ascii=False), ensure_ascii=False)
    hero = dict(num=C['num'], h1=C['h1'], lead=C['lead'], metrics=[{'value': v, 'suffix': s, 'label': l} for v, s, l in C['metrics']], tags=C['tags'],
                image=f'/img/{C["img"]}', alt=alt, width=w, height=h, badgeA={'title': C['badgeA'][0], 'subtitle': C['badgeA'][1]}, badgeB={'title': C['badgeB'][0], 'subtitle': C['badgeB'][1]})
    related = [{'href': f'/case-studies/{o["slug"]}/', 'label': o['card']} for o in CASES if o is not C] + \
              [{'href': '/case-studies/', 'label': 'All verified reports'}, {'href': '/seo-experts/', 'label': 'Our SEO experts'}, {'href': '/seo-packages/', 'label': 'Plans and pricing'}, {'href': '/seo-audit/', 'label': 'Free SEO audit'}]
    page = f'''import type {{ Metadata }} from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import OrgSchema from '@/components/seo/OrgSchema';
import PersonSchema from '@/components/seo/PersonSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import CaseHero from '@/components/sections/CaseHero';
import DeepGuide from '@/components/sections/DeepGuide';
import RelatedLinks from '@/components/sections/RelatedLinks';
import BookCall from '@/components/sections/BookCall';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

// Generated by scripts/gen-cases.py. Edit the content there and run it again.
export const metadata: Metadata = {{
  title: {{ absolute: {json.dumps(full)} }},
  description: {json.dumps(C['desc'])},
  alternates: {{ canonical: {json.dumps(url)} }},
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: {{ type: 'article', siteName: 'RankEmpire', locale: 'en_US', title: {json.dumps(full)}, description: {json.dumps(C['desc'])}, url: {json.dumps(url)}, images: ["{SITE}/img/{C['img']}"] }},
  twitter: {{ card: 'summary_large_image', title: {json.dumps(full)}, description: {json.dumps(C['desc'])} }},
}};

export default function Page() {{
  return (
    <>
      <OrgSchema />
      <PersonSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(crumbs)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(art)} }}}} />
      <SkipLink />
      <Preloader />
      <Header active="results" />
      <MobileMenu />
      <main id="main">
        <CaseHero {{...{json.dumps(hero, ensure_ascii=False)}}} />
        <QuickAnswer slug="{route}" />
        <DeepGuide slug="{route}" />
        <RelatedLinks eyebrow="More results" title="Other verified reports" items={{{json.dumps(related, ensure_ascii=False)}}} />
        <BookCall title="Book a free call about your own numbers" />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}}
'''
    os.makedirs(f'app/{route}', exist_ok=True); open(f'app/{route}/page.tsx', 'w').write(page)
    A[route] = {'q': C['q'], 'a': nd(C['answer']), 'description': C['desc']}
    G[route] = {'title': 'The full story behind this report', 'intro': nd(C['lead']), 'sections': [{'h': hd, 'p': p} for hd, p in C['sections']]}
    if route not in R: R.append(route)
    print('built', route, len(full), len(C['desc']), len(C['answer'].split()), (w, h))

open(mr_path, 'w').write(mr)
json.dump(G, open('content/guides.json', 'w'), indent=2, ensure_ascii=False); open('content/guides.json', 'a').write('\n')
json.dump(A, open('content/answers.json', 'w'), indent=2, ensure_ascii=False); open('content/answers.json', 'a').write('\n')
json.dump(R, open('content/routes.json', 'w'), indent=1); open('content/routes.json', 'a').write('\n')
