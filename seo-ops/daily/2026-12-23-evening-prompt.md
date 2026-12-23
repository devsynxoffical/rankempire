# Evening plan: 23 Dec 2026

Limits already used today (both runs together): 5 pages pushed (limit 3), 1 intent fix, cleanup of menu and city lists. So tonight: no new page pushes, no title or description changes, no new page.

## Work
1. Cleanup only, same hidden URLs as this morning: remove or swap the leftover internal links to the 26 city and state pages kept out of Google.
   - Related link cards on industry pages and on Chicago, Dallas, San Diego: swap each hidden city for an indexable city (Chicago, Dallas, San Diego, Toronto, London), no self links, no duplicates.
   - Home page popular searches: swap New York and Los Angeles for Dallas and San Diego.
   - 2 blog posts: unlink hidden cities; "SEO company in Phoenix" link becomes "SEO company in Chicago".
   - Guide text: unlink hidden cities, keep the words.
   - Leave alone: links to Houston, Miami and Columbus (city decision open) and the /locations/ hub list (it is the only way in to those pages until the decision).
2. AEO and GEO: confirm llms.txt and robots.txt are live and unchanged.

## Checks to pass
- Build exit 0; structured data 0 errors, 0 warnings.
- Inventory: links to hidden pages remain only for Houston, Miami, Columbus and from the /locations/ hub and hidden pages themselves.
- Design check at 390 and 1366 px: /, /seo-for-hvac/, /locations/chicago/, /blog/how-to-choose-an-seo-company/, /seo-for-dentists/, /local-seo/.
- Live check of the same pages after deploy: 200, title, canonical, schema, no broken links, no console errors, no overflow.
