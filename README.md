# Quest RPG: Brian's Journey

**A documented disassembly of Quest RPG: Brian's Journey for the Game Boy Color.** Using your own US ROM, you can
rebuild the game byte for byte, look up any of its routines and tables, and read how every part of it works.

[Build the game](#building-the-rom) · [Read it as one web page](index.html) · [The game in five
minutes](docs/OVERVIEW.md) · [Browse the documentation](#the-documentation)

*Quest RPG: Brian's Journey* (2000) retells *Quest 64* on the Game Boy Color. Brian, a young spirit tamer, looks for a
stolen book and his missing father, and raises four elements to learn spells. Battles are turn-based. On each turn he
can walk a short distance, then attack with his staff, cast a spell or use an item. Unless it is a story battle, he can
also escape at the edge of the screen.

The two games share their spells, most of their monsters and much of their world. The [comparison with Quest
64](docs/research/QUEST64.md) shows what the Game Boy version changed. This project documents the North American
release.

## What you can do

| I want to… | Start here |
|---|---|
| Understand the game without reading code | [The game in five minutes](docs/OVERVIEW.md) and [the rules in plain words](docs/RULES.md) |
| Follow the whole story and route | [The journey](docs/JOURNEY.md) and [the people](docs/PEOPLE.md) |
| Browse everything with maps and pictures | [`index.html`](index.html): download it and open it in a browser |
| Find a place, a monster, a spell or an item | [The world](docs/WORLD.md), [monsters and bosses](docs/MONSTERS.md), [spells](docs/SPELLS.md) and [items](docs/ITEMS.md) |
| Understand who acts first in battle, and what decides the damage | [Turns](docs/BATTLE.md#turns) and [the course of a battle](docs/BATTLE.md#the-course-of-a-battle) |
| See how strong Brian has to be for each boss | [A playthrough by script](docs/PLAYTHROUGH.md) |
| Follow the game's code | [Architecture](docs/ARCHITECTURE.md), then [functions and tables](docs/FUNCTIONS.md) |
| Find out what an address in the ROM or in memory holds | [The ROM, bank by bank](docs/ROM_MAP.md) and [memory](docs/MEMORY.md) |
| Change text, a sprite, a monster or a save file | [Building and editing](docs/BUILDING.md#editing-and-rebuilding) and [saves](docs/SAVE.md) |
| Write a tool that reads the game's data | [The tables in `data/`](docs/REPOSITORY.md#the-tables-in-data) |
| Read about the game's bugs and leftovers | [Bugs](docs/BUGS.md) and [unused content](docs/LEFTOVERS.md) |

## Example from the notes

Why does the first monster of a group never drop its item? Two random values drawn right after each other are always
linked. Each is five times the last plus one:

```python
def next_random(value): return (5 * value + 1) % 256      # 00:064c
```

After a kill, the game draws a value and gives an item only if it can be divided by 4 (0f:56cc). The next value picks
the monster whose item it is (0f:56d2). It is five times a multiple of 4, plus one, so only the remainders 1 and 5 are
possible when the game divides it by 8. It takes monster number 1 or, for a 5 in a smaller group, the last one. Number
0, the first monster, only comes up when it is alone.

A test in an emulator agreed: of 81 items, none came from the first monster.
[Battles](docs/BATTLE.md#the-course-of-a-battle) has the rule, and [Bugs](docs/BUGS.md) lists its relatives.

## Status

The disassembly reproduces the original US ROM byte for byte. **Every byte of the ROM is accounted for, and all 612
routines have a name and a description.**

| Component | Status |
|---|---|
| Disassembly | All 128 banks, with 659 names for code and tables, 470 for variables, and about 1,600 for messages, sprites and monsters |
| C source | None. This is a labelled disassembly with documentation, not a decompilation to C |
| ROM contents | [2,097,152 of 2,097,152 bytes explained](docs/ROM_MAP.md#what-the-bytes-are) |
| Formats | Maps, exits, events, text, monsters, spells, animation, sound and saves |
| Tested in an emulator | All story events, 431 exits, every chest, spirit and item giver, damage, growth, spells and the lottery. A script also played the whole game, [from a new game to the credits](docs/PLAYTHROUGH.md) |
| Original ROM SHA-1 | `deef2b6ba0c4e468b90e32ad28f62a32f56db413` |

An identical rebuild establishes that the disassembly holds the right bytes. It cannot show that a name or an
explanation is right. Those come from analysis of the code and data, supplemented by tests in the running game.
[Methodology](docs/METHODOLOGY.md) explains how to interpret the evidence, and [Open questions](docs/OPEN_WORK.md) lists
where uncertainty remains.

## Building the ROM

You need Python 3.12 or newer, [RGBDS](https://rgbds.gbdev.io) 1.0.4, `make`,
[mgbdis](https://github.com/mattcurrie/mgbdis) 3.0, and your own legally obtained copy of the US ROM. Replace the two
paths below with yours.

```sh
git clone https://github.com/CanadaX21/quest-brians-journey.git
cd quest-brians-journey
cp /path/to/your/rom.gbc rom/
python tools/regenerate.py --mgbdis /path/to/mgbdis.py   # writes disassembly/ and rebuilds the ROM from it
```

The last line it prints says whether the rebuilt ROM is identical to the original. The [build guide](docs/BUILDING.md)
explains each step, the tables and pictures that the other tools make, and how to change the game.

## The documentation

The [documentation index](docs/README.md) describes each page. For a specific question, start with the relevant subject
below.

- **For players** — [The game in five minutes](docs/OVERVIEW.md), [the journey](docs/JOURNEY.md), [the
  people](docs/PEOPLE.md), [the rules](docs/RULES.md), [secrets](docs/SECRETS.md), [a playthrough by
  script](docs/PLAYTHROUGH.md)
- **Project overview** — [Architecture](docs/ARCHITECTURE.md), [building and editing](docs/BUILDING.md), [repository
  layout](docs/REPOSITORY.md)
- **World and combat data** — [World](docs/WORLD.md), [monsters and bosses](docs/MONSTERS.md), [spells](docs/SPELLS.md),
  [items](docs/ITEMS.md)
- **Gameplay** — [Battles](docs/BATTLE.md), [maps](docs/MAPS.md), [characters and animation](docs/CHARACTERS.md), [story
  events](docs/EVENTS.md)
- **Presentation** — [Text](docs/TEXT.md), [sound and music](docs/AUDIO.md)
- **Storage and memory** — [Saves](docs/SAVE.md), [memory](docs/MEMORY.md), [ROM map](docs/ROM_MAP.md), [functions and
  tables](docs/FUNCTIONS.md)
- **The original game** — [Bugs](docs/BUGS.md), [unused content](docs/LEFTOVERS.md), [compared with Quest
  64](docs/research/QUEST64.md), [background](docs/research/BACKGROUND.md)
- **Verification** — [Methodology](docs/METHODOLOGY.md), [open questions](docs/OPEN_WORK.md), [what players say,
  checked](docs/research/CLAIMS.md), [how people play it](docs/research/STRATEGY.md)

The optional [tests](tests/README.md) run your copy of the game in PyBoy, so you can check documented behaviour
yourself. The [changelog](CHANGELOG.md) lists the changes in each snapshot.

## Related projects

- [Eltale](https://github.com/CanadaX21/Eltale) is the matching decompilation of *Eltale Monsters*, the Japanese release
  of *Quest 64*. The comparison between the two games uses its data.

## Corrections

If you spot an error in the notes, the names or the credits, please [open an
issue](https://github.com/CanadaX21/quest-brians-journey/issues). Include the page or address, what you expected and the
evidence for the correction. An address, a record value or steps to reproduce the behaviour in the game can all help.
Reports of unclear instructions are welcome too.

## Credits

The disassembly is made with Matt Currie's [mgbdis](https://github.com/mattcurrie/mgbdis) and rebuilt with
[RGBDS](https://rgbds.gbdev.io). [PyBoy](https://github.com/Baekalfen/PyBoy) runs the tests. Players' guides by Jedi276
and the speedrunning community showed several things that the notes had missed.

[CREDITS.md](CREDITS.md) lists everyone whose work is used here, and what came from it. The people credited did not take
part in this project. Credit acknowledges the work used here and implies no endorsement.

This is an AI-assisted project: Anthropic's Claude did the analysis, naming, documentation and tools, under human
direction. [Methodology](docs/METHODOLOGY.md#how-it-was-made) explains the process, and what it means for how far you
can rely on each kind of statement.

## Rights and third-party material

This project is independent of Nintendo and the game's rights holders. The repository includes neither a ROM image nor
the disassembly, the music or the script of the dialogue. The tools make all of these from your own copy.

There is one exception. `index.html` contains the game's maps, pictures of monsters and spells, an unused border from
the ROM, and what the characters say, because the page is of little use without them.
[Methodology](docs/METHODOLOGY.md#what-the-repository-holds-of-the-game) describes the game material present here.

The project grants no repository-wide licence. The original game and third-party work retain their respective rights and
terms. See [CREDITS.md](CREDITS.md).
