"""A FORCED camera: look at the board anywhere.  python3 view33.py PROJECT OUT.jpg t:x:y:zoom[:rot] ...  (1280x720 tiles,
2 columns). The film's own spotlight is switched off for these stills."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image, ImageDraw, ImageFont
proj, out = pathlib.Path(sys.argv[1]), sys.argv[2]
shots = []
for a in sys.argv[3:]:
    p = [float(v) for v in a.split(":")]
    shots.append((p[0], p[1], p[2], p[3], p[4] if len(p) > 4 else 0.0))
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1280x720")
tw, th = 960, 540
cols = 2 if len(shots) > 1 else 1
rows = (len(shots) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
orig_cam, orig_focus = film.camera, getattr(film, "spot", None)
for i, (t, x, y, z, rot) in enumerate(shots):
    film.camera = lambda tt, _c=(x, y, z, rot): _c
    if hasattr(film, "focus_at"):
        film.focus_at = lambda tt: (x, y, 1e9, 0.0)
    im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").resize((tw, th), Image.LANCZOS)
    d = ImageDraw.Draw(im); lab = f"t={t} ({x:.0f},{y:.0f}) z{z}"
    d.rectangle([0, 0, 9 * len(lab), 20], fill=(0, 0, 0)); d.text((4, 2), lab, fill=(255, 255, 0), font=font)
    sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(out, quality=88)
print(out)
