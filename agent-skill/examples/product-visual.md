# Product visual

A drawn object needs one light. Here it comes from the upper left: the highlight sits there, the inner shadow lies opposite, and the floor shadow falls away from it.

```blood
pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {
    let s = visual.Scene.new(1080, 1350, move fonts)?
    let ink = visual.Paint.of(0x20301F)
    s.background(visual.Paint.across(s.frame(), 180.0, visual.stops([visual.Color.of(0xE6EBDD), visual.Color.of(0xC9D4BC)])))

    // Floor shadow first, so that the bottle stands on it.
    s.group(visual.Layer { name: "floor shadow", effects: [.Blur { sigma: 20.0 }] }) { mut g =>
        g.fill(visual.Path.ellipse(590.0, 1010.0, 230.0, 30.0), .Solid(visual.Color.rgba(0.1, 0.16, 0.08, 0.5)))
    }
    let body = visual.Rect.new(400.0, 440.0, 280.0, 570.0)
    s.group(visual.Layer { name: "bottle", effects: [.InnerShadow { dx: -26.0, dy: -10.0, sigma: 24.0, color: visual.Color.rgba(0.03, 0.1, 0.04, 0.6) }] }) { mut g =>
        g.fill(visual.Path.rounded_rect_each(body, 96.0, 96.0, 34.0, 34.0), visual.Paint.across(body, 90.0, visual.stops([visual.Color.of(0x6F9A63), visual.Color.of(0x477541), visual.Color.of(0x2C5230)])))
    }
    let cap = visual.Rect.new(482.0, 330.0, 116.0, 116.0)
    s.fill(visual.Path.rounded_rect(cap, 14.0), visual.Paint.across(cap, 90.0, visual.stops([visual.Color.of(0x4B4A44), visual.Color.of(0x8C8A80), visual.Color.of(0x2A2925)])))
    // The window's reflection.
    s.group(visual.Layer { name: "highlight", effects: [.Blur { sigma: 5.0 }], opacity: 0.55 }) { mut g =>
        g.fill(visual.Path.rounded_rect(visual.Rect.new(430.0, 540.0, 20.0, 380.0), 10.0), visual.Paint.of(0xFFFFFF))
    }
    let label = visual.Rect.new(400.0, 640.0, 280.0, 210.0)
    s.fill(visual.Path.rect(label), visual.Paint.across(label, 90.0, visual.stops([visual.Color.of(0xF6F2E6), visual.Color.of(0xFFFDF5), visual.Color.of(0xCFC9B8)])))
    s.centered("Fern", visual.Rect.new(400.0, 670.0, 280.0, 90.0), visual.TextStyle { family: "Visual Serif", size: 76.0 }, ink)?
    s.centered("hand wash, 300 ml", visual.Rect.new(400.0, 770.0, 280.0, 40.0), visual.TextStyle { size: 20.0 }, ink)?

    let title = visual.TextStyle { family: "Visual Serif", size: 92.0, align: .Center }
    let _ = s.text("Smells like after rain", 540.0, 210.0, title, ink)?
    let _ = s.text("Moss, wet stone and a little mint", 540.0, 1190.0, visual.TextStyle { size: 30.0, align: .Center }, ink)?
    s.film_grain(0.035, 4)
    s
}
```
