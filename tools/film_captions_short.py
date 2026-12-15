#!/usr/bin/env python3
"""Phone-sized captions for a vertical Short film (used by tools/film_build.sh final for format "short").

tools/film_build.sh final burns the skill's `highlighter` captions, but they are sized for a 16:9 frame:
on 1080x1920 they come out about 37 px tall at 90% of the height, which is too small for a phone and sits
under YouTube's own title/channel overlay. This re-burns the SAME style from out/final.mp4, about 1.8x
larger, 4 words at a time, at 79% of the height (above YouTube's bottom overlay, below the scene's 70% line),
never wider than 78% of the frame (clear of the buttons on the right).

  python3 tools/film_captions_short.py films/<id>        # -> films/<id>/out/final_captions.mp4
"""
import json
import multiprocessing as mp
import pathlib
import subprocess
import sys
import time

PROJ = pathlib.Path(sys.argv[1]).resolve()
SKILL = pathlib.Path(__file__).resolve().parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"
sys.path.insert(0, str(SKILL))

SCALE, YPOS, MAXW, WORDS = 1.8, 0.79, 0.78, 4


def make_captions(w, h, timing, fonts):
    import captions
    import skia
    from engine import text_width
    captions.MAX_WORDS["highlighter"] = WORDS

    class ShortCaptions(captions.Captions):
        def layer(self, t):
            c = self.active(t)
            if c is None:
                return None
            size = 66 * self.k
            words = [x.upper() for x, _ in c["words"]]
            total = sum(text_width(self.res, x, size, "cond", 0.03) for x in words) + size * 0.28 * (len(words) - 1) + 52 * self.k
            s = min(SCALE, MAXW * self.W / total)
            with self.surface as cv:
                cv.clear(skia.Color(0, 0, 0, 0))
                cv.save(); cv.translate(self.W / 2, self.H * YPOS); cv.scale(s, s); cv.translate(-self.W / 2, -self.H * 0.897)
                self._highlighter(cv, c, t)
                cv.restore()
            return self.surface.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)

    return ShortCaptions("highlighter", w, h, timing, fonts)


def worker(args):
    video, f0, f1, fps, w, h, out, timing, fonts = args
    import numpy as np
    cap = make_captions(w, h, timing, fonts)
    y0 = int(h * 0.72)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{f0 / fps:.4f}", "-i", str(video), "-frames:v", str(f1 - f0),
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    size = w * h * 3
    for n in range(f0, f1):
        buf = dec.stdout.read(size)
        if len(buf) < size:
            break
        frame = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        layer = cap.layer(n / fps)
        if layer is not None:
            frame = frame.copy()
            a = layer[y0:, :, 3:4].astype(np.float32) * (1 / 255.0)
            frame[y0:] = np.clip(frame[y0:].astype(np.float32) * (1 - a) + layer[y0:, :, :3], 0, 255).astype(np.uint8)
        enc.stdin.write(frame.tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()
    return f0, f1


def main():
    from burn_captions import probe
    video, audio, out = PROJ / "out" / "final.mp4", PROJ / "audio" / "mix.m4a", PROJ / "out" / "final_captions.mp4"
    timing = json.loads((PROJ / "audio" / "timing.json").read_text())
    w, h, fps, nb = probe(video)
    work = PROJ / "out" / "burn"; work.mkdir(parents=True, exist_ok=True)
    for old in work.glob("*.mp4"):
        old.unlink()
    k = 3
    b = [nb * i // k for i in range(k + 1)]
    jobs = [(str(video), b[i], b[i + 1], fps, w, h, work / f"b{i:02d}.mp4", timing, str(PROJ / "fonts")) for i in range(k)]
    t0 = time.time()
    with mp.get_context("spawn").Pool(k) as pool:
        list(pool.imap_unordered(worker, jobs))
    lst = work / "list.txt"; lst.write_text("".join(f"file '{j[6].resolve()}'\n" for j in jobs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(audio), "-map", "0:v", "-map", "1:a",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-c:v", "copy", "-movflags", "+faststart", str(out)], check=True)
    print(f"wrote {out} in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
