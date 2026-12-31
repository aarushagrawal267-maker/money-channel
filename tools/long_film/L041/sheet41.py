"""python3 sheet37.py PROJECT OUT.jpg t1,t2,... [cols=2]  1080p frames scaled to 960x540 tiles (the 74 % line marked)."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image, ImageDraw, ImageFont
proj, out = pathlib.Path(sys.argv[1]), sys.argv[2]
ts = [float(v) for v in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 2
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
tw, th = 960, 540
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
for i, t in enumerate(ts):
    im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").resize((tw, th), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.line([(0, th * 0.74), (tw, th * 0.74)], fill=(255, 0, 255), width=1)
    d.rectangle([0, 0, 90, 20], fill=(0, 0, 0)); d.text((4, 2), f"{t:.2f}", fill=(255, 255, 0), font=font)
    sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(out, quality=88)
print(out)
