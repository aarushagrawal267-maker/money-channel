"""(L044 copy of L043's word_mask35.py) Per-word masking check (L032's word_mask method): python3 word_mask33.py PROJECT [which]
which = music (the ducked score stem audio/mix_music.wav), sfx (audio/sfx.wav at the -8 dB bus, as make_sfx's guard hears
it), both (default). For every spoken word (audio/words.json) it compares the voice's 1-4 kHz energy with the others' over
the same span, prints the worst words and how many sit under 8 / 10 dB. Reads every file through ffmpeg (24-bit safe)."""
import json, subprocess, sys, pathlib
import numpy as np
P = pathlib.Path(sys.argv[1]); which = sys.argv[2] if len(sys.argv) > 2 else "both"
def rd(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32)
def band(x):
    if len(x) < 64: return 1e-12
    F = np.fft.rfft(x * np.hanning(len(x))); f = np.fft.rfftfreq(len(x), 1 / 16000)
    return float((np.abs(F[(f >= 1000) & (f <= 4000)]) ** 2).sum()) + 1e-12
v = rd(P / "audio" / "narration.m4a")
o = np.zeros_like(v)
if which in ("music", "both") and (P / "audio" / "mix_music.wav").exists():
    m = rd(P / "audio" / "mix_music.wav"); o[:min(len(m), len(o))] += m[:len(o)]
if which in ("sfx", "both") and (P / "audio" / "sfx.wav").exists():
    s = rd(P / "audio" / "sfx.wav") * 10 ** (-8 / 20); o[:min(len(s), len(o))] += s[:len(o)]
wl = json.loads((P / "audio" / "words.json").read_text())["lines"]
res = []
for lid, ws in wl.items():
    for k, (a, b) in enumerate(ws):
        b = max(b, a + 0.08)
        x = v[int(a * 16000):int(b * 16000)]
        if not len(x) or np.sqrt((x ** 2).mean()) < 0.01: continue
        res.append((10 * np.log10(band(x) / band(o[int(a * 16000):int(b * 16000)])), int(lid), k, a))
res.sort()
print(f"{which}: {len(res)} words; under 8 dB: {sum(1 for r in res if r[0] < 8)}; under 10 dB: {sum(1 for r in res if r[0] < 10)}")
for r in res[:15]: print(f"  {r[0]:6.1f} dB  line {r[1]} word {r[2]} at {r[3]:.2f}")
