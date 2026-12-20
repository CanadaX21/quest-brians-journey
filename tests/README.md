# Testing the documentation in an emulator

These scripts run the game in PyBoy, do something, and compare what happens with the pages in `docs/` and the tables in
`data/`. They work on a copy of the ROM in `work/`, so the original is never touched. Delete `work/` whenever you like.

## Running them

You need Python 3.12 and PyBoy. From this folder:

```
python -m venv venv
venv\Scripts\pip install pyboy==2.9.1
venv\Scripts\python run_all.py
```

`run_all.py` takes a few minutes, uses most of the processor, and writes `work/results.txt`. Each `test_*.py` can also
be run alone; its first lines say how.

| File | What it checks |
|---|---|
| `test_story.py` | Each story event: its condition, maps, battles and key items |
| `test_walks.py` | How far and which way characters walk in a story scene |
| `test_places.py` | Every exit, chest, spirit, item giver and healer, travel spells, the save format, the speed of the main loop |
| `test_battle.py` | Rewards, growth, escape, items, running away |
| `test_monsters.py`, `report_monsters.py` | What each monster does on its turn, and every hit against the damage formula |
| `test_spells.py`, `report_spells.py` | Every battle spell's cost and effects |
| `test_more.py` | The Warrior's Gear, wings, random battles, how raised stats wear off, MP growth |
| `test_guides.py` | Claims from players' guides |
| `test_rest.py` | The lottery, the mailbox, the limits of each stat, status spells cast by monsters |
| `test_findings.py` | Bugs and odd rules that were first found by reading the code |
| `test_paths.py` | Where every damage spell and boss attack goes, walking during a spell, the vibrato bug, the title screen |
| `test_mammon.py` | How often the player of `playthrough.py` beats Mammon |
| `playthrough.py`, `report_playthrough.py` | Plays the whole game with nothing but buttons, and sums up the logs. Takes about 40 minutes, so `run_all.py` leaves it out |
| `photograph_monsters.py` | Not a test: takes the enemy pictures for the web page. Run `make_state.py` first |
| `lab.py`, `battle.py`, `walk.py`, `route.py`, `make_state.py` | Shared helpers. `route.py` finds the way through the maps |

The results are in [Methodology](../docs/METHODOLOGY.md#what-was-tested).
