# Doom Canary · Deluge

A Linux x86-64 hackathon build of a new Canary engine for the two Freedoom 0.13.0 campaigns. It plays the original maps and adds a hidden Super Soaker. This is a playable prototype. Exact Crispy Doom compatibility remains unfinished.

## Play

Open the [Debian package](dist/doom-canary_0.2.0_amd64.deb) with your Linux software installer. After installation, launch **Doom Canary** from Games. Both campaigns and their assets are built in. The package declares its SDL2 and libc dependencies. No WAD selection, setup wizard, development tools or account is needed.

Press **Enter** to open the menu. Choose **New Game**, pick an episode or **Phase Two**, then choose a difficulty. In the episode menu, Left and Right select an individual map. Pressing Enter four times from the title starts E1M1 at medium difficulty.

| Action | Controls |
| --- | --- |
| Move and strafe | W S and A D |
| Turn | Left and Right arrows |
| Run | Shift |
| Use a lift, open a door or restart after death | Space or E |
| Fire | Ctrl or left mouse button |
| Switch weapon | 1 through 9 |
| Automap | Tab |
| Save and load the single local slot | F2 and F3 |
| Toggle fullscreen or mouse capture | F11 and F12 |
| Menu and quit | Escape and F10 |

The quicksave belongs to this build. The desktop launcher normally stores it at ~/.local/share/doom-canary/quick2.dcs. A new save replaces the old one.

<details>
<summary>Flood control · Super Soaker spoiler</summary>

In a live level, tap **↑ ↑ ↓ ↓ ← → ← → Space Ctrl**. Release each key before the next press. The last press unlocks and fires the Soaker. Press **9** to reselect it. Each shot uses four pressure units. Let go of fire to regain one unit per tic. Watch the gauge on the pump.

</details>

## What is implemented

The engine reads packed geometry, locates actors with the original BSP, projects sector openings one column at a time, and draws textured floors, ceilings, walls, sprites and the original HUD. The game runs at 35 tics per second. It includes five difficulty selections, weapons, pickups, enemies, combat, sector actions, an automap, progress between maps and one local save. The music player uses the supplied WAD note events with a compact synthesizer.

The renderer, timing of actions, collision, enemy logic, sector effects, music timbres and menus differ from Crispy Doom. Some specials may prevent normal completion. The direct map selector provides access to all 68 maps. No claim is made that every level is completable. Multiplayer, original demo playback, mod loading, intermission story sequences and compatible external saves are absent. See [the Round Two review](acr/round-two.md) for test scope and remaining work.

## Source and rebuild

All live game rules, rendering, audio mixing and the SDL event loop are Canary rows. Humboldt handles ELF linking, packaging and replay input plumbing. The Linux process dynamically loads libc and SDL2. The supplied C source served as a behavior reference.

1. Use the [Canary compiled branch](https://github.com/KirtusJ/Canary/tree/40454ed08d8c0da3f647e7894f0ff05c27acad36) and [Humboldt](https://github.com/KirtusJ/Humboldt) 0.6.0. The rows tool must support doors.
2. Use Python 3 with mido 1.3.3 for offline asset conversion. Run the commands below from the source root with the unmodified Freedoom 0.13.0 ZIP.
3. Follow the [Linux build instructions](platform/README.md) to produce the executable and package.

~~~sh
python3 tools/pack.py /path/to/freedoom-0.13.0.zip
python3 tools/build.py
~~~

The Python programs are development tools. The package contains no Python interpreter or runtime scripts. The [proofs](game/proofs), [regressions](game/tests) and [platform checks](platform/QA.md) examine separate parts of the build.

## Credits and license

Freedoom contributors created the game content. See [license](credits/COPYING.txt), [contributors](credits/CREDITS.txt) and [music credits](credits/CREDITS-MUSIC.txt). The new engine and platform source are distributed under [GPL version 2](LICENSE) or later. See also the [toolchain notice](packaging/toolchain-license.txt). This is an independent project.

