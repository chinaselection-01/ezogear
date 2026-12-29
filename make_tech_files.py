#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# DEPRECATED generator: do NOT re-run as-is. It would overwrite the richer
# llms.txt (wording guidelines + 3 registered guides) and sitemap.xml now live.
# Wording below is kept aligned with the confirmed own-factory structure only
# so no stale claims remain in the repo.
import os

BASE = "https://ezogear.com/"

# ---- llms.txt (GEO index for AI engines) ----
llms = f"""# EZO Gear
> Gaming desks, gaming chairs and office/leisure chairs manufactured in our own factory and exported through Yiwu shanqing E‑commerce Firm (义乌珊情电子商务商行), Yiwu, Zhejiang, China. 191 catalogue models, OEM/ODM, MOQ 400 pcs per desk model, FOB Ningbo. Prices quoted on inquiry.

## Products
- Gaming Tables (electric / manual height-adjustable, fixed & LED corner desks): {BASE}tables.html
- Gaming Chairs (racing-style & ergonomic mesh chairs): {BASE}chairs.html

## Pages
- Home: {BASE}
- Gaming Tables catalog: {BASE}tables.html
- Gaming Chairs catalog: {BASE}chairs.html
- Leisure & Office Chairs catalog: {BASE}leisure.html
- Request a Quote: {BASE}contact.html

## Insights / Articles (B2B sourcing reports)
- Blog & Sourcing Reports index: {BASE}blog.html
- Sourcing Gaming Desks from China — 2026 Cost, MOQ & Quality Report: {BASE}gaming-desk-sourcing-report.html
- Gaming Chair vs Office Chair — Spec Comparison + Bulk Sourcing Guide: {BASE}gaming-chair-vs-office-chair.html

## Company
- Manufacturing: our own gaming-furniture factory (factory-direct production)
- Export / order-handling entity: Yiwu shanqing E‑commerce Firm (义乌珊情电子商务商行)
- Location: Yiwu, Zhejiang, China
- Email: jojo@ezogear.com
- Tel / WhatsApp: 0086 15088255784
- Trade term: FOB Ningbo
- Services: wholesale, OEM, ODM

## Sitemap
{BASE}sitemap.xml
"""
open("llms.txt", "w", encoding="utf-8").write(llms)
print("wrote llms.txt")

# ---- sitemap.xml ----
urls = [
    ("", "weekly", "1.0"),
    ("tables.html", "weekly", "0.9"),
    ("chairs.html", "weekly", "0.9"),
    ("leisure.html", "weekly", "0.9"),
    ("blog.html", "monthly", "0.7"),
    ("gaming-desk-sourcing-report.html", "monthly", "0.8"),
    ("gaming-chair-vs-office-chair.html", "monthly", "0.8"),
    ("contact.html", "monthly", "0.6"),
]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path, freq, pri in urls:
    loc = BASE if path == "" else BASE + path
    sitemap.append(f"  <url>\n    <loc>{loc}</loc>\n    <changefreq>{freq}</changefreq>\n"
                   f"    <priority>{pri}</priority>\n  </url>")
sitemap.append("</urlset>\n")
open("sitemap.xml", "w", encoding="utf-8").write("\n".join(sitemap))
print("wrote sitemap.xml")

# ---- robots.txt ----
robots = f"""User-agent: *
Allow: /

Sitemap: {BASE}sitemap.xml
# AI crawlers: structured index at {BASE}llms.txt
"""
open("robots.txt", "w", encoding="utf-8").write(robots)
print("wrote robots.txt")
