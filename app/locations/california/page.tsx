import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import OrgSchema from '@/components/seo/OrgSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import ProofStrip from '@/components/sections/ProofStrip';
import DeepGuide from '@/components/sections/DeepGuide';
import BookCall from '@/components/sections/BookCall';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';
import V0 from '@/components/pages/locations__california/V0';
import Cities from '@/components/pages/locations__california/Cities';
import Faq from '@/components/pages/locations__california/Faq';

export const metadata: Metadata = {
  title: { absolute: "California SEO Company for LA, SF and San Diego | RankEmpire" },
  description: "California SEO company for businesses in Los Angeles, San Francisco, San Diego and Sacramento: local SEO, Maps and AI search from $599 a month.",
  alternates: { canonical: "https://www.rankempire.us/locations/california/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "California SEO Company for LA, SF and San Diego | RankEmpire", description: "California SEO company for businesses in Los Angeles, San Francisco, San Diego and Sacramento: local SEO, Maps and AI search from $599 a month.", url: "https://www.rankempire.us/locations/california/", images: ["https://www.rankempire.us/img/m-map.webp"] },
  twitter: { card: 'summary_large_image', title: "California SEO Company for LA, SF and San Diego | RankEmpire", description: "California SEO company for businesses in Los Angeles, San Francisco, San Diego and Sacramento: local SEO, Maps and AI search from $599 a month." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"Locations\", \"item\": \"https://www.rankempire.us/locations/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"California\", \"item\": \"https://www.rankempire.us/locations/california/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"SEO services in California\", \"serviceType\": \"Local SEO\", \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"areaServed\": {\"@type\": \"State\", \"name\": \"California\"}, \"url\": \"https://www.rankempire.us/locations/california/\", \"offers\": {\"@type\": \"Offer\", \"price\": \"599\", \"priceCurrency\": \"USD\", \"description\": \"Local SEO plan from $599 per month\"}}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"Do you work with businesses across California?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. We work with businesses in Los Angeles, San Francisco and the Bay Area, San Diego and Sacramento, remotely from one senior team. Each region gets its own pages, Google Business Profile plan and review strategy, because map rankings depend on distance and every California region has different competitors.\"}}, {\"@type\": \"Question\", \"name\": \"How much does SEO cost for a California business?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"RankEmpire local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Businesses with locations in several California regions usually fit the multi-location plan. Every plan starts with a free audit returned in 2 business days.\"}}, {\"@type\": \"Question\", \"name\": \"Do I need Spanish pages for SEO in California?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"If many of your customers search in Spanish, yes. Separate Spanish pages for your main services, written by a fluent writer and linked to the English versions, help you show up for those searches. Machine-translated pages rarely rank or convert well, so we plan bilingual pages only where demand is real.\"}}, {\"@type\": \"Question\", \"name\": \"Can one SEO company rank my business in Los Angeles and San Francisco?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Organic pages can rank in any region you really serve. Google Maps rankings depend on distance from your verified address, so map visibility is strongest near each real location. A business with offices in both regions should have a verified Google Business Profile for each office.\"}}, {\"@type\": \"Question\", \"name\": \"How long does SEO take in California?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches in Los Angeles and San Francisco usually take four to six months or longer, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="locations" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="locations/california" />
        <Cities />
        <ProofStrip context="California SEO" />
        <DeepGuide slug="locations/california" />
        <BookCall title="Book a free California SEO call" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
