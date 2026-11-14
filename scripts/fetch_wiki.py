#!/usr/bin/env python3
"""Download Growtopia Wiki pages as raw wikitext via the MediaWiki API.

Usage:
    python scripts/fetch_wiki.py OUT_DIR "Guide:Surgery" "Guide:Startopia" ...
    python scripts/fetch_wiki.py OUT_DIR --from-file pages.txt
    python scripts/fetch_wiki.py OUT_DIR --guides        # every page in the Guide: namespace
    python scripts/fetch_wiki.py OUT_DIR --all           # full dump -> raw_ns0.jsonl, raw_ns112.jsonl, titles.txt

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


def dump_namespace(ns, path):
    """Bulk-download every non-redirect page of a namespace (50 per request) to JSONL."""
    cont, n = {}, 0
    with open(path, "w", encoding="utf-8") as out:
        while True:
            d = api({"action": "query", "generator": "allpages", "gapnamespace": ns, "gaplimit": 50,
                     "gapfilterredir": "nonredirects", "prop": "revisions|categories", "rvprop": "content|timestamp",
                     "rvslots": "main", "cllimit": "max", **cont})
            for p in d.get("query", {}).get("pages", {}).values():
                if "revisions" in p:
                    r = p["revisions"][0]
                    out.write(json.dumps({"title": p["title"], "ts": r.get("timestamp"),
                                          "cats": [c["title"][9:] for c in p.get("categories", [])],
                                          "text": r["slots"]["main"]["*"]}, ensure_ascii=False) + "\n")
                    n += 1
            if "continue" not in d:
                break
            cont = d["continue"]
            time.sleep(0.2)
    print(f"namespace {ns}: {n} pages -> {path}")


def safe_name(title):
    return re.sub(r"[^A-Za-z0-9]+", "_", title)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out_dir")
    ap.add_argument("titles", nargs="*")
    ap.add_argument("--from-file")
    ap.add_argument("--guides", action="store_true")
    ap.add_argument("--all", action="store_true",
                    help="dump every article and guide to OUT_DIR/raw_ns0.jsonl + raw_ns112.jsonl and write OUT_DIR/titles.txt")
    a = ap.parse_args()

    if a.all:
        os.makedirs(a.out_dir, exist_ok=True)
        files = []
        for ns in (0, 112):
            path = os.path.join(a.out_dir, f"raw_ns{ns}.jsonl")
            dump_namespace(ns, path)
            files.append(path)
        with open(os.path.join(a.out_dir, "titles.txt"), "w", encoding="utf-8") as fh:
            for path in files:
                for line in open(path, encoding="utf-8"):
                    fh.write(json.loads(line)["title"] + "\n")
        return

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
