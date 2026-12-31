# Editorial

A feature opener: a wide serif headline, a short standfirst and two columns of text. The hierarchy is all type; one rule and one colour block do the rest.

```blood
pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {
    let s = visual.Scene.new(1200, 1500, move fonts)?
    let t = visual.Theme.of(.Editorial)
    let ink = visual.Paint.Solid(t.ink)
    s.background(.Solid(t.background))

    // Layered tides, darkest in front, drawn from one noise field.
    let field = visual.Texture { kind: .Fbm, scale: 520.0, seed: 12 }
    let tones = [visual.Color.of(0x8FB3AA), visual.Color.of(0x5C8A82), visual.Color.of(0x2F4A43)]
    let sky = visual.Rect.new(0.0, 0.0, 1200.0, 560.0)
    s.fill(visual.Path.rect(sky), visual.Paint.across(sky, 180.0, visual.stops([visual.Color.of(0xE9C9A4), visual.Color.of(0xF1DFC6)])))
    s.group(visual.Layer { name: "tides", clip: .Some(visual.Path.rect(sky)) }) { mut g =>
        for i in 0..3u64 {
            let points = [visual.Point.at(x.to_f32() * 60.0 - 30.0, 250.0 + i.to_f32() * 110.0 + (field.value(x.to_f32() * 60.0, i.to_f32() * 400.0, 1.0) - 0.5) * 260.0) for x in 0..22u32]
            let wave = visual.Path.spline(points)
            wave.line_to(1230.0, 600.0)
            wave.line_to(-30.0, 600.0)
            wave.close()
            g.fill(wave, .Solid(tones[i]))
        }
    }

    let page = visual.Rect.new(90.0, 640.0, 1020.0, 780.0)
    let head = s.text_box("The town that moved with the tide", page, visual.TextStyle { size: 104.0, line_height: 1.02, ..t.display.clone() }, ink)?
    let y = page.y + head.height + 40.0
    s.rule(visual.Point.at(page.x, y), visual.Point.at(page.right(), y), t.ink, 2.0)
    let columns = visual.Rect.new(page.x, y + 36.0, page.w, 1420.0 - y - 36.0).columns_by([0.8, 1.0, 1.0], 44.0)
    let _ = s.text_box("Every spring, forty houses are lifted onto rollers.", columns[0], visual.TextStyle { family: "Visual Serif", italic: true, size: 36.0, line_height: 1.25 }, .Solid(t.accent))?
    let body = visual.TextStyle { size: 23.0, line_height: 1.55 }
    let _ = s.text_box("The first to go is always the bakery. It is the lightest building on the shore, and its owner likes to be early. By noon the ovens are warm again, eighty metres further inland.", columns[1], body, ink)?
    let _ = s.text_box("Nobody here calls it a crisis. The sea takes a street, and the street takes a field. What the maps call erosion, the harbour master calls a timetable.", columns[2], body, ink)?
    s
}
```
