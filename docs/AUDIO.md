# Sound and music

[Documentation](README.md) · Presentation

This page says how the sound engine works, which song plays where, and how songs, effects and instruments are stored.
Numbers are in hex unless they are times.

**To listen:** `tools/extract_music.py` writes every song as MIDI and as a recording, and every sound effect as a
recording, to `data/music/`. The recordings come from a small imitation of the Game Boy's sound chip, so they are close
to the real sound but not exact. They are mono, and play the intro and one loop. The instruments in the MIDI files are
this project's choice, because the game only stores settings of the sound chip.

**Where to find the rest.** [ARCHITECTURE.md](ARCHITECTURE.md) says when the engine runs, [BUGS.md](BUGS.md) lists its
two bugs with the others, and `data/songs.csv` has the exact maps, battles and events of each song.

**How it is known.** Read from the code and the song data. The speed, the missing bass line and the vibrato were also
tested in the running game.

**On this page:** [A missing bass line](#a-missing-bass-line) · [Songs](#songs) · [Sound effects](#sound-effects) · [How
it works](#how-it-works) · [The format](#the-format) · [Unused data](#unused-data)

## A missing bass line

**The forest and Brannoch song (91) plays without its bass in the original game.** The bass track is in the ROM,
complete, at 02:5100. It loops after exactly the same time as the song's other channels, and ends exactly where the next
one begins.

It is silent because of how the game loads a song (00:1206). To check whether a channel exists, it only looks at the
**low byte** of the channel's address. This track happens to sit at 51**00**, so the game takes it for "no channel". It
is the only track in the game with that problem.

The track never chooses a wave shape, but neither do five songs that work, such as the boss battle. They use whatever
shape is loaded, which is shape 1 from start-up unless another song changed it. Only song 87 uses a different one.

`song_91.wav` is what the game plays. `song_91_with_missing_bass.wav` is how it sounds with the track included.

**`tools/make_bass_fix.py` makes a fixed copy from your own ROM.** It copies the track to free space at 02:5e50, points
the song's header (02:4fec) to it, and updates the ROM's checksum. Nothing else is changed.

Tested in an emulator (PyBoy 2.9.1) on 2026-12-19 by playing song 91 for 40 seconds in both versions. In the original
the wave channel never starts. In the fixed copy it plays all the way through. The first 90 seconds after switching on
look identical in both. The fixed copy has also been played in SameBoy, with no problems noticed.

## Songs

| Song | Where | Loop | Channels |
|---|---|---|---|
| 81 | Open fields, and Morague's boat trips | 48 s | square 1, square 2, wave, drums |
| 82 | Dondoran Castle (maps 40-51) and buildings in Limelin (145-158) | 32 s | square 1, square 2, wave |
| 83 | Random battles, and battles 1, 5, 7, 9 | 47 s | square 1, square 2, wave, drums |
| 84 | Houses and inns outside the towns | 66 s | square 1, square 2, wave |
| 85 | Isle of Skye | 68 s | square 1, square 2, wave |
| 86 | Title screen | 32 s, after a 26 s intro | square 1, square 2, wave, drums |
| 87 | Load-game screen, opened from the title | 39 s | square 1, square 2, wave, drums |
| 88 | Sad scenes in events 11 and 19 | 56 s | square 1, square 2, wave |
| 89 | Brannoch Castle and the final area | 30 s | square 1, square 2, wave, drums |
| 8a | The cave to Crystal Valley (map 180) | 37 s | square 1, square 2, wave |
| 8b | The final battle (18) | 64 s, after a 5 s intro | square 1, square 2, wave, drums |
| 8c | Ending and credits | 102 s | square 1, square 2, wave |
| 8d | Boss battles 2, 3, 4, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 19 | 21 s | square 1, square 2, wave, drums |
| 8e | The monastery | 62 s | square 1, square 2, wave |
| 8f | Dondoran and Normoon | 119 s | square 1, square 2, wave, drums |
| 90 | Melrode, Larapool and Limelin | 26 s, after a 26 s intro | square 1, square 2, wave, drums |
| 91 | Forests and Brannoch | 39 s | square 1, square 2 (**wave silent by mistake**) |
| 92 | Dangerous places (maps 52, 121, 129, 204) and tense scenes | 15 s | square 1, square 2, wave |
| 93 | Ten smaller maps (74-76, 117-119, 125, 126, 131, 181), and events 00 and 01 | 30 s | square 1, square 2, wave |
| 94 | Caves (maps 53, 120, 122-124) | 39 s | square 1, square 2, wave |
| 95 | Epona's home, and part of the ending | 36 s | square 1, square 2 |
| 96 | Desert ruins (142-144) | 30 s | square 1, square 2 |
| 97 | On board a boat (132-135) | 36 s | square 1, square 2, wave, drums |

- Battle numbers are the scripted battles in `data/battle_groups.csv`.
- "Where" is a summary. `data/songs.csv` has the exact maps, battles and events.
- Battles set their own music. Afterwards the map loader sees that the current song is not the map's own and starts it
  again (00:2c6c).

## Sound effects

There are 37, numbered 01 to 25. `data/sounds.csv` lists where each one is used. The ones whose meaning is clear from
the code:

| Sound | When |
|---|---|
| 01 | choosing something |
| 02 | moving the cursor |
| 07 | getting an item |
| 15 | a battle begins, or magical travel in events 08, 0e and 15 |
| 16 | not allowed |
| 18 | resting at an inn or healer |

Sounds 11, 23, 24 and 25 have no known use. Sound 23 is a drum roll of about 10 seconds.

## How it works

- The sound code is in bank 01. The main loop calls it **once per screen frame**, 59.7 times a second (00:022e,
  01:4175), and all lengths are counted in these ticks. A timer can do the same 64 times a second (00:02e3), but it is
  normally switched off.
- There are 8 channels: 4 for music and 4 for sound effects. They share the Game Boy's two square waves, wave channel
  and noise channel. While a sound effect uses one, the music keeps counting there but is not heard.
- `PlaySound` (00:11a8) takes a number: 01-25 for sound effects, 81-97 for songs, 80 to stop the music.
- Songs 81-8b are in bank 01, and 8c-97 in bank 02 (00:11c9).

## The format

The table at 01:727f has one address per song, and the one at 01:7235 one per sound effect. Addresses here are
**little-endian**, unlike the game's text and maps.

Each starts with four addresses: square 1, square 2, wave and drums (00 for none). Each channel starts with 4 bytes of
sound chip settings, followed by commands:

| Command | Bytes after it | What it does |
|---|---|---|
| 00 | length | Rest |
| 01 | length | Rest, but very quiet instead of silent |
| 02-4f | length | Note. 02 is the C two octaves below middle C, and each step is a semitone. The wave channel sounds an octave lower |
| 50-57 | - | How long notes sound: 50 full, 51 one tick short, 52 half, 54 two ticks short |
| 60-67 | value | Writes a sound chip setting of this channel |
| 70-73 | value | Writes a shared sound chip setting, such as left/right |
| 80-9f | - | Chooses an instrument |
| a0-af | - | Chooses a wave shape for the wave channel |
| b0 | - | Marks where the loop starts |
| b1 | - | Start of a repeat |
| b2 | - | End of the repeated part. The second time, jumps past b3 |
| b3 | - | End of the first ending, go back to b1 |
| b4, b5 | - | Meant to switch vibrato on and off, but a bug keeps them from working (see below) |
| b6 | length | Holds the last note |
| b7 | address | Jumps to another address |
| b8 | - | Fades the music out |
| f0 | - | End |
| ff | - | Back to the loop start |

The songs never use 60-67, b4-b8 or the plain jump, so those have only been read, not seen in use.

**The vibrato bug** (01:479c). The code looks for the on/off flag in the wrong register. So whether the pitch moves has
nothing to do with the flag, and notes in songs 83 and 8a wobble slightly by accident [tested: the pitch moved in 528 of
1,720 updates with the flag on, and once with it off]. The recordings made by `tools/extract_music.py` do not have this
wobble.

**Drums** work differently. The channel is a list of pattern numbers, and each pattern (table at 01:7414) is a list of
drum sounds and lengths. The drum sounds are at 01:7402.

**Instruments** (table at 01:72ad) are lists of three bytes: tone, volume and ticks. `fe` marks a spot and `ff` goes
back to it, which is how notes keep a steady or wobbling tone.

## Unused data

Two small pieces of song data are not used by anything: 13 bytes at 02:4add, and 16 bytes at 01:59e7.
