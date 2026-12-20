# The world: places, and how they join

[Documentation](README.md) · World and combat data

This page lists every place with its maps, people, chests, spirits and exits, and says how Brian gets around.

The game names few places and no maps. So many names here are this project's, or the ones players took over from *Quest
64* ([Background](research/BACKGROUND.md#place-names)).

**Where to find the rest.** [JOURNEY.md](JOURNEY.md) takes the places in story order. [MAPS.md](MAPS.md) says how a map
is stored, [ITEMS.md](ITEMS.md) what the chests hold, and [EVENTS.md](EVENTS.md) which story event opens which way.

**How it is known.** Counted: `tools/make_indexes.py` writes the long list from `data/`. A script walked through every
exit and opened every chest.

## Getting around

Byte 36 of each map header is the kind of map. It decides which travel magic works.

| Kind | Maps | Return spell | Exit spell | Wings |
|---|---|---|---|---|
| 0 | 15 town maps | no | no | yes |
| 1 | 7 field maps | yes | no | yes |
| 2 | 24 dungeons and forests | no | yes | no |
| 4 | 162 interiors and others | no | no | no |

- If a spell does not work on the kind of map you are on, nothing happens but **you still lose the MP**.
- **Return** (c149) takes you to where you arrived when you last left a kind 0 map. **Exit** (c14f) takes you to where
  you arrived when you last left a kind 0 or 1 map (10:49bc, 00:111d).
- Each wing works once and is then gone. You can get another from whoever gave it to you.
- The wings give certain names for six maps: Dondoran is map 29, Normoon is map 67, Larapool is map 90, Limelin is map
  101, Brannoch is map 205, Melrode is map 206.
- **A door that only works as a story scene:** exit 3 of map 165, the back door of Brannoch Castle, which leads to
  map 130. You can only get to it from Brannoch before event 11, and stepping in front of it starts that event once flag
  10 is set. Before that, a bug keeps it shut ([bug 3](BUGS.md)).
- Signposts are collision values `82`-`88`, in the order of the table at 14:462f. `81` is a counter you can talk across,
  and `8f` is the mailbox.

## Every place

Written by `tools/make_indexes.py` from `data/`. A place can have several versions that the story swaps
([Maps](MAPS.md)); this list shows the one you normally see.

<!-- generated:world -->

### Melrode Monastery

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 10 | The monastery grounds | - | - | - | Melrode (206), Main hall (12), Bart's hut (11) | - |
| 11 | Bart's hut | - | Horse, Bart | Spirit (9, 14) | The monastery grounds (10) | - |
| 15 | Rooms, with Brian's mailbox | - | - | - | Main hall (12), Fergus's place (16), A room (17), A room (18), A room (20), A room (199) | - |
| 12 | Main hall | - | Marmaduke | - | The monastery grounds (10), Kitchen (13), Rooms, with Brian's mailbox (15), Cerius's chapel (14) | 02 |
| 13 | Kitchen | - | Pat (Fresh Bread) | Honey Bread (3, 13) | Main hall (12), Auden's place (24) | - |
| 14 | Cerius's chapel | - | Cerius | - | Main hall (12) | - |
| 24 | Auden's place | - | Auden, Gylmyne | Dew Drop (19, 9) | Kitchen (13), A room (25) | - |
| 25 | A room | - | - | Spirit Gemstones (10, 14), Dew Drop (20, 14) | Auden's place (24) | - |
| 199 | A room | - | - | Spirit Gemstones (14, 10) | Rooms, with Brian's mailbox (15) | - |
| 16 | Fergus's place | - | Fergus | - | Rooms, with Brian's mailbox (15) | - |
| 17 | A room | - | - | - | Rooms, with Brian's mailbox (15) | - |
| 18 | A room | - | - | - | Rooms, with Brian's mailbox (15) | - |
| 20 | A room | - | - | - | Rooms, with Brian's mailbox (15), Gelis's place (21) | - |
| 21 | Gelis's place | - | Gelis | - | A room (20), A room (22) | - |
| 22 | A room | - | - | - | Gelis's place (21), Grand Abbott's room (23) | - |
| 23 | Grand Abbott's room | - | Grand abbott | - | A room (22) | - |

### Melrode

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 206 | The village | - | Edgar, Amanda, Sandra, Pete, Billy, Todd, Frank, Kain, Sheep | Spirit (60, 40) | The road to Dondoran (26), Agnes's inn (8), Ingram's place (1), Katie's place (4), A room (3), Holly's place (5), The house in the pasture (7), Elspet's place (2), Ralph's place (6) | - |
| 1 | Ingram's place | - | Ingram (White Wings) | - | The village (206) | - |
| 2 | Elspet's place | - | Elspet | - | The village (206) | - |
| 3 | A room | - | - | - | The village (206) | - |
| 4 | Katie's place | - | Katie | - | The village (206) | - |
| 5 | Holly's place | - | Holly | - | The village (206) | - |
| 6 | Ralph's place | - | Ralph | - | The village (206) | - |
| 7 | The house in the pasture | - | Edgar | Fresh Bread (20, 15) | The village (206) | 01 |
| 8 | Agnes's inn | - | Agnes (rest) | - | The village (206), A room (9) | - |
| 9 | A room | - | - | - | Agnes's inn (8) | - |

### The road to Dondoran

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 26 | The road | 00 | - | - | Melrode (206), Dondoran (29), Connor Forest (57), Marion's place (27), Curtis's place (28) | - |
| 27 | Marion's place | - | Marion | - | The road (26) | - |
| 28 | Curtis's place | - | Curtis | - | The road (26) | - |

### Dondoran

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 29 | The town | - | Rufus, Katherin, Elena | Spirit (24, 56) | The road to Dondoran (26), Dondoran Castle (40), Gilbert's inn (38), Maggie's place (37), Thom's place (36), Annabell's place (30), Claire's place (31), A room (32), A room (33), Walter's place (34), Clay's place (35) | - |
| 30 | Annabell's place | - | Annabell | - | The town (29) | - |
| 31 | Claire's place | - | Claire | - | The town (29) | - |
| 32 | A room | - | - | - | The town (29) | - |
| 33 | A room | - | - | - | The town (29) | - |
| 34 | Walter's place | - | Walter | - | The town (29) | - |
| 35 | Clay's place | - | Clay | - | The town (29) | 13, 15 |
| 36 | Thom's place | - | Thom (Yellow Wings) | - | The town (29) | - |
| 37 | Maggie's place | - | Maggie (Fresh Bread), Mable (Dew Drop), Rocks, Davy | - | The town (29) | - |
| 38 | Gilbert's inn | - | Gilbert (rest) | - | The town (29), Steve's place (39) | - |
| 39 | Steve's place | - | Steve | - | Gilbert's inn (38) | - |

### Dondoran Castle

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 40 | The castle hall | - | Grant, Cristole, Hew | - | Throne room (43), Dondoran (29), Upstairs (41), A room (46), Gibson's place (49) | - |
| 41 | Upstairs | - | - | - | Flora's rooms (45), Pasart's place (48), A room (47), A room (50), The castle hall (40) | - |
| 43 | Throne room | - | Scottfort, Felzen | - | The castle hall (40), Bedroom (44), Treasure room (51) | - |
| 44 | Bedroom | - | - | Dew Drop (7, 18), Dew Drop (21, 18), Spirit Gemstones (23, 18) | Throne room (43) | - |
| 45 | Flora's rooms | - | Kate | Fresh Bread (18, 12), Fresh Bread (20, 12), Dew Drop (22, 12) | Upstairs (41) | 03 |
| 46 | A room | - | - | - | The castle hall (40) | - |
| 47 | A room | - | - | - | Upstairs (41) | - |
| 48 | Pasart's place | - | Pasart | - | Upstairs (41) | - |
| 49 | Gibson's place | - | Gibson | - | The castle hall (40) | - |
| 50 | A room | - | - | Spirit (19, 18) | Upstairs (41) | - |
| 51 | Treasure room | - | - | Healing Potion (9, 10), Replica (17, 10), Heroes Drink (21, 10), Spirit (13, 11) | Throne room (43) | - |

### Connor Forest

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 57 | The way in | 01 | - | - | North, after Solvaring (55), West (54), The road to Dondoran (26) | - |
| 54 | West | 01 | - | Spirit (28, 17), Spirit (60, 5) | The way to the fortress (53), A cabin (58), The way in (57) | - |
| 58 | A cabin | - | Shannon | Replica (20, 17), Spirit (9, 15) | West (54) | - |
| 55 | North, after Solvaring | 01 | - | Dew Drop (6, 39), Spirit (48, 42) | The way in (57), Dondoran Flats (59) | - |
| 56 | North, before Solvaring | 01 | - | Spirit Gemstones (6, 39), Spirit (48, 42) | The way in (57) | - |
| 53 | The way to the fortress | - | - | - | Solvaring's fortress (52), West (54) | - |
| 52 | Solvaring's fortress | - | - | Honey Bread (21, 4), Replica (26, 4), Spirit (2, 5) | The way to the fortress (53) | 04 |

### Dondoran Flats

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 59 | The fields | 02 | Eret | Spirit (42, 17), Spirit (25, 123), Spirit (36, 181) | Connor Forest (55), The lakeside inn (60) | - |
| 60 | The lakeside inn | - | Teruma (rest), Morague, Shannon | - | The fields (59), Arkart's place (61) | - |
| 61 | Arkart's place | - | Arkart | - | The lakeside inn (60) | - |

### West Carmagh

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 62 | The fields | 03 | Morague | Spirit (96, 41), Spirit (86, 23), Spirit (33, 89) | Efna's inn, with the boat to Limelin (64), Larapool (90), Dorothy's inn (66), Cull Hazard (121), Cull Hazard (120), Normoon (67), Windward Forest (88), Jeff's place (65) | - |
| 64 | Efna's inn, with the boat to Limelin | - | Efna (rest), Morague | - | The fields (62) | - |
| 65 | Jeff's place | - | Jeff, Lloyd | - | The fields (62) | - |
| 66 | Dorothy's inn | - | Dorothy (rest) | - | The fields (62) | - |

### Larapool

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 90 | The city | - | Ellis, Leonitis, Russel, Leila | - | West Carmagh (62), Alexandir's inn (95), Jiryo's place (97), Margeret's place (91), Rosa's place (92), A room (93), Glion's place (94) | - |
| 91 | Margeret's place | - | Margeret, Camelia | - | The city (90) | - |
| 92 | Rosa's place | - | Rosa, Olden | - | The city (90) | - |
| 93 | A room | - | - | - | The city (90) | - |
| 94 | Glion's place | - | Glion | - | The city (90) | - |
| 95 | Alexandir's inn | - | Alexandir (rest), Galita (Mint Leaves), Shannon, Donovan | - | The city (90), Naltese's place (96) | - |
| 96 | Naltese's place | - | Naltese | - | Behind the houses (100), Alexandir's inn (95) | - |
| 97 | Jiryo's place | - | Jiryo (Blue Wings) | - | The city (90) | - |
| 100 | Behind the houses | - | - | Spirit (16, 5), Spirit (11, 24), Spirit (27, 5) | Naltese's place (96), The old well (98), Blue Cave (180) | - |
| 98 | The old well | - | - | Silver Amulet (20, 13) | Behind the houses (100) | - |

### Blue Cave

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 180 | The ice maze | 06 | - | Spirit Gemstones (66, 120), Healing Potion (73, 120), Heroes Drink (114, 95), Healing Potion (12, 63), Mint Leaves (53, 20), Spirit (100, 69), Spirit (19, 78), Spirit (55, 69), Spirit (115, 51), Spirit (60, 45), Spirit (88, 30) | Larapool (100) | 08 |

### Crystal Valley

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 139 | The valley | - | - | - | Epona's house (140) | - |
| 140 | Epona's house | - | Edgar | - | The valley (139), Epona's magic circle (141) | - |
| 141 | Epona's magic circle | - | - | - | Epona's house (140) | - |

### Cull Hazard

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 120 | The cave | 05 | - | Healing Potion (41, 6), Heroes Drink (65, 56), Honey Bread (92, 91), Spirit Gemstones (24, 52), Silent Flute (49, 34), Spirit (41, 73) | West Carmagh (62), The dragon's place (121), The cave (120) | - |
| 121 | The dragon's place | 05 | - | Spirit (21, 15) | The cave (120), West Carmagh (62), East Limelin (159) | 09, 14 |

### Normoon

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 67 | The town | - | Kevin, Rick, Oscar | Spirit (38, 30), Spirit (50, 27), Spirit (58, 37) | Windward Forest (80), West Carmagh (62), Rysha's inn (77), Anette's place (79), Micah's place (68), Hector's place (69), Tilly's place (70), A windmill (71), A windmill (72), A windmill (73), The north tower (74) | - |
| 68 | Micah's place | - | Micah, Byson | - | The town (67) | - |
| 69 | Hector's place | - | Hector (Honey Bread), Gelus | - | The town (67) | - |
| 70 | Tilly's place | - | Tilly | - | The town (67) | - |
| 71 | A windmill | - | - | Spirit Gemstones (11, 18), Heroes Drink (19, 12) | The town (67) | - |
| 72 | A windmill | - | - | Fresh Bread (11, 18) | The town (67) | - |
| 73 | A windmill | - | - | Fresh Bread (19, 12) | The town (67) | - |
| 74 | The north tower | - | - | - | The town (67), A room (75) | - |
| 75 | A room | - | - | - | The north tower (74), Leonardo's place (76) | - |
| 76 | Leonardo's place | - | Leonardo | - | A room (75) | - |
| 77 | Rysha's inn | - | Rysha (rest), Shannon | - | The town (67), Leonardo's place (78) | - |
| 78 | Leonardo's place | - | Leonardo | - | Rysha's inn (77) | - |
| 79 | Anette's place | - | Anette (Green Wings) | - | The town (67) | - |

### Windward Forest

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 80 | Forest, from Normoon | 04 | - | - | Normoon (67), Part of the way (81) | - |
| 81 | Part of the way | 04 | - | Spirit (22, 6) | Forest, from Normoon (80), Part of the way (82) | - |
| 82 | Part of the way | 04 | - | - | Part of the way (81), Part of the way (83) | - |
| 83 | Part of the way | 04 | - | Healing Potion (24, 17), Spirit (38, 26) | Part of the way (82), Where Zelse waits (84), A cabin (89) | - |
| 89 | A cabin | - | - | Spirit Gemstones (9, 14), Spirit (20, 18) | Part of the way (83) | - |
| 84 | Where Zelse waits | 04 | - | - | Part of the way (83), Part of the way (85) | 0b |
| 85 | Part of the way | 04 | - | - | Where Zelse waits (84), Part of the way (86) | - |
| 86 | Part of the way | 04 | - | Spirit (18, 6) | Part of the way (85), Part of the way (87) | - |
| 87 | Part of the way | 04 | - | - | Part of the way (86), Forest, towards West Carmagh (88) | - |
| 88 | Forest, towards West Carmagh | 04 | - | - | Part of the way (87), West Carmagh (62) | - |

### Kiliac's ship

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 132 | On deck | - | Kiliac | - | The cabin (133) | - |
| 133 | The cabin | - | Borden (rest), Macren | Spirit Gemstones (6, 9), Spirit (20, 18) | On deck (132) | 0c |

### Isle of Skye

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 136 | The island | 07 | - | Spirit (36, 53), Spirit (49, 48), Spirit (44, 18), Spirit (55, 9) | Colleen's house (137), The lake floor (181) | - |
| 137 | Colleen's house | - | Colleen, Kiliac | - | The island (136), Colleen's magic circle (138) | 0e |
| 138 | Colleen's magic circle | - | - | Spirit (10, 20) | Colleen's house (137) | - |
| 181 | The lake floor | - | Nepty | - | The island (136) | - |

### East Limelin

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 159 | The fields | 08 | Morague | Spirit (61, 43), Spirit (120, 47), Spirit (94, 68), Spirit (88, 97) | Sabastian's inn (160), Limelin (101), A hut (161), Baragoon Tunnel (122) | - |
| 160 | Sabastian's inn | - | Sabastian (rest), Morague | - | The fields (159) | - |
| 161 | A hut | - | - | Spirit (12, 16), Spirit (20, 18) | The fields (159) | - |

### Limelin

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 101 | The city | - | Jade, Nick, Sheldon, Elgin, Roy | Spirit (1, 9), Spirit (4, 30), Spirit (36, 6), Spirit (53, 11), Spirit (59, 53) | East Limelin (159), Limelin Castle (145), Canny's inn (113), Ring's place (115), Roach's place (116), Talco's place (102), A room (104), The lottery (112), Tina's place (106), A room (108), Amber's place (110), A room (117) | - |
| 102 | Talco's place | - | Talco | - | The city (101), A room (103) | - |
| 103 | A room | - | - | - | Talco's place (102) | - |
| 104 | A room | - | - | - | The city (101), Elle's place (105) | - |
| 105 | Elle's place | - | Elle | - | A room (104) | - |
| 106 | Tina's place | - | Tina | - | The city (101), Dolgo's place (107) | - |
| 107 | Dolgo's place | - | Dolgo | Healing Potion (8, 19), Mint Leaves (12, 19) | Tina's place (106) | - |
| 108 | A room | - | - | Honey Bread (21, 9) | The city (101), Opal's place (109) | - |
| 109 | Opal's place | - | Opal, Coral | - | A room (108) | - |
| 110 | Amber's place | - | Amber | - | The city (101), A room (111) | - |
| 111 | A room | - | - | - | Amber's place (110) | - |
| 112 | The lottery | - | - | - | The city (101) | - |
| 113 | Canny's inn | - | Canny (rest), Shannon | - | The city (101), A room (114) | - |
| 114 | A room | - | - | - | Canny's inn (113) | - |
| 115 | Ring's place | - | Ring (Red Wings) | - | The city (101) | - |
| 116 | Roach's place | - | Roach, Cindy, Dio, Rhett (Heroes Drink) | - | The city (101) | - |
| 117 | A room | - | - | - | The city (101), A room (118) | - |
| 118 | A room | - | - | Spirit (15, 18) | A room (117), A room (119) | - |
| 119 | A room | - | - | - | A room (118) | - |

### Limelin Castle

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 145 | The gate | - | Ian | Spirit (4, 10) | Limelin (101), A room (146) | - |
| 146 | A room | - | - | - | The gate (145), A room (151), Damon's place (149), Jared's place (150), A room (147) | - |
| 147 | A room | - | - | - | A room (146), Zafa's place (148), Zing's place (154), A room (155), A room (152), A room (153) | - |
| 148 | Zafa's place | - | Zafa, Balu | - | A room (147), William's place (157), Deanna's place (156), A room (158) | - |
| 149 | Damon's place | - | Damon | - | A room (146) | - |
| 150 | Jared's place | - | Jared | - | A room (146) | - |
| 151 | A room | - | - | Healing Potion (16, 9), Giant's Shoes (21, 12), Spirit Gemstones (9, 17) | A room (146) | - |
| 152 | A room | - | - | Spirit (6, 20) | A room (147) | - |
| 153 | A room | - | - | - | A room (147) | - |
| 154 | Zing's place | - | Zing | Spirit (24, 11) | A room (147) | - |
| 155 | A room | - | - | - | A room (147) | - |
| 156 | Deanna's place | - | Deanna, Lenbil, Linton | - | Zafa's place (148) | - |
| 157 | William's place | - | William | - | Zafa's place (148) | - |
| 158 | A room | - | - | - | Zafa's place (148) | - |

### Baragoon Tunnel

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 122 | The cave | 09 | - | Healing Potion (3, 120), Dew Drop (41, 83), Spirit Gemstones (24, 20), Spirit (56, 84), Spirit (48, 33) | East Limelin (159), The ruins, with Lavaar (123) | - |
| 123 | The ruins, with Lavaar | 09 | - | Replica (4, 29), Spirit (43, 58) | The cave (122), The ruins, with Fargo (124) | 0f |
| 124 | The ruins, with Fargo | 09 | - | Dew Drop (22, 112), Silver Amulet (38, 70), Healing Potion (16, 25), Spirit (7, 31), Spirit (10, 57) | The ruins, with Lavaar (123), Dindom Dries (162) | 10 |

### Dindom Dries

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 162 | The desert | 0a | - | Spirit (35, 40), Spirit (4, 5), Spirit (4, 64), Spirit (10, 91), Spirit (94, 95) | Baragoon Tunnel (124), Gelson's inn (163), Greenoch (168), Walt's place (164), Boil Hole (125), Shamwood (142) | - |
| 163 | Gelson's inn | - | Gelson (rest) | Spirit (9, 15) | The desert (162) | - |
| 164 | Walt's place | - | Walt | Giant's Shoes (20, 17) | The desert (162) | - |

### Greenoch

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 168 | The ruined town | - | - | Heroes Drink (9, 22) | Edward's inn (169), A room (171), Dindom Dries (162) | - |
| 169 | Edward's inn | - | Edward (rest), Shannon | - | The ruined town (168), Zonne's place (170) | - |
| 170 | Zonne's place | - | Zonne | - | Edward's inn (169) | - |
| 171 | A room | - | - | - | The ruined town (168) | - |

### Boil Hole

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 125 | The lava cave | 0b | - | Dragon's Potion (91, 73), Healing Potion (68, 81), Giant's Shoes (90, 44), Replica (7, 8), Dragon's Potion (100, 39), Spirit (89, 116), Spirit (70, 6) | Dindom Dries (162), Baragoon Moor (165) | - |

### Baragoon Moor

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 165 | The moor | 0c | - | Spirit (50, 25), Spirit (60, 37), Spirit (46, 50), Spirit (17, 59) | Boil Hole (125), Bation's inn (166), Brannoch (205) | 11 |
| 166 | Bation's inn | - | Bation (rest) | - | The moor (165), Upstairs at Bation's inn (167) | - |
| 167 | Upstairs at Bation's inn | - | - | Spirit Light (3, 13), Silver Amulet (3, 15), Giant's Shoes (12, 15), Dragon's Potion (18, 15), Spirit Gemstones (27, 13), Celine's Bell (27, 15), Spirit (27, 24) | Bation's inn (166) | - |

### Brannoch

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 205 | The town | - | - | - | Baragoon Moor (165), Stewart's inn (175), Tom's place (177), A room (173), Ryure's place (174), Vilgue's place (178), Tinvel's place (179) | - |
| 173 | A room | - | - | - | The town (205) | - |
| 174 | Ryure's place | - | Ryure, Janat | - | The town (205) | - |
| 175 | Stewart's inn | - | Stewart (rest) | - | The town (205), Kolles's place (176) | - |
| 176 | Kolles's place | - | Kolles | - | Stewart's inn (175) | - |
| 177 | Tom's place | - | Tom (Black Wings) | - | The town (205) | - |
| 178 | Vilgue's place | - | Vilgue, Roddy, Morris (Heroes Drink) | - | The town (205) | - |
| 179 | Tinvel's place | - | Tinvel, Hersh, Andrew, Valens | - | The town (205) | - |

### Shamwood

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 142 | The temple | - | - | Spirit (15, 15), Spirit (48, 15), Spirit (20, 9), Spirit (35, 7) | Dindom Dries (162), The treasure rooms (143), Shilf's room (144) | - |
| 143 | The treasure rooms | - | - | Spirit Gemstones (14, 15), Dragon's Potion (16, 15), Celine's Bell (18, 13), Spirit Light (18, 11), Replica (16, 9), Healing Potion (14, 9), Giant's Shoes (12, 11), Spirit Gemstones (12, 13), Spirit (7, 7), Spirit (23, 7) | The temple (142) | - |
| 144 | Shilf's room | - | - | Golden Amulet (15, 8), Spirit (10, 10), Spirit (20, 10) | The temple (142) | 12 |

### Brannoch Castle

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 127 | Command centre, with Guilty | 0d | - | Dragon's Potion (19, 22), Mint Leaves (21, 22), Healing Potion (23, 22) | The battlements (128) | - |
| 128 | The battlements | 0d | - | - | Command centre, with Guilty (127), Throne room (126) | - |
| 126 | Throne room | 0d | - | - | The battlements (128), Behind the throne (182) | 16 |
| 182 | Behind the throne | - | - | - | Throne room (126), Shannon's circle (183) | - |
| 183 | Shannon's circle | - | Shannon, Flora, Kiliac | - | - | 17 |

### World of Mammon

| Map | What it is | Area | People | Chests and spirits (tile) | Leads to | Event |
|---|---|---|---|---|---|---|
| 184 | Broken gateways | 0e | - | - | A chequered path (185) | - |
| 185 | A chequered path | 0e | - | - | Broken gateways (184), A cottage (186) | - |
| 186 | A cottage | 0e | - | - | The great steps (187) | - |
| 187 | The great steps | 0e | - | - | A green path (188) | - |
| 188 | A green path | 0e | - | - | The great steps (187), A cottage (189) | - |
| 189 | A cottage | - | - | - | A chequered path (190) | - |
| 190 | A chequered path | 0e | - | - | A cottage (189), The empty Melrode (191) | - |
| 191 | The empty Melrode | - | - | - | A chequered path (190), A green path (192) | - |
| 192 | A green path | 0e | - | - | The empty Melrode (191), The last rest (193) | - |
| 193 | The last rest | 0e | Shannon, Flora, Kiliac | - | Mammon's path (194) | 18 |
| 194 | Mammon's path | 0e | - | - | - | 19 |

### Maps not listed above

| Map | What it is |
|---|---|
| 0 | Another version of map 206 |
| 19 | Used only in story scenes |
| 42 | Another version of map 43 |
| 63 | Another version of map 62 |
| 99 | Another version of map 100 |
| 129 | Used only in story scenes |
| 130 | Used only in story scenes |
| 131 | Used only in story scenes |
| 134 | Used only in story scenes |
| 135 | Used only in story scenes |
| 172 | Another version of map 205 |
| 195 | Used only in story scenes |
| 196 | Used only in story scenes |
| 197 | Used only in story scenes |
| 198 | Used only in story scenes |
| 200 | Another version of map 10 |
| 201 | Another version of map 206 |
| 202 | Another version of map 67 |
| 203 | Another version of map 40 |
| 204 | Another version of map 120 |
| 207 | Used only in story scenes |

<!-- end -->
