"""Tell Bing, Yahoo, DuckDuckGo and Yandex about pages via IndexNow.

Run this after a push has gone live:

    python3 -I scripts/indexnow.py                 # every URL in sitemap.xml
    python3 -I scripts/indexnow.py blog/new.html   # only the given paths

The key file (<KEY>.txt in the site root) must stay published.
"""
import json, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.heartfonts.app"
KEY = "9f8b38eaf3c7187f663bdfff41f0d06a"

assert (ROOT / f"{KEY}.txt").read_text().strip() == KEY, "IndexNow key file is missing"

if len(sys.argv) > 1:
    urls = [SITE + "/" + p.lstrip("/") for p in sys.argv[1:]]
else:
    urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))

body = json.dumps({"host": "www.heartfonts.app", "key": KEY,
                   "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"IndexNow: HTTP {r.status} for {len(urls)} URL(s)")
for u in urls:
    print(" ", u)
