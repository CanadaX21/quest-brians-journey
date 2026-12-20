# Characters and animation

[Documentation](README.md) · Gameplay

This page says how the game keeps the people on a map, when one of them can be spoken to, and how the one animation
format works that everything uses.

**Where to find the rest.** [WORLD.md](WORLD.md) lists who stands where, [EVENTS.md](EVENTS.md) has the commands that
move people in a scene, and [TEXT.md](TEXT.md) how what they say is found.

**How it is known.** Read from the code. [tested] marks what was also checked in the running game.

## Characters on a map

There is room for 12 characters, 27 bytes each, from cc61 on (addresses at 00:0323). A map places at most 10 of them:

| Byte | Meaning |
|---|---|
| 0 | 1 when it is on screen and has a sprite object |
| 1-2 | Address of that object |
| 3 | Number on this map |
| 4 | Number of hardware sprites |
| 5-6 | Animation table |
| 7-8 | Text address: what it says next |
| 9-a, b-c | Position in pixels |
| d | Distance left to walk |
| e | Direction: 1 right, 2 left, 3 up, 4 down |
| f | 0 stands still, 1 wanders |
| 13 | Text bank |
| 16 | Direction it moves in during a story scene, which need not be the side it faces |
| 17 | Its own number. The game only checks for a4: nobody can talk to this character |
| 18 | Look |
| 19-1a | Speed in a story scene, in pixels per frame |

**Talking.** When you press A, the game looks at exactly one tile: the one two steps ahead of Brian's top left corner.
If that is a counter (`81`), it looks two steps further (00:0851) [tested with 8 people]. The character must stand
exactly there, so someone who wanders cannot be spoken to while they are half a tile off. Four can never be spoken to,
because of a mark in their slot (byte 17 = a4): the one in slot 0 of map 59 and Morague on maps 62, 63 and 159.

Only characters near the camera have sprites. At most 10 objects and 36 sprites are shown at once; more would stay
invisible (00:0bbe).

Most of the 186 characters stand still. Eleven wander: at random moments they pick a distance of 8 to 32 pixels and one
of two directions (00:0c9d).

**Looks.** The table at 03:7b15 has one 12-byte record per look: number of sprites, animation table, number of tiles,
then the bank and address of the tiles (bank 19 for people) and of the palette (bank 1a).

## Animation

Everything that moves uses the same format (player at 00:235e). The list at cf36 has the addresses of up to 16 sprite
objects of 29 bytes, from cf56 on: kind (0 character, 1 chest, 2 spirit, 3 monster, ff hidden), number, sprites, their
address, bank and address of the animation table, position on the map and on the screen, ticks left, animation number
and step, palette and first tile.

- An **animation table** is a list of addresses, one per action or direction. All people share two tables: 1a:5424 and
  1a:550e.
- An **animation** is a list of 4-byte steps: ticks to show it, number of sprites, address of the frame. These codes can
  take the place of the ticks:

| Code | Meaning |
|---|---|
| `ff` | Go to the address that follows (byte 1 is unused). This makes loops |
| `fe` | Go back to the animation that was playing before, then continue as `ff` |
| `fd` | Hide the object |
| `fb`, `fc` | Switch to another animation number, with small differences |

- A **frame** is a list of 4 bytes per sprite: vertical offset, horizontal offset, tile number, attributes.
