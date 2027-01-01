"""(L044 copy of L043's endcheck35.py) End-screen check (L032's endcheck method): python3 endcheck35.py VIDEO START END [step=0.5]
For frames from START to END every `step` s: the right 40 % of the frame (x >= 0.60 W, full height), a 3x3 box blur (so film
grain is damped), then the largest local edge (max neighbour difference in luminance). Type would give 100+; grain ~10."""
import subprocess, sys
import numpy as np
v, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
W, H = 960, 540
worst = []
t = a
while t <= b - 0.02:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", "-vf", f"scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    g = np.frombuffer(raw, np.uint8).reshape(H, W).astype(np.float32)[:, int(0.60 * W):]
    k = np.ones((3, 3)) / 9.0
    p = np.pad(g, 1, mode="edge")
    bl = sum(p[i:i + g.shape[0], j:j + g.shape[1]] * k[i, j] for i in range(3) for j in range(3))
    e = max(np.abs(np.diff(bl, axis=0)).max(), np.abs(np.diff(bl, axis=1)).max())
    worst.append((round(float(e), 1), round(t, 2), round(float(g.mean()), 1), round(float(g.max()), 1)))
    t += step
worst.sort(reverse=True)
print(f"{len(worst)} frames {a}-{b}: largest local edge {worst[0][0]} at {worst[0][1]} s; mean luminance "
      f"{np.mean([w[2] for w in worst]):.1f}, max {max(w[3] for w in worst)}")
print("top 5:", worst[:5])
