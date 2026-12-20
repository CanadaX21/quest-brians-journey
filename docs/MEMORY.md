# Memory: what is in RAM, and where

[Documentation](README.md) · Storage and memory

The game works in 8 KB of RAM, c000 to dfff. It never switches to the other banks that a Game Boy Color has. This page
gives the regions, then every variable with a name.

**Where to find the rest.** The layout of a fighter is in [BATTLE.md](BATTLE.md#a-fighter-in-memory), of a map character
in [CHARACTERS.md](CHARACTERS.md#characters-on-a-map), of a spell in flight in [SPELLS.md](SPELLS.md#the-record), and of
a save in [SAVE.md](SAVE.md).

**How it is known.** Read from the code that uses each address.

## Regions

| Address | What it holds |
|---|---|
| c000-c09f | Sprite list, copied to the screen hardware every frame |
| c100-c455 | Everything that is saved ([SAVE.md](SAVE.md)) |
| c45c, c45d | Brian's position on screen |
| c568 | The monster whose turn it is |
| c588, c589, c58a | Number of monsters in memory and in the group, then the monsters sorted by agility |
| c5ab | 2 in a battle you cannot run from, otherwise 1 while Brian is at the edge of the screen |
| c5d7-c70c | Battle data |
| cb02-cb1a | The spell being cast, copied from its record |
| cb32-cc21 | Projectiles |
| cc61-cda4 | Characters on the map |
| cda5-ce24 | Colours being shown. The map's own are kept at ce25-cea4 |
| cf36 | List of sprite objects |
| d138-d1a7 | Text: bank, position and the letters on screen |
| d1ec-d24b, d24c-d2ab | Sound effect channels, music channels |
| d2c3, d2c5 | Story event number and position in its script |
| d522 | Counts passes of the main loop |
| d57e, d57f | Buttons held, buttons just pressed |
| d586, d58b | Game state and step |
| d590-d5b3 | Header of the current map, bytes 1-36. Byte 0, the music, goes to d1e9 |
| d82c | Random number |

## Named variables

From `labels/names.sym`, written by `tools/make_indexes.py`.

<!-- generated:ram -->

| Address | Name | Note |
|---|---|---|
| c100 | `wMaxMP` | Maximum MP |
| c102 | `wMP` | MP |
| c104 | `wMaxHP` | Maximum HP |
| c106 | `wHP` | HP |
| c108 | `wAgility` | Agility |
| c10a | `wDefense` | Defence |
| c10c | `wAttack` | Attack: the sum of the four element levels |
| c10e | `wSpiritLevels` | Four levels: fire, wind, water, earth. Their sum is the attack stat |
| c112 | `wItemCount` | Number of items, up to 20 |
| c113 | `wItemList` | The 20 items |
| c127 | `wKeyItems` | 16 key items, 1 for each you have |
| c134 | `wHasWarriorStaff` | 1 when Brian owns the Warrior's Staff, which raises his attack in battle by half |
| c135 | `wHasWarriorCape` | 1 when Brian owns the Warrior's Cape, which raises his defence in battle by half |
| c137 | `wLotteryState` | 0 no entry, 1 waiting for the pigeon, 3 a prize waits in the mailbox (saved) |
| c138 | `wGemstones` | Spirit gemstones |
| c139 | `wLotterySteps` | Steps left until the pigeon comes, 255 after you enter (saved) |
| c13a | `wMaxHPCounter` | Growth of max HP in percent |
| c13b | `wMaxMPCounter` | Growth of max MP in percent |
| c13c | `wAgilityCounter` | Growth of agility in percent |
| c13d | `wDefenseCounter` | Growth of defence in percent |
| c13e | `wNextLevelPercent` | Progress to the next level in percent, worked out from the experience (0f:56c2); shown next to ELEMENT on the main menu page |
| c13f | `wExperience` | Experience since the last level |
| c141 | `wLevel` | Level: how many levels were gained |
| c142 | `wMapNumber` | Number of the map |
| c144 | `wPlayerX` | Brian's position on the map in pixels, across |
| c146 | `wPlayerY` | Brian's position on the map in pixels, down |
| c148 | `wPlayerDirection` | Which way Brian faces when a map is loaded: 1 right, 2 left, 3 up, 4 down |
| c149 | `wReturnPlace` | Map and position (6 bytes) where the Return spell takes Brian; set when he leaves a town |
| c14f | `wExitPlace` | Map and position (6 bytes) where the Exit spell takes Brian; set when he leaves a town or a field |
| c155 | `wEventFlags` | Story flags 00-1e |
| c255 | `wChestFlags` | One byte per chest: bit 0 opened, bit 1 its object exists right now, the rest is the item in it |
| c355 | `wSpiritFlags` | One byte per field spirit: bit 0 taken, bit 1 its object exists right now |
| c455 | `wLotteryPrize` | Number of the prize you chose, 0-9 (saved) |
| c456 | `wSaveSlotValid` | Three bytes, one per save slot, 1 when the slot's sum is right |
| c459 | `wClearOfCharacters` | 0 while Brian still overlaps a character since the map was loaded, so that he can walk off it; 1 once he is clear and characters block him |
| c45a | `wBrianHeld` | Not 0: Brian cannot act in battle, for example during Nepty's flood |
| c45b | `wStepsLeftInMove` | Frames left in the step Brian is making; buttons are only read when it is 0 |
| c45c | `wBrianScreenY` | Brian's position on the screen, down |
| c45d | `wBrianScreenX` | Brian's position on the screen, across |
| c460 | `wBrianAnimation` | Number of Brian's current animation; 0 means standing still |
| c461 | `wBrianFacing` | Which way Brian faces: 0 right, 1 left, 2 up, 3 down |
| c462 | `wBrianAnimationOffset` | Position in Brian's current animation |
| c463 | `wBrianAnimationTimer` | Frames until Brian's next animation step |
| c464 | `wBrianSpriteCount` | Number of sprites in Brian's current frame |
| c465 | `wBrianFrame` | Address of Brian's current animation frame, two bytes |
| c469 | `wBrianSprites` | Address of Brian's sprites in the sprite list, two bytes: c090 on maps, c034 in battle |
| c46b | `wWalkThroughWalls` | Not 0 while a story script lets Brian walk through walls |
| c46c | `wHideBrian` | Not 0 while Brian is hidden, used by story events |
| c46d | `wBrianAnimationTable` | Address of Brian's animation table, two bytes |
| c46f | `wBrianTurnPhase` | Drawing phase of Brian's walk area: 0 none, 1 and 2 being drawn, 0a shown, 3 to be removed at the end of his turn |
| c470 | `wTouchedTarget` | 0 when Brian touches no enemy, 1 and up while the enemy he bumped into blinks, 20 hex once he hits it |
| c471 | `wBrianWalkLimits` | How far Brian can walk this turn: top, left at c472, bottom at c475, right at c476 |
| c477 | `wWalkFrameAddresses` | Screen map addresses of the walking frame's top, bottom, left and right side, two bytes each |
| c47f | `wWalkFrameHeight` | Number of rows between the top and the bottom of the walking frame |
| c480 | `wWalkFrameWidth` | Width of the walking frame in tiles |
| c481 | `wTilesUnderFrame` | Tiles under the walking frame: top at c481, bottom at c4a9, left at c4d1, right at c4ef |
| c50d | `wHPDigits` | Brian's HP as five digit tiles |
| c512 | `wMPDigits` | Brian's MP as five digit tiles |
| c517 | `wBattleWalkSpeed` | Pixels Brian moves per frame in battle: normally 1, changed by Wind Walk |
| c518 | `wWalkSpeed` | Pixels Brian moves per frame on a map, two bytes; normally 1, changed by story events |
| c51a | `wAuraStep` | Counts 1-4 while the mark beside Brian blinks left and right; 0 when there is none |
| c51b | `wVampireAura` | 1 while Vampire's Touch should show its mark |
| c51c | `wBarrierAura` | 1 while Magic Barrier should show its mark |
| c51d | `wConfusionAura` | 1 while Confusion should show its mark |
| c51e | `wAuraPalette` | Palette of the mark beside Brian: 1 Vampire's Touch, 2 Magic Barrier, 0 Confusion |
| c51f | `wDefeatTimer` | Frame counter of the scene after Brian's defeat, two bytes |
| c521 | `wTurnStartY` | Brian's vertical position at the start of his turn, used to measure how far he walked |
| c522 | `wTurnStartX` | Brian's horizontal position at the start of his turn |
| c523 | `wRasterOn` | Not 0 while a screen-line effect runs; buttons and most of the game wait for it |
| c524 | `wRasterType` | Number of the screen-line effect, or ff when the title or GAME OVER screen uses its own routine |
| c525 | `wRasterPhase` | Place in the wave table, which moves on by one each frame and goes back to 0 after 143 |
| c526 | `wRasterBaseX` | Horizontal scroll without the wave |
| c527 | `wRasterBaseY` | Vertical scroll without the wave |
| c528 | `wRasterTimer` | Frames left of the screen-line effect |
| c529 | `wRasterTable` | Address of the wave table, two bytes |
| c52b | `wRasterRoutine` | Address of the routine that LCDHandler jumps to, two bytes |
| c532 | `wGraphicsTileCount` | Number of tiles of the graphics being loaded |
| c534 | `wGraphicsBank` | Bank of the tiles being loaded |
| c535 | `wGraphicsAddress` | Address of the tiles being loaded, two bytes |
| c538 | `wGraphicsPaletteBank` | Bank of the palette being loaded |
| c539 | `wGraphicsPaletteAddress` | Address of the palette being loaded, two bytes |
| c53b | `wNextSpritePalette` | Next free sprite palette; starts at 2 on maps and 5 in battle and stays at 7 |
| c53c | `wNextSpriteTile` | Next free sprite tile; starts at 10 hex on maps and 64 hex in battle |
| c53d | `wFoundPalette` | Palette of the graphics that were just looked up |
| c53e | `wFoundTile` | First tile of the graphics that were just looked up |
| c53f | `wLoadedGraphics` | Numbers of the up to eight looks or monsters whose graphics are in video memory, ff when free |
| c547 | `wLoadedGraphicsPlaces` | First tile and palette of each of those eight, two bytes each |
| c557 | `wLoadGraphicsInVBlank` | 1 while a story event's new graphics are copied four tiles per frame during VBlank |
| c558 | `wGraphicsTarget` | Where in video memory those tiles go, two bytes |
| c55a | `wGraphicsPaletteNumber` | Sprite palette that the graphics being loaded will use |
| c55f | `wNewCharacterLook` | Look of the character being created, or ff to read the whole entry from the map's list (c55f-c565) |
| c566 | `wWhoseTurn` | 0 Brian, 1 a monster, 2 the battle is over |
| c567 | `wNextMonster` | Place in the turn order of the monster that acts next |
| c568 | `wActingMonster` | Address of the battle record of the monster whose turn it is, two bytes |
| c56a | `wMonstersBeaten` | Number of monsters defeated in this battle |
| c56b | `wVictoryTimer` | Frames left in the scene after a won battle |
| c56c | `wTurnPause` | Frames to wait before the next monster acts |
| c56d | `wFacingAfterBattle` | Which way Brian will face on the map after the battle |
| c573 | `wNoReward` | 1 after the story fights that give no victory pose, experience or item |
| c574 | `wDamageNumberTimer` | Passes left during which damage numbers are shown; Brian cannot act until it is 0 |
| c575 | `wNumberPalette` | Palette of the number being drawn: 2 for damage, 0 for healing |
| c576 | `wNumberSprites` | Where in the sprite list the next damage number goes, two bytes |
| c578 | `wNumberFighterWidth` | Width of the fighter whose number is being drawn, to centre it |
| c581 | `wInfoWindowMove` | What the window with the monster's name does: 0 nothing, 1 slides up, 2 slides down |
| c582 | `wUnusedC582` | Set to 0 in two places and never read |
| c583 | `wInfoWindowTimer` | Frames until the window with the monster's name closes by itself |
| c585 | `wBattleReward` | What Brian gets after the battle: 0 nothing, 1 an item, 2 a level |
| c586 | `wBattleRewardMessage` | Number of the message about the item won |
| c587 | `wSilencedTimer` | Passes a silenced monster waits before its turn ends without an attack |
| c588 | `wMonsterCount` | Number of monsters that count in the battle |
| c589 | `wMonstersInGroup` | Number of monsters in the group at the start of the battle |
| c58a | `wMonstersByAgility` | The monsters in the order in which they act |
| c59a | `wWalkerBox` | The walking fighter's vertical and horizontal position, width and height, for the collision check |
| c59e | `wWalkerNumber` | Number of the walking fighter, which the collision check leaves out: 0 is Brian |
| c5a3 | `wHiddenBodySize` | How many bytes of the sprite list are cleared to hide a body: the monster that Brian touches, or a boss while it draws its own attack |
| c5a4 | `wHiddenBodySprites` | Address of those sprites, high byte first |
| c5a6 | `wWalkFrameTiles` | Top, left, bottom and right of the walking frame in tiles, four bytes |
| c5aa | `wBattleMusic` | Song of the current battle |
| c5ab | `wRunFromBattle` | 1 at the edge of the screen: A runs away. 2 when running is not possible |
| c5ac | `wBattleBackground` | Number of the battle background |
| c5ad | `wEscapeSignBlink` | Counter that makes the ESC sign blink |
| c5ae | `wBattleBackgroundTiles` | Address of the battle background's tiles, two bytes; its layout, colour layout and palette addresses follow at c5b0, c5b2 and c5b4 |
| c5b6 | `wBattlefieldLeft` | Smallest horizontal position a fighter can reach on this battle background |
| c5b7 | `wBattlefieldTop` | Smallest vertical position a fighter can reach on this battle background |
| c5ba | `wMonsterWalkAreaPhase` | Drawing phase of a monster's walk area: 0 none, 1 to 4 being drawn, 0a shown, 5 to be removed; Brian cannot act until it is 0 |
| c5bb | `wMonsterTurnPhase` | What the monster is doing: 1 ready, 2 first attack, 3 second attack, 4 hitting |
| c5bc | `wMonsterWalkLimits` | How far the acting monster can walk, in the same six-byte form as Brian's at c471 |
| c5c2 | `wShownHP` | The acting monster's HP as five digit tiles, for the Soul Searcher |
| c5c7 | `wShownAgility` | The acting monster's agility as five digit tiles |
| c5cc | `wShownDefense` | The acting monster's defence as five digit tiles |
| c5d1 | `wShownAttack` | The acting monster's attack as five digit tiles |
| c5d6 | `wShownElement` | The acting monster's element, for the Soul Searcher |
| c5d7 | `wBrianBattle` | Brian's battle data, 62 bytes |
| c602 | `wBrianHitTimer` | Passes left of Brian's flashing after a hit; touching spells cannot hit him again until it is 0 |
| c615 | `wMonsters` | Four monsters of 62 bytes |
| c74b | `wBattleLayoutCopy` | Copy of the battle background's 360 tile numbers |
| c8b3 | `wBattleColoursCopy` | Copy of the battle background's 360 tile attributes |
| ca1b | `wBattleItemStep` | Step of the item window in battle: 0 load symbols, 1 prepare, 2 slide up, 3 write the text, 4 open, 5 slide down |
| ca1c | `wBattleItemChosen` | Place of the chosen item in the list |
| ca1d | `wBattleItemTop` | Place of the item on the upper line |
| ca1e | `wBattleItemArrowUp` | Symbol for the upper scroll arrow, 0 for none |
| ca1f | `wBattleItemArrowDown` | Symbol for the lower scroll arrow, 0 for none |
| ca20 | `wBattleItemLine` | Which of the two lines the cursor is on |
| ca21 | `wBattleItemAmount` | Two bytes: how much the chosen item restores |
| ca23 | `wBattleItemNewText` | 1 when the two item names have to be written again |
| ca24 | `wBattleItemDelay` | Frames to wait before the cursor can move again |
| ca25 | `wBattleItemText` | The two item names, put together for the text engine |
| ca4d | `wSpellWindowStep` | 0-3 loading, 4 drawing, 5 opening, 6 closing, 7 open, 8-10 one to three elements pressed |
| ca51 | `wSpellWindowFirstTile` | Number of the window's first tile |
| ca52 | `wSpellWindowTileTarget` | Where in video memory the window's next tiles go (2 bytes) |
| ca54 | `wSpellWindowClosedY` | Vertical position of the window when it is closed |
| ca55 | `wSpellWindowTileSource` | Where the window's next tiles come from (2 bytes) |
| ca57 | `wSpellPresses` | The elements pressed, 3 bytes |
| ca5a | `wSpellPressTiles` | Tiles that show the three presses |
| ca5d | `wSpellPressColours` | Colours of those three tiles |
| ca62 | `wWindowTiles` | Tile map of the spell window, copied to the screen's window area |
| cb02 | `wSpellElement` | The spell being cast: bytes 6-30 of its record, cb02-cb1a. Element: 0 fire, 1 wind, 2 water, 3 earth |
| cb03 | `wSpellUse` | 0 battle, 1 map, 2 both |
| cb04 | `wSpellCount` | Number of projectiles; ff means one for each monster |
| cb05 | `wSpellLife` | How many frames a projectile lives |
| cb06 | `wSpellWait` | Start of a waiting counter: frames until it aims again or jumps |
| cb07 | `wSpellSpeed` | Pixels per frame on each axis |
| cb08 | `wSpellInterval` | Frames between one projectile and the next; the rocks use it as their size |
| cb09 | `wSpellOddsMask` | Random mask of the status spells |
| cb0a | `wSpellPower` | Power, or the strength of a status spell |
| cb0b | `wSpellRoutine` | Address of its routine, high byte first |
| cb0d | `wSpellTileCount` | Number of tiles of its picture |
| cb0e | `wSpellTiles` | Address of these tiles in bank 13 |
| cb10 | `wSpellSprites` | Sprites for each projectile |
| cb11 | `wSpellAnimation` | Address of its animation table in bank 13 |
| cb13 | `wSpellPalette` | Palette number |
| cb14 | `wSpellWidth` | Width of the box that hits |
| cb15 | `wSpellHeight` | Height of the box that hits |
| cb16 | `wSpellSound` | Sound when a projectile starts |
| cb17 | `wSpellColours` | Address of its four colours in bank 13 |
| cb19 | `wSpellUsesSpritePalette` | 1 sprite palettes, 0 background palettes |
| cb1a | `wSpellBank` | Bank of the routine |
| cb1b | `wSpellTop` | Top edge of the spell's hit box |
| cb1c | `wSpellLeft` | Left edge of the spell's hit box |
| cb1d | `wSpellTilesLeft` | Tiles of the spell still to be loaded |
| cb1e | `wSpellTileSource` | Address of the spell tiles to load next, two bytes |
| cb20 | `wSpellTileTarget` | Where in video memory they go, two bytes |
| cb22 | `wSpellStopsAtFirst` | Not 0 when a spell stops at the first target it touches |
| cb23 | `wAttacker` | Address of the battle data of whoever attacks, two bytes |
| cb25 | `wTarget` | Address of the battle data of the target, two bytes |
| cb27 | `wSpellCaster` | Whose spell or item effect is running: 0 Brian, 1 a monster, 2 nobody |
| cb28 | `wObjectsUsedInBattle` | Number of sprite objects used by monsters and projectiles |
| cb29 | `wProjectileSprites` | Number of hardware sprites used by the running spell; the spell ends when it is back to 0 |
| cb2a | `wProjectileNumber` | Number of the projectile being handled |
| cb2b | `wStatusSignPosition` | Position of the status sign over a fighter |
| cb2d | `wStatusSignTile` | First tile of that sign |
| cb2e | `wTargetBox` | Edges of the fighter's hit box inside its picture: 2 pixels from the left, width - 2, 2 from the top, height - 2 |
| cc22 | `wQueuedDrawing` | Not 0: the next screen refresh calls the routine at cc24-cc25 in bank cc2f |
| cc23 | `wSpellDrawCounter` | Steps left for the routine at cc24 |
| cc24 | `wSpellDrawRoutine` | Address of the VBlank routine of a spell effect, two bytes |
| cc26 | `wEffectPointers` | Places in the tile map and tile sources it works on |
| cc2f | `wSpellDrawBank` | Bank of the routine at cc24 |
| cc30 | `wEffectRowsLeft` | Rows, columns or phases left |
| cc32 | `wEffectRestorePointers` | Where the original background (tiles, colours) is read when it is put back |
| cc36 | `wLightColumnEdges` | Left, right and bottom edge of the light column; sprites inside are hidden (10:45b0) |
| cc39 | `wLightColumnRows` | Rows put back per frame; on the field 1 for exit and 0 for return |
| cc3a | `wLightColumnPlace` | Tile row and column where the light column starts |
| cc43 | `wEffectTime` | Frames a big background attack stays on the screen |
| cc52 | `wElementMenuStep` | Step of the element menu: 0 load, 1 draw, 2 slide up, 3 choose, 4 move the spirit, 5 show the result, 6 slide down |
| cc53 | `wElementCursorX` | Column of the cursor in the element menu: 0 left, 1 right |
| cc54 | `wElementCursorY` | Row of the cursor in the element menu: 0 fire and water, 1 wind and earth |
| cc55 | `wElementTileSource` | Address of the next element menu tiles to copy, two bytes |
| cc57 | `wElementTileTarget` | Where in video memory they go, two bytes |
| cc59 | `wElementTilesLeft` | Element menu tiles still to be copied |
| cc5a | `wElementCursorBlink` | Counter that makes the cursor in the element menu blink |
| cc5b | `wSpiritFalling` | 0 while the field spirit rises, 1 while it comes down on the chosen element |
| cc5c | `wSpiritTargetY` | Vertical position of the chosen element in the menu |
| cc5d | `wSpiritTargetX` | Horizontal position of the chosen element in the menu |
| cc5e | `wElementMenuTimer` | Frames for which the raised element stays on screen |
| cc5f | `wStepAfterElementMenu` | Game step to go back to: 1 on a map, 4 after a battle |
| cc60 | `wElementSoundDue` | 1 when the main loop should play the sound of the next step of the element menu |
| cc61 | `wCharacters` | 12 characters of 27 bytes |
| cda5 | `wShownBackgroundPalettes` | The eight background palettes being shown, 64 bytes |
| cde5 | `wShownSpritePalettes` | The eight sprite palettes being shown, 64 bytes |
| ce25 | `wBackgroundPalettes` | The map's or battle's own background palettes, the goal of a fade in |
| ce65 | `wSpritePalettes` | The map's or battle's own sprite palettes, the goal of a fade in |
| cea5 | `wColourParts` | Red, green and blue of the colour being faded, three bytes; green is kept times 8, blue times 4 |
| ceb0 | `wColumnReady` | 1 when a new column of map tiles waits to be drawn |
| ceb1 | `wRowReady` | 1 when a new row of map tiles waits to be drawn |
| ceb2 | `wCameraX` | Horizontal position of the camera on the map in pixels, two bytes |
| ceb4 | `wCameraY` | Vertical position of the camera on the map in pixels, two bytes |
| ceb6 | `wColumnSide` | Which edge gets the new column: -1 for the left, 20 for the right, two bytes |
| ceb8 | `wRowSide` | Which edge gets the new row: -1 for the top, 18 for the bottom, two bytes |
| cec6 | `wSquareX` | Column of the map square being looked at, two bytes |
| cec8 | `wSquareY` | Row of the map square being looked at, two bytes |
| cedb | `wColumnTiles` | The 20 tile numbers of the new column |
| ceef | `wRowTiles` | The 22 tile numbers of the new row |
| cf05 | `wColumnColours` | The 20 attributes of the new column |
| cf19 | `wRowColours` | The 22 attributes of the new row |
| cf31 | `wDrawY` | Vertical position of the object whose sprites are being written; cf32 is the horizontal one |
| cf33 | `wDrawAttributes` | Attributes added to every sprite of that object |
| cf34 | `wDrawFirstTile` | First tile of that object |
| cf36 | `wObjectTable` | Addresses of up to 16 sprite objects |
| d126 | `wTextPosition` | Place of the next letter on the page, 0 to 53 |
| d127 | `wTextLetterCount` | Number of letter pictures used on this page |
| d128 | `wTextLineLength` | Letters per line: 18 |
| d129 | `wTextPageLength` | Letters per page: 54 |
| d12a | `wTextMaxLetters` | Most letter pictures per page: 54 |
| d12b | `wTextWaitTimer` | Ticks left to wait in a message |
| d12d | `wTextArrowBlink` | Counter that makes the arrow at the end of a page blink |
| d12e | `wTextChoice` | Answer that the cursor is on |
| d136 | `wTextBoxDrawn` | 1 once the frame of the text box is drawn |
| d139 | `wTextBank` | Bank of the message |
| d13a | `wTextPointerHigh` | Address of the next letter, high byte |
| d13b | `wTextPointerLow` | Address of the next letter, low byte |
| d13c | `wTextBuffer` | Letters on screen |
| d1ab | `wLetterPicture` | The 16 bytes of the newest letter's picture |
| d1bb | `wLetterTarget` | Where in video memory that letter goes, two bytes |
| d1bd | `wTalkingTo` | Address of the object Brian talks to, two bytes |
| d1c5 | `wStepAfterText` | Game step to go back to when the text ends |
| d1c6 | `wTextState` | What the text waits for: 0 nothing, 1 a button, 2 a choice, 3 it has ended |
| d1c9 | `wGiantBoss` | 1 in the two dragon battles, 2 in the battle with Mammon, otherwise 0 |
| d1ca | `wDragonStep` | 0 swaying, 1 lunging to attack, 2 drawing back, 3 waiting to attack, 4 resting, 5 diving, 6 coming back up, 7 sinking after defeat |
| d1cb | `wDragonPartTimers` | One byte for each of the dragon's five parts: its place in the sway, or how long it waits |
| d1d0 | `wDragonHomeX` | Where its first four parts belong, horizontally |
| d1d4 | `wDragonHome` | Vertical and horizontal place of its five parts before a dive, 2 bytes each |
| d1de | `wDragonHomeSaved` | Not 0: the places at d1d0 have been noted |
| d1df | `wDragonTimer` | Passes until the next step of the dragon's animation |
| d1e0 | `wDragonWaterline` | Height at which its parts disappear under water |
| d1e1 | `wDragonPartsDone` | How many of the five parts have gone under or come back up |
| d1e2 | `wBossAim` | Place that Shilf's shards and Mammon's darts aim at |
| d1e4 | `wShardDelay` | Frames Shilf's first shard waits |
| d1e5 | `wMammonDying` | Not 0: Mammon's death is playing |
| d1e6 | `wMammonDeathTimer` | Frames left of Mammon's death, from 240 |
| d1e8 | `wLastSound` | The last number given to PlaySound |
| d1e9 | `wMapMusic` | Song of the map |
| d1eb | `wMusicPaused` | Not 0 while the music may not be updated |
| d2ac | `wEffectMasterSettings` | Four bytes: flags and the three shared sound settings while a sound effect plays |
| d2b0 | `wMusicMasterSettings` | Four bytes: flags and the three shared sound settings for the music; the second is the volume that a fade turns down |
| d2b8 | `wCurrentEffect` | Sound effect being played, 0 for none |
| d2b9 | `wCurrentSong` | Song being played, 0 for none |
| d2ba | `wSoundChannelsLeft` | Counts down the eight channels during a sound update (5 and 1 are the drum channels, 6 and 2 the wave channels) |
| d2bb | `wVibratoLength` | How many ticks each swing of the vibrato lasts, always 4 |
| d2bc | `wVibratoDepth` | How far the vibrato moves the pitch in each tick, always 1 |
| d2bd | `wMusicFading` | 1 while the music fades out |
| d2be | `wMusicFadeDelay` | Ticks between two steps of a music fade, always 6 |
| d2bf | `wMusicFadeTimer` | Ticks left until the next step of a music fade |
| d2c3 | `wEventNumber` | Number of the story event |
| d2c5 | `wEventPointer` | Address of the next command of the story script |
| d2c7 | `wEventBrianWalking` | 1 while an event makes Brian walk |
| d2c8 | `wEventCharactersWalking` | 1 while an event makes characters walk |
| d2c9 | `wEventWalkers` | Slots of the characters that are walking |
| d2d2 | `wEventWalkerCount` | How many characters are still walking |
| d2d3 | `wEventShaking` | 1 while an event shakes the screen |
| d2d4 | `wEventShakeTimer` | Frames left to shake the screen |
| d2d5 | `wEventWaitTimer` | Frames left in a wait command |
| d2d8 | `wEventCameraMoving` | 1 while an event moves the camera |
| d2d9 | `wEventCameraStepsX` | Horizontal camera steps left |
| d2da | `wEventCameraStepsY` | Vertical camera steps left |
| d2db | `wEventCameraLeft` | 1 if the camera moves left |
| d2dc | `wEventCameraUp` | 1 if the camera moves up |
| d2dd | `wEventCameraSpeed` | Pixels the camera moves per frame |
| d2df | `wEventGliders` | Slots of the characters that are gliding |
| d2e8 | `wEventGliderCount` | How many glide commands run together |
| d2e9 | `wEventGlideSteps` | Four bytes per glide command: left or right, distance, up or down, distance |
| d30d | `wEventColumnsLeft` | Map columns still to be painted over |
| d310 | `wEventColourEffect` | 1 flashing, 2 fading to black, 3 fading back |
| d311 | `wEventFlashesLeft` | Flashes left |
| d312 | `wEventFlashDelay` | Frames between two changes of a flash |
| d313 | `wEventFlashTimer` | Frames left until the next change of a flash |
| d314 | `wEventFlashWhite` | Says whether the next change of a flash shows white or the normal colours |
| d315 | `wEventColoursChanged` | 1 if the last fade step changed or left something to change, so the fade goes on |
| d316 | `wEventGreyTimer` | Frames until the next fade step on an original Game Boy |
| d317 | `wEventColoursBusy` | 1 until the flash or fade has finished |
| d318 | `wScriptedBattle` | Number of the story battle, 0 for a random one. Story events also use it when they change the map |
| d31a | `wPlaySavedMusic` | 1 when the next map should play the song in d31c, the one from before a story battle, instead of its own |
| d31d | `wEventBrianLeaping` | 1 while Brian leaps sideways |
| d31e | `wEventLeapLeft` | 1 if the leap goes left |
| d31f | `wEventLeapDistance` | Pixels left in the leap |
| d320 | `wEventJumpPhase` | 1 while Brian jumps up, 2 while he comes down |
| d321 | `wEventJumpHeight` | Height of the jump in pixels |
| d322 | `wEventJumpSpeed` | Pixels per frame in the jump |
| d323 | `wFinRows` | For each of the 24 tiles: the row of the dot that comes next. The dissolve uses the first three bytes |
| d33b | `wFinDots` | For each of the 24 tiles: the dot itself, 2 bytes. The dissolve keeps its masks here |
| d36b | `wFinStep` | Steps done: 64 for the word 'fin', 32 for a dissolving character |
| d36c | `wFinState` | 0 off, 1 starting or finished, 2 prepare, 3 draw. Story events wait until it is 0 |
| d36d | `wDissolveState` | 0 off, 1 starting, 2 prepare, 3 draw. Story events wait until it is 0 |
| d36e | `wDissolveHalf` | The middle of the character is drawn in two frames; not 0 for the second |
| d36f | `wDissolveReversed` | Not 0: dissolve from the bottom right corner |
| d370 | `wDissolveTiles` | Address in video memory of the character's tiles (2 bytes) |
| d372 | `wDissolveProgress` | How far the dissolve is in the first, the two middle and the last tile (3 bytes) |
| d375 | `wMenuJustOpened` | 1 when the menu has just been opened |
| d376 | `wMenuPage` | Page of the menu |
| d377 | `wMenuRedraw` | 1 when the menu page has to be drawn from scratch |
| d378 | `wMenuAction` | What the buttons ask for: 0 nothing, 1 A, 2 B, 3 right, 4 left, 5 up, 6 down, 7 Start |
| d379 | `wMenuRow` | Row of the cursor on the page (which wings, on the wings page) |
| d37a | `wMenuRepeatDelay` | Frames during which directions are ignored after a move |
| d37b | `wMenuUpRepeats` | How often Up has acted while held |
| d37c | `wMenuDownRepeats` | How often Down has acted while held |
| d37d | `wMenuFastRepeat` | 1 when the next delay is the short one of 5 frames |
| d37e | `wMenuMainChoice` | Cursor on the main page: 0 items, 1 wings, 2 save, 3 valuables. The load screen reuses it to remember whether the chosen file holds a game |
| d37f | `wMenuWindowOpen` | 1 while a question or a description is open |
| d380 | `wMenuAnswerNo` | 0 when the cursor is on yes, 1 on no |
| d384 | `wMenuValuablesScroll` | First key item shown on the valuables page |
| d386 | `wMenuDigits` | Five digits of the number being drawn |
| d38b | `wMenuDrawPosition` | Two bytes: where the next text or number goes, either on the screen or in the text area. Story events reuse it to remember where a shared scene has to return to (05:4796) |
| d38d | `wMenuWindowWidth` | Width of the framed window |
| d38e | `wMenuWindowRowsLeft` | Rows of the framed window still to be copied to the screen |
| d38f | `wMenuWindowPartsLeft` | Not 0 while a framed window is being copied to the screen |
| d392 | `wMenuLoopCount` | Counts list lines, or holds the save file number, while a page is drawn |
| d393 | `wMenuItemScroll` | First item shown on the item page |
| d394 | `wMenuTextWidth` | Width of the text area in letters |
| d395 | `wMenuTextPartsLeft` | Not 0 while prepared text is being copied to the screen |
| d396 | `wMenuTextArea` | Text prepared for the screen, up to 12 rows of 16; also holds the first 18 bytes of a save file for its summary |
| d45a | `wMenuTextTarget` | Two bytes: where on the screen the prepared text goes |
| d45c | `wMenuTextSource` | Two bytes: the next prepared text to copy. Also used for the address of the table of names |
| d45e | `wMenuWindowSource` | Two bytes: the next part of the framed window to copy |
| d462 | `wMenuTextColumns` | Columns of prepared text to copy |
| d463 | `wMenuTextRowsLeft` | Rows of prepared text still to copy |
| d464 | `wMenuNoWings` | 1 if you own no wings, so A does nothing on the wings page |
| d465 | `wMenuItemMessage` | Window on the item page: 1 question, 2 what was restored, 3 cannot be used here |
| d466 | `wMenuItemNumber` | Number of the item being used |
| d467 | `wMenuWindowTarget` | Two bytes: where on the screen the framed window goes |
| d469 | `wMenuValuableNumber` | Key item being written while the valuables list is drawn |
| d46a | `wSoundModeTune` | Tune chosen in sound mode, 0 to 22 |
| d46b | `wSoundModeOn` | 1 in sound mode |
| d46c | `wMenuWindowBuffer` | The framed window, prepared before it is copied to the screen |
| d4f6 | `wMenuBlockWidth` | Width of the block MenuCopyBlock copies |
| d4f9 | `wLoadScreenOpen` | Not 0 while state 4 shows the screen for loading a game instead of the menu |
| d4fa | `wDrawRequest` | Work for the next screen refresh on the title screen: 1 colours, 2 four picture squares, 3 a story line, 4 clear a story line, 5 colour the menu. The lottery uses it in its own way |
| d4fb | `wStoryColourBand` | Which of the bands that fade the story text at the top and bottom comes next |
| d4fc | `wBankToReturnTo` | Bank that 3cd5 switches back to after JumpToOtherBank |
| d500 | `wScreenFadeStep` | On the title screen: step of the fade to or from white, 0 to 31 |
| d501 | `wScreenWaitTimer` | On the title screen: frames left for a company logo |
| d502 | `wIntroStep` | Step of the effect before a battle: 0 make the solid tile, 1 choose a pattern, 2 cover the screen |
| d503 | `wIntroPattern` | Which of the three patterns was used last, 0-2 |
| d504 | `wIntroSquares` | Squares covered per frame: 8 |
| d505 | `wIntroStepsLeft` | Steps left of the effect before a battle |
| d506 | `wIntroPosition` | Address in the pattern's list of squares, two bytes |
| d508 | `wIntroScrollRow` | Vertical scroll of the map in tiles during the effect |
| d509 | `wIntroScrollColumn` | Horizontal scroll of the map in tiles during the effect |
| d50a | `wIntroAddresses` | Screen map addresses of the squares to cover this frame, low byte first |
| d51a | `wTitleStep` | Step of the title screen |
| d51b | `wTitleNextStep` | Title step that follows a fade |
| d51c | `wTitleOption` | 0 START, 1 LOAD |
| d51d | `wCheatEntered` | 1 once the title screen cheat has worked |
| d51e | `wLotteryMode` | 0 the counter, 1 the pigeon, 2 the mailbox |
| d51f | `wLotteryCounterStep` | Step of the conversation at the counter, 0-12 |
| d520 | `wPigeonStep` | 0 loading, 1 getting ready, 2 flying in, 3 message, 4 flying away |
| d521 | `wMailboxStep` | 0 looking inside, 1 done, 2 bag full, 3 leaving, 4 explaining the warrior's item |
| d522 | `wLoopCounter` | Counts passes of the main loop. The lottery draws with it |
| d523 | `wLastAnswer` | The last answer to a yes or no question: 0 yes, 1 no |
| d524 | `wPigeonY` | Vertical position of the pigeon. Before it comes, d524 and d525 remember Brian's last tile to count steps |
| d525 | `wPigeonX` | Horizontal position of the pigeon |
| d526 | `wGemDigits` | The three digits in the gemstone box, as tile numbers |
| d529 | `wTitlePresses` | On the title screen: the last 33 button presses on START, newest first. Step 8 uses the first eight bytes for picture squares |
| d553 | `wAttackChoice` | Attack picked for a monster with a random choice: 1 the first, 2 the second, 0 not picked yet |
| d554 | `wReachHeight` | Height of the acting monster, for the check whether Brian is in reach |
| d555 | `wReachWidth` | Width of the acting monster, for the same check |
| d556 | `wCasterFacing` | 1 the attacking boss looks right, 2 left |
| d557 | `wAttackHeight` | Height of the attack's box in pixels |
| d558 | `wAttackWidth` | Width of the attack's box in pixels |
| d559 | `wAttackY` | Vertical position of the attack |
| d55a | `wAttackX` | Horizontal position of the attack |
| d55b | `wAttackTargetY` | The point an attack flies to, vertical |
| d55c | `wAttackTargetX` | The point an attack flies to, horizontal |
| d55d | `wFlyDistance` | Vertical and horizontal distance to that point (2 bytes) |
| d55f | `wFlySpeed` | Vertical and horizontal movement per step, with its sign (2 bytes) |
| d561 | `wFlyRemainder` | Speed when 11:54f3 is called, then the part of a step left over |
| d569 | `wGameOverStep` | Step of the GAME OVER screen: 0 start, 1 tiles, 2 map, 3 wait, 4 restart, 5 fade in, 6 fade out |
| d56a | `wGameOverNextStep` | The step that follows a fade |
| d56b | `wDefenseGrowthStep` | 1/16 of Brian's maximum HP, two bytes, low byte first |
| d56d | `wDefenseGrowthDamage` | Damage taken since the last defence points, two bytes, low byte first |
| d56f | `wScreenWork` | Shared work area, used very differently by bank 11. In the opening story: 0 scrolling, 1 text finished, 2 waiting for the music to fade. In title step 5 it counts the two frames per pixel; other screens use it for other things |
| d570 | `wScreenWork_1` | Shared work area. On the title screen: 1 while the cursor slides between START and LOAD |
| d572 | `wScreenWork_3` | Shared work area. On the title screen: height of the logo letters in step 5, frames left in step 8, cursor position in step 10, text row in the story |
| d573 | `wScreenWork_4` | Shared work area. On the title screen: frames left of the cursor slide, or pixels left until the next story line |
| d574 | `wScreenWork_5` | Shared work area. On the title screen: times the blinking cursor, or the frames per pixel in the story |
| d575 | `wScreenWork_6` | Shared work area. On the title screen: frames before the START / LOAD choice accepts buttons |
| d577 | `wScreenWork_8` | Shared work area. On the title screen, two bytes: list position of the next picture squares, or screen address of the next story line |
| d579 | `wScreenWork_a` | Shared work area. On the title screen, two bytes: the next story line |
| d57e | `wButtonsHeld` | Buttons held down |
| d57f | `wButtonsPressed` | Buttons pressed since the last frame |
| d584 | `wFrameDone` | Set to 1 by VBlank after a finished frame; makes the main loop update the music |
| d586 | `wGameState` | Game state, 0-6 |
| d587 | `wScrollY` | Vertical scroll of the screen |
| d588 | `wScrollX` | Horizontal scroll of the screen |
| d589 | `wWindowY` | Vertical position of the window; 90 hex hides it |
| d58a | `wWindowX` | Horizontal position of the window |
| d58b | `wGameStep` | Step inside the game state. Bit 7: ready to draw |
| d58c | `wNextGameState` | Game state after the fade |
| d58d | `wNextGameStep` | Step after the fade |
| d58e | `wSavedStack` | Keeps the stack pointer while a routine copies data through it, two bytes |
| d590 | `wMapHeader` | Header of the map, bytes 1-36 |
| d5b3 | `wMapKind` | Last byte of the map header: 0 town, 1 field, 2 dungeon, 4 other |
| d5b5 | `wRomBankToReturnTo` | The ROM bank that routines switch back to after a short visit to another bank |
| d5b7 | `wCurrentRomBank` | Bank that is switched in now |
| d5b8 | `wBankBeforeHit` | The ROM bank that HitTarget switches back to |
| d5b9 | `wKeepMusic` | 1 while story events keep the music across map changes |
| d5ba | `wFlashback` | 1 while maps are shown in the brown flashback colours |
| d5bc | `wCheckX` | Horizontal position being tested for walls, objects or a new character, two bytes |
| d5be | `wCheckY` | Vertical position being tested, two bytes |
| d5c0 | `wNewCharacterSlot` | Slot of the character being created |
| d5c4 | `wKeepCharacters` | 1 when the map loader should put characters back where they were, as after a battle or the menu |
| d5ca | `wCharacterMoving` | Slot plus 1 of the character that moves, so that it is not tested against itself; 0 is Brian |
| d5cc | `wTileAnimationTimer` | Frames until the map's moving tiles change |
| d5cd | `wTileAnimationStep` | Current picture of the map's moving tiles |
| d5cf | `wTileAnimationRoutine` | Address in bank 23 of the routine for the map's moving tiles, two bytes |
| d5d2 | `wFade` | 8f fading out, 0f fading in, 9f fading to black |
| d5d3 | `wFadeTimer` | Frames until the next step of the fade after a defeat |
| d5d4 | `wMonoBackgroundPalette` | Background shades on an original Game Boy |
| d5d5 | `wMonoSpritePalette` | Sprite shades on an original Game Boy |
| d5d6 | `wSpritesInUse` | Number of hardware sprites taken by objects |
| d5d7 | `wObjectsInUse` | Number of sprite objects in the object list |
| d5d8 | `wCharacterCount` | Number of character slots in use on the map |
| d5db | `wBattleWalkAnimation` | Animation for walking up or down in battle, taken from the last sideways step |
| d5dc | `wUnusedD5DC` | Two bytes set to 0f when a map or battle is loaded and never read |
| d5de | `wTimerBusy` | 1 while the timer interrupt updates the music, so that it cannot start twice |
| d5df | `wStartMapMusic` | 1 when the map loader has to start the map's song |
| d5e0 | `wShaking` | Not 0 while the screen shakes |
| d5e1 | `wShakeStep` | Step of the shaking, 0 to 3 |
| d5e2 | `wDigitTile` | Tile number of the digit 0 for NumberToDigitTiles |
| d5e3 | `wTimedFighter` | Address of the fighter whose effects are being counted down, two bytes |
| d5e8 | `wExperienceNeeded` | Experience needed for the next level, two bytes |
| d5ea | `wTargetElement` | Element of the target of a physical hit, 5 for Brian |
| d5eb | `wAttackerElement` | Element of whoever makes a physical hit, 5 for Brian |
| d5ec | `wWaveTables` | Two wave tables of 288 bytes for the screen-line effects, copied from 22:79b0 at the start |
| d82c | `wRandom` | Random number |
| d82d | `wUnusedRandom` | Two bytes set at the start from the first save slot's sum; only an unused random number routine at 065a reads them |
| d82f | `wStepsToBattle` | Steps until the next random battle |
| d831 | `wFlightDistance` | Straight flight: vertical and horizontal distance |
| d833 | `wFlightStep` | Vertical and horizontal step |
| d835 | `wFlightError` | Line error |
| d836 | `wFlightStepLength` | Step length |
| d837 | `wScratch` | General scratch byte for many routines, with d838-d83b |

<!-- end -->
