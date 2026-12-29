"""Spectrograms of one word in several test clips (word times from names json): spec_word.py JSON WORD OUT.png idx,idx..."""
import json, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw
J, WORD, OUT, IDX = sys.argv[1], sys.argv[2].lower(), sys.argv[3], [int(i) for i in sys.argv[4].split(",")]
res = json.load(open(J))
d = "/tmp/claude-0/s/304593061043/scratchpad/L029/names/"
tag = J.split("/")[-1].split("_")[0]
tiles = []
for i in IDX:
    w = [x for x in res[i]["words"] if WORD in x[2].lower()]
    if not w:
        continue
    s, e = w[0][0] - 0.12, w[0][1] + 0.18
    x, sr = sf.read(f"{d}{tag}{i:02d}.wav")
    x = x[max(0, int(s * sr)): int(e * sr)]
    n, hop = 1024, 128
    frames = [np.abs(np.fft.rfft(x[k:k + n] * np.hanning(n))) for k in range(0, max(1, len(x) - n), hop)]
    S = 20 * np.log10(np.array(frames).T + 1e-6)
    fmax = int(6000 / (sr / 2) * S.shape[0]); S = S[:fmax][::-1]
    S = np.clip((S - S.max() + 70) / 70, 0, 1)
    im = Image.fromarray((S * 255).astype(np.uint8)).resize((S.shape[1] * 4, 300))
    im = im.convert("RGB"); dr = ImageDraw.Draw(im); dr.text((4, 4), f"{i}: {res[i]['say'][:40]} [{w[0][0]:.2f}-{w[0][1]:.2f}]", fill=(255, 255, 0))
    tiles.append(im)
W = max(t.width for t in tiles); H = sum(t.height for t in tiles)
sheet = Image.new("RGB", (W, H)); y = 0
for t in tiles:
    sheet.paste(t, (0, y)); y += t.height
sheet.save(OUT); print(OUT)
