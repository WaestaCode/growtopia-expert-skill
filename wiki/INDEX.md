# Wiki mirror

Full copy of the Growtopia Wiki (https://growtopia.fandom.com), fetched **2026-11-14** via the MediaWiki API and rendered with templates expanded. Content © Growtopia Wiki contributors, **CC BY-SA 3.0** (see ../LICENSE-CONTENT.md).

| Path | Contents |
|---|---|
| `items/A.md` … `items/Z.md`, `items/0-9.md` | Every article (~8,570). Each entry starts with `## <Title>`, then `Source:` (link to the live page), `Categories:`, `Obtain:` and the full page text. |
| `guides/*.md` | Every `Guide:` page (38). |

Find an article: `grep -n "^## Title$" wiki/items/T.md` · list everything: `grep -h "^## " wiki/items/*.md` · or use `../data/item-index.tsv`.
