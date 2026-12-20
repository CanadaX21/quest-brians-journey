# The ROM, bank by bank

[Documentation](README.md) · Storage and memory

This page says what the cartridge holds: its header, what every byte is, and the contents of each bank. Use it as a
starting point for reading the code, or for a tool that reads the ROM.

Bank 00 is always visible at 0000-3fff. Every other bank appears at 4000-7fff when the game switches to it. The notes
are for the US release (SHA-1 `deef2b6ba0c4e468b90e32ad28f62a32f56db413`, 2 MB).

**Where to find the rest.** `data/rom_map.csv` has every stretch of the ROM in order, [FUNCTIONS.md](FUNCTIONS.md) every
routine and table. The formats are on the pages of each subject.

**How it is known.** Every table was followed from the code that reads it. What the code does not reach was compared
with the rest of the ROM and named by what it holds.

**On this page:** [The header](#the-header) · [What the bytes are](#what-the-bytes-are) · [Banks](#banks)

## The header

- Title `QUESTRPG`, game code `AQRE`, licensee `BB`
- Game Boy Color flag `80` (Color-enhanced, not marked Color-only)
- MBC5 cartridge with 8 KB battery-backed save RAM
- 2 MB, 128 banks (00-7f). Header and global checksums are both correct

## What the bytes are

Every one of the 2,097,152 bytes has been accounted for: nothing is left unexplained. `data/rom_map.csv` lists all of it
in order, and `tools/rom_map.py` makes that list and stops if a byte has no explanation.

| What | Bytes | Share |
|---|---|---|
| Map tiles, layouts, colours and collision | 1,348,020 | 64.3% |
| Pictures of monsters, people, spells, screens | 323,211 | 15.4% |
| Tables: monsters, spells, exits, events, music | 134,622 | 6.4% |
| Empty filler | 76,154 | 3.6% |
| The program | 66,816 | 3.2% |
| Text | 61,965 | 3.0% |
| Remains of older versions | 52,724 | 2.5% |
| Animations | 19,708 | 0.9% |
| Colours (those of maps count as map) | 10,492 | 0.5% |
| Code that nothing calls | 3,364 | 0.2% |
| The cartridge header | 76 | 0.0% |

- The program is small: 67 KB in 612 routines. `data/routines.csv` lists them with their size, what they do, and what
  calls what. [Functions](FUNCTIONS.md) shows the same list by bank.
- Banks 1b and 1c are completely empty.

## Banks

| Banks | Contents | How sure |
|---|---|---|
| 00 | Main code: boot, interrupts, states, maps, text engine. From 00:3d50 on, leftovers of an older version | Confirmed |
| 01 | Sound engine, songs 81-8b, all sound effects, instruments and drums | Confirmed |
| 02 | Songs 8c-97, up to 02:5e4a | Confirmed |
| 03 | Map tables: headers, exits, characters, events. Also the starting stats | Confirmed |
| 04 | Code: the battle screen, chests and spirits on maps, the element menu, the effect before a battle | Confirmed |
| 05 | Story events: the code that runs them, 31 scripts (05:4e49-7921) and their message lists (05:7922) | Confirmed |
| 06 | Menus. From 06:7996 item names, menu, save and sound-test text, then leftover [Japanese text](LEFTOVERS.md#japanese-text) | Confirmed |
| 07 | Title screen with its pictures, the cheat (07:4832), and the opening story (07:732d) | Confirmed |
| 08 | Battle groups, monster names and monster stats, turn order | Confirmed |
| 09-0c | Monster sprites (8x16), each set followed by its palettes. From 0c:6928 on, 0c holds the animations of the dragon and Mammon | Confirmed by drawing them |
| 0d, 0e | Battle backgrounds | Confirmed by the table at 08:4010 |
| 0f | Battles: monster behaviour, damage, experience | Confirmed |
| 10 | Spells: the menu, the records and a routine for each | Confirmed |
| 11 | Attacks of Solvaring, Nepty, Zelse, Fargo, Beigis, Lavaar and Guilty; the lottery; GAME OVER | Confirmed |
| 12 | Attacks of the dragon, Leonardo, Kiliac, Shilf and Mammon | Confirmed |
| 13 | Animations of spells, then numbers and spell pictures at 13:5400-69ff, then their colours | Confirmed by drawing them |
| 14 | Item, chest, spell and signpost text, plus dialogue | Confirmed |
| 15, 16, 17 | Dialogue. 17 ends with the credits | Confirmed |
| 18 | Lottery and mailbox text up to 18:470d, using items in battle (18:5fd1), item effects (18:63f6), and map data | Confirmed |
| 19 | Character sprites (8x16) | Confirmed by drawing them |
| 1a | Animation tables and frames for people, their palettes (from 1a:4d00), and the spell window (1a:5c4e) | Confirmed |
| 1b, 1c | Empty (all 00) | Confirmed |
| 1d-22, 25-7f | Map tiles, layouts, collision and palettes, at the addresses in `data/maps.csv`. 22 also holds the font (22:6ec0) | Confirmed |
| 23 | Moving map tiles such as water: 17 routines, listed at 23:4000 | Confirmed |
| 24 | Unused [Super Game Boy support](LEFTOVERS.md#super-game-boy-support), and the code that moves the dragon and Mammon (24:6c20) | Confirmed |
| 7f | Besides map data: characters dissolving, the word "fin" and the last picture of the credits | Confirmed |
