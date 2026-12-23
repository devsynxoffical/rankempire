export default function Faq() {
  return (
    <section className="fxs" id="faq" aria-labelledby="fx-h">
      <div className="wrap">
        {"\n"}
        <div className="fx-head">
          <div>
            <span className="eyb pill" data-r="">
              <i></i>
              {"FAQ"}
            </span>
            <h2 id="fx-h" className="h2" data-r="">
              {"SEO in Vancouver: "}
              <em>
                {"FAQ"}
              </em>
            </h2>
            <p data-r="">
              {"Questions Vancouver business owners ask before hiring an SEO agency."}
            </p>
          </div>
          {"\n"}
          <div className="fx-stats" data-r="">
            <div>
              <b>
                {"2 days"}
              </b>
              <span>
                {"to your free audit"}
              </span>
            </div>
            <div>
              <b>
                {"<24h"}
              </b>
              <span>
                {"reply time"}
              </span>
            </div>
            <div>
              <b>
                {"5"}
              </b>
              <span>
                {"questions answered"}
              </span>
            </div>
          </div>
        </div>
        {"\n"}
        <div className="fx" id="fx">
          <aside className="fx-l">
            <label className="fx-search">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <circle cx="11" cy="11" r="7" />
                <path d="m20 20-4-4" />
              </svg>
              <input id="fxs" type="search" placeholder="Search questions" aria-label="Search questions" />
            </label>
            <div className="fx-tabs" id="fxt">
              <button type="button" className="on" data-c="all">
                {"All"}
                <b>
                  {"5"}
                </b>
              </button>
            </div>
            <ol className="fx-list" id="fxl"></ol>
            <div className="fx-empty" id="fxe">
              {"No match. Ask it below and we will answer."}
            </div>
          </aside>
          {"\n"}
          <div className="fx-r">
            <div className="fx-top">
              <span className="fx-av">
                {"RE"}
              </span>
              <div>
                <b>
                  {"RankEmpire"}
                </b>
                <small>
                  {"Usually replies within a day"}
                </small>
              </div>
              <span className="fx-ct" id="fxc">
                <em>
                  {"01"}
                </em>
                {" / 5"}
              </span>
              <div className="fx-nav">
                <button type="button" id="fxp" aria-label="Previous question">
                  {"←"}
                </button>
                <button type="button" id="fxn" aria-label="Next question">
                  {"→"}
                </button>
              </div>
            </div>
            {"\n"}
            <div className="fx-chat" id="fxchat" aria-live="polite"></div>
            <div className="fx-rel" id="fxr"></div>
            {"\n"}
            <form className="fx-ask" id="fxa">
              <input id="fxq" placeholder="Ask your own question..." aria-label="Ask your own question" />
              <button type="submit">
                <span>
                  {"Send"}
                </span>
                {" ↗"}
              </button>
            </form>
          </div>
        </div>
        {"\n"}
      </div>
      <script dangerouslySetInnerHTML={{ __html: "window.FXDATA=[{\"c\": \"general\", \"q\": \"How long does SEO take in Vancouver?\", \"a\": \"Most businesses see movement on city and neighbourhood searches in three to six months. Vancouver-wide terms in property, renovation and legal services can take a year, because those fields are crowded. We start where distance helps you, in your own city, and report rankings by city each month.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"Do you have an office in Vancouver?\", \"a\": \"No. RankEmpire works remotely from the United States, and our working day overlaps with Vancouver's. We meet by video call and report by email. Your local rankings come from your own address, reviews and pages. We are clear about being remote so you can weigh that against a local agency.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"Do I need pages in other languages?\", \"a\": \"Only if your customers search in them. In Richmond and Surrey, many people search in Chinese or Punjabi, and a properly written page in that language can win searches competitors never see. It must be written by a fluent speaker, not machine translated. We plan the structure and tags; the writing needs a native writer.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"How much does SEO cost for a Vancouver business?\", \"a\": \"RankEmpire plans start at $599 a month for one location, $1,199 for up to three and $2,199 for four or more. Prices are in US dollars and plans are month to month after a three-month onboarding. Every plan begins with a free audit returned in 2 business days.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"What does an SEO expert do for a Vancouver business?\", \"a\": \"An SEO expert finds why your site is not shown for the searches your customers make, then fixes it. For a Vancouver business that usually means the Google Business Profile, pages for each service and area, reviews and local links. With RankEmpire one senior strategist leads the account and reports to you each month from Google Search Console.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"What SEO services do you offer in Vancouver?\", \"a\": \"We offer local SEO, Google Business Profile management, technical SEO, service and area pages, reviews, link building and AI search optimization for businesses across Metro Vancouver. Every plan includes all of these. The work begins with a free audit and a 90-day roadmap, and plans are month to month after a three-month onboarding.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}];window.FXMAIL=\"hello@rankempire.com\"" }} />
    </section>
  );
}
