# Helpers for content edits: guide sections (content/guides.json) and FAQs (visible FXDATA + FAQPage schema).
import json, re
G = json.load(open('content/guides.json'))
LOG = []
def nodash(t):
    assert '—' not in t and '–' not in t, t[:80]
    return t
def save():
    json.dump(G, open('content/guides.json', 'w'), indent=2, ensure_ascii=False); open('content/guides.json', 'a').write('\n')
def guide_section(route, h, p, index=None):
    nodash(h); nodash(p); secs = G[route]['sections']
    assert not any(x['h'] == h for x in secs), (route, h)
    if index is None: secs.append({'h': h, 'p': p})
    else: secs.insert(index, {'h': h, 'p': p})
    LOG.append((route, 'section', h))
def add_faqs(route, items):
    d = route.replace('/', '__')
    f = f'components/pages/{d}/Faq.tsx'; s = open(f).read()
    m = re.search(r'__html: ("(?:[^"\\]|\\.)*")', s); raw = json.loads(m.group(1))
    pre, arr = raw.split('window.FXDATA=', 1); data, rest = arr.split(';window.FXMAIL', 1)
    fx = json.loads(data); tags = fx[0].get('t', []) if fx else []; have = {x['q'] for x in fx}
    new = [(q, a) for q, a in items if q not in have]
    for q, a in reversed(new): fx.insert(0, {'c': 'general', 'q': nodash(q), 'a': nodash(a), 't': tags})
    s = s.replace(m.group(1), json.dumps(pre + 'window.FXDATA=' + json.dumps(fx, ensure_ascii=False) + ';window.FXMAIL' + rest, ensure_ascii=False), 1); open(f, 'w').write(s)
    p = f'app/{route}/page.tsx'; s = open(p).read()
    for m in re.finditer(r'__html: ("(?:[^"\\]|\\.)*")', s):
        o = json.loads(json.loads(m.group(1)))
        if o.get('@type') == 'FAQPage':
            names = {x['name'] for x in o['mainEntity']}
            for q, a in reversed(new):
                if q not in names: o['mainEntity'].insert(0, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
            s = s.replace(m.group(1), json.dumps(json.dumps(o, ensure_ascii=False), ensure_ascii=False), 1); break
    else: raise SystemExit('no FAQPage ' + route)
    open(p, 'w').write(s); LOG.append((route, 'faqs', [q for q, _ in new]))
