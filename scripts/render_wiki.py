#!/usr/bin/env python3
"""Render Growtopia Wiki pages (templates expanded) and convert the HTML to plain text.

Usage:
    python scripts/render_wiki.py TITLES.txt OUT.jsonl [--workers 6]

TITLES.txt: one page title per line. Already-rendered titles in OUT.jsonl are skipped,
so the script can be resumed. Output lines: {"title", "text"}.
"""
import argparse
import json
import os
import re
import sys
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

API = "https://growtopia.fandom.com/api.php"
UA = "growtopia-expert-skill/1.1 (wiki mirror)"

SKIP = {"script", "style", "noscript"}
BLOCK = {"p", "div", "ul", "ol", "table", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "dl", "dd", "dt", "br", "li", "figure", "center"}


class H2T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.cell = [], 0, False
        self.hidden = []  # stack of booleans for display:none / gallery

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls, style = a.get("class", "") or "", a.get("style", "") or ""
        hide = tag in SKIP or "display:none" in style.replace(" ", "") or any(
            c in cls.split() for c in ("gallery", "mw-editsection", "reference", "toc", "navbox", "printfooter", "mw-empty-elt"))
        self.hidden.append(hide)
        if hide:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.out.append("\n\n" + "#" * min(int(tag[1]) + 1, 6) + " ")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "tr":
            self.out.append("\n|")
        elif tag in ("td", "th"):
            self.out.append(" ")
        elif tag == "img":
            alt = a.get("alt") or ""
            if alt and not alt.lower().endswith((".png", ".gif", ".jpg")) and len(alt) < 60:
                pass  # sprites duplicate the item name next to them; skip
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        hide = self.hidden.pop() if self.hidden else False
        if hide:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag in ("td", "th"):
            self.out.append(" |")
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_startendtag(self, tag, attrs):
        if tag == "br" and not self.skip:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)

    def text(self):
        t = "".join(self.out)
        t = re.sub(r"[ \t ]+", " ", t)
        t = re.sub(r" *\n *", "\n", t)
        t = re.sub(r"\|\s*\n\s*\|", "|\n|", t)
        t = re.sub(r"\n{3,}", "\n\n", t)
        return t.strip()


def render(title):
    q = urllib.parse.urlencode({"action": "parse", "page": title, "prop": "text", "disableeditsection": 1,
                                "disablelimitreport": 1, "format": "json"})
    for attempt in range(6):
        try:
            req = urllib.request.Request(API + "?" + q, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                html = json.load(r)["parse"]["text"]["*"]
            p = H2T()
            p.feed(html)
            return p.text()
        except Exception as e:
            time.sleep(2 * (attempt + 1))
            err = e
    raise err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("titles")
    ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    titles = [t.strip() for t in open(a.titles, encoding="utf-8") if t.strip()]
    done = set()
    if os.path.exists(a.out):
        for line in open(a.out, encoding="utf-8"):
            try:
                done.add(json.loads(line)["title"])
            except Exception:
                pass
    todo = [t for t in titles if t not in done]
    print(f"{len(done)} done, {len(todo)} to render", flush=True)
    lock, n = threading.Lock(), [0]
    out = open(a.out, "a", encoding="utf-8")

    def job(t):
        try:
            txt = render(t)
        except Exception as e:
            print("FAIL", t, e, file=sys.stderr, flush=True)
            return
        with lock:
            out.write(json.dumps({"title": t, "text": txt}, ensure_ascii=False) + "\n")
            n[0] += 1
            if n[0] % 250 == 0:
                out.flush()
                print(n[0], "rendered", flush=True)

    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(job, todo))
    out.close()
    print("finished", n[0], flush=True)


if __name__ == "__main__":
    main()
