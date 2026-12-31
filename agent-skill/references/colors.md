# Colours

```text
visual.Color.of(0x38BDF8)               visual.Color.hex("#38BDF8CC")?     fails on bad text
visual.Color.rgba(r, g, b, a)           0.0 to 1.0
visual.Color.hsl(hue, saturation, lightness)      visual.Color.hsv(hue, saturation, value)
visual.Color.gray(0.9)                  visual.Color.transparent()
c.faded(0.5)                            multiplies alpha
c.mix(other, 0.3)                       perceptual mix (Oklab)
c.contrast(other)                       WCAG ratio, 1 to 21
c.readable_ink()                        near-black or white, whichever reads better on c
```

## Paints

```text
visual.Paint.of(0x38BDF8)               visual.Paint.Solid(color)
visual.Paint.across(rect, 180.0, stops) linear over a box; 180 runs top to bottom, 90 left to right
visual.Paint.linear(from, to, stops)
visual.Paint.radial(center, radius, stops)
visual.Paint.conic(center, start, stops)
visual.Paint.textured(texture, stops)   see textures.md
```

Stops: `visual.stops([color, color, color])` spaces them evenly. For exact positions write `[visual.Stop { at: 0.0, color: a }, visual.Stop { at: 0.7, color: b }]`.

Add `.mixed_in(.Oklab)` when a gradient between two hues turns grey in the middle. For a fade to nothing, end on the same colour with zero alpha, `c.faded(0.0)`.

An off-centre highlight on a sphere needs the full form:

```text
visual.Paint.Radial { center, radius: 230.0, focus: visual.Point.at(cx - 80.0, cy - 90.0), stops: visual.stops([light, base, dark]), mix: .Oklab }
```

## Choosing a palette

- One background, one ink, one accent. Add a second accent only when it means something else.
- Give the accent under a tenth of the area. Its rarity is what makes it work.
- Tint neutrals towards the accent's hue. Pure grey beside a warm colour looks dirty.
- Body text needs a contrast ratio of 4.5, large text 3. Check with `contrast`.
- In charts, colour the one series that matters and make the rest a pale tint of it. Never rely on red against green alone.

## Blend modes

`Normal, Multiply, Screen, Overlay, SoftLight, HardLight, Difference, Darken, Lighten, ColorDodge, ColorBurn, Add`. Set them on a `Layer` or in `fill_with`. `Multiply` suits shadows and ink on paper, `Screen` and `Add` light, `SoftLight` texture over colour.

Compositing happens in sRGB, as in CSS and most design tools.
