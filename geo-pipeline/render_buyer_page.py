#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EZO Gear buyer landing page renderer + 4 validation gates + 5-point index registration.

Follows the STWADD GEO/SEO playbook (2026-12). Adapted for ezogear.com.
Usage: python3 geo-pipeline/render_buyer_page.py [path/to/page.json ...]
       (no args = render all geo-pipeline/pages/*.json)
"""
import json, os, re, sys, html, glob, datetime, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIPELINE = os.path.join(ROOT, 'geo-pipeline')
PAGES_DIR = os.path.join(PIPELINE, 'pages')
BASE = 'https://ezogear.com/'
WA_NUM = '8615088255784'
WA_DISPLAY = '+86 150 8825 5784'
CONTACT_EMAIL = 'jojo@ezogear.com'
TODAY = datetime.date.today().isoformat()
CSV_PATH = os.path.join(os.path.dirname(ROOT), 'seo-keywords', 'gaming-furniture-keywords.csv')

ORG = {
    '@id': BASE + '#organization',
    '@type': 'Organization',
    'name': 'Yiwu shanqing E‑commerce Firm',
    'alternateName': 'EZO Gear',
    'url': BASE,
    'description': ('EZO Gear is the export brand of our own gaming-furniture factory. Export '
                    'sales and documentation are handled by Yiwu shanqing E‑commerce Firm in '
                    'Yiwu, Zhejiang, China. 191 catalogue models of gaming desks, gaming chairs '
                    'and office/leisure chairs with OEM/ODM and FOB Ningbo shipment.'),
    'email': CONTACT_EMAIL,
    'telephone': '+86 15088255784',
    'address': {
        '@type': 'PostalAddress',
        'addressLocality': 'Yiwu',
        'addressRegion': 'Zhejiang',
        'addressCountry': 'CN'
    },
    'areaServed': 'Worldwide'
}

# REDLINE: verified-not-true or unverified claims. Any hit -> abort, do not write file.
# Confirmed structure: own factory (production) + Yiwu shanqing E-commerce Firm
# (export/sales office). Self-claims of factory ownership are ALLOWED now;
# still blocked: "cheapest", "no trading middlemen", and unverified
# certifications / founding year / capacity / search numbers / public prices.
REDLINE = [
    "china's cheapest factory", 'china cheapest factory', 'cheapest factory',
    'cheapest gaming chair factory', 'cheapest', 'no trading middlemen',
    'we are a china factory-direct supplier',
    'iso 9001', 'iso-certified', 'sgs certified', 'tuv certified', 'lfgb',
    'fda certified', 'bsci certified', 'sedex', 'aql 2.5',
    'since 2002', '20 years', '20+ years', 'founded in 2002', 'established 2002',
    'not a trading company', 'audited partner factories', 'verified supplier',
    'indicative fob', 'reference fob', 'fob unit price', 'our fob price',
    'placeholder', 'google search console', 'monthly searches', 'searches per month',
    'as featured in', 'media coverage',
    'production capacity of', 'square meters', 'sqm factory', 'employees'
]

LOGO_SVG = '''<svg class="logo-mark" viewBox="0 0 200 44" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="EZO Gear">
        <defs><linearGradient id="ezg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#0ea5b7"/></linearGradient></defs>
        <g fill="#ffffff" stroke="#ffffff" stroke-width="1.2"><rect x="2" y="6" width="7" height="32" rx="1.5"/><rect x="2" y="6" width="22" height="7" rx="1.5"/><rect x="2" y="18.5" width="17" height="7" rx="1.5"/><rect x="2" y="31" width="22" height="7" rx="1.5"/></g>
        <g fill="#ffffff" stroke="#ffffff" stroke-width="1.2"><rect x="34" y="6" width="22" height="7" rx="1.5"/><polygon points="56,11 49,11 34,33 41,33"/><rect x="34" y="31" width="22" height="7" rx="1.5"/></g>
        <g fill="url(#ezg)"><circle cx="81" cy="22" r="13"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(0 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(45 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(90 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(135 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(180 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(225 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(270 81 22)"/><rect x="78" y="3" width="6" height="8" rx="1.5" transform="rotate(315 81 22)"/></g>
        <circle cx="81" cy="22" r="6" fill="#0b1120"/>
        <text x="104" y="29" font-family="Arial, Helvetica, sans-serif" font-size="19" font-weight="800" letter-spacing="1.5" fill="url(#ezg)">GEAR</text>
      </svg>'''


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))


def word_count(d):
    text = ' '.join([
        d['quick_answer'],
        ' '.join(strip_tags(sec['html']) for sec in d['sections']),
        ' '.join(f['q'] + ' ' + f['a'] for f in d['faqs'])
    ])
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'/-]*", text))


def rel_href(h):
    """Convert root-style /path (playbook convention) to relative path from guides/ dir."""
    if not h.startswith('/'):
        return h
    t = h.lstrip('/')
    if not t:
        return '../index.html'
    if t.startswith('guides/'):
        r = t[len('guides/'):]
        return r if r else 'index.html'
    return '../' + t


def rel_all(html_str):
    return re.sub(r'href="(/[^"]*)"', lambda m: 'href="%s"' % rel_href(m.group(1)), html_str)


def validate(d, all_slugs):
    """Four gates from the playbook."""
    blob = ' '.join([
        d['title'], d['desc'], d['keywords'], d['quick_answer'],
        ' '.join(sec['h2'] + ' ' + sec['html'] for sec in d['sections']),
        ' '.join(f['q'] + ' ' + f['a'] for f in d['faqs'])
    ]).lower()
    hits = [w for w in REDLINE if w in blob]
    if hits:
        raise ValueError('[GATE 1 REDLINE] %s hits: %s' % (d['id'], hits))

    hrefs = re.findall(r'href="(/[^"]*)"', ' '.join(
        [sec['html'] for sec in d['sections']]
    ) + ' '.join(x['href'] for x in d['related']))
    for h in hrefs:
        path = h.lstrip('/').split('#')[0] or 'index.html'
        if path in all_slugs or os.path.exists(os.path.join(ROOT, path)):
            continue
        raise ValueError('[GATE 2 INTERNAL LINK] %s broken href: %s' % (d['id'], h))

    ld_blocks = build_jsonld(d)
    for blk in ld_blocks:
        json.loads(json.dumps(blk, ensure_ascii=False))

    wc = word_count(d)
    if wc < 850:
        raise ValueError('[GATE 4 WORD COUNT] %s has %d words (<850)' % (d['id'], wc))
    return wc


def quote(s):
    return urllib.parse.quote(s, safe='')


def wa_link(text):
    return 'https://wa.me/%s?text=%s' % (WA_NUM, quote(text))


def build_jsonld(d):
    page_url = BASE + 'guides/' + d['slug']
    article = {
        '@type': 'Article',
        '@id': page_url + '#article',
        'headline': d['title'],
        'description': d['desc'],
        'datePublished': TODAY,
        'dateModified': TODAY,
        'keywords': d['keywords'],
        'author': {'@id': ORG['@id']},
        'publisher': {'@id': ORG['@id']},
        'mainEntityOfPage': page_url,
        'inLanguage': 'en'
    }
    faq = {
        '@type': 'FAQPage',
        '@id': page_url + '#faq',
        'mainEntity': [{'@type': 'Question', 'name': f['q'],
                        'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}}
                       for f in d['faqs']]
    }
    crumb = {
        '@type': 'BreadcrumbList',
        '@id': page_url + '#breadcrumb',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE},
            {'@type': 'ListItem', 'position': 2, 'name': "Buyer's Guides", 'item': BASE + 'blog.html'},
            {'@type': 'ListItem', 'position': 3, 'name': d['title'], 'item': page_url}
        ]
    }
    return [article, ORG, faq, crumb]


HEADER = '''<header class="site-header">
  <div class="wrap nav">
    <div class="brand"><a href="../index.html">''' + LOGO_SVG + '''</a></div>
    <nav class="nav-links">
      <a href="../index.html">Home</a>
      <a href="../tables.html">Gaming Tables</a>
      <a href="../chairs.html">Gaming Chairs</a>
      <a href="../leisure.html">Leisure Chairs</a>
      <a href="../blog.html" class="active">Guides</a>
      <a href="../contact.html" class="btn btn-primary btn-sm">Get a Quote</a>
    </nav>
  </div>
</header>'''

FOOTER = '''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><h5>Yiwu shanqing E‑commerce Firm</h5>
        <p style="font-size:14px;max-width:340px">EZO Gear is the export brand of our own gaming-furniture factory, with a 191-model catalogue. Wholesale, OEM and ODM, FOB Ningbo; export handled by Yiwu shanqing E‑commerce Firm.</p></div>
      <div><h5>Explore</h5>
        <a href="../tables.html">Gaming Tables</a><a href="../chairs.html">Gaming Chairs</a>
        <a href="../leisure.html">Leisure Chairs</a><a href="../blog.html">Blog / Insights</a>
        <a href="../contact.html">Request Quote</a></div>
      <div><h5>Contact</h5>
        <p class="co-info">Yiwu shanqing E‑commerce Firm<br>
        <a href="mailto:''' + CONTACT_EMAIL + '''">''' + CONTACT_EMAIL + '''</a><br>
        Tel / WhatsApp: 0086 15088255784</p>
        <a href="../contact.html">Inquiry form</a></div>
    </div>
    <div class="foot-bottom">© 2026 Yiwu shanqing E‑commerce Firm · Yiwu, Zhejiang, China · Prices quoted on inquiry.</div>
  </div>
</footer>'''


def render(d):
    page_url = BASE + 'guides/' + d['slug']
    ld = '\n'.join('<script type="application/ld+json">\n%s\n</script>' %
                   json.dumps(b, ensure_ascii=False, indent=2) for b in build_jsonld(d))
    sections_html = '\n'.join(
        '<section class="gp-sec"><h2>%s</h2>%s</section>' % (html.escape(s['h2']), rel_all(s['html']))
        for s in d['sections'])
    faq_html = '\n'.join(
        '<details class="gp-faq"><summary>%s</summary><p>%s</p></details>' %
        (html.escape(f['q']), html.escape(f['a'])) for f in d['faqs'])
    related_html = '\n'.join(
        '<a class="gp-related-card" href="%s">%s →</a>' %
        (html.escape(rel_href(x['href'])), html.escape(x['label'])) for x in d['related'])
    wa = wa_link(d['wa_text'])
    mailto = 'mailto:%s?subject=%s&body=%s' % (CONTACT_EMAIL, quote(d['mail_subject']), quote(d['mail_body']))
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="keywords" content="%(keywords)s">
<meta name="robots" content="index, follow">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="article">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="EZO Gear">
<link rel="canonical" href="%(url)s">
<link rel="stylesheet" href="../assets/css/style.css">
<link rel="stylesheet" href="guides.css">
%(ld)s
</head>
<body>
%(header)s
<main class="gp-main">
<div class="gp-wrap">
  <nav class="gp-crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a> <span>/</span> <a href="../blog.html">Blog / Insights</a> <span>/</span> <span>%(cluster)s</span></nav>
  <div class="gp-eyebrow">B2B BUYER'S GUIDE · %(cluster)s</div>
  <h1>%(title)s</h1>

  <div class="gp-quick"><strong>Quick answer:</strong> %(quick)s</div>

  <div class="gp-convert">
    <a href="%(wa)s" class="btn btn-wa btn-lg" target="_blank" rel="noopener">Ask on WhatsApp →</a>
    <a href="%(mailto)s" class="btn btn-primary btn-lg">Send Inquiry by Email</a>
    <a href="../tables.html" class="btn btn-outline btn-lg">Browse 46 Table Models</a>
  </div>

  %(sections)s

  <section class="gp-sec gp-related"><h2>Related Buyer Guides &amp; Catalog</h2>
    <div class="gp-related-grid">%(related)s</div>
  </section>

  <section class="gp-sec"><h2>Frequently Asked Questions</h2>%(faq)s</section>

  <section class="gp-sec gp-next"><h2>Next Step — Get a Quotation</h2>
    <p>Send us four things and we will reply with an FOB Ningbo quotation and lead time: <strong>(1) model SKU or target spec</strong>, <strong>(2) quantity</strong>, <strong>(3) destination market</strong>, and <strong>(4) logo / colorway / packaging requirements</strong>. If you are unsure which model fits, send a reference photo or link and we will propose a match.</p>
    <div class="gp-convert">
      <a href="%(wa)s" class="btn btn-wa btn-lg" target="_blank" rel="noopener">WhatsApp %(wa_display)s →</a>
      <a href="../contact.html" class="btn btn-primary btn-lg">Open Inquiry Form</a>
    </div>
  </section>
</div>
</main>
%(footer)s
<a href="%(wa)s" class="float-wa" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">↗</a>
</body>
</html>
''' % dict(title=html.escape(d['title']), desc=html.escape(d['desc']),
           keywords=html.escape(d['keywords']), url=page_url, ld=ld,
           cluster=html.escape(d['cluster']), quick=d['quick_answer'],
           wa=wa, mailto=mailto, wa_display=WA_DISPLAY,
           header=HEADER, footer=FOOTER,
           sections=sections_html, related=related_html, faq=faq_html)


def register(d):
    """Five registration points, idempotent."""
    url = BASE + 'guides/' + d['slug']
    register_blog_card(d)

    llms_p = os.path.join(ROOT, 'llms.txt')
    s = open(llms_p, encoding='utf-8').read()
    entry = '- [%s](%s)' % (d['title'], url)
    if url not in s:
        marker = '## Authoritative guides & pages\n'
        s = s.replace(marker, marker + entry + '\n', 1)
        idx_marker = '## Guides Index (A–Z)\n'
        if idx_marker not in s:
            s = s.rstrip('\n') + '\n\n' + idx_marker + entry + '\n'
        else:
            s = s.replace(idx_marker, idx_marker + entry + '\n', 1)
        open(llms_p, 'w', encoding='utf-8').write(s)

    sm_p = os.path.join(ROOT, 'sitemap.xml')
    sm = open(sm_p, encoding='utf-8').read() if os.path.exists(sm_p) else '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n</urlset>\n'
    if url not in sm:
        block = '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n' % (url, TODAY)
        sm = sm.replace('</urlset>', block + '</urlset>')
        open(sm_p, 'w', encoding='utf-8').write(sm)

    in_p = os.path.join(ROOT, 'indexnow_urllist.json')
    urls = json.load(open(in_p, encoding='utf-8')) if os.path.exists(in_p) else []
    if url not in urls:
        urls.append(url)
        json.dump(urls, open(in_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

    if os.path.exists(CSV_PATH):
        lines = open(CSV_PATH, encoding='utf-8').read().splitlines()
        out = []
        for ln in lines:
            if ln.startswith(d['id'] + ','):
                cols = ln.split(',')
                cols[9] = 'published'
                cols[10] = TODAY
                ln = ','.join(cols)
            out.append(ln)
        open(CSV_PATH, 'w', encoding='utf-8').write('\n'.join(out) + '\n')


def register_blog_card(d):
    """Idempotently add a card for this page to the single hub (blog.html)."""
    bp = os.path.join(ROOT, 'blog.html')
    s = open(bp, encoding='utf-8').read()
    if d['slug'] in s:
        return
    n = len(glob.glob(os.path.join(PAGES_DIR, '*.json'))) + 2
    card = ('    <a class="article-card" href="guides/%s">\n'
            '      <div class="num">%02d</div>\n'
            '      <div class="body">\n'
            '        <h3>%s</h3>\n'
            '        <p>%s</p>\n'
            '        <span class="go">Read the guide →</span>\n'
            '      </div>\n'
            '    </a>\n\n') % (d['slug'], n, html.escape(d['title']), html.escape(d['quick_answer'][:220]))
    marker = '    <div class="cta-box"'
    assert marker in s, 'blog.html cta-box anchor missing'
    s = s.replace(marker, card + marker, 1)
    open(bp, 'w', encoding='utf-8').write(s)


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(PAGES_DIR, '*.json')))
    all_slugs = set(os.path.basename(f).replace('.json', '.html')
                    for f in glob.glob(os.path.join(PAGES_DIR, '*.json')))
    for f in files:
        d = json.load(open(f, encoding='utf-8'))
        wc = validate(d, all_slugs)
        out = os.path.join(ROOT, 'guides', d['slug'])
        open(out, 'w', encoding='utf-8').write(render(d))
        register(d)
        print('OK %s | %s | %d words | %s' % (d['id'], d['slug'], wc, out))


if __name__ == '__main__':
    main()
