#!/usr/bin/env python3
"""Build site/img/ghl-app-panel.webp from the owner's 12/23 capture of the
Lead Reactivation app inside GoHighLevel (ghl-app-in-ghl-2026-12-23.png,
2616x1175, kept untouched as the source).

Two edits, both owner-directed 12/23:
  1. Redact the address line under "Hayes Systems" in the account switcher
     ("kind of a doxx"): paint it in the switcher box's own fill so the
     name, avatar and chevrons stay. Nothing else in the frame is touched.
  2. Tighten the frame: drop the empty strip between the sidebar and the
     app panel (splice; both sides are flat page background, so the join is
     pixel-identical), the dead space right of the panel, and the empty
     bottom. The sidebar ends after its "AI Studio" row.

Run from site/:  python3 sketches/010-site-redesign-depth/make-ghl-app-panel.py
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "ghl-app-in-ghl-2026-12-23.png"
OUT = HERE.parent.parent / "img" / "ghl-app-panel.webp"

# geometry measured on the source, in source pixels
SWITCH_FILL = (75, 85, 99)          # the account switcher box's fill
REDACT = (54, 106, 200, 122)        # x0, y0, x1, y1 of the address line (text 56..196 x 108..120)
RED_CHECK_X = 210                   # a fill-only column in the same rows, used to verify the fill
SIDEBAR_KEPT = (0, 0, 330, 642)     # sidebar (0-268) + 61px of background
PANEL_KEPT = (822, 0, 2080, 642)    # 59px of background, panel (881-2012), 68px margin
OUT_WIDTH = 2000

im = Image.open(SRC).convert("RGB")
px = im.load()

# 1. redaction: every row of the band must be plain fill at the check column
for y in range(REDACT[1], REDACT[3] + 1):
    assert px[RED_CHECK_X, y] == SWITCH_FILL, f"row {y} is not plain fill at x={RED_CHECK_X}"
for y in range(REDACT[1], REDACT[3] + 1):
    for x in range(REDACT[0], REDACT[2] + 1):
        px[x, y] = SWITCH_FILL

# 2. crop + splice
left = im.crop(SIDEBAR_KEPT)
right = im.crop(PANEL_KEPT)
composed = Image.new("RGB", (left.width + right.width, left.height), (246, 246, 246))
composed.paste(left, (0, 0))
composed.paste(right, (left.width, 0))
cpx = composed.load()
seam_bad = sum(1 for y in range(composed.height) if cpx[left.width - 1, y] != cpx[left.width, y])
assert seam_bad == 0, f"{seam_bad} seam rows differ"

height = round(composed.height * OUT_WIDTH / composed.width)
final = composed.resize((OUT_WIDTH, height), Image.LANCZOS)
final.save(OUT, "WEBP", quality=85, method=6)
print(f"wrote {OUT} {final.width}x{height} from {composed.width}x{composed.height}; seam rows differing: {seam_bad}")
