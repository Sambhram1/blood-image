# API reference

Coordinates are pixels from the top left, `y` grows downwards, all lengths are `f32`. Angles are degrees, clockwise. Later calls draw on top.

## Blood in one minute

- `let` bindings can be reassigned; there is no `let mut`. Pass a `mut` parameter as `mut s`; a method call needs no marker.
- `f32` values need a decimal point: `40.0`, not `40`. Convert with `.to_f32()`, `.to_u32()`, `.to_u64()`.
- Type the first item of a number list: `[0.4f32, 0.6]`.
- `?` passes a failure on. Calls that load fonts or lay out text can fail, so they end in `?`.
- `let _ = expr` drops a result you do not need. Every other result must be used.
- A struct or path moves when you store it. Write `path.clone()` to use it again afterwards.
- A paint, style or path given to a drawing call is only borrowed, so you can reuse it.
- Enum values shorten to `.Center` where the type is known.
- Write helpers as `priv fn name(mut s: visual.Scene, ...) fails { visual.Error } { ... }`. Closures cannot be stored in variables.
- Loops: `for i in 0..5u32 { }`, `for p in points { }`. Lists: `[f(i) for i in 0..5u32]`.
- Text interpolation: `"${count} items"`.

## Scene

```text
visual.Scene.new(width: u32, height: u32, move fonts) -> Scene          fails
s.frame() -> Rect                                  the whole canvas
s.background(paint)
s.fill(path, paint)
s.fill_with(path, paint, FillRule, Blend)          .NonZero or .EvenOdd
s.stroke(path, paint, Stroke { width: 4.0 })
s.text(content, x, y, style, paint) -> TextBlock                        fails; y is the first baseline
s.text_box(content, area: Rect, style, paint) -> TextBlock              fails; wraps, starts at the top
s.text_on_path(content, path, offset, style, paint)                     fails
s.picture(canvas, frame: Rect)
s.backdrop_blur(path, sigma)                       blurs what is already drawn behind path
s.group(Layer { ... }) { mut g => ... }            draw on g inside; groups nest
s.fonts().size_to_fit(content, style, width) -> f32                     fails; the size at which text fills width
```

`TextBlock` has `width`, `height`, `ascent` and `lines`. Use `height` to place the next element.

```text
Layer { name: "", transform: Transform {}, opacity: 1.0, blend: .Normal, effects: [], clip: .None, mask: .None, bleeds: false }
```

A group draws its contents, then applies `effects` in order, `clip` (`.Some(path)`), `mask` (`.Some(paint)`, only its alpha counts), `opacity` and `blend`. Set `bleeds: true` when the contents leave the canvas on purpose.

## Paths

```text
visual.Path.rect(Rect)                      visual.Path.rounded_rect(Rect, radius)
visual.Path.rounded_rect_each(Rect, tl, tr, br, bl)
visual.Path.circle(x, y, r)                 visual.Path.ellipse(x, y, rx, ry)
visual.Path.ring(x, y, outer, inner)        visual.Path.wedge(center, outer, inner, start, sweep)
visual.Path.line(x0, y0, x1, y1)            visual.Path.polyline([Point])
visual.Path.polygon([Point])                visual.Path.spline([Point])   smooth curve through points
visual.Path.regular(x, y, r, sides)         visual.Path.star(x, y, outer, inner, points)
visual.Path.svg("M10 10 h80 v80 z")         fails; full SVG path syntax
```

Build by hand: `let p = visual.Path.new()`, then `p.move_to(x, y)`, `p.line_to(x, y)`, `p.quad_to(cx, cy, x, y)`, `p.cubic_to(c1x, c1y, c2x, c2y, x, y)`, `p.arc(center, radius, start, sweep)`, `p.close()`. Also `p.append(other)`, `p.transformed(t)`, `p.stroked(stroke)`, `p.bounds() -> Option<Rect>`.

A wedge or arc that starts at the top has `start: -90.0`.

```text
Stroke { width: 1.0, cap: .Butt | .Round | .Square, join: .Miter | .Round | .Bevel, miter_limit: 4.0, dash: [], dash_offset: 0.0 }
```

## Points, boxes, transforms

```text
visual.Point.at(x, y)      p.add(q)  p.sub(q)  p.scaled(k)  p.length()  p.lerp(q, t)
visual.Rect.new(x, y, w, h)      r.right()  r.bottom()  r.center()  r.union(o)
visual.Transform.move_by(x, y)   .scale_by(x, y)   .turn(deg)   .turn_about(point, deg)
t.then(next)  t.translate(x, y)  t.scale(x, y)  t.rotate(deg)  t.skew(xdeg, ydeg)
```

## Layout

```text
r.inset(by)                       r.pad(top, right, bottom, left)
r.columns(count, gap)             r.columns_by([2.0, 1.0], gap)
r.rows(count, gap)                r.rows_by([1.0, 3.0], gap)
r.grid(columns, rows, gap)        cell (column, row) is cells[row * columns + column]
r.row_of(widths, gap, Justify)    r.column_of(heights, gap, Justify)      Justify: Start, Center, End, SpaceBetween, SpaceEvenly
r.place(w, h, Anchor)             Anchor: TopLeft, Top, TopRight, Left, Center, Right, BottomLeft, Bottom, BottomRight
r.fit(aspect)                     r.cover(aspect)
r.cut_top(size) -> (cut, rest)    r.cut_left(size) -> (cut, rest)
```

## Paints and colours

See `colors.md`. The short form: `visual.Paint.of(0x38BDF8)`, `visual.Paint.Solid(color)`, `visual.Color.of(0x38BDF8)`, `color.faded(0.5)`.

## Themes and components

```text
let t = visual.Theme.of(.Swiss)      fields: background surface ink muted accent accent_two line (Color),
                                     display body label (TextStyle), radius border (f32), depth (effects)
t.display_at(size)  t.body_at(size)  t.label_at(size)  -> TextStyle      style.aligned(.Right)
visual.Theme { accent: visual.Color.of(0xFF5500), ..visual.Theme.of(.Swiss) }

s.card(area, t)                                       panel in the theme's surface, border and shadow
s.glass(area, radius, sigma, tint)                    frosted panel
s.outline(area, radius, paint, width)                 s.rule(from, to, color, width)
s.badge(text, x, y, style, fill, ink) -> Rect         fails; x, y is the top left
s.button(text, area, t, size)                         fails
s.centered(text, area, style, paint)                  fails; one optically centred line
s.glow_field([colors], seed, opacity)                 s.film_grain(amount, seed)
s.grid_lines(area, step, color, width)                s.dot_grid(area, step, radius, color)
```

Presets: Minimalist, Swiss, Editorial, Luxury, Brutalist, Fintech, Technology, Corporate, Retro, Futuristic, Cinematic, Glass.

## Output

`visual.finish(scene, path)` renders, saves and prints issues. `visual.finish_with(scene, path, visual.RenderOptions { quality: .Best, scale: 2.0, supersample: 1 })` controls quality. The extension picks the format: `.png`, `.jpg`, `.webp`, `.bmp`.

`scene.save_svg(path)` writes vectors with text as outlines. It fails with `NotInSvg` if the scene uses effects, masks, textures, conic gradients, pictures or backdrop blur.

Lower level: `scene.render()`, `scene.render_with(options)`, `canvas.save(path)`, `visual.Canvas.read(path)`, `scene.inspect(canvas)`, `scene.overlay(canvas)`.

## Limits

- Canvas sides up to 32768 px and 67,108,864 pixels in total.
- Text runs left to right, without ligatures, Arabic or Indic shaping, or colour emoji. A character that the font lacks is reported as `MissingGlyph`.
- Only TrueType outlines and static fonts load. No `.otf` with CFF outlines, no variable font instances.
- `backdrop_blur` inside a group with its own opacity, blend, effects, clip or mask only sees what that group drew.
- No GPU renderer.
