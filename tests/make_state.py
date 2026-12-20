"""Play from the title screen to the first free walk (after event 00) and save it as work/states/field.state. Run this first."""
import sys
from lab import Lab
l = Lab(); seen = []
l.hook(7, 0x4832, lambda: seen.append(1))
while not seen: l.tick(10)
l.tick(60)
if l.m[0xd51c]: l.press('left'); l.tick(60)
l.press('start'); f = 0; log = []
while f < 60 * 600:
    l.press('a', 4, 6); f += 10
    i = l.info(); k = (i['state'], i['sub'], i['map'], tuple(i['flags']))
    if not log or log[-1][1] != k: log.append((f, k))
    if i['flags'] and i['state'] == 1 and i['sub'] == 1: break
l.tick(120); print('frames', f, l.info()); print(log[:12], '...', log[-4:])
l.save('field.state'); l.shot('field.png')
l.p.stop(save=False)
