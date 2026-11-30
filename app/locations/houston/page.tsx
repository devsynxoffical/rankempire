import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import OrgSchema from '@/components/seo/OrgSchema';
import ProofStrip from '@/components/sections/ProofStrip';
import DeepGuide from '@/components/sections/DeepGuide';
import TopPlan from '@/components/sections/TopPlan';
import SearchSurfaces from '@/components/sections/SearchSurfaces';
import QuickAnswer from '@/components/seo/QuickAnswer';
import V0 from '@/components/pages/locations__houston/V0';
import Statement from '@/components/pages/locations__houston/Statement';
import Considerations from '@/components/pages/locations__houston/Considerations';
import ServiceAreas from '@/components/pages/locations__houston/ServiceAreas';
import Keywords from '@/components/pages/locations__houston/Keywords';
import Marquee from '@/components/pages/locations__houston/Marquee';
import Industries from '@/components/pages/locations__houston/Industries';
import Services from '@/components/pages/locations__houston/Services';
import Pricing from '@/components/pages/locations__houston/Pricing';
import Faq from '@/components/pages/locations__houston/Faq';
import Pmq from '@/components/sections/Pmq';
import Related from '@/components/pages/locations__houston/Related';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "Houston SEO Company and Agency | RankEmpire" },
  description: "Houston SEO company and agency for local businesses. Rank in Google Maps and AI answers. Plans from $599 a month with live Search Console reports.",
  alternates: { canonical: "https://www.rankempire.us/locations/houston/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Houston SEO Company and Agency | RankEmpire", description: "Houston SEO company and agency for local businesses. Rank in Google Maps and AI answers. Plans from $599 a month with live Search Console reports.", url: "https://www.rankempire.us/locations/houston/", images: ["https://www.rankempire.us/img/city.webp"] },
  twitter: { card: 'summary_large_image', title: "Houston SEO Company and Agency | RankEmpire", description: "Houston SEO company and agency for local businesses. Rank in Google Maps and AI answers. Plans from $599 a month with live Search Console reports." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"Locations\", \"item\": \"https://www.rankempire.us/locations/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"SEO Company in Houston\", \"item\": \"https://www.rankempire.us/locations/houston/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"SEO services in Houston\", \"serviceType\": \"Search engine optimization\", \"areaServed\": {\"@type\": \"City\", \"name\": \"Houston\", \"containedInPlace\": {\"@type\": \"State\", \"name\": \"Texas\"}}, \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"url\": \"https://www.rankempire.us/locations/houston/\", \"description\": \"RankEmpire is an SEO company serving Houston and its sprawling metro, including Downtown, The Heights, Katy, Sugar Land, The Woodlands and Pearland. We run local SEO, Google Business Profile optimization, technical SEO and content for Houston businesses, with a free audit, a 90-day roadmap, one senior strategist per account and results reported from Google Search Console.\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"Do I need a long contract for SEO in Houston?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"No. Every plan starts with a three-month onboarding, because that is how long the audit fixes, Google Business Profile work and first Houston area pages take to set up. After that, plans run month to month. The free audit, returned in 2 business days, shows the full plan and price before you sign anything.\"}}, {\"@type\": \"Question\", \"name\": \"How long does SEO take in Houston?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Searches near your business often improve within 60 to 90 days. Visibility across distant suburbs and broad terms like seo agency houston usually takes four to six months, as reviews, area pages and local links build. Search Console impressions rise first, then positions, then calls and forms.\"}}, {\"@type\": \"Question\", \"name\": \"How much does SEO cost in Houston?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Local plans start at $599 a month for one location, $1,199 for up to three and $2,199 for four or more. A plan for up to three locations is $1,199 a month and four or more is $2,199, month to month after a three-month onboarding. The free audit shows which plan fits your business before you commit.\"}}, {\"@type\": \"Question\", \"name\": \"What should I ask a Houston SEO agency?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Ask for live Search Console results, who does the work, what happens in month one and how they report progress. Also ask whether you keep ownership of your website, content and Google Business Profile if you leave, and how often you will get a report. Our guide to choosing an SEO company lists more questions to ask before you sign.\"}}, {\"@type\": \"Question\", \"name\": \"Do you cover the greater Houston area?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes, including Katy, Sugar Land, The Woodlands, Pearland and Pasadena. We plan pages and Google Business Profile work for the areas you really serve, from Downtown and the Energy Corridor to Katy, Sugar Land, The Woodlands and Pearland. Each area gets its own page only when you actually serve customers there, so Google sees real local relevance.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="locations" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="locations/houston" />
        <ProofStrip context="Houston SEO" text="An education website we work with reached 25.4K clicks in 3 months at a 19.5% average CTR. Every report we show comes straight from Search Console." />
        <Statement />
        <SearchSurfaces slug="locations/houston" kind="city" audience="businesses in Houston" city="Houston" kw="seo company houston" question="How much does local SEO cost in Houston?" />
        <Considerations />
        <ServiceAreas />
        <Keywords />
        <Marquee />
        <Industries />
        <Services />
        <DeepGuide slug="locations/houston" />
        <TopPlan slug="locations/houston" />
        <Pricing />
        <Faq />
        <Pmq />
        <Related />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
