"""Where things are, and the one ROM all notes are about."""
import hashlib, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MD5 = '93ff3f6b4bfe0a138d8a8897899e8cb0'


def find_rom():
    """The US release in rom/, whatever it is called. It is only ever read."""
    for p in sorted((ROOT / 'rom').glob('*.gb*')):
        if hashlib.md5(p.read_bytes()).hexdigest() == MD5:
            return p
    sys.exit("Put your own copy of Quest RPG: Brian's Journey (USA) in rom/. Its MD5 is %s." % MD5)
