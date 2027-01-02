# SEO plan: www.rankempire.us (23 Dec 2026)

Built from the page inventory (200 pages: 170 indexable and in the sitemap, 30 kept out of Google) and Search Console to 20 Dec. Nothing marked NEEDS APPROVAL is acted on until the owner approves.

## What the audit found
- Sitemap: clean. All 170 sitemap URLs return a page, are indexable and have a matching canonical. No noindex or redirect URL is in the sitemap.
- Broken internal links: none.
- Internal links to pages kept out of Google: the header and mobile menu linked to 26 such city pages from all 170 pages (fixed 23 Dec). About 55 to 61 pages still link to 14 of those cities from the page body (city lists on industry pages and related links).
- Shared text by template group (share of body text that also appears on another page of the group):
  - Industry pages (54): 27% shared, at least 1,570 unique words each. Fine.
  - White label pages (10): 28% shared, at least 906 unique words. Fine.
  - US city pages (38, of which 29 are kept out of Google): 37% shared. Chicago, Dallas and San Diego have 1,669 to 2,255 unique words.
  - International city pages (8): 39% shared, 740 to 834 unique words. 4 are over the 40% line.
  - Free tool pages (13): 44% shared. Five small tools have only 339 to 379 unique words (meta tag, robots.txt, schema, sitemap checkers and the SEO audit tool).
  - Package pages (4): 54% shared, 549 to 756 unique words.
  - Case study pages (12): 41% shared, because they share the method and verification text.

## Keep and improve (no approval needed, 3 pages a day, 7-day rule)
Striking distance first (positions 4 to 30 with impressions):
1. /seo-tools/keyword-rank-checker/ (about 30 searches between 4 and 30)
2. /seo-services/ ("search engine ranking service" 26.6, 476 impressions in 14 days)
3. /locations/canada/toronto/ (5 searches between 13 and 19)
4. /locations/canada/vancouver/ (3 searches between 13 and 24)
5. /seo-tools/backlink-checker/, /seo-tools/serp-checker/, /seo-tools/website-seo-checker/ (page 1 and 2 tool searches)
6. /seo-for-hvac/, /seo-for-cafes/, /seo-for-yacht-charter/, /seo-for-bakeries/, /seo-for-wedding-planners/
7. /white-label-marketing-agency/ (18.0 within a week of launch), /international-seo/ (17.6), /google-business-profile-seo/ (29.8), /locations/ (19 to 25), /locations/dallas/ ("best seo company near me" 13.1)
Then the pages at 40 to 60: /seo-experts/, /aeo-experts/, /off-page-seo/, /seo-for-bakeries/, /seo-for-cafes/, /white-label-local-seo/, /digital-marketing-outsourcing/.

Tool pages: every free tool gets a service call to action (one page a day; rank checker done 23 Dec).

## City pages: NEEDS APPROVAL
The brief asks for the 5 best city pages to become unique pages with real local proof and the rest to stay out of Google.
- Already indexable and unique: Chicago, Dallas, San Diego.
- The other two: the owner's SEO plan names Houston (6,112 impressions in 28 days, "seo company near me" at 21.2) and Miami (4,654 impressions, 1 click). Both are kept out of Google today. To return them: rewrite to at least 1,500 unique words, then remove the noindex. Columbus (1,878 impressions, four searches between 14 and 29) is the reserve.
- Real local proof is missing for all five: [[TODO: owner input: a named client, result, review or photo from each city]]. Without it the pages can only carry local market facts.
- The other 24 US city pages and 3 state pages stay out of Google. No new city pages.
- International city pages (8): keep Toronto and Vancouver and deepen them. Proposal for Melbourne, Sydney, London, Manchester, Dubai and Abu Dhabi: keep indexed until 31 Jan 2027, then keep only those with a search inside the top 30.

## Merge list: NEEDS APPROVAL
- /seo-packages/saas-seo/ (19 impressions in 28 days, 58% shared) and /seo-packages/ecommerce-seo/ (57% shared) into /seo-packages/ with a 301, or rewrite each to be unique. /seo-packages/local-seo/ has 1,908 impressions and stays.
- Small tools with thin text (meta tag, robots.txt, schema, sitemap checkers, SEO audit tool): proposal is to deepen each one (how to read the result, common errors, what to fix) and not to merge, because each is a working tool with its own search term.

## Noindex list: NEEDS APPROVAL
- None new today. Candidates are the international city pages above after 31 Jan 2027.

## 404 or 410 list
- None. No dead URLs found in the build. [[TODO: owner input: the "Not found (404)" list from Search Console Page indexing, to check URLs Google knows that the site no longer has]].

## Redirect list
- None today.

## Cleanup list (max 30 URLs a day)
- Done 23 Dec: header and mobile menu.
- Done 23 Dec: 664 body links to 26 hidden city and state pages removed from industry city lists and related links.
- Open: links to hidden pages in guide text, 2 blog posts, /about-us/ and the /locations/ hub; links to Houston, Miami and Columbus stay until the city list is decided.
- Open: the 8 noindex, 2 404 and 13 "alternative page with canonical" URLs reported in Search Console. [[TODO: owner input: the URL lists]]. None of them is in the sitemap or linked as a 404 in the current build.

## Data still needed from the owner
- Search Console exports in seo-ops/data/: Queries.csv, Pages.csv, Countries.csv and the Page indexing "not indexed" lists (56 URLs). Positions here come from the connected Search Console property; the not indexed lists cannot be read that way.
- Keyword volume and difficulty: needs paid keyword data. [[TODO: owner approval to spend credits, or an Ahrefs or Semrush export]].
- Correct plan prices ($599, $1,199, $2,199 on most pages; $799, $1,499, $2,999 in some guides).

## Off-page (owner)
- No more links from auto-generated .shop, .store, .xyz, "SEO checker" or link directory sites.
- Assets ready on the site for outreach: the free keyword rank checker, the 20 Search Console case studies, the guide posts. Linkable asset for January: a rank tracking data page built on the rank checker [[TODO: owner input on which data can be published]].

## Update 2 Jan 2027: owner brief version 2 (see brief-v2.md)

Audit points rechecked on 2 Jan against the new brief:
- Robots.txt allows GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot and Google-Extended and names the sitemap. OK.
- Sitemap: 170 URLs, all indexable 200 pages; no noindex, redirect or parameter URL. OK.
- 170 indexable pages: 0 titles over 60 characters, 0 descriptions over 160, every page has exactly one H1. OK.
- llms.txt exists. It still lists the 29 hidden city and state pages: owner decision pending.
- City pages: 29 US city and state pages are already noindex; the pages kept are Chicago, Dallas and San Diego plus the country pages. This matches the brief. Houston and Miami stay hidden until the owner decides.
- Not done yet: Lighthouse mobile scores for the home page and top 5 money pages; top 5 competitor check for the 10 main buyer keywords; Search Console Page indexing lists (owner export).

Site tasks from section 7.6, with the first day each page is free under the 7-day rule:
| Page | Task | Free from |
|---|---|---|
| /seo-for-painters/ | unique niche content | done 2 Jan |
| /seo-for-electricians/ | unique niche content (keywords, competitors, FAQ) | 3 Jan |
| /seo-for-wedding-planners/ | CTR fix (position 10 for an audit tool search) | 3 Jan |
| /google-business-profile-seo/ | push ("google business seo" 41.8) | 3 Jan |
| /seo-services/ | strongest money page: included, process, timeline, pricing model, case study results, FAQ, Service schema | 5 Jan |
| /seo-tools/keyword-rank-checker/ | instructions, FAQ, visible call to action, CTR fix | 6 Jan |
| /seo-tools/backlink-checker/ | target "free backlink checker", not the other company's name | 6 Jan |
| /seo-tools/serp-checker/ | CTR fix | 6 Jan |
| /seo-for-hvac/ | unique niche content | 7 Jan |
| /seo-for-accountants/ | unique niche content | 9 Jan |

Needs owner input: a real case study for each niche page [[TODO: owner input: named or anonymised result for HVAC, accountants, electricians, painters]]; pricing model wording for /seo-services/ [[TODO: owner input: correct plan prices]].
