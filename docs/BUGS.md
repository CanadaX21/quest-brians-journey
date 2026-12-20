# Bugs in the original game

[Documentation](README.md) · The original game

Mistakes in the game's code and data, with their addresses and, where it is clear, their reason.

**Where to find the rest.** [SECRETS.md](SECRETS.md) says in plain words what they mean for a player,
[LEFTOVERS.md](LEFTOVERS.md) lists what the game never uses.

**How it is known.** The last column says it. *Tested*: the effect was seen in an emulator. *Data*: it follows from the
ROM's tables. *Code*: read from the program, and not tried.

**On this page:** [The list](#the-list) · [Odd, but perhaps on purpose](#odd-but-perhaps-on-purpose) · [Harmless ones in
the code](#harmless-ones-in-the-code)

## The list

| No. | What happens | Where | Why | Known from |
|---|---|---|---|---|
| 1 | **Power Staff, Spirit Armor and Evade at Lv1 leave the stat lower than before** when they wear off, until the battle ends (attack 180 → 225 → 169) | 04:4a8a | The 25% version is undone by taking away a quarter of the *raised* value. It should be a fifth | Tested |
| 2 | **Ending the Lv2 versions with Invalidity leaves the stat higher** (180 → 270 → 203) | 10:6998 | It sets every timer to 1, which clears bit 7. The undo code then thinks it was the 25% version | Tested |
| 3 | **Exit 3 of map 165** (the back door of Brannoch Castle) never works as a door | 00:1156, called from 00:105f | When an event marker does not start its event, the routine returns with HL changed. The other three tiles under Brian are then read from the wrong place | Tested, also with the marker removed |
| 4 | **Song 91 plays without its bass** | 00:1206 | To see whether a channel exists, the loader checks only the low byte of its address. This track is at 02:5100 | Tested, also with a fixed copy ([Sound](AUDIO.md#a-missing-bass-line)) |
| 5 | **The spirit on map 11 has no entry in the spirit table** (03:6488). It works anyway | 00:1394 | The map's pointer is 0, so its number is read from 00:0000 (`c3`). Its flag lands on c418, which nothing else is known to use | Tested |
| 6 | **Two spirits share number 16**: map 86, and maps 99 and 100. Taking one removes the other | 03:6488 | Same number in both lists | Data |
| 7 | **Travel spells cost MP even where they cannot work** | 10:4bf4 | The MP is taken before the kind of map is checked | Tested |
| 8 | **Spaces are missing in dialogue** ("doinghere") | Text in banks 14-17 | A full line of 18 letters wraps by itself, and the writers did not leave a space | Data |
| 9 | **The Hell Hound asks for 54 tiles but has 52** | 08:5006 + 2 x 38 | Wrong count in its record | Data |
| 10 | **Map 196 uses two tiles that are not in its set**, and map 194 is full of markers for a character that does not exist | 03:428a | Wrong data. Neither is noticeable | Data |
| 11 | **Compression never wears off**, and casting it again halves the attack again | 04:4b05 | When the timer ends it is set to `ff`, and nothing restores the attack or the size | Tested: 100, 50, 25 |
| 12 | **Evade together with Wind Walk leaves agility even lower** (100 → 75) | 04:4bbb | When Wind Walk ends it resets agility, which wipes out Evade's bonus. Evade still takes its share away later | Tested |
| 13 | **Extinction shows "512"** although it does no damage | 0f:5217 | It shares the code that shows damage, with two leftover values as the number | Tested |
| 14 | **A spell that exactly equals the defence does nothing** | 0f:55ec | Only a result below zero is raised to 1 | Tested |
| 15 | **The first monster of a group never gives its item** | 0f:56d2 | Two random values in a row are linked, and the first one decided that there is an item at all | Tested |
| 16 | **Rock Lv3 ends the turn twice.** Your walking counts double for agility. When a monster casts it, the next monster loses its turn | 10:515e, 10:5115 | The turn is ended when the rock is thrown, and again when it breaks | Tested |
| 17 | **The first Fire Ball, Homing Arrow or Wind Cutter always starts to the left**, so a single Fire Ball is lost near the left edge | 00:035d | The starting direction depends only on its number | Tested |
| 18 | **Even the "certain" lottery prize can fail**, 1 time in 256 | 11:5f66 | The division gives a remainder when the counter is 0 | Tested |
| 19 | **Vibrato cannot be switched on or off**, and one instrument wobbles by accident | 01:479c | The code tests the wrong register | Tested |
| 20 | **A save slot full of zeros counts as valid** | 00:3bf7 | The sum of zeros is zero | Tested |
| 21 | **Zelse's leaves can pass through Brian** | 11:571b | Only Brian's two edges are checked, and a leaf is narrower than he is | Code |

## Odd, but perhaps on purpose

- **Confusion pays more MP than the HP you lose** when an attack hits several times: each hit adds the running total.
  Four hits of 1 gave 10 MP [tested].
- **Restriction stops the target's other effects from running down** [tested].
- **Every kill pays the experience of the whole group** (0f:5600 loops over all monsters in memory), so a group of three
  pays nine times one of them.
- **Several levels in one battle give one element level** (c585 only records that a level was gained).
- **Lavaar's own attacks have power 1**, but hit on every frame they touch you.
- **The random number's lowest bit just alternates**, and values taken in a row are linked
  ([Architecture](ARCHITECTURE.md#random-numbers)).
- **Walking against a person brings the next battle closer; walking against a wall does not** (00:1282).

## Harmless ones in the code

- The glide command of the story scripts checks only the first character to see whether all have arrived (05:4348). In
  every scene the first one is also the last to arrive.
- Guilty's flames start at a distance that is never set (11:5282), and the dissolve effect runs two bytes too far
  (7f:4872).
- If a map ever had nine different looks, the game would restart (00:0a6b). No map has more than five.
