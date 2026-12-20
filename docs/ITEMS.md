# Items, shops and chests

[Documentation](README.md) · World and combat data

This page lists what every item does, who gives it, which chest holds it, and how the lottery works. There is no money
in the game, so there are no shops in the usual sense.

**Where to find the rest.** [WORLD.md](WORLD.md) has the same chests by place, [MONSTERS.md](MONSTERS.md) what monsters
drop, and [BATTLE.md](BATTLE.md) the rule for a drop.

**How it is known.** Counted from the ROM's tables. Every chest, giver and healer, every battle item and all six wings,
and 600 draws of the lottery were tested in the running game.

**On this page:** [Items](#items) · [Shops and inns](#shops-and-inns) · [Chests](#chests)

## Items

You can carry 20 items (list at c113). Using one removes it.

| Item | Effect |
|---|---|
| Spirit Light | restores all HP |
| Fresh Bread | restores 50 HP |
| Honey Bread | restores 100 HP |
| Healing Potion | restores 300 HP |
| Dragon's Potion | restores all MP |
| Dew Drop | restores 50 MP |
| Mint Leaves | restores 100 MP |
| Heroes Drink | restores 300 MP |
| Secret Potion | restores all HP and MP |
| Silent Flute | in battle, same as **Silence Lv2** for free: stops the target casting for 2-5 turns |
| Celine's Bell | in battle, same as **Restriction Lv2** for free: stops the target moving or acting for 2-5 turns |
| Replica | in battle, same as **Escape** for free: ends the battle (not scripted ones) |
| Giant's Shoes | in battle, same as **Wind Walk** for free: lets you move as far as you like for 3-6 turns |
| Silver Amulet | in battle, same as **Spirit Armor Lv1** for free: raises your defence by 25% for 4-11 turns |
| Golden Amulet | in battle, same as **Spirit Armor Lv2** for free: raises your defence by 50% for 4-11 turns |

Key items are separate flags from c127 on.

| Key item | Effect |
|---|---|
| White Wings | takes you to Melrode (map 206); used up |
| Yellow Wings | takes you to Dondoran (map 29); used up |
| Blue Wings | takes you to Larapool (map 90); used up |
| Green Wings | takes you to Normoon (map 67); used up |
| Red Wings | takes you to Limelin (map 101); used up |
| Black Wings | takes you to Brannoch (map 205); used up |
| Earth Orb | only for the story: the menu shows it, and nothing else reads it |
| Wind Jade | only for the story: the menu shows it, and nothing else reads it |
| Water Jewel | only for the story: the menu shows it, and nothing else reads it |
| Fire Ruby | only for the story: the menu shows it, and nothing else reads it |
| Eletale Book | only for the story: the menu shows it, and nothing else reads it |
| Dark Gaol Key | only for the story: the menu shows it, and nothing else reads it |
| Warrior's Badge | random battles come half as often |
| Warrior's Staff | attack x 1.5 |
| Warrior's Cape | defence x 1.5 |
| Orchestra | sound mode: play any tune |

- The six battle items (Silent Flute to Golden Amulet) are used up the moment you choose them, before the game tries
  their effect (18:6022). In a story battle a replica would be lost for nothing.
- A healing item is refused, and kept, when HP or MP is already full.
- Wings only work in towns and on field maps (06:448c).

## Shops and inns

**There is no money in this game.** Instead:

Town names below come from following the exits, as the game has no map names.

- **Item givers** hand you one item for free, but only if you have none of that item (text code `f6`, then `f5`).

  | Who | Map | Gives |
  |---|---|---|
  | Ingram | 1 (Melrode) | White Wings |
  | Pat | 13 | Fresh Bread |
  | Thom | 36 (Dondoran) | Yellow Wings |
  | Maggie | 37 (Dondoran) | Fresh Bread |
  | Mable | 37 (Dondoran) | Dew Drop |
  | Hector | 69 (Normoon) | Honey Bread |
  | Anette | 79 (Normoon) | Green Wings |
  | Galita | 95 (Larapool) | Mint Leaves |
  | Jiryo | 97 (Larapool) | Blue Wings |
  | Ring | 115 (Limelin) | Red Wings |
  | Rhett | 116 (Limelin) | Heroes Drink |
  | Tom | 177 (Brannoch) | Black Wings |
  | Morris | 178 (Brannoch) | Heroes Drink |

- **Inns and healers** restore all HP and MP for free, as often as you like (text code `f3`).

  | Who | Map |
  |---|---|
  | Agnes | 8 (Melrode) |
  | Gilbert | 38 (Dondoran) |
  | Teruma | 60 |
  | Efna | 64 |
  | Dorothy | 66 |
  | Rysha | 77 (Normoon) |
  | Alexandir | 95 (Larapool) |
  | Canny | 113 (Limelin) |
  | Borden | 133 |
  | Sabastian | 160 |
  | Gelson | 163 |
  | Bation | 166 |
  | Edward | 169 |
  | Stewart | 175 (Brannoch) |

- **The lottery in Limelin** (map 112) takes spirit gemstones, which come from chests and monsters. You choose the prize
  first; better prizes cost more and are less likely (11:5d1a, tables at 11:611f, 11:6129 and 11:6133).

  | Prize | Gemstones | Chance |
  |---|---|---|
  | Mint Leaves | 1 | 1 in 1 |
  | Healing Potion | 2 | 1 in 2 |
  | Heroes Drink | 3 | 1 in 3 |
  | Spirit Light | 4 | 1 in 4 |
  | Dragon's Potion | 5 | 1 in 5 |
  | Secret Potion | 6 | 1 in 6 |
  | Warrior's Cape | 7 | 1 in 7 |
  | Warrior's Staff | 8 | 1 in 8 |
  | Warrior's Badge | 9 | 1 in 9 |
  | Orchestra | 10 | 1 in 10 |

  After you enter, the result comes by pigeon once you have walked 255 tiles on field maps (11:59c9). Towns, houses and
  caves do not count. **The draw happens when the pigeon lands**, not when you enter (11:5b61), so if you save shortly
  before it arrives, you can load and try again. You lose automatically if you chose a normal item and carry 20 items,
  or if you chose a key item you already own. Prizes are collected from the mailbox on map 15, and wait there until you
  have room.

  The draw uses a counter that goes up once per pass of the main loop (d522), not the random routine: you win if it can
  be divided by the prize's number. **A bug:** when the counter is exactly 0 you always lose (11:5f66), so even the
  first prize fails 1 time in 256. **Tested** with 60 draws for each prize: all 600 followed this rule, and every prize
  came out of the mailbox.

## Chests

75 different chests. Each has its own number, so it stays open (flags at c255). Some maps have more than one version,
and a chest can then appear in each of them. Only one changes: number 11 in Connor Forest holds spirit gemstones until
you beat Solvaring, and a Dew Drop after.

| Map | Position (tiles) | Contents |
|---|---|---|
| 7 (Melrode) | 20, 15 | Fresh Bread |
| 13 | 3, 13 | Honey Bread |
| 24 | 19, 9 | Dew Drop |
| 25 | 10, 14 | spirit gemstones |
| 25 | 20, 14 | Dew Drop |
| 44 (Dondoran) | 7, 18 | Dew Drop |
| 44 (Dondoran) | 21, 18 | Dew Drop |
| 44 (Dondoran) | 23, 18 | spirit gemstones |
| 45 (Dondoran) | 18, 12 | Fresh Bread |
| 45 (Dondoran) | 20, 12 | Fresh Bread |
| 45 (Dondoran) | 22, 12 | Dew Drop |
| 51 (Dondoran) | 9, 10 | Healing Potion |
| 51 (Dondoran) | 17, 10 | Replica |
| 51 (Dondoran) | 21, 10 | Heroes Drink |
| 52 | 21, 4 | Honey Bread |
| 52 | 26, 4 | Replica |
| 55, 56 | 6, 39 | Dew Drop / spirit gemstones |
| 58 | 20, 17 | Replica |
| 71 (Normoon) | 11, 18 | spirit gemstones |
| 71 (Normoon) | 19, 12 | Heroes Drink |
| 72 (Normoon) | 11, 18 | Fresh Bread |
| 73 (Normoon) | 19, 12 | Fresh Bread |
| 83 | 24, 17 | Healing Potion |
| 89 | 9, 14 | spirit gemstones |
| 98 | 20, 13 | Silver Amulet |
| 107 (Limelin) | 8, 19 | Healing Potion |
| 107 (Limelin) | 12, 19 | Mint Leaves |
| 108 (Limelin) | 21, 9 | Honey Bread |
| 120, 204 | 41, 6 | Healing Potion |
| 120, 204 | 65, 56 | Heroes Drink |
| 120, 204 | 92, 91 | Honey Bread |
| 120, 204 | 24, 52 | spirit gemstones |
| 120, 204 | 49, 34 | Silent Flute |
| 122 | 3, 120 | Healing Potion |
| 122 | 41, 83 | Dew Drop |
| 122 | 24, 20 | spirit gemstones |
| 123 | 4, 29 | Replica |
| 124 | 22, 112 | Dew Drop |
| 124 | 38, 70 | Silver Amulet |
| 124 | 16, 25 | Healing Potion |
| 125 | 91, 73 | Dragon's Potion |
| 125 | 68, 81 | Healing Potion |
| 125 | 90, 44 | Giant's Shoes |
| 125 | 7, 8 | Replica |
| 125 | 100, 39 | Dragon's Potion |
| 127 | 19, 22 | Dragon's Potion |
| 127 | 21, 22 | Mint Leaves |
| 127 | 23, 22 | Healing Potion |
| 133 | 6, 9 | spirit gemstones |
| 143 | 14, 15 | spirit gemstones |
| 143 | 16, 15 | Dragon's Potion |
| 143 | 18, 13 | Celine's Bell |
| 143 | 18, 11 | Spirit Light |
| 143 | 16, 9 | Replica |
| 143 | 14, 9 | Healing Potion |
| 143 | 12, 11 | Giant's Shoes |
| 143 | 12, 13 | spirit gemstones |
| 144 | 15, 8 | Golden Amulet |
| 151 (Limelin) | 16, 9 | Healing Potion |
| 151 (Limelin) | 21, 12 | Giant's Shoes |
| 151 (Limelin) | 9, 17 | spirit gemstones |
| 164 | 20, 17 | Giant's Shoes |
| 167 | 3, 13 | Spirit Light |
| 167 | 3, 15 | Silver Amulet |
| 167 | 12, 15 | Giant's Shoes |
| 167 | 18, 15 | Dragon's Potion |
| 167 | 27, 13 | spirit gemstones |
| 167 | 27, 15 | Celine's Bell |
| 168 | 9, 22 | Heroes Drink |
| 180 | 66, 120 | spirit gemstones |
| 180 | 73, 120 | Healing Potion |
| 180 | 114, 95 | Heroes Drink |
| 180 | 12, 63 | Healing Potion |
| 180 | 53, 20 | Mint Leaves |
| 199 | 14, 10 | spirit gemstones |
