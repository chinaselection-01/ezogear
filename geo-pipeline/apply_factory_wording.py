#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Flip sitewide wording to the confirmed structure:
   own factory (production) + Yiwu shanqing E-commerce Firm (export/sales office).
Keeps verifiable facts only: 191 models, MOQ 400, FOB Ningbo, OEM/ODM, inquiry pricing.
Still avoids: 'cheapest', 'no trading middlemen', unverified certs/founding year/capacity.
Idempotent: running twice makes no further changes.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [
    'index.html', 'tables.html', 'chairs.html', 'leisure.html', 'contact.html',
    'blog.html', 'gaming-desk-sourcing-report.html', 'gaming-chair-vs-office-chair.html',
    'guides/wholesale-gaming-desk-supplier-china.html',
    'seo_enhance.py', 'faq_inject.py', 'make_tech_files.py', 'llms.txt',
]

REPL = [
    # --- meta / og / twitter descriptions ---
    ("Yiwu-based supplier of 191 gaming desk and chair models with OEM/ODM, MOQ 400 pcs and FOB Ningbo shipment. Prices quoted per inquiry.",
     "Gaming desks and chairs from our own factory — 191 models, OEM/ODM, MOQ 400 pcs, FOB Ningbo. Export handled by Yiwu shanqing E‑commerce Firm. Prices quoted on inquiry."),
    ("Wholesale gaming desks from a Yiwu-based supplier. Electric & manual height-adjustable, fixed and LED corner desks — 46 models, MOQ 400, OEM/ODM, FOB Ningbo.",
     "Wholesale gaming desks from our own factory. Electric & manual height-adjustable, fixed and LED corner desks — 46 models, MOQ 400, OEM/ODM, FOB Ningbo."),
    ("Wholesale racing-style and ergonomic gaming chairs from a Yiwu-based supplier. 20 models, OEM/ODM, mixed-container MOQ, FOB Ningbo.",
     "Wholesale racing-style and ergonomic gaming chairs from our own factory. 20 models, OEM/ODM, mixed-container MOQ, FOB Ningbo."),
    ("Wholesale office and leisure chairs from a Yiwu-based supplier. Visitor, training, task, executive, folding and banquet chairs — 125 models, OEM/ODM, FOB Ningbo.",
     "Wholesale office and leisure chairs from our own factory. Visitor, training, task, executive, folding and banquet chairs — 125 models, OEM/ODM, FOB Ningbo."),

    # --- Organization JSON-LD description (all pages + seo_enhance.py) ---
    ("Yiwu shanqing E‑commerce Firm supplies 191 models of gaming desks, gaming chairs and office/leisure chairs with OEM/ODM and FOB Ningbo shipment. Based in Yiwu, Zhejiang.",
     "EZO Gear is the export brand of our own gaming-furniture factory. Export sales and documentation are handled by Yiwu shanqing E‑commerce Firm (义乌珊情电子商务商行), Yiwu, Zhejiang; 191 models, OEM/ODM and FOB Ningbo shipment."),

    # --- Brand JSON-LD description ---
    ("EZO Gear is a Yiwu-based gaming-furniture supply brand with a 191-model catalogue, OEM/ODM and FOB Ningbo shipment.",
     "EZO Gear is the export brand of our own gaming-furniture factory, with a 191-model catalogue, OEM/ODM and FOB Ningbo shipment."),

    # --- index lead / hero tag / feature card ---
    ("A Yiwu, Zhejiang-based gaming-furniture supply company serving B2B buyers who need a reliable catalogue and clear terms — 191 models with OEM/ODM, MOQ 400 pcs per desk model and FOB Ningbo shipment.",
     "A gaming-furniture manufacturer with our own factory, serving B2B buyers with factory-direct pricing and clear terms — 191 models with OEM/ODM, MOQ 400 pcs per desk model and FOB Ningbo shipment. Export orders are handled through our Yiwu sales office."),
    ("📦 191 models &nbsp;·&nbsp; 🎨 OEM/ODM &nbsp;·&nbsp; 🚢 FOB Ningbo — prices quoted per inquiry.",
     "🏭 Our own factory &nbsp;·&nbsp; 📦 191 models &nbsp;·&nbsp; 🎨 OEM/ODM &nbsp;·&nbsp; 🚢 FOB Ningbo — prices quoted per inquiry."),
    ('<div class="ic">📋</div><h4>Clear specification</h4><p>Model-level sizes, adjustment ranges and MOQ published so you can shortlist before requesting a quote.</p>',
     '<div class="ic">🏭</div><h4>Our own factory</h4><p>We manufacture in our own factory — factory-direct pricing and quality control, with export orders handled by our Yiwu sales office.</p>'),

    # --- FAQ lead + answer (body + JSON-LD kept word-for-word identical) ---
    ("Common questions from distributors and OEM buyers about our models, MOQ and FOB Ningbo terms.",
     "Common questions from distributors and OEM buyers about our factory, models, MOQ and FOB Ningbo terms."),
    ("We are an export supply company (Yiwu shanqing E‑commerce Firm) based in Yiwu, Zhejiang. We state our legal entity openly and do not hide the sourcing element. You get an FOB Ningbo quote tied to your model list and quantity.",
     "We manufacture in our own factory and sell factory-direct. Export orders, contracts and shipping documents are handled through our Yiwu sales entity, Yiwu shanqing E‑commerce Firm (义乌珊情电子商务商行), Yiwu, Zhejiang. You get an FOB Ningbo quote tied to your model list and quantity."),

    # --- footers ---
    ("Yiwu-based supplier of gaming desks &amp; chairs. 191 models, wholesale, OEM and ODM, FOB Ningbo.",
     "Gaming desks &amp; chairs from our own factory. 191 models, wholesale, OEM and ODM, FOB Ningbo; export handled by Yiwu shanqing E‑commerce Firm."),
    ("Zhejiang Yiwu-based supplier of gaming desks, chairs and office & leisure furniture. Wholesale, OEM and ODM for global buyers.",
     "Gaming desks, chairs and office &amp; leisure furniture from our own factory. Wholesale, OEM and ODM for global buyers; export handled from Yiwu, Zhejiang."),
    ("EZO Gear is a Yiwu-based gaming-furniture supply brand with a 191-model catalogue. Wholesale, OEM",
     "EZO Gear is the export brand of our own gaming-furniture factory, with a 191-model catalogue. Wholesale, OEM"),

    # --- remote reports ---
    ("EZO Gear is a Yiwu, Zhejiang-based gaming-furniture supply brand for global B2B buyers.",
     "EZO Gear is a gaming-furniture manufacturer with its own factory, serving global B2B buyers through its Yiwu sales office, Yiwu shanqing E‑commerce Firm."),
    ("<li><strong>Export supply company:</strong> Yiwu shanqing E‑commerce Firm, based in Yiwu, Zhejiang — we state our legal entity openly and do not hide the sourcing element.</li>",
     "<li><strong>Our own factory + Yiwu sales office:</strong> We manufacture in our own factory; export orders, contracts and shipping documents are handled by Yiwu shanqing E‑commerce Firm, based in Yiwu, Zhejiang.</li>"),

    # --- P0 buyer landing page ---
    ("Gaming-furniture supply brand operated by Yiwu shanqing E‑commerce Firm in Yiwu, Zhejiang, China. 191 catalogue models of gaming desks, gaming chairs and office/leisure chairs with OEM/ODM and FOB Ningbo shipment.",
     "EZO Gear is the export brand of our own gaming-furniture factory. Export sales and documentation are handled by Yiwu shanqing E‑commerce Firm in Yiwu, Zhejiang, China. 191 catalogue models of gaming desks, gaming chairs and office/leisure chairs with OEM/ODM and FOB Ningbo shipment."),
    ("is a gaming-furniture supply brand operated by <strong>Yiwu shanqing E‑commerce Firm</strong>, based in Yiwu, Zhejiang, China.",
     "is the export brand of <strong>our own gaming-furniture factory</strong>. Production is in-house; export sales, contracts and shipping documents are handled through our Yiwu sales office, <strong>Yiwu shanqing E‑commerce Firm</strong> (义乌珊情电子商务商行), Yiwu, Zhejiang, China."),
    ("We are an export supply company and we state that openly — we do not hide the sourcing element or make claims about factory ownership, certifications or capacity that we cannot back with documents.",
     "We manufacture in our own factory and sell factory-direct, so pricing, samples and quality all come from one source. We publish only verifiable facts — no claimed certifications, capacity figures or founding year without documents on file."),

    # --- llms.txt / make_tech_files.py header ---
    ("Gaming desks, gaming chairs and office/leisure chairs supplied by Yiwu shanqing E‑commerce Firm, based in Yiwu, Zhejiang, China. 191 catalogue models, OEM/ODM, MOQ 400 pcs per desk model, FOB Ningbo. Prices quoted on inquiry.",
     "Gaming desks, gaming chairs and office/leisure chairs manufactured in our own factory and exported through Yiwu shanqing E‑commerce Firm (义乌珊情电子商务商行), Yiwu, Zhejiang, China. 191 catalogue models, OEM/ODM, MOQ 400 pcs per desk model, FOB Ningbo. Prices quoted on inquiry."),
]


def apply(text):
    for old, new in REPL:
        text = text.replace(old, new)
    return text


def main():
    changed = []
    for fn in FILES:
        p = os.path.join(ROOT, fn)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        t = apply(s)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            changed.append(fn)
    print('Updated:', ', '.join(changed))


if __name__ == '__main__':
    main()
