#!/usr/bin/env python3
"""Convert raw MediaWiki wikitext files (from fetch_wiki.py) into readable markdown.

Usage:
    python scripts/clean_wikitext.py RAW_DIR OUT_DIR

Strips link/sprite/file markup, flattens tables into `# header` / `|cell` lines
separated by `---`, and leaves unexpandable templates ({{...}}) in place.
"""
import os
import re
import sys


def clean(t: str) -> str:
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"\{\{\s*(?:ItemLink|ItemLink2|IL)\s*\|\s*([^|}]+)[^}]*\}\}", r"\1", t)
    t = re.sub(r"\{\{\s*x\s*\}\}", "×", t, flags=re.I)
    t = re.sub(r"\{\{\s*(?:Sprite|AchievementSprite|dot)\b[^}]*\}\}", "", t, flags=re.I)
    t = re.sub(r"\[\[(?:File|Image):[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[Category:[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[[a-z]{2}:[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"'''?", "", t)
    t = re.sub(r"<br\s*/?>", " / ", t)
    t = re.sub(r"</?(span|div|small|center|nowiki|references|big|sup|sub)[^>]*>", "", t)
    t = re.sub(r"^\{\|.*$", "", t, flags=re.M)
    t = re.sub(r"^\|\}.*$", "", t, flags=re.M)
    t = re.sub(r"^\|\+.*$", "", t, flags=re.M)
    t = re.sub(r"^\|-.*$", "---", t, flags=re.M)
    t = re.sub(r"^!\s*(?:[^|\n]*\|)?", "# ", t, flags=re.M)
    t = re.sub(r'(style|class|scope|width|rowspan|colspan|cellpadding|cellspacing|border)="[^"]*"\s*\|?', "", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    t = re.sub(r"(---\n)+", "---\n", t)
    return t.strip() + "\n"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(src)):
        if not f.endswith(".txt"):
            continue
        with open(os.path.join(src, f), encoding="utf-8") as fh:
            text = clean(fh.read())
        with open(os.path.join(dst, f[:-4] + ".md"), "w", encoding="utf-8") as fh:
            fh.write(text)
        n += 1
    print(f"{n} pages written to {dst}")


if __name__ == "__main__":
    main()
