# Building and editing

[Documentation](README.md) · Project overview

This page goes from your own copy of the ROM to the disassembly, the tables and the web page, and back to a ROM. It also
says what can be changed in place, and where the limits are.

The repository holds no ROM and no disassembly. Both the tables and the disassembly are made from your own copy.

**Where to find the rest.** [REPOSITORY.md](REPOSITORY.md) says what each tool does. The formats are on the pages of
each subject, such as [MONSTERS.md](MONSTERS.md), [TEXT.md](TEXT.md) and [SAVE.md](SAVE.md).

**On this page:** [What you need](#what-you-need) · [Steps](#steps) · [Editing and rebuilding](#editing-and-rebuilding)
· [Adding a name](#adding-a-name) · [Limits](#limits)

## What you need

- Your own legally obtained copy of the US ROM: CRC32 `9AC27645`, MD5 `93ff3f6b4bfe0a138d8a8897899e8cb0`, SHA-1
  `deef2b6ba0c4e468b90e32ad28f62a32f56db413`
- Python 3.12 or newer. `pip install pillow numpy` for the web page and the music, and `pip install pyboy==2.9.1` for
  the enemy pictures on the web page
- [RGBDS](https://rgbds.gbdev.io) 1.0.4, and `make`
- [mgbdis](https://github.com/mattcurrie/mgbdis) 3.0

## Steps

1. Put the ROM in `rom/`. The name does not matter; the tools look for the right MD5.
2. Unpack mgbdis as `mgbdis-3.0/` in the repository's folder, or pass `--mgbdis` with the path of its `mgbdis.py`.
3. `python tools/regenerate.py` writes `disassembly/`, rebuilds the ROM from it and checks that it is identical.
4. For the data, in this order: `python tools/extract_data.py`, `python tools/dump_events.py`,
   `python tools/extract_music.py`.
5. For the inventories: `python tools/trace_code.py` (every routine), `python tools/rom_map.py` (every byte),
   `python tools/extract_graphics.py` (every picture), then `python tools/make_indexes.py`.
6. For the web page, in this order: `python tools/script_dump.py` (the dialogue), `python tests/make_state.py` and
   `python tests/photograph_monsters.py` (the enemy pictures, taken in an emulator), then `python tools/build_site.py`.
   Without the two scripts from `tests/`, the page is built without enemy pictures and says so.
   `python tools/build_site.py --with-music` writes `index_with_music.html` instead, which has a player for every song.
   It uses the recordings in `data/music/`, so it only works in this folder.

`rom/`, `disassembly/`, `mgbdis-3.0/`, `index_with_music.html` and the extracted pictures, music and scripts are in
`.gitignore`.

## Editing and rebuilding

After the steps above: `make -C disassembly`. It says whether the result is identical to the original.

- **Text:** `bank_014.asm` to `bank_018.asm`, and menus in `bank_006.asm`. Each message has a label, such as
  `Msg_17_6f84_kiliac`. `<line>` is a line break and `<page>` waits for a button. Type lowercase letters; the game shows
  them as capitals.
- **Sprites:** the PNG sheets in `disassembly/gfx/`, one per monster sprite set (named after the first monster that uses
  it) and one for all characters. Keep the size, and save them as indexed PNGs with the same four colours in the same
  order. The real colours are separate: 8 bytes at the `Palette_..` label after each set.
- **Monster stats:** `bank_008.asm`, one label per monster, such as `Monster_10_were_hare`. The layout is in
  [Monsters](MONSTERS.md).
- **Font:** `gfx/Font.png` and `gfx/Font_part2.png`.
- **Keep text the same length.** Pointers are still plain numbers, so a longer or shorter message moves everything after
  it. Pad with spaces if needed.
- `tools/regenerate.py` writes a fresh folder and renames the old one to `disassembly_old_<date>`. It does not carry
  over edits to text or sprites.

Tested 2026-12-19: changing one message and one sprite pixel changed only those bytes and the ROM checksum.

## Adding a name

Add a line to `labels/names.sym`, such as `0f:5529 CalculateSpellDamage`. Then run `python tools/regenerate.py` and
`python tools/make_indexes.py`. After editing a page, `python tools/docs_format.py` restores its layout, and with
`--check` it looks for broken links.

## Limits

- The disassembly rebuilds to a byte-identical ROM (same MD5) with RGBDS v1.0.4, checked 2026-12-19. This proves the
  bytes are right, not that every line is really code.
- Text, message tables, sprites, monsters and all routines have names. Small tables between routines may still be shown
  as instructions.
- Names marked "inferred" in `labels/names.sym` are best guesses.
