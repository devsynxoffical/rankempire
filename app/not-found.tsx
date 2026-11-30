import SkipLink from '@/components/layout/SkipLink';
import Preloader from '@/components/layout/Preloader';
import Header from '@/components/layout/Header';
import MobileMenu from '@/components/layout/MobileMenu';
import Footer from '@/components/layout/Footer';
import PageHero from '@/components/pages/404/PageHero';

export const metadata = { title: 'Page not found | RankEmpire', robots: { index: false, follow: true } };

export default function NotFound() {
  return (
    <>
      <SkipLink />
      <Preloader />
      <Header active="" />
      <MobileMenu />
      <main id="main">
        <PageHero />
      </main>
      <Footer />
    </>
  );
}
