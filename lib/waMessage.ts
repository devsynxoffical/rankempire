import industries from '@/content/industries.json';
import cities from '@/content/cities.json';
import posts from '@/content/posts.json';

// Prefilled first WhatsApp message for the page the visitor is on,
// so the conversation starts with the service, industry, city or article they were reading.
const SERVICES: Record<string, string> = {
  'seo-services': 'SEO services', 'seo-company': 'SEO services', 'local-seo': 'local SEO', 'technical-seo': 'technical SEO',
  'content-seo': 'content SEO', 'link-building': 'link building', 'on-page-seo': 'on-page SEO', 'off-page-seo': 'off-page SEO',
  'ecommerce-seo': 'e-commerce SEO', 'saas-seo': 'SaaS SEO', 'b2b-seo': 'B2B SEO', 'enterprise-seo': 'enterprise SEO',
  'national-seo': 'national SEO', 'international-seo': 'international SEO', 'aeo': 'answer engine optimization (AEO)',
  'geo': 'generative engine optimization (GEO)', 'google-business-profile-seo': 'Google Business Profile optimization',
  'keyword-research': 'keyword research', 'competitor-seo-analysis': 'competitor SEO analysis', 'seo-audit': 'an SEO audit',
  'seo-consulting': 'SEO consulting', 'seo-packages': 'your SEO packages', 'case-studies': 'results like your case studies',
};

export function waMessage(path: string): string {
  const p = path.replace(/^\/|\/$/g, '');
  const hi = 'Hi RankEmpire, ';
  if (p.startsWith('locations/')) {
    const c = cities.find((x) => x.slug === p.split('/')[1]);
    if (c) return `${hi}I have a business in ${c.name} and I'd like to get more customers from Google. Can we talk about SEO in ${c.name}?`;
    return `${hi}I'd like to talk about local SEO for my business.`;
  }
  const ind = industries.find((x) => x.slug === p);
  if (ind) return `${hi}I'm interested in SEO for ${ind.name}. Can you help my business get more leads from Google?`;
  if (p.startsWith('seo-packages/')) { const k: Record<string, string> = { 'local-seo': 'local SEO', 'ecommerce-seo': 'e-commerce SEO', 'saas-seo': 'SaaS SEO' }; return `${hi}I'm interested in your ${k[p.split('/')[1]] || 'SEO'} packages. Which plan fits my business?`; }
  if (p.startsWith('blog/')) {
    const post = posts.find((x) => x.slug === p.split('/')[1]);
    if (post) return `${hi}I just read "${post.title}" and I have a question about my own website's SEO.`;
    return `${hi}I've been reading your SEO guides and have a question about my website.`;
  }
  if (p.startsWith('seo-tools/')) { const t = p.split('/')[1].replace(/-/g, ' ').replace(/\bseo\b/g, 'SEO'); return `${hi}I used your free ${t} and I'd like help improving my website's rankings.`; }
  if (p === 'seo-tools') return `${hi}I used your free SEO tools and I'd like help improving my website's rankings.`;
  if (SERVICES[p]) return `${hi}I'm interested in ${SERVICES[p]} for my business. Can we talk?`;
  if (p === 'book-a-call') return `${hi}I'd like to book a free SEO strategy call. When are you available?`;
  if (p === 'contact-us') return `${hi}I'd like a free SEO audit for my website.`;
  return `${hi}I'd like a free SEO audit and to know how you can help my business rank on Google.`;
}
