"""How often does the player of playthrough.py beat Mammon? python test_mammon.py SEED TRY      (one fight; needs the milestone work/states/play_SEED_300_staff_18.* of a finished run)"""
import os, shutil, sys
seed, k = sys.argv[1], int(sys.argv[2]); sys.argv = ['playthrough.py', seed, '300', '9000000', 'staff', '18']
import playthrough as P
W = P.WORK; P.WORK = os.path.join(W, 'mammon_%s_%d' % (seed, k)); os.makedirs(P.WORK + '/states', exist_ok=True); shutil.copy('%s/states/play_%s_300_staff_18.json' % (W, seed), P.WORK + '/states/')
s = P.Player(); P.rnd.seed(1000 * int(seed) + k); s.t(1 + 37 * k); s.save(); b = s.stats(); low = 999; step = s.t      # each try starts a little later, so the game's random numbers differ
def t(n=1):
    global low
    step(n)
    if s.m[0xd586] == 3 and s.m[0xd318] == 18 and s.w(0xc106): low = min(low, s.w(0xc106))
def lost(): raise P.Done('lost')
s.t, s.back = t, lost
try: s.play()
except P.Done as e: print('seed %s try %d: %s, level %d, max HP %d, lowest HP in the fight %d' % (seed, k, {'credits': 'won'}.get(str(e), e), b['level'], b['maxhp'], low))
