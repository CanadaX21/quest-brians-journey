# Story events

[Documentation](README.md) · Gameplay

The story is told by 31 small scripts. This page says how they are started and kept in order, what happens in each, what
each story flag changes, and what every command does. **It gives away the whole story.**

`tools/dump_events.py` writes each scene step by step, with its full dialogue, to `data/events.txt`.
`data/story_flags.csv` lists what each flag changes. Event and flag numbers are in hex.

**Where to find the rest.** [JOURNEY.md](JOURNEY.md) tells the story for a reader. [MAPS.md](MAPS.md) has the markers,
[TEXT.md](TEXT.md) the codes inside a message.

**How it is known.** Read from the code and the scripts. A test then played events 00 to 1c in an emulator, one at a
time. The maps, battles and key items all came out as listed, and the events marked "marker" did nothing until the flag
before them was set.

**On this page:** [How it works](#how-it-works) · [Every event](#every-event) · [Boat rides](#boat-rides) · [What each
flag changes](#what-each-flag-changes) · [Event commands](#event-commands)

## How it works

The story is **31 small scripts** in bank 05 (table at 05:4e49). Each one is a list of commands such as "walk", "show
message", "start battle" and "change map", run one after another by the code at 05:4493.

**Flags are the game's memory of the story.** Event 04 has flag 04 (at c155 + 04), and so on. The flag is set the moment
the event starts, and again when it ends, so an event normally runs only once. Everything else in the world looks at
those flags:

- **Maps** can be swapped for another version until a flag is set (table at 00:038b).
- **Characters** can disappear once a flag is set (first byte of their entry in the list at 03:7477).
- **Dialogue** can test a flag and say something different (text code `f7`).

**Three things start an event** (the only three places that call 00:1301):

1. **A new game** starts event 00 (07:45f9).
2. **Stepping on a marker** on the map (collision values `40`-`46`). This only works if the event's own flag is clear
   and the flag **just before it** is set (00:1156). That is what keeps the story in order.
3. **The `EVENT` code (`f4`) in a conversation.** It has no built-in order, only the flags the conversation tests. One
   event's own dialogue can start the next one this way.

## Every event

Events marked "marker" also need the previous flag. Map numbers are explained in [The world](WORLD.md).

### Part 1: Melrode and Dondoran

| Event | Where and how | What happens |
|---|---|---|
| 00 | New game, map 24 | Brian catches a monster outside at night and runs into Lavaar and Gabriel, who send him home. In the morning Cerius tells him the two have stolen a precious book, and sends him to town for news. |
| 01 | Marker, map 7 (Melrode) | Tim tries to Silence Brian. **Battle: Tim.** |
| 02 | Marker, map 12 | Brian's father Bart is missing. Grand Abbott has dreamed of the future and sends Brian on his quest. |
| 03 | Marker, map 45 (Dondoran) | Brian overhears Princess Flora. While the king receives a suitor for her, Solvaring breaks in and kidnaps her. **Battle: Kobold, Goblin, Kobold.** The king asks Brian to save her. |
| 04 | Marker, map 52 | **Battle: Solvaring**, a banished spirit tamer. Flora is freed and hands over the **Earth Orb**. |

### Part 2: Larapool and the north

| Event | Where and how | What happens |
|---|---|---|
| 05 | Talk to Morague, map 60, and say yes | Morague's boat is stopped by the pirate prince Kiliac. **Battle: Kiliac.** The sorceress Colleen chases the pirates off. |
| 06 | Talk to Leila, map 90 (Larapool) | Leila asks Brian to fetch a mermaid orb from Crystal Valley. Say yes and event 07 starts at once. Say no and she asks you to come back when you are ready. |
| 07 | Say yes to Leila, map 90 (in event 06, or by talking to her later) | She drains the water to open the cave to Crystal Valley for a short while. |
| 08 | Marker, map 180 | At a dead end Brian is swept away and wakes in Crystal Valley. Epona gives him the orb, warns him about the stolen Eletale Book, and sends him back. Larapool's fountain works again. |
| 09 | Marker, map 121 | A dragon tests Brian. **Battle: the dragon.** |
| 0a | Talk to Leonardo, map 78 (Normoon) | **Battle: Leonardo**, a rival. He says the spirit monk Zelse has stopped the wind. |
| 0b | Marker, map 84 | Zelse beats Leonardo, then faces Brian. **Battle: Zelse.** Brian gets the **Wind Jade**. Leila's orb is too weak, so Epona sends him towards the Isle of Skye, and Kiliac offers his boat. |

### Part 3: The Isle of Skye and Limelin

| Event | Where and how | What happens |
|---|---|---|
| 0c | Marker, map 133 (Kiliac's boat) | **Battle: Winged Sunfish.** On the island, Colleen admits that the Water Jewel was stolen and taken to the bottom of the lake. |
| 0d | Talk to Nepty, map 181 | **Battle: Nepty.** Brian gets the **Water Jewel**. |
| 0e | Marker, map 137 | Colleen sends Brian to Epona, who tells him to keep the jewel and gives him another orb for Leila. Larapool is safe. |
| 0f | Marker, map 123 | Lavaar, cursed by the Eletale Book, blocks the way. **Battle: Lavaar.** |
| 10 | Marker, map 124 | **Battle: Fargo.** Brian gets the **Fire Ruby**. |

### Part 4: Brannoch

| Event | Where and how | What happens |
|---|---|---|
| 11 | Marker, map 130 or 165 | The longest scene. King Beigis prepares for war. **Battles: Lavaar, twice.** Dying, Lavaar explains that he used Gabriel to steal the book, and that Shannon then invited him to experiment with it in Baragoon. Beigis fires a cannon at the monastery, which floats into the air. Bart dies saving Brian and Leonardo. Epona says the true enemy is the evil sealed in the monastery. Shannon says the mirror held by Shilf can open the way. Flora and Leonardo join Brian. |
| 12 | Marker, map 144 (desert ruins) | **Battle: Shilf**, who guards the mirror. It needs repair. |
| 13 | Marker, map 35 (Dondoran) | Clay can repair it, but needs a dragon's scale. |
| 14 | Marker, map 121 | The dragon wants a fight before helping. **Battle: the dragon**, stronger than before. |
| 15 | Marker, map 35 (Dondoran) | Clay repairs the mirror. Kiliac brings everyone to the Isle of Skye, where Leila performs the Rite of Lights and sends Brian, Flora and Kiliac to Brannoch Castle. **Battle: Guilty.** |
| 16 | Marker, map 126 (throne room) | **Battle: Beigis.** The secret door behind the throne opens. |

### Part 5: Mammon

| Event | Where and how | What happens |
|---|---|---|
| 17 | Marker, map 183 | Shannon reveals that she gave the four bosses their power so that Brian would grow strong by beating them. She hands over the **Eletale Book**. |
| 18 | Marker, map 193 | Shannon gives Brian the **Dark Gaol Key**. The Spirit of Stone offers one last rest. |
| 19 | Marker, map 194 | **Battle: Mammon.** Mammon crumbles, Shannon is freed, and Epona brings the friends home. The credits play over earlier places in sepia, then the game restarts. |

## Boat rides

Once event 05 is done, Morague's boat uses three short scripts that can be repeated, because each one clears its own
flag:

| Event | Talk to Morague on | Takes you to |
|---|---|---|
| 1a | map 60 (after flag 05) | map 62 |
| 1b | map 64 (after flag 0d) | map 159 |
| 1c | map 160 | map 59 |

Morague also stands on maps 62, 63 and 159, but there you can never talk to him: the game marks him as someone without a
conversation ([Characters](CHARACTERS.md#characters-on-a-map)).

## What each flag changes

| Flag | Lets these events start | Maps | People who leave | New lines |
|---|---|---|---|---|
| 00 | 01 | - | - | - |
| 01 | 02 | map 10 replaces map 200 | Bart on map 11; Edgar on map 7; horse on map 11 | - |
| 02 | 03 | map 206 (Melrode) replaces map 201 | - | 14 |
| 03 | 04 | map 40 (Dondoran) replaces map 203 | - | 6 |
| 04 | - | map 55 replaces map 56; map 43 (Dondoran) replaces map 42 | Shannon on map 58 | 17 |
| 05 | - | - | Shannon on map 60 | 1 |
| 06 | 07 | - | - | 1 |
| 07 | 08 | map 100 replaces map 99 | - | 1 |
| 08 | 09 | map 120 replaces map 204 | - | - |
| 09 | - | - | Shannon on map 95 | - |
| 0a | 0b | map 67 (Normoon) replaces map 202 | Leonardo on map 78 | - |
| 0b | 0c | map 62 replaces map 63 | Leonardo on map 76; Shannon on map 77 | 11 |
| 0c | - | - | - | - |
| 0d | 0e | - | Nepty on map 181 | 1 |
| 0e | 0f | - | - | - |
| 0f | 10 | - | - | - |
| 10 | 11 | - | Shannon on map 113 | 10 |
| 11 | 12 | map 205 (Brannoch) replaces map 172; map 206 (Melrode) replaces map 0 | Shannon on map 169 | 1 |
| 12 | 13 | - | - | - |
| 13 | 14 | - | - | - |
| 14 | 15 | - | - | - |
| 15 | 16 | - | - | 2 |
| 16 | 17 | - | - | - |
| 17 | 18 | - | Flora on map 183; Kiliac on map 183; Shannon on map 183 | - |
| 18 | 19 | - | Flora on map 193; Kiliac on map 193; Shannon on map 193 | - |

- Shannon, Flora and Kiliac on maps 183 and 193 reuse Nepty's text entry as a placeholder. They are identified by their
  sprite numbers.
- "New lines" counts the people whose dialogue tests that flag. `data/story_flags.csv` names them.
- No later story event tests flags 04, 05, 09 or 0c. Flag 04 still matters, because it opens the way on (see below), and
  flag 05 decides which boat scene Morague plays. Flag 09 only makes Shannon leave map 95, and nothing is known to read
  flag 0c.

### How the swapped maps control the route

Comparing both versions of each map shows what a flag opens or closes:

| Flag | Map | What changes |
|---|---|---|
| 01 | 10 | The locked door to map 12 opens |
| 02 | 206 (Melrode) | The way out to the field (map 26) opens |
| 03 | 40 (Dondoran) | Hew moves from 31,10 to 28,11 |
| 04 | 43 (Dondoran) | A passage to map 51, a room with three chests, opens |
| 04 | 55 | The locked door to the field (map 59) opens |
| 07 | 100 | The water is gone and the cave to map 180 is open |
| 08 | 120 | A blocked area becomes walkable (81 tiles) |
| 0a | 67 (Normoon) | The locked door to map 74 opens |
| 0b | 62 | The broken bridge is repaired |
| 11 | 205 (Brannoch) | The way to map 165 closes |
| 11 | 206 (Melrode) | The door to map 10, the monastery, locks for good |

## Event commands

The number is the command's first byte. Positions are 2-byte pixel values. Directions are 1 right, 2 left, 3 up, 4 down.

| Command | Bytes after it | What it does |
|---|---|---|
| 00 | slot, x, y, look, direction, own number | A character appears. With the number a4 nobody can talk to it |
| 01 | slot, distance, side it faces, direction, speed | A character walks distance x speed pixels, or just turns when the distance is 0. It can face one way and move another [tested: 89 walks in three scenes]. Several in a row move together |
| 02 | message number | Shows a message from the event's list at 05:7922 |
| 03 | slot | Removes a character |
| 04 | left?, distance, up?, distance, speed | Moves the camera |
| 05 | frames | Shakes the screen |
| 06 | times, speed | Flashes the screen |
| 07 | 0 or 1 | Fades the colours to black, or back |
| 08 | map, 2 options, then `11` and Brian's position, then `00` and characters | Changes the map |
| 09 | battle number | Starts a scripted battle (list at 08:4527) |
| 0a | count, first column | Paints over columns of the map, one at a time |
| 0b | 0, 1 or 2 | Runs shared scene 0 or 1 (the dragon's entrance and exit); 2 returns |
| 0c | number | Plays a sound or music |
| 0d | flag, then 0, or 1 and a map | Sets the flag and ends the event |
| 0e | - | Waits for walking characters before starting the next ones |
| 0f | 0 or 1 | Hides or shows Brian |
| 10 | distance, side he faces, direction counted from 0, speed | Brian walks or turns, by the same rules. Unlike the others he can be stopped: bumping into a character ends the walk (04:435f), and at a wall the distance runs out while he stays where he is [tested] |
| 11 | x, y, direction | Places Brian |
| 12 | frames | Waits |
| 13 | 0 or 1 | Fades the screen in or out |
| 14 | - | Closes the text box |
| 15 | item | Gives a key item, counted from the Earth Orb |
| 16 | - | Restarts the game |
| 17 | slot, left?, distance, up?, distance | A character glides without walking |
| 18, 19 | flag | Sets or clears a flag |
| 1a | - | Brian strikes a pose |
| 1b | - | Brian can walk through walls until the map changes |
| 1c | left?, distance | Brian leaps sideways |
| 1d | 0 or 1 | Keeps the music playing across map changes |
| 1e | - | Fades out the music |
| 1f | - | Writes the word "fin" in the corner of the last credits picture, dot by dot, in 128 frames |
| 20 | 0 or 1 | Sepia flashback colours |
| 21 | 0 or 1 | Brian's shadow |
| 22 | height, speed | Brian jumps |
| 23 | - | Turns the window layer off |
| 24 | slot, 0 or 1 | A character dissolves and vanishes, in 80 frames. The second value says how its pictures are stored: 4 or 8 tiles per direction |
| 25 | slot | Freezes a character's picture, so that it stays still while it dissolves. It marks the sprite object as one to skip (00:2379) |
| 26 | element | Raises one element level |
| 27 | as 08 | Like 08, but used for the ending |
