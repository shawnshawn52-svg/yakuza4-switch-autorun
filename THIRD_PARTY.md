# Licences and source code

> This is a reading of the licence texts, not legal advice.

The runtime (`wine-nx-runtime.nro`) is one program that combines these parts:

| Part | Licence |
|---|---|
| Autorun, a Wine fork (commit `19945cb65bf28a13173b7db3564eafbe00f47c9d`), including patches from Carafe | LGPL-2.1-or-later |
| LSFG-VK `8b0da266`, with Autorun's Horizon port | **GPL-3.0-or-later** |
| FFmpeg | LGPL-2.1-or-later |
| FEX, Box64 | MIT |
| Mesa / mesa-switch `d4a00ea0` | Mostly MIT |
| libnx `146c3d14`, libusbhsfs `625269b7` | ISC |
| SDL2, SDL2_ttf, zlib, minizip, libpng, libjpeg-turbo, bzip2, zstd, HarfBuzz, FreeType, expat, curl, Mbed TLS, newlib, FSR 1 | zlib, libpng, BSD-style, MIT, FTL, curl, Apache-2.0 or GPL-2.0-or-later |

The release archive also has a separate `d3d11.dll`: a **modified** DXVK 3.1.1 (zlib/libpng licence). The only changes are in `patches/dxvk-3.1.1-y4map16.patch`: graphics memory is taken in blocks of at most 64 MB (16 MB for memory the processor also uses), and a memory report is written to the log. The licences of the libraries built into it are in `licenses/DXVK-dll-*`.

LSFG-VK is part of Autorun and is compiled into the runtime. This guide doesn't use it, but its licence still applies to the whole program.

Autorun downloads the ordinary DXVK, VKD3D-Proton (LGPL-2.1-or-later) and Wine's Windows DLLs from its own repository. This project does not redistribute them.

The licence texts are in [licenses/](licenses/) and in `switch/wine/licenses` in the release archive. This is a modified version of Autorun; the changes were made in December 2026 and are in `patches/y5dir-full.diff`.

## Not included, and not to be added

Game files, changed or not, converted movies, saves, console keys, firmware, and raw logs. Autorun's bundled list of game fixes is also left out, because its repository has no licence file.
