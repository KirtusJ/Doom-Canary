# Simulation review

This is the simulation contributor's part of the focused Adversarial Claim Review commissioned by the user and assigned by the coordinating agent. The component versions and source identifiers are in [the shared catalog](../acr/components.csv). I used the retrieved personal Core 1.0 kernel, specialist specifications, the supplied WADs and reference engine source, and local execution tools. No independent reviewer or host enforcement is implied.

## Round one · historical build

The following observations describe the first build. The round-two section below supersedes the first build's pistol timing and inventory findings.

### Grounding and acceptance

The original criterion is unchanged Freedoom 0.13.0 play apart from the hidden weapon. A discrepancy on an ordinary input defeats that criterion. I inspected Crispy Doom's `info.c`, `g_game.c`, `p_spec.c`, `p_switch.c`, `p_doors.c` and `p_enemy.c` for the actor data, movement constants, special-line classes, locks and boss conditions. These are supplied software artifacts. There are no research-paper claims in this check. Publication status and correction or retraction records were not checked.

The game rows implement the movement, inventory, combat, actors and sector logic. The persistent command interface is `game_reset(a)` followed by `game_tick(a, keys)` at 35 tics per second. Health, weapons and saved data cross the boundary through the same arena used for rendering. The tests use a separate entry point and no rendering or input device.

### Adverse checks and changes

* The early sight test admitted attacks across changes of elevation. In E1M1, holding forward had left 94 HP by tic 40. The revised test interpolates sight height against portal openings. The same input retained 100 HP at tic 40.
* The original atlas had no initial sprite pointer for 197 active medium-skill actors across Phase 2. The references were paired rotation lumps for types 64, 66 and 68. After the packer fix the missing count fell to zero.
* A synthetic exit 48 units away once opened through an ordinary wall 24 units away when the exit appeared first in the WAD. The depth-ordered trace now keeps that exit shut. Removing the ordinary wall activates it.
* An adversarial movement trace found 31 teleports in MAP28 over 350 tics. The exit side of the reciprocal pad sent the player back immediately. Checking the approach side reduced this to one. The 175-tic prefix is now a regression.
* A first exploratory host probe reported two obstructed spawn positions. It had omitted the movement mode argument. I discarded that observation and moved the clearance assertions into typed Canary callers.

### Coverage and limits

The [replay guide](tests/README.md) defines the checks. The 340 map starts are a census of 68 packaged levels at five skills for the stated 24-tic predicate. They do not measure the probability of a successful playthrough. Additional controls use prepared maps and direct state changes. The repeated runs share the same rows and packed data.

A separate host-side stress trace ran 350 tics per map at skill 3. It used forward running for the first 62 tics of each 100-tic period, then forward and strafe right, left turns at phases 56–64, use every 31 tics, and fire at phases 10–44 modulo 60. Across 23,800 tics there were 6,712 non-teleport movements and three teleports. An integer orientation check found zero strict center-segment crossings of one-sided or player-blocking linedefs. The test excludes tangencies and stationary tics. It cannot establish full collision correctness.

**Original parity finding — refuted in scope.** The reference keeps distinct thinker and weapon state graphs and attack timing. This build uses a shared monster decision loop and simplified weapon timing, including immediate pistol damage on the first press. The reference `S_PISTOL1` state lasts four tics before `A_FirePistol`. Other differences include the random sequence, floor and stair targets, enemy-specific actions, pickup accounting, camera movement and projectile effects. No complete campaign, multiplayer or demo-compatibility claim follows.

**Proof scope.** Lean and Splendida cover the named abstract transitions and arithmetic. Canary independently checked the emitted regression module. A mismatched Splendida cross-product certificate was rejected for binding, and the deliberately narrow determinant claim was refuted. The deterministic gameplay generator makes no security claim. SHA-256 fingerprints in the replay record identify the tested bytes without authenticating their publisher.


### Replay record

On 28 December 2026 UTC the x86-64 Linux test executable built from the five game files, the angle and map engine rows, and the two test files returned status 0 in a QEMU Debian 6.12.117+deb13-amd64 guest. The linked test module used Humboldt's game linker and the 64 MiB packed assets. The Linux entry returns immediately on the first failure. Its zero return covers 340 level and skill combinations and the eight additional cases below. The individual results were also read back through a separate calling-convention adapter on the host.

```text
qa_unlock 0       qa_collision 0     qa_lock 0        qa_hidden 0
qa_combat 0       qa_pad 0           qa_progress 16 0 qa_progress 25 0
qa_map 1 68 of 68
qa_map 2 68 of 68
qa_map 3 68 of 68
qa_map 4 68 of 68
qa_map 5 68 of 68

CANARY REGRESSION STATUS 0
DONE 0

Lean 4.24.0 Deluge.lean                 exit 0
Splendida slots, charge, cross-low,
cross-high                              PROVED, each exit 0
Splendida cross-narrow                  REFUTED, exit 2
Splendida cross-high with cross-low     REJECTED Binding, exit 1
Canary check of test module             accepted, exit 0

SHA-256
packed assets   856665d4422e7c5cef96388c45a115e202fc7df4cea9c0ac40ce65f93673e78b
QA module       dc1d24ed806f885f2c3f7d7b74413eb7e3ff5a292b849e8117eb3aca193504f7
QA executable   b12033a0e8e127c0dd835b38acac52ee0753d8dee09d4c6b5565ded04e282e30
```

The pistol counterexample used a stationary player at the origin, facing east, and an unshielded type 3004 at (100, 0) in a single unobstructed sector. With key mask 64 for one tic, target health changed from 20 to 10 and bullet count from 50 to 49. This is a host execution of the candidate compared with the supplied reference state definitions. It is separate from the Linux regression predicates.


## Round two · 28 December 2026 UTC

The user extended the hackathon and the coordinating agent relayed the simulation assignment. The original parity criterion remains in force. These findings refer to the tested engine below. The reference now includes instrumented Linux execution of the supplied Crispy 7.2.0 source by the Linux contributor, using the supplied levels on medium skill. The traces sample the player immediately after P_Ticker.

### Combat

The first version debited a pistol bullet immediately. The current rows use a 90-unit remaining lift at spawn, six units per tic. Attack may start on tic 15 and the pistol discharges four tics later. A held trigger refires at 14-tic intervals. The shot survives a release during the wind-up. The table in [sim3.rows](sim3.rows) also separates firing actions, recoil frames, flashes and refire points for the other standard weapons. The custom water weapon keeps its own pressure and firing rules.

| Reference input | Samples | Observed debit tics in both engines |
| --- | ---: | --- |
| E1M1 hold through tic 50 | 55 | 19, 33, 47 |
| E1M1 tap on tic 1 | 41 | None |
| E1M1 tap on tic 17 | 37 | 21 |
| E1M1 tap on tic 26 | 46 | 30 |
| E1M1 hold through tic 140 | 152 | 19, 33, 47, 61, 75, 89, 103, 117, 131 |
| MAP01 hold through tic 140 | 152 | 19, 33, 47, 61, 75, 89, 103, 117, 131 |

The candidate matched bullet count at every one of 483 observations. These cases overlap and do not estimate a population error rate. The ready-state tap and hold checks for nine stock weapons test against the supplied state durations. Only the pistol comparison above uses matching dynamic reference traces.

Enemy changes include separate attack wind-ups, multi-shot barrages, per-pellet spread and damage, and class-specific melee damage. Dropped clips award half a normal pickup. The item counter follows the counted pickup set and lost souls do not increment kills. Stair triggers follow adjoining floors of the same material. Remaining differences include actor decisions, projectile behavior, switch and stair details, movement rounding, random-number order and some weapon transitions. These tests do not certify exact enemy or map behavior.

### Campaign

The initial 543-case direct campaign check found nine failures. All concerned the return from E4M9. The reference selects level 2 in zero-based episode numbering, E4M3. The original control code returned to E4M4. The integration contributor corrected the global destination index to 29.

On the revised engine, the host adapter exercised 340 normal map/skill pairs, 30 secret exit/skill pairs, and direct activation of all 173 authored exit lines on medium. All 543 transitions passed. The intermission was advanced with two confirm inputs. Of these cases, 509 loaded a destination with health, armor, armor class, ammo, backpack, current weapon, weapon ownership and pressure retained. Keys, timed effects and level counters reset. The remaining 34 returned to the title. [Campaign.rows](tests/Campaign.rows) also exercises the 370 route/skill pairs on Linux. These are state transitions, not completed playthroughs.

### Remaining counterexample

Under the same forward/strafe input, the host adapter compared both integer coordinates with the mathematical floor of the reference 16.16 coordinates. The E1M1 walk matched all 105 samples. The E1M1 run diverged at tic 53 and differed on 49 of 105 samples. E1M1 strafe differed on one of 70 samples, tic 32. MAP01 walk differed on 67 of 105 samples beginning at tic 39. MAP01 run differed on 84 of 105 samples beginning at tic 21. MAP01 strafe matched all 70 samples. For example, MAP01 walk tic 39 produced (54, −192) where the reference gave (55, −192). The unchanged-game claim is therefore still refuted in scope.

### Execution record

Canary accepted both test modules. Each linked test ELF returned status zero in a QEMU Linux 6.12.117+deb13-amd64 guest. The first exercised 374 cases, counting 340 map starts, the original eight controls, six pistol inputs, 18 ready-state schedules and two new ledger and stair cases. The second exercised the 370 campaign cases. They share the game rows and data.

Lean 4.24.0 checked [Pistol.lean](proofs/Pistol.lean), including the first shot, period, held-input bounds, taps and frame array bound. Splendida checked the tenth trigger lower bound of 141 and the frame upper bound of 703. Its counterexample to the stronger trigger bound of 142 is zero-based attack index 9 at tic 141. These are model-level checks and assume uninterrupted, sufficiently supplied fire for the repeated-shot formulas.

```text
SHA-256
engine module       ed62f6b30de43a333608cd4ce49496b018bd5d14d773297b2bc98b1aa8fc605e
packed assets       7d58a4263377b7c261ed234978d47f5e78ce77fb60a9b488ff67022c77d3795f
regression module   3e7b3b47fed82ede82b13de87a35cf850594fc98055c46e8af4844806f5493bb
campaign module     5b5220ad6f90fb6e9bbf5e82687c8ebbe307a2b19bb637528e5a5bcd41f1b91b
regression ELF      2955777f7440352abafde381919a75fa553244cc740ce4966337d1dc60c9a52f
campaign ELF        5c66f74d49ea086073979cdf6f12e9b274985638735164be04d9e51bc2a58f45
```

