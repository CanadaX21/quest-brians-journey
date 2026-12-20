# Battles

[Documentation](README.md) · Gameplay

Brian meets monsters on a screen of its own. He and they take turns, and on each turn one side walks a short way and
then acts. This page says how a battle starts and runs, how damage, experience and growth are worked out, what a fighter
looks like in memory, and how a battlefield is stored.

**Where to find the rest.** [RULES.md](RULES.md) has the same in plain words. [MONSTERS.md](MONSTERS.md) has the
monsters and how they choose, [SPELLS.md](SPELLS.md) the spells, and [BUGS.md](BUGS.md) what goes wrong.

**How it is known.** Read from the code, with the address given. [tested] marks a rule that was also checked in the
running game ([METHODOLOGY.md](METHODOLOGY.md#what-was-tested)).

**On this page:** [The course of a battle](#the-course-of-a-battle) · [Turns](#turns) · [Do attacks
miss?](#do-attacks-miss) · [Growth](#growth) · [A fighter in memory](#a-fighter-in-memory) · [The
battlefield](#the-battlefield)

## The course of a battle

**When they start.** On maps with random battles, a counter of 28-43 runs down as you walk (00:1292). The Warrior's
Badge doubles it. The game then picks one of the area's 8 monster groups (08:4615). `data/battle_groups.csv` lists them
all.

**Damage** (0f:5469, 0f:5529). A hit with the staff or a monster's body always does at least 1. So does a spell that is
weaker than the defence, but **a spell whose damage equals the defence exactly does nothing at all** (0f:55ec; tested,
69 times out of 69).

| Attack | Damage before defence |
|---|---|
| Brian's staff, or a monster's physical hit | attack |
| Brian's spells | element level x power / 10 + element level x 2 + 0-3 |
| Monster spells | monster's attack x power / 20 + 0-3 |

- Against a monster of the opposite element, Brian's spells do 25% more. Against the same element they do half.
  Opposites are fire/water and wind/earth (table at 0f:4000).
- The target's defence is then subtracted.
- The Warrior's Staff multiplies attack by 1.5 (04:6a79), and the Warrior's Cape does the same for defence (04:6a5b).

**Rewards come with every kill, not at the end.** Each time a monster falls, you get the experience of the *whole
group*, including monsters still standing (0f:5600). Beating all of a group of three therefore pays three times the
group's total.

**Items.** After each kill there is a 1 in 4 chance of an item (0f:56c6). It is not the beaten monster's item: the game
picks a monster of the group at random. But two random values in a row are always linked
([Architecture](ARCHITECTURE.md#random-numbers)), so **the first monster of a group never gives its item**. With two
monsters it is always the second's, with three the second's or third's [tested: 0 of 81 items came from the first]. Once
you gain a level in a battle, no later kill in it gives an item. An item you won before that is kept, but the game does
not tell you.

**Story battles that pay nothing:** Kiliac, Leonardo, Lavaar's form with 900 HP (both times), and Mammon (0f:5287,
0f:5346). Their records do hold experience.

**Running away.** Walk to the edge of the screen and a small ESC sign appears over Brian. Press A and you leave the
battle (04:6c6b, 00:1ba3). It costs nothing and always works, except in the story battles, which have it switched off
(second byte of the group's record, the `can_run` column in `data/battle_groups.csv`). The Escape spell worked about
half the time, and never in story battles.

<a id="immunity"></a>**Immunity.** Byte 10 of a monster's record has one bit per status spell: Restriction, Silence,
Slow Enemy, Weakness, Compression, Escape, Extinction. Every monster has either none or all of them, and the ones with
all are the story battles.

**Chances** on these pages assume that every random value is equally likely.
[Architecture](ARCHITECTURE.md#random-numbers) explains the generator.

## Turns

- Monsters are sorted by agility, fastest first, when the battle starts (08:42ea). Slow Enemy and Evade change how far
  someone walks, never this order. **One monster acts after each of Brian's turns**, going down that list and starting
  again, so more monsters does not mean more attacks per turn.
- Brian goes first unless the fastest monster has more agility than he does (04:6a8d).
- Brian and the monsters can walk agility / 12 tiles of 8 pixels in a turn, at least 1 and at most 20 (08:43bd).
- **Silence** lets a monster walk but takes away its attack, even a physical hit. **Restriction** makes it lose the
  whole turn, and its other effects do not run down meanwhile [tested].
- Effects count down at the start of a fighter's own turn, before it acts. So Silence, Power Staff, Vampire's Touch and
  Wind Walk help for one turn less than their timer says.
- **The dragon and Mammon count as one monster** (04:6ae2, tested). The game shows five and three parts, but only the
  first has HP that matters, and only it acts.

## Do attacks miss?

Attacks that do damage have no dice roll for hitting, and agility does not help you dodge. (Status spells do roll; see
their tables.) What matters is where you stand:

- **You can walk while a spell flies.** A monster's turn ends the moment it casts, so Brian can already move (10:4ef1;
  tested with 12 spells). He cannot attack until it is over. It only helps against attacks that do not follow you, such
  as Walking Water or Shilf's discs. Fire Ball, Homing Arrow and Wind Cutter aim again on the way. Ice Knife, Ultimate
  Wind, Rock Shower, Magnet Rock and Silence hold him still, and Magma Ball, Ice Wall and Restriction stop the whole
  battle.
- **Most spells hurt only what they touch** (10:4fd5). Pillars, Hot Steam, Fire Bomb, the rocks and Avalanche check this
  on a single frame. The rest of the time they are only a picture.
- **Magma Ball, Rock Shower and Ice Wall** hit every enemy, wherever they are (10:4627).
- **Ice Knife, Ultimate Wind and Magnet Rock** always hit the targets they pick.
- After a hit the same target cannot be touched by a spell for 16 frames (0f:51c2). Spells that last longer can hit
  several times, so your position matters even for the same spell. Wind Bomb, for example, hit one large enemy 4 times
  from close beside or below it, 2 times from further below, once from above and not at all from far away.

## Growth

| Stat | Starts at | How it grows | Limit |
|---|---|---|---|
| Max HP | 50 | +10 points for every physical hit, whether you land it or take it; every 100 points is +1 (0f:4f07). Spells do not count | 499 |
| Max MP | 15 | +6 points each time a spell works in battle, see below; every 100 points is +1 (00:37c3) | 499 |
| Agility | 15 | Moving in battle: distance between where the turn starts and ends / 8, times 10 while agility is under 25, then times 2; every 100 points is +1 (00:3789) | 255 |
| Defence | 15 | +3 points for each 1/16 of max HP lost to damage; every 100 points is +1 (0f:4f2c) | 256 |
| Fire, wind, water, earth | 1 each | One level per field spirit or level gained | 50 each, 200 in total |

- The menu shows these points as the percentage next to each stat.
- **Max MP** grows per effect, not per spell: +6 for every hit that does damage, for every monster a status spell
  affects, and for healing or a spell on yourself that works. A spell that misses or fails gives nothing, and neither do
  Extinction, Compression and escape. Spells that hit many times train it fastest.
- **Attack** in battle is always the sum of the four element levels (04:6a68).
- **Experience:** the first level needs 15, rising to 6400 (table at 0f:4004). The count goes back to 0 at each level. A
  level gives you one element level of your choice and nothing else. **If you gain several levels in one battle, you
  still only get one element level.** Experience stops once the four elements add up to 200.
- **Field spirits:** 80 are hidden on the maps, each worth one element level (04:4725). `data/spirits.csv` lists them.
  The one in the hut next to the monastery has no entry in the game's own list and only works by luck (its number, `c3`,
  is the first byte of the ROM). Spirit 16 exists twice, behind the houses in Larapool and in Windward Forest (map 86).
  Taking one removes the other.
- **MP:** healers, MP items, the Drain Magic and Confusion spells, and 1 MP every time you press A in battle to use your
  staff, whether you hit (0f:54d0) or nothing is in reach (00:1b60). At the edge of the screen A means running away
  instead. No code restores it as Brian walks.

## A fighter in memory

Brian's battle data is at c5d7, and four monsters follow at c615, c653, c691 and c6cf, 62 bytes each (addresses at
00:033b). Only the dragon has a fifth part. It goes to cb32, where projectiles normally are [tested]. Up to 12
projectiles of 20 bytes are at cb32 (addresses at 00:0345).

| Byte | Meaning |
|---|---|
| 0 | 0 defeated, 1 waiting, 2 acting |
| 1-2 | Address of the monster's record |
| 3, 4 | Vertical and horizontal position |
| 5-8 | Planned walk |
| 9, a | Side it faces (1 right, 2 left) and direction of its step (0 right, 1 left, 2 up, 3 down) |
| b, c, e | Sprite palette, first tile, number of sprites |
| d | Immunities |
| f-10, 11-12 | Bank and address of the animation table |
| 13-14 | Behaviour routine |
| 15, 16 | Width and height |
| 17-18, 19-1a | Maximum HP, HP |
| 1b-1c, 1d-1e, 1f-20 | Agility, defence, attack |
| 21 | Element, 5 for Brian |
| 22-23, 24 | Experience, item |
| 25-26, 27-28 | Its two attacks |
| 29-2a, 2b | Damage number on screen, and the moment it cannot be hit again |
| 2c-2d, 2e-2f | Address of its hardware sprites, address of its sprite object |
| 30-3c | Turns left for each effect: Restriction, Silence, Slow Enemy, Weakness, Compression, Evade, Spirit Armor, Power Staff, Soul Searcher, Vampire's Touch, Wind Walk, Magic Barrier, Confusion |

In a timer, bit 7 marks the 50% version of an effect, so the game knows what to undo (04:4aa0). Raised stats are undone
by taking away 1/3 for the 50% version, which is right, and 1/4 for the 25% version, which is too much (it should be
1/5). Invalidity sets every timer to 1 and loses bit 7, so it always takes away 1/4 [tested]. [Spells](SPELLS.md) shows
what that means for the player.

**Compression is different.** When its timer ends, the game sets it to `ff` and restores nothing (04:4b05), so a
compressed monster keeps half its attack for the rest of the battle. Casting it again halves the attack again [tested:
100, 50, 25].

**Evade and Wind Walk do not mix.** When Wind Walk ends, agility goes back to normal, which also wipes out Evade's
bonus. When Evade ends, its share is taken away as well: an agility of 100 ends at 75 [tested].

## The battlefield

18 backgrounds, listed at 08:4010. Each record has 15 bytes.

| Byte | Meaning |
|---|---|
| 0-1, 2-3, 4-5, 6-7 | Addresses of its 64 tiles, layout (20 x 18), colours and palette |
| 8-11 | Limits for walking: top, left, bottom, right. Only the first two are read; the others are always 98 and a8 (08:4417) |
| 12, 13 | Where Brian starts, vertical and horizontal |
| 14 | Bank (0d or 0e) |

Before the battle the screen closes in one of three patterns, used in turn: a spiral, scattered squares, and columns
(04:4c50).
