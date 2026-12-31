# Composition

## Start with one decision

Finish this sentence: "Someone glancing for one second should notice ___." That element gets the most size, contrast or empty space. Everything else is quieter.

## Build the page

1. Set a margin of 6 to 9 percent of the shorter side: `let page = s.frame().inset(80.0)`.
2. Cut the page into regions with `cut_top`, `cut_left`, `columns_by` and `rows_by`. Take every coordinate from a region, so that a change moves everything with it.
3. Pick one spacing unit, such as 8 px, and use its multiples: 8, 16, 24, 40, 64, 104.
4. Align edges. Text, rules and cards that nearly share an edge must share it exactly.

## Arrangements

| Arrangement | Good for |
|---|---|
| One object in the middle third, small text at the edge | Exhibitions, products, luxury |
| Huge headline cropped to the margins, small facts below | Events, announcements |
| Text left, object right, about 45 to 55 | Product launches |
| Title, one dominant chart, then two supporting panels | Infographics |
| Full-bleed scene, masthead above, cover lines below | Magazine covers |
| Diagonal or radial movement from one corner | Music, sport |

## Things that make a design look generated

- Everything centred with equal gaps.
- A card around every item. Space and alignment group things without boxes.
- Purple-to-blue gradients, glows and glass used by default instead of for a reason.
- Decorative circles in corners with no link to the subject.
- Three equal features with an icon each, when the content is not three equal things.
- Copy that says nothing, such as "Elevate your experience". Use the real words.

## Depth

Pick one light direction and keep it for every shadow. Use a wide, faint shadow for height and a small, tighter one for contact. Flat styles such as Swiss need neither.

## Formats

| Use | Size |
|---|---|
| Square post | 1080 x 1080 |
| Portrait post | 1080 x 1350 |
| Story | 1080 x 1920 |
| Presentation or header | 1920 x 1080 |
| Print-like poster | 2160 x 3840, or a 1080-wide design with `scale: 2.0` |
