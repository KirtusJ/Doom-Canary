# Simulation checks

The regression module uses the game rows and the same packed WAD data as the desktop build. Its entry point returns the first failed check as the process status. It opens no window. Run the commands below on an x86-64 Linux development machine from the project root with the rows edition of Canary, Humboldt and SDL2 installed.

```sh
set -eu
cat engine/00-angle.rows engine/01-map.rows \
  game/sim.rows game/sim1.rows game/sim2.rows game/sim3.rows game/sim4.rows \
  game/tests/Regression.rows game/tests/Linux.rows | tr -d '\r' > regression.txt
canary make regression.txt -o regression.canary
canary check regression.canary
canary object regression.canary -o regression.o
humboldt run platform/link.txt regression.o assets.bin game/tests/Linux.rows --output regression
chmod +x regression
./regression
echo "Simulation checks passed"
```

A zero exit means every predicate below held. For a nonzero exit, subtract the base in this table and look up that return value in [Regression.rows](Regression.rows).

| Base | Check | What it exercises |
| --- | --- | --- |
| 10 | qa_unlock | Slot 9 before acquisition, a changed input at each of ten positions, holds, pressure drain and refill |
| 20 | qa_collision | Running into a wall, thresholds at 24 vs 25 units of step height and 56 vs 55 units of headroom, visible and occluded rays |
| 30 | qa_lock | Blue door before and after key pickup, ordinary and secret exit switches |
| 40 | qa_hidden | A nearby wall must block a farther switch even when the farther line appears first |
| 50 | qa_combat | E1M1 movement, lift, two directed water bursts, two kills, survival and unchanged bullet count |
| 60, 70 | qa_progress | Defeating the last boss on E2M8 and E3M8 using direct damage |
| 80 | qa_map | Every level at each skill, including one player start, sprite pointers, 24 forward running tics, displacement and sector bounds |
| 90 | qa_pad | MAP28 paired teleporters allow a player to walk off the destination |
| 100 | qa_spawns | Six reference traces comparing bullet count at every tic, including a tap during the weapon lift |
| 110 | qa_stock | Tap and hold schedules for the nine standard weapons over 109 tics each, using the ready state |
| 130 | qa_ledger | Dropped ammunition, counted vs ordinary pickups and counted vs excluded kills |
| 140 | qa_staircase | Three connected same-material steps and an adjoining floor that must stay put |

## Campaign replay

Build the following separately with the complete engine text. It enters the intermission at every normal destination and each of the six secret branches under all five skill settings. The first input skips counting and the second confirms the transition. The oracle checks destination, skill, title return, retained inventory and reset effects.

```sh
set -eu
canary make engine.txt game/tests/Campaign.rows -o campaign.canary
canary check campaign.canary
canary object campaign.canary -o campaign.o
humboldt run platform/link.txt campaign.o assets.bin game/tests/Campaign.rows --output campaign
chmod +x campaign
./campaign
echo "Campaign checks passed"
```

Exit values 1–5 indicate a mode, destination, difficulty, carry or leakage mismatch. Values 11–15 indicate the same issues on a secret branch. The tests do not traverse the levels.

## Proof replay

Use Lean 4.24.0 and the standalone `splendida-order` binary. Splendida statements and evidence are byte-bound, so keep the checked-in LF line endings.

```sh
set -eu
cd game/proofs
lean Deluge.lean
lean Pistol.lean
for stem in slots charge cross-low cross-high weapon-frame pistol-bound
do
  splendida-order check "$stem.spo1" "$stem.spe1"
done
# Deliberately false signed 32-bit bound. The expected status is 2.
rc=0
splendida-order check cross-narrow.spo1 cross-narrow.spx1 || rc=$?
test "$rc" -eq 2
rc=0
splendida-order check pistol-early.spo1 pistol-early.spx1 || rc=$?
test "$rc" -eq 2
```

[Deluge.lean](../proofs/Deluge.lean) models the ten masked rising edges, saturating pressure and the thing-array layout. It proves the code is the only sequence of length ten that opens the lock from zero. It also proves no shorter sequence opens it. The scope starts after key handling and assumes a fresh, unowned weapon. Twenty-five successful shots drain a full tank when no refill intervenes.

Splendida checks an upper bound on an actor field address and the charge left after spending four units. The determinant bounds use differences in the interval [−65535, 65535], as obtained from a pair of signed 16-bit map coordinates. The two-sided bound is ±8,589,672,450. Splendida's bounded search did not find those two certificates. Their supplied derivations pair opposite signed products of the input bounds. The narrow arithmetic control exhibits an assignment with a determinant of 4,294,836,225.

These are mathematical models. The translation from game rows to each model was inspected by the author. The proofs do not cover the compiler, signed-coordinate assumptions on every runtime path, the Linux loader or correspondence with every Crispy Doom rule.

