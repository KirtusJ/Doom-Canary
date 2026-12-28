# Linux checks for 0.2.0

This Adversarial Claim Review covers the desktop executable, packaging and
device interface. The tests below concern identified builds and cannot
establish full gameplay equivalence.

## Release package

The final Debian amd64 archive contains the executable, desktop launcher,
SVG icon, README, two credits files and copyright notice. A fresh Canary
check succeeded. Exporting the module again reproduced its ELF object.
A second Humboldt link and assembly pass produced the same executable
and archive digests. The release executable retained all 61,440 bytes
of Canary object text unchanged, as well as the entire packed asset
file. Its two Linux startup stubs occupy 57 additional bytes. Inspection
found no writable executable segment, a non-executable stack and a GNU
RELRO segment. The 209-function module comprises 195 engine functions
and 14 device-interface functions. Canary reports 145 always ending
and 64 potentially nonterminating. The external library implementations
and the startup stubs remain outside that check.

| Release artifact | SHA-256 |
| --- | --- |
| Debian archive, 67,244,224 bytes | `0c3c11c915ab713037b9b65509786aaddda7a7327fba3a5ed228af96d7c94982` |
| Canary desktop module | `1fa7af3ef946150c4edbb8c8ffb2d17181cc32c92ec2d50682f7aba79a13b531` |
| Canary text | `d70e63b99df0eb1fe97063332497f9e943b9a1d9db605168cec42bbd9968f3b4` |
| Packed assets | `7d58a4263377b7c261ed234978d47f5e78ce77fb60a9b488ff67022c77d3795f` |

The exact archive above passed a fresh Debian 13.8 guest installation
using dpkg with SDL2 2.32.4 and libc 2.41 already installed. The guest
used the desktop entry’s Exec path as UID 65534 with an Xvfb display.
The observed title was Freedoom / Doom Canary and the client area was
960 by 720 pixels. A six-record replay produced 1,537,890 bytes.
Malformed input and unavailable video returned 6 and 1 respectively.
Disabling audio preserved the successful exit. Keyboard-driven play
created a private 16,777,232-byte quick2.dcs save. Removing the package
removed the launcher and executable while retaining the user save.
These observations support installation, startup and removal in this
configuration. A physical display, real audio hardware and Wayland
remain untested.

A second Debian 13.8 guest installed the archived 0.1.0 package and
then upgraded in place to 0.2.0 with dpkg. Both archive hashes matched
[SHA256SUMS](../dist/SHA256SUMS). Each installed executable opened
through the desktop entry's path as UID 65534 using SDL's dummy drivers
and returned 1,537,890 bytes for six idle tics. A sentinel placed at
the old save path survived the upgrade and subsequent package removal.
The upgrade check did not attempt to migrate the old game state.

## What would count as a failure

A valid package must install through Debian's package manager, include the
game data, open a window as an ordinary user, accept input and leave a
user save in place after package removal. A mismatched frame, truncated
save accepted as valid, runtime dependency on a source checkout or missing
desktop launcher defeats the corresponding claim. An audio device failure
must leave the remaining game usable.

## Direct gameplay comparison

[Reference traces and comparison](REGRESSION.md) cover the eight internal
demos in two versions of Crispy Doom and 16 controlled movement and weapon
cases in the supplied source build compared with Canary 0.1.0 and 0.2.0.

## Save slot checks

A state-counter fixture using the release platform code ran inside QEMU.
The isolated quick2.dcs slot restored its earlier value, left a sentinel in
quick.dcs intact, and rejected a missing file, version 1 header, modified
payload and truncated file. Each failed load left the running counter intact.

## Earlier integration checks

The following observations concern the 0.1.0 development cycle. The
dependency declarations are unchanged in 0.2.0.

* On the preceding recording candidate, APT installed the game and
  resolved 58 dependencies from a local Debian mirror using a signed
  Debian 13.8 release and its amd64 index. Only the game was requested,
  with optional recommendations disabled. The isolated guest ran out
  of temporary root space on the first attempt. The next run used a
  larger temporary filesystem and succeeded, including launch and
  removal. The final package has identical dependency declarations.
  An ordinary desktop still needs access to the declared dependencies.

* The first playable build was installed in Debian 13.8 slim under QEMU.
  An unprivileged account launched the desktop entry's executable in Xvfb.
  The observed window was 960 by 720. Keyboard events exercised the F2
  path and produced a mode 0600, 16,777,232-byte slot under XDG_DATA_HOME.
  Removing the package removed the app and preserved the save. Slim's
  default documentation filter excluded README and credits, while keeping
  copyright. The later test explicitly included the documentation path.
* An X11 session with the intermediate build received four Return presses,
  then Up, Up, Down, Down, Left, Right, Left, Right, Space and Control.
  Holding Control produced a visible water jet and a 68 ammo reading in
  the captured 960 by 720 Xvfb framebuffer. The compressed guest capture
  and the host copy had the same SHA-256 digest.
* A malformed four-byte replay record returned 6 and an invalid SDL video
  driver returned 1. An unavailable audio driver returned 0 on the same
  complete tape as the functional dummy audio driver, with identical
  source pixels and PCM. No physical audio device was measured.

## Earlier replay comparison

The following reproduces the 96-tic sequence. It enters the game, performs
the hidden sequence, then moves and fires. The prerecorded input is 768
bytes. Its SHA-256 is
`36575a31816796640ddc1979d425fb6b151ea757acb28eca3546ff96ed723494`.

```sh
humboldt run platform/tape.txt --output sequence.u64le
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
  DOOM_CANARY_REPLAY=1 doom-canary < sequence.u64le > frames.bin
wc -c frames.bin
sha256sum frames.bin
```

On the intermediate menu-and-effects build, the 24,606,240-byte result
matched the independent host invocation of the same Canary engine byte
for byte using Linux cmp. Both use the same engine and packed assets.
This detects integration disagreement, not defects shared by the engine.
The engine harness observed weapon slot 9 after input record 27.

| Intermediate artifact | SHA-256 |
| --- | --- |
| Linux executable | `4d6cb7134f0b554774986ecd760cef6ead23f9543d311755019568a210928388` |
| Packed assets | `21fd326f3ccc55d7afe43f87af1bbcba415de23dad8e0175f55febe5acc7ee59` |
| BGRA and PCM | `c5d26d8d6500289f8d94e6e5bc2dcac37d68b5df1102a33e302711c7ccb79a63` |

The renderer's source buffer omits window-manager and device processing.
These checks do not certify the upstream engine's behavior, real-time
throughput on hardware, audio fidelity or support for every compositor.
The Canary checker reports that some functions may never end. No global
termination proof is claimed.

## Gameplay capture for 0.2.0

[The recording inputs](movie.txt) regenerate the 1,235 keyboard records
used for the Linux capture. The guest wrote the packet stream to a new,
disposable virtual block image. Cutting the sector padding left exactly
316,549,025 bytes. The SHA-256 digest matched host invocations of both the
desktop module and the standalone engine. Later source edits may change
this digest.

The 35.29-second capture contained 911 distinct source images by SHA-256.
Of 389,025 unsigned PCM samples, 168 reached either endpoint of the
available range. There was a non-silent signal on 1,230 of 1,235 tics.
These measurements describe the captured stream before MP4 encoding.

```sh
humboldt run platform/movie.txt --output movie.u64le
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
  DOOM_CANARY_REPLAY=1 doom-canary < movie.u64le > movie.raw
```

| Capture artifact | SHA-256 |
| --- | --- |
| Linux executable | `b326478c822253fb603eb77b4d09e76914d80734c7186859ab151ac56f609263` |
| Input records | `2f0e79f832fb1f358e30acc10a9e04166831151d14733783d948a022d9dba1d4` |
| BGRA and PCM | `d5c5ff51e1936adb5e6d5662b9376b2a5b2f3654f01befa56e1594e70bee6ebd` |

## Review basis

The Linux subtask used the focused grounding, checking and release gates
from ACR Core 1.0 and the engineering and quality-assurance checks for
interfaces, adverse controls and scope. Delivery was tool-assisted, with
external sources inspected and tests executed. Code and logs were
inspectable, while the desktop test measured external behavior.
The reference packet used these specification digests.

| Component | SHA-256 |
| --- | --- |
| acr.core 1.0 | `39efd83b4122545455124f20420f212590a06064f391b259e93ea968449e6b7f` |
| acr.engineering 1.0 | `da418ac28d1632755d91f1f7749c4afc90aaa39f54d33be6c9df84d29ee68e6c` |
| acr.quality_assurance 1.0 | `a039818b002cc014dff23e297211692296c7f534f5503f319fdd293af9864f8c` |
