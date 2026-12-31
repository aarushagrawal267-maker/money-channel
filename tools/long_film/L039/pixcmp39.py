"""Pixel-compare two builds at given frames (1920x1080): python3 pixcmp38.py PROJECT_A PROJECT_B f1,f2,...  (each build
in its own process; prints the largest absolute difference per frame)"""
import io, contextlib, subprocess, sys, pathlib, numpy as np
if sys.argv[1] == "--dump":
    sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
    import render
    with contextlib.redirect_stdout(io.StringIO()):
        film, r, _ = render.make(pathlib.Path(sys.argv[2]), "1920x1080")
    fs = [int(f) for f in sys.argv[3].split(",")]
    np.save(sys.argv[4], np.stack([r.frame(f) for f in fs]))
    sys.exit()
a, b, fs = sys.argv[1], sys.argv[2], sys.argv[3]
for p, o in ((a, "/tmp/claude-0/s/304593061043/scratchpad/L039/s4/pa.npy"), (b, "/tmp/claude-0/s/304593061043/scratchpad/L039/s4/pb.npy")):
    subprocess.run([sys.executable, __file__, "--dump", p, fs, o], check=True, capture_output=True)
A = np.load("/tmp/claude-0/s/304593061043/scratchpad/L039/s4/pa.npy").astype(int)
B = np.load("/tmp/claude-0/s/304593061043/scratchpad/L039/s4/pb.npy").astype(int)
for f, x, y in zip(fs.split(","), A, B):
    print(f"frame {f}: max abs diff {np.abs(x - y).max()}")
