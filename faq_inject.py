#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json

BASE = "https://ezogear.com/"
SITE = "EZO Gear"

# 1) hero keyword tagline (after the hero <p>)
hero_tag = ('    <p class="seo-tag">📦 191 models &nbsp;·&nbsp; 🎨 OEM/ODM &nbsp;·&nbsp; '
            '🚢 FOB Ningbo — prices quoted per inquiry.</p>\n')

# 2) FAQ section + FAQPage JSON-LD, inserted before footer
faq_items = [
    ("Are you a factory or a trading company?",
     "We manufacture in our own factory and sell factory-direct. Export orders, contracts and shipping documents are handled through our Yiwu sales entity, Yiwu shanqing E‑commerce Firm (义乌珊情电子商务商行), Yiwu, Zhejiang. You get an FOB Ningbo quote tied to your model list and quantity."),
    ("How do you price your gaming desks and chairs?",
     "We quote per inquiry based on your model mix, quantity, customization and destination market, on FOB Ningbo terms. Send your list to compare against your current supplier."),
    ("What is your minimum order quantity (MOQ)?",
     "400 pcs per desk model. Gaming chairs support flexible mixed-container MOQ. All pricing is quoted on inquiry."),
    ("Do you provide OEM / ODM customization?",
     "Yes. Logo, colorway, fabric and packaging can be customized to your brand and target market."),
    ("Which port do you ship from and what is the trade term?",
     "FOB Ningbo. We ship worldwide for distributors, e-commerce sellers and OEM brands."),
    ("Can I get a fixed price list?",
     "We quote per inquiry so the price matches your quantity, model mix and destination. Contact us for FOB Ningbo pricing and lead time."),
]

faq_html = ['<section class="section soft" id="faq">', '  <div class="wrap">',
            '    <h2>Frequently asked questions</h2>',
            '    <p class="lead">Common questions from distributors and OEM buyers about our factory, models, MOQ and FOB Ningbo terms.</p>',
            '    <div class="faq">']
for q, a in faq_items:
    faq_html.append(f'      <div class="faq-item"><h4>{q}</h4><p>{a}</p></div>')
faq_html += ['    </div>', '  </div>', '</section>']

faq_ld = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in faq_items
    ],
}
faq_html.append('<script type="application/ld+json">\n' + json.dumps(faq_ld, ensure_ascii=False, indent=2) + '\n</script>')
faq_block = "\n".join(faq_html) + "\n"

fn = "index.html"
t = open(fn, encoding="utf-8").read()

# inject hero tagline
t = t.replace(
    '    <p>We supply height-adjustable gaming desks and ergonomic gaming chairs for distributors, e-commerce sellers and OEM brands worldwide. 191 catalogue models with OEM/ODM, MOQ 400 pcs and FOB Ningbo — request a quote for model-level pricing.</p>\n',
    '    <p>We supply height-adjustable gaming desks and ergonomic gaming chairs for distributors, e-commerce sellers and OEM brands worldwide. 191 catalogue models with OEM/ODM, MOQ 400 pcs and FOB Ningbo — request a quote for model-level pricing.</p>\n' + hero_tag,
    1)

# inject FAQ before footer
marker = '<footer class="site-footer">'
assert marker in t, "footer marker missing"
t = t.replace(marker, faq_block + "\n" + marker, 1)

# 3) footer first column: weave keywords
t = t.replace(
    '<p style="font-size:14px;max-width:320px">Yiwu, Zhejiang-based supplier of gaming desks and chairs. 191 models, wholesale, OEM and ODM.</p>',
    '<p style="font-size:14px;max-width:340px">Gaming desks &amp; chairs from our own factory. 191 models, wholesale, OEM and ODM, FOB Ningbo; export handled by Yiwu shanqing E‑commerce Firm.</p>',
    1)

open(fn, "w", encoding="utf-8").write(t)
print("index FAQ + keywords injected")
