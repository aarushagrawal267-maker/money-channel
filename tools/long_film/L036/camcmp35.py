"""Compare two builds before a cut: camera, focus and the chain's position must be identical for every frame in
[FROM, CUT). Each build runs in its own process (the film modules are cached per process).
python3 camcmp35.py PROJECT_A PROJECT_B CUT_FRAME [FROM_FRAME]"""
import io, contextlib, json, subprocess, sys, pathlib
if sys.argv[1] == "--dump":
    sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
    import render
    p, f0, cut = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with contextlib.redirect_stdout(io.StringIO()):
        fa, _, _ = render.make(pathlib.Path(p), "640x360")
    out = []
    for n in range(f0, cut + 1):
        t = n / fa.fps
        out.append(list(fa.camera(t)) + list(fa.focus_at(t) or ()) + list(fa.ctx.courier.pos(t)[:3]))
    print(json.dumps(out))
    sys.exit()
a, b, cut = sys.argv[1], sys.argv[2], int(sys.argv[3])
f0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
run = lambda p: json.loads(subprocess.run([sys.executable, __file__, "--dump", p, str(f0), str(cut)], capture_output=True,
                                          text=True).stdout.strip().splitlines()[-1])
A, B = run(a), run(b)
worst = max(max(abs(x - y) for x, y in zip(ra, rb)) for ra, rb in zip(A[:-1], B[:-1]))
print(f"frames {f0}..{cut - 1}: largest difference {worst:.3e}; at frame {cut}: {A[-1][:3]} vs {B[-1][:3]}")
