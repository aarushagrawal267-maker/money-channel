"""python3 vsheet34.py VIDEO OUT.jpg t1,t2,... [cols=4] [tile_w=640]  frames from a video at those times on one sheet (the 74 %
line marked in magenta, the 60 % line in cyan for the end screen), each tile labelled with its time."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
vid, out = sys.argv[1], sys.argv[2]
ts = [float(x) for x in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
tw = int(sys.argv[5]) if len(sys.argv) > 5 else 640
th = tw * 9 // 16
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
for i, t in enumerate(ts):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", vid, "-frames:v", "1", "-vf", f"scale={tw}:{th}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    im = Image.fromarray(np.frombuffer(raw, np.uint8).reshape(th, tw, 3))
    d = ImageDraw.Draw(im)
    d.line([(0, th * 0.74), (tw, th * 0.74)], fill=(255, 0, 255), width=1)
    d.rectangle([0, 0, 82, 20], fill=(0, 0, 0)); d.text((4, 1), f"{t:.2f}", fill=(255, 255, 0), font=font)
    sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(out, quality=88)
print(out)
