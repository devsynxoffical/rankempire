// Service call to action for free tool pages: turns a tool user into an audit request.
export default function ToolCta({ title, text }: { title: string; text: string }) {
  return (
    <section className="tool-cta" aria-labelledby="tool-cta-h">
      <div className="wrap tool-cta-in">
        <div>
          <h2 id="tool-cta-h">{title}</h2>
          <p>{text}</p>
        </div>
        <div className="tool-cta-b">
          <a className="btn ac" href="/seo-audit/">Get a free SEO audit</a>
          <a className="tool-cta-l" href="/seo-services/">See our SEO services</a>
        </div>
      </div>
    </section>
  );
}
