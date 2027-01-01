"""python3 frames.py VIDEO.mp4 OUT.jpg t,t,... [cols] [labels]  frames from a video at those times on one sheet."""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont
vid, out = sys.argv[1], sys.argv[2]
ts = [float(x) for x in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
labels = sys.argv[5].split("|") if len(sys.argv) > 5 else [""] * len(ts)
tw, th = 480, 270
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        f = os.path.join(td, f"{i}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", vid, "-frames:v", "1", f], check=True)
        im = Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(im); lab = f"{t:.2f}s {labels[i] if i < len(labels) else ''}"
        d.rectangle([0, 0, 8 + 8 * len(lab), 18], fill=(0, 0, 0)); d.text((4, 1), lab, fill=(255, 255, 0), font=font)
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(out, quality=88)
print(out, len(ts))
