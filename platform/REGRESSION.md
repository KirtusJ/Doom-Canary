# Direct gameplay regression

The Linux guest ran the supplied Freedoom 0.13.0 files in two reference
engines. Debian Crispy Doom 7.0.0 provided an unmodified timedemo run.
A separate build of the supplied Crispy Doom 7.2.0 source printed player
zero's state after each P_Ticker during demo playback. It used Zig 0.13
targeting x86_64-linux-gnu, SDL2, no network or mixer, and a read-only
trace in G_Ticker. To build without the mixer, the test copy of i_sound.c included SDL
and string headers explicitly. These engines were test references only.

| Reference material | SHA-256 |
| --- | --- |
| Phase 1 WAD | `7323bcc168c5a45ff10749b339960e98314740a734c30d4b9f3337001f9e703d` |
| Phase 2 WAD | `a8772e088847032510d97ba2312406a6998f21cbab44d4ff10696faa9c0ecd4b` |
| Debian reference executable | `96b2296a835567d31042924ab1cdaa246967400c9c18f0954b1991cc5bbc32dd` |
| Supplied Crispy Doom ZIP | `6eb0bad2037fed0ab890097123b58d6e896e9bd23efd78c70650047ecde73e64` |
| Instrumented test executable | `8bd81126cae418ab9ddcdd1fe8768be99a1236123e8b58b5c679edfba08c45d6` |

## Internal demonstrations

Both versions reported the following tic counts in QEMU. The last four
columns come from the final player observation in the instrumented build.
These are samples at the end of a recording. They do not indicate a
completed level. The benchmark shutdown printed elapsed time and returned
255. No benchmark wall-clock times enter the comparison.

| Phase | Lump | Map | Tics | HP | Kills | Items | Secrets |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | DEMO1 | E1M6 | 7,117 | 0 | 86 | 18 | 0 |
| 1 | DEMO2 | E2M4 | 7,089 | 0 | 40 | 0 | 0 |
| 1 | DEMO3 | E3M9 | 6,042 | 82 | 28 | 22 | 0 |
| 1 | DEMO4 | E4M6 | 3,136 | 100 | 32 | 13 | 1 |
| 2 | DEMO1 | MAP03 | 2,664 | 0 | 33 | 22 | 0 |
| 2 | DEMO2 | MAP10 | 5,444 | 90 | 15 | 6 | 1 |
| 2 | DEMO3 | MAP22 | 2,743 | 0 | 28 | 3 | 0 |
| 2 | DEMO4 | MAP23 | 4,662 | 0 | 14 | 1 | 0 |

## Recreating the controls

Each case starts afresh on E1M1 or MAP01, skill three. In the original
engine use a vanilla LMP with the following 13 decimal header bytes,
four bytes per tic and a final 0x80.

    109 2 1 1 0 0 0 0 0 1 0 0 0

The four command bytes encode forward, sideways, turn and buttons.
W = (25,0,0,0), R = (50,0,0,0), S = (0,24,0,0), F = (0,0,0,1),
U = (0,0,0,2), WF = (25,0,0,1), I = (0,0,0,0). Counts below are
tics at 35 Hz. Run with -iwad freedoom1.wad or freedoom2.wad and
-nosound -nodraw -timedemo case.lmp -window -nomouse.

| Case | Commands in order | Maps |
| --- | --- | --- |
| walk | W70 I35 | both |
| run | R70 I35 | both |
| strafe | S35 I35 | both |
| pistol | F140 I12 | both |
| spawn | I350 | both |
| corridor | W70 U1 I40 WF105 | both |
| held | F50 I5 | E1M1 |
| tap25 | I25 F1 I20 | E1M1 |
| early | F1 I40 | E1M1 |
| tap16 | I16 F1 I20 | E1M1 |

[Reference observations](reference.csv) encode the controlled traces as
runs of identical values. Each run includes its one-based final tic and
length. Internal demo rows contain one endpoint only, with the total
sample count. Coordinates are floored to integer map units. The other
five values are health, bullets, kills, items and secrets. Pistol ammo
first fell on tic 19 with continuous attack from spawn, then every 14
tics. An early one-tic tap on tic 1 spent no ammo. Taps on tics 17 and
26 spent one bullet four tics later.

## Comparison with Canary

A host adapter invoked the checked desktop module's Linux machine code
directly. It reset the arena, called start_level with map index 0 or
36 and skill 3, then called game_tick once per command using the matching
input bits. W = 1, R = 257, S = 32, F = 64, U = 128 and WF = 65.
A tic counts as different if any of the seven values above differs.
The separate turn probe was excluded because the vanilla short-turn
encoding quantizes angles differently from the arrow keys.

Of 2,175 observations, 878 differed in 0.1.0 and 463 differed in
0.2.0. Ten of the sixteen new traces match on all seven values. These cases were selected to probe specific behavior and include
overlapping input prefixes. They are neither independent samples nor an
estimate of whole-game accuracy. Even a full match here says nothing
about sub-unit movement, rendering, sound or unobserved state.

| Map | Case | Tics | 0.1.0 differing | 0.2.0 differing | First difference in 0.2.0 |
| --- | --- | ---: | ---: | ---: | ---: |
| E1M1 | walk | 105 | 0 | 0 | – |
| E1M1 | run | 105 | 49 | 49 | 53 |
| E1M1 | strafe | 70 | 1 | 1 | 32 |
| E1M1 | pistol | 152 | 152 | 0 | – |
| E1M1 | spawn | 350 | 0 | 0 | – |
| E1M1 | corridor | 216 | 93 | 86 | 106 |
| MAP01 | walk | 105 | 67 | 67 | 39 |
| MAP01 | run | 105 | 84 | 84 | 21 |
| MAP01 | strafe | 70 | 0 | 0 | – |
| MAP01 | pistol | 152 | 152 | 0 | – |
| MAP01 | spawn | 350 | 0 | 0 | – |
| MAP01 | corridor | 216 | 176 | 176 | 39 |
| E1M1 | held | 55 | 55 | 0 | – |
| E1M1 | tap25 | 46 | 4 | 0 | – |
| E1M1 | early | 41 | 41 | 0 | – |
| E1M1 | tap16 | 37 | 4 | 0 | – |

## The recorded MAP01 route

The Linux recording uses the first skill setting. Records 103 through
700 of [its keyboard samples](movie.txt) drove 598 consecutive MAP01
tics. A longtics LMP replayed the same commands on the supplied Crispy
Doom 7.2.0 source build in QEMU. All 598 commands observed inside the
reference engine matched the generated commands, including turn angle.
The comparison used the 0.2.0 desktop module on the host through boot
and tick, including the initial menu inputs. Its full pixel and audio
stream digest is reported in [the Linux checks](QA.md).

The [per-tic comparison](map01.csv) shows the first disagreement on
level tic 41, input record 143. The integer x coordinate is one map
unit higher in Canary. The first item-count difference follows at tic
123, y at 124, health at 126, kills at 353 and bullets at 354. Neither
replay finds a secret.

| Level tic | Crispy x, y | Canary x, y | Crispy HP | Canary HP |
| ---: | --- | --- | ---: | ---: |
| 1 | -192, -192 | -192, -192 | 100 | 100 |
| 40 | 2, -192 | 2, -192 | 100 | 100 |
| 41 | 16, -192 | 17, -192 | 100 | 100 |
| 42 | 30, -192 | 32, -192 | 100 | 100 |
| 81 | 687, -192 | 662, -192 | 100 | 100 |
| 100 | 701, -192 | 702, -192 | 100 | 100 |
| 160 | 1199, 60 | 1122, 181 | 100 | 89 |
| 260 | 1199, -239 | 1803, -206 | 96 | 89 |
| 360 | 1168, -272 | 1951, -489 | 92 | 83 |
| 598 | 995, 185 | 227, -648 | 79 | 78 |

At the last command, Canary opens the intermission with 33 bullets,
one kill and five items. At that sample the reference still observes
a player on MAP01 with 23 bullets, no kills and eight items. The Canary
recording enters MAP02 on record 906. This route demonstrates progression
in Canary and does not establish compatibility with Crispy Doom demos.

To reproduce the command stream, use the header above with version 111
and skill byte 0. For every recorded mask in map01.csv, encode one signed
byte each for forward and sideways, a signed little-endian 16-bit angle,
and one button byte. Append 0x80. All moving commands here use run.
The mask value 1 gives forward 50, 16 gives sideways −40, 32 gives
sideways 40, 64 gives attack button 1 and 128 gives use button 2.
The right turn mask 8 gives −320 for the first five consecutive tics
and −1280 thereafter. Other fields are zero.

The 3,004-byte LMP has SHA-256
`d803637210b219940cd8f517f92a632cd1606d7d918d42caa3ed1805ab6b739b`.
