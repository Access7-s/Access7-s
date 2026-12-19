"""Generate the profile header SVG (light and dark).

A faint topographic contour field behind editorial serif type. The contours
are real isolines — see contours.py. Output is committed to the repo so no
third-party service can break the profile.
"""

import os

from contours import contour_paths

W = 1200

THEMES = {
    "light": dict(bg="#FFFFFF", ink="#171717", texture="#E9E9E9", sub="#6A6A6A"),
    "dark":  dict(bg="#0D1117", ink="#E6EDF3", texture="#1B2029", sub="#8B949E"),
}


def header(theme):
    t = THEMES[theme]
    h = 220

    # The text block runs from the name's cap-top to the last line's
    # descender. Centring that box (rather than the baselines) is what makes
    # the space above and below come out equal.
    cap, block = 35, 92
    name_y = (h - block) / 2 + cap
    sub1_y = name_y + 32
    sub2_y = name_y + 54

    return "".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
        f'viewBox="0 0 {W} {h}" role="img" aria-label="Shubham Neupane">',
        f'<rect width="{W}" height="{h}" fill="{t["bg"]}"/>',
        # Topographic contours: real isolines through a seeded smooth field.
        contour_paths(W, h, t["texture"], step=5, levels=9, seed=11),
        f'<text x="{W//2}" y="{name_y:.0f}" text-anchor="middle" '
        f'font-family="Georgia, \'Times New Roman\', serif" font-size="50" '
        f'letter-spacing="7" fill="{t["ink"]}">SHUBHAM NEUPANE</text>',
        f'<text x="{W//2}" y="{sub1_y:.0f}" text-anchor="middle" '
        f'font-family="Helvetica, Arial, sans-serif" font-size="14" '
        f'letter-spacing="4.5" fill="{t["sub"]}">'
        'TECHNICAL PRODUCT MANAGER &#183; PRODUCT OWNER</text>',
        f'<text x="{W//2}" y="{sub2_y:.0f}" text-anchor="middle" '
        f'font-family="Helvetica, Arial, sans-serif" font-size="12" '
        f'letter-spacing="3" fill="{t["sub"]}">'
        'CO-FOUNDER, AURORA STUDIOS &#183; KATHMANDU, NEPAL</text>',
        '</svg>',
    ])


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    for theme in ("light", "dark"):
        path = f"assets/header-{theme}.svg"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(header(theme))
        print(f"wrote {path} ({os.path.getsize(path):,} bytes)")
