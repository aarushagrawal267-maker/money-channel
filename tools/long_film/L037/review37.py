"""Review sheets from the final render (L037 stage 4): python3 review37.py VIDEO OUTDIR
Writes review_sheet24.jpg (24 evenly spaced frames), review_stations.jpg (1A, 1E, 1F, 2B, 2C, 3B, 3C, 3E, 4A, 4C, 4F, 5A, 5B,
5C, 5D, 6A-6F at landed moments), review_turns.jpg (every U payoff and J numeral, the turn onto U6, the lift-off) and
review_end.jpg (the end-screen window), each tile labelled with its time; frames pulled with ffmpeg (fast seek)."""
import json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
P = pathlib.Path("/home/user/money-channel/films/L037_retirement_number")
seg = {s["id"]: s for s in json.loads((P / "audio" / "timing.json").read_text())["segments"]}
L = lambda i: seg[i]["start"]                                       # noqa: E731
E = lambda i: seg[i]["end"]                                         # noqa: E731
DUR = 451.561
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)


def grab(t, w=480):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", V, "-frames:v", "1", "-vf", f"scale={w}:-2",
                          "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    import io
    return Image.open(io.BytesIO(raw)).convert("RGB")


def sheet(shots, name, cols=4, w=480):
    ims = [(lab, grab(t, w)) for lab, t in shots]
    h = ims[0][1].height
    S = Image.new("RGB", (cols * w, ((len(ims) + cols - 1) // cols) * h), (0, 0, 0))
    for k, (lab, im) in enumerate(ims):
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 8 + 9 * len(lab), 20], fill=(0, 0, 0)); d.text((4, 1), lab, fill=(255, 255, 0), font=font)
        S.paste(im, ((k % cols) * w, (k // cols) * h))
    S.save(OUT / name, quality=86)
    print(OUT / name, len(ims))


sheet([(f"{(k + 0.5) * DUR / 24:.1f}s", (k + 0.5) * DUR / 24) for k in range(24)], "review_sheet24.jpg")
st = [("1A", 22.2), ("1E", E(21) - 0.25), ("1F", E(24) - 0.25), ("2B", E(32) - 0.25), ("2C", E(36) - 0.25), ("3B", E(47) - 0.25),
      ("3C", E(49) - 0.25), ("3E", E(54) - 0.25), ("4A", E(61) - 0.2), ("4C", E(66) - 0.25), ("4F", E(70) - 0.25),
      ("5A", E(75) - 0.25), ("5B", E(77) - 0.25), ("5C", E(81) - 0.25), ("5D", E(84) - 0.25), ("6A87", E(87) - 0.2),
      ("6A90", E(90) - 0.2), ("6A92", E(92) - 0.2), ("6B", E(95) - 0.2), ("6C", E(98) - 0.2), ("6D", E(103) - 0.2),
      ("6E", E(106) - 0.2), ("6F", E(107) - 0.2)]
sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_stations.jpg")
tr = []
for ch, (a, b) in {1: (25, 26), 2: (40, 41), 3: (58, 59), 4: (71, 72), 5: (86, 87)}.items():
    tr += [(f"U{ch} {E(a) + 0.95:.1f}s", E(a) + 0.95), (f"J{ch + 1} {L(b) - 0.2:.1f}s", L(b) - 0.2)]
tr += [("U6 433.3s", E(107) + 0.95), ("lift 434.4s", 434.4)]
sheet(tr, "review_turns.jpg")
sheet([(f"end {t:.1f}s", t) for t in (435.6, 436.4, 438.0, 439.6, 440.5, 441.0, 443.0, 444.4, 446.0, 448.0, 450.0, 451.2)],
      "review_end.jpg", cols=4, w=640)
