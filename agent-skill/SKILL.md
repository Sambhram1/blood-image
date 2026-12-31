---
name: blood-visual
description: Creates finished images (posters, social graphics, infographics, product visuals, editorial covers, charts, diagrams, generative art, and photographic 3D scenes) by writing deterministic Blood code. Use when the user wants a PNG, JPEG, WebP, BMP or SVG designed in code with exact text and layout, without an AI image model. Do not use it to edit photographs.
license: See the repository
compatibility: Needs the Blood 0.0.28 toolchain, Clang (set BLOOD_CC), and this repository or its MCP server.
---

# Blood Visual

You write a Blood function that builds a scene. The engine renders it on the CPU. The same code always gives the same pixels.

## Workflow

1. **Decide the design before the code.** Write down the message, the one element people should see first, the format in pixels, the palette and the type. Read `references/composition.md` if the layout is not obvious.
2. **Read `references/api-reference.md`.** Do not guess function names. Read the other references when you need them: `typography.md`, `colors.md`, `effects.md`, `textures.md`.
3. **Write the drawing**, starting from the closest file in `examples/`.
4. **Validate, then look.** Fix every reported issue. Then open the image and check it against `references/quality-checklist.md`. An empty issue list only means nothing is mechanically broken.
5. **Render the final image** and give the user its path.

Expect two to four rounds. The first render nearly always has a spacing or hierarchy problem that only shows in the picture.

For a picture that should look like a photograph, read `references/photoreal.md` instead: it uses a different engine.

## With the MCP server

Call `validate` with `source` while you iterate. It returns a draft with every element's box outlined. Call `render` for the final file, which goes to `out/<name>.<format>`. On failure, read `diagnostics`; its line numbers refer to `file`.

`source` holds this function and any helpers, without a namespace line:

```blood
pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {
    let s = visual.Scene.new(1080, 1080, move fonts)?
    s.background(visual.Paint.of(0xF4F1EA))
    let _ = s.text("Hello", 90.0, 600.0, visual.TextStyle { size: 220.0, weight: 900, letter_spacing: -0.04 }, visual.Paint.of(0xE2231A))?
    s
}
```

A drawing sent this way cannot read files or use the network; the compiler rejects it.

## Without the MCP server

Copy `drawings/src/starter.blood` to `drawings/src/my_poster.blood`, change its namespace to `drawings.my_poster` and its output path, and write your `draw`. It already has the `main` that loads the fonts and saves the image.

From the repository root:

```sh
blood check drawings
blood build drawings.my_poster.main -o out/my_poster.exe && ./out/my_poster.exe
```

`finish` prints one `issue ...` line per problem and then `saved <path> | <size> | <time>`.

## Rules

- Draw text with `text`, `text_box` or `text_on_path`. Never fake letters with shapes.
- Do not invent facts, prices, logos or quotes. Use what the user gave you, and mark placeholder data as such.
- If something is not in the API reference, it does not exist. Tell the user instead of approximating it silently.
