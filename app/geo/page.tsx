import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import SearchSurfaces from '@/components/sections/SearchSurfaces';
import QuickAnswer from '@/components/seo/QuickAnswer';
import V0 from '@/components/pages/geo/V0';
import Statement from '@/components/pages/geo/Statement';
import Deliverables from '@/components/pages/geo/Deliverables';
import Marquee from '@/components/pages/geo/Marquee';
import Process from '@/components/pages/geo/Process';
import WhoItIsFor from '@/components/pages/geo/WhoItIsFor';
import Pricing from '@/components/pages/geo/Pricing';
import Faq from '@/components/pages/geo/Faq';
import RelatedLinks from '@/components/sections/RelatedLinks';
import Pmq from '@/components/sections/Pmq';
import Related from '@/components/pages/geo/Related';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "GEO Agency: Generative Engine Optimization | RankEmpire" },
  description: "Generative engine optimization that gets your business cited in Google AI Overviews, ChatGPT, Perplexity, Gemini and Copilot answers.",
  alternates: { canonical: "https://www.rankempire.us/geo/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "GEO Agency: Generative Engine Optimization | RankEmpire", description: "Generative engine optimization that gets your business cited in Google AI Overviews, ChatGPT, Perplexity, Gemini and Copilot answers.", url: "https://www.rankempire.us/geo/", images: ["https://www.rankempire.us/img/x-ai.webp"] },
  twitter: { card: 'summary_large_image', title: "GEO Agency: Generative Engine Optimization | RankEmpire", description: "Generative engine optimization that gets your business cited in Google AI Overviews, ChatGPT, Perplexity, Gemini and Copilot answers." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Services\", \"item\": \"https://www.rankempire.us/seo-services/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Generative Engine Optimization\", \"item\": \"https://www.rankempire.us/geo/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"Generative Engine Optimization\", \"serviceType\": \"Generative Engine Optimization\", \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"areaServed\": {\"@type\": \"Country\", \"name\": \"United States\"}, \"description\": \"Generative engine optimization (GEO) is the work of getting a brand retrieved, trusted and cited by AI assistants such as ChatGPT, Perplexity, Gemini and Google AI Mode. Those engines synthesize answers from several sources, so GEO concentrates on entity clarity, original and quotable facts, brand mentions across the web, freshness and open access for AI crawlers. RankEmpire tracks share of citations per prompt alongside classic rankings.\", \"url\": \"https://www.rankempire.us/geo/\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"What does a generative engine optimization agency do?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"A GEO agency makes your brand easy for AI assistants to find, trust and quote: it opens your site to AI crawlers, rewrites key pages with direct answers and plain facts, aligns your brand data across the web, earns mentions on trusted sites and tracks citations for your buyer prompts.\"}}, {\"@type\": \"Question\", \"name\": \"What are generative engine optimization best practices?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Allow AI crawlers, answer each buyer question directly, publish prices and results in plain text, use consistent Organization schema and sameAs links, get named in reviews, directories and list articles, and check your buyer prompts in AI assistants every month.\"}}, {\"@type\": \"Question\", \"name\": \"How much does GEO cost per month?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"GEO is included in every RankEmpire plan. Local plans start at $599 a month for one location, $1,199 for up to three and $2,199 for four or more.\"}}, {\"@type\": \"Question\", \"name\": \"Can you guarantee citations in ChatGPT or AI Overviews?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"No one can guarantee AI output. We can show measurable growth in how often and how favorably you are cited, which is what we report on.\"}}, {\"@type\": \"Question\", \"name\": \"Does GEO replace SEO?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"No. AI engines draw heavily on top-ranking pages. Strong SEO is the base, and GEO adds the entity, data and access work on top.\"}}, {\"@type\": \"Question\", \"name\": \"How do you measure GEO?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"We run a fixed set of prompts across each engine every month and record citations, position in the answer and sentiment.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="services" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="geo" />
        <Statement />
        <SearchSurfaces slug="geo" kind="service" audience="your business" kw="generative engine optimization agency" question="What is generative engine optimization?" />
        <Deliverables />
        <Marquee />
        <Process />
        <WhoItIsFor />
        <DeepGuide slug="geo" />
        <Pricing />
        <RelatedLinks eyebrow="Meet the experts" title="Talk to the people who do the work" items={[{"href": "/seo-experts/", "label": "SEO Experts"}, {"href": "/aeo-experts/", "label": "AEO Experts"}, {"href": "/geo-experts/", "label": "GEO Experts"}]} />
        <Faq />
        <Pmq />
        <Related />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
