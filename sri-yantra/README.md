# Golden Sri Yantra (Shree Yantra) — SVG assets

Vector Sri Yantra built for the **Auric Bloom** logo. All SVGs are
transparent-background and gold, ready to import into Canva (Uploads → drag in)
and scale without quality loss.

## Files
| File | What it is | Use when |
|------|-----------|----------|
| `sri-yantra-medallion.svg` | Triangles + small lotus ring + circles (circular) | **Best match** for the existing Auric Bloom centerpiece |
| `sri-yantra-full.svg` | Traditional yantra incl. square *bhupura* with gates | You want the complete classical diagram |
| `sri-yantra-core.svg` | The 9 interlocking triangles + bindu only | You only need the geometry, no rings |
| `*-flat.svg` | Same shapes in **solid** gold (`#CFA23A`) | Easiest to recolor inside Canva |

The non-flat files use a vertical gold **gradient** (`#F7E7A6 → #D9B44A → #9C7A28`).

## Regenerating / editing
Everything is parametric in `gen.py` (triangle coordinates, petal counts,
stroke weight, gold tones). Edit and run:

```bash
pip install cairosvg          # only needed for PNG previews
python3 gen.py                # writes the .svg files
```

## Honest note on accuracy
These are tuned to read as a clean, balanced, recognizable Sri Yantra at logo
scale. They are **not** a mathematically "perfect" construction — i.e. the 18
triple-intersection (*marma*) points of the nine triangles are not all provably
concurrent, which is a genuinely hard geometry problem. For a logo this is not
noticeable; for ritual/ritually-exact use, a dedicated geometric construction
would be required.
