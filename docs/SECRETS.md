# Secrets, tricks and oddities

[Documentation](README.md) · For players

The cheat, what helps, what goes wrong, and the strange things that come from mistakes in the game.

**Where to find the rest.** [BUGS.md](BUGS.md) lists the mistakes with their addresses, [LEFTOVERS.md](LEFTOVERS.md) the
unused content.

**On this page:** [A cheat](#a-cheat) · [Tricks that help](#tricks-that-help) · [Mistakes that hurt
you](#mistakes-that-hurt-you) · [Oddities](#oddities) · [Left over in the ROM](#left-over-in-the-rom)

## A cheat

On the title screen, put the cursor on START and wait two seconds. Press **Select 16 times, Up 8 times, Down 8 times,
then Start**. You begin with 500 HP and MP, every element at 50, the warrior's gear and a full bag. It was tested and
works, and it is handy for exploring.

## Tricks that help

- **Lottery:** the draw happens when the pigeon lands. Save just before that and load if you lose.
- **Training MP:** use spells that hit many times, such as Wind Cutter Lv3.
- **Wind Bomb:** stand close beside or below a large enemy and it hits 4 times instead of 2.
- **Power Staff, Spirit Armor or Evade Lv2, then Invalidity:** because of a mistake, part of the bonus stays for the
  rest of the battle.
- **Rock Lv3** ends your turn twice because of a mistake, so the steps you walked before it count double for agility.
- **Compression lasts for the whole battle.** It never wears off, and casting it again halves the enemy's attack once
  more.
- **Avalanche** falls around you, not around the enemy. Right beside an enemy it hits 5 to 7 times, from far away never.
- **Escape and Ice Knife** work earlier if the last press is wind: water, earth, wind and water, water, wind.

## Mistakes that hurt you

- **Power Staff, Spirit Armor and Evade Lv1 make you weaker in the end.** When they wear off, the game takes away more
  than it gave, until the battle is over. The level 2 versions are fine. The Silver Amulet works like Spirit Armor Lv1,
  so it should have the same problem.
- **Travel spells cost MP even when they cannot work.**
- **A Fire Ball near the left edge gets lost,** because the first one always starts to the left.
- **Evade and Wind Walk together** leave your agility lower than before.
- **Even the "certain" lottery prize** fails 1 time in 256.

## Oddities

- **A chest that changes.** One chest in Connor Forest holds spirit gemstones, but only until you beat Solvaring. After
  that the same chest holds a Dew Drop.
- **Two spirits that are really one.** A spirit behind the houses in Larapool and one in Windward Forest share a number,
  so taking one removes the other.
- **The lucky spirit.** The one in the hut beside the monastery has no number of its own. The game reads one from the
  wrong place, and it happens to work.
- **The door that is not a door.** The back door of Brannoch Castle only starts a story scene. Before that scene is
  ready, a bug keeps it shut.
- **The missing bass.** The song in the forests and Brannoch has a bass line that never plays. `tools/make_bass_fix.py`
  makes a repaired copy from your own ROM.
- **Morague everywhere.** The boatman also stands in three other places, but the game marks him there as someone who
  does not talk.
- **Extinction shows "512"** over the enemy although it does no damage.
- **Press A, B, Select and Start together** and the game restarts, from anywhere.
- **Missing spaces.** Lines such as "what are you doinghere" happen because a full line of 18 letters runs straight into
  the next.

## Left over in the ROM

- **Support for the Super Game Boy,** with a border that this version never shows: rows of crude heads that look like
  Brian and Princess Flora. The Japanese version is said to show a different one.
- Japanese text at the end of the menus. It says the same as the English text that replaced it. The letters Ä, Ö, Ü and
  ß are there too, perhaps for a German version.
- A routine that erases all three saves, and an older version of the valuables page.
- Two story scripts that nothing starts: the credits on their own, and Brian jumping on the spot.
- Code for boat landing places that no map uses, and one enemy behaviour that no enemy uses.
- Four sound effects without any known use.
