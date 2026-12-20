# What players say, checked against the game

[Documentation](../README.md) · Verification

Guides and reviews make claims about how the game works. This page compares them with the program: where players were
right, what they left open, and where a source is wrong.

**Where to find the rest.** [STRATEGY.md](STRATEGY.md) has the tactics from the same sources, [BATTLE.md](../BATTLE.md)
the rules in full, and [CREDITS.md](../../CREDITS.md#players) the sources.

**How it is known.** *Tested*: seen in an emulator. *Code*: read from the program.

**On this page:** [Players were right](#players-were-right) · [Questions the code answers](#questions-the-code-answers)
· [Where a source is wrong](#where-a-source-is-wrong)

## Players were right

| Claim | Who | What the game does |
|---|---|---|
| There is a spirit in the hut beside the monastery | Jedi276, speedrun guide | **The notes had missed it.** Tested. The game has no entry for it and it only works by luck |
| Max HP grows when you land *or take* a physical hit, not from magic | Speedrun guide, leveling guide | **The notes only had the first half.** Tested: the same +10% of a point each way, nothing for spells |
| Defence grows with the damage you take, not the number of hits | Speedrun guide | Tested |
| Agility grows with the distance you move in battle | Speedrun guide | Tested |
| A turn in battle gives agility 4% for each square moved, and each 4 damage gives defence 3% | Leveling guide | True where it was measured. Agility: 2% for each 8 pixels, so 4% for each width of Brian, but five times as much below 25. Defence: 3% for each 1/16 of max HP, which is 4 damage with 64 to 79 max HP |
| Agility may decide who acts first | Leveling guide | Code: Brian goes first, unless the fastest monster has more agility |
| Standing beside an enemy and pressing A fills the MP again | Combat Crustacean | Tested: 1 MP each time |
| Attacks cannot simply miss | Speedrun guide | Code: there is no dice roll for damage. Standing in the right place is how you avoid them |
| You can always run away on your first turn | Speedrun guide, blog | Tested in random battles: go to the edge of the screen and press A. Not in story battles |
| At most one element level per battle | Speedrun guide | Tested |
| Wind Bomb can hit twice as often from the right spot | Speedrun guide | Tested: 4 hits close beside or below a large enemy, 2 further below, 1 from above |
| The lottery is decided when the pigeon arrives | Speedrun guide | Tested, 600 draws. This is why saving just before it lands works |
| Visiting Clay with the scale is the point of no return | Speedrun guide | The map connections lead to the same conclusion |
| You cannot sleep in Normoon at first | Speedrun guide | Code: the inn opens when the wind returns |
| No enemies on the lake floor, but some in Mammon's room | Speedrun guide | Matches the map data |
| You go round the back to enter Brannoch Castle | Both guides | Matches the map. The notes had called it the front door |

## Questions the code answers

**"The EXP system is not fully understood."** The speedrun guide noticed that three enemies together give far more than
three single fights. The reason is that every kill pays the experience of the *whole group*. Three enemies worth 10 each
give 30 per kill, so 90 in total, instead of 30.

**"There is no way of knowing when Spirit Armor has worn off."** True, the game never shows it. It lasts 4 to 11 turns,
chosen at random.

**Why speedrunners only trust Spirit Armor Lv2.** They choose it for the bigger bonus, but there is a second reason: Lv1
has a bug. When it wears off, your defence ends up *lower* than before, until the battle ends. Lv2 does not have this
problem.

**What happens after the cannon scene.** Jedi276's guide leaves open how Brian got out of Brannoch Castle. The story
does it for you: Bart dies, Epona rescues Brian, and he wakes in Melrode. [The journey](../JOURNEY.md) has the full
scene.

**Mammon's HP.** Jedi276 wrote "about 200". It is 2,500, as the speedrun guide says.

**What the lottery's last prizes do.** Jedi276 left them blank. The cape gives 1.5 x defence, the staff 1.5 x attack,
and the badge halves random battles. The Secret Potion restores all HP and MP, and the Orchestra lets you play any song.

**Gemstones or a Dew Drop in Connor Forest?** The speedrun guide says the map on GameFAQs is wrong, because the chest
holds a Dew Drop. Both can be right: it holds spirit gemstones until you beat Solvaring, and a Dew Drop afterwards.
Counting every chest, nine sets can be found before Limelin. The speedrun collects seven.

**Does the North American version have traces of a Super Game Boy border?** The Cutting Room Floor asks this. It does:
the code, its commands and a whole border are there, and nothing uses them ([Unused
content](../LEFTOVERS.md#super-game-boy-support)).

**Why Escape or Ice Knife sometimes refuses to cast.** Jedi276 lists Escape as water, wind, earth. At low levels the
game refuses the second press, because water + wind is already the Exit spell, which needs more. Water, earth, wind
works earlier. For Ice Knife, use water, water, wind.

## Where a source is wrong

| Claim | What the game does |
|---|---|
| Jedi276: 72 spirits listed | There are 80. Missing: 3 in Blue Cave, and 1 each in Cull Hazard, Windward Forest, the first cave of Baragoon Tunnel, Baragoon Moor and Shamwood |
| Jedi276: no entry for the Treant | It lives in Windward Forest, with 390 HP |
| Jedi276: Parassault 16 HP, Hot Lips 156 HP, Big Mouth attack 2 and defence 3 | 13 HP, 180 HP, and attack 3 and defence 2. The guide's other 79 enemy entries match the ROM exactly |
| Jedi276: Spirit Armor and the amulets give 1.5 x and 2 x defence | 1.25 x and 1.5 x |
| Jedi276: Evade gives 2 x and 4 x agility | 1.25 x and 1.5 x |
| Jedi276: Power Staff Lv2 lasts the whole battle | It lasts 4 to 11 turns, like level 1 |
| Jedi276: dodge hits to raise agility | Only the distance you move counts, whether or not you dodge anything |
| Leveling guide: max HP decides the damage of the staff | It is the sum of the four element levels |
| Leveling guide: the level of a spell does not matter for max MP, so Lv1 spells train it best | Every hit that does damage counts, so a spell with many hits trains it faster. Wind Cutter Lv3 can hit 8 times for 3 MP |
| Combat Crustacean: Healing Lv1 needs 4 earth | 4 water and 3 earth |
| r/Gameboy, TV Tropes: hitting with the staff raises attack | It raises max HP. Attack only grows with the elements |
| TV Tropes: casting spells of an element raises that element | Only a level gained or a field spirit does |
| TV Tropes: there is a defence against magic, which magic raises | There is one defence, and all damage raises it |
| TV Tropes: a Super Game Boy shows a border | Not with the North American version. The Japanese one has a border, according to The Cutting Room Floor |
| Speedrun guide: the last Lavaar has 1,400 HP | 1,500 |
| Speedrun guide: Wind Bomb needs 13 wind and 13 water, Magnet Rock 12 earth and 12 water | 10 and 10, and 10 earth and 9 water. The levels in [Spells](../SPELLS.md) are the exact minimum. Tested |
| Speedrun guide: Healing Lv1 needs 4 of each, Healing Lv2 13 of each | Nearly: 4 water and 3 earth, then 13 water and 12 earth |
