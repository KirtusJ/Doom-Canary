# Crossing the exit trench

![Canary floor support and the MAP01 exit](Crossing-the-trench.png)

The exit of Hydroelectric Plant sits beyond a trench eight units across. The old player logic took its height from the center point and dropped 384 units. The [new floor code](../game/sim1.rows#L796) checks support at the corners on descent. In the run below, the switch fired at (227, −648) with the player still at height −96. The player arrived on MAP02 with 78 health, a pistol and 33 bullets.

## Reproduce Round Two

The [campaign tape](campaign.tape) contains 1,235 normal input masks at 35 Hz. The [Humboldt recording script](campaign.txt) emits those masks. The 35.29-second run starts at the title, selects Phase Two on the easiest skill, clears MAP01, lets the intermission counters finish and unlocks the Super Soaker in MAP02.

~~~sh
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
  DOOM_CANARY_REPLAY=1 doom-canary < demo/campaign.tape > campaign.raw
sha256sum campaign.raw
~~~

Each record contains 320 × 200 BGRA pixels and 315 unsigned 8-bit PCM samples. The expected digest is d5c5ff51e1936adb5e6d5662b9376b2a5b2f3654f01befa56e1594e70bee6ebd. See [the Round Two review](../acr/round-two.md).

## Round One archive for 0.1.0

### The pressure gauge

![Canary pressure gauge source and MAP01 frame](Pressure-gauge.png)

The needle reads the weapon's live pressure. The gauge sweeps between fine angles 3160 and 960, with a full turn divided into 8192 units. The two signed shifts convert Q16.16 offsets back into screen pixels. The [actual code](../engine/31-water.rows#L235) draws the needle and pin inside a ribbed orange pump.

### Reproduce the original run

The supplied tape contains 1,524 little-endian key masks. No health, weapons, camera state or enemy positions are injected. [Original Humboldt source](https://github.com/KirtusJ/Doom-Canary/blob/f3ef4cce39687712f536bf0fa897bcf33c0cbc64/platform/movie.txt) reconstructs each input. On an installed Linux system the game can replay it without a physical display.

~~~sh
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
  DOOM_CANARY_REPLAY=1 doom-canary < demo/deluge.tape > replay.raw
sha256sum replay.raw
~~~

Each record has a 320 × 200 BGRA frame followed by 315 unsigned 8-bit PCM samples. The replay spans 43.54 seconds at 35 tics per second, from the opening title through combat on E1M1 and MAP01. The MP4 presents the framebuffer at its 4:3 display aspect ratio. See [the review](../acr/release.md) for capture checks.

## Additional 0.2.0 replays

Replace the input filename in the Round Two command with [medium.tape](medium.tape) or [medium-soaker.tape](medium-soaker.tape). Each file has 906 records. The first uses the pistol. The second unlocks the hidden weapon on MAP01 and takes it through the exit into MAP02. See the [playtest notes](../acr/round-two.md) for the changes in timing.
