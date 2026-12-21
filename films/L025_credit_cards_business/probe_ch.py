"""Probe one chapter: a still per line (taken when the line's hits have landed) on ONE contact sheet.

    python3 films/L025_credit_cards_business/probe_ch.py 3                 # chapter 3 -> out/contact_ch03.jpg
    python3 films/L025_credit_cards_business/probe_ch.py 3 --extra 201.5,214   # more times (pushed-in moments, mid-whip)
    python3 films/L025_credit_cards_business/probe_ch.py 0 --times 0,5,12  # any times -> out/contact_custom.jpg
    python3 films/L025_credit_cards_business/probe_ch.py 7                 # the finale (lines 108-109 + last frame) -> out/contact_ch07.jpg

Each tile: line id, time, and a magenta line at 74 % of the height: everything that must be read sits ABOVE it
(the burned captions take the band below). Tiles are 640 x 360; open the sheet with the Read tool and LOOK.
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
import os  # noqa: E402
PROJ = pathlib.Path(os.environ.get("L025_PROJECT", str(HERE)))   # (stage 1: a scratch copy with an estimated timing)
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "cinematic-film" / "scripts"))
from PIL import Image, ImageDraw, ImageFont     # noqa: E402

LINES = {1: (1, 20), 2: (21, 37), 3: (38, 50), 4: (51, 72), 5: (73, 90), 6: (91, 107), 7: (108, 109)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapter", type=int)
    ap.add_argument("--extra", default="")
    ap.add_argument("--times", default="")
    ap.add_argument("--cols", type=int, default=4)
    a = ap.parse_args()
    import render                                # the skill's render.py (make() builds the film + renderer)
    film, r, _ = render.make(PROJ, "1280x720")
    seg = {s["id"]: s for s in json.loads((PROJ / "audio" / "timing.json").read_text())["segments"]}
    shots = []
    if a.times:
        shots = [(f"t={float(t):.2f}", float(t)) for t in a.times.split(",")]
        name = "contact_custom.jpg"
    else:
        lo, hi = LINES[a.chapter]
        if a.chapter == 1:
            shots.append(("frame 0", 0.0))
        for i in range(lo, hi + 1):
            shots.append((f"line {i}", max(seg[i]["start"] + 0.3, seg[i]["end"] - 0.25)))
        if a.chapter in (6, 7):
            shots.append(("last frame -2.5s", film.duration - 2.5))
        shots += [(f"extra {float(t):.2f}", float(t)) for t in a.extra.split(",") if t.strip()]
        shots.sort(key=lambda s: s[1])
        name = f"contact_ch{a.chapter:02d}.jpg"
    tw, th, cols = 640, 360, a.cols
    rows = (len(shots) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    for k, (label, t) in enumerate(shots):
        im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.line([(0, th * 0.74), (tw, th * 0.74)], fill=(255, 0, 255), width=1)
        d.rectangle([0, 0, 190, 24], fill=(0, 0, 0)); d.text((5, 2), f"{label}  {t:.1f}s", fill=(255, 255, 0), font=font)
        sheet.paste(im, ((k % cols) * tw, (k // cols) * th))
    out = PROJ / "out" / name
    out.parent.mkdir(exist_ok=True)
    sheet.save(out, quality=88)
    print(out, f"({len(shots)} stills)")


if __name__ == "__main__":
    main()
