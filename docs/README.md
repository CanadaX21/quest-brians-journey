# The documentation

These pages describe *Quest RPG: Brian's Journey* as its ROM has it: what is in the game, how each part of it works, and
how each statement is known. [The front page](../README.md) says what the project is and how complete it is.

## Ways in

| You want to | Go this way |
|---|---|
| get to know the game | [The game in five minutes](OVERVIEW.md) first, then [the rules in plain words](RULES.md). [The journey](JOURNEY.md) tells the whole story in order, with every boss and what can be missed |
| look something up | [Monsters and bosses](MONSTERS.md), [spells](SPELLS.md), [items](ITEMS.md) and [the world](WORLD.md): each thing the game has, with its numbers and its place in the data |
| get to know the code | [Architecture](ARCHITECTURE.md) follows the main loop and its states. Then take one system and read its page with [its routines](FUNCTIONS.md) beside it: [Saves](SAVE.md) is a small, complete one to begin with, [Battles](BATTLE.md) has the most in it |
| find out what an address holds | [The ROM, bank by bank](ROM_MAP.md) for the cartridge, [Memory](MEMORY.md) for RAM, [Functions and tables](FUNCTIONS.md) for everything with a name |
| change something | [Building and editing](BUILDING.md) says how the game is rebuilt, and what can be changed in place |
| read the data with a program | [The tables in `data/`](REPOSITORY.md#the-tables-in-data) |
| know whether to believe a statement | [Methodology](METHODOLOGY.md#how-the-statements-in-these-pages-are-known) says what the pages mean by "read from the code", "counted", "tested" and "inferred". [The tests](../tests/README.md) repeat many of the measurements on your own copy |

## The pages

**For players**
- [The game in five minutes](OVERVIEW.md): how it plays, and the story
- [The journey](JOURNEY.md): the whole game in order, with bosses and what can be missed
- [The people](PEOPLE.md): every character that matters
- [The rules in plain words](RULES.md): battles, growth and experience without numbers
- [Secrets, tricks and oddities](SECRETS.md): the cheat, what helps, and what goes wrong
- [A playthrough by script](PLAYTHROUGH.md): how strong Brian is at each boss, and how long it takes

**Project overview**
- [Architecture](ARCHITECTURE.md): the main loop, the game's states, interrupts and random numbers
- [Building and editing](BUILDING.md): from your own ROM to the disassembly and back, and what can be changed
- [What is in the repository](REPOSITORY.md): the folders, the tables, and what each tool is for

**World and combat data**
- [The world](WORLD.md): every place, who is there, what it holds and where it leads
- [Monsters and bosses](MONSTERS.md): all 86 records, how they choose what to do, and the bosses' attacks
- [Spells](SPELLS.md): all 60, with the levels they need, how each one moves and what it hits
- [Items, shops and chests](ITEMS.md): what everything does and where it is, the lottery included

**Gameplay**
- [Battles](BATTLE.md): turns, damage, growth, and a fighter in memory
- [Maps](MAPS.md): the map format, exits, markers and moving tiles
- [Characters and animation](CHARACTERS.md): people on maps, talking to them, and the animation format
- [Story events](EVENTS.md): the scripts, their flags and their commands

**Presentation**
- [Text](TEXT.md): the encoding, the control codes, and how a message is found
- [Sound and music](AUDIO.md): the engine, the song format, and where each song plays

**Storage and memory**
- [Saves](SAVE.md): the save format, and how to edit one
- [Memory](MEMORY.md): what is where in RAM, and every named variable
- [The ROM, bank by bank](ROM_MAP.md): the header, all 128 banks, and what every byte is
- [Functions and tables](FUNCTIONS.md): all 612 routines, what they do and how long they are

**The original game**
- [Bugs](BUGS.md): its mistakes, with addresses
- [Unused content](LEFTOVERS.md): the cheat, the hidden border, the Japanese text, older versions
- [Compared with Quest 64](research/QUEST64.md): spells, monsters, bosses and growth, number by number
- [Background](research/BACKGROUND.md): release, reviews, place names

**Verification**
- [Methodology](METHODOLOGY.md): how the statements are known, and the results of every test
- [Open questions](OPEN_WORK.md): what is not known, not tested or not done
- [What players say, checked](research/CLAIMS.md): claims from guides, compared with the game
- [How people play it](research/STRATEGY.md): tactics, boss by boss

## How a page is laid out

Every page begins with what its subject is in the game. After that come, where the page has them:

- **Where to find the rest:** the neighbouring subjects, each with its page.
- **How it is known:** what the statements rest on. Where nothing is said, a statement is read from the code.
- **On this page:** its sections.

An address is `bank:address` in hex, such as 0f:5529. Addresses from c000 up are in RAM. Two-byte values are big-endian
unless a page says otherwise. A name in `code marks` is a name in this project's labels: look it up in [Functions and
tables](FUNCTIONS.md) or [Memory](MEMORY.md). "The original" is the North American ROM as it was sold.
