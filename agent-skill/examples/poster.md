# Poster

An event poster in the Swiss manner: one strong shape, one huge title, facts on a grid. The title sets the width, and everything else hangs from the same left edge.

```blood
pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {
    let s = visual.Scene.new(1080, 1350, move fonts)?
    let t = visual.Theme.of(.Swiss)
    let ink = visual.Paint.Solid(t.ink)
    s.background(.Solid(t.background))
    let page = s.frame().inset(76.0)

    // Quarter circles step down the page like notes on a staff.
    let cells = visual.Rect.new(page.x, page.y, page.w, 620.0).grid(3, 2, 0.0)
    for i in 0..6u64 {
        let c = cells[i]
        let r = std.f32.min(c.w, c.h)
        let color = if i % 4 == 0 { t.accent } else { t.ink }
        s.fill(visual.Path.wedge(visual.Point.at(c.x, c.y), r, r * 0.55, 0.0, 90.0), .Solid(color))
    }

    let style = visual.TextStyle { size: 100.0, ..t.display.clone() }
    let size = s.fonts().size_to_fit("Quartet", style, page.w)?
    let _ = s.text("Quartet", page.x - size * 0.05, 1010.0, t.display_at(size), ink)?
    s.rule(visual.Point.at(page.x, 1100.0), visual.Point.at(page.right(), 1100.0), t.ink, 4.0)

    let columns = visual.Rect.new(page.x, 1130.0, page.w, 140.0).columns(3, 32.0)
    let facts = ["Four players, one\nmoving stage", "Friday 21 May\nDoors 19:30", "Halle 5\nWerkstrasse 12"]
    for i in 0..3u64 {
        let _ = s.text_box(facts[i], columns[i], visual.TextStyle { size: 28.0, weight: 500, line_height: 1.35 }, ink)?
    }
    s
}
```
