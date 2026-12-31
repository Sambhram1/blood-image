# Textures

A texture is a seeded formula. The same seed always gives the same pattern.

```text
visual.Paint.textured(visual.Texture { kind: .Marble, scale: 240.0, seed: 7, contrast: 1.0 }, visual.stops([dark, middle, light]))
```

`scale` is the size of the main feature in pixels. `contrast` above 1 pushes values towards the ends. The stops map the pattern's 0 to 1 onto colours, so most of the look is in the colours you pick.

| Kind | Looks like |
|---|---|
| `Perlin`, `Simplex`, `Fbm` | Smooth noise; `Fbm` has fine detail, for clouds and terrain |
| `Turbulence`, `Ridged` | Smoke, fire; sharp ridges |
| `Voronoi`, `Cracks`, `Cells` | Flat cells, their borders, rounded cells |
| `Marble`, `Wood`, `Stone`, `Metal`, `Fabric`, `Paper` | Materials |
| `Grain` | Independent noise per pixel |
| `Organic` | Flowing, folded shapes |

## Using them well

- Keep the stops close together for materials. Paper is two near-whites; brushed metal is three neighbouring greys.
- Put a texture over a design at low opacity: a group with `opacity: 0.15, blend: .SoftLight` and one textured rectangle.
- Read a value yourself to drive shapes: `texture.value(x, y, 1.0)` returns 0 to 1. That gives flow fields, terrain lines and scattered sizes.
- Random-looking choices need a seed too: `visual.Texture { kind: .Grain, seed: 5 }.value(i + 0.5, 0.5, 1.0)`.
- Textures are the slowest paint. Limit them to the area that shows them.
