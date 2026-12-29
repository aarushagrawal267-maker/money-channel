"""python3 landcheck35.py PROJECT OUT.jpg t:x0,y0,x1,y1 ...  crops of 1080p frames (fractions of the frame) at moments
where a figure lands: look for any wrong in-between value (stage 2 helper)."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image, ImageDraw, ImageFont
proj, out = pathlib.Path(sys.argv[1]), sys.argv[2]
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
tiles = []
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
for arg in sys.argv[3:]:
    t, box = arg.split(":")
    x0, y0, x1, y1 = [float(v) for v in box.split(",")]
    im = Image.fromarray(r.frame(round(float(t) * film.fps))).convert("RGB")
    W, H = im.size
    c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))).resize((640, int(640 * (y1 - y0) * H / ((x1 - x0) * W))))
    d = ImageDraw.Draw(c); d.rectangle([0, 0, 80, 20], fill=(0, 0, 0)); d.text((3, 2), t, fill=(255, 255, 0), font=font)
    tiles.append(c)
cols = 3
th = max(t.size[1] for t in tiles)
sheet = Image.new("RGB", (cols * 640, ((len(tiles) + cols - 1) // cols) * th))
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % cols) * 640, (i // cols) * th))
sheet.save(out, quality=88)
print(out, len(tiles))
