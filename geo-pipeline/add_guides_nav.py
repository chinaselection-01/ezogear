#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add Guides hub link to main-site header nav and footer on all 5 core pages. Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['index.html', 'tables.html', 'chairs.html', 'leisure.html', 'contact.html']

for fn in FILES:
    p = os.path.join(ROOT, fn)
    s = open(p, encoding='utf-8').read()
    if 'href="guides/index.html"' in s:
        print('already has Guides:', fn)
        continue
    # header nav: insert Guides right before the Get a Quote button
    target = '<a href="contact.html" class="btn btn-primary btn-sm">Get a Quote</a>'
    assert target in s, 'nav anchor missing in ' + fn
    s = s.replace(target, '<a href="guides/index.html">Guides</a>\n      ' + target, 1)
    # footer: add Buyer's Guides before Request Quote
    ft = '<a href="contact.html">Request Quote</a>'
    if ft in s:
        s = s.replace(ft, '<a href="guides/index.html">Buyer\'s Guides</a>\n        ' + ft, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('nav updated:', fn)
