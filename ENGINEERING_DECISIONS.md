# Engineering decisions

What Blood 0.0.28 allows was checked by compiling and running code, not assumed.

| Question | Finding | Consequence |
|---|---|---|
| Threads | `std.tasks.par_for_chunks_mut` hands out separate rows safely; needs the `.Scheduler` capability | Rendering uses all cores, one row per task |
| Memory | Ownership with borrowed views; no garbage collector | The scene is read-only while rendering, so threads share it without locks |
| Files | Binary read and write through `std.sys.Fs` | PNG through the 2D engine, OpenEXR written here |
| 3D noise | The bundled `noise` package has Perlin, simplex, Worley and slopes | No noise code of our own |
| GPU | A `gpu` package exists; not tried for this renderer | CPU first, GPU only once the CPU result is the proven reference |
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
10. **Fur is real geometry**, one tapered curve per hair with a simplified Marschner model: soft scattering plus one shifted highlight. Light passing straight through a hair is not modelled separately.
11. **Haze is a fade with distance**, not simulated air: no light shafts.
12. **Liquid inside glass is a separate body with a hairline air gap.** Overlapping media are not supported, so the edge between liquid and glass reflects slightly more than in reality.
