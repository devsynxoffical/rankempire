import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import ToolCta from '@/components/sections/ToolCta';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import PageHero from '@/components/pages/seo-tools__keyword-rank-checker/PageHero';
import Section from '@/components/pages/seo-tools__keyword-rank-checker/Section';
import How from '@/components/pages/seo-tools__keyword-rank-checker/How';
import More from '@/components/pages/seo-tools__keyword-rank-checker/More';
import Faq from '@/components/pages/seo-tools__keyword-rank-checker/Faq';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "Free Keyword Rank Checker & Position Checker | RankEmpire" },
  description: "Free keyword rank checker: see where your website ranks in Google for any keyword and who ranks above you. No sign-up. Check your keyword position now.",
  alternates: { canonical: "https://www.rankempire.us/seo-tools/keyword-rank-checker/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "Free Keyword Rank Checker & Position Checker | RankEmpire", description: "Free keyword rank checker: see where your website ranks in Google for any keyword and who ranks above you. No sign-up. Check your keyword position now.", url: "https://www.rankempire.us/seo-tools/keyword-rank-checker/", images: ["https://www.rankempire.us/img/s-tech.webp"] },
  twitter: { card: 'summary_large_image', title: "Free Keyword Rank Checker & Position Checker | RankEmpire", description: "Free keyword rank checker: see where your website ranks in Google for any keyword and who ranks above you. No sign-up. Check your keyword position now." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Tools\", \"item\": \"https://www.rankempire.us/seo-tools/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"Keyword Rank Checker\", \"item\": \"https://www.rankempire.us/seo-tools/keyword-rank-checker/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"WebApplication\", \"name\": \"Keyword Rank Checker\", \"url\": \"https://www.rankempire.us/seo-tools/keyword-rank-checker/\", \"applicationCategory\": \"BusinessApplication\", \"operatingSystem\": \"Any (web browser)\", \"offers\": {\"@type\": \"Offer\", \"price\": \"0\", \"priceCurrency\": \"USD\", \"availability\": \"https://schema.org/InStock\"}, \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}, \"description\": \"Free online keyword rank checker: check SEO ranking for any keyword, see where your site and competitors appear in Google results. No sign-up needed.\", \"applicationSubCategory\": \"SEO tool\", \"browserRequirements\": \"Requires JavaScript\", \"isAccessibleForFree\": true, \"inLanguage\": \"en-US\"}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"How do I check the rank of my site on Google?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Search your keyword in a private browser window from the location you serve, copy the result URLs and paste them into this rank checker. It shows the position of your site and the competitors above you. Run the check on the same device and from the same location each time, so your results stay comparable from week to week.\"}}, {\"@type\": \"Question\", \"name\": \"How can I rank my website higher on Google?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Match each page to one main search, answer it better than the pages above you, fix technical problems that slow or block the page, and earn links from relevant sites. Our free SEO score checker shows on-page fixes for any page.\"}}, {\"@type\": \"Question\", \"name\": \"Is there a free online SEO rank tracker?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. Google Search Console is free and records your average position for every query. This rank checker is also free for one-off checks with no sign-up. Search Console shows the trend over months, while this tool shows the exact page of results for one search right now. Many businesses use both together.\"}}, {\"@type\": \"Question\", \"name\": \"Why does my rank change on another device?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Google personalizes results by location, device and search history. Rankings on mobile and desktop also differ, so compare checks made in the same way. For the most accurate picture, check in a private window from the city you serve, and use the average position in Search Console as your long-term number.\"}}, {\"@type\": \"Question\", \"name\": \"How often should I check my keyword rankings?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Weekly is enough. Daily positions move a little, so judge progress by the trend over several weeks. Check after any big change, such as a new page or a Google Business Profile update, and compare the same keywords each time. Search Console keeps 16 months of position history for free.\"}}, {\"@type\": \"Question\", \"name\": \"Why do I paste the results?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Search engines do not allow automated scraping from browsers, and results vary by location. Pasting results from your own search gives the most accurate local position. It also means the tool never sends your keywords anywhere. Everything runs in your browser, and nothing you paste is stored on our servers.\"}}, {\"@type\": \"Question\", \"name\": \"Can you track rankings automatically?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. Our SEO plans include rank tracking across your whole service area. Tracking covers the keywords from your audit, for each city and service you target, and every month you get a Search Console report that shows rankings next to clicks, calls and leads. Plans start at $599 a month.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="free" />
      <MobileMenu />
      <main id="main">
        <PageHero />
        <Section />
        <QuickAnswer slug="seo-tools/keyword-rank-checker" />
        <How />
        <ToolCta title="Not on page 1 for your keyword?" text="This tool shows where you rank. Our team works on moving you up: a free SEO audit, returned in 2 business days, shows what is holding the page back and what to fix first." />
        <More />
        <DeepGuide slug="seo-tools/keyword-rank-checker" />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
