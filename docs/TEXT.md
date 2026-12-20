# Text: encoding, control codes and messages

[Documentation](README.md) · Presentation

This page says how dialogue is stored and encoded, what the codes inside a message do, and how the game finds the
message it shows. `tools/script_dump.py` writes the whole script from your ROM.

**Where to find the rest.** [CHARACTERS.md](CHARACTERS.md) says when a person can be spoken to, [EVENTS.md](EVENTS.md)
how a scene shows its messages, and [LEFTOVERS.md](LEFTOVERS.md#japanese-text) what is left of the Japanese text.

**On this page:** [Encoding](#encoding) · [Control codes](#control-codes) · [How a message is
found](#how-a-message-is-found) · [Oddities](#oddities)

## Encoding

Letters are ASCII + 8 (`69`-`82` = a-z). Digits are `83`-`8c` = 0-9.

`97` space, `d3` . `d4` , `90` ? `8f` ! `91` - `9a` ' `95`/`96` [ ], `d6`/`d7` < >, `d9` : `da` ; and `db`-`de` are the
arrows down, up, right, left.

The font at 22:6ec0 is in the same order, so every symbol above has been checked against it. Codes `00`-`68` are
Japanese kana. The text routine still knows how to write Japanese: codes `9b`-`cd` draw a kana with a voicing mark in
the row above it (00:292e). In the font, `9c`-`9f` are the German letters Ä, Ö, Ü and ß, which the English text never
uses. [Leftovers](LEFTOVERS.md#japanese-text) has the Japanese menu text that is still in the ROM.

The text box holds three lines of 18 letters. The opening story at 07:732d has its own code: `6a`-`83` = a-z, `98`
space, `fe` next line.

Some lines seem to be missing a space ("doinghere"). A full line wraps by itself, so no line break is stored.

## Control codes

Dispatcher at 00:25d9. Addresses inside text are **big-endian**, unlike normal Game Boy pointers.

| Code | Name in dump | Bytes after it | What it does | Handler |
|---|---|---|---|---|
| f2 | MAP_MUSIC | - | Starts the map's song again, after the resting tune | 00:266e |
| f3 | HEAL | - | Restores all MP (c100 to c102) and HP (c104 to c106) | 00:267d |
| f4 | EVENT | nn | If flag c155+nn is clear, sets it and starts an event. Otherwise skipped | 00:26b1 |
| f5 | GIVE_ITEM | nn | Below 10: adds to the item list (20 slots at c113). 10 and up: sets c127+(nn-10) | 00:2741 |
| f6 | IF_ITEM | nn, A, B | Goes to B if you have the item, otherwise A | 00:26f5 |
| f7 | IF_FLAG | nn, A, B | Goes to B if flag c155+nn is set, otherwise A | 00:26d8 |
| f8 | WAIT | nn | Waits nn ticks | 00:2796 |
| f9 | STOP | - | Stops the text | 00:2912 |
| fa, fb | FADE_IN, FADE_OUT | - | Fade the screen in or out, as at inns | 00:27bb, 00:27c2 |
| fc | CHOICE | A, B | Two-way choice: A for the left option (yes), B for the right (no) | 00:27d3 |
| fd | (new line) | - | Line break | 00:2891 |
| fe | `[button]` | - | Waits for a button, then starts a new page | 00:28d3 |
| ff | `[end -> X]` | X | Ends the message. X becomes what this character or chest says **next time** | 00:2904, 00:2a41 |

`f9` and `f4` are sometimes followed by an address too.

## How a message is found

1. Story events: 05:7922 has one pointer per event, to that event's list of messages. The event number is at d2c3.
2. Each list entry is the address of a message.
3. Events 00-10 read from bank 16; events 11 and up read from bank 17 (05:45ce).

Characters get their first text pointer from the map's character list (03:7477). Characters and chests then keep it in
memory, where `ff` updates it. Signposts use a table at 14:462f.

## Oddities

- Events 06/07 list messages 7c3c and 7cdc, which are empty in bank 16. The scripts never show them: they are Leila's
  conversations in bank 14, which start those events.
