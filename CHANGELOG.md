# Changelog

What changed in this repository, newest first. Every state listed rebuilds the byte-identical US ROM (SHA-1
`deef2b6ba0c4e468b90e32ad28f62a32f56db413`).

## Snapshot 9, 2026-12-20: More of what players say, and a correction

Seven more sources were read from archived copies: IGN, a review and the leveling guide on GameFAQs, two Reddit threads,
TV Tropes and The Cutting Room Floor.

- **[Opinions and the numbers](docs/research/BACKGROUND.md#opinions-and-the-numbers)** is new: what people like and
  dislike, beside what the game's code and data say about it.
- **[What players say, checked](docs/research/CLAIMS.md)** has their claims, right and wrong.
- **A correction:** the notes called the unused Super Game Boy border a joke that nobody was meant to see. The Japanese
  version is said to show a border, so it was probably a stand-in ([Unused
  content](docs/LEFTOVERS.md#super-game-boy-support)).
- **A correction:** the missing bass of song 91 was given as a possible reason why people dislike the music. The only
  song that a review names is the battle theme, which is complete.

## Snapshot 8, 2026-12-20: A web page with music, for your own use

- **`python tools/build_site.py --with-music`** writes a second page, `index_with_music.html`, with a player for every
  song. It uses the recordings that `tools/extract_music.py` makes from your own ROM, and Git ignores it.

## Snapshot 7, 2026-12-20: The web page without music players

- **The web page has no music players any more.** It still lists every song and where it plays. `tools/extract_music.py`
  makes the recordings from your own ROM.
- **The git history starts here.** The six snapshots below were not published.

## Snapshot 6, 2026-12-20: Repairs before the first public release

Found by following the build guide in a fresh copy of the repository. No figure or address changed.

- **The web page can be built without the enemy pictures.** Before, `tools/build_site.py` stopped with an error when
  they were missing. [Building and editing](docs/BUILDING.md#steps) now says how to make them, and in which order.
- **The web page says what it is:** unofficial, AI-assisted, and where it comes from.
- **The music players** on the web page only show when the recordings are there.
- **A correction to `tools/docs_format.py`:** it took an empty header row for a separator, which spoiled a table in
  [Background](docs/research/BACKGROUND.md#release-facts). With `--check` it now finds tables without a header row.
- **A correction to [What is in the repository](docs/REPOSITORY.md):** the web page shows 187 of the 208 maps, not all.

## Snapshot 5, 2026-12-20: One layout and one voice for every page

The notes have the same form as those of [Eltale](https://github.com/CanadaX21/Eltale), so that a reader of one finds
their way in the other. No figure or address changed.

- **The front page** says what the project is, what you can do with it, how complete it is and how to build the ROM, and
  has an example from the notes.
- **Every page** says where it belongs, where to find the neighbouring subjects, how its statements are known, and what
  is on it.
- **[What is in the repository](docs/REPOSITORY.md)** is new: the folders, every table in `data/`, and what each tool is
  for.
- **[Methodology](docs/METHODOLOGY.md)** now also says how the project was made, what the repository holds of the game,
  and what an identical rebuild does not prove.
- **Spells, monsters and items** are written as names: Fire Ball Lv1, Were Hare, Honey Bread.
- **The credits** stand at the top level, in [CREDITS.md](CREDITS.md).
- **`tools/docs_format.py`** keeps the layout, and checks links and wording.

## Snapshot 4, 2026-12-20: The last values in the story scripts

- **How characters walk in a scene:** which side they face, which way they move and how fast, and the number that keeps
  a character from talking ([docs/EVENTS.md](docs/EVENTS.md#event-commands)). `tests/test_walks.py` measures every walk.
- **A correction to `tools/dump_events.py`:** it now shows the real direction and distance. Before, it gave the side a
  character faces, and left out the speed.

## Snapshot 3, 2026-12-19: Every byte and every routine

- **Every byte of the ROM is explained** (`data/rom_map.csv`), and **every routine has a name and a description**
  (`data/routines.csv`: 612, with what calls what).
- **The last unknown formats:** all bytes of spells, monsters, battle backgrounds, moving map tiles and sprite objects.
- **How every damage spell and boss attack moves and hits**
  ([docs/SPELLS.md](docs/SPELLS.md#how-each-damage-spell-moves), [docs/MONSTERS.md](docs/MONSTERS.md#boss-attacks)).
- **11 more bugs, and three corrections:** Vampire's Touch heals 1/8 and not half, Compression never wears off, and an
  item never comes from the first monster of a group.
- **Unused content:** Super Game Boy support with a joke border, the Japanese text in translation, pieces of older
  builds, and a routine that erases all saves.
- **The whole game played by a script,** from a new game to the credits ([docs/PLAYTHROUGH.md](docs/PLAYTHROUGH.md)).
  The lottery, the limits of each stat and the status spells of monsters are tested too.
- **A comparison with *Quest 64*,** number by number ([docs/research/QUEST64.md](docs/research/QUEST64.md)).
- **Every picture can be extracted** in its real colours (`tools/extract_graphics.py`).

## Snapshot 2, 2026-12-19: Line endings

The tools write the tables with the line endings the repository uses, so that making them again shows no change.

## Snapshot 1, 2026-12-19: The first version

- A labelled disassembly that rebuilds the ROM byte for byte, with the tools to make it.
- Notes on every part of the game, one page each, checked in an emulator where possible.
- Tables of all monsters, spells, items, chests, spirits, maps, exits, characters, events and songs.
- The walkthrough, the people, the rules in plain words and the secrets.
- A comparison with players' guides and reviews, which corrected several mistakes in the notes.
- The web page with maps, pictures, search and a checklist.
