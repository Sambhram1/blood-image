# Architecture

Blood Visual separates *what* is drawn from *how*. User code builds a `Scene`, which is plain data in scene units. A renderer turns that data into a `Canvas` of pixels, and an exporter turns the canvas into a file.

```text
themes, components, layout          src/design  src/layout
             |  only call the public Scene API
             v
          Scene (tree of Node)      src/scene/scene.blood
             |            |        \
     CPU renderer    SVG writer    inspector
     src/scene/render  src/exporters/svg  src/diagnostics
             |
          Canvas (f32 pixels) ----> PNG, JPEG, WebP, BMP    src/exporters
```

## Packages

| Package | Role | Host access |
|---|---|---|
| `visual` (root) | The engine | Files, standard output |
| `studio` | Renders a scene and prints a JSON report | Files, standard output |
| `drawings` | Where the MCP server puts agents' code; `starter.blood` | Files, standard output |
| `examples` | Benchmark designs and their references | Files, standard output, arguments |
| `mcp-server` | Serves the tools over stdio | Also processes, to run the compiler |

They are separate because Blood grants host access per package. The engine cannot start a process, whatever is built on top of it.

## Modules in `visual`

| Folder | Owns | Depends on |
|---|---|---|
| `core` | `Color`, `Raster`, `Error` | |
| `canvas` | Premultiplied `f32` RGBA pixels | `core` |
| `geometry` | `Path`, `Transform`, `Stroke`, flattening, SVG path data | |
| `rasterizer` | Contours to coverage per pixel | `geometry` |
| `paint`, `textures` | Colour at a point, blend modes | `core`, `geometry` |
| `effects` | Filters over a finished layer | `canvas`, `textures` |
| `typography` | Font files, kerning, line layout, glyph outlines | `geometry` |
| `scene` | The node tree and the CPU renderer | all above |
| `diagnostics` | Issues and overlays | `scene` |
| `exporters` | File formats | `canvas`, `scene` |
| `layout`, `design` | Boxes, themes, components | public API only |

All of them share the namespace `visual`, so these dependencies are a convention that the compiler does not check.

## Decisions

**Text becomes paths when it is added.** Every renderer then draws identical text, and the inspector knows its exact box. The cost is that nothing downstream can reflow text.

**Exact horizontal coverage, sampled vertically.** Each pixel row has 4, 16 or 64 sample lines (`Draft`, `Standard`, `Best`). Along a line, covered spans are computed exactly. Vertical and steep edges are therefore smooth at any quality; only nearly horizontal ones have a limited number of levels.

**Strokes are unions of convex pieces.** Filled with the non-zero rule, segments, joins and caps can overlap without seams, and there is no offset curve to go wrong.

**Compositing in sRGB.** This matches CSS and most design tools, so colours and opacities behave as designers expect. Gradients can mix in linear light or Oklab instead. Pixels stay `f32` until export, where gradients are dithered by under half a level to hide banding.

**Two blur methods.** Below sigma 3 the true Gaussian kernel runs. From 3 up, three extended box passes match its variance at a cost that does not grow with sigma. The blur only touches the area it can reach.

**Deterministic by construction.** There is no clock, thread or global random state in rendering. Noise takes a seed.

**Issues are data.** Text overflow and missing glyphs are recorded while the scene is built, positions are checked afterwards. Nothing is corrected silently.

## Third-party code

Blood's first-party packages only: `image` (JPEG, WebP, BMP and decoding), `text.font` (TrueType outlines), `noise` (Perlin, simplex, Worley), `mcp` and `mcp.stdio`. The PNG encoder, the GPOS kerning reader, the rasterizer, the effects and the layout are written here. There is no C, Rust or foreign-function code. The Python files in `tools/` prepare fonts and test the server; nothing at run time uses them.

## Performance

Measured on one Windows 11 machine, release build, one run each, one design per process.

| Design | Pixels | Render ms | Peak MB | File KB |
|---|---|---|---|---|
| minimal_poster | 1080 x 1350 | 191 | 60 | 1289 |
| luxury_ad | 1080 x 1350 | 1410 | 94 | 1109 |
| fintech_promo | 1920 x 1080 | 311 | 82 | 685 |
| editorial_cover | 1080 x 1400 | 367 | 64 | 1832 |
| infographic | 1080 x 1620 | 39 | 46 | 131 |
| social_brutalist | 1080 x 1080 | 85 | 45 | 77 |
| generative_art | 1200 x 1200 | 2037 | 234 | 2011 |
| technical_drawing | 1600 x 1200 | 120 | 53 | 1382 |
| data_viz | 1200 x 1500 | 43 | 49 | 402 |
| glass_layers | 1080 x 1350 | 877 | 73 | 1804 |
| type_poster | 1080 x 1350 | 36 | 40 | 174 |
| large_format | 3840 x 2160 | 1276 | 312 | 2393 |

Render time leaves out building the scene and writing the file.

What costs time: a full-page marble texture takes about 580 ms, against 15 ms for a solid fill, because it evaluates several octaves of noise per pixel. Each group with effects also allocates and composites a full-size layer.

Next steps, in order of expected gain: evaluate textures and filters by rows in parallel (`std.tasks.par_for_chunks_mut` hands out disjoint slices, so results stay identical), then keep layers only as large as their contents.

## A GPU renderer

Not implemented. The scene holds no pixels or device state, so a second renderer can read the same `Node` tree. It would need:

- the flattened contours, from `flatten`, or a coverage texture uploaded from the CPU rasterizer as a first step;
- one shader per `Paint` variant and blend mode, and the noise functions ported exactly;
- one render target per group that has effects, opacity, a clip or a mask.

`examples/reference/` can test it, with a larger tolerance than the CPU's. Blood has a first-party `gpu` package, described as building blocks for GPU hosts with a simulator for tests. It is the place to start; this project has not tried it.
