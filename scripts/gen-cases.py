# Adds client Search Console reports 10 to 20 to the case studies hub and builds one page per report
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
VERIFY = ('Every image on this page is the client\'s own Google Search Console performance report, shown as Search Console displays it. No number has been edited, no period has been hidden, and nothing is estimated. '
          'Clicks and impressions are counted by Google, not by us. We share Search Console access or screenshots only with the client\'s permission. You can see the other reports on our [case studies](/case-studies/) page.')

SUMMARY_ONLY = ('The image is the comparison summary from Search Console: total clicks and total impressions for the last 28 days and for the 28 days before. It does not show the daily graph, the click-through rate, the average position or the searches behind the totals, so we do not quote any of those here. '
                'Reports with the full graph are on our [case studies](/case-studies/) page.')
VERIFY_SUMMARY = ('The image on this page is taken from the client\'s own Google Search Console, shown as Search Console displays it. No number has been edited and nothing is estimated. '
                  'Clicks and impressions are counted by Google, not by us. The growth figures in the text are worked out from the two totals in the image. We share Search Console access or screenshots only with the client\'s permission. You can see the other reports on our [case studies](/case-studies/) page.')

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

VISIBILITY = ('Impressions come before clicks. Google first shows a page for a search, then watches how it performs, then moves it up or down. A site that is gaining impressions quickly at positions beyond page one is at the stage where the next block of work, stronger pages for the best searches, internal links and earned links, turns visibility into visits. Our guide on [how long SEO takes to work](/blog/how-long-does-seo-take/) explains the stages.')
CASES += [
 dict(num='14', slug='189k-impressions-28-days', src='c14.webp', img='r-gsc15.webp', name='New visibility, 28 days',
  extra=('c14b.webp', 'r-gsc15b.webp', 'Google Search Console 24 hour view for the same client account: 11.9K impressions, 1 click and 28.8 average position, shown hour by hour.', 'The 24 hour view on 6 December 2026: 11.9K impressions, shown hour by hour.'),
  title='Case Study: 189K Impressions in 28 Days', card='From Zero to 189K Impressions in 28 Days',
  desc='Verified Google Search Console report from a client account: 189K impressions and 24.8 average position in 28 days, from a standing start. Clicks: 7.',
  h1='From zero to 189K impressions in 28 days',
  lead='A client account whose Search Console data begins in mid November 2026. Within three weeks Google was showing it thousands of times a day. Clicks have not followed yet, and we say so.',
  metrics=[('189', 'K', 'Total impressions'), ('11.9', 'K', 'Impressions in the latest 24 hours'), ('24.8', '', 'Average position'), ('7', '', 'Clicks so far')],
  tags=['Client account', 'Search type: Web', '28 days to 5 Dec 2026'],
  badgeA=('189K impressions', 'in 28 days'), badgeB=('Visibility stage', 'clicks come next'),
  q='How quickly can a new site start showing in Google?',
  answer='In the 28 days to 5 December 2026, this client account went from no search visibility to 189K impressions in Google Search, at an average position of 24.8. It earned 7 clicks in that time, so this is a visibility result, not a traffic result yet. The figures come from the client\'s Search Console report.',
  sections=[
   ('The result in numbers', 'In the 28 days to 5 December 2026 the site was shown 189,000 times in Google Search at an average position of 24.8. It received 7 clicks, which Search Console rounds to a 0% click-through rate. The graph begins on 17 November 2026, so nearly all of this happened in under three weeks.'),
   ('What the graph shows', 'From 17 to 28 November impressions sit close to the baseline while clicks arrive one or two at a time. On 29 November impressions jump, and on 30 November they peak at more than 50,000 in a single day. The following two days stay between 30,000 and 40,000, then the line settles at a lower level of several thousand a day. A second report, the 24 hour view shown below the headline numbers, confirms that level: 11,900 impressions in a day at an average position of 28.8, spread evenly across the hours.'),
   ('What these numbers mean, honestly', 'This is an early-stage result and we present it as one. An average position of 24.8 is page three, where almost nobody clicks, which is why 189,000 impressions produced only 7 visits. What the report does prove is that Google has crawled and indexed the site and is testing it for a large number of searches very soon after launch. The late November spike is typical of that testing: Google shows a new site widely for a few days, measures the response, then settles on a more modest level.'),
   ('What comes next on an account like this', VISIBILITY),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
 dict(num='15', slug='159k-impressions-28-days', src='c15.webp', img='r-gsc16.webp', name='Rising impressions, 28 days',
  title='Case Study: 159K Impressions in 28 Days', card='Daily Impressions Nearly Tripled in 28 Days',
  desc='Verified Google Search Console report from a client account: 159K impressions in 28 days, with daily impressions rising from about 3K to over 8K.',
  h1='159K impressions in 28 days, with daily impressions nearly tripled',
  lead='A client account where Google went from showing the site about 3,000 times a day to more than 8,000 times a day inside four weeks. Rankings are still deep, and clicks are still few.',
  metrics=[('159', 'K', 'Total impressions'), ('14', '', 'Total clicks'), ('74.9', '', 'Average position'), ('28', ' days', 'Reporting period')],
  tags=['Client account', 'Search type: Web', '28 days, 8 Nov to 5 Dec 2026'],
  badgeA=('159K impressions', 'in 28 days'), badgeB=('About 3K to 8K a day', 'daily impressions'),
  q='What does early SEO progress look like in Search Console?',
  answer='Between 8 November and 5 December 2026, this client account was shown 159K times in Google Search, and daily impressions rose from about 3,000 to more than 8,000. Average position was 74.9 and the site earned 14 clicks, so this is early visibility, not traffic yet. The figures come from the client\'s Search Console report.',
  sections=[
   ('The result in numbers', 'Between 8 November and 5 December 2026 the site was shown 159,000 times in Google Search and received 14 clicks, at an average position of 74.9. Search Console rounds the click-through rate to 0%.'),
   ('What the graph shows', 'For the first twelve days impressions run between about 2,000 and 3,500 a day. From 19 November the line starts to climb and does not fall back: about 5,000 a day by 20 November, about 9,000 by 26 November and a peak near 10,000 on 30 November. The final week holds between 8,000 and 9,500 a day. Clicks appear as single visits on scattered days, with three days reaching two or three clicks.'),
   ('What these numbers mean, honestly', 'An average position of 74.9 means the site is mostly on pages seven and eight of Google, far from where clicks happen. So this report is not evidence of traffic, and we do not present it as that. It is evidence of the first stage: Google is indexing more of the site and matching it to more searches each week, and the rise has held for more than two weeks instead of spiking and vanishing. The work now is to move the most valuable of those searches from deep pages toward page one.'),
   ('Why impressions rise before clicks', VISIBILITY),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
 dict(num='16', slug='4-86k-clicks-15-percent-ctr', src='c16.webp', img='r-gsc17.webp', name='High-CTR account, 28 days',
  extra=('c16b.webp', 'r-gsc17b.webp', 'Google Search Console 7 day view for the same client account: 1.17K clicks, 10K impressions, 11.7% CTR and 9.5 average position.', 'The 7 day view, 29 November to 5 December 2026: 1.17K clicks from 10K impressions.'),
  title='Case Study: 4.86K Clicks at a 15.1% CTR', card='4.86K Clicks at a 15.1% CTR in 28 Days',
  desc='Verified Google Search Console report from a client account: 4.86K clicks, 32.2K impressions, 15.1% CTR and 7.5 average position in 28 days.',
  h1='4.86K clicks at a 15.1% click-through rate in 28 days',
  lead='A client account where about one in seven Google impressions became a visit, with impressions close to doubling across the four weeks.',
  metrics=[('4.86', 'K', 'Total clicks from Google'), ('32.2', 'K', 'Total impressions'), ('15.1', '%', 'Average click-through rate'), ('7.5', '', 'Average position')],
  tags=['Client account', 'Search type: Web', '28 days, 8 Nov to 5 Dec 2026'],
  badgeA=('15.1% CTR', '28-day average'), badgeB=('Avg. position 7.5', 'page one average'),
  q='What does a strong month in Google Search look like?',
  answer='Between 8 November and 5 December 2026, this client account earned 4.86K clicks from 32.2K impressions in Google Search. That is a 15.1% click-through rate at an average position of 7.5, with 110 to 240 visits a day. In the final 7 days it earned 1.17K clicks. The figures come from the client\'s Search Console report.',
  sections=[
   ('The result in numbers', 'Between 8 November and 5 December 2026 the site received 4,860 clicks from 32,200 impressions in Google Search. The average click-through rate was 15.1% and the average position was 7.5. A second report covers the last seven of those days, 29 November to 5 December: 1,170 clicks from 10,000 impressions, an 11.7% click-through rate at an average position of 9.5.'),
   ('What the graph shows', 'Clicks stay in a band between about 110 and 240 a day for the whole month, with the best day, close to 240 clicks, at the end of November. Impressions tell the growth story. They begin near 700 a day, pass 1,200 by mid November and reach about 1,600 at the end of the month, roughly double the starting level.'),
   ('What these numbers mean, honestly', 'A 15.1% click-through rate at an average position of 7.5 is far above what page one results usually earn, which means the site holds top positions for the searches that bring most of its visits. The last seven days show a lower rate, 11.7%, and a lower average position, 9.5. That is what growth looks like in this report: Google started showing the site for more and broader searches, where it ranks lower, so impressions grew faster than clicks. Clicks in the final days were also below the late November peak, and we show that as it is.'),
   ('How click-through rate is kept high', 'Three things keep click-through rate high as a site grows. Titles that state exactly what the page gives the searcher. Descriptions that answer the question in a sentence. Structured data that earns extra detail in the result. Our [on-page SEO](/on-page-seo/) work covers all three, and our free [meta tag checker](/seo-tools/meta-tag-checker/) shows how your own pages appear in Google.'),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
 dict(num='17', slug='41k-impressions-4-months', src='c17.webp', img='r-gsc18.webp', name='Breakout account, 4 months',
  extra=('c17b.webp', 'r-gsc18b.webp', 'Google Search Console 3 month view for the same client account: 135 clicks, 40.2K impressions, 0.3% CTR and 42 average position.', 'The 3 month view, 6 September to 5 December 2026: 135 clicks from 40.2K impressions.'),
  title='Case Study: 41.7K Impressions in 4 Months', card='From a Flat Line to 41.7K Impressions in 4 Months',
  desc='Verified Google Search Console report from a client account: 171 clicks, 41.7K impressions and 42.6 average position in 4 months, most of it in November.',
  h1='From a flat line to 41.7K impressions in 4 months',
  lead='A client account that showed almost no movement for three months, then broke out in November 2026 with daily impressions climbing from under 100 to more than 1,300.',
  metrics=[('41.7', 'K', 'Total impressions'), ('171', '', 'Total clicks from Google'), ('0.4', '%', 'Average click-through rate'), ('42.6', '', 'Average position')],
  tags=['Client account', 'Search Console report', '4 months, Aug to Dec 2026'],
  badgeA=('41.7K impressions', 'most of it in November'), badgeB=('Under 100 to 1,300 a day', 'daily impressions'),
  q='How long before SEO work shows up in Search Console?',
  answer='Across four months, from 9 August to 4 December 2026, this client account earned 171 clicks and 41.7K impressions at an average position of 42.6. For the first three months impressions stayed under 100 a day. In November they climbed past 1,300 a day. The figures come from the client\'s Google Search Console report.',
  sections=[
   ('The result in numbers', 'Between 9 August and 4 December 2026 the site received 171 clicks from 41,700 impressions in Google Search, a 0.4% click-through rate at an average position of 42.6. The three month view of the same account, 6 September to 5 December, shows 135 clicks from 40,200 impressions. Put together, the two reports show that almost all of the impressions arrived in the final weeks.'),
   ('What the graph shows', 'From August to late October the impressions line barely leaves the baseline, while clicks come in ones and twos, with a few days of four or five. In the second week of November impressions start to rise, reach about 1,300 a day by the middle of the month, and peak above 3,000 on a single day in late November. Clicks rise with them: the best day of the whole period, six clicks, falls in late November, and most days in the final three weeks show two to five.'),
   ('What these numbers mean, honestly', 'These are small numbers. An average position of 42.6 is page five, so most of these impressions are for searches where the site is not yet competitive, and 171 clicks in four months is a modest total. The value of the report is the change in direction. After three flat months, Google began showing the site more than ten times as often, and clicks moved up at the same time. That is the moment an SEO programme starts to pay back, and it usually arrives later than owners hope.'),
   ('Why the flat months matter', 'Almost every SEO programme has a quiet start. Google has to crawl and index the fixed and new pages, then test them on small numbers of searches before it trusts them with more. The flat months are when the foundations are laid. Our guide on [how long SEO takes to work](/blog/how-long-does-seo-take/) explains the timeline, and the [SEO ROI calculator](/seo-tools/seo-roi-calculator/) shows what added visits are worth.'),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY),
  ]),
 dict(num='18', slug='1-21k-clicks-28-days', src='c18.webp', img='r-gsc19.webp', name='Clicks nearly doubled, 28 days',
  title='Case Study: Clicks Up 90% in 28 Days', card='1.21K Clicks in 28 Days, Up From 636',
  desc='Verified Google Search Console comparison from a client account: 1.21K clicks and 133K impressions in 28 days, up from 636 clicks and 51.9K.',
  h1='1.21K clicks in 28 days, up from 636 in the previous 28',
  lead='A client account where clicks from Google nearly doubled from one 28 day period to the next, while impressions grew to more than two and a half times their earlier level.',
  metrics=[('1.21', 'K', 'Clicks in 28 days'), ('133', 'K', 'Impressions in 28 days'), ('636', '', 'Clicks in the previous 28 days'), ('51.9', 'K', 'Impressions in the previous 28 days')],
  tags=['Client account', 'Search Console comparison', 'Last 28 days against the previous 28'],
  badgeA=('1.21K clicks', 'up from 636'), badgeB=('133K impressions', 'up from 51.9K'),
  q='How much can Google clicks grow in one month of SEO?',
  answer='In this client account, clicks from Google Search rose from 636 to 1.21K between one 28 day period and the next, an increase of about 90%. Impressions rose from 51.9K to 133K over the same comparison. The figures come from the comparison view in the client\'s own Search Console.',
  sections=[
   ('The result in numbers', 'In the latest 28 days the site received 1,210 clicks from Google Search and was shown 133,000 times. In the 28 days before that it received 636 clicks and was shown 51,900 times. Clicks are up by about 90% and impressions are about 2.6 times the earlier figure.'),
   ('What the comparison shows', 'Impressions grew faster than clicks. That is the usual order: Google first shows a site for more searches, often at lower positions, and clicks follow as those positions improve. Here both moved in the same month, which means the new visibility is already close enough to the top of the results to be clicked.'),
   ('What these numbers mean, honestly', 'This is one month compared with the month before it, not a long record. A single comparison can be helped by season or by one page doing well, so we treat it as a strong month and not as a trend until the following months confirm it. The report was shared with us in December 2026.'),
   ('What this report does not show', SUMMARY_ONLY),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY_SUMMARY),
  ]),
 dict(num='19', slug='18-9k-clicks-28-days', src='c19.webp', img='r-gsc20.webp', name='Large account, 28 days',
  title='Case Study: 18.9K Clicks in 28 Days', card='18.9K Clicks and 2.17M Impressions in 28 Days',
  desc='Verified Google Search Console comparison from a client account: 18.9K clicks and 2.17M impressions in 28 days, up from 12.5K clicks and 1.55M.',
  h1='18.9K clicks and 2.17M impressions in 28 days',
  lead='A large client account that was already earning 12.5K clicks every 28 days and added about half as much again in the next period.',
  metrics=[('18.9', 'K', 'Clicks in 28 days'), ('2.17', 'M', 'Impressions in 28 days'), ('12.5', 'K', 'Clicks in the previous 28 days'), ('1.55', 'M', 'Impressions in the previous 28 days')],
  tags=['Client account', 'Search Console comparison', 'Last 28 days against the previous 28'],
  badgeA=('18.9K clicks', 'up from 12.5K'), badgeB=('2.17M impressions', 'up from 1.55M'),
  q='Can an established site still grow its Google traffic?',
  answer='Yes. This client account already earned 12.5K clicks every 28 days, and in the next 28 days it earned 18.9K, about 51% more. Impressions rose from 1.55M to 2.17M, about 40% more. The figures come from the comparison view in the client\'s own Google Search Console.',
  sections=[
   ('The result in numbers', 'In the latest 28 days the site received 18,900 clicks from Google Search and was shown 2.17 million times. In the 28 days before that it received 12,500 clicks from 1.55 million impressions. Clicks are up by about 51% and impressions by about 40%.'),
   ('What the comparison shows', 'Clicks grew faster than impressions. When that happens, the site is not only being shown more often, it is also being chosen more often when it is shown. That points to better positions or better titles and descriptions on searches the site already appeared for, as well as new searches.'),
   ('What these numbers mean, honestly', 'Growth is harder on a large base. Adding 6,400 clicks in a month to a site that already had 12,500 takes more than a single lucky page. It is still one month against the month before, so season and news can play a part, and we do not claim the whole increase as our work without the longer record. The report was shared with us in December 2026.'),
   ('What this report does not show', SUMMARY_ONLY),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY_SUMMARY),
  ]),
 dict(num='20', slug='487-clicks-28-days', src='c20.webp', img='r-gsc21.webp', name='New visibility, 28 days',
  title='Case Study: 39 to 487 Clicks in 28 Days', card='From 39 to 487 Clicks in 28 Days',
  desc='Verified Google Search Console comparison from a client account: 487 clicks and 146K impressions in 28 days, up from 39 clicks and 2.89K impressions.',
  h1='From 39 clicks to 487 clicks in 28 days',
  lead='A client account that Google had barely been showing. In one 28 day period impressions went from under 3,000 to 146,000 and clicks from 39 to 487.',
  metrics=[('487', '', 'Clicks in 28 days'), ('146', 'K', 'Impressions in 28 days'), ('39', '', 'Clicks in the previous 28 days'), ('2.89', 'K', 'Impressions in the previous 28 days')],
  tags=['Client account', 'Search Console comparison', 'Last 28 days against the previous 28'],
  badgeA=('487 clicks', 'up from 39'), badgeB=('146K impressions', 'up from 2.89K'),
  q='How fast can a site go from almost no Google traffic to real visits?',
  answer='In this client account, clicks from Google Search went from 39 to 487 between one 28 day period and the next, and impressions went from 2.89K to 146K. That is about 12 times the clicks and about 50 times the impressions. The figures come from the client\'s own Search Console comparison.',
  sections=[
   ('The result in numbers', 'In the latest 28 days the site received 487 clicks from Google Search and was shown 146,000 times. In the 28 days before that it received 39 clicks and was shown 2,890 times. Clicks are about 12 times the earlier figure and impressions about 50 times.'),
   ('What the comparison shows', 'The earlier period is a site Google hardly showed at all: about 100 impressions a day. The later period averages more than 5,000 a day. A change of that size in one month usually means Google has started indexing and testing many more pages, not that a few pages moved up a little.'),
   ('What these numbers mean, honestly', 'The growth figures look dramatic because the starting point was close to zero, and we say so plainly. 487 clicks from 146,000 impressions is a click rate of about 0.3%, which tells us most of the new impressions are still on deep pages of the results. This is the visibility stage. The next job is to move the best of those searches toward page one, where clicks happen. The report was shared with us in December 2026.'),
   ('What this report does not show', SUMMARY_ONLY),
   ('The program behind it', PROGRAM),
   ('How this result is verified', VERIFY_SUMMARY),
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
    if IMGDIR and os.path.exists(os.path.join(IMGDIR, C['src'])):
        Image.open(os.path.join(IMGDIR, C['src'])).save(dst, 'WEBP', quality=88)
    w, h = Image.open(dst).size
    extra = None
    if C.get('extra'):
        esrc, eimg, ealt, ecap = C['extra']; edst = f'public/img/{eimg}'
        if IMGDIR and os.path.exists(os.path.join(IMGDIR, esrc)):
            Image.open(os.path.join(IMGDIR, esrc)).save(edst, 'WEBP', quality=88)
        ew, eh = Image.open(edst).size
        extra = {'image': f'/img/{eimg}', 'alt': nd(ealt), 'width': ew, 'height': eh, 'caption': nd(ecap)}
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
    if extra: hero['extra'] = extra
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
