# Builds the expert pages (/seo-experts/, /aeo-experts/, /geo-experts/) and the country pages
# (/locations/uk/, /australia/, /canada/, /germany/, /uae/). Every page has its own hero, quick answer,
# guide and FAQ; nothing is shared between pages except the pricing and results facts.
# Run from the repo root: python3 scripts/gen-global.py
import json, re, os
SITE = 'https://www.rankempire.us'


def nd(t):
    assert '—' not in t and '–' not in t, t[:60]
    return t


J = lambda t: '{' + json.dumps(nd(t), ensure_ascii=False) + '}'
COST = ('Plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more, month to month after a '
        'three-month onboarding. {extra} Full details are on our [SEO packages](/seo-packages/) page.')
RESULTS = ('Our published results come from client Google Search Console accounts: 3.5M+ clicks and 435M+ impressions tracked, with 20 verified '
           'reports on our [case studies](/case-studies/) page. We share Search Console access or screenshots with permission, never estimates.')

EXPERTS = {
 'seo-experts': dict(
  name='SEO Experts', media='m-team', colors=('#ec4e3b', '#e37a38'), service='SEO consulting',
  title='SEO Experts: Hire a Senior SEO Team',
  desc='Hire SEO experts led by a strategist with 12+ years in search. Technical, local and content SEO, a free audit in 2 business days, month to month.',
  h1=('', 'SEO experts', ' who own your rankings, leads and reporting'),
  lead='Work directly with a senior SEO strategist, not an account manager. One expert plans the work, does the work and reports on it.',
  chips=['Technical SEO', 'Local SEO and Maps', 'Content and on-page', 'Link earning', 'Search Console reporting'],
  facts=[('12', 'Years in search, lead strategist'), ('9', 'Verified Search Console reports'), ('1', 'Senior strategist per account'), ('0', 'Long-term contracts')],
  q='Who are the SEO experts at RankEmpire?',
  answer='RankEmpire\'s SEO experts are a senior team led by founder Gaurav Kapoor, who has 12+ years in search and leads every account personally. They handle technical SEO, local SEO, content and links, and report results from Google Search Console. Plans start at $599 a month, with a free audit in 2 business days.',
  kw=('seo experts', ['seo expert', 'hire seo expert', 'seo specialists', 'seo expert services']),
  gtitle='How to hire an SEO expert, and what ours do',
  gintro='What an SEO expert does day to day, how to check one before you hire, and how RankEmpire\'s experts work on your account.',
  sections=[
   ('What an SEO expert actually does', 'An SEO expert finds out why a site is not getting the searches it should, then fixes the causes in order of impact. In practice that means four jobs. First, technical work: making sure Google can crawl, render and index every important page. Second, relevance: matching each page to the words buyers really type. Third, authority: earning links and mentions from real sites. Fourth, measurement: reading Google Search Console and call data to see what worked. A real expert can explain each of these in plain English and show you the data behind every decision.'),
   ('How to check an SEO expert before you hire', 'Ask five things. 1. Can they show results inside a real Google Search Console account, not a slide? 2. Will they tell you what they will do in the first 30 days, in writing? 3. Do they explain why your site is not ranking today, with evidence? 4. Do they refuse to promise a number one ranking? Nobody controls Google, so a guarantee is a warning sign. 5. Will you speak to the person doing the work? Our guide on [how to choose an SEO company](/blog/how-to-choose-an-seo-company/) has the full checklist.'),
   ('SEO expert, freelancer or agency: which one fits', 'A solo freelancer is often the cheapest and can be excellent at one thing, but one person rarely covers technical work, content and links equally well. A large agency covers everything, but your account is usually run by a junior manager. RankEmpire sits between the two: one senior strategist owns your account from audit to monthly call, backed by specialists for content, technical fixes and outreach. You get expert attention without paying for layers of account management.'),
   ('Who leads your account', 'Every account is led by Gaurav Kapoor, founder and lead SEO strategist, who has worked in search for 12+ years. He runs the audit, writes the 90-day roadmap and joins the monthly call. You can read more about how we work on the [our team](/our-team/) page.'),
   ('What our SEO experts work on', 'Each plan is built from the same core work: a full [SEO audit](/seo-audit/), [technical SEO](/technical-seo/) fixes, [local SEO](/local-seo/) and Google Business Profile work for businesses that serve an area, [content SEO](/content-seo/) for the pages buyers land on, and [link building](/link-building/) earned from real sites. Answer engine and AI search work is included too; see our [AEO experts](/aeo-experts/) and [GEO experts](/geo-experts/) pages.'),
   ('What it costs to hire SEO experts', COST.format(extra='Every plan starts with a free audit returned in 2 business days, so you see the expert\'s thinking before you pay anything.')),
   ('Results we can show', RESULTS),
  ],
  faqintro='Questions business owners ask before hiring an SEO expert.',
  faq=[
   ('What is the difference between an SEO expert and an SEO agency?', 'An SEO expert is a person with deep, proven skill in search. An agency is a company that may or may not put an expert on your account. At RankEmpire the two are the same thing: a senior strategist with 12+ years in search leads every account, supported by specialists, so you always speak to the person responsible for your results.'),
   ('How do I know if someone is really an SEO expert?', 'Ask to see results in a real Google Search Console account, ask what they would fix first on your site and why, and ask what they will deliver in the first month. A real expert answers all three clearly and never guarantees a number one ranking, because nobody controls how Google ranks pages.'),
   ('How much does it cost to hire an SEO expert?', 'RankEmpire plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. That covers a senior strategist, the technical, content and local work, and monthly reporting. Plans run month to month after a three-month onboarding, and every plan starts with a free audit.'),
   ('How long before an SEO expert gets results?', 'Technical fixes and Google Business Profile work often show within 60 to 90 days as more impressions and map views. Competitive searches usually take four to six months, and brand new sites can take longer. Progress shows first as impressions in Search Console, then as rankings, then as calls and leads.'),
   ('Will I work with the expert directly?', 'Yes. The strategist who audits your site also writes your roadmap and runs your monthly call. You get direct answers in plain English, a written list of what was done each month, and access to the same Search Console data we use to make decisions about your account.'),
  ]),
 'aeo-experts': dict(
  name='AEO Experts', media='m-ai', colors=('#e37a38', '#ffd23f'), service='Answer Engine Optimization',
  title='AEO Experts: Answer Engine Optimization',
  desc='AEO experts who get your pages into featured snippets, People Also Ask, voice answers and AI Overviews. Free audit in 2 business days, month to month.',
  h1=('', 'AEO experts', ' who make your business the answer'),
  lead='Answer engine optimization specialists who structure your pages so Google, voice assistants and AI answer boxes quote you directly.',
  chips=['Question research', 'Answer-first pages', 'FAQ and HowTo schema', 'Featured snippets', 'AI Overview citations'],
  facts=[('12', 'Years in search, lead strategist'), ('90', 'Day roadmap'), ('1', 'Senior strategist per account'), ('0', 'Long-term contracts')],
  q='What does an AEO expert do?',
  answer='An AEO expert finds the questions your buyers ask and structures your pages so search engines and AI assistants quote your answer. RankEmpire\'s AEO experts handle question research, answer-first writing, schema markup, featured snippets and AI Overview citations. AEO is included in every plan, from $599 a month, with a free audit in 2 business days.',
  kw=('aeo experts', ['aeo expert', 'answer engine optimization experts', 'aeo specialist', 'aeo consultant']),
  gtitle='What AEO experts do, and how to hire one',
  gintro='What answer engine optimization experts change on a site, how to check one before you hire, and how our AEO work is run.',
  sections=[
   ('What an AEO expert actually does', 'Answer engines are the places that give a direct answer instead of a list of links: featured snippets, People Also Ask boxes, voice assistants and Google AI Overviews. An AEO expert makes your page the source of that answer. The work has five parts: researching the exact questions buyers ask, writing a short direct answer under a matching heading, adding FAQ, HowTo and other schema so machines understand the page, proving who wrote it and why they are qualified, and tracking which questions you now answer. Our [answer engine optimization](/aeo/) page explains the full service.'),
   ('The skills that separate an AEO expert from a general SEO', 'Classic SEO rewards the best page. Answer engines reward the best passage: 40 to 60 clear words that fully answer one question. An AEO expert therefore writes and structures differently. They think in questions, not keywords. They know which schema types Google still shows and which it has retired. They test how a page reads aloud for voice search. And they check AI Overviews and assistants by hand, because standard rank trackers do not report them well.'),
   ('How to check an AEO expert before you hire', 'Ask four things. 1. Show me a featured snippet or AI Overview citation you earned, live in Google. 2. Which questions would you target first for my business, and why those? 3. How will you measure it, given that most tools do not track AI answers? 4. What will you not promise? An honest expert will say that nobody can guarantee a snippet or a citation, because Google and AI assistants choose their own sources.'),
   ('AEO expert, GEO expert or SEO expert?', 'The three overlap. SEO gets your pages ranked. AEO gets a passage from your page quoted as the answer. GEO gets your brand named and cited inside AI assistants such as ChatGPT and Perplexity. Most businesses need all three run as one plan, which is how we work. See our guide to [AEO vs GEO vs SEO](/blog/aeo-vs-geo-vs-seo/), and our [SEO experts](/seo-experts/) and [GEO experts](/geo-experts/) pages.'),
   ('How our AEO experts work on your account', '1. A free audit lists the questions you already appear for and the answer boxes your competitors hold. 2. A 90-day roadmap ranks the questions by buyer intent. 3. We rewrite or add answer-first sections, FAQs and schema on the pages that matter. 4. We check answer boxes and AI Overviews for your questions every month. 5. You get a plain-English report of answers won, lost and next in line. Our guide on [how to show up in Google AI Overviews](/blog/how-to-show-up-in-google-ai-overviews/) shows the method.'),
   ('What it costs to hire AEO experts', COST.format(extra='AEO is included in every plan rather than sold as an add-on, because answer engines read the same pages your SEO depends on.')),
   ('Results we can show', RESULTS),
  ],
  faqintro='Questions business owners ask before hiring an AEO expert.',
  faq=[
   ('What is an AEO expert?', 'An AEO expert is a search specialist who gets your content chosen as the direct answer in featured snippets, People Also Ask, voice search and AI answer boxes such as Google AI Overviews. They research buyer questions, write short direct answers, add structured data and track which answers your site holds each month.'),
   ('Do I need an AEO expert if I already have SEO?', 'If your SEO already covers question research, answer-first writing and schema, you may not. Many SEO plans do not. More searches now end with an answer on the results page, so a site that ranks but is never quoted loses visibility. An AEO review shows quickly whether your pages are being used as answers.'),
   ('Can an AEO expert guarantee a featured snippet or AI Overview citation?', 'No, and you should be careful with anyone who says yes. Google and AI assistants choose their own sources and change them often. An expert can raise your chances a great deal with clear answers, correct schema and trustworthy pages, and can show you month by month which answer boxes you have won.'),
   ('How much does it cost to hire an AEO expert?', 'At RankEmpire, AEO is included in every plan. Plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more, month to month after a three-month onboarding. Every plan starts with a free audit returned in 2 business days.'),
   ('How long does AEO take to work?', 'Pages that already rank on page one can win an answer box within a few weeks of being restructured, because Google only needs to recrawl them. Pages that rank lower need classic SEO work first, which usually takes three to six months. We start with the questions closest to winning.'),
  ]),
 'geo-experts': dict(
  name='GEO Experts', media='m-ai', colors=('#2b55e8', '#8c2fe2'), service='Generative Engine Optimization',
  title='GEO Experts for ChatGPT and AI Search',
  desc='GEO experts who get your brand named and cited in ChatGPT, Perplexity, Gemini, Copilot and Google AI Overviews. Free audit in 2 business days.',
  h1=('', 'GEO experts', ' who get your brand cited by AI'),
  lead='Generative engine optimization specialists who make ChatGPT, Perplexity, Gemini and Copilot understand, trust and recommend your business.',
  chips=['AI visibility audit', 'Entity and brand facts', 'AI crawler access', 'Citable content', 'Prompt tracking'],
  facts=[('12', 'Years in search, lead strategist'), ('5', 'AI platforms checked'), ('1', 'Senior strategist per account'), ('0', 'Long-term contracts')],
  q='What does a GEO expert do?',
  answer='A GEO expert makes AI assistants such as ChatGPT, Perplexity, Gemini and Copilot name and cite your business. RankEmpire\'s GEO experts audit how AI describes you today, fix crawler access, publish clear brand facts and citable content, and track your mentions. GEO is included in every plan, from $599 a month, with a free audit.',
  kw=('geo experts', ['geo expert', 'generative engine optimization experts', 'geo specialist', 'ai search experts']),
  gtitle='What GEO experts do, and how to hire one',
  gintro='What generative engine optimization experts change, how to check one before you hire, and how our GEO work is run.',
  sections=[
   ('What a GEO expert actually does', 'Generative engines write an answer instead of listing links, and they name only a few businesses in it. A GEO expert works to make yours one of them. The work has five parts: checking what each assistant says about you today, making sure AI crawlers are allowed to read your site, stating your key facts (who you are, what you do, where, for whom, at what price) clearly and consistently, publishing content that is easy to quote, and earning mentions on the sites assistants already trust. Our [generative engine optimization](/geo/) page explains the full service.'),
   ('Why GEO needs a specialist', 'AI assistants do not rank pages the way Google does. They build an understanding of your brand from many sources, then decide whether to mention it. That makes consistency matter more than any single page: your site, your business profiles, review sites and press mentions must all tell the same story. A GEO expert also knows the practical details, such as which crawlers each assistant uses, how a hosting firewall can silently block them, and how to write facts so a model can lift them without error.'),
   ('How to check a GEO expert before you hire', 'Ask four things. 1. Show me the prompts you would test for my business and what the assistants answer today. 2. How do you measure progress, given that answers change from one chat to the next? 3. What exactly will you change on my site in the first month? 4. What will you not promise? An honest expert will say that nobody can guarantee a mention, because each assistant chooses its own sources and those choices shift often.'),
   ('GEO expert, AEO expert or SEO expert?', 'SEO gets your pages ranked in search results. AEO gets a passage from your page quoted as the direct answer. GEO gets your brand recommended inside AI conversations. They share the same foundation, a fast, clear, trusted website, so we run them as one plan. See our guide to [AEO vs GEO vs SEO](/blog/aeo-vs-geo-vs-seo/), and our [SEO experts](/seo-experts/) and [AEO experts](/aeo-experts/) pages.'),
   ('How our GEO experts work on your account', '1. A free audit records how ChatGPT, Perplexity, Gemini, Copilot and Google AI Overviews answer the questions your buyers ask. 2. We fix access for AI crawlers and add machine-readable facts and schema. 3. We write or restructure key pages so each one states its main facts in short, quotable sentences. 4. We build mentions on trusted third-party sites. 5. We re-run the same prompts every month and report what changed. Our [AI search optimization guide](/blog/ai-search-optimization/) shows the method.'),
   ('What it costs to hire GEO experts', COST.format(extra='GEO is included in every plan rather than sold as an add-on, because AI assistants learn about you from the same site your SEO depends on.')),
   ('Results we can show', RESULTS + ' AI assistants do not yet share reliable traffic data, so we report AI visibility as a monthly record of prompts tested and the answers given, not as an estimated number.'),
  ],
  faqintro='Questions business owners ask before hiring a GEO expert.',
  faq=[
   ('What is a GEO expert?', 'A GEO expert is a search specialist who helps AI assistants such as ChatGPT, Perplexity, Gemini and Copilot understand, mention and cite your business. They audit what the assistants say about you now, fix what stops them reading your site, make your brand facts clear and consistent, and track your mentions over time.'),
   ('Is GEO different from SEO?', 'Yes, though they share a foundation. SEO aims to rank your pages in a list of results. GEO aims to have your brand named inside an answer an AI writes. GEO puts more weight on consistent brand facts, trusted third-party mentions and content that is easy to quote, on top of a sound, crawlable website.'),
   ('Can a GEO expert guarantee that ChatGPT will recommend my business?', 'No. Each assistant chooses its own sources and its answers change between chats, so nobody can guarantee a mention. A good expert improves the things that make a mention likely, such as crawler access, clear facts and trusted citations, and shows you monthly prompt tests so you can see real progress.'),
   ('How do you measure GEO results?', 'We keep a fixed list of prompts your buyers are likely to ask, run them on each major assistant every month, and record whether your brand is mentioned, how it is described and which sources are cited. We also watch referral visits from AI assistants in your analytics and branded searches in Search Console.'),
   ('How much does it cost to hire a GEO expert?', 'At RankEmpire, GEO is included in every plan. Plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more, month to month after a three-month onboarding. Every plan starts with a free audit returned in 2 business days.'),
  ]),
}

USD = 'Plans are priced in US dollars for every country.'
import sys; sys.path.insert(0, 'scripts')
from intl_cities import CITIES
COUNTRIES = {
 'uk': dict(
  name='the UK', short='UK', country='United Kingdom', locale='en_GB', colors=('#2b55e8', '#ec4e3b'),
  title='UK SEO Agency: SEO, AEO and AI Search',
  desc='SEO agency for UK businesses in London, Manchester, Birmingham and beyond: local SEO, Google Maps and AI search from $599 a month. Free audit.',
  h1=('', 'SEO agency', ' for UK businesses, from London to Glasgow'),
  lead='One senior SEO team for businesses across England, Scotland, Wales and Northern Ireland, with a plan built for google.co.uk and UK buyers.',
  pill='United Kingdom', chips=['London', 'Manchester', 'Birmingham', 'Leeds', 'Glasgow'],
  facts=[('4', 'UK nations covered'), ('90', 'Day roadmap'), ('1', 'Senior strategist per account'), ('599', 'Plans from, USD per month')],
  q='Who is a good SEO agency for UK businesses?',
  answer='RankEmpire is an SEO agency that works with UK businesses in London, Manchester, Birmingham, Leeds, Glasgow and beyond. We run local SEO, Google Business Profile work, UK-spelling content, reviews and AI search optimisation for google.co.uk. Plans start at $599 a month, priced in US dollars, with a free audit in 2 business days.',
  kw=('seo agency uk', ['seo company uk', 'seo services uk', 'uk seo agency', 'seo experts uk']),
  who='UK businesses that want more enquiries from Google: trades and home services, clinics, solicitors, accountants, estate agents, e-commerce shops and B2B firms. It also suits US and international companies that want to reach UK buyers, and UK companies expanding into the United States.',
  how='Google holds most UK searches, and google.co.uk gives its own results: UK sites, UK reviews and UK spelling are preferred for UK searchers. That means "optimisation" not "optimization", "solicitor" not "attorney", prices in pounds and a UK address or service area. Bing matters more here than many expect, because it powers Copilot and is the default on many work computers. For local searches, Google ranks map results by distance, so a plumber in Leeds competes with Leeds firms, not London ones.',
  regions='We plan the UK as separate markets. London is the most competitive, and is best targeted borough by borough (Westminster, Camden, Croydon) instead of as one city. The North West around Manchester and Liverpool, the West Midlands around Birmingham, and Yorkshire around Leeds and Sheffield each have their own competitors. Scotland centres on Glasgow and Edinburgh, Wales on Cardiff and Swansea, and Northern Ireland on Belfast. We have dedicated pages for [London](/locations/uk/london/) and [Manchester](/locations/uk/manchester/).',
  rules='A few UK details shape the work. Cookie banners and tracking must follow UK GDPR and PECR, so analytics is set up with consent in mind. Reviews carry real weight: Google reviews first, then Trustpilot, and Checkatrade or TrustATrader for trades. Listings on Yell and other UK directories must show exactly the same name, address and phone number. A .co.uk domain is a helpful trust signal for UK buyers, though a .com can rank well with the right UK signals.',
  tz='Our team works US business hours, which overlap with UK afternoons. Calls are booked in UK time, and reports arrive by email so nothing waits for a meeting.',
  faq=[
   ('Do you work with businesses in the UK?', 'Yes. We work remotely with businesses across England, Scotland, Wales and Northern Ireland. Your plan is built for google.co.uk, with UK spelling, UK directories and review sites, and Google Business Profile work for each real location. Calls are booked in UK time and reporting is sent by email every month.'),
   ('How much does SEO cost for a UK business?', 'RankEmpire plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Plans are priced and billed in US dollars, so the amount in pounds depends on the exchange rate on the day. Every plan starts with a free audit returned in 2 business days.'),
   ('Can a US based agency rank a site on google.co.uk?', 'Yes. Google ranks pages on relevance, quality and local signals, not on where the agency sits. What matters is that the work is done for the UK market: UK spelling and terms, pounds, UK reviews and listings, and a verified Google Business Profile for each UK location you serve.'),
   ('Do I need a .co.uk domain to rank in the UK?', 'No, but it helps. A .co.uk tells Google and buyers that the site is for the UK. A .com can rank just as well if it has clear UK signals: a UK address or service area, UK phone number, prices in pounds, UK reviews and links from UK websites.'),
   ('How long does SEO take in the UK?', 'Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches in London and other large cities usually take four to six months or longer, because many established firms compete for them. Progress shows first as impressions in Search Console, then rankings, then enquiries.'),
  ]),
 'australia': dict(
  name='Australia', short='Australia', country='Australia', locale='en_AU', colors=('#4a9f5f', '#e0a800'),
  title='SEO Agency Australia: SEO, AEO and GEO',
  desc='SEO agency for Australian businesses in Sydney, Melbourne, Brisbane and Perth: local SEO, Google Maps and AI search from $599 a month. Free audit.',
  h1=('', 'SEO agency', ' for Australian businesses, from Sydney to Perth'),
  lead='One senior SEO team for businesses in every Australian state and territory, with a plan built for google.com.au and Australian buyers.',
  pill='Australia', chips=['Sydney', 'Melbourne', 'Brisbane', 'Perth', 'Adelaide'],
  facts=[('8', 'States and territories covered'), ('90', 'Day roadmap'), ('1', 'Senior strategist per account'), ('599', 'Plans from, USD per month')],
  q='Who is a good SEO agency for Australian businesses?',
  answer='RankEmpire is an SEO agency that works with Australian businesses in Sydney, Melbourne, Brisbane, Perth, Adelaide and beyond. We run local SEO, Google Business Profile work, Australian-spelling content, reviews and AI search optimisation for google.com.au. Plans start at $599 a month, priced in US dollars, with a free audit in 2 business days.',
  kw=('seo agency australia', ['seo company australia', 'seo services australia', 'australian seo agency', 'seo experts australia']),
  who='Australian businesses that want more calls and enquiries from Google: tradies and home services, clinics and allied health, law firms, real estate agencies, e-commerce stores and B2B companies. It also suits overseas companies entering Australia, and Australian companies expanding into the United States.',
  how='Google handles nearly all Australian searches, and google.com.au favours Australian sites, Australian reviews and Australian spelling ("optimisation", "tyre", "colour"). Australia is a country of a few large, distant cities, so search is very local: most searches include a suburb or are answered from the map. Seasons run opposite to the northern hemisphere, so air conditioning peaks from December to February and heating from June to August, and content calendars must follow that.',
  regions='We plan Australia state by state. New South Wales centres on Sydney, which is best targeted by region (the CBD, the Inner West, the Northern Beaches, Parramatta and Western Sydney). Victoria centres on Melbourne and its suburbs, plus Geelong. Queensland spreads across Brisbane, the Gold Coast and the Sunshine Coast. Western Australia centres on Perth, South Australia on Adelaide, with Canberra in the ACT, Hobart in Tasmania and Darwin in the Northern Territory. We have dedicated pages for [Sydney](/locations/australia/sydney/) and [Melbourne](/locations/australia/melbourne/).',
  rules='A few Australian details shape the work. A .com.au domain needs an ABN or ACN, and buyers trust it more than a .com. Tradies are often found through hipages as well as Google, and reviews on Google and ProductReview.com.au carry weight. Listings in Yellow Pages and True Local must match your name, address and phone number exactly. Email marketing must follow the Spam Act, and tracking should respect the Privacy Act.',
  tz='Our team works US business hours, which overlap with Australian mornings. Calls are booked in your local time, and reports arrive by email so nothing waits for a meeting.',
  faq=[
   ('Do you work with businesses in Australia?', 'Yes. We work remotely with businesses in every Australian state and territory. Your plan is built for google.com.au, with Australian spelling, Australian directories and review sites, and Google Business Profile work for each real location. Calls are booked in your local time and reporting is sent by email every month.'),
   ('How much does SEO cost for an Australian business?', 'RankEmpire plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Plans are priced and billed in US dollars, so the amount in Australian dollars depends on the exchange rate on the day. Every plan starts with a free audit returned in 2 business days.'),
   ('Can an overseas agency rank a site on google.com.au?', 'Yes. Google ranks pages on relevance, quality and local signals, not on where the agency sits. What matters is that the work is done for the Australian market: Australian spelling and terms, suburb-level targeting, Australian reviews and listings, and a verified Google Business Profile for each location you serve.'),
   ('Do I need a .com.au domain to rank in Australia?', 'No, but it helps. A .com.au shows Google and buyers that the business is Australian, and it requires an ABN or ACN to register. A .com can still rank well with clear Australian signals: a local address or service area, an Australian phone number, local reviews and links from Australian sites.'),
   ('How long does SEO take in Australia?', 'Google Maps and suburb-level searches often move within 60 to 90 days. Competitive searches in Sydney and Melbourne usually take four to six months or longer, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls and enquiries.'),
  ]),
 'canada': dict(
  name='Canada', short='Canada', country='Canada', locale='en_CA', colors=('#ec4e3b', '#e37a38'),
  title='SEO Company Canada: SEO, AEO and GEO',
  desc='SEO company for Canadian businesses in Toronto, Vancouver, Montreal and Calgary: local SEO, Google Maps and AI search from $599 a month. Free audit.',
  h1=('', 'SEO company', ' for Canadian businesses, from Toronto to Vancouver'),
  lead='One senior SEO team for businesses in every Canadian province, with a plan built for google.ca, in English and in French where your customers need it.',
  pill='Canada', chips=['Toronto', 'Vancouver', 'Montreal', 'Calgary', 'Ottawa'],
  facts=[('10', 'Provinces covered'), ('2', 'Languages planned for'), ('1', 'Senior strategist per account'), ('599', 'Plans from, USD per month')],
  q='Who is a good SEO company for Canadian businesses?',
  answer='RankEmpire is an SEO company that works with Canadian businesses in Toronto, Vancouver, Montreal, Calgary, Ottawa and beyond. We run local SEO, Google Business Profile work, content, reviews and AI search optimization for google.ca, with French pages planned where customers search in French. Plans start at $599 a month in US dollars, with a free audit.',
  kw=('seo company canada', ['seo agency canada', 'seo services canada', 'canadian seo company', 'seo experts canada']),
  who='Canadian businesses that want more calls and leads from Google: home services and contractors, clinics, law firms, real estate teams, e-commerce stores and B2B companies. It also suits US companies selling into Canada, and Canadian companies that want customers in the United States.',
  how='Google handles most Canadian searches, and google.ca prefers Canadian sites, Canadian reviews and Canadian spelling ("colour", "centre"). Canada has two search markets in one country. Outside Quebec, people search in English. In Quebec, most searches are in French, and they are written differently from the French used in France. Climate shapes demand too: furnace repair, snow removal and winter tyre searches rise sharply from October, while landscaping and air conditioning peak in a short summer.',
  regions='We plan Canada province by province. Ontario centres on the Greater Toronto Area (Toronto, Mississauga, Brampton, Markham) plus Ottawa and Hamilton. British Columbia centres on Metro Vancouver (Vancouver, Surrey, Burnaby) and Victoria. Alberta has two strong markets in Calgary and Edmonton. Quebec centres on Montreal and Quebec City and needs French pages. The Prairies (Winnipeg, Saskatoon, Regina) and Atlantic Canada (Halifax) are smaller markets where good local SEO wins quickly. We have dedicated pages for [Toronto](/locations/canada/toronto/) and [Vancouver](/locations/canada/vancouver/).',
  rules='A few Canadian details shape the work. Businesses that operate in Quebec must offer their website in French under the Charter of the French Language, so French pages there are a legal matter as well as an SEO one. Email marketing must follow the CASL anti-spam law. A .ca domain is only available to those with a Canadian presence, which makes it a trust signal. Contractors are often found through HomeStars as well as Google, and listings on YellowPages.ca must match your details exactly.',
  tz='Our team works US business hours, which line up with Canadian business hours from Atlantic to Pacific time. Calls are booked in your local time, and reports arrive by email every month.',
  faq=[
   ('Do you work with businesses in Canada?', 'Yes. We work remotely with businesses in every Canadian province. Your plan is built for google.ca, with Canadian spelling, Canadian directories and review sites, and Google Business Profile work for each real location. Our working hours match Canadian business hours, and reporting is sent by email every month.'),
   ('How much does SEO cost for a Canadian business?', 'RankEmpire plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Plans are priced and billed in US dollars, so the amount in Canadian dollars depends on the exchange rate on the day. Every plan starts with a free audit returned in 2 business days.'),
   ('Do I need French pages for SEO in Canada?', 'If you serve Quebec, yes. Most searches there are in French, and businesses operating in Quebec are required to offer their website in French. French pages should be written by a fluent Canadian French writer, not machine translated, and linked to the English versions so Google shows each searcher the right language.'),
   ('Can a US agency rank a site on google.ca?', 'Yes. Google ranks pages on relevance, quality and local signals, not on where the agency sits. What matters is that the work is done for the Canadian market: Canadian spelling, prices in Canadian dollars, Canadian reviews and listings, and a verified Google Business Profile for each location you serve.'),
   ('How long does SEO take in Canada?', 'Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches in Toronto and Vancouver usually take four to six months or longer, because many established businesses compete for them. Smaller cities often move faster. Progress shows first as impressions in Search Console, then rankings, then calls.'),
  ]),
 'germany': dict(
  name='Germany', short='Germany', country='Germany', locale='en_US', colors=('#e0a800', '#ec4e3b'),
  title='SEO Agency Germany: English and German SEO',
  desc='SEO agency for businesses in Germany and for brands entering the German market: SEO, AEO and AI search for google.de from $599 a month. Free audit.',
  h1=('', 'SEO agency', ' for Germany, from Berlin to Munich'),
  lead='One senior SEO team for businesses in Germany and for international brands entering the German market, with a plan built for google.de.',
  pill='Germany', chips=['Berlin', 'Munich', 'Hamburg', 'Frankfurt', 'Cologne'],
  facts=[('16', 'Federal states covered'), ('2', 'Languages planned for'), ('1', 'Senior strategist per account'), ('599', 'Plans from, USD per month')],
  q='Who is a good SEO agency for Germany?',
  answer='RankEmpire is an SEO agency that works with businesses in Germany and with international brands entering the German market. We run technical SEO, local SEO, Google Business Profile work, content planning and AI search optimization for google.de, in English and German. Plans start at $599 a month in US dollars, with a free audit in 2 business days.',
  kw=('seo agency germany', ['seo company germany', 'seo services germany', 'german seo agency', 'seo germany english']),
  who='Three kinds of business. German companies that sell to English-speaking markets and want customers in the United States, the UK or worldwide. International companies that want to reach buyers in Germany. And English-speaking businesses based in Germany, from Berlin startups to relocation, legal and medical services for expats.',
  how='Google handles most German searches, and google.de strongly prefers German-language pages for German searchers. Machine-translated text rarely ranks or converts, because German buyers expect precise, formal and detailed writing, usually in the polite "Sie" form. German search terms are also built differently: long compound words such as "Steuerberatung" matter, and the literal translation of an English keyword is often not what people type. Germany is decentralised, with no single dominant city, so local SEO is planned city by city.',
  regions='We plan Germany by federal state and city. Berlin is the startup and international capital, with many English-language searches. Bavaria centres on Munich and Nuremberg, with strong industry and high buying power. Hamburg leads the north in trade and media. Hesse centres on Frankfurt, the finance hub. North Rhine-Westphalia is the most populous state, with Cologne, Düsseldorf, Dortmund and Essen close together. Baden-Württemberg centres on Stuttgart and its engineering firms. City pages for Berlin, Munich, Hamburg and Frankfurt are planned next.',
  rules='Germany has stricter rules than most markets. Every commercial website needs an Impressum (a legal notice with the company\'s details) and a privacy policy, and competitors can and do send legal warnings when they are missing. Cookie consent must be collected before tracking starts under the GDPR, so analytics is set up with consent in mind. Reviews on Google, ProvenExpert and Trusted Shops build trust, and listings on Gelbe Seiten, Das Örtliche and 11880 must match your details. A .de domain is a strong trust signal.',
  tz='Our team works US business hours, which overlap with German afternoons. Calls are booked in Central European Time and held in English, and reports arrive by email every month.',
  faq=[
   ('Do you work with businesses in Germany?', 'Yes. We work remotely with businesses across Germany and with international brands entering the German market. Strategy, technical SEO and reporting are run in English. Your plan is built for google.de, with German directories and review sites and Google Business Profile work for each real location.'),
   ('Do I need German pages to rank in Germany?', 'For German buyers, yes. Google.de shows German pages for German searches, and English pages rarely appear. German pages should be written by a native German writer, not machine translated, and linked to the English versions with hreflang tags so each searcher sees the right language. English pages still work for expat and international audiences.'),
   ('How much does SEO cost for a business in Germany?', 'RankEmpire plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Plans are priced and billed in US dollars, so the amount in euros depends on the exchange rate on the day. Every plan starts with a free audit returned in 2 business days.'),
   ('What legal pages does a German website need for SEO?', 'An Impressum and a privacy policy are required for commercial websites, and a cookie consent banner is needed before analytics or marketing cookies are set. They do not raise rankings directly, but missing them risks legal warnings and makes German buyers distrust the site. Please have a German lawyer review the final wording.'),
   ('Can you help a German company get customers in the United States?', 'Yes, and it is the work we know best. We research how American buyers search, build English pages around those terms, set up US business listings and reviews, and earn links from US websites. The German and US versions of your site are linked correctly so each country sees its own pages.'),
  ]),
 'uae': dict(
  name='the UAE', short='UAE', country='United Arab Emirates', locale='en_US', colors=('#e37a38', '#4a9f5f'),
  title='SEO Agency Dubai, UAE: SEO, AEO and GEO',
  desc='SEO agency for businesses in Dubai, Abu Dhabi and Sharjah: local SEO, Google Maps and AI search in English and Arabic from $599 a month. Free audit.',
  h1=('', 'SEO agency', ' for Dubai and the UAE'),
  lead='One senior SEO team for businesses in Dubai, Abu Dhabi, Sharjah and the northern emirates, with a plan built for google.ae in English and Arabic.',
  pill='United Arab Emirates', chips=['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman', 'Ras Al Khaimah'],
  facts=[('7', 'Emirates covered'), ('2', 'Languages planned for'), ('1', 'Senior strategist per account'), ('599', 'Plans from, USD per month')],
  q='Who is a good SEO agency in Dubai and the UAE?',
  answer='RankEmpire is an SEO agency that works with businesses in Dubai, Abu Dhabi, Sharjah and across the UAE. We run local SEO, Google Business Profile and Maps work, content, reviews and AI search optimization for google.ae, planned in English and Arabic. Plans start at $599 a month in US dollars, with a free audit in 2 business days.',
  kw=('seo agency dubai', ['seo company dubai', 'seo services dubai', 'seo agency uae', 'seo company uae']),
  who='UAE businesses that want more calls, WhatsApp messages and enquiries from Google: real estate brokers, clinics and aesthetic centres, restaurants, car rental and auto services, home maintenance, legal and business setup consultants, and e-commerce stores. It also suits international brands entering the Gulf market.',
  how='Google handles nearly all UAE searches. The audience is unusual: most residents are expatriates, so people search in English, Arabic and many other languages, often for the same service. English pages reach the largest share of buyers, and Arabic pages reach Emirati and Arab customers who are often high-value clients. Search is strongly mobile and map-led, and most leads arrive by phone call or WhatsApp, not by form, so tracking must count those. Demand shifts during Ramadan, when searches move to later hours.',
  regions='We plan the UAE emirate by emirate. Dubai is the largest and most competitive market, and is best targeted by area: Downtown and Business Bay, Dubai Marina and JLT, Jumeirah, Deira and Bur Dubai, and Al Quoz for trade and auto services. Abu Dhabi, the capital, has its own competitors and a strong government and corporate market. Sharjah and Ajman are lower-cost markets where good local SEO wins quickly. Ras Al Khaimah, Fujairah and Umm Al Quwain are smaller again. We have dedicated pages for [Dubai](/locations/uae/dubai/) and [Abu Dhabi](/locations/uae/abu-dhabi/).',
  rules='A few UAE details shape the work. Google Business Profile verification may ask for business documents, so have your trade licence ready, and note that a free zone address and a mainland address serve different areas. Arabic pages need a proper right-to-left layout and a native writer, not machine translation. A .ae domain is a trust signal for local buyers. Reviews on Google drive most map rankings. Most businesses work Monday to Friday, and personal data is covered by the UAE data protection law.',
  tz='Our team works US business hours. Calls are booked in Gulf Standard Time at a time that suits you, and reports arrive by email so nothing waits for a meeting.',
  faq=[
   ('Do you work with businesses in Dubai and the UAE?', 'Yes. We work remotely with businesses in Dubai, Abu Dhabi, Sharjah and the other emirates. Your plan is built for google.ae, with Google Business Profile and Maps work for each real location, review building, and pages in English and Arabic where your customers need them. Calls are booked in Gulf Standard Time.'),
   ('How much does SEO cost in Dubai?', 'RankEmpire plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Plans are priced and billed in US dollars; the dirham is pegged to the dollar, so the cost in AED stays steady. Every plan starts with a free audit returned in 2 business days.'),
   ('Do I need Arabic pages for SEO in the UAE?', 'It depends on your customers. English pages reach most residents. Arabic pages reach Emirati and Arab buyers, face less competition and often bring high-value clients. If you add Arabic, it should be written by a native writer with a proper right-to-left layout and linked to the English version with hreflang tags.'),
   ('Can an overseas agency rank a business in Dubai?', 'Yes. Google ranks pages on relevance, quality and local signals, not on where the agency sits. What matters is local work: a verified Google Business Profile at your real address, reviews from UAE customers, area-level pages for the parts of Dubai you serve, and links from UAE websites.'),
   ('How long does SEO take in Dubai?', 'Google Maps and area-level searches often move within 60 to 90 days. Competitive searches such as real estate, car rental and clinics in Dubai usually take six months or longer, because many well-funded firms compete for them. Progress shows first as impressions in Search Console, then rankings, then calls and WhatsApp messages.'),
  ]),
}

hero = open('components/pages/aeo/V0.tsx').read()
faqsrc = open('components/pages/locations__chicago/Faq.tsx').read()
G = json.load(open('content/guides.json')); A = json.load(open('content/answers.json'))
R = json.load(open('content/routes.json')); KT = json.load(open('content/keyword-targets.json'))


def check_links(text):
    for href in re.findall(r'\]\((/[^)]*)\)', text):
        slug = href.strip('/')
        assert slug in R or slug in EXPERTS or slug.replace('locations/', '') in COUNTRIES or slug.replace('locations/', '') in CITIES, ('dead link', href)


def build_hero(P, crumbs, media_label):
    v = hero
    v = v.replace('/img/m-ai.webp', f'/img/{P["media"]}.webp').replace('/img/m-ai.mp4', f'/img/{P["media"]}.mp4')
    v = v.replace('"--a1": "#e37a38", "--a2": "#ffd23f"', f'"--a1": "{P["colors"][0]}", "--a2": "{P["colors"][1]}"', 1)
    # breadcrumb
    nav = '<nav className="crumb" aria-label="Breadcrumb">\n          <a href="/">{"Home"}</a>\n'
    for label, href in crumbs[:-1]:
        nav += f'          <span className="sep">{{"/"}}</span>\n          <a href="{href}">{J(label)}</a>\n'
    nav += f'          <span className="sep">{{"/"}}</span>\n          <span aria-current="page">{J(crumbs[-1][0])}</span>\n        </nav>'
    v, n = re.subn(r'<nav className="crumb".*?</nav>', lambda m: nav, v, count=1, flags=re.S); assert n == 1
    v, n = re.subn(r'(<span className="eyb pill lt" data-r="">\s*<i></i>\s*)\{"[^"]*"\}', lambda m: m.group(1) + J(P['pill']), v, count=1); assert n == 1
    h1 = '<h1 data-r="">\n' + (f'              {J(P["h1"][0])}\n' if P['h1'][0] else '') + f'              <span className="acc">{J(P["h1"][1])}</span>\n              {J(P["h1"][2])}\n            </h1>'
    v, n = re.subn(r'<h1 data-r="">.*?</h1>', lambda m: h1, v, count=1, flags=re.S); assert n == 1
    v, n = re.subn(r'(<p className="lead" data-r="">\s*)\{"[^"]*"\}', lambda m: m.group(1) + J(P['lead']), v, count=1); assert n == 1
    v = v.replace('aria-label="Answer Engine Optimization"', f'aria-label={json.dumps(media_label)}', 1)
    chips = ''.join(f'                <span style={{{{"--i": "{i}"}} as React.CSSProperties}}>\n                  {J(c)}\n                </span>\n' for i, c in enumerate(P['chips']))
    v, n = re.subn(r'(<div className="yh-ch">\n).*?(              </div>)', lambda m: m.group(1) + chips + m.group(2), v, count=1, flags=re.S); assert n == 1
    cols = ['#ec4e3b', '#2b55e8', '#e37a38', '#4a9f5f']
    facts = ''.join(f'          <div style={{{{"--c": "{cols[i]}"}} as React.CSSProperties}}>\n            <b data-count="{k}" data-raw="{k}">{J(k)}</b>\n            <span>{J(l)}</span>\n          </div>\n' for i, (k, l) in enumerate(P['facts']))
    v, n = re.subn(r'(<div className="yfacts" data-r="">\n).*?(        </div>\n      </div>\n    </section>)', lambda m: m.group(1) + facts + m.group(2), v, count=1, flags=re.S); assert n == 1
    assert 'makes you the' not in v and 'Answer engine optimization puts' not in v and 'Deliverables listed' not in v, 'aeo text left in hero'
    return v


def build_faq(P, heading, intro):
    f = faqsrc.replace('{"SEO in Chicago: "}', J(heading), 1).replace('{"Questions Chicago business owners ask before hiring an SEO company."}', J(intro), 1)
    m = re.search(r'__html: ("(?:[^"\\]|\\.)*")', f); raw = json.loads(m.group(1))
    pre, arr = raw.split('window.FXDATA=', 1); data, rest = arr.split(';window.FXMAIL', 1)
    tags = json.loads(data)[0].get('t', [])
    fx = [{'c': 'general', 'q': nd(q), 'a': nd(a), 't': tags} for q, a in P['faq']]
    f = f.replace(m.group(1), json.dumps(pre + 'window.FXDATA=' + json.dumps(fx, ensure_ascii=False) + ';window.FXMAIL' + rest, ensure_ascii=False), 1)
    assert 'Chicago' not in f
    return f


def build_page(route, key, P, crumbs, svc, related_title, related, header, proof, book, person):
    url = f'{SITE}/{route}/'; full = P['title'] + ' | RankEmpire'
    assert len(full) <= 60, (route, len(full)); assert len(P['desc']) <= 155, (route, len(P['desc']))
    assert 40 <= len(P['answer'].split()) <= 62, (route, len(P['answer'].split()))
    for q, a in P['faq']: assert 40 <= len(a.split()) <= 80, (route, q, len(a.split()))
    cr = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}] +
          [{'@type': 'ListItem', 'position': i + 2, 'name': l, 'item': SITE + h if h else url} for i, (l, h) in enumerate(crumbs)]}
    fq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in P['faq']]}
    sj = lambda o: json.dumps(json.dumps(o, ensure_ascii=False), ensure_ascii=False)
    page = f'''import type {{ Metadata }} from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import OrgSchema from '@/components/seo/OrgSchema';
{"import PersonSchema from '@/components/seo/PersonSchema';" if person else ""}
import QuickAnswer from '@/components/seo/QuickAnswer';
import ProofStrip from '@/components/sections/ProofStrip';
import DeepGuide from '@/components/sections/DeepGuide';
import RelatedLinks from '@/components/sections/RelatedLinks';
import BookCall from '@/components/sections/BookCall';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';
import V0 from '@/components/pages/{key}/V0';
import Faq from '@/components/pages/{key}/Faq';

// Generated by scripts/gen-global.py. Edit the content there and run it again.
export const metadata: Metadata = {{
  title: {{ absolute: {json.dumps(full)} }},
  description: {json.dumps(P['desc'])},
  alternates: {{ canonical: {json.dumps(url)} }},
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: {{ type: 'website', siteName: 'RankEmpire', locale: '{P.get("locale", "en_US")}', title: {json.dumps(full)}, description: {json.dumps(P['desc'])}, url: {json.dumps(url)}, images: ["https://www.rankempire.us/img/{P['media']}.webp"] }},
  twitter: {{ card: 'summary_large_image', title: {json.dumps(full)}, description: {json.dumps(P['desc'])} }},
}};

export default function Page() {{
  return (
    <>
      <OrgSchema />
      {"<PersonSchema />" if person else ""}
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(cr)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(svc)} }}}} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{{{ __html: {sj(fq)} }}}} />
      <SkipLink />
      <Preloader />
      <Header active="{header}" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="{route}" />
        <ProofStrip context="{proof}" />
        <DeepGuide slug="{route}" />
        <RelatedLinks title={json.dumps(related_title)} items={{{json.dumps(related, ensure_ascii=False)}}} />
        <BookCall title={json.dumps(book)} />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}}
'''
    page = re.sub(r'\n\s*\n(\s*<script)', r'\n\1', page).replace("OrgSchema';\n\nimport", "OrgSchema';\nimport")
    # pages listed in content/noindex.json stay live but are held out of search
    if route in json.load(open('content/noindex.json')): page = page.replace('robots: "index,follow,max-image-preview:large,max-snippet:-1"', 'robots: "noindex,follow"')
    os.makedirs(f'app/{route}', exist_ok=True); open(f'app/{route}/page.tsx', 'w').write(page)
    A[route] = {'q': P['q'], 'a': nd(P['answer']), 'description': P['desc']}
    if route not in R: R.append(route)
    KT[f'/{route}/'] = [P['kw'][0], P['kw'][1]]
    print('built', route, len(full), len(P['desc']), len(P['answer'].split()))


# ---------- expert pages ----------
ELABEL = {'seo-experts': 'SEO experts', 'aeo-experts': 'AEO experts', 'geo-experts': 'GEO experts'}
EREL = {'seo-experts': [('/seo-services/', 'SEO Services'), ('/seo-consulting/', 'SEO Consulting'), ('/seo-audit/', 'SEO Audit')],
        'aeo-experts': [('/aeo/', 'Answer Engine Optimization'), ('/blog/how-to-show-up-in-google-ai-overviews/', 'Guide: Google AI Overviews'), ('/seo-audit/', 'SEO Audit')],
        'geo-experts': [('/geo/', 'Generative Engine Optimization'), ('/blog/ai-search-optimization/', 'Guide: AI Search Optimization'), ('/blog/ai-agent-optimization/', 'Guide: AI Agent Optimization')]}
for slug, P in EXPERTS.items():
    P['pill'] = P['name']; key = slug; d = f'components/pages/{key}'; os.makedirs(d, exist_ok=True)
    crumbs = [('SEO Services', '/seo-services/'), (P['name'], None)]
    open(f'{d}/V0.tsx', 'w').write(build_hero(P, [(l, h) for l, h in crumbs], P['name']))
    open(f'{d}/Faq.tsx', 'w').write(build_faq(P, f'{P["name"]}: ', P['faqintro']))
    G[slug] = {'title': P['gtitle'], 'intro': nd(P['gintro']), 'sections': [{'h': h, 'p': nd(p)} for h, p in P['sections']]}
    for _, p in P['sections']: check_links(p)
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': P['name'], 'serviceType': P['service'], 'provider': {'@id': SITE + '/#org'},
           'areaServed': {'@type': 'Country', 'name': 'United States'}, 'url': f'{SITE}/{slug}/', 'description': P['desc'],
           'offers': {'@type': 'Offer', 'price': '599', 'priceCurrency': 'USD', 'description': 'Plans from $599 per month'}}
    related = [{'href': f'/{s}/', 'label': ELABEL[s][0:3] + ' Experts'} for s in EXPERTS if s != slug] + [{'href': h, 'label': l} for h, l in EREL[slug]] + \
              [{'href': '/our-team/', 'label': 'Meet the team'}, {'href': '/case-studies/', 'label': 'Verified client results'}, {'href': '/seo-packages/', 'label': 'Plans and pricing'}]
    for it in related: check_links(f']({it["href"]})')
    build_page(slug, key, P, crumbs, svc, 'More from our experts', related, 'services', ELABEL[slug], f'Book a free call with our {ELABEL[slug]}', True)

# ---------- country pages ----------
for slug, P in COUNTRIES.items():
    route = f'locations/{slug}'; key = f'locations__{slug}'; d = f'components/pages/{key}'; os.makedirs(d, exist_ok=True)
    P['media'] = 'm-local'
    crumbs = [('Locations', '/locations/'), (P['country'], None)]
    open(f'{d}/V0.tsx', 'w').write(build_hero(P, crumbs, f'Local SEO in {P["name"]}'))
    open(f'{d}/Faq.tsx', 'w').write(build_faq(P, f'SEO in {P["name"]}: ', f'Questions business owners in {P["name"]} ask before hiring an SEO agency.'))
    others = ', '.join(f'[{c["country"]}](/locations/{s}/)' for s, c in COUNTRIES.items() if s != slug)
    secs = [
     ('Who it is for', P['who']),
     (f'How search works in {P["name"]}', P['how']),
     ('Regions and cities we cover', P['regions']),
     ('Local rules, directories and trust signals', P['rules']),
     ('What we do each month', 'Every plan follows the same five steps. 1. A free audit of your website, Google Business Profile and competitors, returned in 2 business days. 2. A 90-day roadmap that ranks fixes and pages by impact. 3. Technical fixes, service pages and area pages for the places you really serve. 4. Reviews, listings and links from local sites. 5. Monthly Search Console reporting of rankings, calls and leads. Answer engine and AI search work is included; see our [SEO experts](/seo-experts/), [AEO experts](/aeo-experts/) and [GEO experts](/geo-experts/).'),
     ('What it costs', COST.format(extra=USD)),
     ('Working together across time zones', P['tz'] + ' You can [book a free call](/book-a-call/) at a time that suits you.'),
     ('Results we can show', RESULTS + ' These results come from our client work to date and are not specific to one country.'),
     ('Other countries we work in', f'The United States is our home market, with pages for [29 US cities](/locations/). We also work with businesses in {others}. If you sell in several countries, our [international SEO](/international-seo/) service plans the languages, domains and hreflang tags that keep each market separate.'),
    ]
    for _, p in secs: check_links(p)
    G[route] = {'title': f'SEO in {P["name"]}: how it works and what it costs', 'intro': nd(f'How search works in {P["name"]}, the regions we plan for, the local rules that matter and what our plans cost.'), 'sections': [{'h': h, 'p': nd(p)} for h, p in secs]}
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': f'SEO services in {P["name"]}', 'serviceType': 'Search engine optimization', 'provider': {'@id': SITE + '/#org'},
           'areaServed': {'@type': 'Country', 'name': P['country']}, 'url': f'{SITE}/{route}/', 'description': P['desc'],
           'offers': {'@type': 'Offer', 'price': '599', 'priceCurrency': 'USD', 'description': 'Plans from $599 per month, billed in US dollars'}}
    related = [{'href': f'/locations/{k}/', 'label': f'SEO in {c["name"]}'} for k, c in CITIES.items() if k.startswith(slug + '/')] + \
              [{'href': f'/locations/{s}/', 'label': f'SEO in {c["name"]}'} for s, c in COUNTRIES.items() if s != slug] + \
              [{'href': '/locations/', 'label': 'US cities we serve'}, {'href': '/international-seo/', 'label': 'International SEO'}, {'href': '/seo-experts/', 'label': 'Our SEO experts'}, {'href': '/seo-packages/', 'label': 'Plans and pricing'}]
    build_page(route, key, P, crumbs, svc, 'Other markets and services', related, 'locations', f'{P["short"]} SEO', f'Book a free {P["short"]} SEO call', False)


# ---------- international city pages ----------
for ck, P in CITIES.items():
    cslug, city = ck.split('/'); CO = COUNTRIES[cslug]
    route = f'locations/{ck}'; key = f'locations__{cslug}__{city}'; d = f'components/pages/{key}'; os.makedirs(d, exist_ok=True)
    P['media'] = 'm-local'; P['pill'] = f'{P["name"]}, {CO["country"]}'; P['locale'] = CO['locale']
    crumbs = [('Locations', '/locations/'), (CO['country'], f'/locations/{cslug}/'), (P['name'], None)]
    open(f'{d}/V0.tsx', 'w').write(build_hero(P, crumbs, f'Local SEO in {P["name"]}'))
    open(f'{d}/Faq.tsx', 'w').write(build_faq(P, f'SEO in {P["name"]}: ', f'Questions {P["name"]} business owners ask before hiring an SEO agency.'))
    sib = [(k, c) for k, c in CITIES.items() if k.startswith(cslug + '/') and k != ck]
    sibtxt = ' We also have a page for ' + ' and '.join(f'[{c["name"]}](/locations/{k}/)' for k, c in sib) + '.' if sib else ''
    secs = [
     ('Who it is for', P['who']),
     (f'How search works in {P["name"]}', P['market']),
     (f'{P["name"]} areas we plan for', P['areas']),
     ('Local directories, reviews and trust signals', P['trust']),
     (f'A first 90 days in {P["name"]}', P['plan']),
    ] + P.get('extra', []) + [
     ('What it costs', COST.format(extra=USD)),
     ('Working together across time zones', CO['tz'] + ' You can [book a free call](/book-a-call/) at a time that suits you.'),
     ('Results we can show', RESULTS + f' These results come from our client work to date and are not from {P["name"]} clients.'),
     (f'More on SEO in {CO["name"]}', f'This page is part of our guide to [SEO in {CO["name"]}](/locations/{cslug}/), which covers the national picture: how {CO["name"]} search results differ, the rules that apply and the other regions we plan for.{sibtxt} For brands selling in several countries, see [international SEO](/international-seo/).'),
    ]
    for _, p in secs: check_links(p)
    G[route] = {'title': f'SEO in {P["name"]}: the local market and the plan', 'intro': nd(f'How search works in {P["name"]}, the areas we plan for, the local trust signals that matter and what the first 90 days look like.'), 'sections': [{'h': h, 'p': nd(p)} for h, p in secs]}
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': f'SEO services in {P["name"]}', 'serviceType': 'Search engine optimization', 'provider': {'@id': SITE + '/#org'},
           'areaServed': {'@type': 'City', 'name': P['name'], 'containedInPlace': {'@type': 'Country', 'name': CO['country']}}, 'url': f'{SITE}/{route}/', 'description': P['desc'],
           'offers': {'@type': 'Offer', 'price': '599', 'priceCurrency': 'USD', 'description': 'Plans from $599 per month, billed in US dollars'}}
    related = [{'href': f'/locations/{cslug}/', 'label': f'SEO in {CO["name"]}'}] + [{'href': f'/locations/{k}/', 'label': f'SEO in {c["name"]}'} for k, c in CITIES.items() if k != ck] + \
              [{'href': '/local-seo/', 'label': 'Local SEO services'}, {'href': '/google-business-profile-seo/', 'label': 'Google Business Profile SEO'}, {'href': '/seo-packages/', 'label': 'Plans and pricing'}]
    for it in related: check_links(f']({it["href"]})')
    build_page(route, key, P, crumbs, svc, f'More markets and services', related, 'locations', f'{P["name"]} SEO', f'Book a free {P["name"]} SEO call', False)

json.dump(G, open('content/guides.json', 'w'), indent=2, ensure_ascii=False); open('content/guides.json', 'a').write('\n')
json.dump(A, open('content/answers.json', 'w'), indent=2, ensure_ascii=False); open('content/answers.json', 'a').write('\n')
json.dump(R, open('content/routes.json', 'w'), indent=1); open('content/routes.json', 'a').write('\n')
json.dump(KT, open('content/keyword-targets.json', 'w'), indent=1, ensure_ascii=False); open('content/keyword-targets.json', 'a').write('\n')
