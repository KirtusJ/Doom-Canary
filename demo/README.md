# The pressure gauge

![Canary pressure gauge source and MAP01 frame](Pressure-gauge.png)

The needle reads the weapon's live pressure. The gauge sweeps between fine angles 3160 and 960, with a full turn divided into 8192 units. The two signed shifts convert Q16.16 offsets back into screen pixels. The [actual code](../engine/31-water.rows#L235) draws the needle and pin inside a ribbed orange pump.

## Reproduce the run

The supplied tape contains 1,524 little-endian key masks. No health, weapons, camera state or enemy positions are injected. [Humboldt source](../platform/movie.txt) reconstructs each input. On an installed Linux system the game can replay it without a physical display.

~~~sh
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
  DOOM_CANARY_REPLAY=1 doom-canary < demo/deluge.tape > replay.raw
sha256sum replay.raw
~~~

Each record has a 320 × 200 BGRA frame followed by 315 unsigned 8-bit PCM samples. The replay spans 43.54 seconds at 35 tics per second, from the opening title through combat on E1M1 and MAP01. The MP4 presents the framebuffer at its 4:3 display aspect ratio. See [the review](../acr/release.md) for capture checks.
