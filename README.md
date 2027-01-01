# Blood Visual

Blood Visual turns [Blood](https://github.com/anomalyco/blood) code into finished images: posters, infographics, product visuals, charts, technical drawings and generative art. You describe a scene, and the engine draws it on the CPU. No AI model or image service takes part, and the same code gives the same pixels on every run.

![Eight designs rendered by the engine](docs/images/gallery.jpg)

```blood
pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {
    let s = visual.Scene.new(1080, 1080, move fonts)?
    s.background(visual.Paint.of(0xF4F1EA))
    let _ = s.text("Hello", 90.0, 600.0, visual.TextStyle { size: 220.0, weight: 900, letter_spacing: -0.04 }, visual.Paint.of(0xE2231A))?
    s
}
```

## Set up

You need Blood 0.0.28 and Clang. Blood 0.0.28 is a pre-release, and its Windows support is experimental. This project has only been run on Windows 11.

```sh
export BLOOD_CC="/path/to/clang"        # on Windows, for example C:/Users/you/scoop/apps/llvm/current/bin/clang.exe
blood check
blood build examples.luxury_ad.main -o out/luxury_ad.exe && ./out/luxury_ad.exe
```

Run programs from the repository root, because they load `assets/fonts` from there. To make your own design, copy `drawings/src/starter.blood`.

## Use it from a coding agent

**Skill.** `agent-skill/` follows the Agent Skills format. Copy or link it into your agent's skills folder as `blood-visual`.

**MCP server.** Build it once, then register the program with your client:

```sh
blood build blood_visual_mcp.main -o out/blood_visual_mcp.exe
```

```json
{
  "mcpServers": {
    "blood_visual": {
      "command": "C:/path/to/blood-image/out/blood_visual_mcp.exe",
      "env": { "BLOOD_VISUAL_HOME": "C:/path/to/blood-image", "BLOOD_CC": "C:/path/to/clang.exe" }
    }
  }
}
```

`blood` must be on the `PATH`, or set `BLOOD_VISUAL_COMPILER` to its full path.

| Tool | Does |
|---|---|
| `get_capabilities` | Lists formats, limits, fonts, effects, and what is unsupported |
| `get_api_reference` | Returns a part of the guide in `agent-skill/references/` |
| `list_presets` | Lists the 12 themes with colours and type |
| `validate` | Compiles, renders a draft, reports issues, returns the draft with element boxes |
| `render` | Writes `out/<name>.<format>`, returns a report and a preview |
| `get_image_metadata` | Reads size, format and transparency of a file in `out/` |
| `get_render_errors` | Repeats the last outcome for a drawing |

The server compiles and runs the code it receives. The compiler rejects drawings that ask for files, processes or the network, but treat that as protection against mistakes, not as a sandbox for hostile code.

## 3D rendering

![A tiger resting in grass, rendered by photon from the code in scenes/src/tiger.blood](docs/images/tiger.jpg)

`photon` is a separate, physically based path tracer for photographic images; `scenes/src/perfume.blood` is a complete example. `scenes/src/tiger.blood` is a tiger in grass with about a million hairs. It renders on the graphics card (Windows, OpenCL) or on all processor cores. It has no people or cloth yet. See [ARCHITECTURE.md](ARCHITECTURE.md) for how to run it and [ROADMAP.md](ROADMAP.md) for what is missing.

## Test

```sh
blood check && blood lint
blood test --release src/scene          # any folder under src/, or examples
./out/benchmark.exe                     # after: blood build examples.benchmark.main -o out/benchmark.exe
python tools/mcp_smoke.py               # drives the MCP server like a client
python tools/check_docs.py              # renders every sample in agent-skill/
```

`benchmark` compares every design with `examples/reference/`. After an intended change, look at the images in `out/` and then run it with `--update`.

## Limits

- The 2D engine runs on the CPU only. See [the architecture document](docs/architecture.md) for how a GPU renderer would fit.
- Fonts must be static TrueType files. CFF outlines (most `.otf`) and variable font instances do not work.
- Text runs left to right with kerning. There are no ligatures, no Arabic or Indic shaping and no colour emoji.
- SVG output covers shapes, text outlines, linear and radial gradients, groups and clips. It refuses scenes with effects, textures, masks or pictures.
- Validation finds mechanical faults such as overflowing text. It cannot tell whether a design is good.

## Licences

The bundled fonts use the SIL Open Font License; the texts are in `assets/fonts/`. "Visual Serif" is Playfair Display, renamed because its licence reserves the original name. The project itself is under the [MIT License](LICENSE).
