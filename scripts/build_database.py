#!/usr/bin/env python3
"""Build the skill's item database from a full wiki dump.

Inputs (produced by the bulk download + render_wiki.py):
    RAW_NS0.jsonl      {"title","ts","cats","text"} raw wikitext of every article
    RAW_NS112.jsonl    same for the Guide: namespace
    RENDERED.jsonl     {"title","text"} rendered plain text (templates expanded)

Usage:
    python scripts/build_database.py RAW_NS0.jsonl RAW_NS112.jsonl RENDERED.jsonl SKILL_DIR

Writes into SKILL_DIR:
    wiki/items/<A-Z|0-9>.md            every article: title, source URL, categories, obtain summary, full text
    wiki/guides/<Guide>.md             every Guide: page
    data/item-index.tsv                title <TAB> shard <TAB> type <TAB> obtain summary
    data/drop-sources.md               container/source -> items it can give (reverse index)
    references/10-gachas-boxes-packs.md  every gacha / box / chest / pack / cracker with its contents
"""
import collections
import json
import os
import re
import sys
import urllib.parse

WIKI = "https://growtopia.fandom.com/wiki/"
BOILER = [
    r"This info box has been turned off\..*?double-check them in the game\.",
    r"For more information, check out our Discord server at discord\.gg/gtwiki\.",
]
CUR = {"G": "gems", "T": "Growtokens", "V": "Grow Vouchers", "USD": "USD"}
SECTORS = {"1": "Alpha", "2": "Beta", "3": "Delta", "4": "Epsilon", "5": "Galactic Nexus", "6": "Growlactus",
           "7": "Heart of the Galaxy", "8": "Desolated Waste"}
NPC = {"N": "Nutcracker", "PT": "Pet Trainer", "L": "Locke The Salesman", "S": "Snack Fu", "B": "The Bartender",
       "SS": "Shady Salesman"}
SALES = {"ZB": "Zombie Brain", "WT": "Wolf Ticket", "CA": "Caduceus", "MC": "Mac n' Cheese Star", "BZ": "Buckazoid",
         "DL": "Diamond Lock"}
HARVEST = {"Beat-root": "any tree of rarity 1-20", "Fallen": "any tree of rarity 16-35", "Carrot": "any tree of rarity 21-40",
           "Bloccoli": "any tree of rarity 41-60", "Strawberry": "any tree of rarity 61-80",
           "Saffron": "any tree of rarity 81-100", "Any": "any tree"}
CONTAINER_WORDS = re.compile(r"(Gatcha|Box|Chest|Crate|Pack|Cracker|Surprise|Hamper|Bundle|Gift|Egg Carton|Hoard|Pod|"
                             r"Bonanza|Cookie|Wish|Offering|Fortune|Pinata|Piñata|Mystery|Bag|Basket|Present|Capsule|Stocking|Envelope)", re.I)


def url(t):
    return WIKI + urllib.parse.quote(t.replace(" ", "_"))


def shard(t):
    c = t[:1].upper()
    return c if "A" <= c <= "Z" else "0-9"


def args_of(s):
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)  # [[a|b]] -> b, [[a]] -> a
    s = s.replace("'''", "").replace("''", "")
    return [a.strip() for a in s.split("|")]


def summarize_recipes(text):
    """Turn Recipe* templates in raw wikitext into short human-readable lines."""
    out = []
    for m in re.finditer(r"\{\{\s*(Recipe\w+)\s*\|?([^{}]*)\}\}", text):
        name, a = m.group(1), args_of(m.group(2)) if m.group(2) else []
        a = [x for x in a if "=" not in x or x.startswith("http")]  # drop named params
        g = lambda i, d="": a[i] if len(a) > i and a[i] else d
        if name == "RecipeSplice":
            s = f"Splice {g(0)} Seed + {g(1)} Seed"
        elif name == "RecipeCombine":
            parts = [f"{g(i+1,'1')} {g(i)}" for i in range(0, min(len(a) - 1, 6), 2) if g(i)]
            s = "Combine " + " + ".join(parts) + " in a Chemical Combiner"
        elif name == "RecipeStore":
            s = f"Store: {g(0)} for {g(1)} {CUR.get(g(2), g(2))}" + (f" (x{g(4)})" if g(4) not in ("", "1") else "")
        elif name == "RecipeConsume":
            s = f"Consume {g(0)}" + (f" (x{g(1)})" if g(1) else "") + (" — random drop" if g(3) == "R" else "")
        elif name == "RecipeBreak":
            s = f"Break {g(0)}" + (f" (yields {g(1)})" if g(1) else "")
        elif name == "RecipeProvider":
            s = f"Harvest provider {g(0)}" + (f" (yields {g(1)})" if g(1) else "")
        elif name == "RecipeNPC":
            s = f"Buy {g(3, '1')} from {NPC.get(g(0), 'Locke The Salesman or Lock-Bot')} for {g(2)} {g(1)}"
        elif name == "RecipeSalesMan":
            s = f"Sales-Man (53785): {g(1)} {SALES.get(g(0).upper(), g(0))}"
        elif name == "RecipeHarvest":
            s = f"Bonus drop when harvesting {HARVEST.get(g(0), g(0) or 'trees')} (Farmer role)"
        elif name == "RecipeVoyage":
            sec = [SECTORS.get(x, x) for x in a if x]
            s = "Star Voyage reward" + (" (" + ", ".join(sec) + ")" if sec and sec != ["default"] else "")
        elif name == "RecipeSurgery":
            s = "Surgery reward"
        elif name == "RecipeVillain":
            s = "Crimefighting (villain) reward"
        elif name == "RecipeFish":
            s = "Fishing" + (f" with {g(0)}" if g(0) else "")
        elif name == "RecipeGrowganoth":
            s = "Growganoth sacrifice" + (f": {g(0)}" if g(0) else "")
        elif name == "RecipeNone":
            s = "Not obtainable by normal means"
        elif name == "RecipePass":
            s = "Grow Pass reward"
        elif name == "RecipeSew":
            s = "Sewing"
        elif name == "RecipeCook":
            s = "Cooking"
        else:
            s = name.replace("Recipe", "") + (": " + ", ".join(x for x in a if x)[:120] if a else "")
        out.append(s)
    seen, res = set(), []
    for s in out:
        if s not in seen:
            seen.add(s)
            res.append(s)
    return res


def item_type(text):
    m = re.search(r"is an? ([^.]{3,80}?) which (?:was|has been|is)", text)
    return m.group(1).strip() if m else ""


def clean_rendered(t):
    for b in BOILER:
        t = re.sub(b, "", t, flags=re.S)
    t = re.sub(r"^\|\s*$\n?", "", t, flags=re.M)
    t = re.sub(r"\n\s*\n(- )", r"\n\1", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def contents_lists(t):
    """Bullet lists that follow a 'following ...' / 'contains' sentence."""
    lines, res, i = t.split("\n"), [], 0
    while i < len(lines):
        if re.search(r"(following|contains?|includes?|will (?:earn|receive|get|give)|may (?:drop|give|contain))", lines[i], re.I):
            j, items = i + 1, []
            while j < len(lines) and (lines[j].startswith("- ") or not lines[j].strip()):
                if lines[j].startswith("- "):
                    items.append(lines[j][2:].strip())
                j += 1
            if items:
                res.append((lines[i].strip(), items))
                i = j
                continue
        i += 1
    return res


def main():
    ns0, ns112, rend, skill = sys.argv[1:5]
    raw = {}
    for f in (ns0, ns112):
        for line in open(f, encoding="utf-8"):
            d = json.loads(line)
            raw[d["title"]] = d
    rendered = {}
    for line in open(rend, encoding="utf-8"):
        d = json.loads(line)
        rendered[d["title"]] = clean_rendered(d["text"])

    items_dir = os.path.join(skill, "wiki", "items")
    guides_dir = os.path.join(skill, "wiki", "guides")
    data_dir = os.path.join(skill, "data")
    for d in (items_dir, guides_dir, data_dir):
        os.makedirs(d, exist_ok=True)

    shards = collections.defaultdict(list)
    index_rows, obtain = [], {}
    drops = collections.defaultdict(set)  # source -> items
    for title in sorted(raw, key=str.lower):
        d = raw[title]
        text = rendered.get(title)
        if text is None:  # fall back to raw wikitext if render failed
            text = d["text"]
        rec = summarize_recipes(d["text"])
        obtain[title] = rec
        cats = [c for c in d["cats"] if not c.startswith(("Pages ", "Chi - "))]
        for c in d["cats"]:
            if c.endswith(" Drops"):
                drops[c[:-6]].add(title)
        for m in re.finditer(r"\{\{\s*Recipe(?:Consume|Break|Provider)\s*\|\s*([^|{}]+)", d["text"]):
            drops[m.group(1).strip()].add(title)
        if title.startswith("Guide:"):
            fn = re.sub(r"[^A-Za-z0-9]+", "_", title[6:]) + ".md"
            with open(os.path.join(guides_dir, fn), "w", encoding="utf-8") as fh:
                fh.write(f"# {title}\n\nSource: {url(title)} (fetched 2026-11-14, CC BY-SA 3.0)\n\n{text}\n")
            continue
        block = [f"## {title}", f"Source: {url(title)}"]
        if cats:
            block.append("Categories: " + ", ".join(cats))
        if rec:
            block.append("Obtain: " + " · ".join(rec))
        block.append("")
        block.append(text)
        shards[shard(title)].append("\n".join(block))
        index_rows.append((title, f"wiki/items/{shard(title)}.md", item_type(d["text"]), " · ".join(rec)[:300]))

    for s, blocks in shards.items():
        with open(os.path.join(items_dir, f"{s}.md"), "w", encoding="utf-8") as fh:
            fh.write(f"# Growtopia Wiki articles — {s}\n\nAll articles starting with '{s}', fetched 2026-11-14 from growtopia.fandom.com "
                     f"(CC BY-SA 3.0). Search with: grep -n '^## Item Name' wiki/items/{s}.md\n\n")
            fh.write("\n\n---\n\n".join(blocks) + "\n")

    with open(os.path.join(data_dir, "item-index.tsv"), "w", encoding="utf-8") as fh:
        fh.write("title\tfile\ttype\tobtain\n")
        for r in index_rows:
            fh.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")

    with open(os.path.join(data_dir, "drop-sources.md"), "w", encoding="utf-8") as fh:
        fh.write("# Drop sources (reverse index)\n\nFor each container / source: every item whose wiki page says it comes from it "
                 "(via a '<Source> Drops' category or a Consume/Break/Provider recipe). Snapshot 2026-11-14.\n\n")
        for src in sorted(drops, key=str.lower):
            its = sorted(drops[src], key=str.lower)
            fh.write(f"## {src} ({len(its)})\n" + ", ".join(its) + "\n\n")

    # Gachas / boxes / packs reference
    containers = set()
    for title, d in raw.items():
        if title.startswith("Guide:") or "(update)" in title or "/" in title or "Week" in title:
            continue
        cats = d["cats"]
        has_list = bool(contents_lists(rendered.get(title, "")))
        if (title in drops and len(drops[title]) >= 2) or (("Gatchas" in cats or "Item Packs" in cats or
                                                             CONTAINER_WORDS.search(title)) and has_list):
            containers.add(title)
    with open(os.path.join(skill, "references", "10-gachas-boxes-packs.md"), "w", encoding="utf-8") as fh:
        fh.write("# Gachas, Boxes, Chests, Crackers & Packs — what can drop\n\n"
                 "Auto-generated from the Growtopia Wiki on 2026-11-14 by `scripts/build_database.py`. For each container: how to get it, "
                 "the contents list from its own page, and (if different) items whose pages say they drop from it. Drop *rates* are "
                 "only listed where the wiki gives them — otherwise they are unknown. Full page text: `wiki/items/<letter>.md`.\n\n")
        fh.write("## Index\n" + " · ".join(sorted(containers, key=str.lower)) + "\n\n")
        for title in sorted(containers, key=str.lower):
            fh.write(f"## {title}\nSource: {url(title)}\n")
            if obtain.get(title):
                fh.write("Obtain: " + " · ".join(obtain[title]) + "\n")
            listed = set()
            for head, its in contents_lists(rendered.get(title, "")):
                fh.write(f"\n*{head}*\n")
                for it in its:
                    fh.write(f"- {it}\n")
                    listed.add(re.sub(r"\s*[×x]\s*\d.*$", "", it).strip().lower())
            extra = sorted(i for i in drops.get(title, ()) if i.lower() not in listed)
            if extra:
                fh.write("\n*Items whose wiki page lists this as a source:* " + ", ".join(extra) + "\n")
            fh.write("\n")
    print(f"{len(index_rows)} items, {len(shards)} shards, {len(drops)} drop sources, {len(containers)} containers")


if __name__ == "__main__":
    main()
