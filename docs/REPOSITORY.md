# What is in the repository: folders, tables, tools

[Documentation](README.md) · Project overview

This page says what is where in the repository, what each table holds, and what each tool is for.
[BUILDING.md](BUILDING.md) says in which order the tools run.

**On this page:** [Folders and files](#folders-and-files) · [The tables in `data/`](#the-tables-in-data) · [The
tools](#the-tools)

## Folders and files

| Path | What it holds |
|---|---|
| `docs/` | these pages |
| `index.html` | the same knowledge as one web page, with a map of every place, pictures, search and a checklist. It shows 187 of the 208 maps: 10 are earlier versions of a place, and 11 are used only in story scenes. `tools/build_site.py` writes it |
| `data/` | the game's numbers as tables, below |
| `labels/names.sym` | the names and descriptions of code, data and variables: the place to add or correct one |
| `tools/` | everything that reads the ROM and writes the tables, the disassembly, the pictures and the web page |
| `tests/` | scripts that run the game in an emulator and compare what happens with these pages ([`tests/README.md`](../tests/README.md)) |
| `rom/` | where your own ROM goes |
| `CREDITS.md`, `CHANGELOG.md` | whose work is used here, and what changed in each snapshot |
| `disassembly/`, `data/maps/`, `data/monsters/`, `data/graphics/`, `data/music/`, `data/dialogue.txt`, `data/events.txt` | written by the tools from your ROM, and not part of the repository: the disassembly, the pictures, the music and the script |

## The tables in `data/`

CSV files in UTF-8, with a header row. Addresses are `bank:address` in hex. Every table is written from the ROM by a
tool, so it can be made again and compared.

| Table | One row for each |
|---|---|
| `monsters.csv`, `battle_groups.csv`, `boss_attacks.csv` | monster, group of monsters, and attack that only a boss has |
| `spells.csv` | spell: presses, levels, power, and the bytes that decide how it moves |
| `items.csv`, `item_givers.csv`, `lottery.csv` | item, person who gives or heals, and lottery prize |
| `chests.csv`, `spirits.csv` | chest and field spirit, with its map and tile |
| `maps.csv`, `map_exits.csv`, `map_characters.csv`, `map_events.csv`, `map_redirects.csv` | map, exit, character, story marker, and map that another one replaces |
| `events.csv`, `story_flags.csv` | story event, and flag with everything it changes |
| `songs.csv`, `sounds.csv` | song and sound effect, with where each is used |
| `routines.csv` | routine: its size, what it does, what calls it and what it calls |
| `rom_map.csv` | stretch of the ROM, in order, with what it is |

## The tools

Run them from the repository's root. All need Python 3.12 or newer. The pictures, the web page and the music need Pillow
and NumPy as well.

### To make and check the disassembly

| Tool | What it does |
|---|---|
| `python tools/regenerate.py` | writes `disassembly/` from your ROM and the labels, rebuilds the ROM from it and compares the two |
| `python tools/trace_code.py` | follows the program from its starting points through every jump and call, and writes `data/routines.csv` |
| `python tools/rom_map.py` | accounts for every byte, writes `data/rom_map.csv`, and fails if one has no explanation |

### To read the game's data

| Tool | What it writes |
|---|---|
| `python tools/extract_data.py` | the tables of monsters, spells, items, maps and the world, and a picture of every map |
| `python tools/dump_events.py` | the story events, step by step |
| `python tools/script_dump.py` | the dialogue |
| `python tools/extract_music.py` | every song as MIDI and as a recording, and every sound effect |
| `python tools/extract_graphics.py` | every picture in its real colours: monsters, people, spells, backgrounds, screens |
| `python tools/make_bass_fix.py` | a copy of your ROM in which song 91 has its bass ([AUDIO.md](AUDIO.md#a-missing-bass-line)) |

### To keep the pages in order

| Tool | What it does |
|---|---|
| `python tools/make_indexes.py` | writes [FUNCTIONS.md](FUNCTIONS.md) and the long tables in [MEMORY.md](MEMORY.md), [MONSTERS.md](MONSTERS.md) and [WORLD.md](WORLD.md) |
| `python tools/docs_format.py` | gives every page the same layout; with `--check` it reports broken links, tables without a header row, and wording instead |
| `python tools/build_site.py` | puts everything into `index.html`. With `--with-music` it writes `index_with_music.html`, which can also play the songs |
