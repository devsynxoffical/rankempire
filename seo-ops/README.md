# seo-ops: SEO recovery for www.rankempire.us

Started 23 Dec 2026 from the owner's "Daily SEO Recovery" brief. This site only.

- log.md: every SEO change (date, page, change, keyword, before position). Used for the 7-day rule.
- pages.csv: every URL with type, word count, unique words, shared text, indexable, sitemap, last edit. Rebuilt by `python3 scripts/seo-inventory.py` after a build.
- keywords.csv: tracked keywords with URL, current and target position. Refreshed every Monday.
- plan.md: keep, merge, noindex, 404 or 410 and redirect lists. Items marked NEEDS APPROVAL are not acted on until the owner says yes.
- daily/YYYY-MM-DD.md: the daily report.
- data/: Search Console exports from the owner (Queries.csv, Pages.csv, Countries.csv, not indexed lists). Until they are placed here, figures come from the connected Search Console property through the reporting connector.

The daily steps are in docs/daily-seo-runbook.md.
