# Source and build steps

The released runtime is `nx-amd64-fex-2640-y5dir`, sha256
`51c831c02c3152e70c4cc808bc04b2c744dcb4b9599fc546686e63ad03fc6570`.

| Part | Source |
|---|---|
| Autorun | https://github.com/autorunhq/autorun, commit `19945cb65bf28a13173b7db3564eafbe00f47c9d`, plus `patches/y5dir-full.diff` |
| DXVK (`d3d11.dll`, sha256 starts with `07525740`) | https://github.com/doitsujin/dxvk, tag `v3.1.1` (`b1a1c99ab52b687cf950d62c88bc2fa316b41663`), plus `patches/dxvk-3.1.1-y4map16.patch`; built with DXVK's own build files |
| Box64 | https://github.com/ptitSeb/box64, commit `76a690cf67ccdfd45900751873d972954001b12c` |
| FFmpeg | https://github.com/FFmpeg/FFmpeg, commit `3a0867c2bfda4a4d4309ca1a8cbdc6175e67f587` |
| Mesa | https://github.com/danfromtico/mesa-switch, commit `d4a00ea0ab3f59afb967cc5d779e4263d237bd77` |
| LSFG-VK | https://git.lsfg-vk.dev/lsfg-vk-archive.git, commit `8b0da2661c6f3473a7fccc8ba643880050e71642`, plus `build-image-sources/lsfg` (a copy of the original source is there too) |
| libusbhsfs | https://github.com/ITotalJustice/libusbhsfs, commit `625269b7725a6e2a3f2724e8d45b602c1b20ead5`, plus `build-image-sources/libusbhsfs` |
| libnx | https://github.com/switchbrew/libnx, commit `146c3d1446d35546943c7b6cfcd479bc1f5e9b67` |
| Other libraries | devkitPro's Switch packages, as installed in the build image |

The build image is `ghcr.io/autorunhq/switch-dev:2026.10.01`.

```sh
git clone https://github.com/autorunhq/autorun && cd autorun
git checkout 19945cb65bf28a13173b7db3564eafbe00f47c9d
git submodule update --init
git apply /path/to/patches/y5dir-full.diff
```

Then follow Autorun's `horizon-wine/build-amd64-components.sh`, with these CMake options on: `WINE_NX_AMD64`, `WINE_NX_FEX` and `WINE_NX_SWAP_POC`. After the first full build, this rebuilds only the runtime inside the image:

```sh
ninja -C horizon-wine/build-switch-amd64 -j4 wine-nx-runtime.nro
```

The release archive is Autorun's own package (build 258) with this runtime, the modified `d3d11.dll`, `dxvk.conf` and the per-game Autorun settings in `drive_c/Yakuza4` and `drive_c/Yakuza5`, extra licence texts, and the game-fixes list removed.
