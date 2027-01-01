"""(L044 copy of L043's rechunk43.py) (stage 4 review) Re-render some chunks of the fixed plan (out/final_chunks.json) and splice them into out/final.mp4 without
re-rendering the rest: python3 rechunk44.py PROJECT c025,c030,... [workers]
1. out/final.mp4 is split losslessly at the chunk boundaries (every chunk began with an IDR frame) with ffmpeg's segment muxer;
2. the named chunks are rendered again (render.worker, as render_final.py);
3. the kept pieces and the new chunks are joined (concat, stream copy) and muxed with audio/mix.m4a into out/final.mp4.
Checks the frame count of every piece and of the result."""
import json, multiprocessing as mp, pathlib, subprocess, sys, time
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
PROJ = pathlib.Path(sys.argv[1]).resolve()
NAMES = [n if n.endswith(".mp4") else n + ".mp4" for n in sys.argv[2].split(",")]
WORKERS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
OUT = PROJ / "out" / "final_chunks"
plan = json.loads((PROJ / "out" / "final_chunks.json").read_text())
chunks = plan["chunks"]


def frames_of(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
    return int(o or 0)


def job(c):
    tmp = OUT / (c["name"] + ".part.mp4")
    r = render.worker((str(PROJ), plan["size"], c["f0"], c["f1"], tmp, plan["crf"]))
    tmp.rename(OUT / c["name"])
    return c["name"], r[2]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    redo = [c for c in chunks if c["name"] in NAMES]
    assert len(redo) == len(NAMES), NAMES
    # 1. the runs of kept chunks, cut from out/final.mp4
    runs, cur = [], []
    for c in chunks:
        if c["name"] in NAMES:
            if cur:
                runs.append(cur); cur = []
            runs.append([c])
        else:
            cur.append(c)
    if cur:
        runs.append(cur)
    cuts = sorted({r[0]["f0"] for r in runs if r[0]["f0"] > 0})
    src = PROJ / "out" / "final.mp4"
    seg = OUT / "keep_%03d.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-an", "-c", "copy", "-f", "segment", "-segment_frames",
                    ",".join(map(str, cuts)), "-reset_timestamps", "1", str(seg)], check=True)
    pieces = []
    for i, r in enumerate(runs):
        p = OUT / f"keep_{i:03d}.mp4"
        want = r[-1]["f1"] - r[0]["f0"]
        if r[0]["name"] in NAMES:
            p.unlink(missing_ok=True)
            pieces.append(OUT / r[0]["name"])
        else:
            assert frames_of(p) == want, (p, frames_of(p), want)
            pieces.append(p)
    # 2. render the named chunks again
    t0 = time.time()
    with mp.get_context("spawn").Pool(WORKERS) as pool:
        for name, dt in pool.imap_unordered(job, redo):
            print(f"  {name} done in {dt:.0f}s (elapsed {time.time() - t0:.0f}s)", flush=True)
    for c in redo:
        assert frames_of(OUT / c["name"]) == c["f1"] - c["f0"], c
    # 3. join + mux
    lst = OUT / "list.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in pieces))
    dst = PROJ / "out" / "final_new.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(PROJ / "audio" / "mix.m4a"),
                    "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest", "-movflags", "+faststart", str(dst)], check=True)
    n = frames_of(dst)
    assert n == plan["frames"], n
    dst.replace(src)
    print(f"spliced -> {src}: {n} frames; total {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
