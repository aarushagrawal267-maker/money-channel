"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus ONE sound of this film's
own, 'coin': a struck copper coin ringing (inharmonic partials of a free metal disc, a short click, slow beating), for the
copper medallions and discs struck on their words and the −$360 struck into the centre boss. Nothing to license.

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L024_inflation --cues   # sfx_cues.json
    python3 films/L024_inflation/make_sfx.py                                                       # audio/sfx.wav

(build_sfx.py alone refuses the 'coin' cues: use this script. tools/film_build.sh ... final would also drop the score;
STATE.md "Done (stage 4)" has the commands.)
"""
import inspect
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"))
import build_sfx as B                                                   # noqa: E402


def coin(seed):
    """a struck copper coin: five inharmonic partials (a free metal disc), each a close pair that beats slowly, with
    their own decays; a short bright click on the strike"""
    rng = np.random.default_rng(seed)
    n = B.n_of(1.5); t = np.arange(n) / B.SR
    f0 = rng.uniform(1750, 2350)
    out = np.zeros(n)
    for r, amp, dec in ((1.0, 1.0, 0.95), (1.59, 0.55, 0.62), (2.14, 0.42, 0.45), (2.65, 0.28, 0.32), (3.6, 0.14, 0.2)):
        f = f0 * r * rng.uniform(0.995, 1.005)
        d = rng.uniform(0.4, 1.1)                                       # the beat (Hz) between the pair
        ph = rng.uniform(0, 6.28)
        out += amp * np.exp(-t / dec) * 0.5 * (np.sin(2 * np.pi * f * t + ph) + np.sin(2 * np.pi * (f + d) * t + ph + 0.7))
    out *= np.minimum(1.0, t / 0.002)                                   # no step at the start
    click = B.hit(B.n_of(0.02), 3000, 11000, 0.003, seed + 5) * 0.5
    out[:len(click)] += click
    return B._lead(out * 0.55)


B.SOUNDS["coin"] = coin


def main():
    cues = json.loads((HERE / "sfx_cues.json").read_text())
    total = cues["duration"]
    unknown = sorted({c["type"] for c in cues["cues"]} - B.SOUNDS.keys())
    if unknown:
        sys.exit(f"unknown cue kinds: {unknown}")
    bed = B.Bed(total)
    for i, c in enumerate(cues["cues"]):
        fn = B.SOUNDS[c["type"]]
        kw = {"dur": c["dur"]} if "dur" in c and "dur" in inspect.signature(fn).parameters else {}
        bed.add(fn(seed=100 + i, **kw), max(c["t"], 0), gain=c.get("gain", 1.0), pan=((i * 37) % 11 - 5) / 20)
    out = HERE / "audio" / "sfx.wav"
    bed.render(out)
    kinds = {}
    for c in cues["cues"]:
        kinds[c["type"]] = kinds.get(c["type"], 0) + 1
    print(f"sfx: {out}  ({len(cues['cues'])} cues, {total:.1f}s)  " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))


if __name__ == "__main__":
    main()
