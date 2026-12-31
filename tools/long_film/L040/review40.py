"""Review sheets from the final render (L040 stage 4; L039's review39.py, this film's stations): python3 review40.py VIDEO OUTDIR [which]
Writes review_sheet24.jpg (24 evenly spaced frames), review_stations.jpg (1A, 1B, 1C, 1D, 1F, 2B, 2C, 2D, 2E, 2F, 3B, 3C, 3E,
4B, 4C, 4D, 4E, 5A, 5B, 5D, 5E at landed moments), review_six.jpg (6A-6F, two moments each), review_turns.jpg (every U payoff
and J numeral, the turn onto U6, the lift-off) and review_end.jpg (the end-screen window), each tile labelled with its time;
frames pulled with ffmpeg seeking before the input (one frame each)."""
import io, json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
P = pathlib.Path("/home/user/money-channel/films/L040_amul")
seg = {s["id"]: s for s in json.loads((P / "audio" / "timing.json").read_text())["segments"]}
L = lambda i: seg[i]["start"]                                       # noqa: E731
E = lambda i: seg[i]["end"]                                         # noqa: E731
DUR = 457.908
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
    st = [("1A", E(5) - 0.3), ("1B", E(9) - 0.3), ("1C", E(13) - 0.3), ("1D", E(16) - 0.3), ("1F", E(22) - 0.3), ("2B", E(28) - 0.3),
          ("2C", E(31) - 0.3), ("2D", E(34) - 0.3), ("2E", E(36) - 0.3), ("2F", E(38) - 0.3), ("3B", E(43) - 0.3), ("3C", E(45) - 0.3),
          ("3E", E(50) - 0.3), ("4B", E(55) - 0.3), ("4C", E(59) - 0.3), ("4D", E(62) - 0.3), ("4E", E(66) - 0.3), ("5A", E(71) - 0.3),
          ("5B", E(72) - 0.3), ("5D", E(75) - 0.3), ("5E", E(76) - 0.3)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_stations.jpg")
if which in ("all", "six"):
    st = [("6A", E(78) - 0.2), ("6A", E(79) - 0.3), ("6B", E(80) - 0.2), ("6B", E(81) - 0.3), ("6C", E(82) - 0.2), ("6C", E(84) - 0.3),
          ("6D", E(85) - 0.2), ("6D", E(87) - 0.3), ("6E", E(88) - 0.3), ("6F", E(90) - 0.2), ("6F", E(92) - 0.2), ("6F", E(93) - 0.25)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_six.jpg", cols=3, w=640)
if which in ("all", "turns"):
    tr = []
    for ch, (a, b) in {1: (23, 24), 2: (38, 39), 3: (51, 52), 4: (68, 69), 5: (77, 78)}.items():
        tr += [(f"U{ch} {E(a) + 0.95:.1f}s", E(a) + 0.95), (f"J{ch + 1} {L(b) - 0.2:.1f}s", L(b) - 0.2)]
    tr += [(f"U6 {E(93) + 0.95:.1f}s", E(93) + 0.95), (f"lift {E(93) + 1.9:.1f}s", E(93) + 1.9)]
    sheet(tr, "review_turns.jpg")
if which in ("all", "end"):
    sheet([(f"end {t:.1f}s", t) for t in (442.0, 443.5, 445.0, 446.5, 448.0, 449.5, 451.0, 452.5, 454.0, 455.5, 456.8, 457.7)],
          "review_end.jpg", cols=4, w=640)
