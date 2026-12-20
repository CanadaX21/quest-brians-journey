# Functions and tables: every named address

[Documentation](README.md) · Storage and memory

This page lists every address with a name, in the order of the ROM, with what it does. The names are this project's; the
game has none.

**Where to find the rest.** [MEMORY.md](MEMORY.md) has the variables, [ARCHITECTURE.md](ARCHITECTURE.md) shows how the
routines work together, and `data/routines.csv` says what calls what.

**How it is known.** Read from the code. "(likely)" means that the description is a good guess. `tools/make_indexes.py`
writes the page from `labels/names.sym`: correct a name there.

There are 659 names for code and data here, among them all 612 routines of the game, and 470 for variables.
`tools/regenerate.py` adds about 1,600 more for messages, sprites, palettes and monsters, which it works out from the
ROM.

**On this page:** [Bank 00](#bank-00) · [Bank 01](#bank-01) · [Bank 03](#bank-03) · [Bank 04](#bank-04) · [Bank
05](#bank-05) · [Bank 06](#bank-06) · [Bank 07](#bank-07) · [Bank 08](#bank-08) · [Bank 0f](#bank-0f) · [Bank
10](#bank-10) · [Bank 11](#bank-11) · [Bank 12](#bank-12) · [Bank 18](#bank-18) · [Bank 1a](#bank-1a) · [Bank
22](#bank-22) · [Bank 23](#bank-23) · [Bank 24](#bank-24) · [Bank 7f](#bank-7f)

## Bank 00

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 00:0000 | `JumpToTableEntry` | code, 13 | The rst $00 vector: jumps to entry A of the list of ordinary little-endian addresses that stands right after the rst instruction |
| 00:0040 | `VBlankVector` | code, 3 | Interrupt vector that jumps to VBlankHandler |
| 00:0048 | `LCDVector` | code, 3 | Interrupt vector that jumps to LCDHandler |
| 00:0050 | `TimerVector` | code, 3 | Interrupt vector that jumps to TimerHandler |
| 00:0058 | `SerialVector` | code, 1 | Interrupt vector for the link cable; it does nothing and returns |
| 00:0060 | `JoypadVector` | code, 1 | Interrupt vector for the buttons; it does nothing and returns |
| 00:0100 | `BootGame` | code, 185 | Starts the game: notes whether this is a Game Boy Color, clears memory, checks the saves, loads the starting stats and the sound, and goes to the title screen |
| 00:0205 | `MainLoop` | code, 63 | Reads the buttons, runs the current game state, waits for the screen and updates the music, once per frame |
| 00:0244 | `VBlankHandler` | code, 1297 | Once per frame: draws what the current state asks for, copies sprites and colours, stirs the random number |
| 00:02c9 | `LCDHandler` | code, 26 | Interrupt at a screen line; jumps to the routine at c52b while c523 is set |
| 00:02e3 | `TimerHandler` | code, 44 | Updates the music while a map loads |
| 00:030f | `RunGameState` | code, 4 | Jumps to the routine of the current game state (d586) |
| 00:0313 | `GameStateTable` | table | Routine of each game state |
| 00:0323 | `CharacterSlotTable` | table | Addresses of the character slots in memory |
| 00:033b | `BrianBattleSlot` | table | Address of Brian's battle data |
| 00:033d | `MonsterSlotTable` | table | Addresses of the monsters in battle |
| 00:0345 | `ProjectileSlotTable` | table | Addresses of the 12 projectiles |
| 00:035d | `DirectionTable` | table | Steps in each of 16 directions, for projectiles and shaking |
| 00:037d | `ScreenLineRoutineTable` | table | The 7 screen-line effects |
| 00:038b | `MapRedirectTable` | table | Maps that are replaced by another until a story flag is set |
| 00:03cd | `ReadButtons` | code, 52 | Reads the buttons into d57e (held) and d57f (newly pressed) |
| 00:0401 | `InstallSpriteCopyRoutine` | code, 14 | Copies the ten-byte routine at 040f, which sends the sprite list to the screen hardware, into high memory at ff80 |
| 00:0423 | `LCDOff` | code, 35 | LCDOff waits for line 91 and then switches the screen off |
| 00:0446 | `ClearMemory16` | code, 8 | ...16 = length in BC, ...8 = length in B |
| 00:044e | `CopyMemory16` | code, 9 | Copies BC bytes from HL to DE |
| 00:0457 | `FillMemory16` | code, 8 | Fills BC bytes at HL with A |
| 00:045f | `ClearVideoMemory` | code, 32 | Fills all video memory with zero, both banks on a Game Boy Color |
| 00:047f | `ClearBackgroundMap` | code, 32 | Fills the background tile map at 9800 with zero, with its colours on a Game Boy Color |
| 00:049f | `SendBackgroundPalettes` | code, 14 | Sends all eight background palettes, 64 bytes from HL, to the screen hardware |
| 00:04ad | `SendSpritePalettes` | code, 14 | Sends all eight sprite palettes, 64 bytes from HL, to the screen hardware |
| 00:04d0 | `SendOneSpritePalette` | code, 21 | Sends the eight bytes at HL to the screen hardware as sprite palette number A |
| 00:04e5 | `SwitchToDoubleSpeed` | code, 36 | Puts a Game Boy Color into double-speed mode, unless it already is |
| 00:052d | `MultiplyBytes` | code, 21 | Multiplies the bytes B and C and returns the low byte of the result in A |
| 00:0542 | `DivideBytes` | code, 19 | Divides the byte B by C and returns the whole part in B, or 0 if either is 0 |
| 00:0555 | `Multiply` | code, 35 | Multiplies two numbers, for damage |
| 00:0578 | `Divide` | code, 19 | Divides two numbers |
| 00:058b | `ClearMemory8` | code, 6 | Clears B bytes at HL |
| 00:0591 | `CopyMemory8` | code, 7 | Copies B bytes from HL to DE |
| 00:0598 | `FillMemory8` | code, 5 | Fills B bytes at HL with A |
| 00:05ba | `CopyScreenRows` | code, 24 | Copies B rows of 20 tiles from DE to the 32-wide tile map at HL and fills the other 12 tiles of each row with A |
| 00:05d2 | `CopyScreenRowsBackwards` | code, 24 | Same as CopyScreenRows, but works from the last tile back to the first |
| 00:05ea | `CompareHLWithDE` | code, 8 | Compares HL with DE: carry is set when HL is smaller, zero when they are equal |
| 00:05f2 | `CompareBCWithDE` | code, 8 | Compares BC with DE: carry is set when BC is smaller, zero when they are equal |
| 00:05fa | `CopyNextTiles` | code, 60 | Copies 2 x B bytes from bank C, using source and target addresses kept in memory at HL and DE, and moves both addresses on so the next call continues there |
| 00:0636 | `CopyWordsFast` | code, 22 | Copies 2 x B bytes from HL to DE quickly by reading them through the stack pointer |
| 00:064c | `Random` | code, 14 | Next random number: five times the last one plus one |
| 00:0673 | `StoreHLAtDE` | code, 7 | Writes HL to the address in DE, high byte first, and moves DE past it |
| 00:067a | `ReadBigEndianTable` | code, 9 | HL = big-endian word number C of the table at HL |
| 00:0683 | `ReadBigEndianTableToDE` | code, 9 | Reads big-endian address number C of the table at HL into DE |
| 00:068c | `DivideHLBy32` | code, 21 | Divides HL by 32 |
| 00:06a1 | `MultiplyHLBy32` | code, 6 | Multiplies HL by 32 |
| 00:06a7 | `DivideHLBy8` | code, 13 | Divides HL by 8, which turns a pixel position into a tile position |
| 00:06b4 | `DivideDEBy8` | code, 13 | Divides DE by 8 |
| 00:06c1 | `DivideBCBy8` | code, 13 | Divides BC by 8 |
| 00:06ce | `ReadCollisionAtPixel` | code, 47 | Returns the collision value of the map at pixel position HL across, DE down; carry is set when it is below 80, so not a wall or anything solid |
| 00:06fd | `CheckWalkCollision` | code, 108 | Tests whether a fighter or character would walk into something |
| 00:0779 | `ExamineInFrontOfBrian` | code, 216 | Handles the A button on a map: tries to interact with what is on Brian's spot, then 16 pixels in front of him, then reads a signpost, opens the mailbox, or looks one step further across a counter |
| 00:0851 | `InteractWithObjectAt` | code, 70 | Looks for a map object exactly at the pixel position in d5bc-d5bf and interacts with it |
| 00:0897 | `InteractWithObject` | code, 159 | Name inferred: loads the text pointer of the character or chest you face |
| 00:0936 | `LoadMapCharacters` | code, 181 | Searches the collision layer of a new map for character markers 10 to 19 and creates each character at its marker |
| 00:09eb | `CreateCharacter` | code, 439 | Fills character slot d5c0 from the map's list or from values set by a story event, skips it if its story flag is set, and loads its graphics if needed |
| 00:0afa | `UpdateVisibleCharacters` | code, 128 | Goes through all characters of the map and updates the ones that are inside the camera view |
| 00:0b7a | `ShowCharacter` | code, 238 | Gives a character that comes into view a sprite object, or copies its new position and direction to the object it already has |
| 00:0c68 | `MoveWanderingCharacters` | code, 53 | For each character that may wander, continues its walk or lets it decide on a new one |
| 00:0c9d | `CharacterWander` | code, 64 | Lets a wandering character pick a distance and a direction |
| 00:0ced | `StepWanderingCharacter` | code, 418 | Moves a wandering character one pixel in its direction and takes the move back if it would enter a wall, another character or Brian |
| 00:0e8f | `MoveEventCharacters` | code, 43 | During a story event, moves every character that still has a distance to walk |
| 00:0eba | `StepEventCharacter` | code, 112 | Moves a character by its own speed in the direction set by a story event, without checking for obstacles |
| 00:0f2a | `SetBrianEventPose` | code, 15 | Starts Brian's animation number 11 (hex), used by story event command 1a |
| 00:0f39 | `PlayMusicByTimer` | code, 36 | Turns the timer interrupt on and all others off, so that music goes on while the screen is off for loading |
| 00:0f5d | `RemoveMapCharacter` | code, 56 | Removes a character from the map: frees its sprite object and sprites and marks its slot as removed (40 hex) |
| 00:0f95 | `FindObjectNumber` | code, 23 | Finds which number in the object list the object at DE has and returns it in C |
| 00:0fac | `CheckSoftReset` | code, 192 | Restarts the whole game when A, B, Select and Start are held together and nothing else |
| 00:0fc4 | `ReadMapTable` | code, 23 | Reads this map's entry from one of the tables in bank 03 |
| 00:0fdb | `SplitTwoDigits` | code, 13 | Splits the number in A into tens (B) and ones (C) |
| 00:0fe8 | `NumberToDigitTiles` | code, 30 | Turns the number in HL into five digit tiles, leading zeros included, at the address in BC |
| 00:1006 | `NextDigitTile` | code, 13 | Works out one digit for NumberToDigitTiles and writes its tile |
| 00:1013 | `CountSubtractions` | code, 12 | Counts in B how many times DE can be taken from HL; HL ends up one subtraction too far, below zero |
| 00:101f | `PrepareHPAndMPDigits` | code, 33 | Turns Brian's HP and MP into digit tiles, ready to be drawn |
| 00:1040 | `DrawHPAndMP` | code, 31 | Writes the last three digits of HP and MP into the window at the bottom of the battle screen and the spell menu |
| 00:105f | `CheckExitsAndMarkers` | code, 146 | Looks at the four tiles under Brian for exits and story markers |
| 00:10f1 | `TakeExit` | code, 101 | Leaves the map through the exit Brian stands on |
| 00:1156 | `CheckEventMarker` | code, 62 | Returns with HL changed when the event does not start, which breaks exit 3 of map 165 |
| 00:1194 | `CheckBoatMarker` | code, 20 | Starts a boat ride when Brian steps on collision value 0b, which no map uses |
| 00:11a8 | `PlaySound` | code, 18 | Plays sound effect 01-25 or song 81-97 (80 stops the music). |
| 00:11c9 | `ReadSoundByte` | code, 41 | Reads one byte of sound data from its bank |
| 00:11f2 | `LoadSoundHeader` | code, 57 | Reads the addresses of a song's or sound's channels |
| 00:122b | `StepScreenFade` | code, 21 | Runs one step of the normal screen fade in bank 04 (567f) |
| 00:1255 | `SetPalettesToWhite` | code, 45 | Makes the whole screen white at once by setting every colour of every palette to white |
| 00:1282 | `UndoStepToBattle` | code, 16 | Gives one step back to the random battle counter when the first pixel of Brian's step was blocked |
| 00:1292 | `CountStepsToBattle` | code, 39 | Counts down to the next random battle as Brian walks |
| 00:12b9 | `StartBattle` | code, 40 | Switches from the map to a battle |
| 00:1301 | `StartEvent` | code, 58 | Starts the story event of a marker, if its flag is clear |
| 00:133b | `StartBoatRide` | code, 61 | Sets up the boat ride script that fits the current map (05:403e) and switches to it |
| 00:1378 | `State_Title` | code, 14 | Game state 5: the title screen |
| 00:1386 | `State_GameOver` | code, 14 | Game state 6: the GAME OVER screen |
| 00:1394 | `ReadMapSpirit` | code, 36 | Finds the number of a field spirit on this map |
| 00:13b8 | `ReadMapChest` | code, 39 | Finds the number and the item of a chest on this map |
| 00:1415 | `PrepareMapColumn` | code, 207 | Checks whether the camera has reached a new column of tiles and works out where that column comes from and where it goes on screen |
| 00:14e4 | `ReadMapColumn` | code, 129 | Reads the 20 tiles and colours of the new column from the map, and creates chests and spirits that come into view |
| 00:1565 | `DrawMapColumn` | code, 49 | Copies the prepared column of tiles and colours to the screen during VBlank |
| 00:1596 | `WriteTileColumn` | code, 16 | Writes B bytes from HL down one column of the background tile map, going round at the bottom edge |
| 00:15a6 | `PrepareMapRow` | code, 226 | Checks whether the camera has reached a new row of tiles and works out where that row comes from and where it goes on screen |
| 00:1688 | `ReadMapRow` | code, 121 | Reads the 22 tiles and colours of the new row from the map, and creates chests and spirits that come into view |
| 00:1701 | `DrawMapRow` | code, 49 | Copies the prepared row of tiles and colours to the screen during VBlank |
| 00:1732 | `WriteTileRow` | code, 23 | Writes B bytes from HL along one row of the background tile map, going round at the right edge |
| 00:1749 | `CreateItemAtTile` | code, 44 | Reads the collision value of a tile that comes into view and has bank 04 (4000) create a chest or spirit there, unless ten objects exist already |
| 00:1775 | `RestoreBattleBackground` | code, 101 | (likely) VBlank routine that redraws the battle background from the bottom up, a few rows per frame, after a spell has drawn over it |
| 00:17da | `StepRasterEffect` | code, 126 | Moves the running screen-line effect on by one frame and stops it when its time is up |
| 00:1858 | `StartRasterEffect` | code, 82 | Starts screen-line effect C for B frames with the wave table at DE, or stops the effect when A is 0 |
| 00:18aa | `RasterWaveSideways` | code, 27 | Screen-line effect 0: shifts each line of the picture sideways by the next value of the wave table |
| 00:18c5 | `RasterWaveUpDown` | code, 27 | Screen-line effect 1: shifts each line of the picture up or down by the next value of the wave table |
| 00:18e0 | `RasterWaveBoth` | code, 29 | Screen-line effect 2: shifts each line both sideways and up or down by the same wave value |
| 00:18fd | `RasterEffect3_Empty` | code, 3 | Screen-line effect 3, which does nothing and is never used |
| 00:1900 | `RasterEffect4_Empty` | code, 3 | Screen-line effect 4, which does nothing and is never used |
| 00:1903 | `RasterEffect5_Empty` | code, 3 | Screen-line effect 5, which does nothing and is never used |
| 00:1906 | `RasterEffect6_Unused` | code, 22 | (likely) Screen-line effect 6, never used: above a line that moves up the screen it changes the vertical scroll on every line, below it the picture stays normal |
| 00:191c | `ApplyScreenShake` | code, 48 | While shaking is on, moves the picture two pixels down, left and up on three frames in turn and leaves it in place on the fourth |
| 00:194c | `RotateTileRight` | code, 26 | Turns the picture of tile number HL one pixel to the right in video memory, with the edge coming back on the other side |
| 00:1966 | `RotateTileLeft` | code, 26 | Turns the picture of tile number HL one pixel to the left in video memory, with the edge coming back on the other side |
| 00:1980 | `RotateTileUp` | code, 33 | Turns the picture of tile number HL one pixel up in video memory, with the top row coming back at the bottom |
| 00:19a1 | `RotateTileDown` | code, 33 | Turns the picture of tile number HL one pixel down in video memory, with the bottom row coming back at the top |
| 00:1a56 | `HandleBattleButtons` | code, 776 | Controls Brian during his turn in battle: walking inside his range, A to hit, B for the spell menu and Start for the items, with a check for the reset buttons first |
| 00:1b3d | `BattleButtonA` | code, 102 | What A does in battle: the staff, or running away at the edge of the screen |
| 00:1ba3 | `RunFromBattle` | code, 30 | Leaves a battle |
| 00:1d92 | `HandleFieldButtons` | code, 1091 | Controls Brian on a map: walking and bumping into things, A to examine, B for the spell menu and Start for the menu, with a check for the reset buttons first |
| 00:21d5 | `UpdateBrianScreenX` | code, 14 | Works out Brian's horizontal position on screen from his place on the map and the camera |
| 00:21e3 | `UpdateBrianScreenY` | code, 14 | Works out Brian's vertical position on screen from his place on the map and the camera |
| 00:21f1 | `CentreCameraX` | code, 19 | Puts the camera 72 pixels left of Brian, so that he stays in the middle |
| 00:2204 | `CentreCameraY` | code, 19 | Puts the camera 64 pixels above Brian, so that he stays in the middle |
| 00:2217 | `MapWidthMinusB` | code, 12 | Returns the width of the map in pixels minus B, in DE |
| 00:2223 | `MapHeightMinusB` | code, 12 | Returns the height of the map in pixels minus B, in DE |
| 00:222f | `FindOrReserveGraphics` | code, 69 | Looks for graphics number A among the up to eight sets in video memory: B is 1 if it is there, 0 if a new place was reserved, 2 if all eight are taken |
| 00:2274 | `LoadSpriteGraphics` | code, 148 | Copies the tiles and palette of a new character or monster to the place just reserved, and moves the next free place on |
| 00:235e | `StepAnimations` | code, 27 | Moves every animation on by one step and places its sprites |
| 00:2379 | `StepObjectAnimation` | code, 350 | Moves the animation of one object on, including the loop, switch and hide codes, and updates its sprites |
| 00:24c1 | `AnimateBrian` | code, 230 | Moves Brian's animation on and updates his sprites, or hides him when c46c is set |
| 00:25ab | `WriteObjectSprites` | code, 46 | Writes the sprites of one animation frame to the sprite list, adding the object's position, first tile and palette |
| 00:25d9 | `TextStep` | code, 152 | Shows the next letter or carries out the next code of a message |
| 00:2649 | `TextCode_97_Space` | code, 37 | Writes a space |
| 00:266e | `TextCode_F2_MapMusic` | code, 15 | Starts the map's song again |
| 00:267d | `TextCode_F3_Heal` | code, 52 | Restores all HP and MP |
| 00:26b1 | `TextCode_F4_Event` | code, 39 | Starts a story event if its flag is clear |
| 00:26d8 | `TextCode_F7_IfFlag` | code, 29 | Goes on at one of two addresses, depending on a story flag |
| 00:26f5 | `TextCode_F6_IfItem` | code, 76 | Goes on at one of two addresses, depending on whether you have an item |
| 00:2741 | `TextCode_F5_GiveItem` | code, 85 | Gives an item or a key item |
| 00:2796 | `TextCode_F8_Wait` | code, 37 | Waits a number of ticks |
| 00:27bb | `TextCode_FA_Exit0F` | code, 46 | Fades the screen in |
| 00:27c2 | `TextCode_FB_Exit8F` | code, 44 | Fades the screen out |
| 00:27d3 | `TextCode_FC_Choice` | code, 190 | Asks a question with two answers |
| 00:2891 | `TextCode_FD_NewLine` | code, 84 | Begins a new line |
| 00:28d3 | `TextCode_FE_WaitButton` | code, 49 | Waits for a button, then begins a new page |
| 00:2904 | `TextCode_FF_End` | code, 14 | Ends the message and remembers what is said next time |
| 00:2912 | `TextCode_F9_Stop` | code, 6 | Stops the text |
| 00:2918 | `TextDrawLetter` | code, 244 | Draws one letter, for Japanese with its voicing mark above it |
| 00:2a13 | `DrawLetterTile` | code, 46 | Copies the picture of the newest letter of a text to video memory |
| 00:2a41 | `TextSaveNextMessage` | code, 171 | Remembers what a chest or character says next |
| 00:2aec | `TextSaveNextMessage_Character` | code, 16 | The same for a character |
| 00:2afc | `GetTextLineOffset` | code, 31 | Returns in E how much to add to the text position so that each line of text takes two rows on screen: 0, 18 or 36 |
| 00:2b1b | `TextOpenBox` | code, 100 | Opens the text box |
| 00:2b7f | `DrawTextBoxFrame` | code, 69 | Draws the frame of the text box into the window's tile map |
| 00:2bc4 | `State_LoadMap` | code, 701 | Game state 0: loads a map and its characters |
| 00:2e81 | `State_Field` | code, 262 | Game state 1: walking, talking, story events, lottery |
| 00:2f87 | `State_LoadBattle` | code, 560 | Game state 2: loads a battle |
| 00:31b7 | `State_Battle` | code, 528 | Game state 3: a battle |
| 00:33b2 | `StepDefeatScene` | code, 133 | Runs the scene after Brian's defeat by a frame counter: Silence, falling down, a wavy fading screen, then the GAME OVER screen |
| 00:3437 | `StepVictoryScene` | code, 191 | Runs the scene after a won battle by a countdown: winning pose and song, then the item or level-up, then back to the map |
| 00:3546 | `SetBrianCollisionBox` | code, 24 | Stores Brian's battle position and his size of 16 x 16 as the box that CheckWalkCollision tests |
| 00:355e | `PrepareWalkArea` | code, 29 | Works out how far a fighter can walk this turn and where the outline of that area goes on screen |
| 00:357b | `HitTarget` | code, 33 | Makes an attack hit its target: works out the damage or the effect |
| 00:359c | `StartMonsterSpell` | code, 83 | Copies the record of a monster's spell to cb02 and sets things up so that its tiles are loaded during the next VBlanks |
| 00:3618 | `LoadMonsterSpellTiles` | code, 30 | VBlank routine that loads two tiles of a monster's spell per frame, and its palette at the end |
| 00:3636 | `EndMonsterTurn` | code, 63 | Ends a monster's turn and gives it back to Brian |
| 00:3675 | `CountDownEffects` | code, 23 | Counts down the timed effects on the fighter at HL; B comes back as 1 if Restriction makes it lose the turn |
| 00:36da | `LoadSpellPalette` | code, 58 | Sends the palette of the current spell to the screen hardware, as a background or sprite palette, and keeps a copy with the colours being shown |
| 00:372c | `RunSpellRoutine` | code, 23 | Calls the routine of the current spell, whose bank and address are in its record, and switches back to bank 10 |
| 00:374f | `EndBrianTurn` | code, 116 | Ends Brian's turn and adds growth points to agility for the distance he walked in it |
| 00:37c3 | `GrowMaxMP` | code, 43 | Adds 6 growth points to maximum MP when a spell of Brian's has worked, and raises it by 1 at 100 points, up to 499 |
| 00:3bf7 | `CheckSaves` | code, 53 | Adds up the three save slots and notes which are valid |
| 00:3c2c | `LoadGame` | code, 57 | Copies a save slot to c100-c455 |
| 00:3c65 | `SaveGame` | code, 41 | Copies c100-c455 to a save slot and writes its sum |
| 00:3c8e | `SaveChecksum` | code, 19 | Adds up the 854 bytes of a save slot |
| 00:3ca1 | `State_Menu` | code, 41 | Game state 4: the menu and the load screen |
| 00:3cca | `JumpToOtherBank` | code, 11 | Jumps to the routine at HL in bank B; that routine ends by jumping to 3cd5, which returns to bank A |

## Bank 01

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 01:4000 | `SoundInit` | code, 59 | Switches the sound on and clears all channels |
| 01:403b | `StartSound` | code, 206 | Starts a song or sound effect |
| 01:4109 | `StopAllSound` | code, 33 | Silences every channel |
| 01:412a | `SoundStopPlaying` | code, 75 | Stops only the sound effect or only the music (whichever was asked for with number 00 or 80), and hands the channels back to the music when an effect is stopped |
| 01:4175 | `SoundUpdate` | code, 410 | Moves all music and sound channels on by one tick |
| 01:41ed | `ReadChannelCommand` | code, 1193 | Reads the next note or command of a channel |
| 01:4555 | `ReadDrumPattern` | code, 689 | Reads the next drum sound of a pattern |
| 01:459f | `NextDrumPattern` | code, 719 | Goes to the next drum pattern |
| 01:45da | `SoundReadPatternByte` | code, 15 | Reads the next byte of the instrument or drum pattern a channel is using, and moves on by one |
| 01:470b | `LoadWave` | code, 14 | Loads a wave shape for the wave channel |
| 01:4719 | `SoundInstrumentTick` | code, 28 | Counts down the current step of a channel's instrument and starts the next step when it runs out |
| 01:472b | `StepInstrument` | code, 113 | Goes to the next step of an instrument: tone and volume |
| 01:479c | `SoundVibratoTick` | code, 88 | (likely) Moves a channel's pitch slightly up and down for the vibrato, but looks for the on/off flag in the wrong register (see notes) |
| 01:47f4 | `NoteFrequencies` | table | Pitch of each note |
| 01:4886 | `WaveTable` | table | Shapes for the wave channel |
| 01:7235 | `SoundTable` | table | Addresses of the sound effects |
| 01:727f | `SongTable` | table | Addresses of the songs |
| 01:72ad | `InstrumentTable` | table | Addresses of the instruments |
| 01:7402 | `DrumSounds` | table | The drum sounds |
| 01:7414 | `DrumPatternTable` | table | Addresses of the drum patterns |

## Bank 03

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 03:40c8 | `StartingStats` | table | Brian's stats in a new game |
| 03:40ea | `MapHeaderTable` | table | Addresses of the 208 map headers |
| 03:609a | `MapEventTable` | table | Story markers of each map |
| 03:624e | `MapChestTable` | table | Chests of each map |
| 03:6488 | `MapSpiritTable` | table | Field spirits of each map |
| 03:6681 | `MapExitTable` | table | Exits of each map |
| 03:7477 | `MapCharacterTable` | table | Characters of each map |
| 03:7b15 | `CharacterLookTable` | table | Sprites, animation and colours of each look |

## Bank 04

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 04:4000 | `SpawnChestOrSpirit` | code, 381 | Creates the sprite object for a chest or field spirit when its map square comes into view, unless it already has one or the spirit was taken |
| 04:417d | `ItemMessageTable` | table | Address of the name of each item |
| 04:41a1 | `UpdateMapObjects` | code, 93 | Works out the screen position of every map object from the camera and removes the ones that have left the screen |
| 04:41fe | `MarkObjectOffScreen` | code, 48 | Clears the on-screen mark of the chest, spirit or character that an object belongs to |
| 04:422e | `ShiftObjectSprites` | code, 42 | Lowers the hardware sprite numbers of all later objects to fill the gap left by a removed one |
| 04:4258 | `CloseSpriteGap` | code, 73 | Takes an object's sprites out of the sprite list and moves the later ones down |
| 04:42a1 | `RemoveObjectFromTable` | code, 42 | Takes an object out of the object table, moves the later entries down and puts its free record at the end |
| 04:42cb | `CheckCharacterCollision` | code, 180 | Checks whether the map position being tried (d5bc, d5be) overlaps Brian or another character; B is not 0 when it does |
| 04:437f | `DrawVictoryShadow` | code, 36 | (likely) Draws the shadow on the ground under Brian while he jumps after winning a battle |
| 04:43a3 | `PrepareLevelUpSpirit` | code, 44 | (likely) Sets up a hidden sprite object that the element menu shows as the spirit when Brian gained a level instead of touching one |
| 04:43cf | `RunElementMenu` | code, 347 | Handles the buttons in the element menu: the D-pad moves the cursor and A adds a level to the chosen element, up to 50; it also plays the sounds of the animation that follows |
| 04:452a | `LoadElementMenuTiles` | code, 32 | Copies the element menu's graphics to video memory, 6 tiles per frame |
| 04:454a | `DrawElementMenu` | code, 116 | Writes the element menu's layout and colours into the window |
| 04:45be | `SlideElementMenuUp` | code, 19 | Slides the element menu up by 4 pixels a frame until it is open |
| 04:45d1 | `UpdateElementMenu` | code, 58 | Writes the four element levels and makes the cursor blink |
| 04:460b | `MoveSpiritToElement` | code, 144 | Animates a field spirit: it rises off the top of the screen and comes down on the chosen element |
| 04:469b | `ShowRaisedElement` | code, 72 | Keeps the new levels on screen for about a second, then removes the spirit's sprites |
| 04:46e3 | `SlideElementMenuDown` | code, 56 | Slides the element menu away and returns to the step in cc5f |
| 04:471b | `DrawTwoDigits` | code, 10 | Writes a number from 0 to 99 as two digit tiles, with E as the tile of digit 0 |
| 04:4725 | `OpenElementMenu` | code, 57 | Starts the menu that raises an element, unless the four levels already add up to 200 |
| 04:4a32 | `CheckAuraStillNeeded` | code, 34 | Returns 1 while Vampire's Touch, Magic Barrier or Confusion is still running; otherwise hides the mark beside Brian and returns 0 |
| 04:4a54 | `CountDownTimer` | code, 11 | Takes 1 off an effect timer and keeps bit 7, the mark of the 50% version |
| 04:4a5f | `ClearTimer` | code, 7 | Sets an effect timer to 0 and returns its bit 7 in B |
| 04:4a66 | `ReadFighterStat` | code, 11 | Reads the two-byte stat at offset DE of the fighter whose effects are being counted down |
| 04:4a71 | `WriteFighterStat` | code, 4 | Writes DE back to the stat just read |
| 04:4a75 | `UndoStatBoost` | code, 38 | Takes away a third of a raised stat after the 50% version of a spell, or a quarter after the 25% version |
| 04:4a9b | `UpdateStatusTimers` | code, 412 | Counts down every timed effect of the fighter at HL at the start of its turn and undoes the ones that end; B is 1 when Restriction makes it lose the turn |
| 04:4c43 | `AnimateBattleIntro` | code, 137 | Runs the effect before every battle, random or from the story: covers the screen in one of three patterns and then switches to the battle |
| 04:4ccc | `FindIntroSquares` | code, 63 | Works out the screen map addresses of the next 8 squares that the effect before a battle covers |
| 04:4d0b | `MakeIntroTile` | code, 17 | Makes background tile 0 a solid colour for the effect before a battle |
| 04:4d1c | `CoverIntroSquares` | code, 43 | Writes the solid tile to the squares chosen for this frame |
| 04:567f | `StepWhiteFade` | code, 153 | Does one step of a fade out to white or in from white, and switches to the next game state at the last step |
| 04:5718 | `LightenGreyPalette` | code, 92 | Makes one shade of a black and white palette one step lighter |
| 04:5774 | `LightenColours` | code, 85 | Moves 32 colours one step closer to white |
| 04:57c9 | `FadeColoursFromWhite` | code, 137 | Moves 32 colours one step from white towards the map's own colours |
| 04:5852 | `StepBlackFade` | code, 149 | Does one step of a fade out to black or in from black; used when Brian falls in battle |
| 04:58e7 | `DarkenGreyPalette` | code, 96 | Makes one shade of a black and white palette one step darker |
| 04:5947 | `DarkenColours` | code, 78 | Moves 32 colours one step closer to black |
| 04:5995 | `FadeColoursFromBlack` | code, 122 | Moves 32 colours one step from black towards the map's own colours |
| 04:60a7 | `LoadFieldSprites` | code, 147 | Loads the graphics and colours of Brian, spirits, chests and the text box for a map, with separate versions for colour and black and white |
| 04:613a | `PlaceCamera` | code, 119 | Puts the camera over Brian when a map is loaded, without going past the edges of the map |
| 04:61b1 | `ResetFieldSprites` | code, 57 | Clears Brian's pose and steps, sets his direction and empties the object list when a map is loaded |
| 04:61ea | `RestoreMapCharacters` | code, 126 | Loads the characters that were on the map again after a battle, menu or similar, keeping their positions |
| 04:6268 | `StartFieldFadeIn` | code, 37 | Sets the fade-in after loading a map and continues with walking, or with the story event after a story battle |
| 04:6972 | `ResetBattleState` | code, 141 | Clears the battle variables, sprites and scroll position before a battle is loaded |
| 04:69ff | `SetUpBrianForBattle` | code, 142 | Fills in Brian's battle record from his stats, including the element sum as attack and the Warrior's Staff and cape |
| 04:6a8d | `ChooseFirstTurn` | code, 28 | Lets the fastest monster go first if it has more agility than Brian, and otherwise Brian |
| 04:6aa9 | `FreeUnusedObjects` | code, 32 | Marks every object after the monsters as free, so that spells can use them |
| 04:6ac9 | `SetUpMultiPartBoss` | code, 134 | Prepares the two dragon fights and the Mammon fight, where several sprite objects count as one monster |
| 04:6b4f | `AnimateWalkFrameTile` | code, 33 | Moves the stripes in the tile of the walking frame by one pixel each frame |
| 04:6c15 | `BlinkStatusAura` | code, 86 | Shows a mark left and right of Brian in turn while Vampire's Touch, Magic Barrier or Confusion is active |
| 04:6c6b | `ShowEscapeSign` | code, 152 | Shows ESC over Brian at the edge of the battle screen |
| 04:6d03 | `DismissInfoWindow` | code, 46 | Closes the window with the monster's name early when A or B is pressed |

## Bank 05

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 05:4000 | `LoadEvent` | code, 62 | Finds the script and the messages of a story event |
| 05:403e | `EventLoadBoatLanding` | code, 141 | (likely) Picks one of the three boat-ride scripts by the map you are on, for the boat landing tile that no map uses |
| 05:40cb | `EventUpdate` | code, 1103 | Runs a story event for one frame: carries on with whatever is moving, shaking or fading, and runs the next command once nothing is busy |
| 05:4493 | `RunEventCommand` | code, 170 | Carries out the next command of a story script |
| 05:453d | `EventCmd_00_Spawn` | code, 56 | Story command 00: A character appears |
| 05:4575 | `EventCmd_01_WalkCharacter` | code, 89 | Story command 01: A character walks or turns. Several in a row move together |
| 05:45ce | `TextStartEventMessage` | code, 81 | Story command 02: shows a message of the event |
| 05:461f | `EventCmd_03_RemoveCharacter` | code, 27 | Story command 03: Removes a character |
| 05:463a | `EventCmd_04_MoveCamera` | code, 34 | Story command 04: Moves the camera |
| 05:465c | `EventCmd_05_ShakeScreen` | code, 21 | Story command 05: Shakes the screen |
| 05:4671 | `EventCmd_06_FlashScreen` | code, 34 | Story command 06: Flashes the screen |
| 05:4693 | `EventCmd_07_FadeColours` | code, 47 | Story command 07: Fades the colours to black, or back |
| 05:46c2 | `EventCmd_08_ChangeMap` | code, 158 | Story command 08: Changes the map |
| 05:4760 | `EventCmd_09_Battle` | code, 27 | Story command 09: Starts a scripted battle (list at 08:4527) |
| 05:477b | `EventCmd_0a_PaintColumns` | code, 27 | Story command 0a: Paints over columns of the map, one at a time |
| 05:4796 | `EventCmd_0b_SharedScene` | code, 64 | Story command 0b: Runs shared scene 0 or 1 (the dragon's entrance and exit); 2 returns |
| 05:47d6 | `EventCmd_0c_Sound` | code, 15 | Story command 0c: Plays a sound or music |
| 05:47e5 | `EventCmd_0d_End` | code, 49 | Story command 0d: Sets the flag and ends the event |
| 05:4816 | `EventCmd_0e_Separator` | code, 9 | Story command 0e: Waits for walking characters before starting the next ones |
| 05:481f | `EventCmd_0f_ShowBrian` | code, 26 | Story command 0f: Hides or shows Brian |
| 05:4839 | `EventCmd_10_WalkBrian` | code, 45 | Story command 10: Brian walks or turns |
| 05:4866 | `EventCmd_11_PlaceBrian` | code, 40 | Story command 11: Places Brian |
| 05:488e | `EventCmd_12_Wait` | code, 13 | Story command 12: Waits |
| 05:489b | `EventCmd_13_FadeScreen` | code, 46 | Story command 13: Fades the screen in or out |
| 05:48c9 | `EventCmd_14_CloseText` | code, 15 | Story command 14: Closes the text box |
| 05:48d8 | `EventCmd_15_GiveKeyItem` | code, 20 | Story command 15: Gives a key item, counted from the Earth Orb |
| 05:48ec | `EventCmd_16_RestartGame` | code, 171 | Story command 16: Restarts the game |
| 05:48ef | `EventCmd_17_GlideCharacter` | code, 63 | Story command 17: A character glides without walking |
| 05:492e | `EventCmd_18_SetFlag` | code, 24 | Story command 18: Sets a story flag |
| 05:4946 | `EventCmd_19_ClearFlag` | code, 23 | Story command 19: Clears a story flag |
| 05:495d | `EventCmd_1a_BrianPose` | code, 12 | Story command 1a: Brian strikes a pose |
| 05:4969 | `EventCmd_1b_WalkThroughWalls` | code, 14 | Story command 1b: Brian can walk through walls until the map changes |
| 05:4977 | `EventCmd_1c_BrianLeaps` | code, 74 | Story command 1c: Brian leaps sideways |
| 05:49c1 | `EventCmd_1d_KeepMusic` | code, 24 | Story command 1d: Keeps the music playing across map changes |
| 05:49d9 | `EventCmd_1e_FadeMusic` | code, 14 | Story command 1e: Fades out the music |
| 05:49e7 | `EventCmd_1f_WriteFin` | code, 29 | Story command 1f: Writes the word "fin" in the corner of the last credits picture, dot by dot, in 128 frames |
| 05:4a04 | `EventCmd_20_FlashbackColours` | code, 23 | Story command 20: Sepia flashback colours |
| 05:4a1b | `EventCmd_21_BrianShadow` | code, 80 | Story command 21: Brian's shadow |
| 05:4a6b | `EventCmd_22_BrianJumps` | code, 25 | Story command 22: Brian jumps |
| 05:4a84 | `EventCmd_23_WindowOff` | code, 13 | Story command 23: Turns the window layer off |
| 05:4a91 | `EventCmd_24_DissolveCharacter` | code, 118 | Story command 24: A character dissolves and vanishes, in 80 frames. The second value says how its pictures are stored: 4 or 8 tiles per direction |
| 05:4b07 | `EventCmd_25_FreezeCharacter` | code, 33 | Story command 25: Freezes a character's picture, so that it stays still while it dissolves. It marks the sprite object as one to skip (00:2379) |
| 05:4b28 | `EventCmd_26_RaiseElement` | code, 23 | Story command 26: Raises one element level |
| 05:4b3f | `EventCmd_27_EndingMap` | code, 150 | Story command 27: Like 08, but used for the ending |
| 05:4bd5 | `EventDrawFlash` | code, 92 | Switches the screen colours between white and normal while a story event flashes the screen; called while the screen is being refreshed |
| 05:4c31 | `EventDarkenColours` | code, 88 | Makes 32 Game Boy Color colours one step darker, and notes whether any of them is not black yet |
| 05:4c89 | `EventDarkenGreys` | code, 58 | Makes one set of four greys one step darker, for the fade to black on an original Game Boy |
| 05:4cc3 | `EventRestoreColours` | code, 142 | Brings 32 Game Boy Color colours one step closer to the map's own colours, and notes whether any still differ |
| 05:4d51 | `EventRestoreGreys` | code, 113 | Brings the background and character greys one step back to normal, for the fade back in on an original Game Boy |

## Bank 06

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 06:4000 | `RunMenu` | code, 1842 | Runs the page of the menu that is open |
| 06:42be | `MenuUseItem` | code, 377 | Uses a healing item from the menu: refuses it if HP or MP is already full, otherwise restores it and takes the item away |
| 06:49c2 | `MenuReadButtons` | code, 364 | Turns the buttons into one menu action (A, B, right, left, up, down or Start), handles holding a direction, and restarts the game on A+B+Select+Start |
| 06:4a86 | `MenuLoadMainPage` | code, 479 | Draws the main menu page: Brian's portrait, the four choices, his stats with their growth percentages and the four element levels |
| 06:4c65 | `MenuLoadItemPage` | code, 154 | Draws the item page: HP and MP at the top and the item list below |
| 06:4cff | `MenuLoadWingPage` | code, 376 | Draws the wings page: the wings you own, the cursor on the first of them, and where it goes |
| 06:4ef3 | `MenuLoadValuablesPage` | code, 124 | Draws the valuables page: the number of spirit gemstones and the list of key items |
| 06:4f6f | `MenuLoadSavePage` | code, 279 | Draws the page with the three save files, for both saving and loading |
| 06:5086 | `MenuCopyBlock` | code, 27 | Copies a rectangle of squares to the screen map |
| 06:50a1 | `MenuDrawTwoDigits` | code, 15 | Draws a number from 0 to 99 as two digits |
| 06:50b0 | `MenuDrawThreeDigits` | code, 26 | Draws the last three digits of a stored number |
| 06:50ca | `MenuSetDrawPosition` | code, 9 | Remembers where to draw next |
| 06:50d3 | `MenuGetDrawPosition` | code, 9 | Gets back the remembered place to draw |
| 06:50dc | `MenuReadWord` | code, 4 | Reads a two-byte number or address, high byte first |
| 06:50e0 | `MenuCopyHLToDE` | code, 5 | Copies register pair HL to DE |
| 06:50e5 | `MenuDrawText` | code, 152 | Writes a menu text into the text area in memory; Japanese letters with a voicing mark get the mark in the row above |
| 06:517d | `MenuClearText` | code, 14 | Fills rows of the text area in memory with blanks |
| 06:518b | `MenuDrawItemNames` | code, 73 | Writes the names of up to six items, and stops at the first empty place |
| 06:51d4 | `MenuDrawItemList` | code, 111 | Prepares the six visible places of the item list, with arrows that depend only on how far the list is scrolled |
| 06:52cc | `MenuDrawWingText` | code, 131 | Prepares the name and destination of the chosen wings, or a message that wings do not work here |
| 06:534f | `MenuDrawSaveSummary` | code, 144 | Draws the HP, MP and four element levels stored in one save file |
| 06:53df | `MenuDrawSaveQuestion` | code, 84 | Prepares the question before saving, which is different when the file already holds a game |
| 06:5548 | `MenuDrawValuablesList` | code, 193 | Prepares the visible part of the key item list, leaving gaps for the ones you do not have |
| 06:5609 | `MenuDrawValuableText` | code, 88 | Prepares the description of the chosen key item |
| 06:5661 | `MenuDrawSoundMode` | code, 90 | Prepares the sound mode line with the chosen tune number |
| 06:56ca | `MenuBuildWindow` | code, 91 | Builds an empty framed window of a given size in memory |
| 06:5725 | `MenuShowWindow` | code, 94 | Copies up to five rows of a prepared window to the screen while it is being refreshed |
| 06:5783 | `MenuShowText` | code, 87 | Copies up to four rows of prepared text to the screen while it is being refreshed |
| 06:57da | `RunLoadScreen` | code, 344 | Runs the screen where you choose a saved game |
| 06:58c0 | `LoadScreenDrawQuestion` | code, 87 | Prepares the question before loading, or the message that the file is empty, and remembers which of the two it was |
| 06:592b | `WingDestinationTable` | table | Where each pair of wings takes you |

## Bank 07

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 07:4000 | `RunTitleScreen` | code, 7 | Runs the current step of the title screen |
| 07:4021 | `TitleStep00_LoadSunsoft` | code, 172 | Title step 0: clears the screen, checks the three saves to choose the first option, and loads the Sunsoft logo on a white screen |
| 07:40cd | `TitleStep01_ShowSunsoft` | code, 34 | Title step 1: shows the Sunsoft logo for 90 frames; A, B, Select or Start skips both logos |
| 07:40ef | `TitleStep02_LoadImagineer` | code, 123 | Title step 2: loads the Imagineer logo on a white screen |
| 07:416a | `TitleStep03_ShowImagineer` | code, 23 | Title step 3: shows the Imagineer logo for 90 frames, or until A, B, Select or Start is pressed |
| 07:4181 | `TitleStep04_LoadLogo` | code, 153 | Title step 4: loads the game's logo below the screen and starts the title music |
| 07:421a | `TitleStep05_SlideLogoUp` | code, 74 | Title step 5: slides the game's logo up into place, one pixel every two frames; a button skips to the finished title |
| 07:4264 | `TitleStep06_FadeToWhite` | code, 46 | Title step 6: fades the screen to white in 32 frames and then goes to the step waiting in d51b |
| 07:4292 | `TitleStep07_FadeFromWhite` | code, 49 | Title step 7: fades a logo in from white in 32 frames and then goes to the step waiting in d51b |
| 07:42c3 | `TitleStep08_FillInPicture` | code, 221 | Title step 8: fills in the emblem, subtitle and menu behind the logo, four squares a frame; A or Start skips it |
| 07:43a0 | `TitleStep09_LoadFullTitle` | code, 168 | Title step 9: puts up the finished title picture at once, after a skip or when coming back from the load screen |
| 07:4448 | `TitleStep10_ChooseStartOrLoad` | code, 229 | Title step 10: moves the cursor between START and LOAD, watches for the cheat, and starts a new game or opens the load screen |
| 07:450d | `TitleStep11_LoadStory` | code, 107 | Title step 11: sets up the opening story, with its letters and the bands that fade the text at the top and bottom |
| 07:4578 | `TitleStep12_ScrollStory` | code, 134 | Title step 12: scrolls the opening story, faster while A is held, then waits for the music to fade and starts story event 00 |
| 07:45fe | `TitleDrawFrame` | code, 204 | Does the title screen's work while the screen is being refreshed: new colours, four picture squares, or a line of the story |
| 07:46ca | `TitleColourMenu` | code, 37 | Colours START and LOAD so that the chosen one stands out (Game Boy Color only) |
| 07:46ef | `TitleClearSprites` | code, 11 | Empties the list of sprites |
| 07:46fa | `TitleCopyBlock` | code, 20 | Copies a rectangle of squares to the screen map |
| 07:470e | `TitlePlaceSprites` | code, 30 | Adds a group of sprites from a list, moved to a given place on the screen |
| 07:472c | `TitleSetWhiteColours` | code, 15 | Sets all the colours being shown to white |
| 07:473b | `TitleFadeGreysToWhite` | code, 19 | Sets the greys for one step of the fade to white on an original Game Boy |
| 07:476e | `TitleBrightenColours` | code, 63 | Makes a group of Game Boy Color colours one step brighter, up to white |
| 07:47ad | `TitleFadeGreysFromWhite` | code, 19 | Sets the greys for one step of the fade in from white on an original Game Boy |
| 07:47e0 | `TitleDarkenColoursToTarget` | code, 82 | Brings a group of Game Boy Color colours one step down from white towards the picture's own colours |
| 07:4832 | `CheckTitleCheat` | code, 96 | Compares the last 33 presses with the cheat |
| 07:4892 | `CheatButtons` | table | The 33 presses of the cheat, newest first |
| 07:48b3 | `CheatStats` | table | Stats that the cheat gives |
| 07:48c5 | `CheatItems` | table | Items that the cheat gives |

## Bank 08

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 08:4010 | `BattleBackgroundTable` | table | 18 battle backgrounds |
| 08:4142 | `RunMonsterTurn` | code, 291 | Counts down a monster's effects and runs its behaviour routine |
| 08:4259 | `MonsterStatToDigits` | code, 24 | Turns a monster's two-byte value into digits for the info window, or into question marks from 1000 up |
| 08:4271 | `LoadMonster` | code, 162 | Copies a monster's record to its place in battle and loads its sprites |
| 08:4313 | `CreateMonsterObject` | code, 170 | Creates the sprite object for the monster just loaded and clears its effect timers |
| 08:43bd | `SetWalkRange` | code, 133 | Works out how far a fighter may walk this turn: agility / 12 tiles, from 1 to 20 |
| 08:4442 | `FindWalkFrameTiles` | code, 153 | Turns a walking range in pixels into the screen map addresses and the length of the four sides of its frame |
| 08:4527 | `ScriptedBattleTable` | table | Monster groups of the story battles |
| 08:4615 | `RandomBattleTable` | table | 8 monster groups for each area |
| 08:4d15 | `MonsterNames` | text | Names of the monsters |

## Bank 0f

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 0f:4000 | `ElementWeaknessTable` | table | The opposite of each element |
| 0f:4004 | `ExperienceTable` | table | Experience needed for each level |
| 0f:4214 | `Behaviour_Chaser` | code, 41 | Walks to you; if it touches you it uses its second attack (or hits you if it has none), otherwise its first attack |
| 0f:423d | `Behaviour_Brawler` | code, 48 | Walks to you and only attacks if it touches you, with its second attack |
| 0f:426d | `Behaviour_ChasingCaster` | code, 48 | Walks to you, then always uses its first attack |
| 0f:429d | `Behaviour_Guard` | code, 39 | Stands still; uses its second attack (or hits you if it has none) if you are in reach, otherwise its first attack |
| 0f:42c4 | `Behaviour_Unused` | code, 71 | A behaviour that no monster has |
| 0f:430b | `Behaviour_Turret` | code, 33 | Stands still and always uses its first attack |
| 0f:432c | `Behaviour_RandomTurret` | code, 70 | Stands still; first attack 2 times in 3, second 1 time in 3 |
| 0f:4372 | `Behaviour_RandomChaser` | code, 77 | Walks to you, then uses its first attack 2 times in 3 and its second 1 time in 3 |
| 0f:43bf | `IsBrianInReach` | code, 79 | Tests whether Brian stands close enough to a monster to be hit |
| 0f:440e | `BoxTouchesBrian` | code, 49 | Checks whether the monster's box, at its width and height, overlaps Brian's 16 x 16 pixels; carry is clear when it does |
| 0f:443f | `Remainder` | code, 14 | Returns the remainder of A divided by B, or B itself when A is 0; used to make a 1 in 3 choice from the loop counter |
| 0f:444d | `StartMonsterTurn` | code, 46 | Prepares a monster's turn |
| 0f:447b | `PlanWalkToBrian` | code, 98 | Plans a monster's walk towards Brian |
| 0f:44dd | `CopyMonsterBox` | code, 31 | Copies the acting monster's position and size to c59a-c59d for the collision check |
| 0f:44fc | `UpdateMonsterSprite` | code, 42 | Copies the acting monster's position and facing to its sprite object |
| 0f:4526 | `WalkStep` | code, 264 | Moves a monster one step along its planned walk |
| 0f:462e | `UseFirstAttack` | code, 67 | Starts a monster's first attack |
| 0f:4671 | `UseSecondAttack` | code, 76 | Starts a monster's second attack, or a physical hit if it has none |
| 0f:46bd | `FinishMonsterAttack` | code, 104 | Waits until the attack is over and ends the turn |
| 0f:46fc | `Behaviour_Dragon` | code, 319 | Boss: its own way of fighting, see docs/MONSTERS.md |
| 0f:47e9 | `Behaviour_DragonSecondFight` | code, 386 | Boss: its own way of fighting, see docs/MONSTERS.md |
| 0f:491f | `MoveDragonStep` | code, 60 | Moves the dragon one pixel every 4 passes; after 16 pixels it ends the turn or, 1 time in 4, starts an attack |
| 0f:49b1 | `Behaviour_Leonardo` | code, 92 | Boss: its own way of fighting, see docs/MONSTERS.md |
| 0f:4a0d | `Behaviour_Kiliac` | code, 184 | Boss: its own way of fighting, see docs/MONSTERS.md |
| 0f:4ac5 | `Behaviour_Shilf` | code, 203 | Boss: its own way of fighting, see docs/MONSTERS.md |
| 0f:4b90 | `Behaviour_Mammon` | code, 115 | Boss: its own way of fighting, see docs/MONSTERS.md |
| 0f:4c03 | `SlideInfoWindow` | code, 84 | Slides the window with the monster's name up or down and holds it for 60 frames in between |
| 0f:4c57 | `BlinkTarget` | code, 43 | Makes the monster that Brian's staff can reach blink, hidden for 8 passes and shown for 8 |
| 0f:4c82 | `DrawBrianWalkFrame` | code, 421 | Draws the frame that shows how far Brian may walk, saving the tiles under it, and puts them back when his turn ends |
| 0f:4c95 | `DrawMonsterTurnStep` | code, 622 | Draws a monster's turn one step per frame: clears the info window, adds the Soul Searcher numbers, shows the name, then draws and later removes its walking frame |
| 0f:4f07 | `GrowMaxHP` | code, 37 | Adds 10 points to the maximum HP counter after a physical hit and raises maximum HP by 1 at 100 points, up to 499 |
| 0f:4f2c | `GrowDefense` | code, 92 | Adds the damage Brian took to a running total and gives 3 defence points for each 1/16 of his maximum HP in it |
| 0f:4f88 | `SetDefenseGrowthStep` | code, 31 | Works out 1/16 of Brian's maximum HP at the start of a battle, the damage needed for 3 defence points |
| 0f:4fa7 | `DrawDamageNumbers` | code, 282 | Draws the damage or healing number over each fighter for 30 passes and clears the numbers afterwards |
| 0f:50c1 | `SeparateDamageNumbers` | code, 112 | Moves a damage number sideways when it would overlap one already drawn |
| 0f:5131 | `FlashHitFighters` | code, 72 | Counts down the 16-pass timer of every fighter that was just hit and flashes its sprites in another palette |
| 0f:5179 | `ApplyHit` | code, 602 | Applies a hit to the target (B: 0 physical, 1 spell, 2 instant defeat): takes the HP, sets the number to show and handles defeat, rewards and the end of the battle |
| 0f:540e | `RemoveProjectile` | code, 91 | Frees a projectile with its object and sprites, and ends the spell when the last one is gone |
| 0f:5469 | `CalculateStaffDamage` | code, 192 | Works out the damage of a physical hit |
| 0f:5529 | `CalculateSpellDamage` | code, 215 | Works out the damage of a spell: power, element and defence |
| 0f:5600 | `GiveExperience` | code, 198 | Pays the experience of the whole group and checks for a new level |
| 0f:56c6 | `RollItemDrop` | code, 92 | Decides whether a beaten monster's group gives an item, and whose |

## Bank 10

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 10:40ae | `SpellPressValues` | table | What each press adds to the place in the spell table |
| 10:43b6 | `StartStraightLine` | code, 65 | Prepares a straight flight from the point at HL to the point at DE: stores the two distances in d831 and d832, the step of d836 pixels with its sign for each axis in d833 and d834, and clears the line error d835 |
| 10:43f7 | `StepStraightLine` | code, 90 | Moves the point at HL one step along the prepared line: the longer axis moves every time, the shorter one only when the error in d835 runs over |
| 10:44b4 | `StepLightColumn` | code, 290 | Screen-refresh step of the battle light column: draws one more row upward from the fighter's feet, then keeps the two column tiles moving, and when the timer cc23 runs out hands over to the routine that puts the background back |
| 10:45d6 | `HitWhatTheSpellTouches` | code, 81 | Hits every target that the spell's box touches |
| 10:4627 | `HitEveryTarget` | code, 58 | Hits every living target, wherever it stands |
| 10:4661 | `PickMonsterWithoutEffect` | code, 78 | Returns the first living monster that does not have timed effect number C yet, or the first living monster if all have it; returns Brian when a monster is casting |
| 10:46af | `SetLightColumnArea` | code, 84 | Works out from a fighter's position and size where its light column goes: width in tiles, top-left tile, left, right and bottom edge (cc31, cc36-cc38, cc3a, cc3b) |
| 10:4703 | `StartEffectIcon` | code, 44 | Turns a sprite object into the small sign that appears over a fighter after a status spell, with the animation in DE, the first tile in cb2d and the position in cb2b and cb2c |
| 10:472f | `ShowIconOverTarget` | code, 57 | Puts the status sign with tile A over the middle of the spell's target and plays sound 1a |
| 10:4768 | `ShowIconOverCaster` | code, 59 | Puts the status sign with tile A over the middle of the caster and plays sound 1a |
| 10:481b | `RaiseStat` | code, 49 | Raises the two-byte stat at HL by a quarter if cb0a is 1, otherwise by half, and returns in B the timer bit (80) that marks the 50% version |
| 10:484c | `StartFieldLightColumn` | code, 130 | Starts the light column around Brian on the field for healing, exit and return |
| 10:48ce | `StepFieldLightColumn` | code, 239 | Screen-refresh step of the light column on the field: lets it grow upward, then hands over to the travel ending or, for spells that work in both places (cb03 = 2), to the healing ending |
| 10:4997 | `FinishTravelSpell` | code, 101 | Removes the light column row by row, then, if the map allows it, loads the saved place for exit (c14f) or return (c149) and fades to that map; otherwise nothing more happens |
| 10:49fc | `FinishFieldHealing` | code, 53 | Removes the light column row by row, then starts the 30 frames that show the healed amount |
| 10:4a31 | `ShowHealedAmountOnField` | code, 72 | Shows the three digits of the healed HP above Brian until the timer runs out, then clears them and marks the spell as finished |
| 10:4ab9 | `BeginProjectile` | code, 19 | On a projectile's first frame changes its state from 1 to 2 and plays the spell's sound; always returns HL on the projectile's byte 1 |
| 10:4acc | `BeginProjectileAndCountLife` | code, 12 | Does BeginProjectile, then takes one frame off the projectile's life; at zero it ends the projectile and returns straight past its caller |
| 10:4ad8 | `RestartProjectile` | code, 92 | Starts a projectile over: first animation, full life, timer byte 3 reset, position back at the caster, and the sound again |
| 10:4b34 | `GetProjectileObject` | code, 6 | With HL on a projectile's byte a, returns the address of its sprite object |
| 10:4b3a | `DirectionFromSpeed` | code, 52 | Turns a speed (B down, C right) into the picture number 1-8: left, up-left, up, up-right, right, down-right, down, down-left |
| 10:4b6e | `OffsetProjectileStart` | code, 46 | Moves a new projectile down and right by half the difference between its own size and the target's size |
| 10:4bb7 | `SpellMenuInput` | code, 640 | Handles the buttons of the spell menu: A casts, B takes the last element back or leaves, Start closes, and a direction adds an element if there is enough MP and the element levels suffice |
| 10:4e37 | `CastSpell` | code, 189 | Creates all projectiles of the spell in cb02-cb1a; Brian's are aimed at the living monsters one after another, a monster's all at Brian, and then the caster's turn ends |
| 10:4ef4 | `InitProjectile` | code, 177 | Fills one 20-byte projectile record and its sprite object from the spell record |
| 10:4fa5 | `StepProjectiles` | code, 48 | Every frame, runs the spell's routine for each active projectile, and holds back the later ones until the start delay (byte 1) of the one before has run down |
| 10:4fd5 | `IsTouchedBySpell` | code, 124 | Compares the spell's box (cb1b, cb1c, cb14, cb15) with the fighter at HL: B = 1 if they touch, 0 if not or if the fighter was hit less than 16 frames ago, 2 if it is already defeated |
| 10:5051 | `EndProjectile` | code, 91 | Removes a projectile and its sprites; after the last one it marks the spell as finished and sets the 30-frame waits that follow |
| 10:50ac | `CastSecondPart` | code, 181 | Creates a fresh set of projectiles from a newly loaded record in the middle of a spell; same as CastSpell except that it does not skip defeated monsters |
| 10:5161 | `SpellFireBall` | code, 240 | Frame routine of Fire Ball, Homing Arrow and Wind Cutter: flies in short straight legs and aims anew at its target after each leg, until it touches it, leaves the screen or runs out of life |
| 10:5251 | `SpellHotSteam` | code, 95 | Frame routine of Hot Steam: one still cloud after another appears 16 pixels from the caster, each in the next of the 8 directions, and hurts what it touches on its first frame only |
| 10:52b0 | `SpellCompression` | code, 405 | Shrinks the target and halves its attack for the rest of the battle |
| 10:53a7 | `SpellMagmaBall` | code, 78 | Frame routine of Magma Ball: starts the rising lava and the screen wobble, then hits every target once |
| 10:53f5 | `DrawRisingMagma` | code, 173 | Screen-refresh step of Magma Ball: covers the screen with lava from the bottom up, one row per frame, then waits and has the background put back |
| 10:5462 | `SpellCyclone` | code, 129 | Frame routine of Cyclone: flies in a straight line through the place where the target stood at the start, through everything, and hurts all it touches |
| 10:54e3 | `SpellWaterPillar` | code, 142 | Frame routine of Water Pillar and Fire Pillar: one pillar stands right in front of the caster and hurts what it touches on its first frame only |
| 10:5571 | `SpellFireBomb` | code, 203 | Frame routine of Fire Bomb: thrown forward in a low arc for 36 frames, then one explosion that hurts what its 64 x 32 box touches |
| 10:563c | `SpellIceKnife` | code, 125 | Frame routine of Ice Knife and Ultimate Wind: stays on the target for its whole life and then hits it without any check of position |
| 10:56b9 | `SpellRock` | code, 387 | Frame routine of Rock Lv1 and Lv2: the rock hangs over the caster's head, is thrown forward and hurts what it touches where it lands |
| 10:583c | `SpellRockShower` | code, 192 | Frame routine of Rock Shower: 12 falling rocks that are only for show, then one hit on every target when the last one ends |
| 10:5910 | `SpellAvalanche` | code, 214 | Frame routine of Avalanche: each rock falls three times at random places around the caster and hurts what it touches at the moment it lands |
| 10:59e6 | `SpellLargeCutter` | code, 140 | Frame routine of Large Cutter: a tall blade flies straight forward across the screen, through everything, and hurts all it touches |
| 10:5a72 | `SpellRockLv3` | code, 312 | Frame routine of Rock Lv3: thrown like the smaller rocks, hurts what the lower half of the rock touches on landing, then breaks into 12 splinters |
| 10:5baa | `SpellRockSplinters` | code, 114 | Frame routine of the 12 splinters of Rock Lv3: they fly up from the landing place for a few frames and hurt nobody |
| 10:5c28 | `SpellMagnetRock` | code, 294 | Frame routine of Magnet Rock: two rocks rush at the first target from both sides and it is hit once, without any check of position |
| 10:5d4e | `SpellRollingRock` | code, 235 | Frame routine of Rolling Rock: each rock drops in near the screen edge behind the caster, then rolls across the screen and hurts all it touches |
| 10:5e3c | `SpellWalkingWater` | code, 189 | Frame routine of Walking Water: a pillar in front of the caster jumps 16 pixels forward every 12 frames and hurts what it touches at each jump |
| 10:5ef9 | `SpellExtinction` | code, 189 | Defeats the target at once |
| 10:5f7b | `SpellWindBomb` | code, 120 | Frame routine of Wind Bomb: small blasts fly out from the caster in the 8 directions, one after another, and each ends at the first thing it hits or after 30 pixels |
| 10:5ff3 | `SpellIceWall` | code, 102 | Frame routine of Ice Wall: starts the ice that spreads over the screen and then hits every target once |
| 10:6059 | `DrawSpreadingIce` | code, 207 | Screen-refresh step of Ice Wall: covers the screen from the middle outward, one column to each side per frame, then keeps the ice tiles moving until the time is up |
| 10:60e8 | `SpellSoulSearcher` | code, 177 | Shows the target's HP, attack, defence, agility and element for 8-15 turns |
| 10:615e | `SpellDrainMagic` | code, 235 | Restores MP equal to 1/8 of the target's HP; the target is not hurt |
| 10:620c | `SpellSilence` | code, 264 | Stops the target casting for 2-5 turns |
| 10:62d9 | `SpellRestriction` | code, 282 | Stops the target moving or acting for 2-5 turns |
| 10:63b8 | `DrawRestrictionColumns` | code, 287 | (likely) Screen-refresh step of Restriction: blanks the background from the top down, draws a column of rings over the whole height of the screen at each target, then keeps the rings moving and at the end has the background put back |
| 10:6497 | `SpellPowerStaff` | code, 186 | Raises your attack by a quarter or a half for 4-11 turns |
| 10:64ee | `SpellEvade` | code, 260 | Raises your agility by a quarter or a half for 4-11 turns |
| 10:6552 | `SpellSpiritArmor` | code, 260 | Raises your defence by a quarter or a half for 4-11 turns |
| 10:65b6 | `SpellSlowEnemy` | code, 292 | Halves the target's agility for 4-11 turns |
| 10:663c | `SpellWeakness` | code, 329 | Lowers the target's defence by a quarter or a half for 4-11 turns |
| 10:66e7 | `SpellWeakenAll` | code, 315 | Lowers the defence of every target by 25% for 2-5 turns |
| 10:67e7 | `DrawWeakenAllColumns` | code, 289 | Screen-refresh step of Weaken All: lets a light column grow upward from each target, hides the sprites inside them, and at the end has the background put back |
| 10:68c8 | `AnimateLightColumnTiles` | code, 62 | Turns the pixels of the two light-column tiles one step, one to the left and one to the right, so the column seems to move |
| 10:6906 | `SpellEscape` | code, 257 | Ends the battle (not scripted ones) |
| 10:6967 | `SpellInvalidity` | code, 244 | Ends every timed effect on you |
| 10:69bb | `SpellHealing` | code, 207 | Restores a quarter or half of your maximum HP, plus 0-7 |
| 10:6a27 | `HealFighter` | code, 87 | Gives the fighter at HL half of its maximum HP, or a quarter if cb0a is 0, plus 0-7, up to the maximum, shows the amount, and copies it to Brian's saved HP when he is the caster |
| 10:6a7e | `SpellExit` | code, 14 | In a dungeon, takes you back to where you came in |
| 10:6a8c | `SpellReturn` | code, 13 | On the field, takes you back to where you last left a town |
| 10:6a99 | `SpellWindWalk` | code, 252 | Lets you move as far as you like for 3-6 turns |
| 10:6af5 | `SpellVampiresTouch` | code, 174 | Heals you by 1/8 of the damage of your staff hits for 8-15 turns |
| 10:6b40 | `SpellMagicBarrier` | code, 250 | Blocks enemy spells for 2-5 turns |
| 10:6b9a | `SpellConfusion` | code, 250 | Damage you take is added to your MP for 5-12 turns |
| 10:6ccd | `SpellTable` | table | 84 sequences of presses and their spells |
| 10:74b9 | `ItemEffect_HP` | table | Spell record of items that restore HP |
| 10:74d8 | `ItemEffect_MP` | table | Spell record of items that restore MP |
| 10:74f7 | `ItemEffect_HP_and_MP` | table | Spell record of items that restore both |
| 10:7516 | `RockSplintersRecord` | table | Spell record of the harmless splinters of Rock Lv3 |

## Bank 11

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 11:4000 | `BossAttack_Solvaring` | code, 243 | Solvaring's own attack: shakes the ground and sends rock spikes up where Brian stands, three times in a row |
| 11:4287 | `BossAttack_Nepty` | code, 317 | Nepty's own attack: floods the whole screen from the top, hurts Brian about once a second while he is under water, and once more when the water is gone |
| 11:43c4 | `NeptyDrawFallingWater` | code, 60 | Drawing step 0 of Nepty's flood: covers one more row of the screen with the falling water, from the top down |
| 11:4400 | `NeptyDrawWater` | code, 37 | Drawing step 1: replaces one more row with calm water |
| 11:4425 | `NeptyMoveWater` | code, 18 | Drawing step 2: moves the picture of the water tiles down by one pixel |
| 11:4437 | `NeptyRestoreRow` | code, 80 | Drawing step 3: puts back one more row of the battle background |
| 11:44f3 | `BossAttack_Zelse` | code, 239 | Zelse's own attack: twelve leaves or feathers whirl over the whole screen for about four seconds |
| 11:45fa | `BossAttack_Fargo` | code, 224 | Fargo's own attack: sends 5 to 8 big balls of flame, one at a time, from the top of the screen to where Brian stands when each is launched |
| 11:478a | `BossAttack_BeigisBlades` | code, 479 | Beigis's first attack: he swings and sends five blade waves at Brian, one after another |
| 11:4969 | `BossAttack_BeigisDash` | code, 407 | Beigis's second attack: he dashes at Brian himself and, if he touches him, slashes ten more times |
| 11:4eb2 | `BossAttack_LavaarFire` | code, 398 | Own attack of the Lavaar with 900 HP: the head of a beast slides in at a top corner, spits 3 to 6 fireballs at Brian and slides out again |
| 11:50b9 | `BossAttack_LavaarRing` | code, 381 | Own attack of the last Lavaar, with 1,500 HP: six splashes of water circle him in a growing ring, then the spinning ring drifts to where Brian stood |
| 11:5254 | `BossAttack_GuiltyFlames` | code, 287 | Guilty's second attack: two flames spin around him about three times while they move in and out |
| 11:5393 | `NeptyQueueDrawing` | code, 24 | Asks the next screen refresh to run one of the four drawing steps of Nepty's flood, chosen by A |
| 11:53ab | `NeptyDrawingSteps` | table | The four drawing steps of Nepty's flood |
| 11:53ab | `NeptyDrawingTable` | table | Not a routine: the addresses of the four drawing steps of Nepty's flood (43c4, 4400, 4425, 4437); the code right behind it, at 53b3, counts down to Nepty's next hit |
| 11:53b3 | `NeptyCountToHit` | code, 21 | Hits Brian every 60 frames while he is under water |
| 11:53c8 | `HitBrian` | code, 18 | Hits Brian with a boss's own attack |
| 11:53da | `GetCasterSprite` | code, 15 | Finds the sprite object of the monster that is attacking |
| 11:53e9 | `StepAttackPicture` | code, 85 | Shows the next picture of an attack's animation at its position; A is 0 while it runs and not 0 when it has ended |
| 11:543e | `EndAttack` | code, 91 | Shared ending of all nine attacks: frees the attack and its sprites, stops the shaking and lets Brian act again |
| 11:5499 | `HideCasterBody` | code, 15 | (likely) Hides the attacking monster's normal sprites for the moment, because the attack draws its body itself |
| 11:54a8 | `ReadTableToDE` | code, 13 | Reads entry A of a table of low-byte-first addresses into DE |
| 11:54b5 | `ReadTableToHL` | code, 13 | Reads entry A of a table of low-byte-first addresses into HL |
| 11:54c2 | `GetScreenRow` | code, 19 | Works out the address of row A of the tile map |
| 11:54d5 | `MultiplyAByDE` | code, 16 | Multiplies A by DE; the attacks use it with the sine table at 11:57a6 to move things in circles |
| 11:54e5 | `DivideUnused` | code, 14 | Divides A by B. Only 11:562c calls it, and nothing is known to call that |
| 11:54f3 | `AimAtPoint` | code, 65 | Works out the distance and direction from one point to another, so that something can fly there in a straight line |
| 11:5534 | `FlyStep` | code, 90 | Moves a point one step along the line that 11:54f3 worked out |
| 11:558e | `FlyStepBack` | code, 90 | Takes back the last step of 11:5534 |
| 11:55e8 | `AimAtPointUnused` | code, 68 | (likely) Nearly the same as 11:54f3. Nothing is known to call it |
| 11:562c | `FlyCurveUnused` | code, 168 | (likely) Like 11:5534 with an extra sideways movement. Nothing is known to call it |
| 11:56d4 | `RollTileDown` | code, 51 | Moves the picture of one tile down by one pixel row |
| 11:5707 | `PlaceSprites` | code, 20 | Puts a group of A sprites on screen around a point, from a list of offsets, tile numbers and attributes |
| 11:571b | `IsTouching` | code, 49 | Tells (carry clear) whether the attack's box touches a character of 16 x 16 pixels; it only tests the character's edges |
| 11:574c | `IsOnScreen` | code, 38 | Tells (carry set) whether an attack is still on the screen |
| 11:5772 | `SnapToTile` | code, 27 | Rounds a position to the nearest multiple of 8 pixels |
| 11:578d | `FaceBrian` | code, 25 | Works out whether the monster has to look right (1) or left (2) to face Brian, and keeps the old answer when they are level |
| 11:59a6 | `LotteryFieldCheck` | code, 120 | Runs on every pass on a map: turns text in the lottery house (map 112) into the lottery counter, and otherwise counts down the 255 steps until the pigeon comes |
| 11:5a1e | `RunLottery` | code, 908 | Runs the lottery: the counter (d51e = 0), the pigeon with the result (1) or the mailbox (2) |
| 11:5daa | `LotteryShowText` | code, 16 | Shows a message from bank 18 |
| 11:5dba | `PigeonFlap` | code, 73 | Draws the pigeon and shows the next of its three wing pictures every 8 frames |
| 11:5e03 | `LotteryDrawCursor` | code, 66 | Draws the number in the gemstone box and the cursor in front of the chosen prize |
| 11:5e45 | `LotteryLoadPigeon` | code, 50 | Loads the pictures of the flying pigeon into video memory, half of them in each of two frames |
| 11:5e77 | `LotteryLeaveCounter` | code, 22 | Puts back four tiles of the text box's picture set and lets Brian walk again |
| 11:5e8d | `LotteryOpenGemBox` | code, 70 | Saves what is on screen and draws the small box with the number of gemstones over it |
| 11:5ed3 | `LotteryCloseGemBox` | code, 37 | Puts back the part of the map that was under the gemstone box |
| 11:5ef8 | `LotteryDrawGemCount` | code, 19 | Writes the three digits of the gemstone count into its box |
| 11:5f0b | `LotterySetWindowX` | code, 10 | Sets how far from the left the text window is drawn |
| 11:5f15 | `LotteryPreviewGems` | code, 81 | Works out the gemstones you would have left after paying for the prize under the cursor, with a minus sign if you are short |
| 11:5f66 | `LotteryRemainder` | code, 14 | Divides A by B and returns the remainder, except that 0 divided by anything returns B; the draw is won when the result is 0 |
| 11:5f74 | `SplitOffDigit` | code, 11 | Divides A by B, giving the digit in C and the rest in A |
| 11:5f7f | `SaveScreenBlock` | code, 20 | Copies a block of the tile map (B rows, C columns) into memory |
| 11:5f93 | `DrawScreenBlock` | code, 20 | Copies a block of B rows and C columns from memory or ROM onto the tile map |
| 11:6147 | `LoadPrologueFont` | code, 82 | Clears the sprites and loads the colours and letters for the scrolling story text before a new game |
| 11:6d0f | `RunGameOverScreen` | code, 7 | Runs the current step of the GAME OVER screen |
| 11:6d24 | `GameOver_Start` | code, 50 | Step 0 of the GAME OVER screen: clears the sprites and gets the copying of its tiles ready |
| 11:6d56 | `GameOver_LoadTiles` | code, 63 | Step 1: waits while the tiles are copied, 128 bytes per frame, then gets the tile map ready |
| 11:6d95 | `GameOver_LoadMap` | code, 106 | Step 2: waits while the tile map is copied two rows per frame, then starts black and splits the screen at line 72 so that the two halves can slide separately |
| 11:6dff | `GameOver_SlideAndWait` | code, 56 | Step 3: lets the two words finish sliding together, then waits for the A button or 255 frames |
| 11:6e37 | `GameOver_Restart` | code, 171 | Step 4: restarts the game, which leads back to the title screen |
| 11:6e3a | `GameOver_FadeIn` | code, 60 | Step 5: fades in from black over 64 frames while the two words slide in from opposite sides |
| 11:6e76 | `GameOver_FadeOut` | code, 46 | Step 6: fades to white in 32 frames |
| 11:6ea4 | `GameOverVBlank` | code, 169 | Does the GAME OVER screen's copying during the screen refresh: tiles, then the tile map, then colours |
| 11:6f4d | `GameOverCopyBlock` | code, 20 | Copies a block of B rows and C columns onto the tile map; the same code as 11:5f93 |
| 11:6f61 | `GameOverFadeInGrey` | code, 19 | Sets the shades of the fade from black on a grey Game Boy, from a list of 32 |
| 11:6f94 | `FadeColoursToTarget` | code, 82 | Moves every colour one step from what is shown towards its target |
| 11:6fe6 | `GameOverFadeOutGrey` | code, 19 | Sets the shades of the fade to white on a grey Game Boy, from a list of 32 |
| 11:7019 | `FadeColoursToWhite` | code, 63 | Moves every colour one step towards white |

## Bank 12

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 12:431c | `StartStraightLine_12` | code, 65 | Bank 12 copy of StartStraightLine: prepares a straight flight from the point at HL to the point at DE |
| 12:435d | `StepStraightLine_12` | code, 90 | Bank 12 copy of StepStraightLine: moves the point at HL one step along the prepared line |
| 12:43b7 | `CastSpell_12` | code, 189 | Bank 12 copy of CastSpell, used to start the second part of a boss attack from a newly loaded record |
| 12:4474 | `InitProjectile_12` | code, 177 | Bank 12 copy of InitProjectile: fills one projectile record and its sprite object from the spell record |
| 12:4525 | `EndProjectile_12` | code, 91 | Bank 12 copy of EndProjectile: removes a projectile, and after the last one marks the attack as finished |
| 12:4580 | `BeginProjectile_12` | code, 19 | Bank 12 copy of BeginProjectile: on the first frame changes state 1 to 2 and plays the sound |
| 12:4593 | `RestartProjectile_12` | code, 92 | Bank 12 copy of RestartProjectile: starts a projectile over from the caster with full life |
| 12:45ef | `IsTouchedBySpell_12` | code, 124 | Bank 12 copy of IsTouchedBySpell: compares the attack's box with the fighter at HL |
| 12:466b | `HitWhatTheSpellTouches_12` | code, 83 | Bank 12 copy of HitWhatTheSpellTouches; unlike the original it returns B = 1 after hitting Brian, so the attack can react to the hit |
| 12:46be | `GetProjectileObject_12` | code, 6 | Bank 12 copy of GetProjectileObject: with HL on a projectile's byte a, returns the address of its sprite object |
| 12:46c4 | `DirectionFromSpeed_12` | code, 53 | Bank 12 version of DirectionFromSpeed: turns a speed into a picture number 1-8, but with the numbers for straight left and straight right swapped |
| 12:4ad4 | `DragonFireBreath` | code, 140 | Frame routine of the dragon's fire: fire balls leave its mouth in random directions and fly straight, and each starts again from the mouth twice |
| 12:4b68 | `DragonWaterShot` | code, 160 | Frame routine of the dragon's water shot: flies straight at Brian's place, and only if it hits does it load the second part, the splashes |
| 12:4c08 | `DragonWaterSplash` | code, 136 | Frame routine of the splashes after the dragon's water shot: each appears at a random place on Brian, can hurt him on that first frame only, then rises; three times each |
| 12:4c90 | `DragonWaterWave` | code, 226 | Frame routine of the dragon's water wave: after a 60-frame warning a band of water 64 pixels high sweeps across the screen near Brian's height and hurts him as long as it covers him |
| 12:4d72 | `DrawDragonWaterWave` | code, 318 | Screen-refresh step of the water wave: draws the band column by column from the left and widens the hit box with it, holds it for 60 frames, then puts the background back column by column |
| 12:4ec0 | `LeonardoBouncingArrows` | code, 198 | Frame routine of Leonardo's arrows: fly diagonally, bounce off the edges of the screen, pass through Brian, and each starts again from Leonardo twice |
| 12:4f86 | `KiliacWhirlwind` | code, 151 | Frame routine of Kiliac's whirlwind: waits 30 frames, then flies in a straight line through Brian's place to the edge of the screen |
| 12:501d | `KiliacSplittingWhirlwind` | code, 272 | Frame routine of Kiliac's other whirlwind: flies like the first and at the edge of the screen breaks into six shards from a second record |
| 12:512d | `KiliacWhirlwindShards` | code, 189 | Frame routine of the whirlwind's shards: each flies from the edge of the screen in a straight line at a random point around Brian |
| 12:51ea | `ShilfGatherShards` | code, 183 | (likely) Frame routine of Shilf's charging: shards flicker around him for 60 frames without hurting, then the second part, eight thrown shards, is loaded |
| 12:5361 | `ShilfThrowShards` | code, 206 | Frame routine of Shilf's shards: each flies straight at the place where Brian stood when the attack began, five times over |
| 12:542f | `AimAtSavedPoint` | code, 33 | Raises the projectile's state by one, prepares a straight line to the point saved in d1e2 and d1e3, and stores the line in the projectile's bytes 3-7 |
| 12:5450 | `MammonBeam` | code, 406 | (likely) Frame routine of Mammon's beam: an 80-frame warning, then a diagonal band from the middle of the screen to its lower right that hurts Brian as long as it covers him |
| 12:55e6 | `ShakeMammon` | code, 84 | (likely) Moves Mammon's three body objects round a 2-pixel square, one side per frame, while he charges |
| 12:563a | `DrawMammonBeam` | code, 274 | (likely) Screen-refresh step of Mammon's beam: draws a prepared full-screen picture column by column, holds it for 80 frames, then puts the background back column by column |
| 12:574c | `MammonDartsCharge` | code, 135 | (likely) Frame routine of Mammon's darts before they appear: an 80-frame warning, then the second record with six darts is loaded |
| 12:57d3 | `MammonDarts` | code, 267 | (likely) Frame routine of Mammon's darts: each drifts slowly to the right until it is next to Brian's column, then flies straight at him, 30 frames after the one before |
| 12:58de | `MammonBoltsCharge` | code, 135 | (likely) Frame routine of Mammon's bolts before they appear: an 80-frame warning, then the second record with three bolts is loaded |
| 12:5965 | `MammonBolts` | code, 335 | (likely) Frame routine of Mammon's bolts: three bolts fall to Brian's height, then each bursts at four spots in turn around its landing place and hurts what it touches there |

## Bank 18

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 18:5fd1 | `BattleItemUpdate` | code, 500 | Runs the item window in battle for one frame: moves through the list, uses the chosen item, or closes the window |
| 18:6177 | `BattleItemLoadSymbols` | code, 42 | Copies the cursor, the scroll arrows and the letters of the item window's title to video memory |
| 18:61a1 | `BattleItemPrepareWindow` | code, 80 | Draws the empty item window just below the screen, ready to slide up |
| 18:61f1 | `BattleItemSlideUp` | code, 20 | Slides the item window up by 4 pixels a frame until it is fully open |
| 18:6205 | `BattleItemDrawNothing` | code, 1 | Does nothing: the window is open but its text is not ready yet |
| 18:6206 | `BattleItemDrawCursor` | code, 54 | Draws the cursor and the scroll arrows of the item window, and starts the text when the list has changed |
| 18:623c | `BattleItemSlideDown` | code, 146 | Slides the item window down again, then puts the HP and MP line back and loads the pictures of the item's effect |
| 18:6298 | `BattleItemUpdateArrows` | code, 58 | Works out whether there are items above and below the chosen one, for the two scroll arrows |
| 18:62d2 | `BattleItemRemove` | code, 25 | Takes the used item out of the item list and closes the gap |
| 18:62eb | `BattleItemIsHPFull` | code, 16 | Compares HP with maximum HP, to refuse a healing item that would do nothing |
| 18:62fb | `BattleItemIsMPFull` | code, 16 | Compares MP with maximum MP, to refuse an MP item that would do nothing |
| 18:630b | `BattleItemReadAmount` | code, 19 | Looks up how much HP or MP the chosen item restores |
| 18:63f6 | `ItemHealAmounts` | table | How much each item restores |
| 18:6406 | `BattleItemTable` | table | The spells of the six battle items |

## Bank 1a

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 1a:5f00 | `SpellWindow_LoadTiles` | code, 22 | Steps 0 to 3 of preparing the spell window: copies its 32 tiles, 8 per frame |
| 1a:5f16 | `SpellWindow_Show` | code, 85 | Step 4: draws the window's five rows and switches the window on while it is still closed |
| 1a:5f6b | `SpellWindow_SlideUp` | code, 24 | Step 5: slides the window up 4 pixels per frame until it is open |
| 1a:5f83 | `SpellWindow_SlideDown` | code, 197 | Step 6: slides the window away, loads the chosen spell's pictures meanwhile, and gives control back |
| 1a:6012 | `SpellWindow_DrawLevels` | code, 95 | Step 7, no element pressed yet: draws the four element levels and the places for the presses |
| 1a:6071 | `SpellWindow_DrawPresses` | code, 59 | (likely) Step 8 and up: shows the elements pressed so far and then lets the text routine write the spell's name |
| 1a:60ac | `BuildSpellWindowMap` | code, 24 | Prepares the spell window's layout in memory, adjusted to where its tiles are loaded |
| 1a:60c4 | `SpellWindow_DrawNumber` | code, 10 | Writes a number from 0 to 99 as two digit tiles |

## Bank 22

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 22:6ec0 | `Font` | picture | The font |
| 22:78c0 | `Font_part2` | picture | The rest of the font |

## Bank 23

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 23:4000 | `AnimatedTileTable` | table | The 17 routines for moving map tiles |
| 23:4022 | `AnimTiles_None` | code, 1 | Does nothing: for maps and battles without moving tiles |
| 23:4023 | `AnimTiles_Sea` | code, 48 | Moves the waves of seas, lakes and rivers, and the foam on Melrode's beach |
| 23:4053 | `AnimTiles_LarapoolWater` | code, 57 | Moves the canals and the fountain of Larapool |
| 23:4092 | `AnimTiles_DragonBattle` | code, 64 | Moves one background tile of the two dragon battles sideways |
| 23:40d2 | `AnimTiles_CaveWater` | code, 13 | Moves the water of Cull Hazard and the lava of Boil Hole sideways |
| 23:40df | `AnimTiles_Shamwood` | code, 51 | Moves the water and the twelve floor flames of the temple in Shamwood |
| 23:4112 | `AnimTiles_Candles` | code, 33 | Makes the candles in Melrode Monastery flicker |
| 23:4133 | `AnimTiles_Windmill` | code, 50 | Turns the machinery in Normoon's three windmills |
| 23:41dd | `AnimTiles_LimelinWater` | code, 51 | Moves the water and the fountain of Limelin |
| 23:4216 | `AnimTiles_Torches` | code, 33 | Makes the wall torches in Shamwood's inner rooms flicker |
| 23:4237 | `AnimTiles_HouseFire` | code, 34 | Makes the fireplace in the houses of most towns flicker |
| 23:4259 | `AnimTiles_CastleRoomFire` | code, 39 | Makes the fireplace in the rooms of Dondoran and Limelin Castle flicker |
| 23:4286 | `AnimTiles_CastleHallFire` | code, 39 | Makes the fireplace in one other room of each of the two castles flicker |
| 23:42b3 | `AnimTiles_CabinFire` | code, 34 | Makes the fireplace in country houses, cabins and roadside inns flicker |
| 23:42d5 | `AnimTiles_LimelinHouseFire` | code, 34 | Makes the fireplace in five houses of Limelin flicker |
| 23:42f7 | `AnimTiles_CalmWater` | code, 20 | Moves the water of Blue Cave and of two paths in the World of Mammon sideways |
| 23:430b | `AnimTiles_Well` | code, 33 | Makes the water in Larapool's old well ripple: its upper half moves right and its lower half left |
| 23:432c | `DrawWindmillBlock` | code, 20 | Copies a block of tiles onto the tile map; only the windmill uses it |

## Bank 24

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 24:6c20 | `UpdateGiantBoss` | code, 1223 | Moves the dragon's five body parts in both dragon battles, and plays Mammon's death |
| 24:6c2e | `UpdateGiantBossBrianDown` | code, 1233 | (likely) The same as 24:6c20 for the moment Brian is defeated; on a grey Game Boy it waits for the screen effect to finish |
| 24:6cc2 | `MoveMammonPartsInSquare` | code, 84 | Moves Mammon's three parts round a 2-pixel square, one side per frame, so that the body trembles |
| 24:71f5 | `HideObjectSprites` | code, 17 | (likely) Clears the sprites of one body part before it is replaced by a splash |

## Bank 7f

| Address | Name | Kind, bytes | What it does |
|---|---|---|---|
| 7f:4000 | `PrepareFinDots` | code, 966 | Picks which dot of each of 24 tiles appears next in the word 'fin' at the end of the credits |
| 7f:43c6 | `DrawFinDots` | code, 597 | Adds those 24 dots to the picture and stops after the 64th round, when the word 'fin' is complete |
| 7f:47c3 | `PrepareDissolve` | code, 175 | Works out which dots a vanishing character loses next, starting at its top left corner |
| 7f:4872 | `DrawDissolve` | code, 427 | Erases those dots from the character's two pictures, and stops when nothing is left |
| 7f:4a1d | `PrepareDissolveReversed` | code, 193 | The same as 7f:47c3, but starting at the bottom right corner |
| 7f:4ade | `DrawDissolveReversed` | code, 409 | The same as 7f:4872 for the dissolve that starts at the bottom right corner |
