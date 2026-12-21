import WhatsAppBand from '@/components/layout/WhatsAppBand';
import PreferredSource from '@/components/sections/PreferredSource';
import site from '@/content/site.json';
import posts from '@/content/posts.json';

// Newest guides linked from every page so new posts get crawled and indexed quickly.
const LATEST = [...posts].sort((a, b) => (b.published || '').localeCompare(a.published || '')).slice(0, 4);

const LABELS: Record<string, string> = { facebook: 'Facebook', linkedin: 'LinkedIn', instagram: 'Instagram', youtube: 'YouTube', x: 'X/Twitter' };

const ICONS: Record<string, React.ReactNode> = {
  Facebook: <path fill="currentColor" d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z" />,
  LinkedIn: <path fill="currentColor" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z" />,
  Instagram: (
    <g fill="none" stroke="currentColor" strokeWidth="2">
      <rect x="2" y="2" width="20" height="20" rx="5.5" />
      <circle cx="12" cy="12" r="4.6" />
      <circle cx="17.7" cy="6.3" r="1.3" fill="currentColor" stroke="none" />
    </g>
  ),
  YouTube: <path fill="currentColor" d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z" />,
};
const Icon = ({ name, size = 26 }: { name: string; size?: number }) =>
  ICONS[name] ? <svg viewBox="0 0 24 24" width={size} height={size} aria-hidden="true" style={{ flex: 'none' }}>{ICONS[name]}</svg> : null;

export default function Footer() {
  const socials = Object.entries(site.socials).filter(([, href]) => href).map(([k, href]) => [LABELS[k] || k, href] as [string, string]);
  return (
    <>
    <WhatsAppBand />
    <footer className="foot" id="foot">
      {"\n"}
      <a className="fstart" href="/contact-us/" id="fstart">
        <div className="fw" id="fw">
          {"Start ranking"}
        </div>
        <svg className="arr" viewBox="0 0 100 100" aria-hidden="true">
          <path d="M30 70 L70 30 M40 30 H70 V60" />
        </svg>
      </a>
      {"\n"}
      <div className="fg">
        {"\n"}
        <div className="fbr">
          <div>
            <div className="mk">
              {"RE"}
              <sup>
                {"®"}
              </sup>
            </div>
            <div className="ico">
              <a href="/" aria-label="Home">
                {"✱"}
              </a>
              <a href="/seo-services/" aria-label="Services">
                {"◉"}
              </a>
              <a href="/seo-tools/" aria-label="Free tools">
                {"</>"}
              </a>
            </div>
          </div>
          <div>
            <h4>
              {"SEO, answer engines and AI search, built around calls and revenue."}
            </h4>
            <div className="cp">
              {"© 2026 RankEmpire. All rights reserved. "}
              <a href="/privacy-policy/">
                {"Privacy"}
              </a>
              {" · "}
              <a href="/terms/">
                {"Terms"}
              </a>
            </div>
          </div>
        </div>
        {"\n"}
        <nav className="flk" aria-label="Footer">
          <a href="/seo-services/">
            {"Services "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/industries/">
            {"Industries "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/case-studies/">
            {"Results "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/seo-packages/">
            {"Pricing "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/white-label-marketing-agency/">
            {"White label "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/seo-tools/">
            {"Free tools "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/contact-us/">
            {"Contact "}
            <i>
              {"↗"}
            </i>
          </a>
          <a href="/book-a-call/">
            {"Book a call "}
            <i>
              {"↗"}
            </i>
          </a>
        </nav>
        {"\n"}
        <div className="ffl">
          <span className="fh">{"Latest guides"}</span>
          {LATEST.map((p) => (
            <a key={p.slug} href={`/blog/${p.slug}/`} style={{ whiteSpace: 'normal', fontSize: '15px', lineHeight: 1.3, maxWidth: '100%' }}>{p.title.split(':')[0]}</a>
          ))}
          <a href="/seo-tools/seo-roi-calculator/" style={{ whiteSpace: 'normal', fontSize: '15px', lineHeight: 1.3, maxWidth: '100%' }}>{"SEO ROI calculator"}</a>
          <span className="fh" style={{ display: 'block', marginTop: '28px' }}>
            {socials.length ? "Follow us" : "Explore"}
          </span>
          {socials.length ? socials.map(([label, href]) => (
            <a key={label} href={href} target="_blank" rel="noopener" style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
              <Icon name={label} />
              {label}
            </a>
          )) : (
            <>
              <a href="/blog/">
                {"Blog"}
              </a>
              <a href="/case-studies/">
                {"Case studies"}
              </a>
              <a href="/our-team/">
                {"Our team"}
              </a>
              <a href="/seo-tools/">
                {"Free tools"}
              </a>
            </>
          )}
        </div>
        {"\n"}
        <div className="fnl">
          <div className="gh" aria-hidden="true">
            {"Stay ahead"}
          </div>
          <img className="env" src="/img/envelope.webp" alt="" loading="lazy" width={600} height={588} decoding="async" style={{ height: "auto" }} />
          <div className="nb">
            <span className="fh">
              {"Newsletter"}
            </span>
            <p>
              {"One practical SEO tip a month, written by the team doing the work. No spam."}
            </p>
          </div>
          <form id="nl" data-mail="hello@rankempire.com">
            <input id="nl-e" type="email" placeholder="Your email" aria-label="Email" required />
            <button type="submit">
              {"Subscribe"}
            </button>
          </form>
        </div>
        {"\n"}
      </div>
      {"\n"}
      <section className="fcom" aria-labelledby="fcom-h">
        <div>
          <span className="fh" id="fcom-h">
            {"Community"}
          </span>
          <p>
            {site.community.description}
          </p>
        </div>
        <a className="btn wh" href={site.community.url} target="_blank" rel="noopener">
          <Icon name="Facebook" size={20} />
          {"Join the Facebook group"}
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M5 12h14M13 6l6 6-6 6" />
          </svg>
        </a>
      </section>
      {"\n"}
      <div className="freach">
        <div>
          <span className="fh">
            {"Reach out"}
          </span>
          <a className="femail" href="mailto:hello@rankempire.com">
            {"hello@rankempire.com"}
          </a>
          <PreferredSource />
        </div>
        <div className="fmeta">
          <span>
            {"rankempire.us"}
          </span>
          <span>
            {"Remote · US business hours · "}
            <b data-clock="">
              {"00:00:00"}
            </b>
            {" ET"}
          </span>
          <button type="button" id="ftop">
            {"Back to top ↑"}
          </button>
        </div>
      </div>
      {"\n"}
    </footer>
    </>
  );
}
