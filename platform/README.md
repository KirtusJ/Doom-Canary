# Linux desktop interface

The game and its Linux-side event loop are Canary rows. The engine exports
`boot` and `tick`. The checked `desktop_entry` function in [linux.txt](linux.txt)
supplies a 16 MiB zero-initialized arena and the packed assets. Control
passes to SDL2 and libc through typed Canary doors. The libraries, loader
and assumptions about their ABI are outside the Canary proof.

[link.txt](link.txt) is a Humboldt linker for one ELF64 shape. It copies the
accepted x86-64 text section unchanged, resolves the entry symbol and builds
the Linux program headers, dynamic imports and relocations. Fixed ABI entry
bytes in Humboldt data transfer control to libc and then to `desktop_entry`. These
two entry stubs contain no game logic. The linker uses a non-executable
stack and distinct writable and executable segments. The import addresses
lie in the GNU RELRO segment. The executable uses a fixed image base.

## Build from the project root

Start with the assembled `engine.txt`, `assets.bin` and source documentation.
Use Canary 0.2.0-alpha with rows and doors, and Humboldt 0.6.0. The generated
application needs only the Linux x86-64 dynamic loader, libc and SDL2 2.0.18
or newer. No compiler or game data download runs during installation or play.

```sh
canary make engine.txt platform/linux.txt -o desktop.canary
canary check desktop.canary
canary object desktop.canary -o desktop.o
humboldt run platform/link.txt desktop.o assets.bin platform/linux.txt --output doom-canary
humboldt run packaging/deb.txt doom-canary --read . --output doom-canary_0.2.0_amd64.deb
```

The Debian assembler is Humboldt. It writes an ar archive with uncompressed
ustar members, deterministic owner, timestamps and modes. The package installs
the executable at `/usr/bin/doom-canary`, a desktop application entry, a
scalable icon, the project readme, license and asset credits. Its only package
dependencies are `libc6` and `libsdl2-2.0-0` with their normal dependencies.
There are no maintainer scripts.

## Frame and input contract

One tic advances 1/35 second. The first 256,000 bytes are 320 by 200 BGRA.
SDL presents that image at a 4:3 display aspect ratio, initially 960 by 720.
The next 315 bytes are unsigned 8-bit mono samples at 11,025 Hz. Audio device
failure leaves video and input running. F11 toggles fullscreen, F12 toggles
relative mouse mode and F10 exits. Mouse motion maps to discrete turns.

Bits 0–8 mean forward, back, left turn, right turn, left strafe, right strafe,
fire, use and run. Bits 9–17 select weapon slots 1–9. Bits 18–20 are automap,
menu and accept. A held alias survives release of the corresponding other key.
Short taps are latched for at least one tic.

F2 saves and F3 restores the game arena. A menu can request the same by
writing 1 or 2 to word 66097. Word 66098 reports saved, loaded or failed as
1, 2 or 3. Word 66099 equal to 1 requests a clean exit. The save file is
`$XDG_DATA_HOME/doom-canary/quick2.dcs`, typically
`~/.local/share/doom-canary/quick2.dcs`. The version 2 slot leaves old `quick.dcs`
files untouched. A save is written privately to a
temporary file and renamed after a successful close. Loading checks length,
version and a noncryptographic checksum in separate memory before copying
the restored state. Use only saves from this build and user account.
A filesystem or power failure may still lose the latest save.

## Replaying Linux checks

Set `DOOM_CANARY_REPLAY` only during a replay. Each input record is one
little-endian unsigned 64-bit key mask. Each output record is the 256,000
source pixel bytes followed by the 315 PCM bytes. Normal EOF is success.
A short record, unusable display and failed output are errors. This tests
the real game, SDL updates and source buffer, excluding desktop compositor
output. The Linux desktop path uses the same functions and wall-clock pacing.

```sh
export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software
head -c 48 /dev/zero | DOOM_CANARY_REPLAY=1 doom-canary > six-tics.bin
wc -c six-tics.bin  # expected 1537890
```
