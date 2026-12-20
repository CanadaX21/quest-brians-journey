# Unused content: the cheat, and what was left behind

[Documentation](README.md) · The original game

The ROM holds more than the game shows: a cheat, support for another console, Japanese text, and pieces of older
versions. This page lists them.

**Where to find the rest.** [ROM_MAP.md](ROM_MAP.md) places them among the rest of the ROM, and [BUGS.md](BUGS.md) lists
mistakes in what the game does use.

**How it is known.** A program followed every jump and call in the ROM. What it never reached, and no table leads to, is
called unused here. The cheat was tested in the running game.

**On this page:** [A hidden cheat](#a-hidden-cheat) · [Super Game Boy support](#super-game-boy-support) · [Japanese
text](#japanese-text) · [Older versions of the game](#older-versions-of-the-game) · [Code that nothing
calls](#code-that-nothing-calls) · [Unused events](#unused-events) · [Other leftovers](#other-leftovers)

## A hidden cheat

On the title screen, put the cursor on START (with a saved game you first have to press Left). Wait two seconds, then
press **Select 16 times, Up 8 times, Down 8 times, then the Start button**. The game keeps your last 33 presses and
compares them with a list at 07:4892 (07:4832). If they match, Start begins the game with a different sound, and you
get:

- 500 HP and MP, 256 agility and defence, and all four elements at level 50, which makes 200 attack
- The Warrior's Badge, Staff and Cape, and the Orchestra
- A full bag of 20 items and 255 spirit gemstones

Tested in an emulator (PyBoy 2.9.1) on 2026-12-19: the stats, items and gemstones all came out as listed.

## Super Game Boy support

Bank 24 begins with complete support for the Super Game Boy, the adapter that plays Game Boy games on a Super Nintendo:
the code (24:4000), its commands (24:4233) and a border picture (24:43c0-6c1f). Nothing calls it, and the header says
the game does not support it (00:0146 = 00).

The border shows rows of crude, flat-faced heads, with red balls above and below. The ones on the left look like Brian,
the ones on the right like Princess Flora. `tools/extract_graphics.py` draws it as
`data/graphics/screens/super_game_boy_border.png`.

**The Japanese version does show a border,** according to [The Cutting Room
Floor](https://tcrf.net/Quest_RPG:_Brian%27s_Journey). [TV
Tropes](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/QuestBriansJourney) describes one with copies of the game's
logo and two pictures of Brian. That is not this picture, so this one was probably a stand-in from before the final
border was drawn. The Japanese ROM was not looked at.

## Japanese text

The menu text in bank 06 ends with lines in Japanese. All of them have an English twin that is used instead:

| Meaning | Where its English version appears |
|---|---|
| "You can listen to the music you like, whenever you like" | Description of the Orchestra |
| "Sound mode", "Sound no." | Sound mode |
| "Save to this file?", "Yes", "No" | Saving |
| "Data already exists. Overwrite it?" | Saving |
| "There is no data in this file" | Loading |
| "Load this data. Is that all right?" | Loading |

The font still has all the kana, the text routine can still write them, and the opening story's font has them as well.
The font also has **Ä, Ö, Ü and ß**, so a German version seems to have been prepared.

## Older versions of the game

Pieces of earlier builds are still in the ROM, about 53 KB in all. Some were kept, others are there because the tool
that built the ROM did not clear its memory between banks.

- **An older valuables page** for the menu (06:46b6, 06:4e77, 06:5433). It showed three key items at a time instead of
  six, with the description always visible.
- **An older set of boss attacks** (10:77f8-79c1), with the same records at other addresses.
- **The end of an older bank 00** (00:3d50-3fff): saving, loading and the menu, with variables in other places.
- **A copy of the menu graphics** (11:61cf), an **older tile set** (5b:4ca0), and **older colours and palettes for some
  rooms** in banks 1f to 22.
- **Pieces of other banks**: 24 map banks end with a piece of a different map, and bank 59 begins with one, each at
  exactly the place where it sits in its own bank.

## Code that nothing calls

- **A routine that erases all three saves** (06:4657). It sits between the save page and the valuables page. It fills
  each slot with zeros, writes a sum that cannot match, plays a sound and leaves the menu.
- Small helpers: back to normal speed (00:0509), copying a column of tiles (00:059d), a second random number routine
  (00:065a), stop all sound (00:11ba), and moving or turning tiles (00:19c2).
- Two ways of checking whether monsters overlap (04:6b70, 04:6d31), planning a walk (08:44db), comparing positions
  (10:4b9c), flying in a curve (11:55e8), and an older dissolve effect (7f:461b).

## Unused events

- **Event 1d** is the credits half of event 19, with its own number. **Event 1e** only makes Brian jump on the spot.
  Nothing starts either of them, so they look like tests.
- The game also has code for boat landings on collision value `0b` (00:1194 and 05:403e), but no map uses that value.

## Other leftovers

- **An unused monster behaviour** at 0f:42c4. No monster points to it.
- **Experience that is never paid.** Kiliac, Leonardo and Lavaar's form with 900 HP have 300, 500 and 1000 experience in
  their records, but their story battles give none. The extra parts of the dragon and Mammon have HP that nothing uses.
- **Four sound effects** (11, 23, 24, 25) that nothing is known to play, and 29 bytes of unused song data ([Sound and
  music](AUDIO.md#unused-data)).
