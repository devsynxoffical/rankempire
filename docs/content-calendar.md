# Daily blog and indexing plan (from 29 Nov 2026)

One new post every day, in RankEmpire's keyword lane (SEO company by city, SEO tools, SEO consulting, AEO and GEO). Each post answers one buyer question, links to one money page, and is pushed for indexing the same day.

Volumes and KD are Semrush US figures from the owner's 23-24 Nov keyword reports where available; "-" means no reliable data (track in Search Console instead). Status is updated as posts go live.

## Rules for every post

- 800 to 1,200 words, written for the reader, no em dashes, no invented numbers. Facts about Google, OpenAI or other platforms must link to their official documentation in a Sources section.
- H1 = the post title; first H2 repeats the exact question with a 40 to 60 word direct answer (AEO).
- At least one table or numbered steps; 5 FAQs (FAQPage schema is generated from the FAQ section).
- 2 to 4 internal links to money pages with keyword anchors, plus 1 to 2 links to related posts.
- metaTitle under 47 characters (so the full title with " | RankEmpire" stays under 60), description under 155.
- Do not repeat a topic already covered by an existing post or service page (see "Existing coverage" below).

## Daily publishing and indexing routine

1. Write the post in content/posts/<slug>.md and add it to content/posts.json and content/routes.json.
2. npm run posts, npm run lastmod, next build, tsc, scripts/check-schema.py, mobile check.
3. Add a link to the new post from 1 to 2 related existing pages or posts (guide sections or post bodies).
4. Commit as DEVSYNX, push, fast-forward main, bash scripts/deploy-hostinger.sh, confirm the URL returns 200 on www.rankempire.us.
5. Indexing the same day: node scripts/indexnow.mjs /blog/<slug>/ (Bing, Yandex and other IndexNow engines); Bing SubmitUrlBatch and the GSC sitemap resubmit when the .secrets keys are present; the sitemap and llms-full.txt update automatically.
6. Owner, once a day: Search Console > URL Inspection > Request indexing for the new post (Google allows about 10 a day). The Google Indexing API is not used (owner instruction).
7. Check index status with URL Inspection on day 3, 7 and 14; if still "Discovered, not indexed" on day 14, add 2 more internal links from strong pages.

## 30-day calendar

| Day | Date | Title (working) | Main keyword | Vol | KD | Money page linked | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 29 Nov | How to Show Up in Google AI Overviews | how to show up in ai overviews | 140 | 50 | /aeo/, /geo/ | Published |
| 2 | 30 Nov | AI Search Optimization: A Practical Guide | ai search optimization | 4,400 | 23 | /geo/ | Published |
| 3 | 1 Dec | What Is LLM SEO? How to Get Cited by AI Models | llm seo | 1,900 | 34 | /geo/ | Planned |
| 4 | 2 Dec | How to Check Keyword Rankings for Free | check keyword rankings free | - | - | /seo-tools/keyword-rank-checker/ | Planned |
| 5 | 3 Dec | What Does an SEO Consultant Do? | what does an seo consultant do | - | - | /seo-consulting/ | Planned |
| 6 | 4 Dec | llms.txt: What It Is and Should You Add One | llms.txt | - | - | /geo/ | Planned |
| 7 | 5 Dec | How to Rank in Google Maps: 9 Steps | how to rank in google maps | - | - | /local-seo/ | Planned |
| 8 | 6 Dec | Title Tag Length in 2026: Pixels, Not Characters | title tag length | - | - | /seo-tools/serp-checker/ | Planned |
| 9 | 7 Dec | How Much Does an SEO Consultant Cost? | seo consultant cost | - | - | /seo-consulting/ | Planned |
| 10 | 8 Dec | How to Rank in Perplexity | how to rank in perplexity | - | - | /geo/ | Planned |
| 11 | 9 Dec | Meta Description Length and How to Write One That Gets Clicks | meta description length | - | - | /seo-tools/serp-checker/ | Planned |
| 12 | 10 Dec | How to Do a Website SEO Check in 15 Minutes | website seo check | - | - | /seo-tools/website-seo-checker/ | Planned |
| 13 | 11 Dec | Google Business Profile Not Showing Up: 10 Fixes | google business profile not showing | - | - | /google-business-profile-seo/ | Planned |
| 14 | 12 Dec | AI Overviews vs Featured Snippets: What Changed | ai overviews vs featured snippets | - | - | /aeo/ | Planned |
| 15 | 13 Dec | How to Find Keywords for Your Website | how to find keywords for a website | - | - | /seo-tools/keyword-research-tool/ | Planned |
| 16 | 14 Dec | How Many Google Reviews Do You Need to Rank? | how many reviews to rank in google maps | - | - | /local-seo/ | Planned |
| 17 | 15 Dec | Schema Markup for AI Search: What Helps and What Does Not | schema markup for ai search | - | - | /geo/, /seo-tools/schema-checker/ | Planned |
| 18 | 16 Dec | Local SEO for Multiple Locations | local seo for multiple locations | - | - | /local-seo/ | Planned |
| 19 | 17 Dec | SEO Consultant vs SEO Agency: Which Do You Need? | seo consultant vs agency | - | - | /seo-consulting/ | Planned |
| 20 | 18 Dec | Generative Engine Optimization Strategies That Work | generative engine optimization strategies | 390 | 29 | /geo/ | Planned |
| 21 | 19 Dec | How to Track AI Search Visibility Each Month | track ai search visibility | - | - | /geo/ | Planned |
| 22 | 20 Dec | SERP Features Explained: Which Ones You Can Win | serp features | - | - | /seo-tools/serp-checker/ | Planned |
| 23 | 21 Dec | Local SEO for Service Area Businesses | service area business seo | - | - | /local-seo/ | Planned (replaces "how long does SEO take", published early on 30 Nov) |
| 24 | 22 Dec | Local Citations in 2026: Do They Still Matter? | do citations still matter | - | - | /local-citation-building/ | Planned |
| 25 | 23 Dec | Shopify SEO Checklist: 20 Fixes for Your Store | shopify seo checklist | - | - | /shopify-seo/ | Planned |
| 26 | 24 Dec | How to Write Content That AI Assistants Quote | content for ai search | - | - | /aeo/ | Planned |
| 27 | 26 Dec | What Is a Good Average Position in Search Console? | average position search console | - | - | /seo-tools/keyword-rank-checker/ | Planned |
| 28 | 27 Dec | Near Me Searches: How to Rank for Them | near me seo | - | - | /local-seo/ | Planned |
| 29 | 28 Dec | Technical SEO Audit Checklist for 2026 | technical seo audit checklist | - | - | /technical-seo/, /seo-audit/ | Planned |
| 30 | 29 Dec | SEO Trends for 2027: What to Plan For | seo trends 2027 | - | - | /seo-services/ | Planned |

## Extra posts published 30 Nov

| Date | Title | Main keyword | Money page linked | Status |
| --- | --- | --- | --- | --- |
| 30 Nov | SEO vs PPC: Which Is Better for Your Business? | seo vs ppc | /seo-services/, /seo-packages/ | Published |
| 30 Nov | How Long Does SEO Take to Work? | how long does seo take | /seo-services/, /local-seo/ | Published |

## Existing coverage (do not duplicate)

Posts: SEO vs PPC; how long SEO takes; AI search optimization; how to show up in Google AI Overviews; AEO vs GEO vs SEO; AI agent optimization; how to rank in ChatGPT; best GEO tools; how much SEO costs; how to choose an SEO company; what an SEO company does; who is the best local SEO company; best SEO company in the USA; how to tell if SEO is working; local SEO checklist; local SEO 90-day roadmap; Google Business Profile checklist; technical SEO basics; SEO for contractors; SEO keywords by industry; how we got our pages indexed; why SEO campaigns fail.

## Landing page work (29 Nov)

"Key facts" block (who it is for, price from the page's own pricing, what is included, timeline, published proof) added as the first guide section on 17 landing pages: SEO services, SEO company, local SEO, SEO consulting, AEO, GEO, SEO audit, SEO packages, small business SEO, national SEO, technical SEO, Google Business Profile SEO, e-commerce SEO, Shopify SEO, local citation building, link building and content SEO. These are the plain, quotable facts AI assistants repeat in answers.
