"""python3 frames_exact33.py VIDEO OUT.jpg T0 t,t,... [cols]  frames picked by FRAME NUMBER (round((t - T0) * 30)) from a
draft rendered from film time T0 (exact; ffmpeg's -ss seek can land on a neighbouring frame in the concatenated drafts).
Labels show the film time."""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont
vid, out, T0 = sys.argv[1], sys.argv[2], float(sys.argv[3])
ts = [float(x) for x in sys.argv[4].split(",")]
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 4
ns = [round((t - T0) * 30) for t in ts]
tw, th = 480, 270
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
with tempfile.TemporaryDirectory() as td:
    sel = "+".join(f"eq(n\\,{n})" for n in sorted(set(ns)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-vf", f"select={sel}", "-vsync", "0",
                    os.path.join(td, "f_%04d.png")], check=True)
    files = sorted(os.listdir(td))
    by_n = dict(zip(sorted(set(ns)), files))
    for i, (t, n) in enumerate(zip(ts, ns)):
        im = Image.open(os.path.join(td, by_n[n])).convert("RGB").resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(im); lab = f"{t:.2f}s (frame {n})"
        d.rectangle([0, 0, 8 + 8 * len(lab), 18], fill=(0, 0, 0)); d.text((4, 1), lab, fill=(255, 255, 0), font=font)
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(out, quality=88)
print(out, len(ts))
