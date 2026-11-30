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
import V0 from '@/components/pages/locations__florida/V0';
import Cities from '@/components/pages/locations__florida/Cities';
import Faq from '@/components/pages/locations__florida/Faq';

export const metadata: Metadata = {
  title: { absolute: "Florida SEO Company: Miami, Tampa and Orlando | RankEmpire" },
  description: "Florida SEO company for businesses in Miami, Tampa and Orlando: local SEO, Google Maps and AI search from $599 a month, with a free audit in 2 days.",
  alternates: { canonical: "https://www.rankempire.us/locations/florida/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Florida SEO Company: Miami, Tampa and Orlando | RankEmpire", description: "Florida SEO company for businesses in Miami, Tampa and Orlando: local SEO, Google Maps and AI search from $599 a month, with a free audit in 2 days.", url: "https://www.rankempire.us/locations/florida/", images: ["https://www.rankempire.us/img/m-map.webp"] },
  twitter: { card: 'summary_large_image', title: "Florida SEO Company: Miami, Tampa and Orlando | RankEmpire", description: "Florida SEO company for businesses in Miami, Tampa and Orlando: local SEO, Google Maps and AI search from $599 a month, with a free audit in 2 days." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"Locations\", \"item\": \"https://www.rankempire.us/locations/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Florida\", \"item\": \"https://www.rankempire.us/locations/florida/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"Service\", \"name\": \"SEO services in Florida\", \"serviceType\": \"Local SEO\", \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"areaServed\": {\"@type\": \"State\", \"name\": \"Florida\"}, \"url\": \"https://www.rankempire.us/locations/florida/\", \"offers\": {\"@type\": \"Offer\", \"price\": \"599\", \"priceCurrency\": \"USD\", \"description\": \"Local SEO plan from $599 per month\"}}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"Do you work with businesses across Florida?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. We work with businesses in Miami, Tampa, Orlando and their suburbs, remotely from one senior team. Each metro gets its own pages, Google Business Profile plan and review strategy, because map rankings depend on distance and every Florida metro has different competitors.\"}}, {\"@type\": \"Question\", \"name\": \"How much does SEO cost for a Florida business?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"RankEmpire local plans start at $599 a month for one location, $1,199 for up to three locations and $2,199 for four or more. Businesses with locations in several Florida metros usually fit the multi-location plan. Every plan starts with a free audit returned in 2 business days.\"}}, {\"@type\": \"Question\", \"name\": \"Do I need Spanish pages for SEO in Florida?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"In Miami and much of South Florida, often yes. Separate Spanish pages for your main services, written by a fluent writer and linked to the English versions, help you show up for searches in Spanish. We plan bilingual pages only where your customers really search in Spanish.\"}}, {\"@type\": \"Question\", \"name\": \"Does hurricane season affect SEO in Florida?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes, for some trades. Storm season brings short spikes in searches for roofing, restoration, generators and shutters. Pages and Google Business Profile posts prepared before the season are indexed and ready when demand arrives, instead of being written during the rush.\"}}, {\"@type\": \"Question\", \"name\": \"How long does SEO take in Florida?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Google Maps and long-tail searches often move within 60 to 90 days. Competitive searches in Miami and Orlando usually take four to six months, because many established businesses compete for them. Progress shows first as impressions in Search Console, then rankings, then calls.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="locations" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="locations/florida" />
        <Cities />
        <ProofStrip context="Florida SEO" />
        <DeepGuide slug="locations/florida" />
        <BookCall title="Book a free Florida SEO call" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
