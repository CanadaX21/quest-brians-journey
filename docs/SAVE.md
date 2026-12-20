# Saves

[Documentation](README.md) · Storage and memory

The cartridge has 8 KB of memory that a battery keeps alive, with **three save slots** of 856 bytes. This page says what
a slot holds, how the game checks it, and how to edit one.

**Where to find the rest.** [MEMORY.md](MEMORY.md) has every variable that a slot copies,
[ARCHITECTURE.md](ARCHITECTURE.md) the menu that saves and the title screen that loads.

**How it is known.** Read from the code. [tested] marks what was also compared with a real save.

**On this page:** [A slot](#a-slot) · [The most useful bytes](#the-most-useful-bytes) · [Editing a
save](#editing-a-save)

## A slot

The slots are at a000, a358 and a6b0.

| Bytes | What it is |
|---|---|
| 0-853 | An exact copy of memory c100-c455 [tested] |
| 854-855 | The sum of those bytes, big-endian [tested] |

There is no other protection. A slot whose sum is wrong counts as empty. Saving is at 00:3c65, loading at 00:3c2c, the
sum at 00:3c8e and the check of all three slots at 00:3bf7.

**A bug:** a slot full of zeros counts as valid, because the sum of zeros is zero. Loading it gives a broken game with 0
HP [tested]. Whether the memory of a new cartridge looks like this is not known.

## The most useful bytes

Counted from the start of a slot. Subtract c100 from a memory address to get the byte.

| Byte (hex) | What it is |
|---|---|
| 00, 02 | Maximum MP, MP |
| 04, 06 | Maximum HP, HP |
| 08, 0a, 0c | Agility, defence, attack |
| 0e-11 | Fire, wind, water and earth levels |
| 12, 13-26 | Number of items, then the 20 item numbers |
| 27-36 | Key items: 6 wings, 6 story items, Badge, Staff, Cape, Orchestra. 1 means you have it |
| 38 | Spirit gemstones |
| 3a-3d | Growth counters: HP, MP, agility, defence |
| 37, 39 | Lottery: 0 nothing, 1 waiting for the pigeon, 3 a prize is in the mailbox; steps left |
| 3e | Progress to the next level in percent |
| 3f, 41 | Experience, level |
| 42, 44, 46, 48 | Map, horizontal and vertical position in pixels, direction |
| 49, 4f | Where the Return and Exit spells take you: map and position |
| 55-73 | Story flags 00-1e |
| 155, 255 | One byte for each chest and field spirit. Bit 0 is set once it is opened or used. A chest's other bits are working values |

## Editing a save

Change the bytes, then write the new sum. Any hex editor will do: add up bytes 0 to 853 of the slot, keep the last four
hex digits, and store them in bytes 854 and 855, the higher byte first.
