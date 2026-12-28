import QuickAnswer from '@/components/seo/QuickAnswer';
import ToolCta from '@/components/sections/ToolCta';
import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import PageHero from '@/components/pages/seo-tools__robots-txt-checker/PageHero';
import Section from '@/components/pages/seo-tools__robots-txt-checker/Section';
import How from '@/components/pages/seo-tools__robots-txt-checker/How';
import More from '@/components/sections/More';
import Faq from '@/components/pages/seo-tools__robots-txt-checker/Faq';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "Free Robots.txt Checker & Tester | RankEmpire" },
  description: "Free robots.txt checker: test whether a URL is allowed or blocked for Googlebot, Bingbot and AI crawlers like GPTBot, based on your robots.txt rules.",
  alternates: { canonical: "https://www.rankempire.us/seo-tools/robots-txt-checker/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Free Robots.txt Checker & Tester | RankEmpire", description: "Free robots.txt checker: test whether a URL is allowed or blocked for Googlebot, Bingbot and AI crawlers like GPTBot, based on your robots.txt rules.", url: "https://www.rankempire.us/seo-tools/robots-txt-checker/", images: ["https://www.rankempire.us/img/s-tech.webp"] },
  twitter: { card: 'summary_large_image', title: "Free Robots.txt Checker & Tester | RankEmpire", description: "Free robots.txt checker: test whether a URL is allowed or blocked for Googlebot, Bingbot and AI crawlers like GPTBot, based on your robots.txt rules." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Tools\", \"item\": \"https://www.rankempire.us/seo-tools/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Robots.txt Checker\", \"item\": \"https://www.rankempire.us/seo-tools/robots-txt-checker/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"WebApplication\", \"name\": \"Robots.txt Checker\", \"url\": \"https://www.rankempire.us/seo-tools/robots-txt-checker/\", \"applicationCategory\": \"BusinessApplication\", \"operatingSystem\": \"Any (web browser)\", \"offers\": {\"@type\": \"Offer\", \"price\": \"0\", \"priceCurrency\": \"USD\", \"availability\": \"https://schema.org/InStock\"}, \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"description\": \"Free robots.txt checker: test whether a URL is allowed or blocked for Googlebot, Bingbot and AI crawlers like GPTBot, based on your robots.txt rules.\", \"applicationSubCategory\": \"SEO tool\", \"browserRequirements\": \"Requires JavaScript\", \"isAccessibleForFree\": true, \"inLanguage\": \"en-US\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"Does robots.txt remove pages from Google?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"No. It blocks crawling, not indexing. To remove a page from results, use a noindex tag and allow crawling.\"}}, {\"@type\": \"Question\", \"name\": \"How are conflicting rules resolved?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"The most specific matching rule wins. If an Allow and a Disallow rule have the same length, Allow wins.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="free" />
      <MobileMenu />
      <main id="main">
        <PageHero />
        <Section />
        <QuickAnswer slug="seo-tools/robots-txt-checker" />
        <How />
        <ToolCta title="Crawlers allowed, pages still not ranking?" text="A clean robots.txt file lets search engines in, but it does not make pages rank. Our team checks crawling, indexing, content and links together in a free SEO audit, returned in 2 business days." />
        <More />
        <DeepGuide slug="seo-tools/robots-txt-checker" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
