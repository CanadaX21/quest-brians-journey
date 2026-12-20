# Methodology: how the statements are known, and what the figures mean

[Documentation](README.md) · Verification

This page says how the project was made, what kinds of statement the pages hold, what the figures cover, what was
tested, what the repository itself holds of the game, and what an identical rebuild does not prove.

**On this page:** [How it was made](#how-it-was-made) · [How the statements in these pages are
known](#how-the-statements-in-these-pages-are-known) · [What the figures cover](#what-the-figures-cover) · [What was
tested](#what-was-tested) · [What the repository holds of the game](#what-the-repository-holds-of-the-game) · [What an
identical rebuild proves, and what it does not](#what-an-identical-rebuild-proves-and-what-it-does-not)

## How it was made

**This is an AI-assisted project.** Claude, Anthropic's AI model, did the analysis and wrote the names, the pages, the
tools and the tests. The direction is a person's. For a reader that means:

- **The bytes need no trust.** The disassembly rebuilds to the original ROM, and your own build shows it.
- **The names and explanations are a reading of that code.** Each can be checked against it, and some will be wrong. The
  section below tells the kinds apart.

**The code.** mgbdis turned the ROM into assembly. `tools/trace_code.py` then followed the program from its starting
points through every jump, call and table, which separated code from data and gave the list of routines. Each routine
was read, named and described.

**The data.** The game has no directory of its data. What each byte is was worked out from the code: start at the tables
that the code reads, read each record the way the code does, follow every pointer in it, and go on until nothing new is
reached.

**The tests.** Many statements were then tried in the running game, with scripts that bring about a situation and
compare what happens with the pages. They corrected the rules for experience, level-ups, the growth of max HP and max
MP, and the speed of the music, and they found several of the [bugs](BUGS.md). Corrections from people who know the game
are welcome.

## How the statements in these pages are known

- **Read from the code.** Nearly every statement, where nothing else is said. The address is given, so each can be
  checked against the disassembly. It is still somebody's reading, and a reading can be wrong.
- **Counted.** A number or list taken from the ROM's tables by a tool in `tools/`. The tools stop when something does
  not fit.
- **Tested,** marked [tested]. Seen in the original ROM in an emulator (PyBoy 2.9.1). Most tests write memory first to
  bring a situation about, such as a map, a group of monsters or Brian's stats. An emulator is not the console, so the
  pages do not state the console's timing from such a run.
- **Inferred.** Likely from names, pictures or patterns, and not shown. The page says so, or a name is marked
  "(likely)".
- **From players.** Taken from guides and reviews, only in `docs/research/` and with the source named.

## What the figures cover

| Figure | What it counts |
|---|---|
| 2,097,152 bytes explained | The whole ROM. `tools/rom_map.py` claims every byte for a kind of content and fails if one is left. "Explained" means that it is known what the byte belongs to, not that every value has a name |
| 612 routines | Every place that the program calls, jumps to through a table, or reaches by an interrupt, and the named routines that nothing calls. Each has a name and a description, 21 of them marked "(likely)" |
| 470 variables | Addresses in RAM with a name |
| 60 spells, 86 monsters, 208 maps, 31 events | Records in the ROM's tables |

## What was tested

| What | Result |
|---|---|
| Story events 01-1c, each started on its marker or by talking (00 is the new game) | 28 of 28: maps, battles and key items as listed in [Story events](EVENTS.md) |
| Exits | 430 of 431 lead where the table says. The last one, exit 3 of map 165, is blocked by a bug in the game ([bug 3](BUGS.md)) |
| Chests, field spirits, people who give items or heal | 81 of 81, 92 of 92, 27 of 27 |
| Damage | Every hit was inside the formula: 4,220 on Brian (monster attacks), and 1,224 by Brian's spells |
| Monster behaviour | 82 of 86 monster records seen. Every type acted as described. None walked further than agility / 12 tiles in 1,408 turns |
| Choosing between two attacks | 166 to 74, as expected for 2 in 3 |
| Levels needed for spells | All 58 are accepted at exactly the levels in `data/spells.csv` and refused one level below |
| Battle spells | All 58: MP cost and effects as described. Hot Steam and Water Pillar Lv1-2 hit nothing from where the script stood |
| Items and the six wings | All 15 battle items and all 6 wings as described |
| Warrior's Staff, Cape and Badge | 1.5 x attack, 1.5 x defence, and 56-86 steps between battles instead of 28-43 |
| Rewards | The whole group's experience on every kill (160 of 160 tries). One item roll per kill |
| Several levels in one battle | Four levels gave one element level |
| Claims from players' guides | The spirit in Bart's hut exists. Max HP grows by the same amount for physical hits you take (20 of 20), not for spells (0 of 87). A staff hit gives 1 MP. Wind Bomb hits 0 to 4 times depending on where you stand |
| Growth | HP, agility and defence counters as described. 60 of 60 turns ended with A gave 1 MP |
| Max MP growth | 14 spells, 40 casts each: +6 per damaging hit and per target affected, 0 when nothing happened. Extinction and Compression gave 0 even the 9 times they worked |
| Spells that raise a stat | Lv1 leaves the stat lower when it ends, Lv2 does not, and ending Lv2 with Invalidity leaves it higher |
| Music speed | 600 updates in 600 frames on a map, so 59.7 a second |
| Escape | Spell: 28 of 60 in a normal battle, 0 of 30 in a story battle. At the screen edge: works in a normal battle, not in a story battle |
| Invalidity | Cleared the effects 33 times in 40 |
| Story door on map 165 | Opens only when the event marker in front of it is removed |
| Return and Exit | Work only on the kinds of map listed. The MP is lost even when nothing happens |
| Saving | The slot is an exact copy of memory c100-c455 followed by its sum |
| Every byte of the ROM | All 2,097,152 explained: `tools/rom_map.py` |
| Every routine | `tools/trace_code.py` follows the program from its starting points: 612 routines, no dead ends, no unexplained calls |
| The lottery | 600 draws, 60 for each prize: all followed the rule in [Items](ITEMS.md). All ten prizes came out of the mailbox |
| Limits | Max HP and MP stop at 499, agility at 255, defence at 256 |
| Status spells cast by monsters | They use three. Healing heals themselves (60 of 60), Weakness lowered Brian's defence 22 times in 34, Silence worked 1 time in 2 |
| Who drops the item | 81 items: none from the first monster of a group |
| Vampire's Touch | 14 hits: always 1/8 of the damage, at least 1. An earlier version of the notes said half |
| Damage equal to the defence | 69 of 69 did nothing |
| Compression | Attack 13 → 6, still 6 nine turns after its timer ended |
| Evade and Wind Walk | 100 → 75. Evade alone: 100 → 94 |
| Confusion | Four hits of 1 gave 10 MP, plus 1 for pressing A |
| Extinction | Shows "512" |
| Restriction | The other timer stood still for 3 turns |
| The dragon and Mammon | One monster counted, one acted |
| Rock Lv3 | The turn ended twice, agility counter 8 instead of 4 |
| The whole game | Played by a script from a new game to the credits, with nothing but buttons: 548 minutes, 820 battles. Mammon: 15 of 16 fights won from two saved endgames |
| Avalanche, lv 45, one monster | 5-7 hits from 24 pixels, 1-3 from 48, none from 80 |
| Paths of spells | All 31 damage spells logged frame by frame |
| Walking during a monster's spell | 12 spells: possible from the first frame, except during Ice Knife, Rock Shower, Magnet Rock, Ultimate Wind, Magma Ball and Ice Wall |
| Boss attacks | 10 attacks of 5 bosses, 30 tries each, standing still and walking. This corrected the first advice for Leonardo and Mammon |
| Title screen | 713 frames from the first logo to START / LOAD; the story takes 5,680 frames, or 753 with A held |
| Vibrato | Moves the pitch no matter what its flag says |
| Walks in story scenes | Characters: 125 of 125 in seven scenes covered distance x speed pixels, 15 of them facing another way and 31 at another speed. Brian: 37 of 42. He bumped into a character four times and into a wall once |
| First Fire Ball | Flew left both times; from x = 12 it left the screen |
| Restart with A+B+Select+Start | Works on a map |
| Save memory full of zeros | All three slots count as valid. Full of ff: none |

**What these tests do not show.** Most start from a situation set up for them. The exception is the [playthrough by
script](PLAYTHROUGH.md), which went from a new game to the credits. Battles are fought by a simple script, so each
monster was only seen for a few turns. [OPEN_WORK.md](OPEN_WORK.md) says what was only read from the code, and
[`tests/README.md`](../tests/README.md) how to run the tests.

## What the repository holds of the game

No ROM image, no disassembly, no music and no script of the dialogue. Git ignores what the tools make from your ROM.
What is here:

- **Tables** in `data/`: the game's numbers, the names of its monsters, spells, items and characters, and the first
  words that each character says.
- **Pages** that quote single lines where a sentence needs them.
- **`index.html`**, the one exception: pictures of the maps, of monsters and spells, the unused border, and what the
  characters say.

## What an identical rebuild proves, and what it does not

It proves that the disassembly holds the ROM's bytes, in the right order. It does not prove that every line shown as an
instruction is one, that a name is the one its developers used, or that an explanation is right. The developers' source
code has not been recovered.
