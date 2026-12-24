import QuickAnswer from '@/components/seo/QuickAnswer';
import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import SearchSurfaces from '@/components/sections/SearchSurfaces';
import V0 from '@/components/pages/locations/V0';
import Cities from '@/components/pages/locations/Cities';
import WhyItMatters from '@/components/pages/locations/WhyItMatters';
import RelatedLinks from '@/components/sections/RelatedLinks';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "SEO Services USA: SEO Companies by City | RankEmpire" },
  description: "SEO services in the USA from one senior team: local SEO, Google Maps and AI search for businesses in every state. Compare cities and get a free audit.",
  alternates: { canonical: "https://www.rankempire.us/locations/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "SEO Services USA: SEO Companies by City | RankEmpire", description: "SEO services in the USA from one senior team: local SEO, Google Maps and AI search for businesses in every state. Compare cities and get a free audit.", url: "https://www.rankempire.us/locations/", images: ["https://www.rankempire.us/img/city.webp"] },
  twitter: { card: 'summary_large_image', title: "SEO Services USA: SEO Companies by City | RankEmpire", description: "SEO services in the USA from one senior team: local SEO, Google Maps and AI search for businesses in every state. Compare cities and get a free audit." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"Locations\", \"item\": \"https://www.rankempire.us/locations/\"}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="locations" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="locations" />
        <SearchSurfaces slug="locations" kind="hub" audience="your business" kw="local seo company near me" question="Do I need a local SEO company in my city?" />
        <Cities />
        <RelatedLinks eyebrow="Outside the United States" title="Countries we work in" items={[{"href": "/locations/uk/", "label": "SEO agency for the UK"}, {"href": "/locations/australia/", "label": "SEO agency for Australia"}, {"href": "/locations/canada/", "label": "SEO agency for Canada"}, {"href": "/locations/germany/", "label": "SEO agency for Germany"}, {"href": "/locations/uae/", "label": "SEO agency for Dubai and the UAE"}]} />
        <RelatedLinks eyebrow="International cities" title="Cities we plan for outside the US" items={[{"href": "/locations/uk/london/", "label": "SEO agency London"}, {"href": "/locations/uk/manchester/", "label": "SEO agency Manchester"}, {"href": "/locations/australia/sydney/", "label": "SEO agency Sydney"}, {"href": "/locations/australia/melbourne/", "label": "SEO agency Melbourne"}, {"href": "/locations/canada/toronto/", "label": "SEO company Toronto"}, {"href": "/locations/canada/vancouver/", "label": "SEO company Vancouver"}, {"href": "/locations/uae/dubai/", "label": "SEO agency Dubai"}, {"href": "/locations/uae/abu-dhabi/", "label": "SEO agency Abu Dhabi"}]} />
        <WhyItMatters />
        <DeepGuide slug="locations" />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
