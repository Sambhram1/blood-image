# Roadmap

A phase is done when its acceptance check has been run, not when its code exists.

| Phase | State | Missing |
|---|---|---|
| 1 Foundation | Done | |
| 2 Physically based rendering | Working | Comparison with Mitsuba or PBRT; environment photos; spot and point lamps; anisotropy, sheen; textures by UV |
| 3 Procedural detail | Started: marble, wood, mottling, bumps, smudges | Scratches, edge wear, dust, displacement |
| 4 Bengal tiger | Working: whole body, fur, stripes, one resting pose | Skeleton and other poses, teeth and claws, blind comparison with photos |
| 5 Environments | Started: grass, leaves, trunks, haze | Terrain, real tree shapes, physical sky, light shafts, instancing |
| 6 Humans and objects | One bottle | Everything else |
| 7 Advanced rendering | All cores, vector tree, adaptive sampling, denoiser, GPU through OpenCL on Windows | GPU on other systems |
| 8 Agent integration | 2D engine complete; the skill explains `photon` | `photon` in the MCP server |
| 9 Benchmarks | 2D engine; two 3D scenes against Blender Cycles | Reference photos, blind comparisons, Mitsuba |

## Next

1. A tiger skeleton, so that one model can stand, walk and look around.
2. `photon` in the MCP server.
