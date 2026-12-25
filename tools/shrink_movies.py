#!/usr/bin/env python3
"""Shrink the story movies of your own copy of Yakuza 4 or Yakuza 5 Remastered to 640 px wide.

Usage: python3 shrink_movies.py GAME_FOLDER OUTPUT_FOLDER [--width 640]

GAME_FOLDER is the folder with Yakuza4.exe or Yakuza5.exe. It is only read, never changed.
Results go to OUTPUT_FOLDER/data/..., with the same layout as the game.
For Yakuza 5, a changed copy of Yakuza5.exe is written to OUTPUT_FOLDER too (see yakuza5_exe.py), and the small
movies that are drawn on objects inside scenes (u_* and spa) are left as they are.
Finished movies are skipped, so the script can be stopped and started again.
Needs Python 3 and ffmpeg."""
import argparse, os, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import utf, yakuza5_exe

def video_header(path):
    with open(path, 'rb') as f:
        for _ in range(64):
            head = f.read(8)
            if len(head) < 8: return None
            size = struct.unpack('>I', head[4:])[0]
            body = f.read(size)
            if head[:4] == b'@SFV' and body[7] & 3 == 1:
                return utf.parse(body[body[1]:])[1][0]
    return None

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('game'); ap.add_argument('output'); ap.add_argument('--width', type=int, default=640)
a = ap.parse_args()
src, dst = os.path.join(a.game, 'data'), os.path.join(a.output, 'data')
if not os.path.isdir(src): sys.exit(f'No "data" folder in {a.game}')
if os.path.realpath(src) == os.path.realpath(dst): sys.exit('OUTPUT_FOLDER must not be the game folder')
if not shutil.which('ffmpeg'): sys.exit('ffmpeg was not found. Install it and run this again.')
yakuza5 = os.path.exists(os.path.join(a.game, 'Yakuza5.exe'))
if yakuza5:
    try: print('OK', yakuza5_exe.write_changed_exe(a.game, a.output))
    except (ValueError, OSError) as e: sys.exit(f'FAILED {e}')

todo = []
for root, _, names in os.walk(src):
    for name in sorted(names):
        if not name.lower().endswith('.usm'): continue
        path = os.path.join(root, name); rel = os.path.relpath(path, src)
        if yakuza5 and (name.lower().startswith('u_') or os.path.basename(root).lower() == 'spa'):
            print('skip (part of a scene):', rel); continue
        h = video_header(path)
        if not h: print('skip (no video):', rel); continue
        if h['mpeg_codec'][0] != 1: print('skip (not MPEG-1):', rel); continue
        w, hh = h['width'][0], h['height'][0]
        if w > a.width: todo.append((path, rel, a.width, (a.width * hh // w) // 2 * 2))
print(f'{len(todo)} movies to convert')
failed = 0
for n, (path, rel, w, h) in enumerate(todo, 1):
    out = os.path.join(dst, rel)
    if os.path.exists(out): print(f'[{n}/{len(todo)}] already done: {rel}'); continue
    os.makedirs(os.path.dirname(out), exist_ok=True)
    r = subprocess.run([sys.executable, os.path.join(HERE, 'usmfix.py'), path, out + '.tmp',
                        '--video', f'{w}x{h}', '--q', '5'], capture_output=True, encoding='utf-8', errors='replace')
    if r.returncode == 0:
        os.replace(out + '.tmp', out); print(f'[{n}/{len(todo)}] OK {rel} {w}x{h}', flush=True)
    else:
        failed += 1
        if os.path.exists(out + '.tmp'): os.remove(out + '.tmp')
        print(f'[{n}/{len(todo)}] FAILED {rel}: ' + (r.stderr.strip().splitlines() or ['?'])[-1], flush=True)
print(f'Finished. Failed: {failed}')
sys.exit(1 if failed else 0)
