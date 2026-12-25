#!/usr/bin/env python3
"""Make a copy of your own Yakuza5.exe that shows shrunk story movies on the full screen.

Usage: python3 yakuza5_exe.py GAME_FOLDER OUTPUT_FOLDER

The game assumes that its story movies are 1280x720, so a movie shrunk to 640x360 fills only a quarter of the screen.
Two changed bytes make the game read the size from the movie file, as it already does for the SEGA logo.
GAME_FOLDER is only read. The changed copy is written to OUTPUT_FOLDER/Yakuza5.exe.
Works only with the GOG version 1.006a. shrink_movies.py runs this for you."""
import hashlib, os, sys

SHA256 = '280a186d98b053121b5e216bbf620c67b4c41263ad7294ecad3934a2a44f842d'
OLD, NEW = b'\xb8\x01\x00\x00\x00', b'\xb8\x00\x00\x00\x00'  # mov eax, 1 -> mov eax, 0
OFFSETS = (12931962, 12932198)

def changed_exe(game):
    path = os.path.join(game, 'Yakuza5.exe')
    if not os.path.isfile(path): raise ValueError(f'No Yakuza5.exe in {game}')
    with open(path, 'rb') as f: exe = bytearray(f.read())
    if hashlib.sha256(exe).hexdigest() != SHA256:
        raise ValueError('This Yakuza5.exe is not the original file of the GOG version 1.006a. Nothing was changed.')
    for o in OFFSETS:
        if exe[o:o + 5] != OLD: raise ValueError('Unexpected bytes in Yakuza5.exe. Nothing was changed.')
        exe[o:o + 5] = NEW
    return bytes(exe)

def write_changed_exe(game, output):
    if os.path.realpath(game) == os.path.realpath(output): raise ValueError('OUTPUT_FOLDER must not be the game folder')
    exe = changed_exe(game)
    os.makedirs(output, exist_ok=True)
    out = os.path.join(output, 'Yakuza5.exe')
    with open(out + '.tmp', 'wb') as f: f.write(exe)
    os.replace(out + '.tmp', out)
    return out

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    try: print('OK', write_changed_exe(sys.argv[1], sys.argv[2]))
    except (ValueError, OSError) as e: sys.exit(f'FAILED {e}')
