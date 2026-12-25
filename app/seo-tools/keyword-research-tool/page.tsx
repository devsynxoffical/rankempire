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
import PageHero from '@/components/pages/seo-tools__keyword-research-tool/PageHero';
import Section from '@/components/pages/seo-tools__keyword-research-tool/Section';
import How from '@/components/pages/seo-tools__keyword-research-tool/How';
import More from '@/components/pages/seo-tools__keyword-research-tool/More';
import Faq from '@/components/pages/seo-tools__keyword-research-tool/Faq';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "Free Keyword Research Tool & Keyword Ideas | RankEmpire" },
  description: "Free keyword research tool and SEO keyword checker: get hundreds of keyword ideas from one seed term, grouped by question, commercial and local intent.",
  alternates: { canonical: "https://www.rankempire.us/seo-tools/keyword-research-tool/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Free Keyword Research Tool & Keyword Ideas | RankEmpire", description: "Free keyword research tool and SEO keyword checker: get hundreds of keyword ideas from one seed term, grouped by question, commercial and local intent.", url: "https://www.rankempire.us/seo-tools/keyword-research-tool/", images: ["https://www.rankempire.us/img/s-tech.webp"] },
  twitter: { card: 'summary_large_image', title: "Free Keyword Research Tool & Keyword Ideas | RankEmpire", description: "Free keyword research tool and SEO keyword checker: get hundreds of keyword ideas from one seed term, grouped by question, commercial and local intent." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Tools\", \"item\": \"https://www.rankempire.us/seo-tools/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Keyword Research Tool\", \"item\": \"https://www.rankempire.us/seo-tools/keyword-research-tool/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"WebApplication\", \"name\": \"Keyword Research Tool\", \"url\": \"https://www.rankempire.us/seo-tools/keyword-research-tool/\", \"applicationCategory\": \"BusinessApplication\", \"operatingSystem\": \"Any (web browser)\", \"offers\": {\"@type\": \"Offer\", \"price\": \"0\", \"priceCurrency\": \"USD\", \"availability\": \"https://schema.org/InStock\"}, \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"description\": \"Generate hundreds of keyword ideas from a seed term, grouped by intent: questions, commercial, local and comparisons.\", \"applicationSubCategory\": \"SEO tool\", \"browserRequirements\": \"Requires JavaScript\", \"isAccessibleForFree\": true, \"inLanguage\": \"en-US\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"How do I check which keywords my website ranks for?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Open the Performance report in Google Search Console and look at the Queries tab, filtered by page if needed. It lists every search your site appeared for, with clicks, impressions and average position.\"}}, {\"@type\": \"Question\", \"name\": \"What is a website keyword checker?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"A website keyword checker shows which keywords a page targets or ranks for. The page title, H1 and headings show the targeting, and Search Console shows the searches the page actually appears for.\"}}, {\"@type\": \"Question\", \"name\": \"Is this keyword research tool free?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. It is free with no sign-up and generates keyword ideas grouped by intent from any seed term.\"}}, {\"@type\": \"Question\", \"name\": \"Where do the keyword ideas come from?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"The tool combines your seed keyword with proven search patterns for questions, buying intent, comparisons and local searches. It does not show search volumes.\"}}, {\"@type\": \"Question\", \"name\": \"How do I choose which keywords to target?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Prioritize keywords with clear buying intent that match a page you have or should build, then check volume and competition.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="free" />
      <MobileMenu />
      <main id="main">
        <PageHero />
        <Section />
        <QuickAnswer slug="seo-tools/keyword-research-tool" />
        <How />
        <ToolCta title="Have the keywords, need the rankings?" text="A keyword list is the start. Our team maps each keyword to a page, writes the content and builds the links that move it up. Start with a free SEO audit, returned in 2 business days." />
        <More />
        <DeepGuide slug="seo-tools/keyword-research-tool" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
