# Core Basics

Source: Growtopia Wiki — Growtopia, World, Block, Seed, Splicing, Rarity, Farmable, Leveling, Gems, Provider, Fist, Wrench, Bedrock, Lava, Door, Checkpoint. Snapshot 2026-11-14. Raw pages in `wiki/`.

## The game
- 2D creative sandbox MMO. Created by **Seth Robinson** (Robinson Technologies) with **Mike Hommel** (Hamumu); conceived 2012-09-08; Android 2012-11-30, iOS & official release 2013-01-09, Windows 2013-07-09, macOS 2013-07-27, consoles 2019-07-18 (later discontinued), Steam 2024-03-07.
- Acquired by **Ubisoft** 2017-02-28 (Ubisoft Abu Dhabi, later Ubisoft Pune). Originally named "Buildo". ESRB E10+.
- Core loop: break blocks → get seeds/gems → plant & splice → harvest → build/sell → lock worlds.

## Worlds
- Unlimited named worlds, procedurally generated on first entry: **100 × 60** tiles (54 usable rows above **Bedrock**), dirt, rocks, **Lava**, caves, a **Main Door** (white door) spawn.
- Lock a world with a **World Lock** to own it (see economy file). Owner = dark-green name, access holders = light-green.
- Owner tools: `/kick`, `/pull`, `/ban` (1 h world ban), `/kickall` (10 min cooldown), world timer, minimum entry level, category, public build, music settings, World Key (trade the whole world).
- Special/NPC worlds: START, CARNIVAL1–50, GROWGANOTH (Halloween), GROWCH (WinterFest), WOLFWORLD (via Wolf Whistle), BLARNEY1–9, GEIGERHILLS, TOMBOFGROWGANOTH.

## Actions
- **Fist / punch** breaks blocks; harder blocks need more hits. Punch players to knock them back.
- **Wrench** opens block/player menus: doors, signs, vending, trade, surgery, pet battles, info.
- **Backpack** stacks up to **200** of an item per slot; expandable with gems.
- **Doors** link inside/between worlds (`world:door_id`); **Checkpoints** set respawn; **Entrance** blocks restrict access.

## Seeds, trees & splicing
- Every block/clothing has a seed. Breaking a block may drop its seed (spliceable blocks ≈ **1 in 5**) and gems.
- Plant seeds on an empty tile above a solid block. Tree grows over time (longer for higher rarity), then **harvest** for ≥1 of the item (up to its max fruit).
- **Splicing:** plant seed A, then plant seed B on the tree ⇒ new tree if the recipe exists ("…have been spliced to make a … Tree!"), else "…can't be spliced." A third seed: "It would be too dangerous to try to mix three seeds." Recipes are tiered T1–T17 (full lists: `wiki/guides/Splicing_Recipe_T1.md`, `_T6.md`, `_T11.md`).
- **Magic Egg** acts as a seed and must be planted **second** or it becomes a Bunny Egg.
- Speed growth: Fertilizer, Deluxe Grow Spray, Ultra Grow Spray.

## Rarity
- Rarity = sum of the recipe's component rarities (Dirt 1 + Cave Background 1 → Door 2). Chemical Combiner recipes sum ingredients without stacking; Transmog recipes keep the base item's rarity. No-rarity items count as 999.
- Rarity controls **gem drops** (≈ +1 gem per 4 rarity) and **grow time**; it does **not** affect seed/fruit drop rates.

## Farming (gem making)
- "Farmables" are trees that can drop 8+ blocks. Classic list (rarity): Rice 23, Sugar Cane 24, Ladder 26, Sheet Music: Sharp Bass 32, Steel Block 35, Steam Tubes 36, Golden Block 41, Venus Guytrap 41, Hanging Guytrap 41, Blackrock Wall 42, Fish Tank 42, Lovewillow's Lace 42, Space Connector 43, Starship Light Wall 45, Pepper Tree 47, Starship Floor Grill 51, Pinball Bumper 53, Treasure Chest 55, Director's Chair 64, Laser Grid 68, High Tech Block 69, Roshambo Block 71, Chandelier 87, Sorcerer Stone 87, Magic Bell 95, Clouds Background 119.
- Jan 2014 nerf cut gems from rarity 5–30 blocks.
- **MAGPLANT 5000** (Feb 2018 IOTM): stores 5,000 of one item; auto-collects identical drops from breaking/harvesting; its **Remote** places from storage. Basis of **BFG** ("break for gems") worlds.
- Gem boosters: Emerald Lock (+10% chance of extra gem), Ancestral Lens of Riches, gem-mod clothes. Gem Cuts malady halves gems.

## Gems (official currency)
- Gem colors: Yellow 1 · Blue 5 · Red 10 · Green 50 · Purple 100.
- Sources: breaking blocks, harvesting trees, providers (ATM Machine 1–100 / ~22 h), quests, achievements, IAP, offers. **Untradeable.**
- Piggy Bank: accumulates up to 1,500,000 gems from Life Goals / Daily Bonuses / Crazy Jim quests; buy for $2.99.
- IAP examples (PayPal): Gem Fountain $4.99 (205,000 gems + 20 WL + Growtoken) · It's Rainin' Gems $9.99 (455,000 + 45 WL) · Gem Bounty $29.99 (1,440,000 + 140 WL) · Gem Abundance $49.99 (2,460,000 + 230 WL). Prices change; quote as a snapshot.

## XP & levels
`E = 1 + floor(Rarity / 5)` per block broken or tree harvested (since the 2016-03-01 Big XP Patch; gems no longer give XP).

| Activity | XP |
|---|---|
| Successful surgery | 150 |
| Star Voyage | 50 |
| WOLFWORLD | 50 |
| Challenge of Fenrir | 1,000 |
| Villain / Mastermind / Supervillain | 100 / 200 / 500 |
| Chemsynth | 100 |
| Forging | 100 |
| Ringmaster quest step | 100 |
| Sewing | 20 |
| Harmonic Crystal shatter | 20 |
| Silkworm feed/water | 10 |
| Geiger find | 10 |
| Carnival game win | 5 |
| Fishing | 1 per 10 lb |
| Cooking | 1 per 1% quality |
| Ghost catch, provider, consumable, fire, compactor | 1 |
| Experience Potion | 10,000 |

Milestones: Lv50 Mini Growtopian; Lv50 + account age/playtime rewards (Mini-You 2 y; Party Fowl 3 y/300 h; Floating Speakers 5 y/500 h; Superstar Shades 6 y/600 h; Beat Box Mask 7 y/700 h; Lightning Guitar 8 y/800 h; Old Timer Title 10 y/1,000 h; Self Balancing Scooter 11 y/1,100 h; Beatmaster Aura 12 y/1,200 h). Lv100 completes an Epic Quest; **Lv125 = blue name**.

## Providers (harvest periodically)
ATM Machine (1–100 gems, ~22 h) · Science Station (Chemicals, ~12 h) · Cow/Buffalo (Milk, 24 h) · Chicken (Eggs, 24 h) · Sheep (1–3 Wool, ~3 d) · Coffee Maker / Tea Set / Well (24 h) · Tackle Box (baits, ~2 d) · Star Tool Droid & Surgical Tool Bag (random tool, ~5 d) · Awkward Friendly Unicorn (~7 d) · Building Blocks Machine / Diamond Builders Bonanza (24 h, 10 days) · Winterfest Calendars (daily gifts for 25 days, accumulate) · Silkworm (care-based).

## Dangers
Lava and spikes damage; death respawns you at the last Checkpoint or the Main Door. Fireproof/Ring of Water reduce lava damage.
