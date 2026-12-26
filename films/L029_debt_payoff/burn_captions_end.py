"""Burn the captions the kit's way (the skill's burn_captions.py, highlighter style, read-only, imported), with ONE change for the
end screen: caption chunks that start inside the end screen (meta.json end_screen.start, the last 16 s: lines 97-98) are
centred under the control wall (scene.END_AT, 30.5 % across) instead of the frame's middle, so nothing enters the right 40 % of the
frame, where YouTube puts its end-screen elements. Every other caption is exactly the skill's. (L025-L028's method.)

    python3 films/L029_debt_payoff/burn_captions_end.py --project films/L029_debt_payoff \\
        --video out/final.mp4 --audio audio/mix.m4a --style highlighter --out out/final_captions.mp4 --workers 3

(The patch sits at module level, so the spawned workers, which import this file as __mp_main__, get it too.)
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"))
import captions                                                         # noqa: E402
import burn_captions                                                    # noqa: E402
from engine import text_width                                           # noqa: E402

END_T = json.loads((HERE / "meta.json").read_text())["end_screen"]["start"]
CENTRE = 0.305                                  # the wall's centre in the end-screen frame (scene.END_AT[0])
RIGHT_MAX = 0.58                                # the caption box's right edge stays left of this (the right 40 % is plain)
_orig = captions.Captions._highlighter


def _highlighter(self, cv, c, t):
    if c["t0"] < END_T - 0.05:
        return _orig(self, cv, c, t)
    k = self.k; size = 66 * k; pad = 26 * k
    words = [w.upper() for w, _ in c["words"]]
    total = sum(text_width(self.res, w, size, "cond", 0.03) for w in words) + size * 0.28 * (len(words) - 1) + 2 * pad
    cx = min(max(CENTRE * self.W, 0.05 * self.W + total / 2), RIGHT_MAX * self.W - total / 2)
    assert cx - total / 2 >= 0.04 * self.W and cx + total / 2 <= RIGHT_MAX * self.W + 1, (words, total)
    cv.save(); cv.translate(cx - self.W / 2, 0)
    _orig(self, cv, c, t)
    cv.restore()


captions.Captions._highlighter = _highlighter

if __name__ == "__main__":
    burn_captions.main()
