"""L035 final render, resumable:  nohup setsid python3 films/L035_infosys/render_final.py [workers] [upto_s|-] [from_s] > log 2>&1 &
Renders the film in fixed chunks (video only, 1920x1080, crf 16) into films/L035_infosys/out/final_chunks/cNNN.mp4,
skipping chunks already done (a chunk is done when its file has the right frame count), then joins them losslessly with
audio/mix.m4a into out/final.mp4. `upto_s` (optional) renders only the chunks that end at or before that time and does
not join; `from_s` only the chunks that start at or after it.
Stage 4 rendered chapters 1-5, frames 0-9,777 (0-325.90 s), while chapter 6 was being built (L033 / L034's method): nothing
of chapter 6 or the finale can change a frame before the 5->6 turn's mid-point tm = (E(78) + 1.10 + L(79) - 0.45) / 2 =
325.96 s. In the engine's Fritsch-Carlson spline a segment depends only on the tangents at its two keys; the turn's
keys at tm are local extremes of x (U5 -> tm -> J6) and of the zoom (0.63 -> 0.50 -> 0.60), so their tangents are 0 and
cannot see later keys, and y / focus are constant over the J6 hold (tangent 0 at its first key); only the zoom's tangent
at the J6 hold's first key (L(79) - 0.45) can feel chapter 6's first key (through the slope limiter), which moves only
the segment tm .. L(79) - 0.45. The chain is piecewise between its own keys (it waits at J6 until L(79) - 0.10); chapter
6's items start at 6A (x 25,200-28,800), outside every view of the turn; the finale's fades start after E(97). (Checked:
`camera(t)` and frames at 325.0-325.9 s are identical with and without chapter 6.) The chunk plan is fixed (a cut at frame
9,777), written to out/final_chunks.json. A worker re-loads the film for every chunk."""
import json, multiprocessing as mp, pathlib, subprocess, sys, time
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
PROJ = ROOT / "films/L035_infosys"
OUT = PROJ / "out" / "final_chunks"
SIZE, CRF, FPS = "1920x1080", 16, 30
N = round(424.383 * FPS)                           # 12,731 frames
CUTS = [0, 9777, N]                                # chapters 1-5 (to 325.90 s) | the 5->6 turn's end, chapter 6, the finale


def plan(step=450):
    out = []
    for a, b in zip(CUTS, CUTS[1:]):
        k = max(1, round((b - a) / step))
        bs = [a + (b - a) * i // k for i in range(k + 1)]
        out += [(bs[i], bs[i + 1]) for i in range(k)]
    return [dict(name=f"c{i:03d}.mp4", f0=a, f1=b) for i, (a, b) in enumerate(out)]


def job(c):
    tmp = OUT / (c["name"] + ".part.mp4")
    r = render.worker((str(PROJ), SIZE, c["f0"], c["f1"], tmp, CRF))
    tmp.rename(OUT / c["name"])
    return c["name"], r[2]


def frames_of(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
    return int(o or 0)


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    upto = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    frm = float(sys.argv[3]) if len(sys.argv) > 3 else None
    OUT.mkdir(parents=True, exist_ok=True)
    chunks = plan()
    (PROJ / "out" / "final_chunks.json").write_text(json.dumps(dict(size=SIZE, crf=CRF, fps=FPS, frames=N, chunks=chunks), indent=1))
    todo = []
    for c in chunks:
        if upto is not None and c["f1"] > round(upto * FPS):
            continue
        if frm is not None and c["f0"] < round(frm * FPS):
            continue
        p = OUT / c["name"]
        if p.exists() and frames_of(p) == c["f1"] - c["f0"]:
            continue
        todo.append(c)
    print(f"{len(chunks)} chunks, {len(todo)} to render ({sum(c['f1'] - c['f0'] for c in todo)} frames) on {workers} workers",
          flush=True)
    t0 = time.time()
    if todo:
        with mp.get_context("spawn").Pool(workers) as pool:
            for name, dt in pool.imap_unordered(job, todo):
                print(f"  {name} done in {dt:.0f}s  (elapsed {time.time() - t0:.0f}s)", flush=True)
    if upto is not None or frm is not None:
        print(f"rendered the chunks asked for (upto {upto}, from {frm}); total {time.time() - t0:.0f}s", flush=True)
        return
    for c in chunks:
        assert frames_of(OUT / c["name"]) == c["f1"] - c["f0"], c
    lst = OUT / "list.txt"
    lst.write_text("".join(f"file '{(OUT / c['name']).resolve()}'\n" for c in chunks))
    dst = PROJ / "out" / "final.mp4"                    # joined and muxed with audio/mix.m4a in one step (spares the disk)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-i", str(PROJ / "audio" / "mix.m4a"), "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest",
                    "-movflags", "+faststart", str(dst)], check=True)
    print(f"joined + muxed -> {dst}: {frames_of(dst)} frames; total {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
