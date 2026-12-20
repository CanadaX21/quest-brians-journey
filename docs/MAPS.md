# Maps

[Documentation](README.md) · Gameplay

A map is one screen that scrolls: a room, a street, a field or a cave. There are 208. This page says how one is stored,
how exits and story markers are found, and how water and flames move.

**Where to find the rest.** [WORLD.md](WORLD.md) says which place each map is, and what is in it.
[CHARACTERS.md](CHARACTERS.md) has the people on it, [EVENTS.md](EVENTS.md) what the markers start.

**How it is known.** Read from the code and the tables. [tested] marks what a script checked by walking Brian there.

**On this page:** [The header](#the-header) · [Layers, exits and markers](#layers-exits-and-markers) · [Moving
tiles](#moving-tiles) · [Oddities](#oddities)

## The header

208 headers of 37 bytes from 03:428a, listed at 03:40ea. Two-byte values are big-endian.

| Byte | Meaning |
|---|---|
| 0 | Music |
| 1, 2 | Random battles on/off, battle area |
| 5, 7, 9, 11, 13 | Banks of the layout, colour layout, collision, tiles and palette |
| 14-23 | Their addresses, two bytes each, in the same order |
| 24-27, 28-31 | Width and height in tiles, then in pixels |
| 33-34 | Width x height |
| 35 | [Moving tiles](#moving-tiles), 0-16 |
| 36 | Kind of map, which decides where travel magic works (see [The world](WORLD.md#getting-around)) |
| 3, 32 | Not read by any code that is known. 32 is usually the width as a power of two |
| 4, 6, 8, 10, 12 | Always 0 |

The collision layer has one byte per tile: `80` is a wall, `10`-`19` a character, `20`-`3f` an exit, `40`-`46` a story
event. The number after the first digit picks the entry in that map's list: characters 03:7477, exits 03:6681, events
03:609a. **Swapped maps:** 00:038b lists 11 maps that are replaced by another version until a story flag is set
(`data/map_redirects.csv`). For example, exits to the first town say map 206, but the game loads 201 until flag 02 is
set, then 0 until flag 11 is set. To change a place like that, change every version of it. Some versions share their
layout, so check `data/maps.csv`.

The game has no map names, so the names in [The world](WORLD.md) are this project's or the players'.

## Layers, exits and markers

Besides its header, a map has four layers and a tile set:

| Layer | One byte per tile |
|---|---|
| Layout | Tile number. Tiles `00`-`7f` and `ce`-`ff` come from the map's own tile set of 178 tiles |
| Colours | Palette in bits 0-2, then flips in bits 5 and 6, as in video memory |
| Collision | What is there, see below |
| Palettes | 8 palettes of 4 colours, little-endian |

| Collision value | Meaning |
|---|---|
| `00`-`0f` | Free to walk on |
| `10`-`19` | A character stands here at the start |
| `20`-`3f` | Exit number 0-31 |
| `40`-`46` | Story event marker |
| `60`-`7f` | Field spirit |
| `80` | Wall |
| `81` | Counter you can talk across |
| `82`-`88` | Signpost |
| `8f` | Mailbox |
| `90`-`af` | Chest |

A script walked Brian through every exit, chest, spirit, item giver and healer in `data/` [tested]. All of them behave
as listed, except one exit, described below: 430 of 431 exits, 81 chests, 92 spirit places and 27 people.

**How exits and markers are found** (00:105f). After each step the game looks at the four tiles under Brian: top left,
top right, bottom left, bottom right. An exit loads its map, and a marker may start its event.

**A bug in this check.** When the first tile is a marker whose event does not start, 00:1156 comes back with the wrong
address in HL, so the other three tiles are read from the wrong place and an exit there is missed. It matters for one
door: **exit 3 of map 165**, which should lead to map 130. It has a marker right in front of it and a wall behind, so it
never opens as a door. With that marker removed, it works [tested]. Players will hardly notice. That part of map 165 can
only be reached from map 172, the version of Brannoch used until flag 11 is set. Once flag 10 is set, the marker starts
event 11, and after that event the way there is closed. Only someone who gets there before flag 10 finds a door that
does nothing.

**Map sizes** are always powers of two (32 to 256 tiles), because the game finds a tile by masking the position. Beyond
an edge you would see the opposite side.

## Moving tiles

Byte 35 of the header picks one of 17 small routines in bank 23 (table at 23:4000). Each one rewrites a few tiles in
video memory every 8 to 40 frames.

| No. | What moves | Maps |
|---|---|---|
| 0 | Nothing | 124 maps, and every battle except the two with the dragon |
| 1 | Waves (tiles ce and cf), and the foam at the water's edge (d0 and d1) | 26, 54, 59, 62, 63, 132, 134, 136, 159, 162, 165 (rivers, lakes and the sea); 0, 191, 201, 206 (Melrode's beach). Only the Melrode maps have foam tiles |
| 2 | Canal water (ce, cf, d0) and the small fountain in the middle of the city (47 and 48) | 90, 99, 100 (Larapool); the fountain is on map 90 only |
| 3 | Tile 40 of the battle background, which moves one pixel to the right | no map. Only the two dragon battles choose it (scripted battles 6 and 15, 04:6ae2) |
| 4 | Cave water, or lava in Boil Hole (cf), which moves one pixel to the right | 120, 121, 204 (Cull Hazard); 125 (Boil Hole) |
| 5 | Water (ce, cf, d0) and 12 flames on the floor (5b) | 142 (the temple in Shamwood) |
| 6 | Two candle flames on the altar (f3) | 12, 14 (Melrode Monastery) |
| 7 | The turning wheels: 3 tiles of the upper wheel and a block of 3 x 5 below it, changed on the tile map itself | 71, 72, 73 (the three windmills of Normoon) |
| 8 | Water (ce and cf) and the small fountain (2c and 2d) | 101 (Limelin) |
| 9 | Two wall torches (e1) | 143, 144 (Shamwood: the treasure rooms and Shilf's room) |
| 10 | A fireplace (75 and 76) | 2-6 (Melrode), 30-34 (Dondoran), 68-70 (Normoon), 91-94 (Larapool), 137 (Colleen's house), 140 (Epona's house), 173, 174 (Brannoch), 186, 189 (cottages in the World of Mammon) |
| 11 | A fireplace (48 and 49) | 44-46 (Dondoran Castle), 152, 153, 157, 158 (Limelin Castle) |
| 12 | A fireplace (4d and 4e) | 49 (Dondoran Castle), 155 (Limelin Castle) |
| 13 | A fireplace (76 and 77) | 7, 27, 28, 58, 64, 65, 66, 89, 160, 161, 163, 164 (country houses, cabins and roadside inns) |
| 14 | A fireplace (0b and 0c) | 102, 104, 106, 108, 110 (houses in Limelin) |
| 15 | Calm water (ce and cf), which moves one pixel to the right | 180 (Blue Cave), 188, 192 (green paths in the World of Mammon) |
| 16 | The water in the old well (ce): the upper four rows move right, the lower four left | 98 (the old well in Larapool) |

## Oddities

- Map 194 is filled with character marker 15 but has no character list. Map 196 uses two tiles that are not in its tile
  set (pink in the picture).
