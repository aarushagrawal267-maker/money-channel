"""The skill's mix_soundtrack.py (read-only, imported) with one change (L031-L042's method; L042's mix_final.py without its
held duck key, which this film does not need): its pre-loudnorm limiter at -2.2 dBFS (0.78) instead of -0.9, so the few highest
voice peaks are held a little lower and the -15 LUFS mix lands under about -1.5 dBTP after AAC. Same arguments as
mix_soundtrack.py:
    python3 films/L043_sip_explained/mix_final.py --project films/L043_sip_explained --music audio/score.wav --music-db -6 \\
        --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 [--stems]
"""
import sys

sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import mix_soundtrack as M                                              # noqa: E402

_run = M.run


def run(args, *a, **k):
    args = [x.replace("alimiter=limit=0.9:", "alimiter=limit=0.78:") if isinstance(x, str) else x for x in args]
    return _run(args, *a, **k)


M.run = run
if __name__ == "__main__":
    M.main()
