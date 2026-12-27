#!/usr/bin/env bash
# rerender_status.sh: rebuild the finished film after a STATUS change, re-rendering ONLY the two short spans that show it.
#
# When the coordinator changes FEE_STATUS / CAP_STATUS / STATUS_AS_OF in films/L030_upi/facts.py (FILM BLOCK, section 0;
# nothing else), run from anywhere:
#
#     bash films/L030_upi/rerender_status.sh
#
# It (1) re-runs facts.py (every assert), (2) re-runs make_meta30.py (meta.json: the description's "Status as of" line and
# the status block, measured as pipeline/upload.py builds it), (3) re-renders the two status chunks of the final render
# (out/final_chunks.json: 5E, frames 10830-10920 = 361.0-364.0 s, the fee's STATUS plate F.FEE_STATUS_S; 6C, frames
# 12750-12870 = 425.0-429.0 s, the cap's STATUS plate F.CAP_STATUS_S), after checking that the plates are on screen only
# inside those chunks and that their type is not under the size floor, (4) splits the existing out/final.mp4 into the same
# chunks (stream copy, frame exact), swaps in the two new chunks, joins them and re-muxes the existing final mix
# (audio/mix.m4a, stream copy: the voice never says the status, so the sound does not change) -> out/final.mp4, and checks
# that sampled frames outside the two chunks are bit-identical to the old file and the audio is unchanged, (5) re-burns the
# captions (burn_captions_end.py: the end-screen captions under the board) -> out/final_captions.mp4 and out/captions.srt,
# (6) re-runs tools/film_spec.py (pipeline/specs/L030_upi.json, output/L030_upi.mp4, _thumb.png, _chapters.txt).
# Needs: out/final.mp4 and out/final_chunks.json from the final render; about 30 minutes (stage 4's test: see STATE.md).
# Nothing is uploaded, committed or pushed.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
cd "$ROOT"
P=films/L030_upi
S=.claude/skills/cinematic-film/scripts
WORKERS="${WORKERS:-2}"
T0=$(date +%s)
echo "== 1/6 facts.py"; python3 $P/facts.py | tail -2
echo "== 2/6 make_meta30.py"; python3 $P/make_meta30.py | sed -n '1,3p;$p'
echo "== 3-4/6 re-render the status chunks, splice them into out/final.mp4"
RUN="$ROOT/$P/out/.rerender_status_run.py"
cat > "$RUN" <<'PY'
import hashlib, io, contextlib, json, multiprocessing as mp, os, pathlib, shutil, subprocess, sys, time
ROOT = pathlib.Path.cwd()
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
PROJ = ROOT / "films/L030_upi"
WORK = PROJ / "out/status_rerender"


def job(args):
    """one status chunk, re-rendered exactly as the final render did it (render.worker, same size and crf)"""
    c, size, crf = args
    render.worker((str(PROJ), size, c["f0"], c["f1"], WORK / c["name"], crf))
    return c["name"]


def main():
    plan = json.loads((PROJ / "out/final_chunks.json").read_text())
    FPS, SIZE, CRF = plan["fps"], plan["size"], plan["crf"]
    chunks = plan["chunks"]
    final = PROJ / "out/final.mp4"
    assert final.exists(), "out/final.mp4 is missing: run the final render first (STATE.md)"
    work = WORK
    if work.exists():
        shutil.rmtree(work)
    (work / "seg").mkdir(parents=True)

    with contextlib.redirect_stdout(io.StringIO()):
        film, r, doc = render.make(PROJ, SIZE)
    import items as IT
    import facts as F
    plates = [it for it in film.items if isinstance(it, IT.StatusPlate)]
    assert len(plates) == 2, len(plates)
    print("status lines on screen:", [p.lines for p in plates])
    assert plates[0].lines == F.FEE_STATUS_LINES and plates[1].lines == F.CAP_STATUS_LINES
    # where each plate is on screen (its type showing): those frames must lie inside a status chunk
    stat = [c for c in chunks if c["status"]]
    N = round(film.duration * FPS)
    for sp in plates:
        on = []
        for n in range(N):
            t = n / FPS
            if t < sp.t_in - 0.02 or (getattr(sp, "type_out", None) is not None and t > sp.type_out):
                continue
            cx, cy, z, rot = film.camera(t)
            hw, hh = 3840 / z / 2, 2160 / z / 2
            if (sp.x + sp.w / 2 + 60 > cx - hw * 1.05 and sp.x - sp.w / 2 - 60 < cx + hw * 1.05 and
                    sp.y + sp.h / 2 + 60 > cy - hh * 1.05 and sp.y - sp.h / 2 - sp.drop - 60 < cy + hh * 1.05):
                on.append(n)
        inside = [c for c in stat if c["f0"] <= on[0] and on[-1] < c["f1"]]
        assert inside, f"a status plate is on screen at frames {on[0]}-{on[-1]}, outside the status chunks"
        # its type at the hold must not fall under the floor (24 px caps at 1080p: 86 world px at the position zoom)
        z = film.camera(on[len(on) // 2] / FPS)[2]
        for (s_, size, font, xy) in sp.texts_for_check(r.res):
            cap = 0.636 * size * z * 1920 / 3840
            assert cap >= 20.0, f"status type too small ({cap:.1f} px caps): shorten the status text: {s_!r}"
        print(f"  plate {sp.lines[0]!r}: frames {on[0]}-{on[-1]}, inside chunk {inside[0]['name']} ({inside[0]['status']})")

    # re-render the status chunks
    t0 = time.time()
    with mp.get_context("spawn").Pool(int(os.environ.get("WORKERS", "2"))) as pool:
        for name in pool.imap_unordered(job, [(c, SIZE, CRF) for c in stat]):
            print(f"  re-rendered {name} ({time.time() - t0:.0f}s)", flush=True)

    def nframes(p):
        o = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
        return int(o or 0)

    # split the existing final video into the same chunks (stream copy; every chunk starts on an IDR frame)
    cuts = ",".join(str(c["f0"]) for c in chunks[1:])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-map", "0:v", "-c", "copy", "-f", "segment",
                    "-segment_frames", cuts, "-reset_timestamps", "1", str(work / "seg" / "s%03d.mp4")], check=True)
    segs = sorted((work / "seg").glob("s*.mp4"))
    assert len(segs) == len(chunks), (len(segs), len(chunks))
    for c, s_ in zip(chunks, segs):
        assert nframes(s_) == c["f1"] - c["f0"], (c, nframes(s_))
    parts = [(work / c["name"]) if c["status"] else s_ for c, s_ in zip(chunks, segs)]
    for c, p_ in zip(chunks, parts):
        if c["status"]:
            assert nframes(p_) == c["f1"] - c["f0"], (c, nframes(p_))
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{p_.resolve()}'\n" for p_ in parts))
    video = work / "video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)],
                   check=True)
    new = work / "final_new.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(PROJ / "audio/mix.m4a"), "-map", "0:v", "-map",
                    "1:a", "-c", "copy", "-shortest", "-movflags", "+faststart", str(new)], check=True)
    assert nframes(new) == nframes(final) == plan["frames"], (nframes(new), nframes(final))

    def frame_md5(p, n):
        """the decoded frame n (accurate seek to just before its time stamp), as an md5 of its RGB pixels"""
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, (n - 0.25) / FPS):.4f}", "-i", str(p), "-frames:v", "1",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        return hashlib.md5(raw).hexdigest(), len(raw)

    def audio_md5(p):
        return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-c", "copy", "-f", "md5", "-"],
                              capture_output=True, text=True, check=True).stdout.strip()
    outside = [round(x * FPS) for x in (0.0, 13.13, 120.0, 300.0, 360.9, 364.1, 424.9, 429.1, 469.0)]
    for n in outside:
        a, b = frame_md5(final, n), frame_md5(new, n)
        assert a == b and a[1] == 1920 * 1080 * 3, f"frame {n} differs outside the status chunks"
    print(f"  {len(outside)} sampled frames outside the status chunks: bit-identical to the old out/final.mp4")
    for n in (round(362.5 * FPS), round(426.6 * FPS)):
        same = frame_md5(final, n) == frame_md5(new, n)
        print(f"  frame {n} ({n / FPS:.1f} s, in a status chunk): {'identical (status unchanged)' if same else 'NEW (status changed)'}")
    assert audio_md5(final) == audio_md5(new), "the audio changed"
    print("  audio stream: unchanged (stream copy of audio/mix.m4a)")
    os.replace(new, final)
    shutil.rmtree(work)
    print("  -> out/final.mp4 replaced")


if __name__ == "__main__":
    main()
PY
WORKERS="$WORKERS" python3 "$RUN"
rm -f "$RUN"
echo "== 5/6 captions"
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3 | tail -1
rm -rf $P/out/burn
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt
echo "== 6/6 tools/film_spec.py"
python3 tools/film_spec.py $P
echo "rerender_status.sh: done in $(( $(date +%s) - T0 )) s"
