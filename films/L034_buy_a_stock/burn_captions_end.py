"""Burn the captions the kit's way (the skill's burn_captions.py, highlighter style, read-only, imported), with ONE change for the
end screen: caption chunks that start inside the end screen (meta.json end_screen.start, the last 16 s: lines 105-106) are
centred under the floor (scene.END_AT, 30 % across) instead of the frame's middle and kept left of 58 %, so nothing enters
the right 40 % of the frame, where YouTube puts its end-screen elements; and a figure is never split from its unit across
two chunks (the stock chunker would leave "₹1.28" / "lakh crore", "63" / "paise", "₹35" / "lakh", "7 to 14" / "days"),
and the system's name in line 26 is shown as NEAT+ (the text has "NEAT plus", as the voice reads it).
Every other caption is exactly the skill's, from script.json's text (NSE, BSE, SEBI, NSDL, CDSL, NEAT+, demat, Karvy, CAS,
STT, T+1, paise, ₹ with lakh / crore in Indian digit grouping as the script has them). (L025-L033's method.) The SRT: run
this file with --srt-only --out out/captions.srt.

    python3 films/L034_buy_a_stock/burn_captions_end.py --project films/L034_buy_a_stock \\
        --video out/final.mp4 --audio audio/mix.m4a --style highlighter --out out/final_captions.mp4 --workers 3

(The patch sits at module level, so the spawned workers, which import this file as __mp_main__, get it too.)
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"))
import captions                                                         # noqa: E402
import burn_captions                                                    # noqa: E402
from engine import text_width                                           # noqa: E402

END_T = json.loads((HERE / "meta.json").read_text())["end_screen"]["start"]
CENTRE = 0.30                                   # the floor's centre in the end-screen frame (scene.END_AT[0])
RIGHT_MAX = 0.58                                # the caption box's right edge stays left of this (the right 40 % is plain)
_orig = captions.Captions._highlighter


def _highlighter(self, cv, c, t):
    if c["t0"] < END_T - 0.05:
        return _orig(self, cv, c, t)
    k = self.k; size = 66 * k; pad = 26 * k
    words = [w.upper() for w, _ in c["words"]]
    total = sum(text_width(self.res, w, size, "cond", 0.03) for w in words) + size * 0.28 * (len(words) - 1) + 2 * pad
    s = min(1.0, (RIGHT_MAX - 0.05) * self.W / total)    # a long end-screen chunk is drawn a little smaller to fit
    tw = total * s
    cx = min(max(CENTRE * self.W, 0.05 * self.W + tw / 2), RIGHT_MAX * self.W - tw / 2)
    assert cx - tw / 2 >= 0.04 * self.W and cx + tw / 2 <= RIGHT_MAX * self.W + 1, (words, total, s)
    y = self.H * 0.897                                   # the highlighter's baseline: the scaling keeps it in place
    cv.save(); cv.translate(cx, y); cv.scale(s, s); cv.translate(-self.W / 2, -y)
    _orig(self, cv, c, t)
    cv.restore()


captions.Captions._highlighter = _highlighter

UNIT = re.compile(r"(lakh|crore|paise|days|rupees|billion|million|thousand|percent)", re.I)


def display_fixes(ws):
    """(L034) names the captions would spell oddly from script.json's text: "NEAT plus" (line 26: the voice reads the
    system's name) is shown as NEAT+, so it never reads as 'NEAT plus numbers'."""
    out, i = [], 0
    while i < len(ws):
        w, t = ws[i]
        if w == "NEAT" and i + 1 < len(ws) and ws[i + 1][0].lower().startswith("plus"):
            out.append(("NEAT+" + ws[i + 1][0][4:], t)); i += 2
            continue
        out.append((w, t)); i += 1
    return out


def chunks_fixed(timing, style):
    """The skill's chunks_for (same greedy split), with one fix: a figure never ends a chunk while its unit starts the
    next ("€19.9" / "billion, and ..." read as €19.9 for half a second): the figure moves into the next chunk, which is
    split again after the unit (or at its middle) if it grew past the style's word limit."""
    mx = captions.MAX_WORDS[style]
    out = []
    for seg in timing["segments"]:
        ws = display_fixes(captions.words_with_times(seg))
        groups, cur = [], []
        for i, (w, t) in enumerate(ws):
            cur.append((w, t))
            if len(cur) >= mx or (w[-1] in ".,?!;:" and len(cur) >= max(2, mx // 2)) or i == len(ws) - 1:
                groups.append(cur); cur = []
        k = 0
        while k < len(groups) - 1:
            a_, b_ = groups[k], groups[k + 1]
            if re.search(r"\d", a_[-1][0]) and UNIT.match(b_[0][0]):
                b_.insert(0, a_.pop())
                if not a_:
                    groups.pop(k)
                    continue
                if len(b_) > mx:
                    cut = 2 if b_[1][0][-1] in ".,?!;:" else mx // 2
                    groups[k + 1:k + 2] = [b_[:cut], b_[cut:]]
            k += 1
        line = [{"words": g, "t0": g[0][1]} for g in groups]
        for x_, y_ in zip(line, line[1:]):
            x_["t1"] = y_["t0"]
        line[-1]["t1"] = seg["end"] + 0.25
        out += line
    return out


captions.chunks_for = chunks_fixed

if __name__ == "__main__":
    burn_captions.main()
