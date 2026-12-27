"""L030 final render, resumable: nohup setsid python3 films/L030_upi/render_final.py [workers] > render.log 2>&1 &
Renders the film in fixed chunks (video only, 1920x1080, crf 16) into films/L030_upi/out/final_chunks/cNNN.mp4, skipping
chunks already done, then joins them losslessly into out/final_video.mp4. The two STATUS spans (5E, 6C) are chunks of their
own (see out/final_chunks.json) so rerender_status.sh can re-render only them."""
import json, multiprocessing as mp, pathlib, subprocess, sys, time
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
PROJ = ROOT / "films/L030_upi"
OUT = PROJ / "out" / "final_chunks"
SIZE, CRF, FPS = "1920x1080", 16, 30
N = round(470.198 * FPS)                           # 14,106 frames
STATUS = [(10830, 10920, "5E"), (12750, 12870, "6C")]   # 361.0-364.0 s and 425.0-429.0 s (status_spans.py: 10854-10894, 12771-12838)


def plan(step=450):
    cuts, prev = [], 0
    for a, b, lab in STATUS:
        cuts.append((prev, a, None)); cuts.append((a, b, lab)); prev = b
    cuts.append((prev, N, None))
    out = []
    for a, b, lab in cuts:
        if lab:
            out.append((a, b, lab)); continue
        k = max(1, round((b - a) / step))
        bs = [a + (b - a) * i // k for i in range(k + 1)]
        out += [(bs[i], bs[i + 1], None) for i in range(k)]
    return [dict(name=f"c{i:03d}.mp4", f0=a, f1=b, status=lab) for i, (a, b, lab) in enumerate(out)]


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
    OUT.mkdir(parents=True, exist_ok=True)
    chunks = plan()
    (PROJ / "out" / "final_chunks.json").write_text(json.dumps(dict(size=SIZE, crf=CRF, fps=FPS, frames=N, chunks=chunks), indent=1))
    todo = []
    for c in chunks:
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
