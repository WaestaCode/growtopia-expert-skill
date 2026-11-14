# Looking up any item, gacha or drop

The skill ships the **entire Growtopia Wiki** (≈8,570 articles + 38 guides, fetched 2026-11-14, templates expanded). Use it for any question the curated references don't cover: a specific item's recipe, rarity, description, splice, what a box drops, where an item comes from, event history, etc.

## Files
| Path | What's in it |
|---|---|
| `wiki/items/A.md` … `Z.md`, `0-9.md` | Every article. Each starts with `## <Title>`, then `Source:` URL, `Categories:`, `Obtain:` (one-line recipe summary) and the full rendered page text (recipe boxes, function, drop lists, trivia). |
| `wiki/guides/*.md` | Every `Guide:` page (Surgery, Startopia, Combining, Splice recipes T1/T6/T11, Cooking, Fishing, Dungeons, Pet Battle Abilities, Treasure Hunting…). |
| `data/item-index.tsv` | One line per article: title, file, item type, obtain summary — fastest way to find anything. |
| `data/drop-sources.md` | Reverse index: **source → every item that drops from it** (from `<Source> Drops` categories and Consume/Break/Provider recipes). |
| `references/10-gachas-boxes-packs.md` | Every gacha, box, chest, crate, cracker, hamper, pack with how to get it and its contents. |

## Recipes for common questions

**"What can come out of X?"** (gacha, box, chest, cracker, pack, provider, block)
```bash
grep -n -A40 "^## X$" references/10-gachas-boxes-packs.md
grep -n -A2 "^## X (" data/drop-sources.md
```
If X isn't there, open its article: `grep -n "^## X$" wiki/items/<first letter>.md` and read the *Function* section.

**"How do I get / make Y?"**
```bash
grep -P "^Y\t" data/item-index.tsv
```
then read the article in `wiki/items/<letter>.md` (recipe boxes say *Splice A + B*, *Combine … in a Chemical Combiner*, *Purchase … in the Growtopia Store*, *Consume …*, *Buy from Locke/Lock-Bot …*, *Star Voyage in …*, etc.).

**"Which items come from source Z?"** (e.g. Growganoth, Star Voyage, Surgery, Winter Gift, UbiCrate)
```bash
grep -n -A2 "^## Z (" data/drop-sources.md
grep -l "Z" wiki/items/*.md   # broader search
```

**Full-text search** (case-insensitive) across everything:
```bash
grep -ril "phrase" wiki/ references/ | head
```

## Reading rules
- Article text is rendered from the live wiki, but **item sprites were removed by the wiki** (Ubisoft request), so currency icons are missing in recipe boxes ("Purchase X for 2,000 in the Growtopia Store"). The `Obtain:` line restores the unit (gems / Growtokens / Grow Vouchers / USD).
- Many infoboxes say *"This info box has been turned off… data hasn't been updated since February 2025"* — the boilerplate is stripped, but treat rarity/chi numbers from infoboxes as possibly stale.
- **Drop chances** are only known where the page states them (e.g. Growlactus table). Otherwise say the chance is unknown — never invent odds.
- Event-limited contents change year to year; check the event year in the page (e.g. `Cinco De Mayo Week/2020`).
- Cite the article's `Source:` URL when the user wants proof.
