"""Asset preparation only (never used at render time): cut static, Latin-subset instances from
the upstream OFL variable fonts, because Blood's text.font 0.1 cannot apply variation axes.

Usage: uv run --with fonttools python tools/prepare_fonts.py SOURCE_DIR OUTPUT_DIR
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

NAMES = {300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 900: "Black"}
JOBS = [("Inter", w, {"opsz": o}) for w, o in [(300, 24), (400, 18), (500, 18), (600, 24), (700, 28), (900, 32)]]
JOBS += [("PlayfairDisplay", w, {}) for w in (400, 700, 900)]
JOBS += [("PlayfairDisplay-Italic", 400, {}), ("JetBrainsMono", 400, {}), ("JetBrainsMono", 700, {})]
# Playfair Display's licence reserves its name, so modified copies must be called something else.
RENAMED = {"PlayfairDisplay": "VisualSerif", "PlayfairDisplay-Italic": "VisualSerif-Italic"}
UNICODES = [*range(0x20, 0x7F), *range(0xA0, 0x180), 0x20AC, 0x20B9, 0x2122, 0x2212, 0x00D7,
            *range(0x2010, 0x2027), 0x2030, 0x2032, 0x2033, 0x2039, 0x203A, *range(0x2190, 0x219A),
            0x2264, 0x2265, 0x221E, 0x25CF, 0x25A0, 0x25B2, 0x2713]


def make(job):
    source, output, (stem, weight, axes) = job
    font = instancer.instantiateVariableFont(TTFont(source / f"{stem}.ttf"), {"wght": weight, **axes})
    options = subset.Options(layout_features=["kern"], hinting=False, name_IDs=["*"], notdef_outline=True)
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=UNICODES)
    cutter.subset(font)
    font["OS/2"].usWeightClass = weight
    if stem in RENAMED:
        for record in font["name"].names:
            text = record.toUnicode()
            if record.nameID in (1, 3, 4, 6, 16, 21, 25):
                compact = record.nameID == 6
                text = text.replace("Playfair Display", "Visual Serif").replace("PlayfairDisplay", "VisualSerif" if compact else "Visual Serif")
                record.string = text
        stem = RENAMED[stem]
    path = output / f"{stem}-{NAMES[weight]}.ttf"
    font.save(path)
    return f"{path.name} {path.stat().st_size}"


if __name__ == "__main__":
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=4) as pool:
        print("\n".join(pool.map(make, [(src, out, j) for j in JOBS])))
