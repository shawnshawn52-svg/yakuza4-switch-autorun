# Yakuza 5 Remastered on Nintendo Switch (experimental)

This is the guide for the GOG version of Yakuza 5 Remastered. It uses the same modified Autorun as [Yakuza 4](README.md), so both games can be on one card. If you already play Yakuza 4 with an older release, start with [Updating from v0.1](README.md#updating-from-v01).

**No game files are included.** You need your own copy. This is an unofficial fan project, not affiliated with SEGA, Nintendo, GOG or the Autorun team.

## What to expect

Tested by one person on **one** console: a Switch 1 (Mariko revision), overclocked, on the charger and in airplane mode. **Only the beginning of the game was played.** The rest is untested.

| Test | This build | Release v0.1 |
|---|---|---|
| The same walk through the streets, average | **25 fps** | 22 to 23 fps |
| The same walk, slowest 10 seconds | 17 fps | 15 fps |
| Longest session, from New Game | 10 minutes, from a save | 33 minutes, 28 fps on average |

The game is limited to 30 fps, the recommended setting. Yakuza 5 reads hundreds of small files while you walk, and this build remembers folder contents instead of reading them from the card again each time.

- No crash in any session. Swap was never needed, and at least 400 MB of memory stayed free.
- Movies checked on the console: the SEGA logo and the first two story movies, `a1010.usm` and `a1040.usm`. The others have not been checked.
- The picture is rendered at 640x360 and scaled up to 1280x720, on mostly low settings.
- Without an overclock, expect it to be much slower. This build has not been measured that way.

## What you need

The same things as for [Yakuza 4](README.md#what-you-need), except:

- Your own **GOG copy of Yakuza 5 Remastered**, version **1.006a**. The movie tool stops if it finds another version.
- About 34 GB of free space on the memory card for the game.
- A computer with about 40 GB of free space for the installed game and the converted movies.

No file is larger than 4 GB, so nothing has to be split, also on a FAT32 card.

The risks are the same too. Read the [warning in the main guide](README.md#what-you-need) and back up your card and saves first.

## 1. Install Autorun

Do [section 1 of the main guide](README.md#1-install-autorun). Skip it if Autorun from this project is already on your card and [up to date](README.md#updating-from-v01).

In Autorun's main **Settings** (press **-** on the home screen), set **SD swap** to **2048 MiB**. Yakuza 5 didn't use it in the tests, but it was always on.

## 2. Copy the game

1. Install the game on a computer, or unpack the GOG installer with `innoextract`.
2. **Keep an untouched copy on the computer.** You need it for the next step and as a backup.
3. The archive has already made the folder `switch/wine/drive_c/Yakuza5/`. Copy everything from **inside** your game folder into it, so that `Yakuza5.exe` is directly in `Yakuza5`, next to `d3d11.dll`, `dxvk.conf` and `Yakuza5.wine-nx.txt`.

## 3. Shrink the story movies

The story movies are too heavy for the Switch at their original size. The tool shrinks them to 640 pixels wide, from your own copy.

Yakuza 5 needs one more change. It assumes that its story movies are 1280x720, so a smaller movie fills only a quarter of the screen. The tool therefore also makes a copy of your `Yakuza5.exe` with **two changed bytes**, so that the game reads the size from the movie file. Your original is not touched. What it changes is in [tools/yakuza5_exe.py](tools/yakuza5_exe.py).

### On Windows

1. Install Python and ffmpeg and put the `tools` folder in `C:\y4`: do steps 1 to 4 of [section 3 of the main guide, On Windows](README.md#on-windows-1).
2. Find the folder that contains `Yakuza5.exe`. In File Explorer, click the address bar and copy the path.
3. Open PowerShell and paste the lines below. Replace the first path with yours, keep the quotation marks, and don't put a `\` at the end of it.

   ```powershell
   cd C:\y4\tools
   py shrink_movies.py "C:\GOG Games\Yakuza 5 Remastered" "C:\y4\movies5"
   ```

4. Wait until it prints `Finished. Failed: 0`. If you have to stop it, run the same line again and it continues where it left off.

### On Linux

1. Install Python and ffmpeg as in [section 3 of the main guide, On Linux](README.md#on-linux-1).
2. Open a terminal in the folder with this repository and run this with your own paths:

   ```sh
   python3 tools/shrink_movies.py "/path/to/your/game" "/path/to/output"
   ```

3. Wait until it prints `Finished. Failed: 0`.

### Copy the result

The output folder now has a `data` folder with 39 converted movies, and the changed `Yakuza5.exe`. Small movies drawn on objects inside scenes, and two movies in another format, are left as they are.

Copy **both** `data` and `Yakuza5.exe` into `switch/wine/drive_c/Yakuza5` on the card and choose to **replace** the files. Everything else in `data` stays.

To undo it, copy the original movies **and** the original `Yakuza5.exe` from your computer.

| Message | What to do |
|---|---|
| `This Yakuza5.exe is not the original file...` | It is another version of the game, or a file you changed before. Point the tool at the untouched copy of version 1.006a |
| Any other message | See the table in [the main guide](README.md#on-windows-1) |

## 4. Autorun settings

In Autorun, press **+**, choose **Add game** and pick `Yakuza5.exe`. Then select the game, press **Y** and check the same values as in [section 5 of the main guide](README.md#5-autorun-settings). `Yakuza5.wine-nx.txt` already sets the ones that differ from Autorun's defaults.

Use the same [overclock](README.md#6-overclock).

## 5. First launch

1. Check that **airplane mode** is on.
2. Start the game and wait for the **SEGA logo**, then close the game: hold **+** and **-** together for a second. This creates the game's settings folder. The picture may stop on the logo this time. That is expected, because the game starts at 1920x1080.
3. Copy `yakuza5/graphics.ini` from this repository to
   `switch/wine/drive_c/users/steamuser/AppData/Roaming/Sega/Yakuza5_GOG/graphics.ini`, replacing the file there.
4. Start the game again and play.

The first start, and each new location, can be slower the first time. The [main guide](README.md#7-first-launch) explains why. Don't delete the `.mesa` folder.

To close the game, hold **+** and **-** together for a second. Save often, and back up your saves. They are in the same place as [Yakuza 4's](README.md#playing), in a folder of their own.

## Known problems

- The frame rate drops to about 16 to 20 fps for a while when the game loads the area around you, mostly on the streets.
- Loading a save can freeze the picture for about 5 seconds. During play, hitches were usually under 1 second.
- Once, the game stayed on a black screen before the SEGA logo. Closing Autorun and starting it again fixed it.
- Only the beginning of the game was played, so crashes, bad movies and other problems later on can't be ruled out.
- These steps were put together from the test console's setup. They have not yet been run from start to finish on an empty card.

## If something goes wrong

| What you see | Check first |
|---|---|
| A story movie fills only the top-left quarter of the screen | The changed `Yakuza5.exe` isn't on the card. Copy it again from the output folder |
| The picture stops on the SEGA logo | `graphics.ini` was not copied, so the game runs at 1920x1080 |
| Black screen before the SEGA logo | Close Autorun and start it again |
| A story movie is black and silent | That movie wasn't converted |

For anything else, see the [main guide](README.md#if-something-goes-wrong).
