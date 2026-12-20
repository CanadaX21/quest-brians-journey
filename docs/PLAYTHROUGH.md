# A playthrough by script

[Documentation](README.md) · For players

To see how the game's numbers feel in practice, a script played it from the first step, with nothing but button presses.
`tests/playthrough.py` finds its own way, fights, rests at inns, levels up and follows the story. **It finished the
game:** from Melrode to the credits in 9 hours and 8 minutes of playing time, with 820 battles and 17 defeats. A second
run reached Mammon after 9 hours and 7 minutes.

**Where to find the rest.** [JOURNEY.md](JOURNEY.md) has the route, [BATTLE.md](BATTLE.md) the rules, and
[research/STRATEGY.md](research/STRATEGY.md) how people play.

**How it is known.** Measured: the script wrote down Brian's strength at every story event. Where a sentence goes beyond
the numbers, it says so.

**On this page:** [How the script plays](#how-the-script-plays) · [The finished run](#the-finished-run) · [What it
shows](#what-it-shows) · [Other ways to play](#other-ways-to-play) · [How to repeat it](#how-to-repeat-it)

## How the script plays

- It hits with the staff when an enemy is in reach and casts when that is clearly better. It heals itself, and runs from
  a battle that is going badly.
- It raises wind first, then earth and water for the healing spells, then everything.
- It picks up chests and spirits up to 300 steps off its way.
- When it dies, it goes back to the last inn and trains until it has one more level.
- **It plays worse than a person.** It never uses items, never raises its defence, and does not dodge. So treat its
  numbers as "this is certainly enough", not as "you need this".

## The finished run

How strong Brian was when he set out for each story battle, the time he won it. He may have gained a little on the way
there. "Lost" is how often that battle beat him first.

| Story battle | Time | Level | Max HP | Max MP | Defence | Fire / wind / water / earth | Lost |
|---|---|---|---|---|---|---|---|
| Tim | 0 h 02 | 0 | 50 | 15 | 15 | 1 / 1 / 1 / 1 | - |
| Goblin and two Kobolds | 1 h 07 | 8 | 55 | 21 | 15 | 1 / 4 / 4 / 3 | 6 |
| Solvaring | 1 h 23 | 10 | 62 | 23 | 17 | 1 / 6 / 4 / 3 | 1 |
| **Kiliac** | 2 h 58 | 25 | 74 | 53 | 25 | 1 / 12 / 7 / 12 | **8** |
| Dragon | 3 h 48 | 48 | 81 | 74 | 32 | 4 / 23 / 13 / 20 | - |
| Leonardo | 4 h 21 | 61 | 92 | 92 | 38 | 17 / 25 / 13 / 20 | - |
| Zelse | 4 h 39 | 64 | 93 | 99 | 39 | 18 / 27 / 13 / 20 | - |
| Winged Sunfish | 4 h 41 | 69 | 96 | 109 | 40 | 20 / 30 / 13 / 21 | - |
| Nepty | 4 h 46 | 69 | 96 | 110 | 40 | 21 / 31 / 13 / 21 | - |
| Lavaar | 5 h 23 | 79 | 104 | 126 | 45 | 27 / 39 / 13 / 27 | - |
| Fargo | 5 h 55 | 95 | 117 | 149 | 51 | 31 / 45 / 16 / 31 | - |
| Lavaar, both forms | 6 h 42 | 112 | 128 | 183 | 56 | 37 / 50 / 19 / 38 | - |
| Shilf | 7 h 08 | 113 | 129 | 186 | 57 | 38 / 50 / 19 / 38 | - |
| Dragon again | 7 h 59 | 122 | 150 | 208 | 59 | 42 / 50 / 21 / 42 | - |
| Guilty | 8 h 18 | 122 | 156 | 211 | 60 | 42 / 50 / 21 / 42 | - |
| King Beigis | 8 h 26 | 123 | 161 | 214 | 60 | 42 / 50 / 21 / 43 | - |
| Mammon | about 9 h | 195 | 171 | 236 | 69 | 49 / 50 / 25 / 50 | - |

The ending was checked separately: the fight with Mammon, the last scenes, the tour of the credits and the word "fin"
all appeared.

**The second run** (other random numbers, the same way of playing) was close to the first all the way: Kiliac at level
26 after 3 hours and 7 defeats, Nepty at level 71, Shilf at 121, and Mammon at level 200 with 187 max HP, when every
element was at 50.

**Mammon is a close fight.** From the two saved endgames he was fought 16 times. The script won 15, but its HP fell to
between 11 and 49 each time. It used no items and no defence spells, so a person has room to spare.

## What it shows

- **The fight on the boat is the wall.** Kiliac beat this run 8 times, and the others that use the staff 6 to 14 times.
  After him, this run never lost a battle again, and the second run only two: once to ordinary enemies near Limelin, and
  once to Mammon.
- **The first hours are the deadliest.** The other defeats came on the road to Dondoran, on the Dondoran Flats and in
  the castle fight.
- **The last part is generous.** Enemies in the World of Mammon pay so much that the level rose from 125 to 195 on the
  last path alone.
- **The elements end up almost full anyway.** What you raise first matters early, and hardly later.

## Other ways to play

The same script, told to play differently. These runs were stopped by hand after Nepty or earlier, so they only compare
the first half.

| Player | Kiliac won at | Max HP then | Time | Lost to Kiliac first |
|---|---|---|---|---|
| Picks up everything it can reach (two runs) | level 29 and 30 | 72 and 77 | 2 h 37 and 2 h 32 | 6 and 11 times |
| Takes detours of up to 300 steps (the two complete runs) | level 25 and 26 | 74 and 76 | 2 h 58 and 3 h 00 | 8 and 7 times |
| Goes straight for the story, picks up nothing (two runs) | level 33 and 33 | 98 and 102 | 7 h 50 and 8 h 16 | 14 and 13 times |
| Casts spells whenever it can, short detours (one run) | level 34 | 54 | 6 h 34 | never |

- **Picking things up saves time.** The player who skipped every spirit and chest needed almost three times as long to
  get past the boat, because the missing levels had to come from fights.
- **Only physical hits raise max HP.** The caster had 54 max HP after almost 1,000 battles, where the others had 75
  to 100. Ordinary enemies on the Dondoran Flats beat it 20 times, but its 93 MP were enough for Kiliac at the first
  try.
- **What it takes to beat Kiliac is not a fixed number.** The script won with 74 HP at level 25, and lost with almost
  100 HP at level 32. All winners had 12 wind (Wind Cutter Lv3) and 12 earth. Beyond that, luck plays a large part.

## How to repeat it

`python tests/playthrough.py 1 300` plays the finished run. The second number is the longest detour: 0 for the story
only, 100000 for everything. `python tests/report_playthrough.py` sums up the logs. A whole run takes about 40 minutes
on a fast computer.
