# ![Doom Canary · Deluge](demo/screens/deluge.svg)

<p align="center">
  <strong>Both Freedoom campaigns. 68 maps. One hidden Super Soaker.</strong><br>
  A single-player shooter for Linux x86-64, written in Canary.
</p>

<p align="center">
  <a href="demo/screens/launch.png"><img src="demo/screens/launch.png" width="49%" alt="Freedoom Phase 1 launch screen with the marine and chainsaw against a red sky"></a>
  <a href="demo/screens/soaker.png"><img src="demo/screens/soaker.png" width="49%" alt="The orange and blue Super Soaker firing across the water at the start of MAP02"></a>
</p>

<p align="center">
  <a href="https://github.com/KirtusJ/Doom-Canary/raw/3ad3ad2fd6adef6688d3f51f5e52f2bce44c752d/dist/doom-canary_0.2.0_amd64.deb"><strong>Download v0.2.0 for Linux (.deb)</strong></a><br>
  <a href="dist/SHA256SUMS">Checksums</a>
  &nbsp; · &nbsp; <a href="demo/README.md">Replay the run</a>
  &nbsp; · &nbsp; <a href="acr/round-two.md">QA report</a>
</p>

## Play

Open the **amd64 Debian package** in your software installer, then launch **Doom Canary** from Games. The package includes the Freedoom 0.13.0 maps, graphics, sound and music. It declares SDL2 and libc as dependencies. No separate WAD is needed.

- **Start now.** Press <kbd>Enter</kbd> four times from the title to start E1M1 on medium.
- **Pick a map.** Choose **New Game**, highlight an episode or **Phase Two**, then use <kbd>←</kbd> and <kbd>→</kbd> to select the map. Press <kbd>Enter</kbd> to choose your difficulty.

<details>
<summary><strong>Controls and quicksaves</strong></summary>

| Action | Input |
| --- | --- |
| Move / strafe | W S / A D |
| Turn | Left and right arrows |
| Run | Shift |
| Use, open a door or restart after death | Space or E |
| Fire | Ctrl or left mouse button |
| Select weapon | 1–9 |
| Automap | Tab |
| Quicksave / load | F2 / F3 |
| Fullscreen / mouse capture | F11 / F12 |
| Menu / quit | Esc / F10 |

Version 0.2.0 uses a single save slot, normally at `~/.local/share/doom-canary/quick2.dcs`. Saving again replaces that slot. The previous version’s `quick.dcs` stays separate.

</details>

<details>
<summary><strong>Secret weapon · reveal the unlock sequence</strong></summary>

In a live level, tap each key once and release it before the next one.

<kbd>↑</kbd> <kbd>↑</kbd> <kbd>↓</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd> <kbd>←</kbd> <kbd>→</kbd> <kbd>Space</kbd> <kbd>Ctrl</kbd>

Press <kbd>9</kbd> to reselect the Super Soaker. Each shot costs four units of pressure. Release the trigger to refill one unit per tic. The [needle on the pump](demo/Pressure-gauge.png) shows how much you have left.

</details>

## MAP01 in 17 seconds

<p align="center">
  <a href="demo/screens/corridor.png"><img src="demo/screens/corridor.png" width="32%" alt="Pistol drawn as an enemy approaches in a blue-lit corridor on MAP01"></a>
  <a href="demo/screens/switch.png"><img src="demo/screens/switch.png" width="32%" alt="The green MAP01 exit switch across the narrow trench"></a>
  <a href="demo/screens/results.png"><img src="demo/screens/results.png" width="32%" alt="Hydroelectric Plant finished in 17 seconds against a 30-second par"></a>
</p>

An eight-unit trench used to stop the player just short of the exit in **Hydroelectric Plant**. The [floor check](game/sim1.rows#L776-L812) now samples all four corners of the player’s footprint. In the Linux replay on the easiest skill, the player reached the switch and carried **78 health and 33 bullets** into MAP02.

[See the fix beside the game frame](demo/Crossing-the-trench.png) · [Replay on medium with the Soaker](demo/README.md#additional-020-replays)

## How close is it to Crispy Doom?

**Doom Canary is a playable prototype.** The two engines agreed on pistol ammunition at all 483 sampled tics. On the longer MAP01 run, their positions first differed at tic 41. Movement, collision, enemy behavior, sector effects, rendering, menus and music still differ.

All 543 direct transition checks passed. They test where an exit leads. Reaching that exit through normal play is still unverified on most maps. Multiplayer, mods, original demo playback, story intermissions and external saves are unsupported.

[Gameplay comparison](platform/REGRESSION.md) · [Linux install and upgrade tests](platform/QA.md) · [Campaign checks](game/REVIEW.md) · [Lean and Splendida proofs](game/proofs)

## Inside the engine

[Canary gameplay](game) runs at 35 tics per second. The [renderer and audio mixer](engine) share the game state with the [SDL2 event loop](platform/linux.txt). Humboldt handles ELF linking, Debian packaging and replay input. The Crispy Doom C source served as a behavior reference.

<details>
<summary><strong>Build from source</strong></summary>

Use the [Canary compiled branch](https://github.com/KirtusJ/Canary/tree/40454ed08d8c0da3f647e7894f0ff05c27acad36) with rows and doors, [Humboldt](https://github.com/KirtusJ/Humboldt) 0.6.0, and Python 3 with mido 1.3.3. Python prepares assets and runs development tools offline.

From the source root, use the unmodified Freedoom 0.13.0 ZIP.

~~~sh
python3 tools/pack.py /path/to/freedoom-0.13.0.zip
python3 tools/build.py
~~~

Follow the [Linux build instructions](platform/README.md) to produce the executable and package. For the exact 0.2.0 package inputs, use the [release snapshot](https://github.com/KirtusJ/Doom-Canary/tree/3ad3ad2fd6adef6688d3f51f5e52f2bce44c752d). The package includes the README from that revision.

</details>

## Credits and license

The [Freedoom contributors](credits/CREDITS.txt) created the game content shown here. See the [content license](credits/COPYING.txt) and [music credits](credits/CREDITS-MUSIC.txt). Doom Canary is an independent project. Its engine and platform source are available under [GPL version 2](LICENSE) or later. See the [toolchain notice](packaging/toolchain-license.txt).
