#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply the one-keyword internal-link cleanup to ezogear.com.

Target keyword (one at a time): "wholesale gaming chairs"
Target landing page: chairs.html

Rules followed:
- Body context links only; do not touch nav or footer.
- One consistent anchor text: "wholesale gaming chairs".
- 1-2 links per page, placed where the topic is naturally relevant.
- Idempotent by anchor check; writes an audit log for GSC review in 2-3 weeks.
"""
import csv
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / 'geo-pipeline' / 'internal-link-log.csv'
DATE = '2027-01-01'
ANCHOR = 'wholesale gaming chairs'

REVIEWS = [
    'secretlab-titan-evo-review.html',
    'autofull-m6-ultra-2-review.html',
    'gtplayer-gaming-chair-review.html',
    'homall-gaming-chair-review.html',
    'n-gen-gaming-chair-review.html',
]

DEV_MARKER = 'carton drop-test strength.</p>'
DEV_ADD = ('carton drop-test strength. Before you lock a specification, compare the full '
           '<a class="inline" href="chairs.html">wholesale gaming chairs</a> catalogue '
           '(20 racing-style and ergonomic models) with the complaint list above.</p>')

changes = []


def patch(fname, old, new, note, anchor=ANCHOR, target='chairs.html'):
    p = ROOT / fname
    s = p.read_text(encoding='utf-8')
    if old not in s:
        if new in s:
            print('  already applied:', fname)
            return
        raise SystemExit('ANCHOR NOT FOUND in ' + fname + ': ' + old[:80])
    p.write_text(s.replace(old, new, 1), encoding='utf-8')
    changes.append((DATE, fname, anchor, target, note))
    print('  patched:', fname, '|', note)


print('1) Brand reviews -> chairs.html (one consistent anchor)')
for f in REVIEWS:
    patch(f, DEV_MARKER, DEV_ADD, 'body context link from Develop section')

print('2) Spec comparison -> chairs.html (unify anchor text)')
patch('gaming-chair-vs-office-chair.html',
      '<a class="inline" href="chairs.html">Gaming Chairs</a>',
      '<a class="inline" href="chairs.html">wholesale gaming chairs</a>',
      'replace generic anchor with target keyword',
      anchor=ANCHOR, target='chairs.html')

print('3) chairs.html -> buying guide + buyer review (2 outbound context links)')
patch('chairs.html',
      '<p class="lead">Racing-style ergonomic gaming chairs with adjustable backrest, armrests and lumbar support. Click a model to view the photo gallery, then request a quote.</p>',
      '<p class="lead">Racing-style ergonomic gaming chairs with adjustable backrest, armrests and lumbar support. Click a model to view the photo gallery, then request a quote.</p>\n'
      '    <p style="font-size:14px;max-width:760px">Not sure which build fits your market? Start with our '
      '<a class="inline" href="gaming-chair-vs-office-chair.html">gaming chair vs office chair spec comparison</a>, '
      'then see which weaknesses real buyers cite in this '
      '<a class="inline" href="homall-gaming-chair-review.html">high-volume Amazon chair review</a> before you write your PO.</p>',
      'product page links to spec guide and buyer review',
      anchor='gaming chair vs office chair spec comparison / high-volume Amazon chair review',
      target='gaming-chair-vs-office-chair.html / homall-gaming-chair-review.html')

with LOG.open('w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['date', 'source_page', 'anchor_text', 'target_page', 'note'])
    w.writerows(changes)
print('\nlog written:', LOG, '| rows:', len(changes))
