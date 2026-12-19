"""Behance profile banner — 3200x410, the size Behance recommends.

Behance crops the banner from the sides on narrower viewports, so the type is
kept inside a centred safe zone rather than spread across the full width.

Same visual language as the GitHub header: a faint topographic contour field
behind editorial serif type. Deliberately brief — a name and one line.
"""

import os

from contours import contour_paths
from gen_art import THEMES

W, H = 3200, 410


def banner(theme):
    t = THEMES[theme]

    # Centre the box from the name's cap-top to the subtitle's descender.
    cap, below = 67, 61
    name_y = (H - (cap + below)) / 2 + cap
    sub_y = name_y + 56

    return "".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="Shubham Neupane">',
        f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
        contour_paths(W, H, t["texture"], step=7, levels=7, seed=11),
        f'<text x="{W//2}" y="{name_y:.0f}" text-anchor="middle" '
        f'font-family="Georgia, \'Times New Roman\', serif" font-size="96" '
        f'letter-spacing="16" fill="{t["ink"]}">SHUBHAM NEUPANE</text>',
        f'<text x="{W//2}" y="{sub_y:.0f}" text-anchor="middle" '
        f'font-family="Helvetica, Arial, sans-serif" font-size="22" '
        f'letter-spacing="9" fill="{t["sub"]}">'
        'PRODUCT MANAGER &#183; KATHMANDU</text>',
        '</svg>',
    ])


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    for theme in ("dark", "light"):
        path = f"assets/behance-banner-{theme}.svg"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(banner(theme))
        print(f"wrote {path} ({os.path.getsize(path):,} bytes)")
