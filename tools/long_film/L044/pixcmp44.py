"""python3 pixcmp44.py DIR_A DIR_B   max abs pixel difference per frame (same file names)"""
import sys, pathlib
import numpy as np
a, b = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
for f in sorted(a.glob("*.npy"), key=lambda p: float(p.stem)):
    x, y = np.load(f).astype(int), np.load(b / f.name).astype(int)
    print(f.stem, "max diff", int(np.abs(x - y).max()))
