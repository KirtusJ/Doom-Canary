# Linux checks

This is a focused part of the user-requested Adversarial Claim Review.
The Linux assignment was relayed by the coordinating agent. It covers the
desktop executable, packaging and device interface. The tests below concern
identified builds and cannot establish full gameplay equivalence.

## Release package

The final Debian amd64 archive contains the executable, desktop launcher,
SVG icon, README, two credits files and copyright notice. A fresh Canary
check succeeded. Exporting the module again reproduced its ELF object.
A second Humboldt link and assembly pass produced the same executable
and archive digests. The release executable retained all 55,488 bytes
of Canary object text unchanged, as well as the entire packed asset
file. Its two Linux startup stubs occupy 57 additional bytes. Inspection
found no writable executable segment, a non-executable stack and a GNU
RELRO segment. The 195-function module comprises 181 engine functions
and 14 device-interface functions. Canary reports 134 always ending
and 61 potentially nonterminating. The external library implementations
and the startup stubs remain outside that check.

| Release artifact | SHA-256 |
| --- | --- |
| Debian archive, 67,240,128 bytes | `9d5f8fdf0ed3d90e1d3a5689414eeed891bbdf829e51ae7d1eeca04ce52c5fcf` |
| Canary desktop module | `5639194e913768d0a35b565672f61c1ece699d056282c10f750c91e57a61c4ce` |
| Canary text | `01ca543b5d2ea5006b8abb23a8a47d764fd36ea2e6e3a83f5511cb3bf774fefe` |
| Packed assets | `856665d4422e7c5cef96388c45a115e202fc7df4cea9c0ac40ce65f93673e78b` |

The build before the final renderer repair passed a Debian 13.8 guest installation
using dpkg with SDL2 2.32.4 and libc 2.41 already installed. The guest
used the desktop entry’s Exec path as UID 65534 with an Xvfb display.
The observed title was Freedoom / Doom Canary and the client area was
960 by 720 pixels. A six-record replay produced 1,537,890 bytes.
Malformed input and unavailable video returned 6 and 1 respectively.
Disabling audio preserved the successful exit. Keyboard-driven play
created a private 16,777,232-byte quicksave. Removing the package
removed the launcher and executable while retaining the user save.
These observations support installation, startup and removal in this
configuration. A physical display, real audio hardware and Wayland
remain untested.

## What would count as a failure

A valid package must install through Debian's package manager, include the
game data, open a window as an ordinary user, accept input and leave a
user save in place after package removal. A mismatched frame, truncated
save accepted as valid, runtime dependency on a source checkout or missing
desktop launcher defeats the corresponding claim. An audio device failure
must leave the remaining game usable.

## Reference run

On Linux 6.12.117 in QEMU, Debian Crispy Doom 7.0.0 ran the supplied
Freedoom 0.13.0 internal DEMO1 lumps through the benchmark path with
drawing and audio disabled. Phase 1 reached E1M6 and reported 7,117 tics.
Phase 2 reached MAP03 and reported 2,664 tics. A second run rendered the
first 140 tics of each input with SDL software rendering and the dummy
display. The timing path calls I_Error to print the result and returned
255. That is a benchmark observation, not a passing application exit.
The initial guest builder selected a non-executable data file with the
same basename as Crispy Doom, then a duplicate loader symlink. Filtering
by path and preserving regular files corrected both setup failures.

## Device and package tests

* On the preceding recording candidate, APT installed the game and
  resolved 58 dependencies from a local Debian mirror using a signed
  Debian 13.8 release and its amd64 index. Only the game was requested,
  with optional recommendations disabled. The isolated guest ran out
  of temporary root space on the first attempt. The next run used a
  larger temporary filesystem and succeeded, including launch and
  removal. The final package has identical dependency declarations.
  An ordinary desktop still needs access to the declared dependencies.

* An isolated state-counter fixture drove the save and load requests. An
  absent file, a modified payload, and a truncated file all returned the
  failure notice and retained the running counter. A valid slot restored
  its earlier value. This exercised the same slot routines before the
  later guard against F2 while a menu is open.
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

## Replay comparison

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

## Gameplay capture

[The recording inputs](movie.txt) regenerate the 1,524 keyboard records
used for the Linux capture. The guest wrote the packet stream to a new,
disposable virtual block image. Cutting the sector padding left exactly
390,624,060 bytes. The reference digest below is from the host invocation of
the repaired engine. Linux capture verification is pending.

```sh
humboldt run platform/movie.txt --output movie.u64le
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
  DOOM_CANARY_REPLAY=1 doom-canary < movie.u64le > movie.raw
```

| Capture artifact | SHA-256 |
| --- | --- |
| Linux executable | `2c003410405af866a25b1a46bc423830e568e40d5e04e3405252ae93f299d4a0` |
| Input records | `0cd195acef522b3e768dfacfb695053b9aaf49ba37d0f217d987fdeabb081336` |
| BGRA and PCM | `d4cc928b2655a09ed378c69457f29bb6b8ad15a4395367cf7d94f088907c0217` |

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
