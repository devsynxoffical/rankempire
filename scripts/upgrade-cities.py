# 30 Nov: bring four city pages to the page standard (FAQs 40-80 words, steps, results, comparison, links).
import sys; sys.path.insert(0, 'scripts')
from seo_helpers import *
STEPS = lambda city, extra: (f'1. Free audit of your website, Google Business Profile and the {city} competitors that rank above you, returned in 2 business days. '
    f'2. A 90-day roadmap that ranks fixes and pages by impact. 3. {extra} 4. Reviews, citations and local links that tie your business to {city}. '
    '5. Monthly Search Console reporting of rankings, calls and leads, with the plan for next month.')
RESULTS = ('Our published results are national, not specific to one city: 3.5M+ clicks and 435M+ impressions tracked in client Google Search Console accounts, '
    'with 17 verified reports on our [case studies](/case-studies/) page. We share Search Console access or screenshots with permission, never estimates.')
CITY = {
 'locations/chicago': dict(city='Chicago', state=None,
   extra='Google Business Profile, service pages and pages for the neighborhoods and suburbs you really serve, such as the Loop, Lincoln Park, Naperville or Schaumburg.',
   comp=('A Chicago-based agency can meet in person, while a national agency like RankEmpire works remotely with the same tools and reports. What matters for rankings is whether the agency plans for your Chicago neighborhoods and suburbs, shows real Search Console results and prices openly. '
         'Our plans start at $599 a month, month to month after onboarding. Compare the details on our [SEO company](/seo-company/) and [local SEO](/local-seo/) pages, use our free [SEO ROI calculator](/seo-tools/seo-roi-calculator/) to check the numbers, or [book a free call](/book-a-call/).'),
   ext=[('How much does SEO cost in Chicago?', 'A plan for up to three locations is $1,199 a month and four or more locations is $2,199, month to month after a three-month onboarding. The free audit shows which plan fits before you commit, and our SEO packages page lists what each plan includes.'),
        ('Do you serve Chicago suburbs?', 'We plan pages and Google Business Profile work for the areas you really serve, from neighborhoods such as the Loop and Lincoln Park to Cook, DuPage and Lake County suburbs. Each area gets its own page only when you actually serve customers there, so Google sees real local relevance.'),
        ('How do I choose the best SEO company near me in Chicago?', 'Ask to see Search Console results from real clients, a written plan for your first 90 days, and whether the contract is month to month. Avoid agencies that guarantee a number one ranking. Our guide to choosing an SEO company lists the questions to ask before you sign.')],
   new=[('How long does SEO take in Chicago?', 'Neighborhood and suburb searches often move within two to three months once your Google Business Profile and area pages are fixed. Broad terms such as chicago seo company usually take four to six months or longer, because they depend on reviews and links from Chicago and industry sites.')]),
 'locations/houston': dict(city='Houston', state=('Texas', '/locations/texas/'),
   extra='Google Business Profile, service pages and area pages for the parts of Greater Houston you really serve, such as Katy, Sugar Land, The Woodlands or Pearland.',
   comp=('A Houston-based agency knows the city, while a national agency like RankEmpire works remotely with the same tools and reports. Because Greater Houston is so spread out, what matters most is whether the agency plans pages and Google Business Profile work for each area you serve. '
         'Our plans start at $599 a month, month to month after onboarding. See our [Texas SEO company](/locations/texas/) page for other Texas metros, our [local SEO](/local-seo/) service, our free [SEO ROI calculator](/seo-tools/seo-roi-calculator/), or [book a free call](/book-a-call/).'),
   ext=[('How much does SEO cost in Houston?', 'A plan for up to three locations is $1,199 a month and four or more is $2,199, month to month after a three-month onboarding. The free audit shows which plan fits your business before you commit.'),
        ('What should I ask a Houston SEO agency?', 'Also ask whether you keep ownership of your website, content and Google Business Profile if you leave, and how often you will get a report. Our guide to choosing an SEO company lists more questions to ask before you sign.'),
        ('Do you cover the greater Houston area?', 'We plan pages and Google Business Profile work for the areas you really serve, from Downtown and the Energy Corridor to Katy, Sugar Land, The Woodlands and Pearland. Each area gets its own page only when you actually serve customers there, so Google sees real local relevance.')],
   new=[('How long does SEO take in Houston?', 'Searches near your business often improve within 60 to 90 days. Visibility across distant suburbs and broad terms like seo agency houston usually takes four to six months, as reviews, area pages and local links build. Search Console impressions rise first, then positions, then calls and forms.')]),
 'locations/dallas': dict(city='Dallas', state=('Texas', '/locations/texas/'),
   extra='Google Business Profile, service pages and area pages for the parts of DFW you really serve, such as Plano, Frisco, Irving or Richardson.',
   comp=('A Dallas-based agency knows the market, while a national agency like RankEmpire works remotely with the same tools and reports. DFW is many markets, so what matters most is whether the agency plans pages and Google Business Profile work for each suburb you serve and reports real Search Console data. '
         'Our plans start at $599 a month, month to month after onboarding. See our [Texas SEO company](/locations/texas/) page, our [Fort Worth SEO company](/locations/fort-worth/) page, our free [SEO ROI calculator](/seo-tools/seo-roi-calculator/), or [book a free call](/book-a-call/).'),
   ext=[('How much does SEO cost in Dallas?', 'Up to three locations is $1,199 a month and four or more is $2,199, month to month after a three-month onboarding. The free audit shows which plan fits before you commit, and our SEO packages page lists what each plan includes.'),
        ('How long does local SEO take in Dallas?', 'Search Console impressions usually rise first, then positions, then calls and forms. Areas with fewer strong competitors move sooner than Dallas-wide terms, so we start with the suburbs and services where you can win fastest.'),
        ('Do you serve all of DFW?', 'We plan for the areas you really serve, from Dallas neighborhoods to Plano, Frisco, Irving, Richardson and Tarrant County. Each area gets its own page only when you actually serve customers there, so Google sees real local relevance rather than thin copies.'),
        ('Do you optimize Google Business Profiles?', 'That includes the primary category, services, photos, posts and a steady review process. For businesses with several DFW locations, each profile gets its own plan, because Google ranks each location on its own distance and relevance.')],
   new=[]),
 'locations/phoenix': dict(city='Phoenix', state=None,
   extra='Google Business Profile, service pages and area pages for the parts of the Valley you really serve, such as Scottsdale, Mesa, Chandler or Glendale.',
   comp=('A Phoenix-based agency knows the Valley, while a national agency like RankEmpire works remotely with the same tools and reports. What matters most is whether the agency plans for each Valley city you serve and for seasonal demand, and whether it shows real Search Console results. '
         'Our plans start at $599 a month, month to month after onboarding. See our [local SEO](/local-seo/) and [SEO company](/seo-company/) pages, our free [SEO ROI calculator](/seo-tools/seo-roi-calculator/), or [book a free call](/book-a-call/).'),
   ext=[('How much does SEO cost in Phoenix?', 'Up to three locations is $1,199 a month and four or more is $2,199, month to month after a three-month onboarding. The free audit shows which plan fits before you commit, and our SEO packages page lists what each plan includes.'),
        ('Do you serve the whole Valley?', 'We plan pages and Google Business Profile work for the areas you really serve, including Phoenix, Scottsdale, Mesa, Chandler, Tempe, Gilbert and Glendale. Each area gets its own page only when you actually serve customers there, so Google sees real local relevance.'),
        ('Which Phoenix businesses benefit most from local SEO?', 'They depend on people searching for a nearby provider and calling soon after. Seasonal demand, such as cooling in summer, makes it worth building pages and reviews before the busy months.')],
   new=[('How long does SEO take in Phoenix?', 'Suburban and long-tail searches often move within 60 to 90 days once your Google Business Profile and area pages are fixed. Broad terms like seo company phoenix usually take four to six months. Search Console impressions rise first, then positions, then calls and forms.')]),
}
for r, c in CITY.items():
    city = c['city']; secs = [s['h'] for s in G[r]['sections']]
    who = (f'{city} businesses that win customers from local searches: home services, contractors, clinics, law firms and professional services. It also fits companies with several {city} area locations that need one plan and one report.')
    if c['state']:
        who += f' If you serve several {c["state"][0]} metros, see our [{c["state"][0]} SEO company]({c["state"][1]}) page.'
    adds = [(f'Who is {city} SEO for?', who), (f'How does SEO work for a {city} business?', STEPS(city, c['extra'])),
            (f'What results can a {city} SEO company show?', RESULTS), (f'Should you hire a {city} SEO agency or a national one?', c['comp'])]
    for h, p in adds:
        if h not in secs: guide_section(r, h, p, index={0: 0, 1: 1}.get(adds.index((h, p))))
    for q, extra in c['ext']: extend_faq(r, q, extra)
    c['new'].append((f'Do I need a long contract for SEO in {city}?', f'No. Every plan starts with a three-month onboarding, because that is how long the audit fixes, Google Business Profile work and first {city} area pages take to set up. After that, plans run month to month. The free audit, returned in 2 business days, shows the full plan and price before you sign anything.'))
    add_faqs(r, c['new'])
save()
for r in CITY:
    w = faq_words(r); print(r, w); assert all(40 <= n <= 80 for _, n in w), r; assert 5 <= len(w) <= 8
