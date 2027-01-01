#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Push all URLs in indexnow_urllist.json to IndexNow (Bing/Yandex/Seznam/Naver).

Requires the public key file at site root (named <key>.txt, content = key).
Run after deploying new pages. No account login needed.
"""
import glob
import json
import os
import re
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = 'ezogear.com'


def find_key():
    for p in glob.glob(os.path.join(ROOT, '*.txt')):
        name = os.path.basename(p)
        if re.fullmatch(r'[0-9a-f]{32}\.txt', name):
            key = name[:-4]
            if open(p, encoding='utf-8').read().strip() == key:
                return key
    raise SystemExit('No valid IndexNow key file found at site root')


def main():
    key = find_key()
    urls = json.load(open(os.path.join(ROOT, 'indexnow_urllist.json'), encoding='utf-8'))
    payload = {
        'host': HOST,
        'key': key,
        'keyLocation': f'https://{HOST}/{key}.txt',
        'urlList': urls,
    }
    data = json.dumps(payload).encode('utf-8')
    ok = False
    for endpoint in ['https://api.indexnow.org/indexnow', 'https://www.bing.com/indexnow']:
        try:
            req = urllib.request.Request(
                endpoint, data=data,
                headers={'Content-Type': 'application/json; charset=utf-8'},
                method='POST',
            )
            with urllib.request.urlopen(req, timeout=25) as r:
                print(f'{endpoint} -> HTTP {r.status}')
                ok = True
        except urllib.error.HTTPError as e:
            print(f'{endpoint} -> HTTP {e.code}: {e.read().decode(errors="ignore")[:200]}')
        except Exception as e:
            print(f'{endpoint} -> ERROR {type(e).__name__}: {e}')
    print(f'pushed {len(urls)} URLs | success={ok}')
    if not ok:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
