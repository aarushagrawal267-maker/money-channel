#!/usr/bin/env python3
"""Measure when each spoken word really starts in a film's voice take, for kit.Timing.

  python3 films/_kit/word_times.py films/<id>            # writes films/<id>/audio/words.json, prints the big misses
  python3 films/_kit/word_times.py films/<id> --model small.en

doc.W(i, word) spreads a line's pauses evenly over its letters, so a word beside a pause inside the line
lands up to 0.6 s off (the Madoff pilot corrected 22 words by hand). This tool:

  1. finds the pauses inside each line from the sound itself (quiet stretches of 0.11 s or more), which
     gives the exact start and end of every run of speech;
  2. listens with faster-whisper (word timestamps) and lines the heard words up with the line's SPOKEN
     text (number words are heard as digits, "$39": such a run is shared out by letters);
  3. inside each run of speech, a word starts where the heard word before it ENDS. Whisper's word starts
     are not used: it stretches a word back over the silence before it (it put the first word of the
     demo at 0.00 s when the voice starts at 0.30 s). The run's own start and end come from step 1.

So a word that follows a pause gets its true start, and the rest are good to about a tenth of a second
(numbers are spoken slower than their letter count suggests; this catches that too).
kit.Timing(doc) picks the file up by itself; it is ignored once timing.json changes (a new voice build),
so run this again after every `tools/film_build.sh films/<id> voice`. Takes a few seconds for a Short.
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
    ap.add_argument("--out", default=None, help="write here instead of <project>/audio/words.json")
    ap.add_argument("--min-pause", dest="min_pause", type=float, default=0.11, help="shortest quiet stretch that counts as a pause (s)")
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

    import numpy as np
    sr, hop = 16000, 160                                         # 10 ms frames
    lines, misses, total, npause = {}, [], 0, 0
    for seg in timing["segments"]:
        vo = seg["vo"]; L, E = seg["start"], seg["end"]
        spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", vo)]
        toks = [vo[s:e] for s, e in spans]
        n = len(toks)
        # ---- 1. pauses inside the line, from the sound
        x = audio[int(L * sr):int(E * sr)]
        nf = len(x) // hop
        rms = np.sqrt((x[:nf * hop].reshape(nf, hop) ** 2).mean(axis=1) + 1e-12)
        quiet = rms < max(0.04 * np.percentile(rms, 95), 1e-4)
        pauses, f = [], 0
        while f < nf:
            if quiet[f]:
                g = f
                while g < nf and quiet[g]:
                    g += 1
                if f > 3 and g < nf - 3 and (g - f) * hop / sr >= a.min_pause:
                    pauses.append((L + f * hop / sr, L + g * hop / sr))
                f = g
            else:
                f += 1
        # ---- 2. heard word boundaries (script words lined up with whisper's words)
        sub = [(norm(p), k) for k, tok in enumerate(toks) for p in re.split(r"[-–—]", tok) if norm(p)]
        here = [h for h in heard if L - 0.25 <= (h[1] + h[2]) / 2 <= E + 0.25]
        h0, h1 = [None] * n, [None] * n                          # heard start / end per script word

        def note(k, t0, t1):
            h0[k] = t0 if h0[k] is None else min(h0[k], t0)
            h1[k] = t1 if h1[k] is None else max(h1[k], t1)
        sm = difflib.SequenceMatcher(None, [s[0] for s in sub], [h[0] for h in here], autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                for d in range(i2 - i1):
                    note(sub[i1 + d][1], here[j1 + d][1], here[j1 + d][2])
            elif op == "replace":                                # e.g. "thirty nine dollars" heard as "$39"
                t0, t1 = here[j1][1], here[j2 - 1][2]
                w = [max(1, len(s[0])) for s in sub[i1:i2]]; tot = sum(w); acc = 0
                for d in range(i2 - i1):
                    note(sub[i1 + d][1], t0 + (t1 - t0) * acc / tot, t0 + (t1 - t0) * (acc + w[d]) / tot)
                    acc += w[d]
        letters = [max(1, len(re.sub(r"[^a-z]", "", t.lower()))) for t in toks]
        k = 0
        while k < n:                                             # words whisper did not write ("dollars" inside "$65"):
            if h1[k] is not None:                                # share the gap between their heard neighbours
                k += 1; continue
            j = k
            while j < n and h1[j] is None:
                j += 1
            t0 = h1[k - 1] if k > 0 else L
            t1 = max(t0, h0[j] if j < n else E)
            tot = sum(letters[k:j]); acc = 0
            for m in range(k, j):
                h0[m] = t0 + (t1 - t0) * acc / tot; acc += letters[m]; h1[m] = t0 + (t1 - t0) * acc / tot
            k = j
        cuts, kept = [], []                                      # the word that starts a new run of speech after each pause
        for p0, p1 in pauses:
            mid = (p0 + p1) / 2
            k = next((k for k in range(n) if h1[k] > mid), n - 1)
            k = max(k, (cuts[-1] + 1) if cuts else 1)
            if k <= n - 1:
                cuts.append(k); kept.append((p0, p1))
        pauses = kept
        npause += len(cuts)
        # ---- 3. each run of speech: exact ends from the sound, heard word boundaries inside it
        run_t0 = [L] + [p[1] for p in pauses]; run_t1 = [p[0] for p in pauses] + [E]
        run_k = [0] + cuts + [n]
        times = [None] * n
        FAST = 0.035                                             # no word is said faster than this many s per letter
        for r in range(len(run_k) - 1):
            k0, k1 = run_k[r], run_k[r + 1]; t0, t1 = run_t0[r], run_t1[r]
            st = [t0] + [min(max(h1[k - 1], t0), t1) for k in range(k0 + 1, k1)]
            for i in range(1, len(st)):                          # forward: every word gets its minimum length
                st[i] = max(st[i], st[i - 1] + FAST * letters[k0 + i - 1])
            lim = t1
            for i in range(len(st) - 1, 0, -1):                  # backward: and still fits before the run ends
                lim -= FAST * letters[k0 + i]
                st[i] = min(st[i], lim)
            if any(st[i] < st[i - 1] for i in range(1, len(st))):    # run too short for that: plain letter share
                tot = sum(letters[k0:k1]); acc = 0; st = []
                for k in range(k0, k1):
                    st.append(t0 + (t1 - t0) * acc / tot); acc += letters[k]
            for i, k in enumerate(range(k0, k1)):
                times[k] = [round(st[i], 3), round(st[i + 1] if i + 1 < len(st) else t1, 3)]
        lines[str(seg["id"])] = times
        all_letters = re.sub(r"[^a-z]", "", vo.lower())
        for (s, e), tok, tt in zip(spans, toks, times):
            total += 1
            est = L + (E - L) * len(re.sub(r"[^a-z]", "", vo[:s].lower())) / max(1, len(all_letters)) + 0.04
            if abs(tt[0] - est) > a.show:
                misses.append((seg["id"], tok, est, tt[0]))
    out = pathlib.Path(a.out) if a.out else proj / "audio" / "words.json"
    out.write_text(json.dumps({"model": a.model, "segments": [[s["id"], round(s["start"], 2), round(s["end"], 2)] for s in timing["segments"]],
                               "lines": lines}, indent=0))
    print(f"{out}: {total} words timed, {npause} pauses found inside lines")
    if misses:
        print(f"words where doc.W would be off by more than {a.show:.2f} s (kit.Timing now uses the heard time):")
        for i, tok, est, got in misses:
            print(f"  line {i:>2}  {tok:<16} estimate {est:6.2f}  heard {got:6.2f}  ({got - est:+.2f})")


if __name__ == "__main__":
    sys.exit(main())
