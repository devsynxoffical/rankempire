import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import OrgSchema from '@/components/seo/OrgSchema';
import SearchSurfaces from '@/components/sections/SearchSurfaces';
import PersonSchema from '@/components/seo/PersonSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import DeepGuide from '@/components/sections/DeepGuide';
import V0 from '@/components/pages/about-us/V0';
import Statement from '@/components/pages/about-us/Statement';
import Beliefs from '@/components/pages/about-us/Beliefs';
import Fd5 from '@/components/sections/Fd5';
import Results from '@/components/pages/about-us/Results';
import Trust from '@/components/sections/Trust';
import Faq from '@/components/pages/about-us/Faq';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: "About Us: SEO Built for Compounding Growth",
  description: "Learn about RankEmpire, an SEO company for local businesses, e-commerce brands and SaaS companies, and the principles behind how we work.",
  alternates: { canonical: "https://www.rankempire.us/about-us/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "About Us: SEO Built for Compounding Growth", description: "Learn about RankEmpire, an SEO company for local businesses, e-commerce brands and SaaS companies, and the principles behind how we work.", url: "https://www.rankempire.us/about-us/", images: ["https://www.rankempire.us/img/team.webp"] },
  twitter: { card: 'summary_large_image', title: "About Us: SEO Built for Compounding Growth", description: "Learn about RankEmpire, an SEO company for local businesses, e-commerce brands and SaaS companies, and the principles behind how we work." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"About Us\", \"item\": \"https://www.rankempire.us/about-us/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"How long does SEO take to work?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Most clients see early movement in 60 to 90 days and meaningful results in 4 to 6 months. Competitive markets and new websites take longer. We share a realistic timeline after the audit. Google Maps and long-tail searches usually move first, then broader terms. You can watch progress in your own Search Console data each month, starting with impressions.\"}}, {\"@type\": \"Question\", \"name\": \"What is included in every RankEmpire plan?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"An initial audit, a prioritized roadmap, the work itself, monthly reporting in plain English and a live dashboard. You also get a named strategist you can reach directly. Every plan starts with technical fixes and Google Business Profile work, then the pages and links that matter most for your market. Local plans start at $599 a month.\"}}, {\"@type\": \"Question\", \"name\": \"Do you work with businesses outside the US?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Our focus is the US market, but we support international SEO for US companies expanding abroad and for brands entering the US. Our pages, pricing and reporting are built for US searches. If you sell into the US from another country, the free audit shows what it would take to rank for US buyers.\"}}, {\"@type\": \"Question\", \"name\": \"Do I have to sign a long contract?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"No. After a 3 month onboarding period, plans are month to month. You can cancel with 30 days notice. The onboarding period covers the audit fixes, Google Business Profile work and first pages, which take about three months to set up. After that you stay because the results are worth it, not because of a contract.\"}}, {\"@type\": \"Question\", \"name\": \"Are there setup fees?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"No setup fees on standard plans. Custom enterprise programs may include a one-time onboarding project, quoted up front. Standard plans are priced per month, from $599 for one location, and the audit before you sign is free. Any extra project is quoted in writing before work starts, so there are no surprise costs on your invoice.\"}}, {\"@type\": \"Question\", \"name\": \"Can I change plans later?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Yes. You can upgrade or downgrade at the start of any month. Many clients start with one location and move up as they add locations or services. The change takes effect at the start of the next month, and your reports carry on without a break.\"}}]}" }} />
      <PersonSchema />
      <SkipLink />
      <Preloader />
      <Header active="company" />
      <MobileMenu />
      <main id="main">
        <V0 />
        <QuickAnswer slug="about-us" type="AboutPage" />
        <Statement />
        <SearchSurfaces slug="about-us" kind="hub" audience="your business" kw="seo agency" question="How do I choose an SEO agency?" />
        <Beliefs />
        <Fd5 />
        <Results />
        <DeepGuide slug="about-us" />
        <Trust />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
