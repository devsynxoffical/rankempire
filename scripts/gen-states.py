# Builds state hub pages (/locations/<state>/) that link the existing city pages in that state.
# Run from the repo root: python3 scripts/gen-states.py
import json, re, os
SITE = 'https://www.rankempire.us'
def nd(t):
    assert '—' not in t and '–' not in t, t[:60]; return t
J = lambda t: '{' + json.dumps(nd(t), ensure_ascii=False) + '}'

STATES = {
 'texas': dict(name='Texas', abbr='TX', cities=['houston', 'dallas', 'fort-worth', 'austin'],
  title='Texas SEO Company: Houston, Dallas and Austin',
  desc='Texas SEO company for businesses in Houston, Dallas, Fort Worth and Austin: local SEO, Google Maps and AI search from $599 a month. Free audit.',
  h1=('Texas ', 'SEO company', ' for Houston, Dallas, Fort Worth and Austin'),
  lead='One senior SEO team for Texas businesses, with a plan for each metro you serve, from Greater Houston to DFW and Central Texas.',
  answer='RankEmpire is a Texas SEO company for businesses in Houston, Dallas, Fort Worth and Austin. We run local SEO, Google Business Profile work, service and city pages, reviews and AI search optimization, planned metro by metro. Local plans start at $599 a month, with a free audit in 2 business days.',
  cards={'houston': 'Katy, Sugar Land, The Woodlands, Pearland', 'dallas': 'Uptown, Plano, Frisco, Irving', 'fort-worth': 'Tarrant County, Alliance, Keller, Southlake', 'austin': 'Round Rock, Cedar Park, Georgetown, Pflugerville'},
  who='Texas businesses that serve customers in one or more metros: home services, contractors, clinics, law firms and professional services in Greater Houston, Dallas and Fort Worth, and Central Texas. It also fits multi-location brands that need one consistent plan across several Texas cities.',
  metros='Texas metros behave like separate markets. Greater Houston spreads from Downtown to Katy, Sugar Land, The Woodlands and Pearland, and Gulf Coast storm season drives seasonal searches. Dallas and Fort Worth are two cities with their own suburbs: Plano, Frisco and Irving on the Dallas side, and Tarrant County cities such as Keller and Southlake around Fort Worth, with North Texas hail season shaping roofing and auto searches. Austin and its suburbs such as Round Rock, Cedar Park and Georgetown mix fast-growing home services with tech and SaaS buyers.',
  links='See our [Houston SEO company](/locations/houston/), [Dallas SEO company](/locations/dallas/), [Fort Worth SEO company](/locations/fort-worth/) and [Austin SEO company](/locations/austin/) pages for city detail.',
  faq=[
   ('Do you work with businesses across Texas?', 'Yes. We work with businesses in Houston, Dallas, Fort Worth, Austin and their suburbs, all remotely from one senior team. Each metro gets its own pages, Google Business Profile plan and review strategy, because Google ranks map results by distance and every Texas metro has different competitors.'),
   ('How much does SEO cost for a Texas business?', 'RankEmpire local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Businesses with offices in several Texas metros usually fit the multi-location plan. Every plan starts with a free audit returned in 2 business days.'),
   ('Can one SEO company rank my business in Houston and Dallas?', 'Organic pages can rank in any metro you really serve. Google Maps rankings depend on distance from your verified address, so map visibility is strongest near each real location. A business with offices in both metros should have a verified Google Business Profile for each office.'),
   ('How long does SEO take in Texas?', 'Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches such as SEO company or plumber in Houston or Dallas usually take four to six months, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls.'),
   ('Do Texas storm seasons affect SEO?', 'Yes, for some trades. Hail in North Texas and hurricane season on the Gulf Coast bring short spikes in searches for roofing, auto glass, restoration and generator services. Pages and Google Business Profile posts prepared before the season are indexed and ready when demand arrives.'),
  ]),
 'california': dict(name='California', abbr='CA', cities=['los-angeles', 'san-francisco', 'san-diego', 'sacramento'],
  title='California SEO Company for LA, SF and San Diego',
  desc='California SEO company for businesses in Los Angeles, San Francisco, San Diego and Sacramento: local SEO, Maps and AI search from $599 a month.',
  h1=('California ', 'SEO company', ' for Los Angeles, San Francisco, San Diego and Sacramento'),
  lead='One senior SEO team for California businesses, with a plan for each region you serve, from Southern California to the Bay Area and the capital region.',
  answer='RankEmpire is a California SEO company for businesses in Los Angeles, San Francisco, San Diego and Sacramento. We run local SEO, Google Business Profile work, service and area pages, reviews and AI search optimization, planned region by region. Local plans start at $599 a month, with a free audit in 2 business days.',
  cards={'los-angeles': 'Santa Monica, Pasadena, the Valley, Santa Clarita', 'san-francisco': 'SoMa, the Mission, Oakland, Berkeley', 'san-diego': 'La Jolla, North County, Chula Vista', 'sacramento': 'Midtown, Roseville, Elk Grove, Folsom'},
  who='California businesses that serve customers in one or more regions: home services, clinics, law firms, restaurants and professional services in Los Angeles, the Bay Area, San Diego County and the Sacramento region, plus startups and multi-location brands that need one plan across the state.',
  metros='California regions are separate search markets. Los Angeles County splits into Downtown, the Westside around Santa Monica, the San Fernando Valley and north county cities such as Santa Clarita, and many customers search in Spanish as well as English. The Bay Area spans San Francisco neighborhoods, Oakland and Berkeley in the East Bay, the Peninsula and the South Bay, with many startup and tech buyers. San Diego County runs from La Jolla and Downtown to North County cities such as Carlsbad and Oceanside and South Bay cities such as Chula Vista. The Sacramento region adds Roseville, Elk Grove and Folsom.',
  links='See our [Los Angeles SEO company](/locations/los-angeles/), [San Francisco SEO company](/locations/san-francisco/), [San Diego SEO company](/locations/san-diego/) and [Sacramento SEO company](/locations/sacramento/) pages for city detail.',
  faq=[
   ('Do you work with businesses across California?', 'Yes. We work with businesses in Los Angeles, San Francisco and the Bay Area, San Diego and Sacramento, remotely from one senior team. Each region gets its own pages, Google Business Profile plan and review strategy, because map rankings depend on distance and every California region has different competitors.'),
   ('How much does SEO cost for a California business?', 'RankEmpire local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Businesses with locations in several California regions usually fit the multi-location plan. Every plan starts with a free audit returned in 2 business days.'),
   ('Do I need Spanish pages for SEO in California?', 'If many of your customers search in Spanish, yes. Separate Spanish pages for your main services, written by a fluent writer and linked to the English versions, help you show up for those searches. Machine-translated pages rarely rank or convert well, so we plan bilingual pages only where demand is real.'),
   ('Can one SEO company rank my business in Los Angeles and San Francisco?', 'Organic pages can rank in any region you really serve. Google Maps rankings depend on distance from your verified address, so map visibility is strongest near each real location. A business with offices in both regions should have a verified Google Business Profile for each office.'),
   ('How long does SEO take in California?', 'Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches in Los Angeles and San Francisco usually take four to six months or longer, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls.'),
  ]),
 'florida': dict(name='Florida', abbr='FL', cities=['miami', 'tampa', 'orlando'],
  title='Florida SEO Company: Miami, Tampa and Orlando',
  desc='Florida SEO company for businesses in Miami, Tampa and Orlando: local SEO, Google Maps and AI search from $599 a month, with a free audit in 2 days.',
  h1=('Florida ', 'SEO company', ' for Miami, Tampa and Orlando'),
  lead='One senior SEO team for Florida businesses, with a plan for each metro you serve, from South Florida to the Tampa Bay area and Central Florida.',
  answer='RankEmpire is a Florida SEO company for businesses in Miami, Tampa and Orlando. We run local SEO, Google Business Profile work, service and area pages, reviews and AI search optimization, planned metro by metro and in English and Spanish where customers need it. Local plans start at $599 a month, with a free audit in 2 business days.',
  cards={'miami': 'Brickell, Doral, Hialeah, Kendall', 'tampa': 'Tampa Bay area', 'orlando': 'Winter Park, Kissimmee, Lake Nona'},
  who='Florida businesses that serve customers in one or more metros: home services, clinics, law firms, real estate, hospitality and professional services in Miami and South Florida, the Tampa Bay area and Central Florida around Orlando, plus multi-location brands that need one plan across the state.',
  metros='Florida metros are separate search markets. Miami spans Brickell and Downtown, Doral near the airport with its logistics and import firms, Hialeah, where many customers search in Spanish, and family-focused suburbs such as Kendall. Orlando adds Winter Park, Kissimmee and Lake Nona, with tourism shaping demand for many services. Across the state, hurricane season brings short spikes in searches for roofing, restoration and generator services, and seasonal residents change demand through the year.',
  links='See our [Miami SEO company](/locations/miami/), [Tampa SEO company](/locations/tampa/) and [Orlando SEO company](/locations/orlando/) pages for city detail.',
  faq=[
   ('Do you work with businesses across Florida?', 'Yes. We work with businesses in Miami, Tampa, Orlando and their suburbs, remotely from one senior team. Each metro gets its own pages, Google Business Profile plan and review strategy, because map rankings depend on distance and every Florida metro has different competitors.'),
   ('How much does SEO cost for a Florida business?', 'RankEmpire local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Businesses with locations in several Florida metros usually fit the multi-location plan. Every plan starts with a free audit returned in 2 business days.'),
   ('Do I need Spanish pages for SEO in Florida?', 'In Miami and much of South Florida, often yes. Separate Spanish pages for your main services, written by a fluent writer and linked to the English versions, help you show up for searches in Spanish. We plan bilingual pages only where your customers really search in Spanish.'),
   ('Does hurricane season affect SEO in Florida?', 'Yes, for some trades. Storm season brings short spikes in searches for roofing, restoration, generators and shutters. Pages and Google Business Profile posts prepared before the season are indexed and ready when demand arrives, instead of being written during the rush.'),
   ('How long does SEO take in Florida?', 'Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches in Miami and Orlando usually take four to six months, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls.'),
  ]),
}
NAMES = {'houston': 'Houston', 'dallas': 'Dallas', 'fort-worth': 'Fort Worth', 'austin': 'Austin', 'los-angeles': 'Los Angeles', 'san-francisco': 'San Francisco', 'san-diego': 'San Diego', 'sacramento': 'Sacramento', 'miami': 'Miami', 'tampa': 'Tampa', 'orlando': 'Orlando'}

hubV0 = open('components/pages/locations/V0.tsx').read()
cities = open('components/pages/locations/Cities.tsx').read()
faqsrc = open('components/pages/locations__chicago/Faq.tsx').read()
G = json.load(open('content/guides.json')); A = json.load(open('content/answers.json'))
R = json.load(open('content/routes.json')); KT = json.load(open('content/keyword-targets.json'))

for slug, S in STATES.items():
    route = f'locations/{slug}'; d = f'components/pages/locations__{slug}'; os.makedirs(d, exist_ok=True)
    for c in S['cities']: assert os.path.exists(f'app/locations/{c}/page.tsx'), c
    for q, a in S['faq']:
        assert 40 <= len(a.split()) <= 80, (slug, q, len(a.split()))
    assert len(S['title'] + ' | RankEmpire') <= 60, (slug, len(S['title'] + ' | RankEmpire'))
    assert len(S['desc']) <= 155, (slug, len(S['desc']))
    assert 40 <= len(S['answer'].split()) <= 60, (slug, len(S['answer'].split()))
    # hero
    v = hubV0
    v = v.replace('{"Locations"}', J('Locations'), 1)
    v = re.sub(r'<span aria-current="page">\s*\{"Locations"\}\s*</span>', lambda m: f'<a href="/locations/">{{"Locations"}}</a>\n            <span className="sep">{{"/"}}</span>\n            <span aria-current="page">{J(S["name"])}</span>', v, count=1)
    v = v.replace('{"17 US metros"}', J(f'{S["name"]}, {len(S["cities"])} metros'), 1)
    v = v.replace('{"SEO company serving "}', J(S['h1'][0]), 1).replace('{"29 US cities"}', J(S['h1'][1]), 1)
    hm = re.search(r'(<span className="acc">\s*\{"[^"]*"\}\s*</span>)', v); assert hm
    v = v.replace(hm.group(1), hm.group(1) + '\n              ' + J(S['h1'][2]), 1)
    v = re.sub(r'\{"City-specific SEO built around[^"]*"\}', J(S['lead']), v, count=1)
    assert S['name'] in v and 'Texas' in v or S['name'] in v
    open(f'{d}/V0.tsx', 'w').write(v)
    # city cards
    cs = cities
    blocks = re.findall(r'          <a className="xl" href="/locations/([a-z-]+)/".*?</a>\n', cs, re.S)
    allb = re.findall(r'(          <a className="xl" href="/locations/[a-z-]+/".*?</a>\n)', cs, re.S)
    keep = []
    for b in allb:
        cslug = re.search(r'href="/locations/([a-z-]+)/"', b).group(1)
        if cslug in S['cities']:
            b = re.sub(r'<p>\s*\{"[^"]*"\}\s*</p>', lambda m: f'<p>\n              {J(S["cards"][cslug])}\n            </p>', b, count=1)
            keep.append((S['cities'].index(cslug), b))
    assert len(keep) == len(S['cities']), (slug, len(keep))
    start = cs.index(allb[0]); end = cs.index(allb[-1]) + len(allb[-1])
    cs2 = cs[:start] + ''.join(b for _, b in sorted(keep)) + cs[end:]
    cs2 = cs2.replace('export default function Cities', 'export default function Cities', 1).replace('{"Choose your city"}', J(f'Cities in {S["name"]}'), 1).replace('{"SEO services by city"}', J(f'SEO services in {S["name"]} by city'), 1)
    open(f'{d}/Cities.tsx', 'w').write(cs2)
    # FAQ
    f = faqsrc.replace('{"SEO in Chicago: "}', J(f'SEO in {S["name"]}: '), 1).replace('{"Questions Chicago business owners ask before hiring an SEO company."}', J(f'Questions {S["name"]} business owners ask before hiring an SEO company.'), 1)
    m = re.search(r'__html: ("(?:[^"\\]|\\.)*")', f); raw = json.loads(m.group(1))
    pre, arr = raw.split('window.FXDATA=', 1); data, rest = arr.split(';window.FXMAIL', 1)
    tags = json.loads(data)[0].get('t', [])
    fx = [{'c': 'general', 'q': nd(q), 'a': nd(a), 't': tags} for q, a in S['faq']]
    f = f.replace(m.group(1), json.dumps(pre + 'window.FXDATA=' + json.dumps(fx, ensure_ascii=False) + ';window.FXMAIL' + rest, ensure_ascii=False), 1)
    assert 'Chicago' not in f, 'chicago left in faq'
    open(f'{d}/Faq.tsx', 'w').write(f)
    # page
    url = f'{SITE}/{route}/'
    full = S['title'] + ' | RankEmpire'
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Locations', 'item': SITE + '/locations/'}, {'@type': 'ListItem', 'position': 3, 'name': S['name'], 'item': url}]}
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': f'SEO services in {S["name"]}', 'serviceType': 'Local SEO', 'provider': {'@id': SITE + '/#org'}, 'areaServed': {'@type': 'State', 'name': S['name']}, 'url': url, 'offers': {'@type': 'Offer', 'price': '599', 'priceCurrency': 'USD', 'description': 'Local SEO plan from $599 per month'}}
    fq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in S['faq']]}
    sj = lambda o: json.dumps(json.dumps(o, ensure_ascii=False), ensure_ascii=False)
    page = f'''import type {{ Metadata }} from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import OrgSchema from '@/components/seo/OrgSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import ProofStrip from '@/components/sections/ProofStrip';
import DeepGuide from '@/components/sections/DeepGuide';
import BookCall from '@/components/sections/BookCall';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';
import V0 from '@/components/pages/locations__{slug}/V0';
import Cities from '@/components/pages/locations__{slug}/Cities';
import Faq from '@/components/pages/locations__{slug}/Faq';

export const metadata: Metadata = {{
  title: {{ absolute: {json.dumps(full)} }},
  description: {json.dumps(S['desc'])},
  alternates: {{ canonical: {json.dumps(url)} }},
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: {{ type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: {json.dumps(full)}, description: {json.dumps(S['desc'])}, url: {json.dumps(url)}, images: ["https://www.rankempire.us/img/m-map.webp"] }},
  twitter: {{ card: 'summary_large_image', title: {json.dumps(full)}, description: {json.dumps(S['desc'])} }},
}};

export default function Page() {{
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(crumbs)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(svc)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(fq)} }}}} />
      <SkipLink />
      <Preloader />
      <Header active="locations" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="{route}" />
        <Cities />
        <ProofStrip context="{S['name']} SEO" />
        <DeepGuide slug="{route}" />
        <BookCall title="Book a free {S['name']} SEO call" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}}
'''
    # pages listed in content/noindex.json stay live but are held out of search
    if route in json.load(open('content/noindex.json')): page = page.replace('robots: "index,follow,max-image-preview:large,max-snippet:-1"', 'robots: "noindex,follow"')
    os.makedirs(f'app/{route}', exist_ok=True); open(f'app/{route}/page.tsx', 'w').write(page)
    A[route] = {'q': f'Who is a good SEO company in {S["name"]}?', 'a': nd(S['answer']), 'description': S['desc']}
    G[route] = {'title': f'SEO in {S["name"]}: how we plan each metro', 'intro': nd(f'How RankEmpire runs SEO for {S["name"]} businesses, metro by metro, and what it costs.'), 'sections': [
        {'h': 'Who it is for', 'p': nd(S['who'])},
        {'h': f'How SEO works for a {S["name"]} business', 'p': nd('1. Free audit of your website, Google Business Profile and competitors in each metro you serve, returned in 2 business days. 2. A 90-day roadmap that ranks the fixes and pages by impact. 3. Google Business Profile, service pages and area pages for the places you really serve. 4. Reviews, citations and local links in each metro. 5. Monthly Search Console reporting of rankings, calls and leads, with the plan for next month.')},
        {'h': f'{S["name"]} metros we cover', 'p': nd(S['metros'] + ' ' + S['links'])},
        {'h': f'What SEO costs in {S["name"]}', 'p': nd('Local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more, month to month after a three-month onboarding. Full details are on our [SEO packages](/seo-packages/) page, and our guide to [how much SEO costs](/blog/how-much-does-seo-cost/) explains typical budgets.')},
        {'h': 'Results we can show', 'p': nd('Our published results are national, not specific to one state: 3.5M+ clicks and 435M+ impressions tracked in client Google Search Console accounts, with 17 verified reports on our [case studies](/case-studies/) page. We share Search Console access or screenshots with permission, never estimates.')},
        {'h': 'One statewide SEO partner or a local agency in each city?', 'p': nd('A local agency in each city knows its own market, but a business in several metros ends up with separate plans, reports and prices. One partner can run the same system in every metro you serve, with pages and Google Business Profiles planned for each city and one monthly report. What matters most is not where the agency sits but whether it plans for each metro you serve. See our [local SEO](/local-seo/) and [SEO company](/seo-company/) pages, or [book a free call](/book-a-call/).')},
    ]}
    if route not in R: R.append(route)
    KT[f'/{route}/'] = [f'{slug} seo company'.replace('-', ' '), [f'seo company {S["name"].lower()}', f'{S["name"].lower()} seo services', f'{S["name"].lower()} seo agency']]
    print('built', route, len(full), len(S['desc']))
json.dump(G, open('content/guides.json', 'w'), indent=2, ensure_ascii=False); open('content/guides.json', 'a').write('\n')
json.dump(A, open('content/answers.json', 'w'), indent=2, ensure_ascii=False); open('content/answers.json', 'a').write('\n')
json.dump(R, open('content/routes.json', 'w'), indent=1); open('content/routes.json', 'a').write('\n')
json.dump(KT, open('content/keyword-targets.json', 'w'), indent=1, ensure_ascii=False); open('content/keyword-targets.json', 'a').write('\n')
