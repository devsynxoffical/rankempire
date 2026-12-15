import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import ProofStrip from '@/components/sections/ProofStrip';
import OrgSchema from '@/components/seo/OrgSchema';
import DeepGuide from '@/components/sections/DeepGuide';
import SearchSurfaces from '@/components/sections/SearchSurfaces';
import QuickAnswer from '@/components/seo/QuickAnswer';
import V1 from '@/components/pages/seo-services/V1';
import Statement from '@/components/pages/seo-services/Statement';
import Core from '@/components/pages/seo-services/Core';
import Specialist from '@/components/pages/seo-services/Specialist';
import InDepth from '@/components/pages/seo-services/InDepth';
import WhyItMatters from '@/components/pages/seo-services/WhyItMatters';
import Marquee from '@/components/pages/seo-services/Marquee';
import Monthly from '@/components/pages/seo-services/Monthly';
import Process from '@/components/pages/seo-services/Process';
import WhoItIsFor from '@/components/pages/seo-services/WhoItIsFor';
import Comparison from '@/components/pages/seo-services/Comparison';
import Pricing from '@/components/pages/seo-services/Pricing';
import Faq from '@/components/pages/seo-services/Faq';
import RelatedLinks from '@/components/sections/RelatedLinks';
import Pmq from '@/components/sections/Pmq';
import Related from '@/components/pages/seo-services/Related';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "Search Engine Ranking Services & SEO Services | RankEmpire" },
  description: "Search engine ranking services that turn rankings into revenue: local, e-commerce, SaaS and technical SEO plus AI search. Month to month. Free audit.",
  alternates: { canonical: "https://www.rankempire.us/seo-services/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Search Engine Ranking Services & SEO Services | RankEmpire", description: "Search engine ranking services that turn rankings into revenue: local, e-commerce, SaaS and technical SEO plus AI search. Month to month. Free audit.", url: "https://www.rankempire.us/seo-services/", images: ["https://www.rankempire.us/img/s-saas.webp"] },
  twitter: { card: 'summary_large_image', title: "Search Engine Ranking Services & SEO Services | RankEmpire", description: "Search engine ranking services that turn rankings into revenue: local, e-commerce, SaaS and technical SEO plus AI search. Month to month. Free audit." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Services\", \"item\": \"https://www.rankempire.us/seo-services/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"SEO Services\", \"serviceType\": \"SEO Services\", \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"areaServed\": {\"@type\": \"Country\", \"name\": \"United States\"}, \"description\": \"RankEmpire offers local SEO, e-commerce SEO, SaaS and B2B SEO, technical SEO, SEO audits, Google Business Profile optimization, content SEO, link building, keyword research, competitor analysis, national, enterprise and international SEO, plus answer engine (AEO) and generative engine (GEO) optimization for AI search. Every plan includes an audit, a 90-day roadmap and monthly reporting.\", \"url\": \"https://www.rankempire.us/seo-services/\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"What is a search engine ranking service?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"A search engine ranking service improves where your website appears in Google and Bing for the searches your customers use. It covers technical fixes, page and content work, Google Business Profile and links, measured in Search Console rankings, clicks and leads. No honest service can guarantee a specific position.\"}}, {\"@type\": \"Question\", \"name\": \"How much do search engine ranking services cost?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"RankEmpire plans start at $599 a month for one location, $1,199 for up to three and $2,199 for four or more. National, e-commerce and SaaS work is quoted after a free audit.\"}}, {\"@type\": \"Question\", \"name\": \"Can I buy a single SEO service?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. Many clients start with an SEO audit, technical SEO or link building and add services once they see results.\"}}, {\"@type\": \"Question\", \"name\": \"Which service should I start with?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"If you are unsure, start with an SEO audit. It shows exactly where you are losing rankings and what to fix first.\"}}, {\"@type\": \"Question\", \"name\": \"Do your services include reporting?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Every service includes monthly reporting and access to a live dashboard.\"}}, {\"@type\": \"Question\", \"name\": \"Which SEO services do I need?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"It depends on your business model and where your site is weakest. Local businesses usually benefit most from Google Business Profile and local SEO. Online stores often need technical and category page work. SaaS companies tend to need keyword research and content. An audit or initial review is the best way to decide before committing budget.\"}}, {\"@type\": \"Question\", \"name\": \"What is included in a monthly SEO services plan?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"A monthly plan typically includes technical monitoring, on-page optimization of priority pages, content planning or writing, link building or local work and reporting. The exact mix is set after reviewing your site and goals, and it can shift each month as some areas improve and others become the priority.\"}}, {\"@type\": \"Question\", \"name\": \"How do I know if my SEO services are working?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Look beyond rankings to organic traffic to important pages, leads or sales from organic search and visibility for priority keyword groups. Your provider should show what work was completed each month and connect it to those metrics. Expect gradual change, since many SEO improvements take months to show their full effect.\"}}, {\"@type\": \"Question\", \"name\": \"Are SEO services worth it for small businesses?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"For businesses whose customers search online before buying, SEO is often worthwhile because it builds visibility that does not charge per click. Small local businesses can benefit from focused work on their Google Business Profile, reviews and service pages. It is less suitable if you need leads immediately and cannot wait several months.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="services" />
      <MobileMenu />
      <main id="main">
        <V1 />
        <QuickAnswer slug="seo-services" />
        <ProofStrip context="SEO" />
        <Statement />
        <SearchSurfaces slug="seo-services" kind="service" audience="your business" kw="search engine ranking services" question="What SEO services does RankEmpire offer?" />
        <Core />
        <Specialist />
        <InDepth />
        <WhyItMatters />
        <Marquee />
        <Monthly />
        <Process />
        <WhoItIsFor />
        <Comparison />
        <DeepGuide slug="seo-services" />
        <Pricing />
        <RelatedLinks eyebrow="Meet the experts" title="Talk to the people who do the work" items={[{"href": "/seo-experts/", "label": "SEO Experts"}, {"href": "/aeo-experts/", "label": "AEO Experts"}, {"href": "/geo-experts/", "label": "GEO Experts"}]} />
        <RelatedLinks eyebrow="For agencies" title="White label services you can resell under your brand" items={[{"href": "/white-label-marketing-agency/", "label": "White Label Marketing Agency"}, {"href": "/white-label-marketing-services/", "label": "White Label Marketing Services"}, {"href": "/white-label-seo/", "label": "White Label SEO"}, {"href": "/white-label-local-seo/", "label": "White Label Local SEO"}, {"href": "/white-label-aeo-services/", "label": "White Label AEO Services"}, {"href": "/white-label-geo-services/", "label": "White Label GEO Services"}, {"href": "/white-label-meta-ads/", "label": "White Label Meta Ads"}, {"href": "/white-label-gohighlevel/", "label": "GoHighLevel White Label"}, {"href": "/marketing-agency-fulfillment-partner/", "label": "Agency Fulfillment Partner"}, {"href": "/digital-marketing-outsourcing/", "label": "Digital Marketing Outsourcing"}]} />
        <Faq />
        <Pmq />
        <Related />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
