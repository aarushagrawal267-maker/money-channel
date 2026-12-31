"""Review sheets from the final render (L039 stage 4; L038's review38.py): python3 review39.py VIDEO OUTDIR [which]
Writes review_sheet24.jpg (24 evenly spaced frames), review_stations.jpg (1A, 1B, 1D, 1F, 2B, 2C, 2E, 3B, 3C, 3D, 3E, 4A, 4B,
4D, 4E, 5A, 5B, 5D, 5E at landed moments), review_six.jpg (6A-6F, two moments each), review_turns.jpg (every U payoff and J
numeral, the turn onto U6, the lift-off) and review_end.jpg (the end-screen window), each tile labelled with its time;
frames pulled with ffmpeg seeking before the input (one frame each)."""
import io, json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
P = pathlib.Path("/home/user/money-channel/films/L039_rupee_vs_dollar")
seg = {s["id"]: s for s in json.loads((P / "audio" / "timing.json").read_text())["segments"]}
L = lambda i: seg[i]["start"]                                       # noqa: E731
E = lambda i: seg[i]["end"]                                         # noqa: E731
DUR = 461.691
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)


def grab(t, w=480):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", V, "-frames:v", "1", "-vf", f"scale={w}:-2",
                          "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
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


which = sys.argv[3] if len(sys.argv) > 3 else "all"
if which in ("all", "sheet"):
    sheet([(f"{(k + 0.5) * DUR / 24:.1f}s", (k + 0.5) * DUR / 24) for k in range(24)], "review_sheet24.jpg")
if which in ("all", "stations"):
    st = [("1A", E(6) - 0.3), ("1B", E(10) - 0.3), ("1D", E(17) - 0.3), ("1F", E(24) - 0.3), ("2B", E(28) - 0.3), ("2C", E(30) - 0.3),
          ("2E", E(34) - 0.3), ("3B", E(42) - 0.3), ("3C", E(45) - 0.3), ("3D", E(48) - 0.3), ("3E", E(50) - 0.3), ("4A", E(55) - 0.3),
          ("4B", E(57) - 0.3), ("4D", E(62) - 0.3), ("4E", E(65) - 0.3), ("5A", E(70) - 0.3), ("5B", E(72) - 0.3), ("5D", E(75) - 0.3),
          ("5E", E(79) - 0.3)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_stations.jpg")
if which in ("all", "six"):
    st = [("6A", E(81) - 0.2), ("6A", E(82) - 0.3), ("6B", E(84) - 0.2), ("6B", E(85) - 0.3), ("6C", E(86) - 0.2), ("6C", E(87) - 0.3),
          ("6D", E(89) - 0.2), ("6D", E(90) - 0.3), ("6E", E(91) - 0.3), ("6F", E(93) - 0.2), ("6F", E(94) - 0.2), ("6F", E(95) - 0.25)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_six.jpg", cols=3, w=640)
if which in ("all", "turns"):
    tr = []
    for ch, (a, b) in {1: (24, 25), 2: (37, 38), 3: (51, 52), 4: (67, 68), 5: (80, 81)}.items():
        tr += [(f"U{ch} {E(a) + 0.95:.1f}s", E(a) + 0.95), (f"J{ch + 1} {L(b) - 0.2:.1f}s", L(b) - 0.2)]
    tr += [(f"U6 {E(95) + 0.95:.1f}s", E(95) + 0.95), (f"lift {E(95) + 1.9:.1f}s", E(95) + 1.9)]
    sheet(tr, "review_turns.jpg")
if which in ("all", "end"):
    sheet([(f"end {t:.1f}s", t) for t in (445.8, 447.0, 448.5, 450.0, 451.5, 453.0, 454.5, 456.0, 457.5, 459.0, 460.5, 461.4)],
          "review_end.jpg", cols=4, w=640)
