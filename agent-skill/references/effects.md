# Effects

Effects belong to a group and run over its finished contents, in order:

```text
s.group(visual.Layer { effects: [.DropShadow { dx: 0.0, dy: 24.0, sigma: 30.0, color: visual.Color.rgba(0.0, 0.0, 0.1, 0.3) }] }) { mut g =>
    g.fill(path, paint)
}
```

| Effect | Fields |
|---|---|
| `Blur` | `sigma` |
| `BoxBlur` | `radius` |
| `MotionBlur` | `length`, `angle` |
| `DropShadow`, `InnerShadow` | `dx`, `dy`, `sigma`, `color` |
| `OuterGlow`, `InnerGlow` | `sigma`, `color`, `strength` (default 1.0) |
| `Sharpen` | `sigma` (1.0), `amount` (0.5) |
| `Adjust` | `brightness` (0.0, added), `contrast` (1.0), `saturation` (1.0) |
| `Grain` | `amount`, `seed` (1) |
| `Vignette` | `amount`, `inner` (0.4) |
| `Displace` | `texture`, `amount` |

`sigma` is the Gaussian's standard deviation. A CSS or Figma blur of 40 is `sigma: 20.0`.

## Recipes

- **Soft card shadow:** `dy: 18, sigma: 24, alpha 0.14`, plus a contact shadow `dy: 2, sigma: 3, alpha 0.1`. Tint both with the background's hue.
- **Shadow on a floor:** fill a flat ellipse with a gradient to transparent and `Blur` it. A drop shadow looks like a sticker.
- **Rounded volume:** `InnerShadow` with `dx` and `dy` pointing away from the light and `sigma` about a fifth of the radius.
- **Frosted glass:** `s.glass(area, 36.0, 20.0, visual.Color.rgba(1.0, 1.0, 1.0, 0.12))` over something colourful. Over a flat colour it does nothing.
- **Film look:** `s.film_grain(0.05, 1)` as the last call. It also hides banding in dark gradients.
- **Wobbly ink or water:** `Displace { texture: visual.Texture { kind: .Fbm, scale: 80.0 }, amount: 12.0 }`.
- **Fade out:** a `mask` on the layer, `.Some(visual.Paint.across(r, 180.0, visual.stops([visual.Color.gray(1.0), visual.Color.transparent()])))`.

Each group with effects works on a full-size layer, so a handful of groups is fine and hundreds are slow. Put many shapes with the same effect in one group.
