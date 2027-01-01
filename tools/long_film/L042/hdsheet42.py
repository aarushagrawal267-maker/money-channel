"""python3 hdsheet42.py PROJECT OUT.jpg t1,t2,... [cols=2] [width=960]: 1920x1080 frames from the film code, scaled, on one sheet"""
import io, contextlib, sys, pathlib
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
from PIL import Image, ImageDraw
proj, out, ts = pathlib.Path(sys.argv[1]), sys.argv[2], [float(v) for v in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 2
W = int(sys.argv[5]) if len(sys.argv) > 5 else 960
H = W * 9 // 16
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
rows = (len(ts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * H))
for k, t in enumerate(ts):
    im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 90, 18], fill=(0, 0, 0)); d.text((4, 3), f"{t:.2f}s", fill=(255, 255, 0))
    sheet.paste(im, ((k % cols) * W, (k // cols) * H))
sheet.save(out, quality=90)
print(out)
