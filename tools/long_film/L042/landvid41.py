"""python3 landvid41.py VIDEO OUT.jpg label:t:x0,y0,x1,y1 ...  crops (fractions) of the render just before (t - 0.12), at
(t + 0.04) and after (t + 0.45) a word: a figure must show "?" (or nothing) before, the value at once, nothing in between."""
import io, subprocess, sys
from PIL import Image, ImageDraw
V, OUT = sys.argv[1], sys.argv[2]
rows = []
for arg in sys.argv[3:]:
    lab, t, box = arg.split(":")
    t = float(t); x0, y0, x1, y1 = [float(v) for v in box.split(",")]
    tiles = []
    for dt in (-0.12, 0.04, 0.45):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t + dt:.3f}", "-i", V, "-frames:v", "1", "-f", "image2pipe",
                              "-vcodec", "png", "-"], capture_output=True, check=True).stdout
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        W, H = im.size
        c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
        c = c.resize((400, int(400 * c.height / c.width)))
        d = ImageDraw.Draw(c); d.rectangle([0, 0, 170, 16], fill=(0, 0, 0)); d.text((3, 2), f"{lab} {t + dt:.2f}", fill=(255, 255, 0))
        tiles.append(c)
    rows.append(tiles)
h = max(t.height for r in rows for t in r)
S = Image.new("RGB", (1200, h * len(rows)))
for i, r in enumerate(rows):
    for j, t in enumerate(r):
        S.paste(t, (j * 400, i * h))
S.save(OUT, quality=88); print(OUT, len(rows))
