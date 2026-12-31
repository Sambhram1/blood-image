# Typography

```text
visual.TextStyle { family: "Inter", weight: 400, italic: false, size: 16.0, line_height: 1.25,
                   letter_spacing: 0.0, word_spacing: 0.0, align: .Left, kerning: true }
```

Spacing is in ems, so it scales with the size. `line_height` multiplies the size.

| Family | Weights | Use |
|---|---|---|
| `Inter` | 300, 400, 500, 600, 700, 900 | Interfaces, posters, data |
| `Visual Serif` | 400, 700, 900, italic 400 | Editorial, luxury, retro |
| `JetBrains Mono` | 400, 700 | Technical labels, code, figures in columns |

An unlisted weight picks the nearest one. An unlisted family is an error that lists what is available.

## Settings that work

| Role | Size on a 1080 px canvas | Letter spacing | Line height |
|---|---|---|---|
| Headline | 90 to 260 | -0.02 to -0.045 | 0.9 to 1.08 |
| Subhead | 34 to 56 | -0.01 | 1.2 |
| Body | 22 to 30 | 0 | 1.4 to 1.6 |
| Small capitals label | 16 to 22 | 0.08 to 0.3 | 1.3 |

- Below 18 px on a 1080 px canvas, text is unreadable on a phone.
- Make neighbouring levels differ by at least 1.6 times in size, or by weight. Near-equal sizes look like a mistake.
- Use one family, or a serif with a sans. Two similar sans families look accidental.
- Keep body lines between 35 and 70 characters.

## Fitting text

```text
let style = visual.TextStyle { weight: 900, letter_spacing: -0.04 }
let size = s.fonts().size_to_fit("ONE LINE", style, page.w)?
let _ = s.text("ONE LINE", page.x, 300.0, visual.TextStyle { size, ..style }, ink)?
```

`text_box` wraps at spaces. If the text does not fit it is still drawn, and validation reports `TextOverflow` with the space it needs. Shorten the copy, enlarge the box or reduce the size.

Place what follows from the measured height:

```text
let head = s.text_box(title, area, display, ink)?
let next_y = area.y + head.height + 32.0
```

## Alignment

`x` in `text` is the left edge, the middle or the right edge, following `align`. `text_box` aligns inside its area.

Large glyphs carry side space, so a big headline looks indented next to small text on the same `x`. Move it left by about 0.03 to 0.06 of its size.

Use `centered` for one line inside a button, badge or circle. It centres by capital height, which looks right; line boxes do not.

## Text on a curve

```text
let arc = visual.Path.new()
arc.arc(visual.Point.at(540.0, 540.0), 400.0, -150.0, 120.0)
s.text_on_path("AROUND THE EDGE", arc, 0.0, visual.TextStyle { size: 30.0, letter_spacing: 0.2, align: .Center }, ink)?
```

A positive sweep sets text on the outside, reading clockwise.
