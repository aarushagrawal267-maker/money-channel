"""python3 strips.py PROJECT OUT.jpg t0:t1[:n] ...  one row of n stills (default 8) per move, 320x180 tiles."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image, ImageDraw, ImageFont
proj, out = pathlib.Path(sys.argv[1]), sys.argv[2]
moves = []
for a in sys.argv[3:]:
    p = a.split(":"); n = int(p[2]) if len(p) > 2 else 8
    moves.append((float(p[0]), float(p[1]), n))
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "640x360")
tw, th = 320, 180
cols = max(m[2] for m in moves)
sheet = Image.new("RGB", (cols * tw, len(moves) * th), (0, 0, 0))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
for row, (t0, t1, n) in enumerate(moves):
    for k in range(n):
        t = t0 + (t1 - t0) * k / max(1, n - 1)
        im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 70, 16], fill=(0, 0, 0)); d.text((3, 1), f"{t:.2f}", fill=(255, 255, 0), font=font)
        sheet.paste(im, (k * tw, row * th))
sheet.save(out, quality=88)
print(out)
