"""Cinematic thumbnail from the film itself (owner, 16 Dec 2026: thumbnails must match the new films).

  python3 tools/film_thumb.py films/<id> [seconds]   -> output/<id>_thumb.png

Takes the hook frame from the clean render (out/final.mp4, no captions) at `seconds` (meta.json "thumb_t",
default 1.6). Shorts: the hook sits in the top ~62% of the frame, so it is re-centred vertically on the film's
own empty board (taken from the bottom of the same frame); long films: the 16:9 frame as is, sharpened a little.
Written as JPEG-quality PNG under YouTube's 2 MB limit."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageFilter, ImageEnhance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
proj = os.path.abspath(sys.argv[1])
meta = json.load(open(os.path.join(proj, "meta.json")))
t = float(sys.argv[2]) if len(sys.argv) > 2 else float(meta.get("thumb_t", 1.6))
src = os.path.join(proj, "out", "final.mp4")
tmp = tempfile.mktemp(suffix=".png")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", tmp], check=True)
im = Image.open(tmp).convert("RGB"); os.remove(tmp)
W, H = im.size
if H > W:                                   # vertical Short: re-centre the hook
    cut = int(H * float(meta.get("thumb_cut", 0.67)))
    content = im.crop((0, 0, W, cut))
    strip = im.crop((0, int(H * 0.78), W, int(H * 0.86)))     # empty board (no captions in the clean render)
    board = Image.new("RGB", (W, H))
    for y in range(0, H, strip.height):
        board.paste(strip, (0, y))
    out = board.copy()
    out.paste(content, (0, (H - cut) // 2))
    # soften the seams between the pasted hook and the board
    mask = Image.new("L", (W, cut), 255)
    fade = 60
    for y in range(fade):
        a = int(255 * y / fade)
        for yy in (y, cut - 1 - y):
            mask.paste(a, (0, yy, W, yy + 1))
    out = board.copy(); out.paste(content, (0, (H - cut) // 2), mask)
else:
    out = im
out = ImageEnhance.Contrast(out).enhance(1.06).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=3))
dst = os.path.join(ROOT, "output", meta["id"] + "_thumb.png")
out.save(dst, optimize=True)
if os.path.getsize(dst) > 1_900_000:        # YouTube thumbnail limit is 2 MB
    out.convert("RGB").save(dst, "PNG", optimize=True, compress_level=9)
    if os.path.getsize(dst) > 1_900_000:
        out.resize((W * 3 // 4, H * 3 // 4), Image.LANCZOS).save(dst, optimize=True)
print(dst, os.path.getsize(dst))
