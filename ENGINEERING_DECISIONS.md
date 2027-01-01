# Engineering decisions

What Blood 0.0.28 allows was checked by compiling and running code, not assumed.

| Question | Finding | Consequence |
|---|---|---|
| Threads | `std.tasks.par_for_chunks_mut` hands out separate rows safely; needs the `.Scheduler` capability | Rendering uses all cores, one row per task |
| Memory | Ownership with borrowed views; no garbage collector | The scene is read-only while rendering, so threads share it without locks |
| Files | Binary read and write through `std.sys.Fs` | PNG through the 2D engine, OpenEXR written here |
| 3D noise | The bundled `noise` package has Perlin, simplex, Worley and slopes | No noise code of our own |
| GPU | The bundled `gpu` package only has a simulator. Blood can call system libraries found at run time (`@indirect`) | `photon_gpu` talks to OpenCL directly, in Blood, with no import library |
| Native builds | Need Clang (`BLOOD_CC`) | The only tool besides Blood |

## Choices

1. **A second package, `photon`, beside the 2D engine `visual`.** They share no concepts: one stacks flat layers, the other simulates light. `photon` uses `visual` for labels on surfaces and for image files.
2. **Path tracing, not a fast approximation.** Soft shadows, bounced light, glass and blur all follow from one method, so there is one thing to prove correct. The depth-buffer rasterizer is kept as a quick check of the camera and shapes.
3. **Lamps are found two ways** (aiming at them and bouncing into them) and each find is weighted by how likely it was (balance heuristic). A test compares both.
4. **Rough metal gets its lost light back.** The usual formula lost over 60% of the light on very rough metal; the white-furnace test showed it. A table measured at start-up corrects it (Turquin 2019).
5. **Shine and the colour below share the light exactly.** The first version gained 0.8% on glossy plastic. The colour now receives only what the shine leaves over.
6. **Random numbers depend only on pixel, sample and seed.** The same scene gives the same bytes however the threads are scheduled.
7. **Bright stray dots are limited by default** (`clamp: 12`). This removes a little true light; tests and measurements set it to 0.
8. **An eight-way search tree, tested with vector instructions and built on all cores.** On the first tiger the whole run fell from 18.2 s to 5.3 s (384 x 480, 8 samples, same machine, back to back).
9. **The denoiser is plain statistics** (dual-buffer non-local means), so the no-AI rule holds. The undenoised picture is always saved beside it.
10. **Fur is real geometry**, one tapered curve per hair. Light glances off a hair, passes through it, or bounces inside (Chiang 2016). A test checks that a clear hair returns exactly the light it gets. Pigments must be chosen deeper than the colour the coat should show.
11. **Haze is a fade with distance**, not simulated air: no light shafts.
12. **Liquid inside glass is a separate body with a hairline air gap.** Overlapping media are not supported, so the edge between liquid and glass reflects slightly more than in reality.
13. **Skin is a random walk below the surface**, coloured by the fit in Chiang 2016. It costs more than a formula but needs no special cases for thin parts.
14. **The graphics card repeats the processor's work, random numbers included.** So the two can be compared after few samples; a test requires the same brightness within 0.5%. The price is one tracer written twice: a change to `trace`, `scatter` or `bvh` must also go into `photon_gpu/src/kernel.blood`.
15. **Only `photon_gpu` may call system code.** `photon` hands over plain arrays (`World.parcel`) and stays free of it.
16. **Hair scales tilt towards the root.** With the sign as printed in the papers, dense fur was up to 40% too dark after many bounces. The comparison with Cycles showed it; a test now fixes the direction.

## Comparison with Blender Cycles

Blender 5.1 is a yardstick only. `scenes/src/bench.blood` and `tools/bench_blender.py` build the same two scenes: 960 x 540, 32 samples, no denoising, at most 12 turns per path. Ryzen 5 5600H, all threads; Blender offered no graphics card on this machine (RX 6500M).

| | Three balls | Fur, 150,000 hairs |
|---|---|---|
| Brightness, photon / Cycles, whole picture | 0.997 | 0.994 |
| The same on the object, by colour | 0.993 to 1.006 | 0.979 to 0.984 |
| Noise at equal samples (squared error), photon / Cycles | 1.21 | 1.21 |
| Time on the processor, photon | 1.3 s | 18.1 s |
| Time on the processor, Cycles, set-up included | 4.0 s | 25.4 s |
| Tracing time on the graphics card, photon (plus 4 to 5 s start) | 0.2 s | 5.4 s |

Processor times are the mean of two alternating runs on mains power, which agreed within 4%. On battery both programs are several times slower, so do not time there. Counting its extra noise, photon needs clearly less time for the balls and about a tenth less for fur, where Cycles' set-up of up to 1.5 s is part of the gap. Two small scenes do not show that it is faster or better in general: Cycles has far more features, and its own noise reduction was not compared.

```sh
blood build scenes.bench.main -o out/bench.exe
PHOTON=cpu PHOTON_BOUNCES=13 ./out/bench.exe 32 1 0 1     # last number: 0 balls, 1 fur, 2 one hair
blender -b --factory-startup -P tools/bench_blender.py -- fur 32 out/blender_fur.exr
```
