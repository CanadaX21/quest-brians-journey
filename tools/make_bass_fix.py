"""Make a copy of Quest: Brian's Journey in which song 91 (forests and Brannoch) plays its missing bass.

    python tools/make_bass_fix.py        writes test_rom/Quest - bass restored.gbc

Your ROM in rom/ is only read. See docs/AUDIO.md for why the bass is silent.
"""
import hashlib, pathlib, sys

from rom import ROOT, find_rom

SOURCE = find_rom()
TARGET = ROOT / 'test_rom' / 'Quest - bass restored.gbc'
original = SOURCE.read_bytes()
if hashlib.md5(original).hexdigest() != '93ff3f6b4bfe0a138d8a8897899e8cb0':
    sys.exit('This is not the ROM this fix was made for (MD5 differs).')

at = lambda a: 2 * 0x4000 + a - 0x4000  # file position of an address in bank 02
HEADER, OLD, END, NEW = 0x4fec, 0x5100, 0x532a, 0x5e50
rom = bytearray(original)
track = original[at(OLD):at(END)]
assert original[at(HEADER) + 4:at(HEADER) + 6] == bytes((OLD & 255, OLD >> 8)) and track[-1] == 0xff
assert not any(original[at(NEW):at(NEW) + len(track)]), 'the new place is not empty'

rom[at(NEW):at(NEW) + len(track)] = track                  # copy the track to free space
rom[at(HEADER) + 4:at(HEADER) + 6] = bytes((NEW & 255, NEW >> 8))  # and point the song to it: the low byte is no longer 00
total = (sum(rom) - rom[0x14e] - rom[0x14f]) & 0xffff      # checksum of the whole ROM
rom[0x14e], rom[0x14f] = total >> 8, total & 255

changed = {i for i in range(len(rom)) if rom[i] != original[i]}
allowed = {0x14e, 0x14f, at(HEADER) + 4, at(HEADER) + 5} | set(range(at(NEW), at(NEW) + len(track)))
assert len(rom) == len(original) and changed <= allowed
TARGET.parent.mkdir(exist_ok=True)
TARGET.write_bytes(rom)
print('Wrote', TARGET)
print('%d bytes differ from the original: the copied track (%d bytes, %d of them not zero), the song address and the checksum.' % (len(changed), len(track), sum(map(bool, track))))
print('MD5', hashlib.md5(rom).hexdigest())
