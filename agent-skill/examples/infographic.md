# Infographic

The title states the finding. One chart dominates, and only the bar that proves the title has the accent colour. Bar lengths come from the data.

```blood
pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {
    let s = visual.Scene.new(1080, 1080, move fonts)?
    let t = visual.Theme.of(.Corporate)
    let ink = visual.Paint.Solid(t.ink)
    s.background(.Solid(t.background))
    let page = s.frame().inset(80.0)

    let head = s.text_box("Most support tickets are about signing in", visual.Rect.new(page.x, page.y, 800.0, 180.0), t.display_at(64.0), ink)?
    let _ = s.text("Share of tickets by topic, sample data", page.x, page.y + head.height + 40.0, t.body_at(24.0), .Solid(t.muted))?

    let top = page.y + head.height + 90.0
    let rows = visual.Rect.new(page.x, top, page.w, page.bottom() - top).rows(5, 26.0)
    let names = ["Signing in", "Billing", "Exports", "Mobile app", "Other"]
    let shares = [46.0f32, 21.0, 14.0, 11.0, 8.0]
    let longest = page.w - 240.0 - 110.0
    for i in 0..5u64 {
        let r = rows[i]
        let first = i == 0
        let bar = visual.Rect.new(r.x + 240.0, r.y + 8.0, longest * shares[i] / shares[0], r.h - 16.0)
        let middle = r.y + r.h / 2.0
        let _ = s.text(names[i], r.x, middle + 11.0, visual.TextStyle { size: 31.0, weight: if first { 700 } else { 400 } }, ink)?
        s.fill(visual.Path.rounded_rect_each(bar, 0.0, 8.0, 8.0, 0.0), .Solid(if first { t.accent } else { t.accent.mix(t.background, 0.72) }))
        let _ = s.text("${shares[i].to_u32()}%", bar.right() + 18.0, middle + 13.0, visual.TextStyle { size: 36.0, weight: 600 }, ink)?
    }
    s
}
```
