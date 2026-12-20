# Architecture: how the game runs

[Documentation](README.md) · Project overview

This page follows the program from one frame to the next: the main loop, the game's states, the menu and the title
screen, the interrupts, and the random numbers.

**Where to find the rest.** [FUNCTIONS.md](FUNCTIONS.md) lists every routine, [MEMORY.md](MEMORY.md) the variables. Each
system has its own page: [BATTLE.md](BATTLE.md), [MAPS.md](MAPS.md), [EVENTS.md](EVENTS.md), [TEXT.md](TEXT.md),
[AUDIO.md](AUDIO.md), [SAVE.md](SAVE.md).

**How it is known.** Read from the code. [tested] marks what was also seen in the running game.

**On this page:** [The main loop](#the-main-loop) · [Game states](#game-states) · [The menu and the title
screen](#the-menu-and-the-title-screen) · [Interrupts](#interrupts) · [Calling code in another
bank](#calling-code-in-another-bank) · [Random numbers](#random-numbers) · [Screen effects](#screen-effects) · [Other
consoles](#other-consoles)

## The main loop

The loop is at 00:0205. Each pass:

1. Reads the buttons (00:03cd). Held buttons go to d57e, newly pressed ones to d57f: A, B, Select, Start, right, left,
   up, down from bit 0 to 7.
2. Runs the current **game state** through a jump table (00:030f).
3. Adds 1 to a counter at d522, which some random choices use.
4. Waits for the screen to finish drawing. The VBlank routine (00:0244) then copies sprites, colours and changed tiles
   to video memory.
5. Updates the music (00:022e), unless d1eb is set. So music also runs at about 60 steps a second [tested].

There is exactly one pass per screen frame, about 60 a second [tested]: 600 passes in 600 frames.

A timer interrupt (00:02e3) can update the music too, 64 times a second. It only runs while a map loads and the screen
is off (00:0f39), so the music does not stop. The game runs in double-speed mode on a Game Boy Color [tested].

## Game states

d586 holds the state. The table at 00:0313 has one routine for each:

| State | Routine | What it is |
|---|---|---|
| 0 | 00:2bc4 | Loads a map |
| 1 | 00:2e81 | Walking around, talking and story events |
| 2 | 00:2f87 | Loads a battle |
| 3 | 00:31b7 | Battle |
| 4 | 00:3ca1 | Menus, saving and loading (bank 06) |
| 5 | 00:1378 | Title screen (bank 07) |
| 6 | 00:1386 | The GAME OVER screen (bank 11), then back to the title |

Inside a state, d58b holds a smaller step. In state 1:

| Step | What happens |
|---|---|
| 0 | Fading in or out |
| 1 | Walking |
| 2 | Text on screen |
| 3 | Spell menu |
| 5, 7 | Story event |
| 6 | Choosing an element after touching a spirit |
| 8 | The effect before a battle |
| 9 | The lottery, and the pigeon with the result |

To change state, the game sets d5d2 to `8f` (fade to white) and puts the next state and step in d58c and d58d. `0f`
fades back in. Both take 15 passes, a quarter of a second (04:56f8). After a defeat the picture fades to black instead,
one step every 6 passes (00:33a5).

**Restart:** holding exactly A, B, Select and Start restarts the game, anywhere (00:0fac, 06:49c2) [tested].

## The menu and the title screen

In the menu, d376 is the page: 0 the main page, 1 items, 2 wings, 3 saving, 4 valuables (06:4000) [tested]. Loading a
game is a separate screen (06:57da). The percentages next to HP, MP, agility and defence are the [growth
counters](BATTLE.md#growth). The one next to ELEMENT is the progress to the next level (c13e). After a direction moves
the cursor, all directions are ignored for 20 frames, so quick second taps get lost. Sound mode plays all 23 songs,
numbered 0 to 22 (table at 06:597d).

The title screen runs through 13 small steps kept in d51a (table at 07:4007). From the first logo to the LOAD / START
choice takes about 12 seconds [tested]:

| Step | What happens |
|---|---|
| 0-3 | The Sunsoft logo, then the Imagineer logo, 1.5 seconds each. A button skips both. Step 0 also checks the saves: with a valid one, LOAD comes first |
| 4, 5 | The game's logo slides up, about 5 seconds, with song 86 |
| 6, 7 | Fades to and from white |
| 8, 9 | The rest of the picture appears bit by bit, or at once after a skip |
| 10 | START / LOAD. Buttons do nothing for the first 2 seconds. The game waits here for ever; there is no demo |
| 11, 12 | The [opening story](JOURNEY.md#the-opening-story) scrolls by, 95 seconds. It cannot be skipped, but holding A makes it 8 times as fast |

**GAME OVER** (11:6d0f) takes 7.4 seconds, or 3 with A held, and then restarts the game.

## Interrupts

| Interrupt | Handler | What it does |
|---|---|---|
| VBlank | 00:0244 | Once per frame. Chooses a drawing routine by game state (d586) and step (d58b), then sets the scroll registers, copies the sprite list (routine in high memory at ff80) and stirs the random number |
| LCD line | 00:02c9 | Only when c523 is set: jumps to the address at c52b. Used for effects in the middle of the screen, such as GAME OVER |
| Timer | 00:02e3 | Can update the music, but is normally switched off |

The drawing routines for the steps of a map or battle are 00:37ef, 380c, 38a5, 393a, 3960, 39b4, 3b3f, 3b68, 3b98 and
3bae.

## Calling code in another bank

The game writes the bank number to 2000 and to its own copy at d5b7, then calls the address. d5b5 remembers which bank
to return to.

## Random numbers

The main routine (00:064c) replaces d82c with five times itself plus one, and returns the old value times five plus one.
It is not very random alone, so the VBlank routine keeps mixing other values into it. The numbers start from the
checksum of the first save slot, which the game reads at a356 when it starts (00:01a4).

The VBlank routine only mixes between two passes of the main loop. So **random values taken right after each other are
linked**: each is always 5 times the last plus 1. That has real effects on who drops items
([Battles](BATTLE.md#the-course-of-a-battle)) and on how long spells last: Silence for 2, 4 or 5 turns but never 3, and
Magic Barrier always for 3. There is a second, unused random routine at 00:065a.

Because the lowest bit of the sequence just alternates, "1 in 2" choices only vary because other code uses the same
numbers in between.

## Screen effects

- **Line effects** (00:037d): while c523 is set, the LCD interrupt runs on every line. Type 0 waves the picture
  sideways, 1 up and down, 2 both. Magma Ball, Ice Wall, Restriction and a defeat use them. The wave tables are at
  22:79b0. Types 3 to 6 exist but are never started, and 6 could not work.
- **Shaking** (d5e0) moves the picture round a square of 2 pixels (00:191c).
- **The spell window** is drawn by 8 small routines in bank 1a (from 1a:5f00).

## Other consoles

- **An original Game Boy** can run the game: the header allows it (00:0143 = `80`), the game checks which console it is
  on (fffe), and fades have grey versions. This has not been tried.
- **The Super Game Boy** is not supported. Code and a border for it are in the ROM, but unused
  ([Leftovers](LEFTOVERS.md#super-game-boy-support)).
