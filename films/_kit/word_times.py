#!/usr/bin/env python3
"""Measure when each spoken word really starts in a film's voice take, for kit.Timing.

  python3 films/_kit/word_times.py films/<id>            # writes films/<id>/audio/words.json, prints the big misses
  python3 films/_kit/word_times.py films/<id> --model small.en

doc.W(i, word) spreads a line's pauses evenly over its letters, so a word beside a long pause lands up
to 0.6 s off (the Madoff pilot corrected 22 words by hand). This listens to audio/narration.m4a with
faster-whisper (word timestamps), lines the heard words up with each line's SPOKEN text and stores a
[start, end] per word. Number words are heard as digits ("$39"), so a run of script words that maps to a
run of heard words is spread over that run's time by letter share: its first word still gets the true start.

kit.Timing(doc) picks the file up by itself; it is ignored once timing.json changes (a new voice build),
so run this again after every `tools/film_build.sh films/<id> voice`. Takes about 10 s for a Short.
"""
import argparse
import difflib
import json
import pathlib
import re
import subprocess
import sys
import tempfile


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project"); ap.add_argument("--model", default="base.en")
    ap.add_argument("--show", type=float, default=0.15, help="print words whose letter-share estimate is off by more than this (s)")
    a = ap.parse_args()
    proj = pathlib.Path(a.project).resolve()
    timing = json.loads((proj / "audio" / "timing.json").read_text())
    import soundfile as sf
    from faster_whisper import WhisperModel
    with tempfile.TemporaryDirectory() as td:
        wav = pathlib.Path(td) / "a16.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(proj / "audio" / "narration.m4a"), "-ar", "16000", "-ac", "1", str(wav)], check=True)
        audio, _ = sf.read(str(wav), dtype="float32")          # numpy in: faster-whisper's own decoder fails on this machine
    segs, _ = WhisperModel(a.model, device="cpu", compute_type="int8", cpu_threads=2).transcribe(audio, beam_size=5, word_timestamps=True)
    heard = [(norm(w.word), float(w.start), float(w.end)) for s in segs for w in (s.words or []) if norm(w.word)]

    lines, misses, matched, total = {}, [], 0, 0
    for seg in timing["segments"]:
        vo = seg["vo"]; L, E = seg["start"], seg["end"]
        spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", vo)]
        toks = [vo[s:e] for s, e in spans]
        # script side: one entry per sub-word (hyphens split), remembering its token
        sub = [(norm(p), k) for k, tok in enumerate(toks) for p in re.split(r"[-–—]", tok) if norm(p)]
        here = [h for h in heard if L - 0.25 <= (h[1] + h[2]) / 2 <= E + 0.25]
        times = [[None, None] for _ in toks]
        sm = difflib.SequenceMatcher(None, [s[0] for s in sub], [h[0] for h in here], autojunk=False)

        def put(k, t0, t1):
            times[k][0] = t0 if times[k][0] is None else min(times[k][0], t0)
            times[k][1] = t1 if times[k][1] is None else max(times[k][1], t1)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                for d in range(i2 - i1):
                    put(sub[i1 + d][1], here[j1 + d][1], here[j1 + d][2])
            elif op == "replace":                                # e.g. "thirty nine dollars" heard as "$39"
                t0, t1 = here[j1][1], here[j2 - 1][2]
                n = [max(1, len(s[0])) for s in sub[i1:i2]]; tot = sum(n); acc = 0
                for d in range(i2 - i1):
                    put(sub[i1 + d][1], t0 + (t1 - t0) * acc / tot, t0 + (t1 - t0) * (acc + n[d]) / tot)
                    acc += n[d]
        lines[str(seg["id"])] = [[None if t is None else round(t, 3) for t in tt] for tt in times]
        letters = re.sub(r"[^a-z]", "", vo.lower())
        for (s, e), tok, tt in zip(spans, toks, times):
            total += 1
            if tt[0] is None:
                continue
            matched += 1
            est = L + (E - L) * len(re.sub(r"[^a-z]", "", vo[:s].lower())) / max(1, len(letters)) + 0.04
            if abs(tt[0] - est) > a.show:
                misses.append((seg["id"], tok, est, tt[0]))
    out = proj / "audio" / "words.json"
    out.write_text(json.dumps({"model": a.model, "segments": [[s["id"], round(s["start"], 2), round(s["end"], 2)] for s in timing["segments"]],
                               "lines": lines}, indent=0))
    print(f"{out}: {matched}/{total} words timed from the take")
    if misses:
        print(f"words where doc.W would be off by more than {a.show:.2f} s (kit.Timing now uses the heard time):")
        for i, tok, est, got in misses:
            print(f"  line {i:>2}  {tok:<16} estimate {est:6.2f}  heard {got:6.2f}  ({got - est:+.2f})")


if __name__ == "__main__":
    sys.exit(main())
