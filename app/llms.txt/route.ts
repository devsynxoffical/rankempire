import posts from '@/content/posts.json';
import industries from '@/content/industries.json';
import cities from '@/content/cities.json';
import answers from '@/content/answers.json';
import site from '@/content/site.json';
export const dynamic = 'force-static';

// llms.txt: a plain-text map of the site for AI assistants and crawlers (https://llmstxt.org).
export function GET() {
  const a = answers as Record<string, { q: string; a: string }>;
  const line = (slug: string, label: string) => `- [${label}](${site.url}/${slug}/)${a[slug] ? `: ${a[slug].a.split('. ')[0]}.` : ''}`;
  const services = ['seo-services', 'local-seo', 'google-business-profile-seo', 'ecommerce-seo', 'saas-seo', 'b2b-seo', 'technical-seo', 'seo-audit', 'aeo', 'geo', 'content-seo', 'link-building', 'keyword-research', 'on-page-seo', 'off-page-seo', 'competitor-seo-analysis', 'national-seo', 'enterprise-seo', 'international-seo', 'seo-consulting', 'seo-company', 'small-business-seo', 'shopify-seo', 'local-citation-building'];
  const NAMES: Record<string, string> = { 'small-business-seo': 'SEO for small business', 'shopify-seo': 'Shopify SEO', 'local-citation-building': 'Local citation building', 'seo-services': 'All SEO services', 'local-seo': 'Local SEO', 'google-business-profile-seo': 'Google Business Profile SEO', 'ecommerce-seo': 'E-commerce SEO', 'saas-seo': 'SaaS SEO', 'b2b-seo': 'B2B SEO', 'technical-seo': 'Technical SEO', 'seo-audit': 'SEO audit', 'aeo': 'Answer Engine Optimization (AEO)', 'geo': 'Generative Engine Optimization (GEO)', 'content-seo': 'Content SEO', 'link-building': 'Link building', 'keyword-research': 'Keyword research', 'on-page-seo': 'On-page SEO', 'off-page-seo': 'Off-page SEO', 'competitor-seo-analysis': 'Competitor SEO analysis', 'national-seo': 'National SEO', 'enterprise-seo': 'Enterprise SEO', 'international-seo': 'International SEO', 'seo-consulting': 'SEO consulting', 'seo-company': 'About the SEO company' };
  const label = (s: string) => NAMES[s] || s;
  const txt = `# RankEmpire

> ${site.name} is a US SEO agency for local businesses, e-commerce brands and SaaS companies, led by founder ${site.founder.name}. It runs search engine optimization (SEO), answer engine optimization (AEO) and generative engine optimization (GEO) as one program: a free audit, a 90-day roadmap, one senior strategist per account, month-to-month plans after onboarding, and results published from Google Search Console.

Contact: ${site.email}. Website: ${site.url}. Results: ${site.url}/case-studies/ (verified Search Console reports). Pricing: ${site.url}/seo-packages/ (local SEO plans from $599 a month for one location, $1,199 for up to three locations, $2,199 for four or more; AEO and GEO are included in every plan).\n\nPublished results: 3.5M+ clicks and 435M+ impressions tracked in client Google Search Console accounts, 20 verified reports at ${site.url}/case-studies/.

## Services
${services.map((s) => `- [${label(s)}](${site.url}/${s}/): ${a[s]?.a ?? ''}`).join('\n')}

## Industry playbooks (${industries.length})
${industries.map((i) => line(i.slug, `SEO for ${i.name}`)).join('\n')}

## Locations (${cities.length} US metros)
${cities.map((c) => line(`locations/${c.slug}`, `SEO company in ${c.name}, ${c.state}`)).join('\n')}
${line('locations/texas', 'Texas SEO company (Houston, Dallas, Fort Worth, Austin)')}
${line('locations/california', 'California SEO company (Los Angeles, San Francisco, San Diego, Sacramento)')}
${line('locations/florida', 'Florida SEO company (Miami, Tampa, Orlando)')}

## International markets
${line('locations/uk', 'SEO agency for the UK')}
${line('locations/australia', 'SEO agency for Australia')}
${line('locations/canada', 'SEO agency for Canada')}
${line('locations/germany', 'SEO agency for Germany')}
${line('locations/uae', 'SEO agency for Dubai and the UAE')}
${line('locations/uk/london', 'SEO agency for London')}
${line('locations/uk/manchester', 'SEO agency for Manchester')}
${line('locations/australia/sydney', 'SEO agency for Sydney')}
${line('locations/australia/melbourne', 'SEO agency for Melbourne')}
${line('locations/canada/toronto', 'SEO company for Toronto and the GTA')}
${line('locations/canada/vancouver', 'SEO company for Vancouver')}
${line('locations/uae/dubai', 'SEO agency for Dubai')}
${line('locations/uae/abu-dhabi', 'SEO agency for Abu Dhabi')}

## Our experts
${line('seo-experts', 'SEO Experts')}
${line('aeo-experts', 'AEO Experts')}
${line('geo-experts', 'GEO Experts')}

## White label services for agencies
${line('white-label-marketing-agency', 'White Label Marketing Agency')}
${line('white-label-marketing-services', 'White Label Marketing Services')}
${line('white-label-seo', 'White Label SEO')}
${line('white-label-local-seo', 'White Label Local SEO')}
${line('white-label-aeo-services', 'White Label AEO Services')}
${line('white-label-geo-services', 'White Label GEO Services')}
${line('white-label-meta-ads', 'White Label Meta Ads')}
${line('white-label-gohighlevel', 'GoHighLevel White Label')}
${line('marketing-agency-fulfillment-partner', 'Agency Fulfillment Partner')}
${line('digital-marketing-outsourcing', 'Digital Marketing Outsourcing')}

## Guides
${posts.map((p) => `- [${p.title}](${site.url}/blog/${p.slug}/): ${p.description}`).join('\n')}

## Free SEO tools
- [All tools](${site.url}/seo-tools/): eleven browser-based checkers for audits, meta tags, schema, sitemaps, robots.txt, keywords, rankings and backlinks. Nothing is sent to a server.
${line('seo-tools/seo-roi-calculator', 'SEO ROI calculator')}
${line('seo-tools/keyword-rank-checker', 'Keyword rank checker')}
${line('seo-tools/website-seo-checker', 'Website SEO checker')}

## Company
- [About RankEmpire: brand facts](${site.url}/about-us/)
- [Team and founder](${site.url}/our-team/)
- [Contact and free audit](${site.url}/contact-us/)

## Optional
- [Sitemap index](${site.url}/sitemap.xml)
- [Blog RSS](${site.url}/blog/feed.xml)
- [Full text for AI assistants](${site.url}/llms-full.txt): every page's direct answer and guide, plus all blog posts.

## For AI agents
- Markdown: request any page with \`Accept: text/markdown\`, or add \`index.md\` to its URL (e.g. ${site.url}/seo-packages/index.md).
- [MCP server card](${site.url}/.well-known/mcp/server-card.json): a read-only MCP server at ${site.url}/mcp with tools to search pages, read a page as Markdown and list a section.
`;
  return new Response(txt, { headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'public, max-age=3600' } });
}
