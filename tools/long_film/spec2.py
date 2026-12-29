import sys, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
items = [a.split(":") for a in sys.argv[2:]]   # file:t0:t1:label
tiles = []
for f, t0, t1, lab in items:
    x, sr = sf.read(f); x = x[int(float(t0) * sr): int(float(t1) * sr)]
    n, hop = 2048, 64
    fr = [np.abs(np.fft.rfft(x[k:k + n] * np.hanning(n))) for k in range(0, max(1, len(x) - n), hop)]
    S = 20 * np.log10(np.array(fr).T + 1e-6); fmax = int(4500 / (sr / 2) * S.shape[0]); S = S[:fmax][::-1]
    S = np.clip((S - S.max() + 60) / 60, 0, 1)
    im = Image.fromarray((S * 255).astype(np.uint8)).resize((900, 360)).convert("RGB")
    d = ImageDraw.Draw(im); d.text((4, 4), lab, fill=(255, 255, 0))
    dur = float(t1) - float(t0)
    for k in range(int(dur / 0.05) + 1):
        xx = int(k * 0.05 / dur * 900); d.line([(xx, 350), (xx, 360)], fill=(255, 0, 0))
    for fq in (1000, 2000, 3000, 4000):
        yy = int(360 - fq / 4500 * 360); d.line([(0, yy), (12, yy)], fill=(0, 255, 0)); d.text((14, yy - 6), str(fq), fill=(0, 255, 0))
    tiles.append(im)
sheet = Image.new("RGB", (900, 360 * len(tiles)))
for i, t in enumerate(tiles): sheet.paste(t, (0, 360 * i))
sheet.save(sys.argv[1])
