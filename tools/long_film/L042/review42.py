"""Review sheets from the final render (L042 stage 4; L041's review41.py, this film's stations): python3 review42.py VIDEO OUTDIR [which]
Writes review_sheet24.jpg (24 evenly spaced frames), review_stations.jpg (1A at frame 0 and after the 24 light, 1C, 1D, 1E, 2B,
2D, 2E, 3B, 3C, 3D, 4A, 4C, 4D, 4E, 5B, 5C, 5D at landed moments), review_six.jpg (6A-6F, two moments each), review_turns.jpg
(every U payoff and J numeral, the turn onto U6, the lift-off) and review_end.jpg (the end-screen window), each tile labelled with
its time; frames pulled with ffmpeg seeking before the input (one frame each)."""
import io, json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
P = pathlib.Path("/home/user/money-channel/films/L042_india_salary")
seg = {s["id"]: s for s in json.loads((P / "audio" / "timing.json").read_text())["segments"]}
L = lambda i: seg[i]["start"]                                       # noqa: E731
E = lambda i: seg[i]["end"]                                         # noqa: E731
DUR = 461.828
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
    st = [("1A f0", 0.0), ("1A 24 lit", E(4) - 0.2), ("1C", E(15) - 0.3), ("1D", E(19) - 0.3), ("1E", E(22) - 0.3),
          ("2B", E(30) - 0.3), ("2D", E(36) - 0.3), ("2E", E(38) - 0.3), ("3B", E(47) - 0.3), ("3C", E(48) - 0.3), ("3D", E(51) - 0.3),
          ("4A", E(56) - 0.3), ("4C", E(61) - 0.3), ("4D", E(63) - 0.3), ("4E", E(66) - 0.3), ("5B", E(72) - 0.3), ("5C", E(74) - 0.3),
          ("5D", E(77) - 0.3)]
    sheet([(f"{lab} {t:.1f}", t) for lab, t in st], "review_stations.jpg")
if which in ("all", "six"):
    st = [("6A", E(80) - 0.3), ("6A", E(82) - 0.2), ("6B", L(83) + 0.8), ("6B", E(83) - 0.2), ("6C", L(84) + 0.8), ("6C", E(84) - 0.2),
          ("6D", E(85) - 0.2), ("6D", E(86) - 0.2), ("6E", E(87) - 0.2), ("6E", E(89) - 0.1), ("6F", E(90) - 0.2), ("6F", E(92) - 0.3)]
    sheet([(f"{lab} {t:.1f}", t) for lab, t in st], "review_six.jpg")
if which in ("all", "turns"):
    ts = []
    for ch in range(1, 6):
        a, b = E({1: 25, 2: 40, 3: 54, 4: 67, 5: 79}[ch]), L({1: 26, 2: 41, 3: 55, 4: 68, 5: 80}[ch])
        ts += [(f"U{ch}", a + 0.9), (f"J{ch + 1}", b - 0.15)]
    ts += [("U6", E(92) + 1.0), ("lift", E(92) + 1.9), ("landed", L(93) - 0.2), ("93", E(93) - 0.2)]
    sheet([(f"{lab} {t:.1f}", t) for lab, t in ts], "review_turns.jpg")
if which in ("all", "end"):
    a = 445.828
    sheet([(f"{a + k * 15.9 / 11:.1f}", a + k * 15.9 / 11) for k in range(12)], "review_end.jpg")
