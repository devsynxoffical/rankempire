// Top block of a single case study page (/case-studies/<slug>/): breadcrumb, headline numbers and the
// unedited Search Console screenshot. Uses the same card styles as the case studies hub.
export type CaseHeroProps = {
  num: string;
  h1: string;
  lead: string;
  metrics: { value: string; suffix: string; label: string }[];
  tags: string[];
  image: string;
  alt: string;
  width: number;
  height: number;
  badgeA: { title: string; subtitle: string };
  badgeB: { title: string; subtitle: string };
  // Optional second Search Console view of the same account (for example the 7 day view).
  extra?: { image: string; alt: string; width: number; height: number; caption: string };
};

const Arrow = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M5 12h14M13 6l6 6-6 6" />
  </svg>
);

export default function CaseHero(p: CaseHeroProps) {
  return (
    <section className="mr mr-all" aria-labelledby="case-h" style={{ paddingTop: 'clamp(84px, 8vw, 110px)' }}>
      <div className="wrap">
        <nav aria-label="Breadcrumb" style={{ fontSize: '13px', textTransform: 'uppercase', letterSpacing: '.04em', marginBottom: '22px', color: 'var(--ink2)' }}>
          <a href="/">Home</a>
          {' / '}
          <a href="/case-studies/">Case studies</a>
          {' / '}
          <span aria-current="page" style={{ fontWeight: 600 }}>Case {p.num}</span>
        </nav>
        <article className="cs-card">
          <div className="rgrid">
            <div style={{ minWidth: 0 }}>
              <span className="eyb pill">
                <i></i>
                Verified client result · Case {p.num}
              </span>
              <h1 id="case-h" className="h2" style={{ margin: '14px 0 12px', fontSize: 'clamp(28px, 3.2vw, 44px)' }}>{p.h1}</h1>
              <p className="lead" style={{ fontSize: '17px', lineHeight: 1.6, color: 'var(--ink2)' }}>{p.lead}</p>
              <div className="rk">
                {p.metrics.map((m, i) => (
                  <div className={`k${i + 1}`} key={m.label}>
                    <b>
                      <span>{m.value}</span>
                      {m.suffix}
                    </b>
                    <span>{m.label}</span>
                  </div>
                ))}
              </div>
              <div className="rmeta">
                {p.tags.map((t) => (
                  <span key={t}>{t}</span>
                ))}
              </div>
              <div style={{ marginTop: '24px', display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
                <a className="btn dk" href="/contact-us/">
                  Get a free SEO audit
                  <Arrow />
                </a>
                <a className="btn ln" href="/case-studies/">
                  All verified reports
                  <Arrow />
                </a>
              </div>
            </div>
            <div className="rwrap" style={{ minWidth: 0 }}>
              <div className="bframe">
                <div className="bb">
                  <i></i>
                  <i></i>
                  <i></i>
                  <span>search.google.com / search-console / performance</span>
                  <em className="bb-live">
                    <span className="live-dot"></span>
                    Live client data
                  </em>
                </div>
                <img src={p.image} alt={p.alt} loading="eager" width={p.width} height={p.height} />
              </div>
              <div className="rbadge a">
                <span className="g">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <circle cx="12" cy="12" r="9" />
                    <circle cx="12" cy="12" r="5" />
                    <circle cx="12" cy="12" r="1" />
                  </svg>
                </span>
                <span>
                  <b>{p.badgeA.title}</b>
                  {p.badgeA.subtitle}
                </span>
              </div>
              <div className="rbadge b">
                <span className="g">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <path d="M4 20V4M4 20h16M8 16l4-5 3 3 5-7" />
                  </svg>
                </span>
                <span>
                  <b>{p.badgeB.title}</b>
                  {p.badgeB.subtitle}
                </span>
              </div>
            </div>
          </div>
          {p.extra ? (
            <figure style={{ margin: '40px auto 0', maxWidth: '980px' }}>
              <div className="bframe" style={{ transform: 'none' }}>
                <div className="bb">
                  <i></i>
                  <i></i>
                  <i></i>
                  <span>search.google.com / search-console / performance</span>
                </div>
                <img src={p.extra.image} alt={p.extra.alt} loading="lazy" width={p.extra.width} height={p.extra.height} style={{ width: '100%', height: 'auto' }} />
              </div>
              <figcaption style={{ marginTop: '12px', fontSize: '14px', color: 'var(--ink2)' }}>{p.extra.caption}</figcaption>
            </figure>
          ) : null}
        </article>
      </div>
    </section>
  );
}
