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
              {"Keyword Rank Checker "}
              <em>
                {"FAQ"}
              </em>
            </h2>
            <p data-r="">
              {"How the tool works and what to do with the results."}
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
                {"2"}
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
                  {"2"}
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
                {" / 2"}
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
      <script dangerouslySetInnerHTML={{ __html: "window.FXDATA=[{\"c\": \"general\", \"q\": \"How do I check the rank of my site on Google?\", \"a\": \"Search your keyword in a private browser window from the location you serve, copy the result URLs and paste them into this rank checker. It shows the position of your site and the competitors above you. Run the check on the same device and from the same location each time, so your results stay comparable from week to week.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"How can I rank my website higher on Google?\", \"a\": \"Match each page to one main search, answer it better than the pages above you, fix technical problems that slow or block the page, and earn links from relevant sites. Our free SEO score checker shows on-page fixes for any page.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"Is there a free online SEO rank tracker?\", \"a\": \"Yes. Google Search Console is free and records your average position for every query. This rank checker is also free for one-off checks with no sign-up. Search Console shows the trend over months, while this tool shows the exact page of results for one search right now. Many businesses use both together.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"Why does my rank change on another device?\", \"a\": \"Google personalizes results by location, device and search history. Rankings on mobile and desktop also differ, so compare checks made in the same way. For the most accurate picture, check in a private window from the city you serve, and use the average position in Search Console as your long-term number.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"How often should I check my keyword rankings?\", \"a\": \"Weekly is enough. Daily positions move a little, so judge progress by the trend over several weeks. Check after any big change, such as a new page or a Google Business Profile update, and compare the same keywords each time. Search Console keeps 16 months of position history for free.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"Why do I paste the results?\", \"a\": \"Search engines do not allow automated scraping from browsers, and results vary by location. Pasting results from your own search gives the most accurate local position. It also means the tool never sends your keywords anywhere. Everything runs in your browser, and nothing you paste is stored on our servers.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}, {\"c\": \"general\", \"q\": \"Can you track rankings automatically?\", \"a\": \"Yes. Our SEO plans include rank tracking across your whole service area. Tracking covers the keywords from your audit, for each city and service you target, and every month you get a Search Console report that shows rankings next to clicks, calls and leads. Plans start at $599 a month.\", \"t\": [\"Plain English\", \"Free audit\", \"No contracts\"]}];window.FXMAIL=\"hello@rankempire.com\"" }} />
    </section>
  );
}
