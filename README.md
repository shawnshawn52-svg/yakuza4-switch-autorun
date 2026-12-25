# Yakuza 4 and Yakuza 5 Remastered on Nintendo Switch (experimental)

This is a modified build of [Autorun](https://github.com/autorunhq/autorun), the homebrew app that runs Windows games on the Switch, plus setup guides for the GOG versions of Yakuza 4 Remastered and Yakuza 5 Remastered. It translates the PC game while it runs. It is not a native port.

- **Yakuza 4:** the guide is on this page.
- **Yakuza 5:** follow [YAKUZA5.md](YAKUZA5.md). It sends you back here for the steps that are the same.

One download works for both games. You can install one of them or both.

**No game files are included.** You need your own copy. This is an unofficial fan project, not affiliated with SEGA, Nintendo, GOG or the Autorun team. Please don't report problems with this build to Autorun.

## What to expect from Yakuza 4

Tested by one person on **one** console: a Switch 1 (Mariko revision), overclocked, on the charger and in airplane mode, up to the start of Chapter 3. The rest of the game is untested.

**You don't need to buy anything besides the game.**

The table was measured with release v0.1. The current release adds one change, for Yakuza 5: it remembers folder contents instead of reading them from the card again. Yakuza 4 hardly uses this, and in a 28-minute check it ran about the same as before.

Measured frame rates:

| Scene | Release v0.1 | Earlier, non-public build |
|---|---|---|
| **Whole 109-minute session** (New Game to the end of Chapter 2) | **28 fps on average**, median 29.8 fps | no comparable session |
| North Pink Street (the heaviest spot found) | 20 to 26 fps | 19 to 28 fps |
| Fights, after the start described under Known problems | 25 to 30 fps | 24 to 30 fps |
| Chase scenes | 25 to 30 fps | 18 to 25 fps |
| Chapter 3 streets | not measured separately | 20 to 28 fps |

The game is limited to 30 fps, the recommended setting. The whole-session figures include loading, movies and menus. The other rows are the range of 10-second averages.

The comparison is approximate, because the routes were not the same. The earlier build differs only in `d3d11.dll`: the one in v0.1 and in the current release leaves the game a little more free memory.

**How much it was tested:**

- **Current release:** one session of 28 minutes from a save in Chapter 3, with streets, a fight, a chase and indoor places. No crash, usually about 27 fps. The longest freeze was 15.7 seconds, while loading the save. During one stretch of about 3 minutes the picture froze several times, for 2 to 7 seconds.
- The sessions below were on release v0.1, which has the same settings and `d3d11.dll`.
- One session of 109 minutes, from New Game to the end of Chapter 2. No crash. There were 14 freezes longer than 2 seconds, all while loading; the longest was 6.1 seconds.
- One session of 24 minutes, with the beginning of a new game and later saves. No crash, usually about 28 fps. The longest freeze was 7.5 seconds, while loading.
- One session of 21 minutes, up to the start of Chapter 3. No crash.
- The earlier, non-public build in the table had one session of about 40 minutes, through the end of Chapter 2 and into Chapter 3, plus shorter runs. No crashes.
- **Not tested:** any build after Chapter 3. The game has not been played through to the end.

- The picture is rendered at 640x360 and scaled up to 1280x720, on mostly low settings.
- Expect occasional hitches of about 2 to 5 seconds, mostly when changing streets or loading, and sometimes a longer stall (see Known problems).
- Loading a save takes about a minute, sometimes longer (see Known problems).
- Without an overclock, expect it to be much slower. This build has not been measured that way.

## What you need

- A Switch 1 with Atmosphère custom firmware. Only a **Mariko** console has been tested. The older Erista model and Switch 2 are untested.
- emuMMC (recommended; the test console uses it).
- Your own **GOG copy of Yakuza 4 Remastered**, version 1.003a. The Steam version is untested.
- A microSD card. You need room for the installed game (check the size of its folder on your computer), plus about 200 MB for Windows files and 2 GB for swap.
- sys-clk or a similar overclocking tool.
- A Windows or Linux computer, to convert the movies. Section 3 shows how to install the free programs it needs.
- Wi-Fi on the Switch, only for the first setup. After that, use airplane mode.

> **Risks.** Custom firmware can get a console banned from online services. Overclocking adds heat and battery wear. Swap writes a lot to the memory card, which wears it out sooner. Back up your card and saves first. You do this at your own risk.

## Updating from v0.1

1. Close Autorun. Download `yakuza-autorun-y5dir.zip` from **Releases** and unzip it on your computer.
2. Copy `switch/wine/wine-nx-runtime.nro` from it to `switch/wine` on the memory card and replace the file there. For Yakuza 4, that is all: the other files for it have not changed.
3. For Yakuza 5, also copy the folder `switch/wine/drive_c/Yakuza5` to the same place on the card.

Don't copy the whole archive over your card, because it can reset Autorun's own settings. Your saves and HOME menu icons stay. To go back, copy `wine-nx-runtime.nro` from the v0.1 archive.

## 1. Install Autorun

These steps are for a new installation.

1. Download `yakuza-autorun-y5dir.zip` from **Releases** and unzip it to the **root** of the memory card. Everything goes into `switch/wine`. If you only want one of the games, you can delete the folder of the other one in `switch/wine/drive_c`.
2. Start Autorun from the Homebrew Menu, opened through a game (hold **R** while starting any game), not through the Album. The Album doesn't give it enough memory.
3. Let **Quick setup** run. It downloads the Windows files and puts Autorun on the HOME menu. When it asks about a loader, choose **stock** if you overclock with sys-clk.
4. From now on, start Autorun from its HOME menu icon. The game needs Autorun's own 39-bit forwarder; one made with another tool may not work.
   If the icon is missing, use **Settings > Make an Autorun forwarder**.
5. When the setup is finished, turn on **airplane mode** on the Switch (hold the HOME button to open Quick Settings) and leave it on while you play. All testing was done with airplane mode on. Playing with Wi-Fi on is untested.

## 2. Copy the game

1. Install the game on a computer, or unpack the GOG installer with `innoextract`.
2. **Keep an untouched copy on the computer.** You need it for the steps below and as a backup.
3. The archive has already made the folder `switch/wine/drive_c/Yakuza4/`. Copy everything from **inside** your game folder into it, so that `Yakuza4.exe` is directly in `Yakuza4`, next to the files that are already there. If Windows says that `ST_KAMURO.par` is too large, choose **Skip**. The next part deals with it.

### The file over 4 GB

One game file, `data/stage/ST_KAMURO.par`, is about 4.5 GB. A FAT32 card can't hold a file that big, and a cut-off copy leaves the game stuck on a black screen. The file has to be split into two parts in a special folder, which the Switch then reads as one file.

An exFAT card can hold the file whole, so it shouldn't need this step, but that hasn't been tested here. To check your card in Windows, right-click it in **This PC**, choose **Properties** and look at **File system**.

The card must be in a **card reader**. A USB file transfer from the Switch (MTP) can't set the attribute the folder needs.

#### On Windows

1. Install Python and put the `tools` folder in `C:\y4`: do steps 1 to 4 of [section 3, On Windows](#on-windows-1).
2. Put the memory card in the card reader and check its drive letter in **This PC**. This example uses `E:`.
3. Open PowerShell and paste the lines below. Replace the first path with your game folder and `E:` with your card's letter. Keep the quotation marks, and don't put a `\` at the end of a path.

   ```powershell
   cd C:\y4\tools
   py split_large_files.py "C:\GOG Games\Yakuza 4 Remastered" "E:\switch\wine\drive_c\Yakuza4"
   ```

4. Wait for `OK data\stage\ST_KAMURO.par: the parts match the original`. The tool compares every byte with your original, so nothing else needs checking. If it prints `FAILED`, run the same line again.

On the card, `ST_KAMURO.par` is now a folder with two files, `00` and `01`. That is correct. Don't rename or join them.

#### On Linux

1. Open a terminal and install Python and `fatattr`. On Ubuntu, Linux Mint and Debian:

   ```sh
   sudo apt update
   sudo apt install python3 fatattr
   ```

   On other systems, install the packages `python3` and `fatattr` with your package manager.
2. Check that Python answers with a version number: `python3 --version`
3. On this repository's page, click **Code**, then **Download ZIP**. Unzip it and open a terminal in that folder.
4. Put the memory card in the card reader, and run this with your own paths:

   ```sh
   python3 tools/split_large_files.py "/path/to/your/game" "/path/to/card/switch/wine/drive_c/Yakuza4"
   ```

5. Wait for `OK data/stage/ST_KAMURO.par: the parts match the original`. If it asks for a password, enter the one for your computer; it is needed to set the folder's attribute.

The split file on the test console was made on Linux Mint with the same steps done by hand (`split`, `fatattr` and a byte-by-byte comparison), and the game runs from it.

## 3. Shrink the story movies

The story movies are too heavy for the Switch at their original size: they play as a black, silent screen. Shrinking them to 640 pixels wide fixes this. You convert the movies from your own copy, so none are provided here.

The tool also pads very small video frames to 1024 bytes. This doesn't change the picture, but without it the game's movie player can stop partway through a movie. **Checked on the console so far:** three converted movies played to the end, the opening movie with the padding and two others (`A0040.usm`, `A0100.usm`) without it. The rest have not been checked on the console. If a movie stops, put back the original of that one file. It may play as a black, silent screen, but the game should go on after it.

**Before you start:** keep the original game folder on your computer as a backup. The tool only reads it and writes the new movies to a separate folder. You need about 5 GB of free space on the computer.

### On Windows

1. On this repository's page, click **Code**, then **Download ZIP**. Unzip it, and move the `tools` folder from inside it to `C:\y4`, so that you have `C:\y4\tools\shrink_movies.py`.
2. Click **Start**, type `PowerShell` and open **Windows PowerShell**.
3. Paste these two lines, one at a time, and press Enter after each. They install Python and ffmpeg. Answer **Y** if asked, and allow the installation.

   ```powershell
   winget install -e --id Python.Python.3.13
   winget install -e --id Gyan.FFmpeg
   ```

4. **Close PowerShell and open it again.** Then check that both programs answer with a version number:

   ```powershell
   py --version
   ffmpeg -version
   ```

5. Find the folder that contains `Yakuza4.exe`. In File Explorer, click the address bar and copy the path.
6. Paste the lines below. Replace the first path with yours, keep the quotation marks, and don't put a `\` at the end of it.

   ```powershell
   cd C:\y4\tools
   py shrink_movies.py "C:\GOG Games\Yakuza 4 Remastered" "C:\y4\movies"
   ```

7. Wait until it prints `Finished. Failed: 0`. This can take a while. If you have to stop it, run the same line again and it continues where it left off.

The new movies are in `C:\y4\movies\data`.

| Message | What to do |
|---|---|
| `winget` is not recognized | Install **App Installer** from the Microsoft Store, then open PowerShell again |
| `py` is not recognized, or `ffmpeg was not found` | Close PowerShell, open it again and repeat step 4. If that doesn't help, restart the computer |
| `No "data" folder in ...` | The first path is wrong. It must be the folder with `Yakuza4.exe` |
| `Failed:` is not 0 | Check the free space on drive C, then run the same line again |

### On Linux

Install Python and ffmpeg. On Ubuntu, Linux Mint and Debian:

```sh
sudo apt update
sudo apt install python3 ffmpeg
```

Then open a terminal in the folder with this repository and run this with your own paths:

```sh
python3 tools/shrink_movies.py "/path/to/your/game" "/path/to/output"
```

### Check the result and copy it

1. The tool should list every movie with `OK` and end with `Failed: 0`. On the test copy it converted 31 movies, from about 5 GB to 1.4 GB. It leaves alone the movies that are already small, and the promo video shown before the title screen, which has another format.
2. To look at one, use `ffplay`, for example `ffplay "C:\y4\movies\data\mvusm\A0100.usm"`. Press Esc to close it.
3. Copy the new `data` folder into `switch/wine/drive_c/Yakuza4` on the card and choose to **replace** the files. Only the converted movies are replaced; everything else in `data` stays.

To undo it, copy the original movies from the backup on your computer.

## 4. Check the files from the archive

Check that `d3d11.dll`, `dxvk.conf` and `Yakuza4.wine-nx.txt` are in `switch/wine/drive_c/Yakuza4/`, next to `Yakuza4.exe`. All three come from the release archive. If you gave the game folder another name, move them there. This `d3d11.dll` is a slightly modified DXVK that leaves the game more free memory, which shortens the stall after loading.

`graphics.ini` comes later, in section 7.

## 5. Autorun settings

In Autorun, press **+**, choose **Add game** and pick `Yakuza4.exe`. Then select the game and press **Y**. **Go through the table row by row** and check that every value matches:

| Section | Option | Value |
|---|---|---|
| Emulation | CPU translator | FEX |
| Emulation | Synchronization | **Horizon** (with Standard the game runs out of threads) |
| Emulation | 4-core support | Enabled |
| Graphics | Frame rate limit | **30** (steadier; the game felt very good on the test console except on North Pink Street) |
| Emulation | FEX options, `FEX_MAXINST` | 1000 (the default) |
| Graphics | Direct3D | DXVK |
| Diagnostics | Verbose traces | Off (the game won't start with it and swap both on) |
| Diagnostics | Profiler | Off (it makes the game about 3 times slower) |

You should not have to change anything here. `Yakuza4.wine-nx.txt`, next to `Yakuza4.exe`, sets Synchronization, Frame rate limit, Verbose traces and Profiler. FEX, 4-core support, DXVK and `FEX_MAXINST` 1000 are Autorun's defaults for a newly added game. The file works only if the program is named `Yakuza4.exe`.

Leave the other options at their defaults. Any other difference on the test console was not recorded.

**You must set this one yourself:** in the main **Settings** (press **-** on the home screen), set **SD swap** to **2048 MiB**. Without it the game runs out of memory in Chapter 1.

## 6. Overclock

The results above used these sys-clk values, on the charger:

| CPU | GPU | Memory |
|---|---|---|
| 1785 MHz | 921 MHz | 1600 MHz |

Lower clocks mean lower frame rates. These values were used on one Mariko console. Don't assume they are safe on yours, and especially not on an Erista.

## 7. First launch

1. Check that **airplane mode** is on (recommended, see section 1), and that SD swap is set (section 5).
2. Start the game, wait for the **title screen**, then close it: hold **+** and **-** together for a second. This creates the game's settings folder. Don't start a new game yet: the game starts at 1920x1080 and can run out of memory in Chapter 1 that way.
3. Copy `graphics.ini` from this repository to
   `switch/wine/drive_c/users/steamuser/AppData/Roaming/Sega/Yakuza4_GOG/graphics.ini`, replacing the file there.
4. Start the game again and play.

The main values: 1280x720, render scale 50%, texture quality and filtering 1, and shadows, geometry, SSAO, anti-aliasing and crowd density at 0. The two texture settings make signs and faces clearly sharper with no visible cost in speed.

**The first run is the slowest.** The game can take longer to start the first time, and each new location can run slower the first time you visit it. Give it time before you close the game.

One reason is that the graphics driver prepares shaders (small programs that draw the picture) when they are first needed. It keeps them in the `.mesa` folder in the root of the memory card for later. **Don't delete that folder**, or this work has to be done again.

## Playing

- To close the game, hold **+** and **-** together for a second.
- Save often, and back up your saves. They are under `switch/wine/drive_c/users/steamuser/AppData/Local/GOG.com/Galaxy/Applications/`.

## Known problems

- The CRI logo movie at startup doesn't show. This is harmless.
- Hitches when changing streets and just after loading.
- Hitches of a few seconds during play, when free memory runs low and data is written to the card.
- Loading a save or entering a new area can freeze the picture for several seconds, while memory is moved to the card. The longest freeze measured was 15.7 seconds, but longer ones are possible. It recovers by itself, so wait before closing the game.
- The start of a fight, around the screen with the enemy's name, can be slow or stall for a few seconds, mostly with a new enemy. The longest stall measured there was 5.7 seconds. After that the fight runs normally.
- Crashes from running out of memory can't be ruled out. Save often.
- Some blur and jagged edges, because of the low render resolution.
- These steps were put together from the test console's setup. They have not yet been run from start to finish on an empty card.
- The longest session was 109 minutes, so longer ones are untested. Free memory went down to 153 MB in it.

## If something goes wrong

| What you see | Check first |
|---|---|
| "Cannot run here" | You are running the ordinary 32-bit Autorun, not this build |
| Black screen after the SEGA intro | `ST_KAMURO.par` is cut off or not split correctly, or this build isn't the one running |
| Black screen while Chapter 1 loads | SD swap is off |
| A story movie is black and silent | That movie wasn't converted |
| A story movie stops partway | Delete that movie from the output folder and run the tool again; finished movies are skipped. If it still stops, copy the original of that movie from your backup |
| Very slow everywhere | Profiler is on, or the overclock isn't active |

The log is `switch/wine/logs/autorun_runtime.log`. Its first line, `[BUILD]`, shows which build is running. For the current release it ends with `y5dir`. Read the log before you post it: it lists file names on your card and network activity.

**Don't update Autorun from inside the app.** That could replace this build with the ordinary one.

## Source code and licences

See [THIRD_PARTY.md](THIRD_PARTY.md) for licences and [SOURCES.md](SOURCES.md) for the source and build steps. The modified program as a whole is under **GPL-3.0-or-later**, because of one of the parts it includes (LSFG-VK). No warranty.
