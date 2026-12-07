# Adds a "Key facts" section (GEO/AEO quotable facts) as the first guide section of each landing page.
# Facts come only from what the site already publishes (prices on each page's pricing block, audit time,
# onboarding terms, verified Search Console results on /case-studies/).
import json
G = json.load(open('content/guides.json'))
STD = 'Plans from $799 a month (Local), $1,499 (Growth) and $2,999 (Empire), as shown in the pricing section on this page'
LOC = 'Plans from $599 a month for one location, $1,199 for up to three and $2,199 for four or more'
COMMON = ('Free audit returned in 2 business days, then a 90-day roadmap led by one senior strategist; month to month after a three-month onboarding. '
          'Proof: 3.5M+ clicks and 435M+ impressions tracked in client Google Search Console accounts, with 13 verified reports on our [case studies](/case-studies/) page.')
PAGES = {
 'seo-services': ('US businesses that want more calls, leads and sales from Google and AI search', STD, 'technical SEO, on-page and content work, local SEO, link building, AEO and GEO, with monthly Search Console reporting'),
 'seo-company': ('local, e-commerce and SaaS businesses choosing an SEO company', STD, 'audit, strategy, technical fixes, content, links, local SEO and AI search optimization in one program'),
 'local-seo': ('businesses that serve customers in one or more cities', STD, 'Google Business Profile optimization, service and area pages, reviews, citations and local links'),
 'seo-consulting': ('in-house teams and founders who need senior direction rather than a full agency', STD, 'audits, strategy, migrations, team training and monthly advisory calls with the founder'),
 'aeo': ('brands that want to be the direct answer in featured snippets, People Also Ask and AI Overviews', STD + '; AEO is included in every plan', 'question research, answer-first page sections, tables and steps, FAQ schema and snippet tracking'),
 'geo': ('brands that want to be named and cited by ChatGPT, Perplexity, Gemini and Google AI Mode', STD + '; GEO is included in every plan', 'AI crawler access, quotable facts, entity and schema work, brand mentions and prompt tracking'),
 'seo-audit': ('site owners who want to know exactly what is holding rankings back', STD + '; the first audit is free', 'technical, on-page, content, Google Business Profile and competitor review, with fixes ranked by impact'),
 'seo-packages': ('small businesses comparing monthly SEO plans', 'Local plans from $599 a month for one location, $1,199 for up to three and $2,199 for four or more', 'clear monthly deliverables, reporting and no long-term contract'),
 'small-business-seo': ('owner-run and local businesses with one to three locations', LOC, 'Google Business Profile, service and area pages, reviews, citations, technical fixes and lead tracking'),
 'national-seo': ('brands that sell across the whole United States', STD, 'keyword strategy, content at scale, digital PR and technical SEO'),
 'technical-seo': ('sites with crawling, indexing, speed or migration problems', STD, 'crawl and index fixes, Core Web Vitals, structured data, site architecture and migrations'),
 'google-business-profile-seo': ('businesses that want to rank in the Google Maps pack', STD, 'category and service setup, photos, posts, Q&A, reviews and grid-based rank tracking'),
 'ecommerce-seo': ('online stores that want more organic revenue', STD, 'category and product page optimization, technical fixes, product schema, content and links'),
 'shopify-seo': ('Shopify and Shopify Plus stores', STD, 'collection and product pages, duplicate URL fixes, theme speed, product schema and content'),
 'local-citation-building': ('local businesses with wrong, missing or duplicate listings', LOC, 'citation audit, core listings, NAP cleanup, industry and city directories and duplicate removal'),
 'link-building': ('sites that need authority to compete', STD, 'relevant editorial links, digital PR and local links, with no paid link schemes'),
 'content-seo': ('businesses that need pages and articles that rank and convert', STD, 'search intent research, content briefs, writing, updates and internal links'),
}
n = 0
for r, (who, price, inc) in PAGES.items():
    secs = G[r]['sections']
    if secs and secs[0]['h'] == 'Key facts':
        secs.pop(0)
    p = f'Who it is for: {who}. Price: {price}. What is included: {inc}. Timeline: {COMMON}'
    assert '—' not in p and '–' not in p
    secs.insert(0, {'h': 'Key facts', 'p': p}); n += 1
json.dump(G, open('content/guides.json', 'w'), indent=2, ensure_ascii=False); open('content/guides.json', 'a').write('\n')
print('key facts on', n, 'pages')
