# Simulation review

This is the simulation contributor's part of the focused Adversarial Claim Review commissioned by the user and assigned by the coordinating agent. The component versions and source identifiers are in [the shared catalog](../acr/components.csv). I used the retrieved personal Core 1.0 kernel, specialist specifications, the supplied WADs and reference engine source, and local execution tools. No independent reviewer or host enforcement is implied.

## Grounding and acceptance

The original criterion is unchanged Freedoom 0.13.0 play apart from the hidden weapon. A discrepancy on an ordinary input defeats that criterion. I inspected Crispy Doom's `info.c`, `g_game.c`, `p_spec.c`, `p_switch.c`, `p_doors.c` and `p_enemy.c` for the actor data, movement constants, special-line classes, locks and boss conditions. These are supplied software artifacts. There are no research-paper claims in this check. Publication status and correction or retraction records were not checked.

The game rows implement the movement, inventory, combat, actors and sector logic. The persistent command interface is `game_reset(a)` followed by `game_tick(a, keys)` at 35 tics per second. Health, weapons and saved data cross the boundary through the same arena used for rendering. The tests use a separate entry point and no rendering or input device.

## Adverse checks and changes

* The early sight test admitted attacks across changes of elevation. In E1M1, holding forward had left 94 HP by tic 40. The revised test interpolates sight height against portal openings. The same input retained 100 HP at tic 40.
* The original atlas had no initial sprite pointer for 197 active medium-skill actors across Phase 2. The references were paired rotation lumps for types 64, 66 and 68. After the packer fix the missing count fell to zero.
* A synthetic exit 48 units away once opened through an ordinary wall 24 units away when the exit appeared first in the WAD. The depth-ordered trace now keeps that exit shut. Removing the ordinary wall activates it.
* An adversarial movement trace found 31 teleports in MAP28 over 350 tics. The exit side of the reciprocal pad sent the player back immediately. Checking the approach side reduced this to one. The 175-tic prefix is now a regression.
* A first exploratory host probe reported two obstructed spawn positions. It had omitted the movement mode argument. I discarded that observation and moved the clearance assertions into typed Canary callers.

## Coverage and limits

The [replay guide](tests/README.md) defines the checks. The 340 map starts are a census of 68 packaged levels at five skills for the stated 24-tic predicate. They do not measure the probability of a successful playthrough. Additional controls use prepared maps and direct state changes. The repeated runs share the same rows and packed data.

A separate host-side stress trace ran 350 tics per map at skill 3. It used forward running for the first 62 tics of each 100-tic period, then forward and strafe right, left turns at phases 56–64, use every 31 tics, and fire at phases 10–44 modulo 60. Across 23,800 tics there were 6,712 non-teleport movements and three teleports. An integer orientation check found zero strict center-segment crossings of one-sided or player-blocking linedefs. The test excludes tangencies and stationary tics. It cannot establish full collision correctness.

**Original parity finding — refuted in scope.** The reference keeps distinct thinker and weapon state graphs and attack timing. This build uses a shared monster decision loop and simplified weapon timing, including immediate pistol damage on the first press. The reference `S_PISTOL1` state lasts four tics before `A_FirePistol`. Other differences include the random sequence, floor and stair targets, enemy-specific actions, pickup accounting, camera movement and projectile effects. No complete campaign, multiplayer or demo-compatibility claim follows.

**Proof scope.** Lean and Splendida cover the named abstract transitions and arithmetic. Canary independently checked the emitted regression module. A mismatched Splendida cross-product certificate was rejected for binding, and the deliberately narrow determinant claim was refuted. The deterministic gameplay generator makes no security claim. SHA-256 fingerprints in the replay record identify the tested bytes without authenticating their publisher.


## Replay record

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

