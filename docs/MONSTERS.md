# Monsters and bosses

[Documentation](README.md) · World and combat data

The game has 86 monster records: the monsters of random battles, and the bosses with their parts and later forms. This
page says what a record holds, how a monster chooses what to do, what the bosses' attacks do, and where each monster
lives.

**Where to find the rest.** [BATTLE.md](BATTLE.md) has the rules of a battle, [SPELLS.md](SPELLS.md) the spells that
monsters cast too, and [PLAYTHROUGH.md](PLAYTHROUGH.md) how strong Brian has to be.
[research/QUEST64.md](research/QUEST64.md) compares the monsters with those of *Quest 64*.

**How it is known.** The numbers are counted from the ROM. The behaviour was read from the code and compared with what
82 of the 86 did in an emulator. For the bosses' attacks, the page says which were tested and which were not.

**On this page:** [The record](#the-record) · [Behaviour](#behaviour) · [Boss attacks](#boss-attacks) · [Every
monster](#every-monster) · [Who lives where](#who-lives-where)

## The record

86 records of 38 bytes at 08:5006. Two-byte values are big-endian.

| Byte | Meaning | How it was confirmed |
|---|---|---|
| 0-1 | Name address in bank 08 | Names read correctly |
| 2 | Sprite set number | Monsters sharing sprites share it |
| 3-4, 5-6, 7, 9 | Sprite address, palette address, number of tiles, sprite bank | Sizes match the gaps, except Hell Hound: it asks for 54 tiles but has 52 |
| 10 | Immunities, one bit per status spell (see [Battles](BATTLE.md#immunity)): 7f or 00 | Each spell's routine in bank 10 tests its own bit |
| 18, 19 | Width and height in pixels | Sizes match the sprites |
| 20-21, 22-23 | Maximum HP, current HP (keep them the same) | Damage code 0f:55df |
| 24-25 | Agility | The player's version (c108) is copied to the same place |
| 26-27 | Defence | Subtracted from damage, 0f:55df |
| 28-29 | Attack | Multiplied by the attack's power, 0f:55af |
| 30 | Element: 0 fire, 1 wind, 2 water, 3 earth | Compared with the spell's element, 0f:5577. Named after the orb bosses |
| 31-32 | Experience | Added to the player's, 0f:5626 |
| 33 | Item dropped, 0 for nothing | Added to the item list, 0f:56df |
| 34-35, 36-37 | Addresses of its two attacks, in the spell records in bank 10 | 60 named spells and 23 unnamed boss attacks, two of them chosen by the boss routines |
| 11 | Number of hardware sprites it uses | Used to clear them, 0f:52c0 |
| 12-13, 14-15 | Bank and address of its animation table. The format is in [Characters and animation](CHARACTERS.md#animation) | Copied to its sprite object (08:4356), which the animation routine reads (00:2379). The pictures drawn this way are right |
| 16-17 | Address of its behaviour routine in bank 0f | Called on its turn, 08:424f |
| 8 | High byte of the sprite bank, always 00 | 08:42ae |

- Spells do 25% extra damage against the opposite element (fire/water, wind/earth) and half against the same one.
- Drops: after 1 kill in 4 the game picks one monster from the group, and you get its item if it has one. It never picks
  the first one ([Battles](BATTLE.md#the-course-of-a-battle)).
- Random battles: each area has 8 groups to pick from (08:4615). A counter of 28-43 runs down as you walk, or twice that
  with the Warrior's Badge. Scripted battles are listed at 08:4527.

## Behaviour

Bytes 16-17 of a monster's record point to the routine that plays its turn (bank 0f). Seven routines cover everything
except five bosses. "Touches" means walking into you within its range.

| Behaviour | On its turn | Monsters |
|---|---|---|
| chaser | walks to you; if it touches you it uses its second attack (or hits you if it has none), otherwise its first attack | Hell Hound, Parassault, Man Eater, Ork Jr., Were Hare, Wolf Goat, Apophis, Kobold, Dark Goblin, Goblin, Bat, Hot Lips, Mad Doll, Man Trap, Skele Bat, Scare Crow, Fish Man, Crowler, Scorpion, Multi Optics, Red Wyvern, Were Cat, Winged Sunfish, Rocky, Flamed Mane, Ogre, Giant Ant, Lamia, Jack-O'-Lantern, Ork, Arachnoid, Pin Head, Pale Rider, White Rose Knight, Tim |
| random chaser | walks to you, then uses its first attack 2 times in 3 and its second 1 time in 3 | Merrow, Ghost Hound, Cockatrice, Frog Knight, Treant, Ghost Stalker, Caterpillar, Wyvern, Gloom Wing, Ghost, Pixie, Sprite, Spriggan, Solvaring, Zelse, Nepty, Fargo, Guilty |
| chasing caster | walks to you, then always uses its first attack | Gremlin, Skeleton, Blue Man, Magma Fish, Nightmare, Sand Man, Will-O'-Wisp, Red Rose Knight |
| random turret | stands still; first attack 2 times in 3, second 1 time in 3 | Cryshell, Mimic, Thunder Jell, Beigis, Lavaar |
| turret | stands still and always uses its first attack | Bumbershoot, Death Hugger, Blood Jell, Grangach |
| brawler | walks to you and only attacks if it touches you, with its second attack | Big Mouth, Frog King |
| guard | stands still; uses its second attack (or hits you if it has none) if you are in reach, otherwise its first attack | Marionasty, Judgment |

Five bosses have their own routine (the dragon has a second one for the rematch):

- **Dragon** (0f:46fc, 0f:47e9): moves up or down until it is level with you, with a 1 in 4 chance to attack after a
  move. When level it uses its first attack about 3 times in 4. Near the top of the screen it mostly uses its second.
- **Leonardo** (0f:49b1): 1 time in 8 he attacks without moving, always with his own attack. Otherwise he walks to you,
  and uses Water Pillar Lv3 if he touches you while level with you, or his own attack if not.
- **Kiliac** (0f:4a0d): from a distance he uses his first attack 3 times in 4. If he touches you, he either hits you or
  uses his second attack. **Below 100 HP he only uses the second**, stronger one.
- **Shilf** (0f:4ac5): picks either attack with equal chance. **Below 300 HP** it only uses a third attack, 8 stones of
  power 27.
- **Mammon** (0f:4b90): never moves. Picks one of three attacks: half the time three parts of power 22, otherwise six
  parts of power 24 or a single one of power 24.

## Boss attacks

These have no names in the game. They do damage only, and no status effects. `data/boss_attacks.csv` has their
addresses. A "-" under Power means the attack only launches its second part.

| Used by | Element | Parts | Power | Second part | Hits |
|---|---|---|---|---|---|
| Dragon | fire | 3 | 20 | - | on contact, 3 rounds |
| Dragon | water | 1 | 30 | 6 x power 14 | on contact; the second part only comes if it hits |
| Dragon | water | 1 | 29 | - | up to 6 times while you stand in the wave |
| Dragon | fire | 6 | 27 | - | on contact, 3 rounds |
| Leonardo | wind | 6 | 28 | - | on contact, 3 rounds, bounces off the edges |
| Kiliac | wind | 1 | 42 | - | on contact |
| Kiliac | wind | 1 | 42 | 6 x power 14 | on contact; breaks into the second part at the edge |
| Shilf (below 300 HP) | earth | 6 | - | 8 x power 27 | on contact, 5 rounds |
| Shilf | earth | 3 | 30 | - | on contact, 5 rounds |
| Shilf | fire | 4 | 31 | - | on contact |
| Mammon (1 turn in 4) | fire | 1 | 24 | - | up to 8 times while you stand in the beam |
| Mammon (1 turn in 4) | fire | 1 | - | 6 x power 24 | on contact |
| Mammon (2 turns in 4) | water | 1 | - | 3 x power 22 | up to 7 times while you stay |
| Solvaring | earth | 1 | 30 | - | on contact, 3 strikes |
| Nepty | earth | 1 | 45 | - | about once a second while it covers you, and always once at the end |
| Zelse | earth | 1 | 23 | - | every 30 frames while it touches you |
| Fargo | earth | 1 | 30 | - | on contact, 5-8 shots |
| Beigis | wind | 1 | 35 | - | on contact, 5 shots |
| Beigis | wind | 1 | 36 | - | grabs you on contact, then 11 hits in all |
| Lavaar | fire | 1 | 1 | - | every frame while it touches you |
| Lavaar | water | 1 | 1 | - | every frame while it touches you |
| Guilty | fire | 1 | 38 | - | always |
| Guilty | fire | 1 | 41 | - | every 16 frames while it touches you |

- Lavaar's two own attacks have power 1, which gives about 1 damage a hit. But they hit on every frame they touch you.
- A frame here is one pass of the game's main loop, at most 60 a second.

**What they look like, and what helps.** You can walk while a boss attack runs. Only Nepty's flood holds you. But
walking helps less often than you would think.

The first five rows were **tested** (`tests/test_paths.py bosses`): Brian stood in three different places and stood
still or walked in each direction, as far as 100 agility allows. The bosses with a star were **not tested in the game**.
Their numbers come from running the game's own routines outside of it, with Brian standing at up to 25 places and
walking in several ways.

| Boss | What you see | What helps |
|---|---|---|
| Dragon | Fireballs in random directions; a water shot at you with splashes after it; a wave that fills a band 64 pixels high | **Walk up** from the water shot: 0 hits in 5 of 6 tries, instead of 5. If the shot misses, the splashes do not come. The fireballs mostly miss. The wave hits 6 times wherever you go |
| Leonardo | Six arrows that bounce off the edges, three times | Nothing reliable: 4 to 18 hits, standing or walking |
| Kiliac | A whirlwind waits half a second, then flies straight at where you are. The stronger one bursts into six shards at the edge | Hardly anything: 1 hit almost always, 2 from the stronger one |
| Shilf | Pink discs, all aimed at the place where you stood when the first one left | **Walk up or down at once.** All five rounds then miss: 0 hits instead of 10 |
| Mammon | A white beam down to the lower right; darts that drift and then shoot at you; bolts that fall above you and jump around you | **Stay in the upper left half, or walk up,** and the beam misses (otherwise 8 hits). The darts hit 6 times whatever you do, the bolts usually 5 to 9 times |
| Solvaring * | Three spikes of rock under your feet | Nothing: 3 hits always |
| Nepty * | Water covers the screen for almost 7 seconds | Nothing: 6 hits always. Raise your defence |
| Zelse * | Twelve leaves whirl over the whole screen | No place is safe: 3 to 9 hits |
| Fargo * | 5 to 8 balls of flame from the top, aimed at where you are | Walk back and forth sideways: 1 to 4 of 7 then miss |
| Beigis * | Five blade waves, or a dash at you with 11 slashes | Walking does not help: 5 or 11 hits. With Wind Walk the dash sometimes misses |
| Lavaar * | A beast's head spits 3 to 6 fireballs, or a ring of six splashes grows and drifts to you | Against the fireballs walk back and forth: 17 to 40 hits instead of 45 |
| Guilty * | Two flames spin around him; his other attack, Magma Ball, always hits | Stay more than 10 tiles away from the flames. Right beside him is the worst place |

## Every monster

From `data/monsters.csv`, written by `tools/make_indexes.py`.

<!-- generated:monsters -->

| No. | Name | Element | HP | Attack | Defence | Agility | Exp | Drops | Attacks | Behaviour | Record |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Merrow | water | 70 | 9 | 15 | 86 | 24 | Celine's Bell | Weakness Lv2, Ice Knife | random chaser | 08:5006 |
| 1 | Bumbershoot | fire | 9 | 3 | 2 | 6 | 3 | - | Fire Ball Lv1 | turret | 08:502c |
| 2 | Hell Hound | fire | 16 | 18 | 2 | 18 | 3 | - | Fire Ball Lv1 | chaser | 08:5052 |
| 3 | Ghost Hound | wind | 90 | 30 | 15 | 63 | 25 | - | Fire Ball Lv2 | random chaser | 08:5078 |
| 4 | Big Mouth | water | 28 | 3 | 2 | 4 | 2 | - | Water Pillar Lv1 | brawler | 08:509e |
| 5 | Parassault | water | 13 | 1 | 3 | 6 | 3 | - | Ice Knife | chaser | 08:50c4 |
| 6 | Gremlin | wind | 85 | 30 | 15 | 46 | 24 | Silent Flute | Wind Cutter Lv2 | chasing caster | 08:50ea |
| 7 | Man Eater | earth | 24 | 3 | 4 | 6 | 4 | - | Rock Lv1 | chaser | 08:5110 |
| 8 | Ork Jr. | earth | 83 | 20 | 15 | 16 | 22 | Fresh Bread | Rock Lv1 | chaser | 08:5136 |
| 9 | Skeleton | earth | 90 | 15 | 17 | 50 | 32 | Fresh Bread | Large Cutter | chasing caster | 08:515c |
| 10 | Were Hare | wind | 9 | 3 | 1 | 5 | 2 | Fresh Bread | Wind Cutter Lv1 | chaser | 08:5182 |
| 11 | Wolf Goat | earth | 95 | 20 | 18 | 139 | 36 | Honey Bread | Rock Shower | chaser | 08:51a8 |
| 12 | Apophis | wind | 80 | 25 | 8 | 21 | 15 | Spirit Light | Wind Cutter Lv1 | chaser | 08:51ce |
| 13 | Kobold | wind | 32 | 9 | 5 | 16 | 5 | Fresh Bread | Cyclone | chaser | 08:51f4 |
| 14 | Cockatrice | fire | 550 | 55 | 60 | 130 | 350 | Spirit Gemstones | Wind Cutter Lv3, Wind Bomb | random chaser | 08:521a |
| 15 | Dark Goblin | earth | 380 | 37 | 40 | 55 | 250 | Replica | Rolling Rock Lv1 | chaser | 08:5240 |
| 16 | Goblin | fire | 83 | 19 | 8 | 19 | 9 | Fresh Bread | Homing Arrow Lv1 | chaser | 08:5266 |
| 17 | Bat | wind | 30 | 16 | 5 | 11 | 4 | Silent Flute | Wind Cutter Lv1, Water Pillar Lv1 | chaser | 08:528c |
| 18 | Death Hugger | wind | 60 | 8 | 8 | 20 | 7 | - | Ice Knife | turret | 08:52b2 |
| 19 | Hot Lips | fire | 180 | 20 | 15 | 30 | 80 | Spirit Gemstones | Fire Bomb, Hot Steam Lv1 | chaser | 08:52d8 |
| 20 | Frog King | water | 68 | 11 | 10 | 18 | 12 | Silver Amulet | Large Cutter | brawler | 08:52fe |
| 21 | Frog Knight | water | 38 | 13 | 6 | 10 | 6 | Giant's Shoes | Wind Cutter Lv1, Cyclone | random chaser | 08:5324 |
| 22 | Treant | water | 390 | 30 | 35 | 24 | 250 | Spirit Gemstones | Rolling Rock Lv1, Avalanche | random chaser | 08:534a |
| 23 | Mad Doll | earth | 70 | 17 | 12 | 17 | 8 | Dew Drop | Rock Lv1 | chaser | 08:5370 |
| 24 | Marionasty | earth | 28 | 25 | 8 | 10 | 4 | Fresh Bread | Wind Cutter Lv1 | guard | 08:5396 |
| 25 | Ghost Stalker | wind | 575 | 37 | 80 | 158 | 600 | Spirit Gemstones | Cyclone, Large Cutter | random chaser | 08:53bc |
| 26 | Man Trap | earth | 50 | 20 | 5 | 8 | 8 | - | Healing Lv1 | chaser | 08:53e2 |
| 27 | Skele Bat | wind | 66 | 20 | 15 | 46 | 30 | Honey Bread | Wind Cutter Lv1, Wind Cutter Lv2 | chaser | 08:5408 |
| 28 | Scare Crow | earth | 130 | 40 | 16 | 38 | 42 | Honey Bread | Wind Cutter Lv2 | chaser | 08:542e |
| 29 | Blood Jell | earth | 120 | 35 | 20 | 32 | 40 | - | Homing Arrow Lv2 | turret | 08:5454 |
| 30 | Fish Man | water | 250 | 45 | 27 | 27 | 175 | Honey Bread | Walking Water | chaser | 08:547a |
| 31 | Crowler | water | 90 | 20 | 15 | 53 | 70 | - | Silence Lv1, Water Pillar Lv2 | chaser | 08:54a0 |
| 32 | Caterpillar | fire | 230 | 28 | 30 | 65 | 140 | Dew Drop | Homing Arrow Lv1, Fire Pillar | random chaser | 08:54c6 |
| 33 | Cryshell | water | 250 | 35 | 35 | 68 | 155 | - | Ice Wall | random turret | 08:54ec |
| 34 | Mimic | water | 180 | 25 | 25 | 45 | 65 | Spirit Gemstones | Ice Wall, Silence Lv1 | random turret | 08:5512 |
| 35 | Scorpion | water | 110 | 22 | 17 | 162 | 80 | Dew Drop | Walking Water, Ice Wall | chaser | 08:5538 |
| 36 | Multi Optics | water | 100 | 28 | 15 | 56 | 72 | Dew Drop | Healing Lv1, Homing Arrow Lv1 | chaser | 08:555e |
| 37 | Wyvern | wind | 210 | 37 | 20 | 96 | 62 | Healing Potion | Fire Ball Lv2 | random chaser | 08:5584 |
| 38 | Red Wyvern | fire | 500 | 29 | 85 | 100 | 650 | Healing Potion | Fire Ball Lv1, Fire Pillar | chaser | 08:55aa |
| 39 | Blue Man | wind | 240 | 26 | 50 | 80 | 380 | Mint Leaves | Large Cutter | chasing caster | 08:55d0 |
| 40 | Were Cat | fire | 240 | 45 | 70 | 195 | 340 | Dragon's Potion | Silence Lv1, Fire Ball Lv3 | chaser | 08:55f6 |
| 41 | Magma Fish | fire | 220 | 39 | 80 | 90 | 320 | Mint Leaves | Magma Ball | chasing caster | 08:561c |
| 42 | Winged Sunfish | water | 320 | 35 | 40 | 85 | 420 | Honey Bread | Walking Water, Ice Wall | chaser | 08:5642 |
| 43 | Rocky | earth | 350 | 38 | 80 | 90 | 450 | Honey Bread | Rock Lv1, Rock Shower | chaser | 08:5668 |
| 44 | Flamed Mane | fire | 300 | 35 | 80 | 10 | 450 | - | Fire Bomb, Hot Steam Lv2 | chaser | 08:568e |
| 45 | Gloom Wing | fire | 320 | 38 | 68 | 150 | 440 | Dew Drop | Weakness Lv2, Fire Pillar | random chaser | 08:56b4 |
| 46 | Nightmare | fire | 245 | 58 | 61 | 138 | 290 | Dew Drop | Fire Ball Lv2 | chasing caster | 08:56da |
| 47 | Ogre | fire | 400 | 58 | 90 | 85 | 560 | Giant's Shoes | Fire Ball Lv1 | chaser | 08:5700 |
| 48 | Sand Man | earth | 300 | 21 | 80 | 80 | 420 | Giant's Shoes | Magnet Rock | chasing caster | 08:5726 |
| 49 | Giant Ant | fire | 160 | 38 | 25 | 40 | 80 | Fresh Bread | Homing Arrow Lv1 | chaser | 08:574c |
| 50 | Lamia | fire | 300 | 30 | 30 | 60 | 380 | Spirit Gemstones | Fire Ball Lv2, Hot Steam Lv1 | chaser | 08:5772 |
| 51 | Grangach | water | 230 | 37 | 30 | 75 | 110 | Dew Drop | Walking Water | turret | 08:5798 |
| 52 | Ghost | fire | 260 | 33 | 50 | 185 | 250 | Heroes Drink | Homing Arrow Lv1, Hot Steam Lv1 | random chaser | 08:57be |
| 53 | Pixie | wind | 210 | 18 | 20 | 90 | 90 | Honey Bread | Silence Lv1, Ice Knife | random chaser | 08:57e4 |
| 54 | Jack-O'-Lantern | fire | 160 | 25 | 30 | 80 | 60 | Silver Amulet | Fire Bomb, Hot Steam Lv1 | chaser | 08:580a |
| 55 | Ork | earth | 180 | 23 | 25 | 33 | 65 | Honey Bread | Rock Lv2, Rolling Rock Lv1 | chaser | 08:5830 |
| 56 | Thunder Jell | earth | 180 | 45 | 30 | 25 | 80 | Dew Drop | Homing Arrow Lv2, Fire Ball Lv2 | random turret | 08:5856 |
| 57 | Arachnoid | fire | 148 | 28 | 27 | 36 | 60 | Celine's Bell | Magma Ball | chaser | 08:587c |
| 58 | Sprite | wind | 230 | 32 | 30 | 178 | 220 | Spirit Gemstones | Homing Arrow Lv2, Hot Steam Lv2 | random chaser | 08:58a2 |
| 59 | Sprite | wind | 132 | 45 | 25 | 88 | 58 | Fresh Bread | Homing Arrow Lv1, Homing Arrow Lv2 | random chaser | 08:58c8 |
| 60 | Judgment | earth | 380 | 35 | 100 | 0 | 800 | Golden Amulet | Rock Lv3, Fire Pillar | guard | 08:58ee |
| 61 | Will-O'-Wisp | fire | 180 | 48 | 50 | 80 | 190 | - | Fire Ball Lv1 | chasing caster | 08:5914 |
| 62 | Pin Head | fire | 580 | 43 | 90 | 130 | 900 | Dragon's Potion | Fire Bomb, Hot Steam Lv2 | chaser | 08:593a |
| 63 | Pale Rider | earth | 480 | 39 | 60 | 190 | 850 | Heroes Drink | Large Cutter, Cyclone | chaser | 08:5960 |
| 64 | Spriggan | wind | 700 | 33 | 100 | 200 | 820 | Spirit Light | Large Cutter, Ice Knife | random chaser | 08:5986 |
| 65 | Red Rose Knight | fire | 260 | 30 | 65 | 95 | 600 | Mint Leaves | Large Cutter | chasing caster | 08:59ac |
| 66 | White Rose Knight | fire | 300 | 60 | 76 | 90 | 600 | Honey Bread | Homing Arrow Lv2 | chaser | 08:59d2 |
| 67 | Tim | fire | 20 | 8 | 4 | 4 | 100 | Spirit Gemstones | Large Cutter | chaser | 08:59f8 |
| 68 | Kiliac | water | 300 | 15 | 15 | 50 | 300 | - | Own Attack 75ca, Own Attack 75e9 | kiliac | 08:5a1e |
| 69 | Dragon | water | 400 | 32 | 30 | 120 | 800 | - | Own Attack 752f, Own Attack 754e | dragon | 08:5a44 |
| 70 | Dragon | water | 600 | 30 | 60 | 80 | 2000 | - | Fire Ball Lv2, Walking Water | dragon | 08:5a6a |
| 71 | Dragon | water | 600 | 30 | 60 | 80 | 2000 | - | Fire Ball Lv2, Walking Water | dragon | 08:5a90 |
| 72 | Leonardo | wind | 350 | 22 | 38 | 62 | 500 | - | Own Attack 75ab, Water Pillar Lv3 | leonardo | 08:5ab6 |
| 73 | Shilf | wind | 1400 | 39 | 100 | 90 | 2800 | - | Own Attack 7627, Own Attack 7646 | shilf | 08:5adc |
| 74 | Dragon | water | 1500 | 43 | 80 | 200 | 4000 | - | Own Attack 758c, Own Attack 756d | dragon | 08:5b02 |
| 75 | Mammon | earth | 2500 | 66 | 100 | 150 | 0 | - | Own Attack 76a3 | mammon | 08:5b28 |
| 76 | Mammon | earth | 250 | 0 | 0 | 0 | 0 | - | Own Attack 7665 | mammon | 08:5b4e |
| 77 | Mammon | earth | 250 | 0 | 0 | 0 | 0 | - | Own Attack 7665 | mammon | 08:5b74 |
| 78 | Solvaring | earth | 150 | 15 | 13 | 17 | 100 | - | Rolling Rock Lv2, Own Attack 76c2 | random chaser | 08:5b9a |
| 79 | Zelse | wind | 580 | 35 | 30 | 160 | 1200 | - | Wind Cutter Lv2, Own Attack 7700 | random chaser | 08:5bc0 |
| 80 | Nepty | water | 700 | 18 | 35 | 160 | 1600 | - | Ice Knife, Own Attack 76e1 | random chaser | 08:5be6 |
| 81 | Fargo | fire | 1000 | 38 | 70 | 100 | 3600 | - | Magma Ball, Own Attack 771f | random chaser | 08:5c0c |
| 82 | Beigis | fire | 1800 | 37 | 100 | 70 | 7000 | - | Own Attack 773e, Own Attack 775d | random turret | 08:5c32 |
| 83 | Lavaar | earth | 900 | 30 | 60 | 80 | 1000 | - | Fire Ball Lv3, Own Attack 777c | random turret | 08:5c58 |
| 84 | Lavaar | earth | 1500 | 25 | 100 | 80 | 4000 | - | Ice Knife, Own Attack 779b | random turret | 08:5c7e |
| 85 | Guilty | fire | 1200 | 39 | 70 | 70 | 5000 | - | Own Attack 77ba, Own Attack 77d9 | random chaser | 08:5ca4 |

<!-- end -->

## Who lives where

<!-- generated:areas -->

| Area | Places (maps) | Monsters |
|---|---|---|
| 00 | The road to Dondoran (26) | Hell Hound, Man Eater, Big Mouth, Were Hare, Parassault, Bumbershoot |
| 01 | Connor Forest (57, 54, 55, 56) | Frog Knight, Kobold, Marionasty, Bat, Man Trap |
| 02 | Dondoran Flats (59) | Frog King, Death Hugger, Mad Doll, Hot Lips, Apophis, Goblin, Frog Knight |
| 03 | West Carmagh (62) | Merrow, Ork Jr., Gremlin, Ghost Hound, Skeleton, Wolf Goat, Were Hare |
| 04 | Windward Forest (80, 81, 82, 83, 84, 85, 86, 87, 88) | Arachnoid, Giant Ant, Jack-O'-Lantern, Sprite, Ork, Treant |
| 05 | Cull Hazard (120, 121) | Skele Bat, Blood Jell, Scare Crow, Wyvern, Lamia |
| 06 | Blue Cave (180) | Multi Optics, Scorpion, Crowler, Mimic, Skele Bat |
| 07 | Isle of Skye (136) | Pixie, Giant Ant, Grangach, Thunder Jell |
| 08 | East Limelin (159) | Fish Man, Cryshell, Blood Jell, Scare Crow, Cockatrice, Caterpillar, Wyvern |
| 09 | Baragoon Tunnel (122, 123, 124) | Will-O'-Wisp, Giant Ant, Ghost, Sprite, Dark Goblin |
| 0a | Dindom Dries (162) | Blue Man, Sand Man, Nightmare, Magma Fish, Were Cat |
| 0b | Boil Hole (125) | Flamed Mane, Magma Fish, Nightmare, Rocky, Red Wyvern, Ghost Stalker |
| 0c | Baragoon Moor (165) | Ogre, Rocky, White Rose Knight, Red Rose Knight |
| 0d | Brannoch Castle (127, 128, 126) | Gloom Wing, Winged Sunfish, White Rose Knight, Red Rose Knight, Rocky, Ogre |
| 0e | World of Mammon (184, 185, 186, 187, 188, 190, 192, 193, 194) | Pin Head, Spriggan, Pale Rider, Judgment |

<!-- end -->
