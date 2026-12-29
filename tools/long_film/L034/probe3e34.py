"""python3 probe3e34.py PROJECT OUT.jpg [t0 t1 step]  3E's lower row: the cycle label and its year at every step
(text from the StepLabels + a 720p crop of the label area per time), to confirm no year shows beside the wrong cycle."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image, ImageDraw, ImageFont
proj, out = pathlib.Path(sys.argv[1]), sys.argv[2]
t0, t1, step = (float(v) for v in (sys.argv[3:6] if len(sys.argv) > 5 else (204, 220, 0.25)))
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1280x720")
labs = [it for it in film.items if type(it).__name__ == "StepLabel" and 200 < it.t_in < 206]
labs.sort(key=lambda it: it.x)
OK = {"T+5": "2001", "T+3": "2002", "T+2": "2003", "T+1": "27 JAN 2023"}
n = int(round((t1 - t0) / step)) + 1
tiles, bad = [], []
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
for i in range(n):
    t = t0 + i * step
    cyc = labs[0].text_at(t)[0] or labs[0].spin
    yr = labs[1].text_at(t)[0] or labs[1].spin
    good = (yr in ("????", None)) or OK.get(cyc) == yr
    if not good:
        bad.append((t, cyc, yr))
    print(f"{t:7.2f}  {cyc:5s}  {yr}{'' if good else '   <-- WRONG'}")
    im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").crop((380, 300, 1100, 420))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 70, 20], fill=(0, 0, 0)); d.text((3, 1), f"{t:.2f}", fill=(255, 255, 0), font=font)
    tiles.append(im)
cols = 5
w, h = tiles[0].size
sheet = Image.new("RGB", (cols * w, ((len(tiles) + cols - 1) // cols) * h))
for k, im in enumerate(tiles):
    sheet.paste(im, ((k % cols) * w, (k // cols) * h))
sheet.save(out, quality=85)
print(out, "WRONG:", bad if bad else "none")
