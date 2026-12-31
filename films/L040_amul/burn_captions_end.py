"""Burn the captions the kit's way (the skill's burn_captions.py, highlighter style, read-only, imported), with ONE change for the
end screen: caption chunks that start inside the end screen (meta.json end_screen.start, the last 16 s: lines 94-95)
are centred under the yard (scene.END_AT, 30 % across) instead of the frame's middle and kept left of 58 %, so nothing
enters the right 40 % of the frame, where YouTube puts its end-screen elements; a figure is never split from its unit
across two chunks ("3.1" / "crore", "18,600" / "village") nor from the rest of its range; a name is never split (Sudha
Narayanan, Tribhuvandas Patel, Verghese Kurien, Amul Dairy, World Bank, World Food Programme, New Zealand, Colombo Plan,
Operation Flood, European Economic Community, Polson's Kaira district); a chunk wider than 88 % of the frame is split at the
word boundary nearest its middle. Every other caption is exactly the skill's, from script.json's text (Amul, Kaira, Anand,
Samarkha, Polson, Bombay, Kurien, Dalaya, UNICEF, FAO, NDDB, GCMMF, EEC; ₹ with lakh / crore, litres, 3.1 crore, 18,600,
253.81 million tonnes, 2.3%, 11.6%, as the script has them: the captions read "Amul", "Kurien", "crore" and "lakh" whatever
Whisper hears). (L025-L039's method; L039's file copied.) The SRT: run this file with --srt-only --out out/captions.srt.

    python3 films/L040_amul/burn_captions_end.py --project films/L040_amul \\
        --video out/final.mp4 --audio audio/mix.m4a --style highlighter --out out/final_captions.mp4 --workers 3

(The patch sits at module level, so the spawned workers, which import this file as __mp_main__, get it too.)
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import captions                                                         # noqa: E402
import burn_captions                                                    # noqa: E402
from engine import text_width                                           # noqa: E402

END_T = json.loads((HERE / "meta.json").read_text())["end_screen"]["start"]
CENTRE = 0.30                                   # the room's centre in the end-screen frame (scene.END_AT[0])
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

UNIT = re.compile(r"(lakh|crore|litres|kilometres|days|rupees|billion|million|thousand|percent|tonnes|grams|weeks|months|years|times|per|farmers|village|co-operatives|milksheds|unions|Olympic)", re.I)


NUMW = re.compile(r"(one|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|"
                  r"hundred|twenty-nine|twenty-five)")
BIG = re.compile(r"(thousand|hundred|lakh|crore|percent)", re.I)
PAIRS = {("Sudha", "Narayanan"), ("Tribhuvandas", "Patel"), ("Verghese", "Kurien"), ("Amul", "Dairy"), ("World", "Bank"),
         ("New", "Zealand"), ("Colombo", "Plan"), ("Operation", "Flood"), ("Olympic", "pools"), ("milk", "commissioner")}
NAMES = (("World", "Food", "Programme"), ("European", "Economic", "Community"), ("National", "Dairy", "Development", "Board"))


def display_fixes(ws):
    """(L035) a person's initials are never split from the name across two caption chunks (the stock chunker breaks
    after a full stop: "N. S." / "Raghavan"): an initial ("N.", one capital and a full stop) is joined to the words that
    follow it, so "N. S. Raghavan", "S. Gopalakrishnan", "K. Dinesh" and "S. D. Shibulal" each read as one name."""
    out, i = [], 0
    while i < len(ws):
        w, t = ws[i]
        hit = next((nm for nm in NAMES if tuple(re.sub(r"[^\w]", "", x) for x, _ in ws[i:i + len(nm)]) == nm), None)
        if hit:                                                      # (L039) a name of three or four words in one piece
            out.append((" ".join(x for x, _ in ws[i:i + len(hit)]), t)); i += len(hit)
            continue
        if i + 1 < len(ws) and (re.sub(r"\W", "", w), re.sub(r"\W", "", ws[i + 1][0])) in PAIRS:   # (L037) a name in one piece
            out.append((w + " " + ws[i + 1][0], t)); i += 2
            continue
        j = i
        while len(ws[j][0]) == 2 and ws[j][0][0].isupper() and ws[j][0][1] == "." and j + 1 < len(ws):
            j += 1
        if j > i:
            out.append((" ".join(x for x, _ in ws[i:j + 1]), t)); i = j + 1
            continue
        out.append((w, t)); i += 1
    return out


_RES = []


def _width(g):
    """the highlighter's box width at 1920 px (its size 66, tracking 0.03, word gap 0.28 x size, padding 26 each side)"""
    if not _RES:
        from engine import Res
        _RES.append(Res(0.5, None, HERE / "fonts"))
    ws = [w.upper() for w, _ in g]
    return sum(text_width(_RES[0], w, 66, "cond", 0.03) for w in ws) + 66 * 0.28 * (len(ws) - 1) + 52


def _fit(g, limit=0.88 * 1920):
    """(L035) a chunk wider than 88 % of the frame (a run of founders' names with their initials) is split in two at the
    word boundary nearest its middle, after a comma where one is near; recursively"""
    if len(g) < 2 or _width(g) <= limit:
        return [g]
    best, score = 1, None
    for i in range(1, len(g)):
        d = abs(_width(g[:i]) - _width(g[i:]))
        if g[i - 1][0].endswith(","):
            d *= 0.6
        if score is None or d < score:
            best, score = i, d
    return _fit(g[:best], limit) + _fit(g[best:], limit)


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
            spelled = NUMW.fullmatch(re.sub(r"\W", "", a_[-1][0].lower())) and BIG.match(b_[0][0])     # (L038) "forty" / "thousand"
            if (re.search(r"\d", a_[-1][0]) and (UNIT.match(b_[0][0]) or b_[0][0].lower() == "to")) or spelled:   # (L036) "35" / "to 40%"
                b_.insert(0, a_.pop())
                if not a_:
                    groups.pop(k)
                    continue
                if len(b_) > mx:
                    cut = 2 if b_[1][0][-1] in ".,?!;:" else mx // 2
                    groups[k + 1:k + 2] = [b_[:cut], b_[cut:]]
            k += 1
        groups = [h for g in groups for h in _fit(g)]
        line = [{"words": g, "t0": g[0][1]} for g in groups]
        for x_, y_ in zip(line, line[1:]):
            x_["t1"] = y_["t0"]
        line[-1]["t1"] = seg["end"] + 0.25
        out += line
    return out


captions.chunks_for = chunks_fixed

if __name__ == "__main__":
    burn_captions.main()
