# 🌱 Growtopia Expert — Claude Skill

> A veteran-level Growtopia knowledge base packaged as a [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview).
> Surgery, Crime Wave, Startopia, the economy, roles, events and every side system — with exact numbers, exact tool orders and sources.

**🇹🇷 Türkçe açıklama aşağıda.**

---

## What's inside

| Area | Highlights |
|---|---|
| 🩺 **Surgery** | All 13 tools, skill-fail messages, **every diagnosis's fix order**, modifiers, 11 maladies + Vicious Vile Vials, debuffs, hospital levels 1–50 (`P = 30L² − 30L − 40`), Caduceus shop, Angel of Mercy & Dr. title path, Doctor's Duel points |
| 🦸 **Crime Wave** | Rules, element counter cycle, **all 30+ superpower cards**, every villain / mastermind / supervillain / holiday villain with HP, hand and **winning deck** |
| 🚀 **Startopia** | Ship tiers & ratings, support stations, 12 Star Tools, **50+ mission tool orders**, random encounters, Star Fuel costs, Growlactus, sector rewards, Buckazoid shop |
| 💰 **Economy** | WL → DL → BGL ladder, area/special locks, decay rules, Store, Vending/DigiVend limits, trading limits, Grow Pass, IOTM, Growtokens, official rules, scam warnings |
| 🎭 **Roles** | All 6 roles: quests, bonuses, level rewards, cross-role crafting web |
| 🎣 **Activities** | Fishing, cooking, chemsynth, ghosts, Geiger, pet battles, WOLFWORLD, Carnival & Ringmaster rings, Growganoth, 9 Legendary Quests, Crazy Jim, Ancestral artifacts, guilds, Seasonal Clash, g-Virus, Growch |
| 📅 **Events** | Annual + monthly calendar, Daily Challenges |
| 💬 **Commands & slang** | Every chat command, mods, punishments, community abbreviations (EN + TR) |
| 🎁 **Gachas & boxes** | Every gacha, box, chest, crate, cracker, hamper and pack with how to get it and **everything it can drop** |
| 🔎 **Every item** | The **entire Growtopia Wiki** (~8,570 articles + 38 guides, templates expanded): recipe, splice, rarity, obtain method, description, history for any item |
| 🔁 **Reverse drop index** | "What comes out of X?" for 260+ sources — containers, providers, events, Growganoth, Star Voyages, surgery… |

```
growtopia-expert/
├── SKILL.md                    ← entry point (routing table + quick facts)
├── references/                 ← curated, fact-checked guides
│   ├── 01-core-basics.md
│   ├── 02-economy-locks-trading.md
│   ├── 03-surgery.md
│   ├── 04-crimefighting.md
│   ├── 05-startopia.md
│   ├── 06-roles.md
│   ├── 07-activities.md
│   ├── 08-events.md
│   ├── 09-commands-mods-slang.md
│   ├── 10-gachas-boxes-packs.md  ← generated: every container + contents
│   └── 11-item-lookup.md         ← how to search the database
├── data/
│   ├── item-index.tsv          ← one line per item: file, type, how to obtain
│   └── drop-sources.md         ← source → items it drops
├── wiki/
│   ├── items/A.md … Z.md, 0-9.md  ← every wiki article (CC BY-SA)
│   ├── guides/                 ← every Guide: page
│   └── INDEX.md
├── scripts/                    ← fetch → render → build pipeline
└── evals/test-prompts.md       ← sanity-check questions with expected answers
```

## Install

**Claude Code (personal skill):**
```bash
git clone https://github.com/WaestaCode/growtopia-expert-skill ~/.claude/skills/growtopia-expert
```

**Claude Code (project skill):** clone into `.claude/skills/growtopia-expert` inside your repo.

**Claude.ai / Desktop:** zip the folder and upload it under *Settings → Capabilities → Skills*.

Then just ask: *"How do I fix Massive Trauma?"*, *"Which deck beats Dragon Hand?"*, *"Tool order for Cryonite Crisis?"*, *"What can drop from a Golden Party-In-A-Box?"*, *"How do I make a Steel Table?"*, *"Kaç WL bir BGL eder?"*

## Refreshing the data

```bash
python scripts/fetch_wiki.py raw/ --all                                   # bulk wikitext of every page (~2 min)
python scripts/render_wiki.py raw/titles.txt raw/rendered.jsonl           # templates expanded (~30-60 min, resumable)
python scripts/build_database.py raw/raw_ns0.jsonl raw/raw_ns112.jsonl raw/rendered.jsonl .
```

Single pages: `python scripts/fetch_wiki.py raw/ "Guide:Surgery" "Star Fuel"` and `python scripts/clean_wikitext.py raw/ out/`.

## Accuracy policy

- Every number in `references/` was taken from the Growtopia Wiki (growtopia.fandom.com, with growtopiawiki.com as a secondary check) on **2026-11-14**.
- Where the wiki has no data (e.g. per-sector Startopia thresholds), the skill says so instead of guessing.
- Prices, drop pools and event content change with updates — the skill tells Claude to state the snapshot date.

## Fair play

The skill explains mechanics and strategy only. It refuses help with hacks, bots, macros, private servers, duplication, scams, gambling/drop games or real-money trading — all of which break Growtopia's rules.

## License

- Code (`scripts/`): **MIT** — see [LICENSE](LICENSE).
- Text derived from the Growtopia Wiki (`references/`, `wiki/`): **CC BY-SA 3.0**, © Growtopia Wiki contributors — see [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- Growtopia is a trademark of Ubisoft. This is an unofficial fan project, not affiliated with or endorsed by Ubisoft.

---

## 🇹🇷 Türkçe

**Growtopia Expert**, Claude'a 20 yıllık bir Growtopia oyuncusu gibi cevap verdiren bir skill'dir.

- **Surgery:** 13 aletin hepsi, skill fail mesajları, her teşhisin (Massive Trauma, Brain Tumor, Broken Heart, Lupus…) adım adım çözümü, malady'ler, Vile Vial'lar, hastane seviyeleri, Angel of Mercy ve Dr. ünvanı yolu.
- **Crime Wave:** Kart kuralları, element döngüsü (Ice ▶ Fire ▶ Muscle ▶ Lightning ▶ Ice), tüm kartlar ve her kötü karakter için kazanan deste.
- **Startopia:** Gemi seviyeleri, 12 Star Tool, 50+ görevin alet sırası, Star Fuel maliyetleri, Growlactus ve ödüller.
- **Ekonomi:** WL / DL / BGL, kilitler, vending, trade limitleri, kurallar ve dolandırıcılık uyarıları.
- **Tüm eşyalar:** Wiki'nin tamamı (~8.570 sayfa) içinde — herhangi bir eşyanın tarifi, splice'ı, nasıl alındığı; her gacha / kutu / sandık / pack'ten neler çıkabildiği.
- **Diğer:** Roller, balıkçılık, yemek, chemsynth, hayaletler, Geiger, pet battle, WOLFWORLD, Carnival, Growganoth, Legendary Quest'ler, etkinlik takvimi, komutlar.

**Kurulum (Claude Code):**
```bash
git clone https://github.com/WaestaCode/growtopia-expert-skill ~/.claude/skills/growtopia-expert
```

Skill, Türkçe sorulara Türkçe cevap verir ama oyun içi eşya ve alet isimlerini İngilizce (oyunda göründüğü gibi) tutar.
