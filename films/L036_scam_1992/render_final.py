"""L036 final render, resumable:  nohup setsid python3 films/L036_scam_1992/render_final.py [workers] [upto_s|-] [from_s] > log 2>&1 &
Renders the film in fixed chunks (video only, 1920x1080, crf 16) into films/L036_scam_1992/out/final_chunks/cNNN.mp4,
skipping chunks already done (a chunk is done when its file has the right frame count), then joins them losslessly with
audio/mix.m4a into out/final.mp4. `upto_s` (optional) renders only the chunks that end at or before that time and does
not join; `from_s` only the chunks that start at or after it. (L035's render_final.py, this film's numbers.)
Stage 4 renders chapters 1-5, frames 0-11,308 (0-376.97 s), while chapter 6 is built (L033-L035's method): nothing of
chapter 6 or the finale can change a frame before the 5->6 turn's mid-point tm = (E(87) + 1.10 + L(88) - 0.45) / 2 =
376.98 s. In the engine's Fritsch-Carlson spline a segment depends only on the tangents at its two keys; the turn's keys
at tm are local extremes of x (U5 32,400 -> tm 33,545 -> J6 32,400) and of the zoom (0.63 -> 0.48 -> 0.60), so their
tangents are 0; y is monotone through tm but its tangent there depends only on the turn's own neighbouring keys, and y /
focus are constant over the J6 hold (tangent 0 at its first key), so the segment tm .. L(88) - 0.45 does not see chapter
6 either. THE STREAM is eased piecewise between its own keys (the turn's key at L(88) - 0.30 comes first). Chapter 6's
items start at 6A (x 25,200-28,800, y 24,000), outside every view of the turn; the finale's fades start after E(107).
(Checked: camera(t) for frames 10,800-11,308 identical with the placeholder chapter 6 and with the real one, and two
frames pixel-identical.) The chunk plan is fixed (a cut at frame 11,309), written to out/final_chunks.json. A worker
re-loads the film for every chunk: edit film files only between chunks (write a temp file and rename it)."""
import json, multiprocessing as mp, pathlib, subprocess, sys, time
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
PROJ = ROOT / "films/L036_scam_1992"
OUT = PROJ / "out" / "final_chunks"
SIZE, CRF, FPS = "1920x1080", 16, 30
N = round(477.577 * FPS)                           # 14,327 frames
CUTS = [0, 11309, N]                               # chapters 1-5 (to 376.97 s) | the 5->6 turn's end, chapter 6, the finale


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
