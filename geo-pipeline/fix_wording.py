#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-time wording cleanup: remove unverified claims across the whole site.
Replaces 'China's cheapest factory / direct factory price / no trading middlemen /
we are a manufacturer' with verifiable, factual wording based on the real catalogue.
Idempotent: running twice produces no further changes.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_FILES = [
    'index.html', 'tables.html', 'chairs.html', 'leisure.html', 'contact.html',
    'blog.html', 'gaming-desk-sourcing-report.html', 'gaming-chair-vs-office-chair.html',
    'guides/wholesale-gaming-desk-supplier-china.html'
]
PY_FILES = ['seo_enhance.py', 'faq_inject.py', 'make_tech_files.py']

# Exact-string replacements (longest first). Safe to re-run.
REPL = [
    # --- Remote report / hub claims ---
    ('<li><strong>Factory-direct:</strong> Yiwu shanqing E‑commerce Firm, based in Yiwu, Zhejiang — no trading middlemen.</li>',
     '<li><strong>Export supply company:</strong> Yiwu shanqing E‑commerce Firm, based in Yiwu, Zhejiang — we state our legal entity openly and do not hide the sourcing element.</li>'),
    ('EZO Gear is a Yiwu, Zhejiang-based manufacturer of gaming desks and chairs for global B2B buyers.',
     'EZO Gear is a Yiwu, Zhejiang-based gaming-furniture supply brand for global B2B buyers.'),
    ('Zhejiang Yiwu-based manufacturer of gaming desks and chairs. Wholesale, OEM and ODM for global buyers.',
     'Yiwu, Zhejiang-based supplier of gaming desks and chairs. 191 models, wholesale, OEM and ODM.'),
    ('Get the 2026 FOB price list + full 190-SKU catalog',
     'Request the 2026 catalog + FOB Ningbo quotation'),
    ('Want the 2026 FOB price list + full 190-SKU catalog?',
     'Want the 2026 catalog + FOB Ningbo quotation?'),
    # --- Titles ---
    ("EZO Gear — China's Cheapest Factory for Gaming Desks & Chairs | Direct Factory Price",
     "EZO Gear — Gaming Desks & Chairs Supply from Yiwu, China | OEM/ODM, MOQ 400"),
    ("Wholesale Gaming Chairs — China Cheapest Factory | Direct Factory Price | EZO Gear",
     "Wholesale Gaming Chairs from China | OEM/ODM, Mixed-MOQ | EZO Gear"),
    ("Wholesale Office & Leisure Chairs — China Cheapest Factory | Direct Factory Price | EZO Gear",
     "Wholesale Office & Leisure Chairs from China | OEM/ODM | EZO Gear"),
    ("Wholesale Gaming Desks — China Cheapest Factory | Direct Factory Price | EZO Gear",
     "Wholesale Gaming Desks from China | OEM/ODM, MOQ 400 | EZO Gear"),
    ("Request a Quote — Direct Factory Price | EZO Gear",
     "Request a Quote — FOB Ningbo Gaming Furniture | EZO Gear"),

    # --- Meta descriptions / JSON-LD descriptions ---
    ("China cheapest factory for gaming desks and chairs. Direct factory price, OEM/ODM, low MOQ 400 pcs. Wholesale gaming tables & ergonomic gaming chairs from Yiwu, Zhejiang.",
     "Yiwu-based supplier of 191 gaming desk and chair models with OEM/ODM, MOQ 400 pcs and FOB Ningbo shipment. Prices quoted per inquiry."),
    ("China cheapest factory for gaming desks and chairs. We supply direct factory price wholesale gaming furniture with OEM/ODM, low MOQ and FOB Ningbo shipping from Yiwu, Zhejiang.",
     "Yiwu shanqing E‑commerce Firm supplies 191 models of gaming desks, gaming chairs and office/leisure chairs with OEM/ODM and FOB Ningbo shipment. Based in Yiwu, Zhejiang."),
    ("China cheapest factory for gaming desks and chairs. We supply direct factory price wholesale gaming furniture with OEM/ODM, low MOQ and FOB Ningbo shipping from Yiwu, Zhejiang.",
     "Yiwu shanqing E‑commerce Firm supplies 191 models of gaming desks, gaming chairs and office/leisure chairs with OEM/ODM and FOB Ningbo shipment. Based in Yiwu, Zhejiang."),
    ("Direct factory price gaming desk & chair brand. China cheapest factory for wholesale gaming furniture, OEM/ODM.",
     "EZO Gear is a Yiwu-based gaming-furniture supply brand with a 191-model catalogue, OEM/ODM and FOB Ningbo shipment."),
    ("Buy gaming chairs direct from China's cheapest factory. Racing-style and ergonomic mesh chairs. Direct factory price, OEM/ODM, mixed-container MOQ, FOB Ningbo.",
     "Wholesale racing-style and ergonomic gaming chairs from a Yiwu-based supplier. 20 models, OEM/ODM, mixed-container MOQ, FOB Ningbo."),
    ("Buy office and leisure chairs direct from China's cheapest factory. Visitor, training, task, executive, folding and banquet chairs — 100+ models. Direct factory price, OEM/ODM, FOB Ningbo.",
     "Wholesale office and leisure chairs from a Yiwu-based supplier. Visitor, training, task, executive, folding and banquet chairs — 125 models, OEM/ODM, FOB Ningbo."),
    ("Buy gaming desks direct from China's cheapest factory. Electric & manual height-adjustable, fixed and LED corner desks. Direct factory price, MOQ 400, OEM/ODM, FOB Ningbo.",
     "Wholesale gaming desks from a Yiwu-based supplier. Electric & manual height-adjustable, fixed and LED corner desks — 46 models, MOQ 400, OEM/ODM, FOB Ningbo."),
    ("Request direct factory price and FOB quote for gaming desks and chairs. China cheapest factory, MOQ 400 pcs, OEM/ODM. Reply within 24h.",
     "Request an FOB Ningbo quote for gaming desks and chairs. 191 models, MOQ 400 pcs, OEM/ODM. Prices quoted per inquiry."),
    ("China cheapest factory for gaming desks and chairs. Direct factory price, wholesale, OEM and ODM for global buyers. Based in Yiwu, Zhejiang.",
     "Yiwu-based supplier of gaming desks and chairs. 191 models, wholesale, OEM and ODM, FOB Ningbo. Prices quoted per inquiry."),
    ("China cheapest factory for gaming desks &amp; chairs. Direct factory price, wholesale, OEM and ODM for global buyers. Based in Yiwu, Zhejiang.",
     "Yiwu-based supplier of gaming desks &amp; chairs. 191 models, wholesale, OEM and ODM, FOB Ningbo."),
    ("China cheapest factory for gaming desks &amp; chairs. Direct factory price, wholesale, OEM and ODM for global buyers.",
     "Yiwu-based supplier of gaming desks &amp; chairs. 191 models, wholesale, OEM and ODM, FOB Ningbo."),
    ("Zhejiang Yiwu-based manufacturer of gaming desks and chairs. Wholesale, OEM and ODM for global buyers.",
     "Yiwu, Zhejiang-based supplier of gaming desks and chairs. 191 models, wholesale, OEM and ODM."),

    # --- Hero / body copy ---
    ("We design and manufacture height-adjustable gaming desks and ergonomic gaming chairs for distributors, e-commerce and OEM brands worldwide. Request a quote — pricing shared on inquiry.",
     "We supply height-adjustable gaming desks and ergonomic gaming chairs for distributors, e-commerce sellers and OEM brands worldwide. 191 catalogue models with OEM/ODM, MOQ 400 pcs and FOB Ningbo — request a quote for model-level pricing."),
    ("🏭 China cheapest factory &nbsp;·&nbsp; 💰 Direct factory price — wholesale gaming desks &amp; chairs, OEM/ODM.",
     "📦 191 models &nbsp;·&nbsp; 🎨 OEM/ODM &nbsp;·&nbsp; 🚢 FOB Ningbo — prices quoted per inquiry."),
    ("A Yiwu, Zhejiang-based gaming-furniture manufacturer serving B2B buyers who need stable supply — beyond samples, we keep production capacity available for repeat and bulk orders.",
     "A Yiwu, Zhejiang-based gaming-furniture supply company serving B2B buyers who need a reliable catalogue and clear terms — 191 models with OEM/ODM, MOQ 400 pcs per desk model and FOB Ningbo shipment."),
    ("<div class=\"ic\">🏭</div><h4>Factory-direct</h4><p>Lower cost and faster lead times — no trading middlemen between you and production.</p>",
     "<div class=\"ic\">📋</div><h4>Clear specification</h4><p>Model-level sizes, adjustment ranges and MOQ published so you can shortlist before requesting a quote.</p>"),
    ("Common questions from distributors and OEM buyers about our direct factory price and supply.",
     "Common questions from distributors and OEM buyers about our models, MOQ and FOB Ningbo terms."),

    # --- FAQ Q&A (body + JSON-LD, kept word-for-word identical) ---
    ("Are you a direct factory or a trading company?", "Are you a factory or a trading company?"),
    ("We are a China factory-direct supplier (Yiwu shanqing E‑commerce Firm). You get a direct factory price with no trading middlemen — lower cost and faster lead times.",
     "We are an export supply company (Yiwu shanqing E‑commerce Firm) based in Yiwu, Zhejiang. We state our legal entity openly and do not hide the sourcing element. You get an FOB Ningbo quote tied to your model list and quantity."),
    ("Are you the cheapest gaming chair factory in China?", "How do you price your gaming desks and chairs?"),
    ("As a China cheapest factory for gaming desks and chairs, we keep our direct factory price low through vertical production and OEM/ODM volume. Request a quote to compare against your current supplier.",
     "We quote per inquiry based on your model mix, quantity, customization and destination market, on FOB Ningbo terms. Send your list to compare against your current supplier."),
    ("Can I get a public price list?", "Can I get a fixed price list?"),
    ("No public price list — we quote a direct factory price per inquiry so it stays tied to your quantity, model mix and destination. Contact us for FOB pricing and lead time.",
     "We quote per inquiry so the price matches your quantity, model mix and destination. Contact us for FOB Ningbo pricing and lead time."),
]


def apply(text):
    for old, new in REPL:
        text = text.replace(old, new)
    return text


def main():
    changed = []
    for fn in HTML_FILES + PY_FILES:
        p = os.path.join(ROOT, fn)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        t = apply(s)
        # also handle &nbsp; / apostrophe variants in python script literals
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            changed.append(fn)
    print('Updated:', ', '.join(changed))


if __name__ == '__main__':
    main()
