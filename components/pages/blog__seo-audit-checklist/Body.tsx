// Generated from content/posts/seo-audit-checklist.md by scripts/build-posts.mjs. Edit the Markdown, not this file.
import AuthorCard from '@/components/blog/AuthorCard';
import PreferredSource from '@/components/sections/PreferredSource';

export const WORDS = 1049;
export const FAQ = [{"q":"How long does an SEO audit take?","a":"A basic self-audit with free tools takes an afternoon for a small site. A professional audit of a small business site usually takes a few days to two weeks, depending on the number of pages and how deep the link and content review goes. Large sites with thousands of pages take longer."},{"q":"How often should I audit my website?","a":"Once a year for most businesses, plus a focused check before and after any redesign, platform move or large content change. Sites that publish often or change code regularly benefit from monthly monitoring of the crawling and indexing checks in between."},{"q":"Can I do an SEO audit with free tools?","a":"Yes, for crawling, indexing, on-page basics and local signals. Google Search Console is free and is the most important tool on this list. The link review and competitor comparison need paid software and some experience to read correctly."},{"q":"What is the difference between an SEO audit and an automated report?","a":"An automated report scans for technical warnings and gives every issue similar weight. An audit is a person reading that data alongside your content, links, competitors and goals, then telling you which few fixes will matter and in what order."}];

export default function Body() {
  return (
    <section className="sec" style={{ paddingTop: '50px' }}>
      <div className="wrap art" style={{ maxWidth: '1100px' }}>
        <aside className="toc" aria-label="Table of contents">
          <b>In this article</b>
          <a href="#what-an-seo-audit-should-cover">{"What an SEO audit should cover"}</a>
          <a href="#1-crawling-and-indexing">{"1. Crawling and indexing"}</a>
          <a href="#2-on-page-basics">{"2. On-page basics"}</a>
          <a href="#3-content-quality">{"3. Content quality"}</a>
          <a href="#4-links-and-authority">{"4. Links and authority"}</a>
          <a href="#5-local-signals">{"5. Local signals"}</a>
          <a href="#6-ai-search-visibility">{"6. AI search visibility"}</a>
          <a href="#how-to-prioritize-what-you-find">{"How to prioritize what you find"}</a>
          <a href="#when-to-bring-in-a-professional">{"When to bring in a professional"}</a>
          <a href="#faq">{"FAQ"}</a>
          <div className="tc">
            <strong>Need help?</strong>
            <p>Get a free SEO audit with a prioritized 90-day plan.</p>
            <a className="btn ac sm" href="/contact-us/">
              Get my audit
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M5 12h14M13 6l6 6-6 6" />
              </svg>
            </a>
          </div>
        </aside>
        <article className="prose" data-r="">
          <p>{"An SEO audit is a health check for a website: it finds what stops your pages from ranking and puts the fixes in order. This checklist is the one we use for the first pass on a new site. You can run most of it yourself in an afternoon with free tools. Where a step needs paid software or experience, we say so."}</p>
          <div className="kt"><div><b>{"6"}</b><span>{"Areas every audit should cover"}</span></div><div><b>{"25"}</b><span>{"Checks in this list"}</span></div><div><b>{"1"}</b><span>{"Afternoon to run the basics yourself"}</span></div></div>
          <h2 id="what-an-seo-audit-should-cover">{"What an SEO audit should cover"}</h2>
          <p>{"A complete audit looks at six areas: whether search engines can crawl and index the site, how each page is written and structured, the quality of the content, the links pointing to the site, local signals such as your Google Business Profile, and visibility in AI search. Many free \"audits\" only run an automated scan of the first area. A scan is useful, but it cannot tell you which problems matter for your business."}</p>
          <h2 id="1-crawling-and-indexing">{"1. Crawling and indexing"}</h2>
          <p>{"Start here, because nothing else counts if Google cannot read the page."}</p>
          <ol><li>{"Open your robots.txt file and confirm it does not block important folders. Test it with the free "}<a href="/seo-tools/robots-txt-checker/">{"robots.txt checker"}</a>{"."}</li><li>{"Confirm an XML sitemap exists, lists only live pages and is submitted in Google Search Console. The "}<a href="/seo-tools/sitemap-checker/">{"sitemap checker"}</a>{" counts the URLs and flags errors."}</li><li>{"In Search Console, open the Pages report and read the reasons pages are not indexed. \"Crawled, currently not indexed\" on important pages is a quality warning."}</li><li>{"Check that http, https, www and non-www versions all redirect to one address in a single step."}</li><li>{"Look for pages marked noindex by mistake, a common leftover from a site launch."}</li></ol>
          <h2 id="2-on-page-basics">{"2. On-page basics"}</h2>
          <ol><li>{"Every page has one H1 that says what the page is about in plain words."}</li><li>{"Every page has a unique title under about 60 characters and a description under about 155."}</li><li>{"Each page targets one main search, and no two pages target the same one."}</li><li>{"Headings follow a clear order, and images have alt text that describes them."}</li><li>{"Each important page is linked from at least a few other pages on the site."}</li></ol>
          <p>{"The free "}<a href="/seo-tools/meta-tag-checker/">{"meta tag checker"}</a>{" shows the title, description, canonical and robots tags for any URL."}</p>
          <h2 id="3-content-quality">{"3. Content quality"}</h2>
          <ol><li>{"Does each service have its own page, or do several share one?"}</li><li>{"Does the page answer the main question in its first two sentences?"}</li><li>{"Is there proof: named people, real photos, numbers, reviews, case studies?"}</li><li>{"Are there thin or near-duplicate pages, such as dozens of city pages with one word changed? These pull the whole site down and should be rewritten, merged or held out of the index."}</li><li>{"Is the content current, with dates and prices that are still true?"}</li></ol>
          <h2 id="4-links-and-authority">{"4. Links and authority"}</h2>
          <ol><li>{"Count the sites linking to you and judge their quality, not their number. Twenty links from real, relevant sites beat two thousand from link farms."}</li><li>{"Look at the anchor text. A natural profile is mostly your brand name and plain URLs."}</li><li>{"List the links your top three competitors have that you do not. That list is your outreach plan."}</li><li>{"Check for links pointing to pages that no longer exist, and redirect those pages."}</li></ol>
          <p>{"A full link review needs a paid tool. It is one of the parts of an audit where expert reading matters most, because the wrong disavow file can do harm."}</p>
          <h2 id="5-local-signals">{"5. Local signals"}</h2>
          <p>{"For any business that serves customers in an area:"}</p>
          <ol><li>{"Your Google Business Profile is claimed, verified and complete, with the right main category."}</li><li>{"Name, address and phone number are identical on your site, your profile and the main directories."}</li><li>{"You have a steady flow of recent reviews, and you reply to them."}</li></ol>
          <p>{"Our "}<a href="/blog/google-business-profile-optimization-checklist/">{"Google Business Profile checklist"}</a>{" covers this area in detail."}</p>
          <h2 id="6-ai-search-visibility">{"6. AI search visibility"}</h2>
          <ol><li>{"Check that AI crawlers such as GPTBot and PerplexityBot are not blocked, in robots.txt or by your hosting firewall."}</li><li>{"Ask ChatGPT, Perplexity and Google the questions your customers ask, and note whether your brand appears and which sources are cited."}</li><li>{"Check that key pages carry schema markup and that it validates."}</li></ol>
          <p>{"Our guide on "}<a href="/blog/how-to-rank-in-chatgpt/">{"how to rank in ChatGPT"}</a>{" explains what moves these results."}</p>
          <h2 id="how-to-prioritize-what-you-find">{"How to prioritize what you find"}</h2>
          <p>{"An audit that lists 200 issues with equal weight is not much use. Sort every finding by two questions: how much is it holding the site back, and how hard is it to fix? Fix blocking problems first (pages that cannot be indexed), then the pages closest to page one, then everything else."}</p>
          <div className="tbl-wrap"><table><thead><tr><th>{"Priority"}</th><th>{"Typical findings"}</th><th>{"When to fix"}</th></tr></thead><tbody><tr><td>{"Critical"}</td><td>{"Blocked or noindexed key pages, broken redirects"}</td><td>{"This week"}</td></tr><tr><td>{"High"}</td><td>{"Missing or duplicate titles, thin key pages, wrong profile category"}</td><td>{"This month"}</td></tr><tr><td>{"Medium"}</td><td>{"Internal links, schema, image sizes"}</td><td>{"Next 90 days"}</td></tr><tr><td>{"Low"}</td><td>{"Minor warnings from automated tools"}</td><td>{"When convenient"}</td></tr></tbody></table></div>
          <h2 id="when-to-bring-in-a-professional">{"When to bring in a professional"}</h2>
          <p>{"Run this checklist yourself first. Bring in help when the site has lost traffic and you cannot see why, before a redesign or a move to a new platform, or when the list of fixes is longer than your team can handle. Our "}<a href="/seo-audit/">{"SEO audit services"}</a>{" cover all six areas, and the first audit is free."}</p>
          <h2 id="faq">{"FAQ"}</h2>
          <h3>{"How long does an SEO audit take?"}</h3>
          <p>{"A basic self-audit with free tools takes an afternoon for a small site. A professional audit of a small business site usually takes a few days to two weeks, depending on the number of pages and how deep the link and content review goes. Large sites with thousands of pages take longer."}</p>
          <h3>{"How often should I audit my website?"}</h3>
          <p>{"Once a year for most businesses, plus a focused check before and after any redesign, platform move or large content change. Sites that publish often or change code regularly benefit from monthly monitoring of the crawling and indexing checks in between."}</p>
          <h3>{"Can I do an SEO audit with free tools?"}</h3>
          <p>{"Yes, for crawling, indexing, on-page basics and local signals. Google Search Console is free and is the most important tool on this list. The link review and competitor comparison need paid software and some experience to read correctly."}</p>
          <h3>{"What is the difference between an SEO audit and an automated report?"}</h3>
          <p>{"An automated report scans for technical warnings and gives every issue similar weight. An audit is a person reading that data alongside your content, links, competitors and goals, then telling you which few fixes will matter and in what order."}</p>
          <PreferredSource variant="post" />
          <AuthorCard />
        </article>
      </div>
    </section>
  );
}
