# Crime Wave & Crimefighting

Source: Growtopia Wiki — Guide:Villains, Crimefighting Rules, Superpower Card, Crime Wave, Superhero Uniform, H.R. Geiger, Leveling. Snapshot 2026-11-14. Raw: `wiki/Guide_Villains.md`, `wiki/Superpower_Card.md`.

## Getting a fight

- **Crime Wave** (Store pack, 5,000 gems): 1 Crime Wave + 5 each of 5 random Superpower Cards. Crime Wave also drops from the 2017 Desert Blast provider and from breaking Superhero trees.
- Consume a Crime Wave on a tile you have access to ⇒ **4 random villains** spawn and stay **24 hours** ("Crime In Progress"). Wrench one to fight.
- Other sources: **Henchman** (prize item that summons a villain), Geiger Counter during **Geiger Day** (H.R. Geiger), event worlds (BLARNEY1–9 on St. Patrick's), holiday summon items (Cursed Jet Engine, Luchador Announcer, Pineapple Air Freshener, Harvest Horn).
- Released: Superhero/Crime Wave packs 2014-12-12; villains 2015-02-20.

## Rules (verbatim gist of the in-game rules)

1. Pick **5 Superpower Cards** before the fight. The villain also has a 5-card hand (may contain duplicates).
2. Each turn both sides play one card **simultaneously**.
3. A card **cannot be played twice in a row** (disabled 1 turn after use).
4. If your card's element **counters** the opponent's, only yours takes effect.
5. Elements that don't directly interact both resolve.
6. Reduce the villain's Life to 0 to win a prize. **Win, lose or flee — your 5 cards are consumed.**
7. You can't read card INFO during the fight — learn them beforehand.

### Element chart (counter cycle)

```
Ice  ──beats──▶ Fire ──beats──▶ Muscle ──beats──▶ Lightning ──beats──▶ Ice
```

- Fire ↔ Lightning and Ice ↔ Muscle don't interact (both cards resolve).
- Cosmic cards are passives; rare/holiday cards have their own elements (see below).
- Card seeds: Fire = Card Block + Red Block · Ice = Card Block + Aqua Block · Muscle = Card Block + Green Block · Lightning = Card Block + Yellow Block (random card of that element).

## Every card

### Fire
| Card | Effect |
|---|---|
| Heat Vision | 1 damage |
| Incinerate | 1 damage; **2** if the opponent plays Muscle |
| Flame On! | Heal 1; for 3 turns, the opponent takes 1 when they hit you |
| Liquify | 1 damage + permanently removes the opponent's played card (if you Liquify another, the first returns) |
| Overheat | Next turn your Fire isn't countered by Ice and does +1 |

### Ice
| Card | Effect |
|---|---|
| Ice Shards | 1 damage |
| Frost Breath | Freeze: opponent can only use Fire next turn |
| Ice Barrier | Blocks the next hit (incl. this turn); Lightning pierces it |
| Puddle | 3 turns: opponent takes 1 if they use Lightning |
| Frozen Mirror | 1 damage; if opponent uses Fire, it's **reflected** back at them |

### Muscle
| Card | Effect |
|---|---|
| Super Strength | 1 damage |
| Super Speed | 1 damage; next turn you see their card before choosing; 2-turn recharge |
| Enrage | Block 1 this turn; your next hit does +1 |
| Crush | If opponent uses Lightning this turn, **3 damage**; otherwise nothing |
| Regeneration | Recover 1 this turn and next turn |

### Lightning
| Card | Effect |
|---|---|
| Shocking Fist | 1 damage |
| Thunderstorm | 0 now; opponent takes 1 per turn for 2 turns; ends if you're hit by Muscle |
| Overcharge | Your Lightning cards permanently +1 damage; removed if hit by Muscle |
| Megawatt Pulse | 2 damage; 2-turn recharge |
| Resuscitate | If an attack would kill you in the next 3 turns, survive with 1 Life |

### Cosmic (splice Galactic Starseed + element card seed)
| Card | Effect | Seed |
|---|---|---|
| Comet Strike | 25% chance of +1 when your card counters | + Lightning card seed |
| Star Burst | When hit for >1 at once, blast opponent for 1 | + Fire card seed |
| Lunar Barrier | At ≤25% life, chance to deflect damage | + Muscle card seed |
| Nebula Gas | When countered, 25% chance your card works anyway | + Ice card seed |

### Rare (supervillain drops)
| Card | Element | Effect | From |
|---|---|---|---|
| Death Ray | Fire | 3 damage | Dr. Destructo |
| Ban Hammer | Ice | "Give the opponent a warning… on their 3rd warning… they get banned from the game." (card text) | Devil Ham |
| g-Virus | Muscle | Zombie deals 1/turn forever; each damage you take kills a zombie instead | Z. Everett Koop |
| Duct Tape | Lightning | Opponent can't use the element they just used for 3 turns | Almighty Seth |
| Alien Egg | Ice | If foe repeats an element in the next 4 turns, 5 damage | H.R. Geiger |

### Holiday
| Card | Element | Effect | From |
|---|---|---|---|
| Lucky Shot | Muscle (random when played) | 0–4 damage | Paddy O'Malice |
| Egg Shield | Ice | Blocks all 1-damage attacks for 4 turns; shatters on >1 | Bunny Barko |
| Atomic Backbreaker | Fire | 1 damage + auto-plays a random card from your hand | El Peligro |
| Pineapple Spear | Lightning | 3 damage; exhausts you a turn (a Lightning card gives a second wind); 1 dmg even if countered | Pine-Fresh |
| Life Harvest | Cosmic | Heal 1 whenever you deal >1 damage | The Harvester |

## Every villain & the winning deck

The proven method (from dronshi's forum guide, mirrored on the wiki): bring the two counter cards, **alternate them** every turn (since a card can't repeat), and fill the other 3 slots with cards that steer the AI.

### Villains — 8 HP (100 XP each)
| Villain | Their hand | Bring | Play |
|---|---|---|---|
| **The Firebug** | Flame On!, Incinerate, Overheat, Liquify, Heat Vision (all Fire) | Frozen Mirror, Ice Shards + 3 others | Frozen Mirror ↔ Ice Shards |
| **Jimmy Snow** | Ice Shards, Ice Barrier, Puddle, Frost Breath, Frozen Mirror (all Ice) | Thunderstorm, Shocking Fist + 3 others | Thunderstorm ↔ Shocking Fist |
| **Big Bertha** | Super Strength, Crush, Enrage, Super Speed, Regeneration (all Muscle) | Incinerate, Overheat + 3 others | Overheat ↔ Incinerate |
| **Shockinator** | Shocking Fist, Thunderstorm, Overcharge, Megawatt Pulse, Resuscitate (all Lightning) | Crush, Enrage + 3 others | Enrage ↔ Crush |

### Masterminds — 10 HP (200 XP each)
| Mastermind | Hand | Bring | Play |
|---|---|---|---|
| **Generic Thug #17** | Super Strength ×2, Enrage, Puddle, Frozen Mirror | Incinerate, Flame On! + **3 different Lightning** | Incinerate ↔ Flame On! |
| **Professor Pummel** | Incinerate, Liquify, Super Speed, Regeneration, Enrage | Incinerate, Flame On! + 3 others | Incinerate ↔ Flame On! |
| **Dragon Hand** | Incinerate ×2, Megawatt Pulse ×2, Overcharge | Crush, Regeneration + **3 different Ice** | Crush ↔ Regeneration (your Ice cards bait the AI into Lightning, which Muscle counters) |
| **Kat 5** | Thunderstorm, Megawatt Pulse, Ice Barrier, Ice Shards, Frost Breath | Overcharge, Shocking Fist, Thunderstorm + 2 others | Overcharge once, then Shocking Fist ↔ Thunderstorm |

### Supervillains (500 XP each)
| Supervillain | HP | Hand | Strategy |
|---|---|---|---|
| **Ms. Terry** | 14 | Random | Bring one card of each element (Incinerate, Megawatt Pulse, Frozen Mirror, Regeneration) + **Super Speed**. Play Super Speed, then counter the card she reveals; repeat. Her drop can be any card in her random deck. |
| **Z. Everett Koop** | — | g-Virus ×2, Ice Shards, Ice Barrier, Shocking Fist | Incinerate ↔ Flame On! + 3 Lightning |
| **Dr. Destructo** | — | Death Ray, Overheat, Frozen Mirror, Enrage, Megawatt Pulse | Frost Breath ↔ Frozen Mirror + 3 Muscle |
| **Almighty Seth** | — | Duct Tape, Incinerate, Flame On!, Frost Breath, Thunderstorm | Crush ↔ Regeneration + 3 Ice |
| **Devil Ham** | — | Ban Hammer, Incinerate, Frozen Mirror, Crush, Resuscitate | Frost Breath ↔ Frozen Mirror + 3 Lightning |
| **H.R. Geiger** (Geiger Day) | 15 | Alien Egg, Liquify, Regeneration, Thunderstorm, Star Burst | Bring Flame On!, Regeneration, Thunderstorm, Overcharge, Megawatt Pulse. Open with Overcharge. vs Regeneration → Thunderstorm (else Megawatt, else Overcharge); vs Liquify → Regeneration; vs Alien Egg → Flame On!; vs Thunderstorm → Thunderstorm. Never repeat an element while egged. |

### Holiday supervillains (500 XP)
| Villain | When / summon | HP | Strategy |
|---|---|---|---|
| **Paddy O'Malice** | St. Patrick's (BLARNEY1–9) or Crime Wave chance | 15 | Incinerate, Overheat, Frozen Mirror, Regeneration + 1 Lightning. Keep HP full with Regeneration; vs Frost Breath → Overheat then Incinerate. |
| **Bunny Barko** | Easter Crime Wave / Cursed Jet Engine | — | Incinerate ↔ Overheat + 3 Lightning |
| **El Peligro** | Cinco de Mayo Crime Wave / Luchador Announcer | — | Frost Breath ↔ Frozen Mirror + 3 Muscle |
| **Pine-Fresh** | Super Pineapple Party Crime Wave / Pineapple Air Freshener | — | Crush ↔ Regeneration + 3 Ice |
| **The Harvester** | Harvest Festival Crime Wave / Harvest Horn | 20 | Frost Breath, Frozen Mirror, Super Strength, Super Speed, Crush. Alternate Frost Breath ↔ Frozen Mirror; after she plays Incinerate, Super Speed then counter her next card. |

## Rewards

**Any villain:** Henchman (bonus), Fire/Ice/Muscle/Lightning Superpower Card, Superhero Uniform – **Black** or **Gold** pieces, Super Logos, Villain Portrait (of the villain fought), Hero Portrait – Buddy, Axolotl Hood/Onesie/Slippers, Blade Fragment, Bubble Block ×10, Gems ×100 or ×500, Heroic Tights of Prevention, Kamishimo Hat/Pants/Shirt, Long Polka Dot Hair, Manhole Cover ×3, Portrait, Roughed-up Anime Hair, Spring-Loaded Fists.

**Exclusive:** Bubblicious Hair (Jimmy Snow) · Fire Punk Hair (Firebug, Dragon Hand) · Anubis Mask (Ms. Terry) · Rayman's Hoodie (Almighty Seth, Dr. Destructo) · Loki's Scepter (Devil Ham) · Blanket Cape (any supervillain) · each supervillain's rare card.

**H.R. Geiger:** Xenoid Mask/Suit/Leggings/Shoes/Claws, Villain Portrait – H.R. Geiger, Superpower – Alien Egg, Geiger V-Necks, Henchman.

**Holiday uniforms:** Emerald (Paddy), Pink (Bunny Barko), Luchador El Tigre/El Peligro/El Astro + Boots + Championship Belt (El Peligro), Pineapple (Pine-Fresh), Autumn (Harvester). Each also drops its portrait, logo, rare card and themed items (e.g. Actual Leprechaun Hat, Claws of Barko, Macho Mustache, Prickly Pet, Avocado Advocate, Pineapple Spear, Harvest Witch Mask, Cloud Rabbit).

Splicable superhero clothes (Blue/Purple/Red/Green): Gateway To Adventure + Rainbow Block (rarity 88).

## Helpful gear (same-type bonuses don't stack)
| Item | Slot | Bonus |
|---|---|---|
| Super Logo – Crown | chest | +2 player HP |
| Avocado Advocate | hand | +2 player HP |
| Petals of Purity / Royal Petals of Purity | back | +2 player HP |
| Healing Antennae | face | +2 player HP |
| 14DEViL's Friendly Doggy Leash | pants | +2 player HP |
| Macho Mustache | hand | −2 villain HP |
| Prickly Pet | hand | −2 villain HP |
| Battle Boots | feet | chance to not consume a card |
| Super-Dragon Mask | face | +200 XP per villain |
| BBQ Bacon Burger | consumable | +100 gems per villain |

## Achievements
Crime Fighter (any) · Savior Of The City (100 villains) · Hacked The Server (Almighty Seth + Devil Ham) · Got Lucky Charms (Paddy) · A Dead Rabbit (Bunny Barko) · Campeon (El Peligro) · Fresh Air (Pine-Fresh).

Crime also feeds Crazy Jim Life Goals ("Defeat X Villains") and the Legendary/Epic quest lines.
