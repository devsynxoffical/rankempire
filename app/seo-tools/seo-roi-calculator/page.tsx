import type { Metadata } from 'next';
import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import DeepGuide from '@/components/sections/DeepGuide';
import OrgSchema from '@/components/seo/OrgSchema';
import QuickAnswer from '@/components/seo/QuickAnswer';
import PageHero from '@/components/pages/seo-tools__seo-roi-calculator/PageHero';
import Section from '@/components/pages/seo-tools__seo-roi-calculator/Section';
import How from '@/components/pages/seo-tools__seo-roi-calculator/How';
import More from '@/components/pages/seo-tools__seo-roi-calculator/More';
import Faq from '@/components/pages/seo-tools__seo-roi-calculator/Faq';
import Pmq from '@/components/sections/Pmq';
import Robo from '@/components/sections/Robo';

export const metadata: Metadata = {
  title: { absolute: "SEO ROI Calculator: Free Return on SEO Tool | RankEmpire" },
  description: "Free SEO ROI calculator: enter your monthly SEO cost, extra leads, close rate and customer value to see revenue, ROI and break-even leads.",
  alternates: { canonical: "https://www.rankempire.us/seo-tools/seo-roi-calculator/" },
  robots: "index,follow,max-image-preview:large,max-snippet:-1",
  openGraph: { type: 'website', siteName: 'RankEmpire', locale: 'en_US', title: "SEO ROI Calculator: Free Return on SEO Tool | RankEmpire", description: "Free SEO ROI calculator: enter your monthly SEO cost, extra leads, close rate and customer value to see revenue, ROI and break-even leads.", url: "https://www.rankempire.us/seo-tools/seo-roi-calculator/", images: ["https://www.rankempire.us/img/x-price.webp"] },
  twitter: { card: 'summary_large_image', title: "SEO ROI Calculator: Free Return on SEO Tool | RankEmpire", description: "Free SEO ROI calculator: enter your monthly SEO cost, extra leads, close rate and customer value to see revenue, ROI and break-even leads." },
};

export default function Page() {
  return (
    <>
      <OrgSchema />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"BreadcrumbList\", \"itemListElement\": [{\"@type\": \"ListItem\", \"position\": 1, \"name\": \"Home\", \"item\": \"https://www.rankempire.us/\"}, {\"@type\": \"ListItem\", \"position\": 2, \"name\": \"SEO Tools\", \"item\": \"https://www.rankempire.us/seo-tools/\"}, {\"@type\": \"ListItem\", \"position\": 3, \"name\": \"SEO ROI Calculator\", \"item\": \"https://www.rankempire.us/seo-tools/seo-roi-calculator/\"}]}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"WebApplication\", \"name\": \"SEO ROI Calculator\", \"url\": \"https://www.rankempire.us/seo-tools/seo-roi-calculator/\", \"applicationCategory\": \"BusinessApplication\", \"operatingSystem\": \"Any\", \"offers\": {\"@type\": \"Offer\", \"price\": \"0\", \"priceCurrency\": \"USD\"}, \"provider\": {\"@id\": \"https://www.rankempire.us/#org\"}}" }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: "{\"@context\": \"https://schema.org\", \"@type\": \"FAQPage\", \"mainEntity\": [{\"@type\": \"Question\", \"name\": \"How do you calculate SEO ROI?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"SEO ROI is the revenue SEO brings in, minus what you pay for SEO, divided by what you pay, times 100. Revenue is extra organic leads multiplied by your close rate and the value of a customer. This calculator does the math as you type, using numbers from your own business.\"}}, {\"@type\": \"Question\", \"name\": \"What is a good ROI for SEO?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Any ROI above 0 percent means SEO earns more than it costs in that month. Because rankings keep working after the work is done, many businesses judge SEO over 6 to 12 months rather than one month. Use your own lead and sales numbers from Search Console and your CRM instead of averages.\"}}, {\"@type\": \"Question\", \"name\": \"How long does it take for SEO to pay for itself?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"It depends on how fast extra leads arrive. Google Maps and long-tail searches often move within 60 to 90 days, while competitive searches take four to six months. Use the break-even number in this calculator to see how many extra leads a month you need before SEO pays for itself.\"}}, {\"@type\": \"Question\", \"name\": \"Should I use customer value or lifetime value?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Use the gross profit from a typical first job if you want a cautious number, or lifetime value if customers come back and you know that figure. Whichever you choose, use the same basis every month so the results stay comparable over time.\"}}, {\"@type\": \"Question\", \"name\": \"Where do I find my extra organic leads?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Count calls, forms and bookings that came from organic search, using call tracking, form source fields or GA4 key events. Compare a month before SEO started with a month after to estimate the extra leads. Search Console shows the clicks that led to those leads.\"}}]}" }} />
      <SkipLink />
      <Preloader />
      <Header active="free" />
      <MobileMenu />
      <main id="main">
        <PageHero />
        <Section />
        <QuickAnswer slug="seo-tools/seo-roi-calculator" />
        <How />
        <DeepGuide slug="seo-tools/seo-roi-calculator" />
        <More />
        <Faq />
        <Pmq />
        <Robo />
      </main>
      <Footer />
    </>
  );
}
