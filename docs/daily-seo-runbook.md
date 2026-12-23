# Daily SEO runbook: www.rankempire.us

Owner request, 15 Dec 2026: SEO work every day, aimed at more leads. Fix page design issues found, and improve impressions and rankings through titles, meta descriptions, tags and the rest of on-page SEO. Note each day's changes and anything that needs the owner.

This site only. One focused batch per day, not everything at once.

## Standing rules
- Real facts only. No invented numbers, clients, reviews, results or prices.
- No em dashes or en dashes anywhere. Plain US English.
- 7-day rule: do not edit the content or metadata of a page within 7 days of its last change (dates are in content/lastmod.json), unless fixing a bug. Internal links to a new page are allowed.
- Do not change prices, offers, legal pages, tracking or conversion elements (forms, WhatsApp button, booking links).
- No URL changes, redirects, deletions or noindex changes without asking the owner.
- Nothing off the site: no accounts, profiles, posts, directory submissions, disavow file or links between sister sites. List these under "Needs you".
- Never use the Google Indexing API. Never generate images or video. Never enter passwords.
- Free OpenSEO tools only (project fd59ff69-d265-4a52-8e21-c544cb2027ae): get_search_console_performance, inspect_urls, the Google Analytics readers. Spend no credits.
- Commits as DEVSYNX with no Co-Authored-By, Claude or model lines. Never commit .secrets. No pull requests.
- Do not message, start or change any other session or scheduled task.
- Never say a page is live, indexed, ranking or improved unless it was checked in that run.

## Daily steps
1. Sync: in /home/user/rankempire on branch claude/kind-pasteur-9c8jut, git fetch and merge origin/main. If the folder is missing, clone devsynxoffical/rankempire and check out the branch; npm ci if node_modules is missing.
2. Read the last entries of docs/seo-log.md so nothing is repeated.
3. Data: Search Console for the latest 7 days against the 7 days before, by page, by query and by query plus page. Read GA4 traffic and events when available.
4. Pick 2 to 5 eligible pages, in this order:
   a. queries at positions 4 to 25 with impressions: make the page the clear match (title, description, H2, answer, a guide section, internal links);
   b. pages with impressions and a click rate well below their position: rewrite title and description around the searches the page already shows for;
   c. searches where Google shows the wrong page;
   d. pages with no impressions that lack internal links (the ten white label pages published 15 Dec are in this group until they show data);
   e. thin guides on pages whose impressions stall.
   Lead value first: service, white label, industry and indexed city pages before tools and blog posts.
5. Page standards: title 60 characters or fewer including " | RankEmpire", description 155 or fewer, one H1, quick answer 40 to 62 words, FAQ answers 40 to 80 words with matching schema, every internal link resolves, one main keyword per page.
6. Design check: build, run node scripts/agent-ready.mjs out (the deployed form; without it every page logs a harmless React error), serve out/ on port 3200, and check with node scripts/design-check.mjs <paths>: today's pages plus 3 others in rotation (home, service, industry, city, tool, blog, white label, contact) with Playwright at 390 and 1366 px, waiting 5 seconds for the loader. Fix real problems only: horizontal overflow, overlapping or cut text, broken images, unreadable contrast, dead buttons. No restyling of pages that work. Stop only the server you started.
7. Verify: npm run lastmod; STATIC_EXPORT=1 npx next build (exit 0); python3 scripts/check-schema.py must end "errors: 0 warnings: 0"; no dashes in changed pages.
8. Ship: commit, push to the branch and to main (git push origin HEAD:main), then bash scripts/deploy-hostinger.sh. Wait with an until-loop and confirm each changed URL live (200, new title or text).
9. Submit changed URLs with node scripts/indexnow.mjs <paths>.
10. Log the day at the end of docs/seo-log.md (date, pages, before and after for titles and descriptions, the reason from the data, design fixes) and commit it.
11. Report to the owner in short plain points, dates only, with no branch names, commit hashes, file paths or tool names: Search Console this week against last week, each page changed and why, design fixes, up to 5 URLs to request indexing for in Search Console, and "Needs you". End with one line: what is live, what is next, and anything waiting on the owner.

If the data gives no reason to change anything, or nothing is eligible under the 7-day rule, do the design check and internal links only and say so plainly. If a step cannot be done (connector missing, push refused, build failing), stop, change nothing live and say exactly what blocked it.

## Open with the owner (15 Dec 2026)
- Go-ahead for the 58-link backlink plan and the directory profiles; the disavow file.
- Whether any of the 29 US city pages kept out of Google should return.
- Confirm the white label promises (NDA, no client contact, branded reports, no setup fee, 2-day sample audit, snapshot ownership, Meta creative).
- Mark whatsapp_click, generate_lead, book_call_click and email_click as key events in GA4.
- US phone, US address, business email on the domain; $599 or $799 price; hosting firewall for Bingbot and GPTBot; team bios and photos; named client results and reviews for Dallas, Chicago and San Diego.

## Update 23 Dec 2026: recovery brief
The owner's "Daily SEO Recovery" brief of 23 Dec now leads. Where it differs from the steps above, follow it:
- Order each day: 1. clean (links to 404, redirect or noindex URLs, sitemap, approved plan actions; max 30 URLs), 2. push 3 striking-distance pages (positions 4 to 30, most impressions, not edited in 7 days: title under 60 characters with the keyword first, description 140 to 155 with a call to action, 40 to 60 word answer under the H1, missing subtopics, 4 to 6 FAQs with schema, 3 or more internal links in), 3. one intent fix (tool pages funnel to a service call to action; no new city pages), 4. one new page only with a measured keyword, 5. AEO and GEO, 6. report.
- Records live in seo-ops/: log.md (7-day rule), pages.csv (python3 scripts/seo-inventory.py after a build), keywords.csv, plan.md, daily/YYYY-MM-DD.md. Keep docs/seo-log.md as the long history with one short entry a day.
- Ask before: deleting pages, changing URLs, robots.txt, sitemap structure, noindex changes, merges. Approved items are in seo-ops/plan.md.
- Mark missing facts as [[TODO: owner input]]. Never invent local proof.
- Every Monday: refresh keywords.csv and report positions, clicks, impressions, CTR and indexed pages against last week.
- International city pages come from scripts/intl_cities.py through scripts/gen-global.py. That generator also rewrites the /seo-experts/ and /aeo-experts/ guides, so restore those two from git after running it.
- From 24 Dec 2026 the run starts at 10:50 Asia/Karachi. First step each day: write seo-ops/daily/YYYY-MM-DD-prompt.md (per page: URL, main keyword, current position and impressions, exact changes, checks to pass) from fresh Search Console data, the plan and the log, then carry it out.
- After the deploy, open every changed page and the homepage on the live site at mobile and desktop width: status 200, right title and canonical, schema parses, no broken internal links, no console errors, layout fine. Fix or restore in the same run and check again. Report each page as "live and checked" or say exactly what stopped it. Items waiting for approval stay unshipped.
- From 23 Dec 2026 there are two runs a day: morning 10:50 and evening 22:50 Asia/Karachi. The evening run writes a short plan (seo-ops/daily/YYYY-MM-DD-evening-prompt.md) from what the morning left open, then works and checks live the same way. Daily limits and the 7-day rule count for both runs together. Log each run separately. If nothing useful is left, say so and stop.
