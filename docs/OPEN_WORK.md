# Open questions

[Documentation](README.md) · Verification

What is not known, not tested or not done.

**Where to find the rest.** [METHODOLOGY.md](METHODOLOGY.md) says what was tested, and how far each kind of statement
can be trusted.

**On this page:** [Not known](#not-known) · [Read from the code, not tested](#read-from-the-code-not-tested) · [Not
done](#not-done)

## Not known

- Whether bytes 3 and 32 of a map's header ever meant anything. No known code reads them.
- What a new cartridge had in its save memory. If it was all zeros, the game would offer three empty saves ([bug
  20](BUGS.md)).
- How the Japanese version differs. The Cutting Room Floor names a Super Game Boy border, a button to run and another
  title screen. Only the North American ROM was read.
- How the game looks and plays on an original Game Boy. The code for it is there.

## Read from the code, not tested

- The attacks of Solvaring, Nepty, Zelse, Fargo, Beigis, Lavaar and Guilty. They were worked out by running the game's
  own routines outside the game. [Monsters](MONSTERS.md#boss-attacks) marks them.
- Two rules about items: a Replica used in a story battle is lost, and a kill after a level-up gives no item.
- Names marked "(likely)" in [Functions and tables](FUNCTIONS.md).

## Not done

- **There is no C source.** This is a labelled disassembly. It rebuilds the ROM exactly, and every routine has a name
  and a description.
- **Pointers are plain numbers,** so text and data can only be changed in place. Turning the pointer tables into symbols
  would be the next step for anyone who wants to change the game.
- **Several online sources were not read,** because they block automated reading and no archived copy was found
  ([CREDITS.md](../CREDITS.md#found-but-not-read)).
