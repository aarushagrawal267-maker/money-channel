"""Review sheets from the final render (L041 stage 4; L040's review40.py, this film's stations): python3 review41.py VIDEO OUTDIR [which]
Writes review_sheet24.jpg (24 evenly spaced frames), review_stations.jpg (1A, 1B, 1D, 1F, 2A, 2B, 2D, 3C, 3D, 4A, 4B, 4C, 4D, 5A,
5C, 5D at landed moments), review_six.jpg (6A-6F, two moments each), review_turns.jpg (every U payoff and J numeral, the turn
onto U6, the lift-off) and review_end.jpg (the end-screen window), each tile labelled with its time; frames pulled with ffmpeg
seeking before the input (one frame each)."""
import io, json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
P = pathlib.Path("/home/user/money-channel/films/L041_home_loan")
seg = {s["id"]: s for s in json.loads((P / "audio" / "timing.json").read_text())["segments"]}
L = lambda i: seg[i]["start"]                                       # noqa: E731
E = lambda i: seg[i]["end"]                                         # noqa: E731
DUR = 457.973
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
    st = [("1A", E(6) - 0.3), ("1B", E(11) - 0.3), ("1D", E(19) - 0.3), ("1F", E(25) - 0.3), ("2A", E(28) - 0.3), ("2B", E(30) - 0.3),
          ("2D", E(35) - 0.3), ("3C", E(46) - 0.3), ("3D", E(48) - 0.3), ("4A", E(54) - 0.3), ("4B", E(57) - 0.3), ("4C", E(60) - 0.3),
          ("4D", E(62) - 0.3), ("5A", E(67) - 0.3), ("5C", E(72) - 0.3), ("5D", E(73) - 0.3)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_stations.jpg")
if which in ("all", "six"):
    st = [("6A", E(76) - 0.3), ("6A", E(77) - 0.3), ("6B", E(79) - 0.3), ("6B", E(81) + 0.15), ("6C", E(84) - 0.3),
          ("6C", E(86) - 0.3), ("6D", L(87) + 1.0), ("6D", E(87) - 0.3), ("6E", E(88) - 0.3), ("6E", E(89) - 0.3),
          ("6F", E(91) - 0.3), ("6F", E(92) - 0.3)]
    sheet([(f"{lab} {t:.1f}s", t) for lab, t in st], "review_six.jpg")
if which in ("all", "turns"):
    last = {1: 26, 2: 38, 3: 51, 4: 65, 5: 75}
    sh = []
    for ch, ln in last.items():
        sh += [(f"U{ch} {E(ln) + 0.95:.1f}s", E(ln) + 0.95), (f"J{ch + 1} {L(ln + 1) - 0.15:.1f}s", L(ln + 1) - 0.15)]
    sh += [(f"U6 {E(92) + 0.9:.1f}s", E(92) + 0.9), (f"lift {E(92) + 1.8:.1f}s", E(92) + 1.8), (f"lift {E(92) + 2.3:.1f}s", E(92) + 2.3),
           (f"land {L(93) - 0.3:.1f}s", L(93) - 0.3)]
    sheet(sh, "review_turns.jpg")
if which in ("all", "end"):
    a = L(93) - 0.4
    sheet([(f"end {a + k * 1.45:.1f}s", a + k * 1.45) for k in range(11)] + [("end 457.7s", 457.7)], "review_end.jpg")
