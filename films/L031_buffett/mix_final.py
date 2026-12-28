"""The skill's mix_soundtrack.py (read-only, imported) with one change: its pre-loudnorm limiter at -3.3 dBFS instead of
-0.9, so the few highest voice peaks are held 0.5 dB or so lower and the -15 LUFS mix lands at about -1.8 dBTP after AAC
(the stock settings gave -1.3 dBTP for this voice). Same arguments as mix_soundtrack.py."""
import pathlib, sys
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import mix_soundtrack as M
_run = M.run


def run(args, *a, **k):
    return _run([x.replace("alimiter=limit=0.9:", "alimiter=limit=0.68:") if isinstance(x, str) else x for x in args], *a, **k)


M.run = run
if __name__ == "__main__":
    M.main()
