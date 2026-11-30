import Script from 'next/script';

export default function Section() {
    return (
    <section style={{paddingBottom: "clamp(60px,7vw,100px)"} as React.CSSProperties}>
      <div className="wrap" style={{maxWidth: "1060px"} as React.CSSProperties}>
        <div className="tool xtool" id="roi" data-r="">
          <div className="form">
            <label>
              {"Monthly SEO cost ($)"}
              <input id="r-cost" type="number" min="0" inputMode="decimal" defaultValue="599" />
            </label>
            <label>
              {"Extra leads from organic search per month"}
              <input id="r-leads" type="number" min="0" inputMode="decimal" defaultValue="10" />
            </label>
            <label>
              {"Close rate (%)"}
              <input id="r-close" type="number" min="0" max="100" inputMode="decimal" defaultValue="20" />
            </label>
            <label>
              {"Average value of a customer ($)"}
              <input id="r-value" type="number" min="0" inputMode="decimal" defaultValue="1000" />
            </label>
          </div>
          <div className="out" id="r-out" aria-live="polite"></div>
        </div>
        <div className="note" style={{marginTop: "16px"} as React.CSSProperties}>
          <span>
            {"The starting numbers are example inputs, not results. Replace them with your own. Runs in your browser, nothing is stored. Want a plan for your numbers? "}
            <a className="tlink" href="/seo-audit/">
              {"Get a free SEO audit"}
            </a>
          </span>
        </div>
      </div>
      <Script src="/assets/roi.js?v=1" strategy="lazyOnload" />
    </section>
  );
}
