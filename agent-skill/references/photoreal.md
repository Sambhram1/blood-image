# Photographic 3D scenes

Use the `photon` package when the picture should look like a photograph. The MCP server cannot run it yet, so work in the repository.

1. Copy the closest scene in `scenes/src/`: `perfume.blood` (product), `materials.blood` (surfaces), `tiger.blood` (animal, fur, grass, forest). Change its namespace and the name passed to `scenes.shoot`.
2. Run `blood check`, then `blood build scenes.NAME.main -o out/NAME.exe`.
3. Look small first: `./out/NAME.exe 24 0.5` (24 samples, half size). Fix every `issue` line, open `out/NAME.png`, and correct shape and light before anything else.
4. Final: `./out/NAME.exe 160 1.0 0.03` (at most 160 samples; a pixel stops once its error is below 3%).

`scenes.shoot` renders on the graphics card and falls back to the processor. `PHOTON=cpu` forces the processor; both give the same picture.

| Need | Use |
|---|---|
| Products | `Mesh.rounded_box`, `Mesh.lathe`, `World.ball`; `Material.glass`, `Material.metal`, `coat` for lacquer |
| Bodies | A struct that implements `photon.Form` from `egg`, `rod`, `melt`, `carve`, passed to `Mesh.sculpt` |
| Hair and fur | `World.hair`, one call per hair. List points from root to tip. Take colour, direction and length from the root's position. Choose pigments deeper than the coat should look |
| Skin, wax, noses | `Material.flesh`: how far light spreads below the surface, per colour, in scene units |
| Leaves and grass | Thin meshes with `thin: 0.4`, so that they glow against the light |
| Text on objects | Draw it with `visual`, then `World.picture` and `Surface.Picture` |
| Light | `World.softbox`, `Sky` with a `Sun`. One clear key light; keep lamps out of the camera's view |
| Depth | `Camera.f_stop`, `focus`, `unit_mm`; `World.haze` for distance |

Judge a sculpture without fur first. Round every edge a little. Do not promise photorealism: look at the picture and say what still gives it away.
