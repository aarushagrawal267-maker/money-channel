"""(stage 4 review) Seek-based frames from a long render (-ss before -i, one frame each; fps-filter sheets time out on a long
film): python3 seeksheet44.py VIDEO OUT.jpg t1,t2,... [cols=4] [tile_w=640] [label1|label2|...]
Also keeps each frame at full size as OUT_<t>.jpg when KEEP=1."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
v, out, ts = sys.argv[1], sys.argv[2], [float(t) for t in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
tw = int(sys.argv[5]) if len(sys.argv) > 5 else 640
labels = sys.argv[6].split("|") if len(sys.argv) > 6 else [""] * len(ts)
th = tw * 9 // 16
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(14, tw // 28))
except Exception:
    font = ImageFont.load_default()
with tempfile.TemporaryDirectory() as td:
    for i, t in enumerate(ts):
        p = os.path.join(td, f"{i}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", p], check=True)
        im = Image.open(p).convert("RGB")
        if os.environ.get("KEEP"):
            im.save(out.replace(".jpg", f"_{t:.2f}.jpg"), quality=90)
        tile = im.resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(tile)
        lab = f"{t:.2f}s {labels[i] if i < len(labels) else ''}"
        d.rectangle((0, 0, d.textlength(lab, font=font) + 10, font.size + 8), fill=(0, 0, 0))
        d.text((5, 3), lab, fill=(255, 255, 0), font=font)
        d.line((0, int(0.74 * th), tw, int(0.74 * th)), fill=(255, 0, 255), width=1)
        sheet.paste(tile, ((i % cols) * tw, (i // cols) * th))
sheet.save(out, quality=88)
print(out, sheet.size)
