"""Find white-noise bursts in a finished video's soundtrack (e.g. a 24-bit wav read as 16-bit).

Counts 250 ms windows louder than -30 dBFS whose 2-16 kHz spectrum is flat (flatness > 0.35) and whose energy
above 8 kHz is more than -10 dB of the total. A clean Short scores 0; a few isolated whooshes can score 1-4;
the broken Short 172 mix scored 31 of 167. Prints "count/windows path"; exit code 1 if any file scores > 5.

  python3 tools/noise_scan.py output/172_us_64_percent_world_stocks.mp4 [more files]
"""
import subprocess, sys
import numpy as np


def scan(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "48000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(float) / 32768
    sr, win = 48000, 12000
    hann, f = np.hanning(win), np.fft.rfftfreq(win, 1 / sr)
    band, hi = (f > 2000) & (f < 16000), f > 8000
    bad, tot = [], 0
    for i in range(0, len(x) - win, win):
        seg = x[i:i + win]
        tot += 1
        if 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9) < -30:
            continue
        sp = np.abs(np.fft.rfft(seg * hann)) ** 2 + 1e-12
        hf = 10 * np.log10(sp[hi].sum() / sp.sum())
        flat = np.exp(np.mean(np.log(sp[band]))) / np.mean(sp[band])
        if hf > -10 and flat > 0.35:
            bad.append(i / sr)
    return bad, tot


if __name__ == "__main__":
    worst = 0
    for p in sys.argv[1:]:
        bad, tot = scan(p)
        worst = max(worst, len(bad))
        times = ", ".join(f"{t:.2f}" for t in bad[:12]) + (" ..." if len(bad) > 12 else "")
        print(f"{len(bad):4d}/{tot:4d}  {p}" + (f"   at {times} s" if bad else ""))
    sys.exit(1 if worst > 5 else 0)
