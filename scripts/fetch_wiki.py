#!/usr/bin/env python3
"""Download Growtopia Wiki pages as raw wikitext via the MediaWiki API.

Usage:
    python scripts/fetch_wiki.py OUT_DIR "Guide:Surgery" "Guide:Startopia" ...
    python scripts/fetch_wiki.py OUT_DIR --from-file pages.txt
    python scripts/fetch_wiki.py OUT_DIR --guides        # every page in the Guide: namespace

Redirects are followed. Each page is saved as OUT_DIR/<Title_With_Underscores>.txt.
Then run scripts/clean_wikitext.py OUT_DIR wiki/ to refresh the markdown mirror.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

API = "https://growtopia.fandom.com/api.php"
UA = "growtopia-expert-skill/1.0 (wiki mirror refresher)"


def api(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def guide_titles():
    titles, cont = [], {}
    while True:
        d = api({"action": "query", "list": "allpages", "apnamespace": 112, "aplimit": 500, **cont})
        titles += [p["title"] for p in d["query"]["allpages"]]
        if "continue" not in d:
            return titles
        cont = d["continue"]


def safe_name(title):
    return re.sub(r"[^A-Za-z0-9]+", "_", title)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out_dir")
    ap.add_argument("titles", nargs="*")
    ap.add_argument("--from-file")
    ap.add_argument("--guides", action="store_true")
    a = ap.parse_args()

    titles = list(a.titles)
    if a.from_file:
        titles += [t.strip() for t in open(a.from_file, encoding="utf-8") if t.strip()]
    if a.guides:
        titles += guide_titles()
    if not titles:
        ap.error("give page titles, --from-file or --guides")

    os.makedirs(a.out_dir, exist_ok=True)
    ok = 0
    for t in titles:
        try:
            d = api({"action": "parse", "page": t, "prop": "wikitext", "redirects": 1})
            text = d["parse"]["wikitext"]["*"]
        except Exception as e:  # missing page, network error
            print(f"FAIL {t}: {e}", file=sys.stderr)
            continue
        with open(os.path.join(a.out_dir, safe_name(t) + ".txt"), "w", encoding="utf-8") as f:
            f.write(text)
        ok += 1
        print(f"{len(text):>7}  {t}")
        time.sleep(0.2)  # be polite to Fandom
    print(f"{ok}/{len(titles)} pages saved to {a.out_dir}")


if __name__ == "__main__":
    main()
