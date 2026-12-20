# Spells

[Documentation](README.md) · World and combat data

The game has 60 spells in four elements. This page lists them with the presses and levels they need, and says who a
spell goes for, how each one moves, what it hits, and what its record holds.

**Where to find the rest.** [BATTLE.md](BATTLE.md) has the damage formula and the rules for hits,
[MONSTERS.md](MONSTERS.md) the monsters that cast, and [research/QUEST64.md](research/QUEST64.md) the same spells in
*Quest 64*.

**How it is known.** Read from the code and the records. The cost, the levels and the effect of every battle spell, and
the path of every damage spell, were also tested in the running game.

**On this page:** [Casting a spell](#casting-a-spell) · [Fire](#fire) · [Wind](#wind) · [Water](#water) ·
[Earth](#earth) · [Who a spell goes for](#who-a-spell-goes-for) · [How each damage spell
moves](#how-each-damage-spell-moves) · [The record](#the-record)

## Casting a spell

In the spell menu you press up for **fire**, right for **wind**, down for **water** and left for **earth**, one to three
times (10:4d2a). The order matters: the first press decides the spell's family. Each press costs **1 MP** (10:4bf4).

Every sequence has its own place in an 84-entry table (10:6ccd), which points to 60 spells of 31 bytes each. You also
need the element levels shown. For every spell, the elements you press are exactly the ones that need a level.

"Count" is how many projectiles or targets the spell has. Damage spells show their power, which goes into [the damage
formula](BATTLE.md#the-course-of-a-battle).

## Fire

| Spell | Presses | MP | Levels needed | Count | Effect |
|---|---|---|---|---|---|
| Fire Ball Lv1 | fire | 1 | fire 1 | 1 | damage, power 20 |
| Fire Ball Lv2 | fire + fire | 2 | fire 4 | 2 | damage, power 16 |
| Fire Ball Lv3 | fire + fire + fire | 3 | fire 16 | 3 | damage, power 14 |
| Homing Arrow Lv1 | fire + wind | 2 | fire 5, wind 5 | 3 | damage, power 14 |
| Homing Arrow Lv2 | fire + wind + wind | 3 | fire 14, wind 14 | 6 | damage, power 12 |
| Hot Steam Lv1 | fire + water | 2 | fire 7, water 6 | 5 | damage, power 32 |
| Hot Steam Lv2 | fire + water + water | 3 | fire 22, water 22 | 8 | damage, power 35 |
| Power Staff Lv1 | fire + earth | 2 | fire 4, earth 3 | 1 | raises your attack by 25% for 4-11 turns |
| Power Staff Lv2 | fire + earth + earth | 3 | fire 11, earth 11 | 1 | raises your attack by 50% for 4-11 turns |
| Vampire's Touch | fire + water + earth<br>fire + earth + water | 3 | fire 11, water 10, earth 11 | 1 | heals you by 1/8 of the damage of your staff hits, at least 1, for 8-15 turns |
| Fire Bomb | fire + fire + earth<br>fire + earth + fire | 3 | fire 15, earth 15 | 1 | damage, power 35 |
| Extinction | fire + wind + water<br>fire + water + wind | 3 | fire 15, wind 13, water 13 | 1 | defeats the target at once (1 in 8) |
| Magma Ball | fire + wind + earth<br>fire + earth + wind | 3 | fire 12, wind 12, earth 12 | 1 | damage, power 28 (hits every enemy) |
| Compression | fire + fire + wind<br>fire + wind + fire | 3 | fire 10, wind 9 | 1 | shrinks the target and halves its attack for the rest of the battle (1 in 8) |
| Fire Pillar | fire + fire + water<br>fire + water + fire | 3 | fire 12, water 12 | 1 | damage, power 42 |

## Wind

| Spell | Presses | MP | Levels needed | Count | Effect |
|---|---|---|---|---|---|
| Wind Cutter Lv1 | wind | 1 | wind 1 | 1 | damage, power 10 |
| Wind Cutter Lv2 | wind + wind | 2 | wind 4 | 4 | damage, power 8 |
| Wind Cutter Lv3 | wind + wind + wind | 3 | wind 12 | 8 | damage, power 5 |
| Restriction Lv1 | wind + fire | 2 | fire 3, wind 3 | 1 | stops the target moving or acting for 2-5 turns (1 in 2) |
| Restriction Lv2 | wind + fire + fire | 3 | fire 8, wind 8 | all | stops the target moving or acting for 2-5 turns (1 in 2) |
| Evade Lv1 | wind + water | 2 | wind 4, water 4 | 1 | raises your agility by 25% for 4-11 turns (7 in 8) |
| Evade Lv2 | wind + water + water | 3 | wind 12, water 12 | 1 | raises your agility by 50% for 4-11 turns (7 in 8) |
| Silence Lv1 | wind + earth | 2 | wind 5, earth 5 | 1 | stops the target casting for 2-5 turns (3 in 4) |
| Silence Lv2 | wind + earth + earth | 3 | wind 21, earth 21 | all | stops the target casting for 2-5 turns (3 in 4) |
| Large Cutter | wind + fire + wind<br>wind + wind + fire | 3 | fire 6, wind 7 | 1 | damage, power 42 |
| Wind Bomb | wind + wind + water<br>wind + water + wind | 3 | wind 10, water 10 | 12 | damage, power 20 |
| Wind Walk | wind + water + earth<br>wind + earth + water | 3 | wind 13, water 12, earth 12 | 1 | lets you move as far as you like for 3-6 turns (3 in 4) |
| Slow Enemy | wind + fire + earth<br>wind + earth + fire | 3 | fire 11, wind 11, earth 10 | 1 | halves the target's agility for 4-11 turns (7 in 8) |
| Cyclone | wind + wind + earth<br>wind + earth + wind | 3 | wind 14, earth 14 | 1 | damage, power 35 |
| Ultimate Wind | wind + fire + water<br>wind + water + fire | 3 | fire 16, wind 16, water 16 | all | damage, power 28 (always hits its target) |

## Water

| Spell | Presses | MP | Levels needed | Count | Effect |
|---|---|---|---|---|---|
| Water Pillar Lv1 | water | 1 | water 1 | 1 | damage, power 33 |
| Water Pillar Lv2 | water + water | 2 | water 4 | 1 | damage, power 36 |
| Water Pillar Lv3 | water + water + water | 3 | water 13 | 1 | damage, power 39 |
| Soul Searcher Lv1 | water + fire | 2 | fire 5, water 5 | 1 | shows the target's HP, attack, defence, agility and element for 8-15 turns (3 in 4) |
| Soul Searcher Lv2 | water + fire + fire | 3 | fire 16, water 17 | all | shows the target's HP, attack, defence, agility and element for 8-15 turns (3 in 4) |
| Healing Lv1 | water + earth | 2 | water 4, earth 3 | 1 | restores 1/4 of your maximum HP, plus 0-7 |
| Healing Lv2 | water + earth + earth | 3 | water 13, earth 12 | 1 | restores 1/2 of your maximum HP, plus 0-7 |
| Exit | water + wind | 2 | wind 9, water 10 | 1 | in a dungeon, takes you back to where you came in |
| Return | water + wind + wind | 3 | wind 12, water 12 | 1 | on the field, takes you back to where you last left a town |
| Escape | water + wind + earth<br>water + earth + wind | 3 | wind 8, water 8, earth 7 | 1 | ends the battle (not scripted ones) (1 in 2) |
| Ice Knife | water + wind + water<br>water + water + wind | 3 | wind 8, water 9 | 1 | damage, power 55 (always hits its target) |
| Ice Wall | water + water + earth<br>water + earth + water | 3 | water 8, earth 7 | 1 | damage, power 28 (hits every enemy) |
| Invalidity | water + fire + wind<br>water + wind + fire | 3 | fire 15, wind 15, water 16 | 1 | ends every timed effect on you (3 in 4) |
| Walking Water | water + fire + water<br>water + water + fire | 3 | fire 17, water 18 | 1 | damage, power 25 |
| Drain Magic | water + fire + earth<br>water + earth + fire | 3 | fire 13, water 14, earth 13 | 1 | restores MP equal to 1/8 of the target's HP; the target is not hurt (7 in 8) |

## Earth

| Spell | Presses | MP | Levels needed | Count | Effect |
|---|---|---|---|---|---|
| Rock Lv1 | earth | 1 | earth 1 | 1 | damage, power 35 |
| Rock Lv2 | earth + earth | 2 | earth 4 | 1 | damage, power 40 |
| Rock Lv3 | earth + earth + earth | 3 | earth 16 | 1 | damage, power 45 |
| Rolling Rock Lv1 | earth + fire | 2 | fire 5, earth 5 | 2 | damage, power 30 |
| Rolling Rock Lv2 | earth + fire + fire | 3 | fire 19, earth 20 | 3 | damage, power 32 |
| Weakness Lv1 | earth + wind | 2 | wind 6, earth 7 | 1 | lowers the target's defence by 25% for 4-11 turns (3 in 4) |
| Weakness Lv2 | earth + wind + water<br>earth + water + wind | 3 | wind 10, water 10, earth 11 | 1 | lowers the target's defence by 50% for 4-11 turns (3 in 4) |
| Spirit Armor Lv1 | earth + water | 2 | water 3, earth 4 | 1 | raises your defence by 25% for 4-11 turns (7 in 8) |
| Spirit Armor Lv2 | earth + water + water | 3 | water 10, earth 11 | 1 | raises your defence by 50% for 4-11 turns (7 in 8) |
| Avalanche | earth + fire + earth<br>earth + earth + fire | 3 | fire 12, earth 12 | 6 | damage, power 25 |
| Rock Shower | earth + wind + earth<br>earth + earth + wind | 3 | wind 17, earth 17 | 12 | damage, power 28 (hits every enemy) |
| Magnet Rock | earth + water + earth<br>earth + earth + water | 3 | water 9, earth 10 | 2 | damage, power 52 (always hits its target) |
| Confusion | earth + fire + water<br>earth + water + fire | 3 | fire 9, water 9, earth 9 | 1 | damage you take is added to your MP for 5-12 turns (3 in 4) |
| Magic Barrier | earth + fire + wind<br>earth + wind + fire | 3 | fire 12, wind 12, earth 12 | 1 | blocks enemy spells for 2-5 turns (1 in 4) |
| Weaken All | earth + wind + wind | 3 | wind 21, earth 22 | all | lowers the defence of every target by 25% for 2-5 turns (3 in 4) |

- Every press is checked on its own (10:4da5). If your levels are too low for the spell so far, the game refuses that
  press. This matters for two spells: **Escape** and **Ice Knife** also pass through exit (water + wind), which needs 9
  wind and 10 water. With lower levels, use the order that ends in wind: water + earth + wind, and water + water + wind.
- Monsters use many of the same records for their attacks (`attack_1` and `attack_2` in `data/monsters.csv`).
- Timed effects count down on the turns of whoever has them (04:4aa0).

**A bug: the Lv1 versions of Power Staff, Spirit Armor and Evade leave you weaker.** They raise the stat by a quarter,
but when they end the game takes away a quarter of the *raised* value (04:4a8a), which is more than it added. The loss
lasts until the battle ends, and casting again makes it worse. The Silver Amulet works like Spirit Armor Lv1, so it
should have the same problem. The Lv2 versions end correctly.

| Attack of 180 | While it lasts | After it ends | Cast a second time | After that ends |
|---|---|---|---|---|
| Power Staff Lv1 | 225 | 169 | 211 | 159 |
| Power Staff Lv2 | 270 | 180 | 270 | 180 |
| Power Staff Lv2, ended early with Invalidity | 270 | 203 | 304 | 228 |

The last row is a second bug, this time in your favour: Invalidity makes the game forget it was the Lv2 version
(10:6998), so it takes away too little and you keep the rest for that battle. Defence and agility behave the same way.

## Who a spell goes for

There is no choice of target (10:4e5b). Projectiles are given to the living monsters in order, one each, starting again
when there are more projectiles than monsters. So a single Fire Ball always goes for the first monster, and with two
monsters Fire Ball Lv3 gives two to the first and one to the second. Slow Enemy, Weakness and Compression look for a
monster that does not have the effect yet (10:4661).

## How each damage spell moves

Watched frame by frame in an emulator (`tests/test_paths.py spells`). Speed is in pixels per frame.

| Spell | Speed | Path | Hits |
|---|---|---|---|
| Fire Ball | 5 | Flies at its target and aims again every 4 frames. The first one always starts to the left, so near the left edge of the screen Fire Ball Lv1 is lost. Reaches about 100 pixels | on contact |
| Homing Arrow | 6 | The same, aiming every 2 frames. Reaches the whole screen | on contact |
| Wind Cutter | 8 | Like Homing Arrow, faster | on contact |
| Hot Steam | - | Clouds around you, 16 pixels away: Lv1 above and to the sides, Lv2 all around | one frame each, at most 2 (Lv1) or 3 (Lv2) hits on one monster |
| Water Pillar, Fire Pillar | - | Stands right in front of you | on its first frame only |
| Fire Bomb | 1 | Thrown in a short arc, explodes after 36 frames | once, in a box of 64 x 32 in front of you |
| Cyclone | 4 | Straight through the place where the target was | everything it touches |
| Large Cutter | 8 | Straight ahead, 64 pixels high | everything it touches, once |
| Wind Bomb | 2 | 12 blasts of 30 pixels, round and round, beginning left | on contact, at most 4 on one monster; most above you and to your left |
| Ultimate Wind, Ice Knife, Magnet Rock | - | On the target itself | always, once |
| Rock Lv1-3 | 2 | Held over your head, then thrown 32 pixels forward | once, where it lands. A small monster right against you can be missed |
| Rock Shower, Magma Ball, Ice Wall | - | Covers the screen | every monster, once |
| Avalanche | 1-3 | 18 rocks fall **around you**, not around the target | each where it lands. 5 to 7 hits from close up, 1 to 3 from 48 pixels, none from 80 |
| Rolling Rock | 4 | Comes in at the edge of the screen behind you. Lv1 covers the upper two thirds only | everything it touches |
| Walking Water | 16 every 12 frames | Jumps forward seven times | at each jump, 1 or 2 hits |

**Rock Lv3 ends your turn twice** (10:4ea8 and 10:5115). That is good for you: the distance you walked counts double for
agility [tested: 8 points instead of 4 for the same walk]. When a monster casts it, the next monster loses its turn
(only the Judgment can).

**Extinction shows "512"** over the monster although it does no damage (0f:5217). The game takes two unrelated values
for a damage number [tested].

## The record

Every spell and boss attack is a record of 31 bytes. The last 25 are copied to cb02-cb1a when it is cast.
`data/spells.csv` has the values.

| Byte | In memory | Meaning |
|---|---|---|
| 0-1 | - | Address of its name in bank 14 |
| 2-5 | - | Levels needed: fire, wind, water, earth |
| 6 | cb02 | Element |
| 7 | cb03 | Where it works: 0 battle, 1 map, 2 both |
| 8 | cb04 | Number of projectiles; ff means one for each monster |
| 9 | cb05 | Life of a projectile in frames, 0 for 256 |
| 10 | cb06 | Waiting counter: frames until it aims again, or until the next jump |
| 11 | cb07 | Speed on each axis. For Hot Steam the distance, for Walking Water the length of a jump |
| 12 | cb08 | Frames between one projectile and the next. The rocks use it as their size |
| 13 | cb09 | Odds of a status spell. Damage spells have 64 here and never read it |
| 14 | cb0a | Power, or the strength of a status spell |
| 15-16 | cb0b | Address of its routine (bank in byte 30) |
| 17, 18-19 | cb0d, cb0e | Number and address of its tiles in bank 13 |
| 20 | cb10 | Sprites for each projectile; 0 when it is drawn on the background |
| 21-22 | cb11 | Address of its animation in bank 13 |
| 23 | cb13 | Palette number |
| 24, 25 | cb14 | Width and height of the box that hits |
| 26 | cb16 | Sound |
| 27-28, 29 | cb17, cb19 | Address of its colours in bank 13; 1 if they go to the sprite palettes |
| 30 | cb1a | Bank of its routine |

A projectile in memory (20 bytes from cb32) holds: state, start delay, frames left, waiting counter, direction, number,
vertical and horizontal speed, vertical and horizontal position, then the addresses of its target, its sprite object,
its sprites and its caster.
