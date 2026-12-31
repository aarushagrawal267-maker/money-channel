"""Review sheets from the final render (L038 stage 4; L037's review37.py): python3 review38.py VIDEO OUTDIR
Writes review_sheet24.jpg (24 evenly spaced frames), review_stations.jpg (1A, 1D, 1F, 2B, 2D, 2E, 3A, 3B, 3C, 3D, 4C, 4D, 5A,
5C, 5D, 5F, 6A, 6B (pushed and pulled back), 6C, 6D, 6E, 6F at landed moments), review_turns.jpg (every U payoff and J
numeral, the turn onto U6, the lift-off) and review_end.jpg (the end-screen window), each tile labelled with its time;
frames pulled with ffmpeg seeking before the input (one frame each)."""
import io, json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
P = pathlib.Path("/home/user/money-channel/films/L038_maruti_800")
seg = {s["id"]: s for s in json.loads((P / "audio" / "timing.json").read_text())["segments"]}
L = lambda i: seg[i]["start"]                                       # noqa: E731
E = lambda i: seg[i]["end"]                                         # noqa: E731
DUR = 441.764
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
    st = [("1A", E(4) - 0.25), ("1D", E(12) - 0.25), ("1F", E(22) - 0.25), ("2B", E(26) - 0.25), ("2D", E(31) - 0.25),
          ("2E", E(32) - 0.25), ("3A", E(35) - 0.25), ("3B", E(38) - 0.25), ("3C", E(41) - 0.25), ("3D", E(43) - 0.25),
          ("4C", E(53) - 0.25), ("4D", E(55) - 0.25), ("5A", E(61) - 0.25), ("5C", E(66) - 0.25), ("5D", E(69) - 0.25),
          ("5F", E(74) - 0.25), ("6A", E(76) - 0.25), ("6B push", E(77) - 0.25), ("6B", E(79) - 0.25), ("6C", E(81) - 0.25),
          ("6D", E(84) - 0.25), ("6E", E(86) - 0.25), ("6F91", E(91) - 0.2), ("6F94", E(94) - 0.2)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_stations.jpg")
if which in ("all", "turns"):
    tr = []
    for ch, (a, b) in {1: (22, 23), 2: (33, 34), 3: (47, 48), 4: (59, 60), 5: (74, 75)}.items():
        tr += [(f"U{ch} {E(a) + 0.95:.1f}s", E(a) + 0.95), (f"J{ch + 1} {L(b) - 0.2:.1f}s", L(b) - 0.2)]
    tr += [(f"U6 {E(94) + 0.95:.1f}s", E(94) + 0.95), (f"lift {E(94) + 1.9:.1f}s", E(94) + 1.9)]
    sheet(tr, "review_turns.jpg")
if which in ("all", "end"):
    sheet([(f"end {t:.1f}s", t) for t in (425.8, 426.6, 427.5, 428.5, 430.2, 431.0, 432.6, 433.4, 435.0, 437.0, 439.0, 441.4)],
          "review_end.jpg", cols=4, w=640)
