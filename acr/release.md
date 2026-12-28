# Deluge · release review

**The unchanged-rewrite claim is refuted in scope.** The supplied reference waits four tics in S_PISTOL1 before the firing action. In a controlled sector at 100 units, the Canary pistol took 10 health from a 20-health target on the first tic. That is an ordinary gameplay difference. The two builds also differ in monster behavior, triggers, collision response, menu structure, music synthesis and available modes. The original claim remains distinct from the narrower working-game result below.

**The single-player prototype is supported within the checks below.** The Linux executable supplies the data, draws both campaigns and accepts real inputs. It starts all 68 maps at five skills. The hidden weapon unlocks, spends pressure, damages enemies and recharges. The experiment did not establish completion of every map, full compatibility or behavior on other distributions or architectures.

## From the brief to the artifact

The [field record](field.md) fixes the original request and access basis. Development used the new local Lattice workspace for source text revisions, supporting records and binary fingerprints. The public repository is a delivery copy. Two AI collaborators handled simulation and Linux respectively. The coordinating agent implemented the data conversion, renderer, interface, audio, integration and replay drive. The collaborators shared artifacts and tooling.

The approach used the ordered focused gates G1, G5 and G6 with the seven versioned components in [the catalog](components.csv). The record is inspectable. There is no claim of protocol certification or independent human review.

### Engineering and QA

* The [ELF audit](elf.json) compares the accepted Canary object and packed data to the installed payload. Game logic, the mixer, renderer and SDL event loop use Canary rows. Humboldt links and packages them. The ABI entry stubs and external libc and SDL2 calls remain outside the checked game logic. Python performs offline content preparation and testing. A fresh conversion of the supplied ZIP reproduced the 64 MiB asset file byte for byte.
* The [Linux checks](../platform/QA.md) distinguish CLI replay, desktop input, save corruption tests, installation and removal. The launcher uses the system's Debian installer and declared dependencies. Neither a network game-data fetch nor a human setup step runs on first launch.
* [Simulation tests](../game/tests/README.md) include an obstructing wall in front of a switch, door keys, clearance and step thresholds, boss transitions, ten negative secret controls, and the one-way teleport repair. The [game review](../game/REVIEW.md) records the Linux result and a counterexample to exact parity. All 348 regression predicates passed, including the census of 340 map and difficulty combinations. These use a test entry point. The video uses the normal engine.
* [Interface checks](interface.log) exercise options, the automap, skill selection, restarting after death, intermission, equipment carry and secret routing. Direct state setup isolates the exit paths. They are separate from completed playthroughs.

### Mathematics and cryptography

Lean 4.24.0 checked [Deluge.lean](../game/proofs/Deluge.lean), including uniqueness at ten masked edges and impossibility at shorter lengths in the modeled fresh state. Splendida checked the slot and charge bounds and both signed determinant bounds. Its adverse control refuted a signed 32-bit bound. The proofs address abstract definitions, with a manual correspondence check against the rows. They do not establish the entire running program. The controller ignores irrelevant bits before matching, and physical hold durations are outside the uniqueness statement.

SHA-256 identifies the package, binary, accepted code and assets. The [manifest](elf.json) and the replay digest support byte comparisons across the two execution paths. They establish neither authorship nor a signed distribution channel. The local save checksum targets accidental corruption.

### Science and statistics

The rendering prediction was that each camera sample would fill every visible pixel. The discriminator counts the untouched depth sentinel after drawing the world and actors. The first check looked only along the starting heading. Eight headings exposed a large blank region at a four-sector vertex on E2M1. Looking up the first ray sector in the BSP cleared that witness. A further sweep at 32 headings found 15 thin gaps. Follow-up results are below.

The [camera census](view-sweep.csv) uses each of 68 original player starts, skill 3, at 32 headings spaced 256 fine-angle units apart. Times are elapsed milliseconds for draw_game alone on the host executing the Linux object's machine code. They exclude display, simulation, audio and VM costs. Shared state, neighboring viewpoints and hardware scheduling make these descriptive observations. They do not estimate population failure rates, human experience or Linux frame rate. No scientific publications or correction histories were assessed.

### Remaining limits

Full campaign completion, original saved games, every actor and special-line rule, demos, multiplayer and user-mod compatibility remain open or absent. The renderer uses an indexed portal walk, the MIDI player uses a compact set of timbres and the desktop program provides a single quicksave. These differences matter for a fidelity claim even when all automated checks pass.

### Final renderer and delivery checks

On a missed portal edge the final renderer traces the same pixel a second time, offset by a fraction of its width. Nearer depths survive. The 32-heading count went from 15 incomplete views to zero of 2,176. The median render time in this sweep was 3.59 ms, with 95th percentile 5.71 ms. This checks coverage of pixels. An incorrect texture or wall could also fill a pixel.

The [replay input](../demo/deluge.tape) drove 1,524 game tics with six kills in E1M1 and four in MAP01. It includes menu input, the ten-edge secret, lifts, doors, firing and a map toggle. The source capture contains 390,624,060 bytes of framebuffer and PCM output. The reference digest for the final build is d4cc928b2655a09ed378c69457f29bb6b8ad15a4395367cf7d94f088907c0217. The [replay guide](../demo/README.md) gives the exact command. The desktop checks and the replay share an engine, so agreement here is an integration check.

Use the [Debian package](../dist/doom-canary_0.1.0_amd64.deb) on Linux amd64. Its SHA-256 is 9d5f8fdf0ed3d90e1d3a5689414eeed891bbdf829e51ae7d1eeca04ce52c5fcf. Source instructions and limitations appear in the [README](../README.md).

The final Linux guest completed this replay with status 0. A separate byte comparison matched every one of the 1,524 video and audio records against the source used to encode the MP4. A full decode of the H.264/AAC result reached frame 1,524. The visual clip is a scripted play session driven by ordinary input masks, with no inserted game states or simulated footage. The MP4 SHA-256 is 730cdcc1ba26795a9fcb86d32d570a682108ccb157d1e3eebd510225085d04de.
