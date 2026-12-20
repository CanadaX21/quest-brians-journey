"""Names for the game's 208 maps. The game has none: these are ours, the characters' or the ones players use (docs/research/BACKGROUND.md)."""
import csv

from rom import ROOT

read = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
# place, kind (t town, f field, d dangerous, m other), its maps in reading order
PLACES = [
    ('Melrode Monastery', 'm', [10, 11, 15, 12, 13, 14, 24, 25, 199, 16, 17, 18, 20, 21, 22, 23]), ('Melrode', 't', [206, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ('The road to Dondoran', 'f', [26, 27, 28]), ('Dondoran', 't', [29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]), ('Dondoran Castle', 'm', [40, 41, 43, 44, 45, 46, 47, 48, 49, 50, 51]),
    ('Connor Forest', 'd', [57, 54, 58, 55, 56, 53, 52]), ('Dondoran Flats', 'f', [59, 60, 61]), ('West Carmagh', 'f', [62, 64, 65, 66]),
    ('Larapool', 't', [90, 91, 92, 93, 94, 95, 96, 97, 100, 98]), ('Blue Cave', 'd', [180]), ('Crystal Valley', 'm', [139, 140, 141]), ('Cull Hazard', 'd', [120, 121]),
    ('Normoon', 't', [67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79]), ('Windward Forest', 'd', [80, 81, 82, 83, 89, 84, 85, 86, 87, 88]),
    ("Kiliac's ship", 'm', [132, 133]), ('Isle of Skye', 'm', [136, 137, 138, 181]), ('East Limelin', 'f', [159, 160, 161]),
    ('Limelin', 't', list(range(101, 120))), ('Limelin Castle', 'm', [145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158]),
    ('Baragoon Tunnel', 'd', [122, 123, 124]), ('Dindom Dries', 'f', [162, 163, 164]), ('Greenoch', 't', [168, 169, 170, 171]), ('Boil Hole', 'd', [125]),
    ('Baragoon Moor', 'f', [165, 166, 167]), ('Brannoch', 't', [205, 173, 174, 175, 176, 177, 178, 179]), ('Shamwood', 'm', [142, 143, 144]),
    ('Brannoch Castle', 'd', [127, 128, 126, 182, 183]), ('World of Mammon', 'd', [184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194])]
OLD = {201: 206, 0: 206, 200: 10, 42: 43, 203: 40, 63: 62, 99: 100, 202: 67, 204: 120, 172: 205}  # other versions of the same place
place_of = {i: p for p, _, ms in PLACES for i in ms}
place_of.update({a: place_of[b] for a, b in OLD.items()})
MAPS = {int(m['id']): m for m in read('maps')}
CHARS, GIVERS = read('map_characters'), read('item_givers')
LABELS = {206: 'The village',
          29: 'The town',
          90: 'The city',
          67: 'The town',
          101: 'The city',
          205: 'The town',
          26: 'The road',
          59: 'The fields',
          62: 'The fields',
          159: 'The fields',
          162: 'The desert',
          165: 'The moor',
          125: 'The lava cave',
          180: 'The ice maze',
          57: 'The way in',
          54: 'West',
          41: 'Upstairs',
          44: 'Bedroom',
          145: 'The gate',
          184: 'Broken gateways',
          185: 'A chequered path',
          186: 'A cottage',
          187: 'The great steps',
          188: 'A green path',
          189: 'A cottage',
          190: 'A chequered path',
          192: 'A green path',
          7: 'The house in the pasture',
          10: 'The monastery grounds',
          11: "Bart's hut",
          12: 'Main hall',
          13: 'Kitchen',
          14: "Cerius's chapel",
          15: "Rooms, with Brian's mailbox",
          23: "Grand Abbott's room",
          40: 'The castle hall',
          43: 'Throne room',
          45: "Flora's rooms",
          51: 'Treasure room',
          52: "Solvaring's fortress",
          53: 'The way to the fortress',
          58: 'A cabin',
          55: 'North, after Solvaring',
          56: 'North, before Solvaring',
          89: 'A cabin',
          98: 'The old well',
          100: 'Behind the houses',
          161: 'A hut',
          136: 'The island',
          137: "Colleen's house",
          138: "Colleen's magic circle",
          181: 'The lake floor',
          139: 'The valley',
          140: "Epona's house",
          141: "Epona's magic circle",
          132: 'On deck',
          133: 'The cabin',
          121: "The dragon's place",
          120: 'The cave',
          122: 'The cave',
          123: 'The ruins, with Lavaar',
          124: 'The ruins, with Fargo',
          142: 'The temple',
          143: 'The treasure rooms',
          144: "Shilf's room",
          112: 'The lottery',
          126: 'Throne room',
          127: 'Command centre, with Guilty',
          128: 'The battlements',
          182: 'Behind the throne',
          183: "Shannon's circle",
          167: "Upstairs at Bation's inn",
          193: 'The last rest',
          194: "Mammon's path",
          191: 'The empty Melrode',
          71: 'A windmill',
          72: 'A windmill',
          73: 'A windmill',
          74: 'The north tower',
          80: 'Forest, from Normoon',
          84: 'Where Zelse waits',
          88: 'Forest, towards West Carmagh',
          168: 'The ruined town',
          60: 'The lakeside inn',
          64: "Efna's inn, with the boat to Limelin"}


def label(i):
    """A short name for one map."""
    if i in LABELS: return LABELS[i]
    m = MAPS[i]; who = [c['name'] for c in CHARS if int(c['map']) == i and c['name'] not in ('shannon', 'horse', 'flora', 'kiliac')]; heal = [g['name'] for g in GIVERS if int(g['map']) == i and g['heals']]
    if heal: return "%s's inn" % heal[0].capitalize()
    if who: return "%s's place" % who[0].capitalize()
    return 'Part of the way' if int(m['width']) * int(m['height']) > 1024 or m['battle_area'] else 'A room'
