# Quality checklist

Open the image. Do not judge from the code.

## Mechanical, reported by validation

| Issue | Meaning | Fix |
|---|---|---|
| `TextOverflow` | Text is larger than its box, or longer than its path | Shorten it, enlarge the box, reduce the size |
| `TextOffCanvas` | Part of a text is outside the image | Move it, or change `align` |
| `MissingGlyph` | The font lacks a character | Change the character or family |
| `OffCanvas` | A shape is completely outside | Remove it, or set `bleeds: true` on its group |
| `EmptyShape` | A path has no area to draw | Check its points |
| `Blank` | Every pixel has the same colour | Nothing visible was drawn |

Validation does **not** see text overlapping text, low contrast, uneven gaps or a weak design. You have to.

## By eye

- [ ] At thumbnail size, the main element and the message still work.
- [ ] There is a clear first, second and third thing to look at.
- [ ] No text touches or crosses another element by accident. Check descenders and badges.
- [ ] Every text is readable against what is behind it, including over gradients and pictures.
- [ ] Edges that look almost aligned are aligned.
- [ ] Margins match, and nothing crowds the edge.
- [ ] No line ends with a single leftover word.
- [ ] Shadows share one light direction.
- [ ] Spelling, numbers, dates and names match what the user gave.
- [ ] Bars, arcs and areas are proportional to their values, and axes start where they claim to.
- [ ] Nothing is there only to fill space.

## Final render

- `.png` for graphics and text, `.jpg` for photo-like images, `.webp` for the web.
- `quality: best` for final art with many thin or nearly horizontal lines. `standard` is enough otherwise.
- `supersample: 2` when fine textures shimmer. It takes about four times as long.
