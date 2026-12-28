# Round Two · Linux 0.2.0

**Exact gameplay parity remains refuted.** The same 598 movement, fire and use inputs reached the exit of MAP01 in Canary. On the supplied Crispy Doom 7.2.0 build, the first observed difference came at level tic 41. Canary had moved to x = 17 and Crispy to x = 16. Both reported y = −192, 100 health and 48 bullets. By tic 598 the two players were in different rooms. This separates successful campaign progression from deterministic compatibility.

## Core and scope

The [original field record](field.md) and [component inventory](components.csv) carry over. Round Two kept the same two collaborators, tools and user-supplied ZIPs. The specific challenge was exact gameplay against Crispy and actual campaign progression. The comparison starts from Deluge-Linux-0.1.0 in Lattice. The Round-Two-start lock and five Kanban cards separate this work from the [previous review](release.md). GitHub holds the delivery copy.

The focused ACR review tests three claims in order. Can the normal controls finish a level? Do measured attack and campaign transitions agree with the reference? Is there a counterexample to generalizing that agreement? G1 uses the supplied source, IWAD contents and original baseline. G5 uses the controls below. G6 checks the delivery against those results. The scope is a technical self-review with shared tooling.

## Engineering and QA

* [Weapon states](../game/sim3.rows) now separate the raise, wind-up, firing, flash, recovery, refire and deferred weapon change. [First-person rendering](../engine/32-guns.rows) reads the simulation frame and flash indices. Picking up ammunition no longer increases the intermission item count. Lost souls no longer add to the kill tally.
* The [campaign recording](../demo/README.md) runs from the title with ordinary controls. It selects Phase Two and skill 1. The original center-point floor test fell into a narrow trench at y = −706, leaving the player at height −480. Corner support held the player at −96 in the corrected run. Use activated the switch at (227, −648) on input 700. The intermission displayed 9% kills, 15% items, 0% secrets and 0:17 against a par of 0:30. MAP02 opened at input 906 with 78 health and 33 bullets retained. The Soaker unlocked at input 979. No states were inserted.
* The [control flow](../engine/80-control.rows) now returns E4M9 to E4M3. The old E4M4 destination caused nine failures in the direct branch suite. After correction, all 543 cases passed across 340 normal map and skill pairs, 30 secret combinations and 173 authored exit lines. The suite checks 509 destination loads and 34 endings. Forcing the exit condition or activating a line directly isolates routing. It does not demonstrate that a player can reach every exit.
* The [Linux regression](../game/tests) exercises gameplay cases separately from the normal input recording. The 0.2.0 single save uses quick2.dcs and leaves the first build’s quick.dcs untouched. The release uses the Linux amd64 architecture and declares SDL2 and libc dependencies.

## Science and statistics

The discriminating prediction was equality on every observed tic. Across 16 controlled traces, 878 of 2,175 observations differed in version 0.1.0. In 0.2.0 the count fell to 463, with full agreement on the selected fields in ten traces. [Reference observations](../platform/reference.csv) and the [comparison](../platform/REGRESSION.md) give the scope. Neighboring tics and repeated actions share state. These counts describe these traces only. A matched sample cannot establish exact speeds, enemy logic, or the probability of completing a level.

All 483 pistol ammunition observations matched across six hold and tap traces. Held fire from spawn first consumed rounds on tics 19, 33 and 47. An isolated first-tic tap spent nothing. A tap on tic 26 spent a bullet on tic 30. In contrast, on MAP01 the walk diverged on tic 39, and the run on tic 21. A positional difference can change subsequent collisions, enemy attacks and pickup order. The longer campaign comparison is an additional test outside the 16-trace count.

## Mathematics and cryptography

[Lean](../game/proofs/Pistol.lean) derives discharge tic 19 + 14n for an uninterrupted hold with sufficient ammunition in the model. Splendida checks the lower bound at shot index nine and the packed frame bound. An intentionally stronger inequality fails. The modeled clock and bounds have manual correspondence to the Canary implementation. The proof scope excludes collision, rendering and damage outcomes.

SHA-256 is used for byte identity. The [ELF and package audit](elf-0.2.0.json) checks the accepted machine code, packaged assets and executable permissions. A repeated Humboldt link and packaging pass produced the same archive. The Debian package hash is 0c3c11c915ab713037b9b65509786aaddda7a7327fba3a5ed228af96d7c94982. The MP4 contains 1,235 frames and decoded fully. Its digest is 7c2781636135b86d4db1bff2e3bd615bbcda4fa09fa6c177df68fdb423175a7c. These checks do not authenticate the publisher.

## Open issues

The floor support patch samples four corners. Crispy uses a more general bounding-box and line-opening calculation. Sub-unit movement, obstruction handling, aiming, random numbers, actor states, some sector actions, the intermission and episode endings still need work. The first build’s scope limits for music, menus, mods, demos and multiplayer remain. See the [project README](../README.md).

## Final delivery checks

The Linux guest ran 374 simulation cases and 370 campaign cases. The latter are also covered by the larger direct transition suite, so the counts overlap. A fresh install of the exact Debian archive opened a 960 × 720 window under an unprivileged account. The normal and missing-audio launches exited successfully. The invalid-display and short-input controls failed as expected. Removal preserved the local save.

The 149,820 bytes of assembled engine source matched the source used for the desktop executable. The game loaded the same input tape in the Linux guest as in the host test harness. All 1,235 framebuffer and audio records matched byte for byte, including the MAP01 exit, intermission and MAP02 start. The MP4 uses these records at 35 Hz with nearest-neighbor scaling and a 4:3 display aspect ratio.

The [five-skill replay](skill-replay.csv) varies only the two skill-selection presses at records 78 and 90. The identical driving inputs reached MAP02 on skills 1 and 2 with 78 and 51 health respectively. On skill 3 the player missed the turn, and on skills 4 and 5 the player had died by record 600. Those failures measure a fixed strategy under different enemy populations and damage rules. They do not show that those maps are impossible.

## Medium difficulty and the hidden weapon

I retested the failed medium run by changing the timing of the westward turn. The [medium tape](../demo/medium.tape) removes records 450 through 479 of the original movement sequence and chooses skill 3 in the menu. The player reached the exit on record 670. MAP02 began on record 876 with 72 health and 31 bullets.

A [second medium route](../demo/medium-soaker.tape) enters the secret immediately after the menu, then shortens the same southbound run by 32 tics. The player finished MAP01 on record 698 with weapon 9 and three pressure units. MAP02 began on record 904 with the same weapon and pressure, 70 health, two armor points and 55 bullets. These two extra runs used the normal boot and tick functions of the standalone Linux object through the host adapter. The longer skill 1 movie received the separate Linux guest byte comparison. Attempts on skills 4 and 5 did not reach the exit during the timebox.

The [Linux installation report](../platform/QA.md) also covers a successful in-place upgrade from 0.1.0 and preservation of the old save file.
