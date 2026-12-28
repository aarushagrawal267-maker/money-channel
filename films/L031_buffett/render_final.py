"""L031 final render, resumable:  nohup setsid python3 films/L031_buffett/render_final.py [workers] [upto_s] > log 2>&1 &
Renders the film in fixed chunks (video only, 1920x1080, crf 16) into films/L031_buffett/out/final_chunks/cNNN.mp4,
skipping chunks already done (a chunk is done when its file has the right frame count), then joins them losslessly into
out/final_video.mp4. `upto_s` (optional) renders only the chunks that end at or before that time and does not join
(stage 4 rendered chapters 1-5, frames 0-11,400 = 0-380 s, while chapter 6 was being built: no item, camera key or sky key
of chapter 6 or the finale can change a frame before 380.6 s; see STATE.md "Done (stage 4)"). The chunk plan is fixed (a
cut at frame 11,400), written to out/final_chunks.json. A worker re-loads the film for every chunk."""
import json, multiprocessing as mp, pathlib, subprocess, sys, time
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
PROJ = ROOT / "films/L031_buffett"
OUT = PROJ / "out" / "final_chunks"
SIZE, CRF, FPS = "1920x1080", 16, 30
N = round(480.427 * FPS)                           # 14,413 frames
CUTS = [0, 11400, N]                               # chapters 1-5 (to 380.0 s) | chapter 6 and the finale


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
    upto = float(sys.argv[2]) if len(sys.argv) > 2 else None
    OUT.mkdir(parents=True, exist_ok=True)
    chunks = plan()
    (PROJ / "out" / "final_chunks.json").write_text(json.dumps(dict(size=SIZE, crf=CRF, fps=FPS, frames=N, chunks=chunks), indent=1))
    todo = []
    for c in chunks:
        if upto is not None and c["f1"] > round(upto * FPS):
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
    if upto is not None:
        print(f"rendered up to {upto} s; total {time.time() - t0:.0f}s", flush=True)
        return
    for c in chunks:
        assert frames_of(OUT / c["name"]) == c["f1"] - c["f0"], c
    lst = OUT / "list.txt"
    lst.write_text("".join(f"file '{(OUT / c['name']).resolve()}'\n" for c in chunks))
    dst = PROJ / "out" / "final_video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "copy", str(dst)],
                   check=True)
    print(f"joined -> {dst}: {frames_of(dst)} frames; total {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
