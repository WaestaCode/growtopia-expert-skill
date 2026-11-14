# Guide:Templates

Source: https://growtopia.fandom.com/wiki/Guide%3ATemplates (fetched 2026-11-14, CC BY-SA 3.0)

This page show all custom templates that can be used in an article.

### Special Templates

#### Delete

Description

This template is used to mark pages for deletion, categorizing them in Category:Candidates for deletion.

Syntax

Type {{delete}} on the page to be deleted.

#### Disambig

#### Description:

Marks an article as a disambiguation page, adding a banner to the article and categorizing it under Category:Disambiguations.
Articles using this template will also appear on Special:Disambiguations.

#### Usage:

{{disambig}}

#### Example:

This is a disambiguation page.

There are more than one subjects in the Growtopia Wiki using this name.

#### Stub

#### Description:

This template will categorize articles that include it into Category:Article stubs, and mark it with a stub template.

#### Usage:

{{stub}}

#### Example:

This is a stub page.

Please add more information to this page.

### Informational Templates

#### Gazette

#### Description:

Display a Growtopia Gazette box in an article.

#### Usage:

{{Gazette|Content|[Image]}}

#### Example:

Growtopia Gazette
1st April: This is an example News.

#### IOTM

#### Description:

Display an infobox showing the month during which an item can be purchased as the Item of the Month.

#### Usage:

{{IOTM|Month|Year}}

#### Example:

This is the Item Of The Month for March 2017.

#### Item

#### Description:

Display a infobox showing the details of an item in an article. The details are no longer filled in automatically, so every value is added by hand.

#### Usage:

{{Item
|Name=Name
|Description=Description
|Chi=Chi
|Rarity=Rarity
|Type=Type
|Properties=Properties
|Texture Type=Texture Type
|Collision Type=Collision Type
|Seed Color=Seed Color
|Seed Color 2=Seed Color 2
|Grow Time=Grow Time
|Default Gems Drop=Default Gems Drop}}

Possible Values

Parameter
Value
Meaning
Name
Text
Only needed when the item's name isn't the page's name. Defaults to the page's name.
Chi
None
None
Earth
Earth Chi
Fire
Fire Chi
Wind
Wind Chi
Water
Water Chi
Description
Text
The item's in-game description.
Rarity
Number
Shown next to the item's name.
Type
Text
e.g. Foreground Block - Foreground
Properties
Text
One property per line, each line ending with <br>. Use None if the item has none.
Texture Type
Text
e.g. 8 Directional
Collision Type
Text
e.g. Full Collision
Seed Color
Seed Color 2
Hex color
The seed's two colors, e.g. #603913
Grow Time
Text
e.g. 31s
Default Gems Drop
Text
e.g. 0 - 1
Any value left out is not shown. Older pages use the short form {{Item|Description|Chi}}, which still works. Until a value other than Description or Chi is filled in, the info box shows a notice that it has been turned off. Once one is, the notice is hidden.

#### Example:

#### Dirt (Rarity: 1)

Yep, it's dirt.
Properties
None
Data

| Type | Foreground Block - Foreground |
| Chi | Earth |
| Texture Type | 8 Directional |
| Collision Type | Full Collision |
| Seed Color |
#603913
#A67C52
| Grow Time | 31s |
| Default Gems Drop | 0 - 1 |

#### ItemLink

#### Description:

Display a link to an item. Seed and tree names link to the item they come from.

#### Usage:

{{ItemLink|ItemName}}

#### Example:

World Lock

Magic Egg

Dirt Seed

Rock Tree

#### Sprite

#### Description:

Used to display the image of an item. Sprites were removed following Ubisoft's terms, so this template no longer shows anything. It's kept so pages that use it don't break.

#### Usage:

{{Sprite|ItemName}}

#### Pet

#### Description:

Display an infobox of a pet's Pet Battle Ability.

#### Usage:

{{Pet|Pet Name|Element|Ability Name|Ability|Ability Cooldown}}

Possible Values

Parameter
Value
Meaning
Element
Air
Air Battle Pet
Fire
Fire Battle Pet
Earth
Earth Battle Pet
Water
Water Battle Pet
#### Example:

Pet Battles
Dragon Hand
Fire Battle Pet
Ability
Fire Breath: Ignite the target for 3 Fire damage plus 3 more per second for 4 seconds. Inflicts 3 Fire damage.
Cooldown: 6 seconds.
#### Added

#### Description:

Displays a checkbox used to indicate the line shown when equipping a clothing item.

#### Usage:

{{Added|Line when equipped}}

#### Example:

You can jump in mid-air! It's like flying, but less.
#### Removed

#### Description:

Displays a checkbox used to indicate the line shown when unequipping a clothing item.

#### Usage:

{{Removed|Line when unequipped}}

#### Example:

Gravity - it's the law.
### Recipe Templates

#### RecipeAltar

#### Description:

Displays a box showing the recipe for an item which can be upgraded at an Ancient Altar

#### Usage:

{{RecipeAltar|Item to be upgraded}}

#### Example:

Artifact Upgrading
Upgrade an Ancestral Totem of Wisdom with an Ancient Altar.
#### RecipeBalloon-O-Matic

#### Description:

Displays a box showing the recipe for an item which can be obtained by using or exploding a Balloon-O-Matic.

#### Usage:

{{RecipeBalloon-O-Matic}}

#### Example:

Balloon-O-Matic Reward
Use or blow up a Balloon-O-Matic.
#### RecipeBreak

#### Description:

Displays a infobox showing the recipe for an item which drops from breaking an item with specified chi, from breaking any item on specified day of the week or by breaking any item on Thanksgiving Week.

#### Usage:

{{RecipeBreak|Value}}

Possible Values

Parameter
Value
Meaning
Chi
Earth
Earth Chi
Fire
Fire Chi
Wind
Wind Chi
Water
Water Chi
Day
Monday
Monday
Tuesday
Tuesday
Wednesday
Wednesday
Thursday
Thursday
Friday
Friday
Saturday
Saturday
Sunday
Sunday
Event
Any
During Thanksgiving Week
Any2
During Lunar New Year
Item
Farmable
Any farmable block
Boat
Long Boat
Treasure
Hidden Treasure
Castle
Banquet Dining Chair, Banquet Table or Royal Gilt Bathtub
Hoard
Golden Treasure Hoard
Black Block
Black Block
Ice
Ice or Ice Cube
#### Example:

Breaking
May drop in sets of 1 from breaking:
• Any block with the Earth Chi
Breaking
May drop in sets of 1 from breaking:
• Any block on a Friday
#### RecipeBurn

#### Description:

Displays a box showing the recipe for an item which can be obtained by burning it in a Highly Combustible Box

#### Usage:

{{RecipeBurn|Item to be burnt|amount}}

#### Example:

Combustion
Burn a(n) Dirt (x1) in a Highly Combustible Box.
#### RecipeCarnival

#### Description:

Displays a box showing the recipe for an item which can be won as a prize by playing Carnival games.

#### Usage:

{{RecipeCarnival|Game}}

Possible Values

Parameter
Value
Meaning
Game
GL
The Growganoth Gulch (Left)
GR
The Growganoth Gulch (Right)
SL
The Shooting Gallery (Left)
SR
The Shooting Gallery (Right)
CL
The Concentration (Left)
CR
The Concentration (Right)
MM
The Mirror Maze
BB
The Brutal Bounce
DR
The Death Race 5000
SS
Spiky Survivor
[none](default behaviour)
Any game
#### Example:

Carnival Prize
Won as prize in any game (except for Hall of Mirrors and Waste a Ticket) in the Carnival.
#### RecipeCombine

#### Description:

Displays a box showing the recipe for an item which can be made in a Chemical Combiner.

#### Usage:

{{RecipeCombine|Item 1|Amount of Item 1|Item 2|Amount of Item 2|Item 3|Amount of Item 3|Amount of Items recipe gives}}

#### Example:

Combination
In any Chemical Combiner, mix together...
Dirt (×50),
Cave Background (×25) and
Door (×15).
This recipe will yield 2 items.
#### RecipeCompact

#### Description:

Displays a box showing the recipe for an item which can made by compacting clothing in Clothing Compactor.

#### Usage:

{{RecipeCompact|Type}}

Possible Values

Parameter
Value
Meaning
Type
S
Any Splicable Clothing
D
Any Fashionable Dress or Stylin' Dress
#### Example:

Clothing Compaction
Compact any splicable clothing in a Clothing Compactor.
#### RecipeConsume

#### Description:

Displays a box showing the recipe for an item which is made by consuming a certain amount of items.

#### Usage:

{{RecipeCombine|Item to consume|Amount consumed}}

#### Example:

Consumption
Consume a(n) Comet Dust (x200).
May yield 1 item each.
#### RecipeCook

#### Description:

Displays a box showing the recipe for an item which is made by cooking items in any of the available oven's.

#### Usage:

{{RecipeCook|Food Name (without space)|Percentage (for recipe that results in different items based on the percentage)}}

#### Example:

Cooking
In a Cooking Oven
Flour
0s
Egg
0s
Milk
26.7s
Blueberry
40s
2× Sugar
Anytime (optional spice)
Punch at perfect
1m
All of the timings used above use the Low Heat. If one wishes to use Medium, divide each timing by two; if one wishes to use High, divide each timing by three (not recommended for certain recipes).
Cooking
In a Cooking Oven at <95%
-
Gingerbread Dough
0s
Honey
Anytime
Egg
20s
Baking Chocolate
30s
Chocolate Sprinkles Block
1m 3s
2× Sugar
Anytime (optional spice)
Punch at perfect
1m 20s
All of the timings used above use the Low Heat. If one wishes to use Medium, divide each timing by two; if one wishes to use High, divide each timing by three (not recommended for certain recipes).
#### RecipeCracker

#### Description:

Displays a box showing the recipe for an item which is obtained by consuming Deluxe Winterfest Cracker.

#### Usage:

{{RecipeCracker}}

#### Example:

Deluxe Winterfest Cracker Reward
Set off a Deluxe Winterfest Cracker with 5 Winterfest Crackers in your inventory.
#### RecipeCrystal

#### Description:

Displays a box showing the recipe for an item which can be made by harmonizing crystals.

#### Usage:

{{RecipeCrystal|Crystal 1|Crystal 2|Crystal 3|Crystal 4|Crystal 5|Amount given}}

Possible Values

Parameter
Value
Meaning
Crystal
R
Red Crystal
G
Green Crystal
B
Blue Crystal
K
Black Crystal
W
White Crystal
#### Example:

Crystal Harmonization
Combine the following crystals together:
+ + + +
Harmonize and break the resultant crystal to obtain 10 items.
#### RecipeCut

#### Description:

Displays a box showing the recipe for an item which can be made by cutting something on a Cutting Board.

#### Usage:

{{RecipeCut|Item}}

Possible Values

Parameter
Value
Meaning
Item
F
Fishes
#### Example:

Cutting
Slice a(n) Chicken on a Cutting Board.
Cutting
Slice a(n) fish on a Cutting Board.
#### RecipeDNA

#### Description:

Displays a box showing the recipe for an item which can be made in a DNA Processor.

#### Usage:

{{RecipeDNA|DNA 1|DNA 2|DNA 3}}

Possible Values

Parameter
Value
Meaning
DNA
A
Dino DNA Strand A-273
C
Dino DNA Strand C-904
G
Dino DNA Strand G-137
T
Dino DNA Strand T-658
X
Plant DNA Strand X-277
Y
Plant DNA Strand Y-985
L
Raptor DNA Strand Omega
O
Raptor DNA Strand Alpha
#### Example:

DNA Processing
Process the following DNA strands:
Dino DNA Strand A-273,
Dino DNA Strand C-904 and
Dino DNA Strand G-137
...using a DNA Processor.
This recipe will yield 1 item each.
#### RecipeEggRescue

#### Description:

Displays a box showing the recipe for an item which can be obtained by winning the Egg Rescue mini-game in the EGGRESCUE world.

#### Usage:

{{RecipeEggRescue}}

#### Example:

Egg Rescue
Chance to be rewarded from the Egg Rescue mini-game in the EGGRESCUE world.
This item can only be obtained during Easter Week.
1 of this item is given out each time.
#### RecipeFish

#### Description:

Displays a box showing that item can be acquired by fishing.

#### Usage:

{{RecipeFish|Exact Bait Name|2nd Exact Bait Name|3rd Exact Bait Name|4th Exact Bait Name|5th Exact Bait Name|}}}}}

#### Example:

Fishing
Possible reward from fishing using a(n):
• Wiggly Worm
Fishing
Possible reward from fishing using a(n):
• Mega-Pellet Bait, or
• Otherworldly Bait
#### RecipeForge

#### Description:

Displays a box showing the recipe for an item which can be made by forging.

#### Usage:

{{RecipeForge|Item 1|Item Amount}}

#### Example:

Forging
Obtained from forging Demonic Skull (x100).
#### RecipeFossilPrep

#### Description:

Displays a box showing the recipe of an item which has a chance to be made by processing Fossils or Polished Fossils in a Fossil Prep Station.

#### Usage:

{{RecipeFossilPrep}}

#### Example:

Fossil Processing
Process Fossils or Polished Fossils in a Fossil Prep Station.
#### RecipeGoblin

#### Description:

Displays a box showing the recipe of an item which has a chance to be dropped by someone who is assigned to be a Present Goblin during WinterFest.

#### Usage:

{{RecipeGoblin}}

#### Example:

Present Goblin Disguise
Dropped by a player chosen to be a Present Goblin during WinterFest.
#### RecipeGrind

#### Description:

Displays a box showing the recipe for an item which is made by grinding items in a Food Grinder.

#### Usage:

{{RecipeGrind|Item 1|Amount|Item 2|Amount|Item 3|Amount|Item 4|Amount|Item 5|Amount}}

#### Example:

Food Grinding
In a Food Grinder, grind...
Wheat (x50), or
Sugar Cane (x10), or
Dirt (x40), or
Wood Block (x60), or
Rock (x1).
This recipe will yield 1 item.
#### RecipeHarvest

#### Description:

Displays a box showing that item can be acquired by harvesting trees.

#### Usage:

{{RecipeHarvest|Method|Flag}}

Possible Values

Parameter
Value
Meaning
Method
Any
Can be acquired by harvesting any tree without any kind of special tool
Harvester
Can be acquired by harvesting trees with Harvester
Sorrow
Can be acquired by harvesting trees with Harvester Of Sorrows
Both
Can be acquired by harvesting trees with Harvester or Harvester Of Sorrows
Flag
H
Can be acquired only during Harvest Festival
#### Example:

Harvesting
Harvest any tree using a Harvester.
This item can only be obtained during the Harvest Festival.
#### RecipeHunt

#### Description:

Displays a box showing the recipe for an item which is acquired either by using Geiger Counter or Egg-Hunting Basket.

#### Usage:

{{RecipeHunt|Tool}}

Possible Values

Parameter
Value
Meaning
Tool
G
Geiger Counter
E
Egg-Hunting Basket
#### Example:

Hunting
1 may be obtained by using a Geiger Counter.
#### RecipeMagic

#### Description:

Displays a box showing the recipe for an item which is acquired from Magic Eggs.

#### Usage:

{{RecipeMagic|Percentage|Quantity|Luck}}

Possible Values

Parameter
Value
Meaning
Luck
yes
has a chance to be
no
is
#### Example:

{{RecipeMagic|% = 80-89|3|yes}}

Bunny Egg Reward
Break a Bunny Egg at 80-89% completion. 3 of this item has a chance to be given out each time.
Bunny Eggs may explode randomly when their sizes are above 100%.
{{RecipeMagic|% = 50|6|no}}

Bunny Egg Reward
Break a Bunny Egg at 50% completion. 6 of this item is given out each time.
Bunny Eggs may explode randomly when their sizes are above 100%.
#### RecipeMap

#### Description:

Display an infobox showing the recipe of an item which can be made by completing a map.

#### Usage:

{{RecipeMap|Name of Map}}

Possible Values

Parameter
Value
Meaning
Name of Map
treasuremap
Treasure Map
mapoffrigg
Map of Frigg
mapofodin
Map of Odin
mapofthor
Map of Thor
mapoftyr
Map of Tyr
mapofloki
Map of Loki
legendarymap
Legendary Map - Deciphered
#### Example:

Treasure Hunting
Has a chance to be obtained from completing aTreasure Map.
#### RecipeMine

#### Description:

Displays a box indicating that item is a possible drop from exploding Pure Magic Ore using Mining Explosives, can only be found in mining worlds.

#### Usage:

{{RecipeMine}}

#### Example:

Mining
1 has a chance to be dropped from exploding Pure Magic Ore using Mining Explosives, which are naturally generated in mines.
#### RecipeNone

#### Description:

Display a box showing that this item has no recipe.

#### Usage:

{{RecipeNone}}

#### Example:

Unobtainable
This item does not have any recipe because it is no longer, or was never obtainable.
#### RecipeNPC

#### Description:

Displays a box that indicates item is acquirable from a NPC (non-player charater).

#### Usage:

{{RecipeNPC|NPC name|Currency name|Amount of currency}}

Possible Values

Parameter
Value
Meaning
NPC name
N
Nutcracker
PT
Pet Trainer
L
Locke The Salesman
S
Snack Fu
B
The Bartender
SS
Shady Salesman
default
Locke The Salesman or Lock-Bot
#### Example:

NPC Trading
Buy 1 of this item from Locke The Salesman for Diamond Lock (x1).
"Ah, you're ready to step up in the world! Cash in those Small Locks for something a bit bigger!"

#### RecipeParty

#### Description:

Displays a box indicating that item is a possible reward from the "Anniversary Party!" special event.

#### Usage:

{{RecipeParty}}

#### Example:

Party Reward
It has a chance to drop as one of the five items from the Anniversary Party! special event.
In addition to spawning randomly during Anniversary Week, the event can also be spawned directly from consuming a Party-In-A-Box.
#### RecipePinata

#### Description:

Displays a box indicating item as a special drop from smashing Mystery Pinata. Input accepts many items if the recipe is possible from more than one item. For more information read the item's page.

#### Usage:

{{RecipePinata|Item 1|...}}

#### Example:

Mystery Pinata Reward
Smash a Mystery Pinata containing:
Burrito
#### RecipePine

#### Description:

Displays a infobox showing the recipe for an item which drops from Pineapple Magic or Pineapple Tragic mod during Super Pineapple Party.

#### Usage:

{{RecipePine|Mod}}

Possible Values

Parameter
Value
Meaning
Mod
M
Possible prize from Pineapple Magic mod.
T
Possible prize from Pineapple Tragic mod.
#### Example:

Pineapple Magic
Rewarded from the Pineapple Magic mod.
May yield 1 item each.
This item can only be obtained during Super Pineapple Party.
Pineapple Tragic
Rewarded from the Pineapple Tragic mod.
May yield 1 item each.
This item can only be obtained during Super Pineapple Party.
#### RecipePrizeLadder

#### Description:

Displays a box showing the recipe for an item which can be obtained at the Prize Ladder in TOURNAMENT.

#### Usage:

{{RecipePrizeLadder|Tier Level}}

#### Example

Prize Ladder
Reaching Tier 1 on the Prize Ladder at TOURNAMENT with Tourney Tokens. Has a 66.67% chance of reaching this tier.
#### RecipeProduce

#### Description:

Displays a box showing the recipe for an item which drops from any type of producer.

#### Usage:

{{RecipeProduce|Producer|Count}}

Possible Values

Parameter
Meaning
Producer
Provider or producer for specified item.
Count
Count of items dropped when harvesting. Default is 1.
#### Example:

Produce
100 of this item is dropped from harvesting a(n) Chicken.
#### RecipeRing

#### Description:

Displays a infobox indicating that the ring is a possible reward from completing Ringmaster's quests.

#### Usage:

{{RecipeRing}}

#### Example:

Quest for the Ring Reward
Approach The Ringmaster and complete the Quest for the Ring.
May yield 1 item.
This item is obtained as a random prize!
#### RecipeSacrifice

#### Description:

Displays an infobox indicating that the item is made by sacrificing items to the Growganoth either with specified rarity or specified item.

#### Usage:

{{RecipeSacrifice|No argument|R/I = Flags|Rarity/Item = rarity value/item name}}

Possible Values

Parameter
Value
Meaning
Flags
R
By sacrificing with specified rarity and above
I
By sacrificing specific item
#### Example:

Rewards of Sacrifice
Sacrifice any item with a rarity of 10 or above to Growganoth.
#### RecipeSalesMan

#### Description:

Displays a box showing the recipe for an item which can be purchased from the Sales-Man.

#### Usage:

{{RecipeSalesMan|Currency|Amount of currency}}

Possible Values

Parameter
Value
Meaning
Currency
ZB
Zombie Brain
CA
Caduceus
MC
Mac n' Cheese Star
WT
Wolf Ticket
BZ
Buckazoid
DL
Diamond Lock
#### Example:

Purchased from Sales-Man
Buy this item from the Sales-Man ( 53785) for Zombie Brain (x5000).
Each purchase comes with 1 item.
#### RecipeScythe

#### Description:

Displays an infobox indicating that the item is a possible drop while harvesting any trees with Hand Scythe during Harvest Festival.

#### Usage:

{{RecipeScythe}}

#### Example:

Scythe Harvesting
Harvest trees of rarity no more than 100 with a Hand Scythe during the Harvest Festival.
#### RecipeSeal

#### Description:

Displays a box showing the recipe for an item which can be bought from the Royal Winter Wonders after earning a number of Royal Winter Seals.

#### Usage:

{{RecipeSeal|Amount of currency}}

#### Example:

Royal Winter Seals (Branch 1)
Gain 1000 Royal Winter Seals to get 1 of this item.
#### RecipeSew

#### Description:

Displays a box showing the recipe for an item which can be made using a Sewing Machine.

#### Usage:

{{RecipeSew|Bolt 1|Stitch 1|Bolt 2|Stitch 2|Bolt 3}}

Possible Values

Parameter
Value
Meaning
Bolt
R
Silk Bolt - Red
G
Silk Bolt - Green
B
Silk Bolt - Blue
K
Silk Bolt - Black
W
Silk Bolt - White
E
Silk Bolt - Grey
Y
Silk Bolt - Yellow
P
Silk Bolt - Purple
A
Silk Bolt - Aqua
O
Wool Bolt
F
Silk Bolt - Floral
WW
Woven Wood Bolt
Stitch
S
Staight Stitch
Z
Zigzag Stitch
O
Overcasting Stitch
L
Locking Stitch
T
Triple Stretch Stitch
A
Saddle Stitch
B
Blind Stitch
#### Example:

Sewing
With a Sewing Machine...
Start with a Silk Bolt - Red.
Sew a Silk Bolt - Green to the previous bolt using a(n) Straight Stitch.
Lastly, sew a Silk Bolt - White to the previous bolt using a(n) Saddle Stitch.
Each recipe gives 1 item.
#### RecipeSFW

#### Description:

Displays an infobox showing the recipe of an item which has a chance to be obtained by blowing a Super Fireworks.

#### Usage:

{{RecipeSFW}}

#### Example:

Super Fireworks Reward
May be obtained from firing off Super Fireworks with 200 Fireworks in your inventory.
#### RecipeSplice

#### Description:

Display a box showing the splicing recipe of this item.

#### Usage:

{{RecipeSplice|Seed Name 1|Seed Name 2|[EventLimited]}}

Possible Values

Parameter
Value
Meaning
[EventLimited]
W
This item can only be created during WinterFest!
#### Example:

Splicing
The tree of this item can be made by mixing the following seeds:
Dirt Seed
Cave Background Seed
This item can only be created during WinterFest!
Splicing
The tree of this item can be made by mixing the following seeds:
Lava Seed
Magic Egg
#### RecipeSSU

#### Description:

Displays an infobox showing the recipe for an item which can be made by using Spirit Storage Unit with the specified amount of Ghost-In-A-Jar in it.

#### Usage:

{{RecipeSSU|Ghost-in-a-jar count}}

#### Example:

Spirit Storage Unit Reward
Store a Ghost-In-A-Jar (x50) in a Spirit Storage Unit, increasing its capacity by 250%.
May yield 1 item each.
#### RecipeStore

#### Description:

Displays a box showing the recipe for an item which can be purchased from the Growtopia Store.

#### Usage:

{{RecipeStore|Item name|Price|Currency|Description}}

Possible Values

Parameter
Value
Meaning
Currency
T
price is shown in growtokens
V
price is shown in Grow Vouchers
default
price is shown in gems
#### Example:

Growtopia Store
Purchase the Spike Juice for 60 in the Growtopia Store.
"It's fresh squeezed, with little bits of spikes in it! Drinking this Untradable one-use potion will make you immune to Death Spikes and Lava for 5 seconds."

Every purchase will give 1 item.
#### RecipeStuff4ToysBox

#### Description:

Displays a box showing the recipe of an item which is obtained after donating a certain amount of rarity to a Stuff-4-Toys Box.

#### Usage:

{{RecipeStuff4ToysBox|Rarity}}

#### Example:

Stuff-4-Toys Box
Donate a total rarity of 500,000 to a Stuff-4-Toys Box.
#### RecipeSubscriber

#### Description:

Displays a box indicating that the item is a Monthly Subscriber's Item.

#### Usage:

{{RecipeSubscriber|Month|Year}}

#### Example:

Monthly Subscriber's Item
Log in during August 2-6, 2020 after having used a 30-Day Premium Subscription Token or a 1-Year Subscription Token before August 2.
#### RecipeSurgery

#### Description:

Displays a box showing the recipe for an item which is a possible drop while performing surgery and can specifiy under what condition it is possible. Infobox can accept two inputs but can also be used with just one.

#### Usage:

{{RecipeSurgery|Combination 1|Combination 2}}

Possible Values

Parameter
Value
Meaning
Combination
1
Player (Hospital Bed)
Surg-E
2
Player (Starship Sickbay Bed)
default
Player (Hospital Bed)
#### Example:

Surgery
Drops in sets of 1 from performing a surgery on a/an:
Starship Sickbay Bed
#### RecipeSurprise

#### Description:

Displays a infobox showing the recipe for an item which drops from smashing a Summer Surprise, Super Summer Surprise or a Summer Artifact Chest.

#### Usage:

{{RecipeSurprise|Block}}

Possible Values

Parameter
Value
Meaning
Block
SS
Possible prize from opening a Summer Surprise.
SSS
Possible prize from opening a Super Summer Surprise.
SAC
Possible prize from opening a Summer Artifact Chest.
#### Example:

Summer Surprise
Chance to be dropped from breaking a:
• Summer Surprise
• Treasure Chest naturally-generated in a beach-blasted world
May yield 1 item each time.
Super Summer Surprise
Chance to be dropped from breaking a:
• Super Summer Surprise
May yield 1 item each time.
#### RecipeTrain

#### Description:

Displays a box showing the recipe for an item which can be made by training specified leash in a Training Port.

#### Usage:

{{RecipeTrain|Leash name}}

#### Example:

Fish Training
1 can be obtained from training a(n) Goldfish.
#### RecipeTomb

#### Description:

Displays a infobox showing the recipe for an item where the player has to find a total of 6 Sacrificial Wells and sacrifice items to it. The wells only accept items between rarity 10-200, and 1 rarity worth of items grants 1 corrupted soul. Each well will accept only up to 8,000 rarity.

#### Usage:

{{RecipeTomb|Tier}}

Possible Values

Parameter
Value
Meaning
Tier
L
The player must sacrifice a total rarity of 16,000-31,999 in different Sacrificial Wells to get this tier.
G
The player must sacrifice a total rarity of 32,000-47,999 in different Sacrificial Wells to get this tier.
U
The player must sacrifice a total rarity of 48,000 or greater in different Sacrificial Wells to get this tier.
#### Example:

Lowly Corruption
Collect corrupted souls by sacrificing items with a total rarity of at least 16,000-31,999 in the different Sacrificial Wells found all around the TOMBOFGROWGANOTH to get this tier.
May drop in sets of 1 each.
Great Corruption
Collect corrupted souls by sacrificing items with a total rarity of at least 32,000-47,999 in the different Sacrificial Wells found all around the TOMBOFGROWGANOTH to get this tier.
May drop in sets of 1 each.
Ultimate Corruption
Collect corrupted souls by sacrificing items with a total rarity of at least 48,000 or higher in the different Sacrificial Wells found all around the TOMBOFGROWGANOTH to get this tier.
May drop in sets of 1 each.
#### RecipeUltra

#### Description:

Displays a box showing the recipe for an item which can be obtained by successfully smashing an Ultra Pinata.

#### Usage:

{{RecipeUltra}}

Possible Values

Parameter
Value
Meaning
Item Requirement
L
Must equip a Lucky Pinata Hat.
#### Example

Pinata Bash
Participate in successfully smashing an Ultra Pinata during the Pinata Bash! event.
May give 1 item each time.
Pinata Bash
Participate in successfully smashing an Ultra Pinata with a Lucky Pinata Hat equipped during the Pinata Bash! event.
May give 1 item each time.
#### RecipeUnknown

#### Description:

Display a box showing that this item has recipe but is not yet found or public.

#### Usage:

{{RecipeUnknown}}

#### Example:

Unknown
This item does not have any recipe because it is not yet found or public.
#### RecipeValentine

#### Description:

Displays an infobox showing the recipe for an item which can be obtained from smashing a Heartstone, a Golden Booty Chest, a Super Golden Booty Chest or from harvesting a Well of Love.

#### Usage:

{{RecipeValentine|Block}}

Possible Values

Parameter
Value
Meaning
Block
default
Possible prize from smashing a Heartstone, a Golden Booty Chest, a Super Golden Booty Chest or from harvesting a Well of Love.
N
Possible prize from smashing a Heartstone, a Golden Booty Chest or from harvesting a Well of Love.
SGBC
Possible prize from smashing a Super Golden Booty Chest.
Well
Possible prize from harvesting a Well of Love. (every 5 Golden Booty Chests filled)
Full Well
Possible prize from harvesting a Well of Love. (once 200 Golden Booty Chests have been given)
#### Example:

Valentine Loot
1 has a chance to be dropped from breaking:
- Heartstone
- Golden Booty Chest
- Super Golden Booty Chest
- Well of Love (every 5 Golden Booty Chests filled)

#### RecipeVillain

#### Description:

Displays a box showing the recipe for an item which is a possible drop from defeating villains. Template accepts two inputs if item is a possible drop from two different villains.

#### Usage:

{{RecipeVillain|Villain name 1|Villain name 2}}

Possible Values

Parameter
Value
Meaning
Villain
The Firebug
The Firebug
Jimmy Snow
Jimmy Snow
Big Bertha
Big Bertha
Shockinator
Shockinator
Generic Thug #17
Generic Thug #17
Kat 5
Kat 5
Professor Pummel
Professor Pummel
Dragon Hand
Dragon Hand
Dr. Destructo
Dr. Destructo
Ms. Terry
Ms. Terry
Z. Everett Koop
Z. Everett Koop
Almighty Seth
Almighty Seth
Devil Ham
Devil Ham
Paddy O'Malice
Paddy O'Malice
Bunny Barko
Bunny Barko
El Peligro
El Peligro
Pine-Fresh
Pine-Fresh
The Harvester
The Harvester
H.R. Geiger
H.R. Geiger
Default
Villains
#### Example:

Crimefighting Reward
Defeat Almighty Seth in crimefighting.
May give 1 item each time.
#### RecipeVoyage

#### Description:

Displays a box showing the recipe for an item which is a possible reward for completing Star Voyage. Template has 5 inputs but can be used with just one.

#### Usage:

{{RecipeVoyage|Sector 1|Sector 2|Sector 3|Sector 4|Sector 5}}

Possible Values

Parameter
Value
Meaning
Sector
1
Alpha Sector
2
Beta Sector
3
Delta Sector
4
Epsilon Sector
5
Galactic Nexus
6
Growlactus
7
Heart of the Galaxy Sector
8
Desolated Waste Sector
default
All sectors
#### Example:

Star Voyage
By completing a Star Voyage in:
- Beta Sector

#### RecipeWizard

#### Description:

Displays a box showing the recipe for an item which is a reward for completing Legendary Quest.

#### Usage:

{{RecipeWizard|Item name}}

Possible Values

Parameter
Value
Meaning
Item name
Title
The Quest For Honor
Dragon
The Quest For Fire
Katana
The Quest For The Blade
Bot
The Quest Of Steel
Wings
The Quest Of The Heavens
Whip
The Quest For Candour
Sky
The Quest For The Sky
Owl
The Quest Of The Owl
Mech
The Quest Of The Mech
#### Example:

Legendary Quest Reward
Approach the Legendary Wizard and complete the Quest For Honor.
#### RecipeWorld

#### Description:

Displays a box indicating that the item is a possible reward from completing specified world.

#### Usage:

{{RecipeWorld|Flags}}

Possible Values

Parameter
Value
Meaning
Flags
B
BLARNEY
L
Legendary Mountain
G
Growch
W
WOLFWORLD
default
Invalid Input!
#### Example:

Complete Legendary Mountain
May yield 1 items each.
