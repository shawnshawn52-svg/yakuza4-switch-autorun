#!/usr/bin/env python3
"""Put game files over 4 GB on a FAT32 memory card, split into parts the Switch reads as one file.

Usage: python3 split_large_files.py GAME_FOLDER CARD_GAME_FOLDER

GAME_FOLDER is the folder with Yakuza4.exe on the computer. It is only read.
CARD_GAME_FOLDER is switch/wine/drive_c/Yakuza4 on the card, which must be in a card reader.
Each file over 4 GB becomes a folder of the same name with parts 00, 01, ... and the archive attribute."""
import argparse, os, shutil, subprocess, sys
LIMIT = 4294967295        # largest file FAT32 can hold
PART = 4294901760         # part size the Switch expects (0xFFFF0000)
BLOCK = 4 << 20

def set_archive(folder):
    if os.name == 'nt':
        subprocess.run(['attrib', '+A', folder], check=True)
        return bool(os.stat(folder).st_file_attributes & 0x20)
    if not shutil.which('fatattr'): sys.exit('fatattr was not found. Install it and run this again.')
    if subprocess.run(['fatattr', '+a', folder]).returncode and shutil.which('sudo'):
        print('Setting the archive attribute needs your computer password:', flush=True)
        subprocess.run(['sudo', 'fatattr', '+a', folder])
    return 'a' in subprocess.run(['fatattr', folder], check=True, capture_output=True, text=True).stdout.split()[0]

def same(src, parts):
    with open(src, 'rb') as f:
        for p in parts:
            with open(p, 'rb') as g:
                while block := g.read(BLOCK):
                    if f.read(len(block)) != block: return False
        return not f.read(1)

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('game'); ap.add_argument('card')
a = ap.parse_args()
for folder in (a.game, a.card):
    if not os.path.isdir(folder): sys.exit(f'Folder not found: {folder}')
if not os.path.isfile(os.path.join(a.game, 'Yakuza4.exe')): sys.exit(f'Yakuza4.exe is not in {a.game}')
if os.path.realpath(a.game) == os.path.realpath(a.card): sys.exit('The two folders must be different')
big = [os.path.join(r, n) for r, _, ns in os.walk(a.game) for n in ns if os.path.getsize(os.path.join(r, n)) > LIMIT]
print(f'{len(big)} file(s) over 4 GB')
for src in big:
    rel = os.path.relpath(src, a.game); dst = os.path.join(a.card, rel); size = os.path.getsize(src)
    if os.path.isfile(dst):
        if os.path.getsize(dst) == size: print(f'{rel}: already on the card as one whole file, left as it is'); continue
        print(f'{rel}: removing the cut-off copy on the card'); os.remove(dst)
    os.makedirs(dst, exist_ok=True)
    count = -(-size // PART); parts = [os.path.join(dst, f'{n:02d}') for n in range(count)]
    extra = set(os.listdir(dst)) - {os.path.basename(p) for p in parts}
    if extra: sys.exit(f'{dst} contains other files: {", ".join(sorted(extra))}. Check that folder first.')
    have = sum(os.path.getsize(p) for p in parts if os.path.exists(p))
    if shutil.disk_usage(dst).free + have < size: sys.exit(f'Not enough free space on the card for {rel}')
    print(f'{rel}: writing {count} parts, this takes a few minutes...', flush=True)
    with open(src, 'rb') as f:
        for p in parts:
            left = PART
            with open(p, 'wb') as g:
                while left and (block := f.read(min(BLOCK, left))): g.write(block); left -= len(block)
                g.flush(); os.fsync(g.fileno())
    if not set_archive(dst): sys.exit(f'FAILED: could not set the archive attribute on {dst}')
    print(f'{rel}: checking...', flush=True)
    if not same(src, parts): sys.exit(f'FAILED: the parts of {rel} do not match the original. Run this again.')
    print(f'OK {rel}: the parts match the original')
print('Finished.')
