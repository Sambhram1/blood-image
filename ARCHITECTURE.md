# Architecture

`visual` (repository root) is the 2D engine, described in [docs/architecture.md](docs/architecture.md). `photon` is the physically based 3D renderer. `photon_gpu` runs the same path tracer on a graphics card through OpenCL. `scenes` holds pictures made with it.

```text
scene code -> World -> inspect -> preview (depth buffer)
                    -> Bvh -> path tracer (all cores) -> Film (linear light) -> denoiser -> tone curve -> PNG
                                                                             -> OpenEXR
```

| File in `photon/src` | Owns |
|---|---|
| `vec.blood` | Vectors, colour conversion, random numbers |
| `mesh.blood` | Meshes and generators: rounded box, lathe, ribbon, ball, quad |
| `sculpt.blood` | Organic bodies: blended shapes turned into a mesh |
| `material.blood` | Material parameters, solid patterns, pictures on surfaces |
| `world.blood` | The scene, lamps, sky, and `World.inspect` diagnostics |
| `bvh.blood` | Finding the nearest surface along a ray |
| `camera.blood` | Thin-lens camera and the rasterized preview |
| `scatter.blood` | How surfaces reflect, scatter and refract |
| `trace.blood` | Following light paths |
| `parcel.blood` | The world as flat arrays, for `photon_gpu` |
| `denoise.blood` | Removing grain without a learned model |
| `film.blood` | Exposure, tone curve, OpenEXR |

Rules that hold everywhere:

- Colours inside `photon` are linear light. `photon.color(0xRRGGBB)` converts from sRGB; `Film.develop` converts back.
- Meshes are right-handed with normals pointing out. Glass and liquid must be closed.
- The world does not change during a render.
- Lengths are in scene units; `Camera.unit_mm` says how long one is, which sets the depth of field.

## Run

```text
blood test --release -k photon
blood build scenes.perfume.main -o out/perfume.exe
PHOTON=cpu ./out/perfume.exe 16 0.5   # without the graphics card
./out/perfume.exe 16 0.5     # quick look: 16 samples at half size
./out/perfume.exe 400 1 0.02 # final: up to 400 samples, stopping at 2% error
```
