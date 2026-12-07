import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import ProofStrip from '@/components/sections/ProofStrip';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import SearchSurfaces from '@/components/sections/SearchSurfaces';
import QuickAnswer from '@/components/seo/QuickAnswer';
import V0 from '@/components/pages/aeo/V0';
import Statement from '@/components/pages/aeo/Statement';
import Deliverables from '@/components/pages/aeo/Deliverables';
import Marquee from '@/components/pages/aeo/Marquee';
import Process from '@/components/pages/aeo/Process';
import WhoItIsFor from '@/components/pages/aeo/WhoItIsFor';
import Pricing from '@/components/pages/aeo/Pricing';
import Faq from '@/components/pages/aeo/Faq';
import RelatedLinks from '@/components/sections/RelatedLinks';
import Pmq from '@/components/sections/Pmq';
import Related from '@/components/pages/aeo/Related';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "AEO Agency: Answer Engine Optimization | RankEmpire" },
  description: "Answer engine optimization (AEO) that wins featured snippets, People Also Ask, voice answers and AI Overview citations. Free audit, month to month.",
  alternates: { canonical: "https://www.rankempire.us/aeo/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "AEO Agency: Answer Engine Optimization | RankEmpire", description: "Answer engine optimization (AEO) that wins featured snippets, People Also Ask, voice answers and AI Overview citations. Free audit, month to month.", url: "https://www.rankempire.us/aeo/", images: ["https://www.rankempire.us/img/x-ai.webp"] },
  twitter: { card: 'summary_large_image', title: "AEO Agency: Answer Engine Optimization | RankEmpire", description: "Answer engine optimization (AEO) that wins featured snippets, People Also Ask, voice answers and AI Overview citations. Free audit, month to month." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Services\", \"item\": \"https://www.rankempire.us/seo-services/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Answer Engine Optimization\", \"item\": \"https://www.rankempire.us/aeo/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"Answer Engine Optimization\", \"serviceType\": \"Answer Engine Optimization\", \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"areaServed\": {\"@type\": \"Country\", \"name\": \"United States\"}, \"description\": \"Answer engine optimization (AEO) is the practice of structuring pages so that search engines, voice assistants and AI answer boxes can lift a direct answer from them. It focuses on the passage, not the page: a clear question as the heading, a complete answer in the first two sentences, and schema that labels what the block is. RankEmpire runs AEO inside every SEO plan, tracked as featured snippets, People Also Ask results and AI Overview citations you own.\", \"url\": \"https://www.rankempire.us/aeo/\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"What does an AEO agency do?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"An AEO agency finds the questions your buyers ask, rewrites your pages so each question has a heading and a short direct answer, adds tables, steps and schema, and tracks featured snippets, People Also Ask results and AI Overview citations.\"}}, {\"@type\": \"Question\", \"name\": \"How do you optimize content for answer engines?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Use the exact question as a heading, answer it in the first 40 to 60 words, add a table or numbered steps where they help, keep facts like prices and timelines in plain text, and mark up FAQs with schema that matches the visible text.\"}}, {\"@type\": \"Question\", \"name\": \"How much do answer engine optimization services cost?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"AEO is included in every RankEmpire plan. Local plans start at $599 a month for one location, $1,199 for up to three and $2,199 for four or more.\"}}, {\"@type\": \"Question\", \"name\": \"Is AEO different from SEO?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"AEO is a layer on top of SEO. Rankings still matter, but AEO makes your content the one engines extract and show as the answer.\"}}, {\"@type\": \"Question\", \"name\": \"Does AEO reduce clicks to my site?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Winning the answer increases brand visibility and usually increases qualified clicks, because the answer carries your name and link.\"}}, {\"@type\": \"Question\", \"name\": \"Which schema types do you use?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"FAQPage, HowTo, Speakable, Organization, Product and LocalBusiness, chosen per page.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="services" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="aeo" />
        <ProofStrip context="answer engine optimization" />
        <Statement />
        <SearchSurfaces slug="aeo" kind="service" audience="your business" kw="answer engine optimization agency" question="What is answer engine optimization?" />
        <Deliverables />
        <Marquee />
        <Process />
        <WhoItIsFor />
        <DeepGuide slug="aeo" />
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
