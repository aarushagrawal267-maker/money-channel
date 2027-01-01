"""python3 hdsheet43.py PROJECT OUT.jpg t1,t2,... [cols]  1080p frames, each downsized to 960x540 (or crop=x0,y0,x1,y1 via t@crop)"""
import io, contextlib, sys, pathlib
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
from PIL import Image, ImageDraw, ImageFont
proj, out = pathlib.Path(sys.argv[1]), sys.argv[2]
ts = [float(t) for t in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 2
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
tw, th = 960, 540
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
for k, t in enumerate(ts):
    im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").resize((tw, th), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 90, 22], fill=(0, 0, 0)); d.text((4, 1), f"{t:.2f}", fill=(255, 255, 0), font=font)
    sheet.paste(im, ((k % cols) * tw, (k // cols) * th))
sheet.save(out, quality=90)
print(out)
