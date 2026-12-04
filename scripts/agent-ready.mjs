// Post-build step for the static export (run after `next build` with STATIC_EXPORT=1):
//   node scripts/agent-ready.mjs [outDir]
// 1. Strips the Next.js client runtime and the inline React payload from every HTML page. The site
//    renders fully on the server and its interactive parts are plain scripts in /assets, so this
//    payload only duplicated the page (about two thirds of the HTML) and cost agents tokens.
// 2. Writes a Markdown twin (index.md) next to every page and links it with rel="alternate".
//    .htaccess serves it for Accept: text/markdown.
// 3. Writes /mcp/pages.json, the page index the MCP endpoint (/mcp) searches.
import fs from 'node:fs';
import path from 'node:path';

const OUT = path.resolve(process.argv[2] || 'out');
const SITE = 'https://www.rankempire.us';

function walk(dir, acc = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { if (e.name !== '_next') walk(p, acc); }
    else if (e.name.endsWith('.html')) acc.push(p);
  }
  return acc;
}

// ---------- 1. strip the client runtime ----------
function strip(html) {
  return html
    .replace(/<script>\(?self\.__next_f[\s\S]*?<\/script>/g, '')
    .replace(/<script>\(self\.__next_s=[\s\S]*?<\/script>/g, '')
    .replace(/<script\b[^>]*\bsrc="\/_next\/static\/chunks\/[^"]*"[^>]*><\/script>/g, '')
    .replace(/<link\b[^>]*\bhref="\/_next\/static\/chunks\/[^"]*"[^>]*\/?>/g, '')
    .replace(/<div hidden=""><!--\$--><!--\/\$--><\/div>/g, '');
}

// ---------- 2. HTML to Markdown ----------
const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
const DROP = new Set(['script', 'style', 'svg', 'noscript', 'template', 'iframe', 'form', 'button', 'select', 'textarea', 'video', 'audio', 'canvas', 'dialog']);
const BLOCK = new Set(['p', 'div', 'section', 'article', 'header', 'footer', 'aside', 'main', 'figure', 'figcaption', 'ul', 'ol', 'table', 'blockquote', 'details', 'summary', 'dl', 'dt', 'dd', 'nav', 'address', 'label', 'fieldset']);

function decode(s) {
  return s
    .replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
    .replace(/&#x27;|&#39;|&apos;/g, "'").replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(+d)).replace(/&amp;/g, '&');
}
const attr = (a, n) => { const m = a.match(new RegExp(`\\b${n}="([^"]*)"`)); return m ? decode(m[1]) : null; };
const abs = (u) => (u.startsWith('/') ? SITE + u : u);

function toMarkdown(html) {
  const tok = /<!--[\s\S]*?-->|<(\/?)([a-zA-Z][a-zA-Z0-9]*)((?:[^>"']|"[^"]*"|'[^']*')*)>|([^<]+)/g;
  let out = '';
  let skip = null; // { tag, depth }
  const inline = []; // stack of { tag, start, href }
  const lists = [];
  let pre = 0;
  let table = null;
  let m;
  while ((m = tok.exec(html))) {
    const [, close, rawTag, attrs, text] = m;
    if (text !== undefined) {
      if (skip) continue;
      const t = decode(text);
      out += pre ? t : t.replace(/\s+/g, ' ');
      continue;
    }
    if (!rawTag) continue; // comment
    const tag = rawTag.toLowerCase();
    if (skip) {
      if (tag === skip.tag && !VOID.has(tag)) skip.depth += close ? -1 : 1;
      if (skip.depth === 0) skip = null;
      continue;
    }
    if (!close) {
      const hidden = /\baria-hidden="true"/.test(attrs) || /\shidden(=""|\s|$)/.test(attrs);
      if (DROP.has(tag) || hidden) { if (!VOID.has(tag) && !/\/\s*$/.test(attrs)) skip = { tag, depth: 1 }; continue; }
    }
    if (/^h[1-6]$/.test(tag)) { out += close ? '\n\n' : `\n\n${'#'.repeat(+tag[1])} `; continue; }
    switch (tag) {
      case 'br': out += '\n'; break;
      case 'hr': out += '\n\n---\n\n'; break;
      case 'img': { const alt = attr(attrs, 'alt'); const src = attr(attrs, 'src'); if (alt && src && alt.trim().split(/\s+/).length >= 4) out += `![${alt}](${abs(src)})`; break; }
      case 'ul': case 'ol':
        if (close) lists.pop(); else lists.push({ ol: tag === 'ol', n: 0 });
        out += '\n\n'; break;
      case 'li':
        if (!close) { const l = lists[lists.length - 1]; const ind = '  '.repeat(Math.max(0, lists.length - 1)); out += `\n${ind}${l && l.ol ? `${++l.n}.` : '-'} `; }
        break;
      case 'pre': pre += close ? -1 : 1; out += close ? '\n```\n\n' : '\n\n```\n'; break;
      case 'table': table = close ? null : { rows: 0 }; out += '\n\n'; break;
      case 'tr':
        if (!close) out += '\n|';
        else if (table && ++table.rows === 1) { const cells = (out.slice(out.lastIndexOf('\n|')).match(/\|/g) || []).length - 1; out += `\n|${' --- |'.repeat(Math.max(1, cells))}`; }
        break;
      case 'td': case 'th': if (close) out += ' |'; else out += ' '; break;
      case 'a': case 'strong': case 'b': case 'em': case 'code':
        if (!close) inline.push({ tag, start: out.length, href: attr(attrs, 'href') });
        else {
          let i = inline.length - 1; while (i >= 0 && inline[i].tag !== tag) i--;
          if (i < 0) break;
          const { start, href } = inline.splice(i, 1)[0];
          const inner = out.slice(start).replace(/\s+/g, ' ').trim();
          if (!inner) { out = out.slice(0, start); break; }
          let w = inner;
          if (tag === 'a') w = href && !href.startsWith('#') && !href.startsWith('javascript:') ? `[${inner}](${abs(href)})` : inner;
          else if (tag === 'code') w = `\`${inner}\``;
          else if (tag === 'em') w = `*${inner}*`;
          else w = `**${inner}**`;
          const lead = /^\s/.test(out.slice(start)) ? ' ' : '';
          const next = html.slice(tok.lastIndex, tok.lastIndex + 1);
          out = out.slice(0, start) + lead + w + (tag !== 'code' && /[A-Z0-9]/.test(next) ? ' ' : '');
        }
        break;
      case 'span':
        // Sibling spans are laid out apart by CSS; keep a space so their words do not run together.
        if (close && /^\s*<(span|em|strong|b|a)\b|^[A-Z0-9$]/.test(html.slice(tok.lastIndex, tok.lastIndex + 8))) out += ' ';
        break;
      default:
        if (BLOCK.has(tag)) out += '\n\n';
    }
  }
  return out
    .split('\n').map((l) => l.replace(/[ \t]+$/g, '').replace(/^(\s*)[ \t]+(?=[^\s-\d#|`])/, '$1')).join('\n')
    .replace(/^[ \t]*(- |\d+\. )\s*$/gm, '')
    .replace(/^#{1,6}\s*$/gm, '')
    .replace(/ +([.,;:!?)])/g, '$1')
    .replace(/ {2,}/g, ' ')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
}

function meta(html) {
  const title = decode((html.match(/<title>([\s\S]*?)<\/title>/) || [, ''])[1]).trim();
  const description = decode((html.match(/<meta name="description" content="([^"]*)"/) || [, ''])[1]).trim();
  const canonical = (html.match(/<link rel="canonical" href="([^"]*)"/) || [, ''])[1];
  return { title, description, canonical };
}

function section(p) {
  if (p.startsWith('/locations/')) return 'locations';
  if (p.startsWith('/blog/')) return 'blog';
  if (p.startsWith('/seo-tools/')) return 'tools';
  if (p.startsWith('/seo-for-') || p === '/industries/') return 'industries';
  if (['/', '/about-us/', '/our-team/', '/contact-us/', '/case-studies/', '/book-a-call/', '/privacy-policy/', '/terms/'].includes(p)) return 'company';
  return 'services';
}

// ---------- run ----------
const files = walk(OUT);
const index = [];
let before = 0, after = 0;
for (const f of files) {
  const rel = '/' + path.relative(OUT, f).split(path.sep).join('/');
  let html = fs.readFileSync(f, 'utf8');
  before += html.length;
  html = strip(html);
  const isPage = rel.endsWith('/index.html');
  if (isPage) {
    const p = rel.slice(0, -'index.html'.length);
    const robotsNoindex = /<meta name="robots" content="[^"]*noindex/.test(html);
    const md = `${p}index.md`;
    if (!html.includes('type="text/markdown"')) html = html.replace('</head>', `<link rel="alternate" type="text/markdown" href="${md}"/></head>`);
    const { title, description, canonical } = meta(html);
    const body = (html.match(/<main\b[^>]*>([\s\S]*)<\/main>/) || html.match(/<body\b[^>]*>([\s\S]*)<\/body>/) || [, ''])[1];
    const front = `---\ntitle: ${JSON.stringify(title)}\ndescription: ${JSON.stringify(description)}\nurl: ${canonical || SITE + p}\n---\n\n`;
    fs.writeFileSync(path.join(path.dirname(f), 'index.md'), front + toMarkdown(body) + '\n');
    if (!robotsNoindex) index.push({ path: p, section: section(p), title: title.replace(/ \| RankEmpire$/, ''), description });
  }
  after += html.length;
  fs.writeFileSync(f, html);
}
fs.mkdirSync(path.join(OUT, 'mcp'), { recursive: true });
index.sort((a, b) => a.path.localeCompare(b.path));
fs.writeFileSync(path.join(OUT, 'mcp', 'pages.json'), JSON.stringify(index));
console.log(`agent-ready: ${files.length} html files, ${index.length} pages indexed, HTML ${(before / 1e6).toFixed(1)}MB -> ${(after / 1e6).toFixed(1)}MB`);
