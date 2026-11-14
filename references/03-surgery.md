# Surgery (Surg)

Source: Growtopia Wiki — Guide:Surgery, Caduceus, Surg-E, Daily Challenges, Role Up!/Surgeon. Snapshot 2026-11-14. Raw page: `wiki/guides/Surgery.md`.

## History

| Date | Change |
|---|---|
| 2013-11-21 | *Growtopia General Hospital* update: Surgical Kit (7,000 gems) with 7 tools — Sponge, Scalpel, Antibiotics, Stitches, Splint, Antiseptic, Anesthetic. |
| 2017-01-06 | Anniversary Week 2017: +6 tools — Lab Kit, Defibrillator, Pins, Clamp, Transfusion, Ultrasound. Surg-E and Caduceus added. |
| 2018-09-17 | Role Up!: Surgeon role (Steady Hands bonus). |
| 2019-06-13 | *Blocktor's Orders!*: maladies, Vile Vials, Vicious maladies, Doctor's Blingin' set, Angel of Mercy's Wings, Dr. title. |
| 2024-08-26 | PAW 2024 Day 1: Hospitals (Reception Desk, levels 1–50), Auto Surgeon Station, Operating Table, malady debuffs. |

## How to operate

- The patient must stand on a **Hospital Bed** or **Starship Sickbay Bed** and must not have the *Recovering* mod. Wrench them → **Perform Surgery**.
- No human patient? Use a **Surg-E** (single-use robot, any outcome consumes it) or **Train-E** (practice; Train-E surgeries don't count toward the Dr. title / Angel wings).
- Surg-E sources: Surgical Kit (1), Master Surgeon's Tool Bag (5), splice **Puzzle Brick + Hospital Bed**.
- Have backpack space before finishing — prizes drop on the floor if you're full.

### Store packs
| Pack | Price | Contents |
|---|---|---|
| Surgical Kit | 12,000 gems | 5 of every tool + 1 Surg-E |
| Master Surgeon's Tool Bag | 45,000 gems | 20 of every tool + 5 Surg-E |
| Surgery Starter Pack | 5,000 gems | Heart Monitor, Hospital Bed, 5 Train-E, Scrub Cap/Mask/Top/Pants (no tools) |

Also: **Surgical Tool Bag** provider drops a random tool every ~5 days. Carry ≥10 of each tool.

## The 13 tools

| Tool | Effect / rule |
|---|---|
| **Surgical Sponge** | Cleans the site, restores visibility. The *only* usable tool while "You can't see what you are doing!" is shown. |
| **Surgical Scalpel** | Cuts incisions. Only when patient is **not awake**. Each cut adds slightly more bleeding. Reveals the "Fix it" button once diagnosed + enough incisions. Also opens access to shattered bones for Pins. |
| **Surgical Stitches** | Closes an incision and reduces bleeding. With exactly 1 incision left, stitching removes it and all blood loss. Only tool that stops bleeding when there are 0 incisions. |
| **Surgical Anesthetic** | Awake → Unconscious. Lasts ~10 moves (4 if *hyperactive*). Re-dosing within the first 4 moves of unconsciousness / Near Coma kills the patient ("You put the patient to sleep. Permanently."). |
| **Surgical Antiseptic** | Disinfects the site. Dirty site + incisions/bleeding ⇒ infection ⇒ fever. Optional but keeps temperature from rising. |
| **Surgical Lab Kit** | Unlocks Antibiotics (required first). |
| **Surgical Antibiotics** | Lowers a climbing fever; effect continues over the next 3 moves. Floor is 98.6°. |
| **Surgical Ultrasound** | Diagnoses (unless the root cause is a fever) and reveals broken/shattered bone counts. Unlocks Splint and Pins. |
| **Surgical Splint** | Fixes a broken bone. Needs Ultrasound first. |
| **Surgical Pins** | Turns a shattered bone into a broken bone. Needs ≥1 incision + Ultrasound done. |
| **Surgical Clamp** | Reduces bleeding; needs ≥1 incision; weaker than Stitches. |
| **Surgical Transfusion** | Adds blood → stronger pulse. |
| **Surgical Defibrillator** | Restarts a stopped heart. **Must be used within 2 moves** or the patient dies. |
| Surgical Love Mallet | Valentine's Week only — removes *Love Struck*. |
| Med-A-Check | Consumable (not a tool) — checks if a player has a malady; not consumed if they don't. |

## Patient stats to watch

Pulse (blood) · Status (Awake / Unconscious / Near Coma / Heart Stopped) · Temperature (98.6 normal; fail above 110) · Operation site (clean/unsanitary) · Incisions · Bleeding · Visibility · Broken bones · Shattered bones · Fever rising/falling.

Interactions:
- Bleeding ⇒ dirtier site, weaker pulse, worse visibility.
- Bleeding + unsanitary ⇒ fever (infection) ⇒ Lab Kit + Antibiotics.
- Patient wakes up with open incisions ⇒ "screams and flails": heavy bleeding + poor visibility → chains of skill fails. Anesthetize early.

## Success & failure

**Success** = diagnosis fixed, all bones fixed, 0 incisions, no visible bleeding, temp < 100.4, status ≠ Heart Stopped. (Pulse strength and "temp rising" don't matter at the end.)

**Failure messages** (all give *Malpractice*):
| Message | Cause |
|---|---|
| "The patient was not resuscitated in time. YOUR MEDICAL LICENSE IS REVOKED!" | No Defibrillator within 2 moves of heart stop |
| "You just stabbed someone who was fully awake!…" | Scalpel on an awake patient |
| "The patient has bled out!…" | Pulse fell below "Extremely weak" |
| "The patient has succumbed to infection.…" | Temperature > 110 |
| "You couldn't save them!" | You gave up |
| "Someone seems to have smashed your surgical robot." | Surg-E punched mid-operation |
| "You put the patient to sleep. Permanently." | Anesthetic within first 4 moves after Unconscious/Near Coma |

## Skill fails

Random tool failures; Surgeon Skill (0–100, rises with completed surgeries) lowers the rate but never to zero.

| Tool | Fail message | Effect |
|---|---|---|
| Lab Kit | "You contaminated the sample." | none |
| Antibiotics | "This is the wrong medication! The bacteria like it." | temp up, fever climbs |
| Transfusion | "You spilled blood everywhere!" | site unsanitary |
| Antiseptic | "…on your shoes. They are very clean now." | none |
| Sponge | "You somehow managed to eat the sponge." | none |
| Stitches | "You somehow tied yourself up in stitches." | none (existing bleeding continues) |
| Anesthetic | "You end up inhaling all the anesthetic yourself…" | harder to see |
| Ultrasound | "You scanned the nurse with your ultrasound!" | none |
| Defibrillator | "You electrocuted yourself!" | none |
| Splint | "You somehow cut the patient." | bleeding, harder to see |
| Pins | "You jabbed the pin through the artery!" | bleeding, harder to see |
| Clamp | "The clamp fell out of your hand, oh well." | none |
| Scalpel | "This will leave a nasty scar…" | extra bleeding + an incision |
| Fix it | "You screwed it up! Try again." | retry |

**Skill-fail reducers:** Stethoscope (chest, −50%), Skill Spice (consumable, −50%), Tea (consumable, −50%, doesn't stack with similar), Exquisite Bone Saw (hand, unknown %), Nano Nurse Bot (hand, unknown % + chance to not consume a tool), Surgeon role *Steady Hands* (+0.5/1/1.5/2/3% success at role lv 2/4/6/8/10).
**Cooldown reducers:** Healing Tome (chest) or Pet Chorizo (hand): −25% Malpractice/Recovering (don't stack).

## Diagnoses — exact fix order

Do these *after* Ultrasound (or Lab Kit) reveals the problem; stabilize pre-existing conditions first.

| Diagnosis | Steps |
|---|---|
| Broken Arm | Splint all broken bones → Stitches to stop bleeding. |
| Broken Leg | Anesthetic → Scalpel ×1 → Pins on shattered → Splint broken → Stitches. |
| Bird / Turtle / Monkey Flu | Lab Kit → Antibiotics until temp stops rising. |
| Nose Job | Anesthetic → Scalpel until Fix it (~1) → Fix it → Stitches. |
| Lung Tumor | Anesthetic → Scalpel (~1) → Fix it → Stitches. |
| Heart Attack | (Antibiotics to 98.6 optional) → Anesthetic → Scalpel (~2) → Fix it → Stitches. |
| Brain Tumor | Anesthetic → Scalpel (~5) → Fix it → Stitches. |
| Liver Infection | Antibiotics to 98.6 → Anesthetic → Scalpel (~2) → Fix it → Stitches. |
| Kidney Failure | Antibiotics to 98.6 → Anesthetic → Scalpel (~2) → Fix it → Stitches. |
| Appendicitis | Antibiotics to 98.6 → Antiseptic until clean → Anesthetic → Scalpel (~3) → Fix it → Stitches; Antibiotics again if > 100. |
| Swallowed a World Lock | Antibiotics to 98.6 → Anesthetic → Scalpel (~2) → Fix it → Stitches. |
| Herniated Disc / Damaged Spine | Antibiotics to 98.6 → Anesthetic → Scalpel (~3) → Fix it → Stitches. |
| Broken Everything / Run over by a truck | Antibiotics to 98.6 → Anesthetic → Scalpel until Fix it → Fix it → Pins on shattered → Splints (re-anesthetize if awake) → Stitches → Splint remaining broken. |
| Serious Head Injury | Stitches until no bleeding → Anesthetic → Scalpel (~1) → Fix it → Stitches. |
| Serious Trauma (punctured lung) | Stitches until not bleeding → Splint all broken → Antiseptic ×1 → Anesthetic → Scalpel (~2) → Stitches down to 1 incision → Pins on shattered → Stitch last incision. |
| Massive Trauma (hardest) | Stitches to stop blood loss → Transfusion until pulse good → Ultrasound → Anesthetic → Scalpel (~3) → Stitches ×1 → Pins on shattered → Stitch remaining → Splint all broken. First success completes an Epic Quest. |

### Modifiers (shown by Lab Kit / Ultrasound)
- *"very tough skin. Possibly a superhero."* — needs an extra Scalpel to cut and to use Fix it, Clamp and Splint.
- *"antibiotic-resistant infection"* — Antibiotics lower temp less.
- *"absolutely filthy"* — site gets dirty faster (more Antiseptic).
- *"hyperactive"* — Anesthetic wears off on the 4th move instead of the 10th.
- *"hemophiliac"* — bleeds faster.

## Maladies

### Regular maladies (caught by doing the action)
| Malady | Caught by | Debuff (since PAW 2024) | Fix |
|---|---|---|---|
| Torn Punching Muscle | Punching | Reduced punch damage | Anesthetic → Scalpel (~1) → Fix it → Stitches |
| Gem Cuts | Picking up gems | Gems from blocks/ATM halved | Anesthetic → Scalpel ×2 ("You have examined the wounds") → Fix it → Stitches until 0 incisions |
| Broken Heart | Performing surgeries | Higher surgery skill-fail | Lab Kit → Antibiotics to 98.6 → Anesthetic → Scalpel until Fix it (Sponge first if blind; Defib when heart stops) → Pins ×2 → Splint all → Stitches → Fix it; "patient's heart breaks" ⇒ Fix it then Defib. Frequent heart stops — use Tea/Skill Spice. |
| Grumbleteeth | Chatting | Reduced talking | Antibiotics to 98.6 → Ultrasound → Anesthetic → Scalpel (~1) → Pins → Splint → Stitches → Fix it |
| Chicken Feet | Walking | Reduced speed & jump | Lab Kit → Antibiotics to 98.6 → Anesthetic → Scalpel until Fix it → Pins ×2 → Stitches → Fix it → Splint all |

### Vile Vial maladies (consumable; may roll **Vicious**)
| Vile Vial | Obtained from | Cure prizes | Vicious-cure prize | Debuff |
|---|---|---|---|---|
| Lupus | WOLFWORLD bonus | Snakewolf (very rare), Howly Hat, Doctor's Lab Coat (rare), Mean Wolf Block | Doctor's Blingin' **Mask** | WOLFWORLD timer cut to 8 min |
| Moldy Guts | Infecting with g-Virus / as zombie | Block o' Barf, Gut Buster (rare), Stitchlips | Doctor's Blingin' **Booties** | Miss chance on zombie kill/infect |
| Ecto-Bones | Exploding a Spirit Storage Unit | Ghostking's Glory (very rare), Ecto-Lock (rare), Steppin' Ghost | Doctor's Blingin' **Pants** | Miss chance catching ghosts |
| Chaos Infection | Defeating Growlactus | Hands/Feet of the Void (rare), Chaos Corruption, Scarf of Prometheus (very rare) | Doctor's Blingin' **Cross** | More Startopia skill fails |
| Fatty Liver | Cooking ≥95% quality | The Fattenator (very rare), Cupcake Hat, Big Belly (rare) | Doctor's Blingin' **Top** | Lower cooking quality |
| Brainworms | Catching a perfect fish | Clockwork Fish (1–200 lb, rare), Wormtouch (very rare) | Doctor's Blingin' **Cap** | Miss chance fishing |

UV Vaccine (equipped) makes Vile Vial maladies easier. Every malady cure can give Vaccine Drops.

**Vile Vial fix orders:**
- **Chaos Infection:** Sponge → Lab Kit → Antibiotics to 98.6 → Stitches to stop bleeding → Splint broken → Anesthetic → Scalpel (~3) → Stitches. Random temp spikes, heart stops, status changes. *Vicious:* chaos events more frequent.
- **Lupus:** Lab Kit → Antibiotics once (twice if resistant) → Anesthetic → Antibiotics to 98.6 → Antiseptic until clean → Transfusion until strong → Scalpel to 3 incisions (Clamp if it howls below 3; Stitches if howls earlier) → Stitches → Fix it. Each howl adds an incision + bleeding. Two back-to-back howls on move 1 ⇒ give up. *Vicious:* more howls; 1 broken bone instead of 2 shattered.
- **Brainworms:** Lab Kit → Antibiotics to 98.6 → Stitches → Anesthetic → Scalpel ×1 → Clamp → Pins → Splint → Scalpel until Fix it (~2) → top up Antibiotics/Sponge/Anesthetic → Fix it (repeat if worms escape to the back of the brain) → Stitches. *Vicious:* worms escape more.
- **Moldy Guts:** Lab Kit → Antibiotics to 98.6 → Anesthetic → Scalpel (~2) → Pins ×1 → Fix it → Stitches → Fix it → Splint all. Forced Sponge every few turns ("guts burst"). *Vicious:* temperature always rises.
- **Ecto-Bones:** Sponge → Splint all broken (~6) → Anesthetic → Scalpel ×1 → Pins ×2 → Stitches → Splint all → Fix it. Pin fails can shatter another bone. *Vicious:* guaranteed extra shatters, more Pin fails.
- **Fatty Liver:** Lab Kit → Antibiotics to 98.6 → Sponge/Antiseptic as needed → Anesthetic (frequent heart stops from here) → Scalpel ×3 → Stitches → Fix it; Sponge whenever "hard to see" so you can Defib in time. *Vicious:* more heart stops + slight antibiotic resistance.

## Mods
- **Malpractice:** can't operate for 1 h after failing/giving up (15 min on Surgery Day; Healing Tome → 45 min / 11 min 15 s on Surgery Day). **Legal Briefs** removes it instantly.
- **Recovering:** can't be operated on for 4 h (1 h after a malady cure; 1 h on Surgery Day).

## Rewards
- Surgeon gets a prize; a **common** prize also gives a **Caduceus** (100 Caduceus = Golden Caduceus). Patient gets 100 gems + a random surgical tool or 1–7 Vaccine Drops. 150 XP.
- Common pool includes: any surgical tool ×5, Scrubs, Candy Striper set, Hospital Wall ×10, Window/Curtain/Door ×5, Hospital Bed, Antidote, Homeopathic Medicine, g-Virus, Autoclave, Cybernetic Eye, DNA Processor, Techno Visor, Skateboard, Healing Tome, Medical Scarf, Edison Zoomster, Magnifying Glass, Thingamabob, Wolf Whistle, Legal Briefs, Big Chin, Anubis Mail, Growmoji Sick Mask, Puppy Dog Eyes, Head Mirror, Anatomy Chart, Food Chart, Rayman's Hair (only if patient wears a Pirate Hat)…
- **Surgery Day only:** Plague Doctor Hat/Robe/Mask, Rave Safe Mask, Biotronic Brain Enhancer, Spare Body Part, Mecha Med Shirt/Pants/Shoes/Helmet, Ambu-Lance, Think Tank Head.
- **Starship Sickbay Bed only:** Starship Airlock, Starship Sickbay Bed, Startopian Empire Uniform Pants/Mini-Skirt/Phase Blaster, Nightwings, Ceiling Fan ×5, Waiting Room Chair ×5, Water Dispenser ×5. 10 Sickbay surgeries = *Bones!* achievement.
- **Operating Table Surg-Bot:** Aura of Zen, OmriTheBest's Brain.

### Sales-Man (53785) — Caduceus shop
Thingamabob 13,000 · Magnifying Glass 13,000 · Half-faced Scarf 2,600 · Growmoji Sick Mask 2,600 · Edison Zoomster 1,300 · Hospital Chair 1,000 · Healing Tome 800 · Medical Scarf 800 · Skateboard 500 · Techno Visor 500 · DNA Processor 500 · Hospital Trolley / Wall Sanitizer / Hospital Sign / Cybernetic Eye / Steel Spike / Autoclave 200 · Growtoken 100.

## Endgame: Angel of Mercy & Dr. title
1. Collect all six **Doctor's Blingin'** pieces (Mask, Booties, Pants, Cross, Top, Cap) by curing the six Vicious Vile Vial maladies.
2. Wearing the full set, complete **2,000 surgeries** (Train-E excluded; counted after 2019-06-13) and cure a vicious malady ⇒ **Angel of Mercy's Wings** (+ *Angel of Mercy* achievement). Equip the set during a vicious malady to see the remaining count.
3. Wearing the Wings, complete **3,000 surgeries** ("Angelic Healing" counter) ⇒ **Dr.** prefix, red name (+ *Medical Marvel*).

Earlier milestone (2019): Dr. title originally for 5,000 surgeries (Train-E excluded).

## Hospitals (since 2024-08-26)
- Place a **Reception Desk** to turn a world into a hospital; owner sees stats, levels up, adds doctors.
- **Operating Table** spawns a Surg-E/Surg-Bot patient daily (~22–25 h); **Auto Surgeon Station** lets malady carriers cure themselves for a fee.
- Levels 1→50. Cured-patient requirement: `P = 30·L² − 30·L − 40`. Upgrade cost in WLs: 10 (1→2), 20, 20, 30, 30, 40, 40, 50, 50, 50 (10→11), 60, 60, 70… up to 130 (49→50).
- Perk highlights: Lv3→4 maladies need 1 fewer Scalpel at Auto Station; Lv4→5 Auto Station cures Chaos & Broken Heart; Lv6→7 Brainworms & Moldy Guts; Lv7→8 one fewer Stitches; Lv8→9 Fatty Liver, Ecto-Bones, Lupus; Lv11→12 Ecto-Bones needs 1 fewer Splint.
- Hospital-exclusive drops (Operating Table Surg-Bot): Aura of Zen, OmriTheBest's Brain.
- Full 50-level table: `wiki/guides/Surgery.md`.

## Daily Challenge — Doctor's Duel points
Massive Trauma 250 · Brain Tumor (deep inside) 220 · Serious Trauma 200 · Serious Head Injury 180 · Run Over by a Truck 160 · Appendicitis 140 · Damaged Spine / Swallowed a WL / Liver Infection 120 · Kidney Failure 90 · Heart Attack 85 · Lung Tumor / Nose Job 60 · Broken Arm / Leg 50 · Monkey Flu 40 · Turtle / Bird Flu 30 · existing condition +5 · **−1 per tool used or skill fail**.

## Surgeon role
Quests: complete 2–5 surgeries, submit 2 Caduceus, submit 20 Hospital Door / Window / Curtain, submit 20 of a surgical tool. Rewards: EMT Jumpsuit (Lv1), Bio-Waste (3), Tiled Hospital Wall (4), Toffee Block (5), Electrical Power Cube (6), Operating Theater Lamp (7), Tiled Staircase (9), Slip 'n' Slide Slime Floor (10), Wheelchair Speedster (Lv10).

## Achievements
Surgeon (1 surgery) · Chief Of Surgery (20) · Surgeon General (100) · The Doctor (1,000) · Master Surgeon (Surgeon role 10) · Bones! (10 on Sickbay Bed) · Vicious Victory (50 vicious cures) · Angel of Mercy · Medical Marvel.

## Pro tips
- Stabilize first (bleeding, fever, pulse), *then* cut. Anesthetic → Scalpel → Stitches minimizes stitch use.
- You don't have to press Fix it immediately — closing incisions first lowers failure risk (except Brainworms).
- Heart stop + "hard to see" together: Sponge first, then Defibrillator (works if ≤3 incisions and not bleeding fast).
- Low skill? Do easy diagnoses until Surgeon Skill 100 before attempting Massive Trauma.
- Talking mid-surgery: tap an empty tool slot then press chat/Enter quickly.
