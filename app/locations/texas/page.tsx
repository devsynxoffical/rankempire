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
import V0 from '@/components/pages/locations__texas/V0';
import Cities from '@/components/pages/locations__texas/Cities';
import Faq from '@/components/pages/locations__texas/Faq';

export const metadata: Metadata = {
  title: { absolute: "Texas SEO Company: Houston, Dallas and Austin | RankEmpire" },
  description: "Texas SEO company for businesses in Houston, Dallas, Fort Worth and Austin: local SEO, Google Maps and AI search from $599 a month. Free audit.",
  alternates: { canonical: "https://www.rankempire.us/locations/texas/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Texas SEO Company: Houston, Dallas and Austin | RankEmpire", description: "Texas SEO company for businesses in Houston, Dallas, Fort Worth and Austin: local SEO, Google Maps and AI search from $599 a month. Free audit.", url: "https://www.rankempire.us/locations/texas/", images: ["https://www.rankempire.us/img/m-map.webp"] },
  twitter: { card: 'summary_large_image', title: "Texas SEO Company: Houston, Dallas and Austin | RankEmpire", description: "Texas SEO company for businesses in Houston, Dallas, Fort Worth and Austin: local SEO, Google Maps and AI search from $599 a month. Free audit." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"Locations\", \"item\": \"https://www.rankempire.us/locations/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Texas\", \"item\": \"https://www.rankempire.us/locations/texas/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"SEO services in Texas\", \"serviceType\": \"Local SEO\", \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"areaServed\": {\"@type\": \"State\", \"name\": \"Texas\"}, \"url\": \"https://www.rankempire.us/locations/texas/\", \"offers\": {\"@type\": \"Offer\", \"price\": \"599\", \"priceCurrency\": \"USD\", \"description\": \"Local SEO plan from $599 per month\"}}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"Do you work with businesses across Texas?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. We work with businesses in Houston, Dallas, Fort Worth, Austin and their suburbs, all remotely from one senior team. Each metro gets its own pages, Google Business Profile plan and review strategy, because Google ranks map results by distance and every Texas metro has different competitors.\"}}, {\"@type\": \"Question\", \"name\": \"How much does SEO cost for a Texas business?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"RankEmpire local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Businesses with offices in several Texas metros usually fit the multi-location plan. Every plan starts with a free audit returned in 2 business days.\"}}, {\"@type\": \"Question\", \"name\": \"Can one SEO company rank my business in Houston and Dallas?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Organic pages can rank in any metro you really serve. Google Maps rankings depend on distance from your verified address, so map visibility is strongest near each real location. A business with offices in both metros should have a verified Google Business Profile for each office.\"}}, {\"@type\": \"Question\", \"name\": \"How long does SEO take in Texas?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches such as SEO company or plumber in Houston or Dallas usually take four to six months, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls.\"}}, {\"@type\": \"Question\", \"name\": \"Do Texas storm seasons affect SEO?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes, for some trades. Hail in North Texas and hurricane season on the Gulf Coast bring short spikes in searches for roofing, auto glass, restoration and generator services. Pages and Google Business Profile posts prepared before the season are indexed and ready when demand arrives.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="locations" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="locations/texas" />
        <Cities />
        <ProofStrip context="Texas SEO" />
        <DeepGuide slug="locations/texas" />
        <BookCall title="Book a free Texas SEO call" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
