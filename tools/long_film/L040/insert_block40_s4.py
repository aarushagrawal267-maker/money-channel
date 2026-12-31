"""Stage 4: put facts/stage4_block.py into films/L040_amul/facts.py, just above the "later stages" line, between BEGIN / END
markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS are not touched: the script
asserts that everything outside the block is byte-identical to stage 3's facts.py (md5 below): the STAGE-2 and STAGE-3 BLOCKS included.
FACTS=<path> targets another copy (stage 4 built chapter 6 in a scratch copy while chapters 1-5 rendered)."""
import hashlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
import os
FACTS = pathlib.Path(os.environ.get("FACTS", str(ROOT / "films/L040_amul/facts.py")))
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage4_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage4_block.py"
BASE_MD5 = "3d59d600772e91e9e027971c4f355ae3"   # facts.py after stage 3 (the protected base)
B0, B1 = "# >>> STAGE-4 BLOCK BEGIN (insert_block40_s4.py)\n", "# <<< STAGE-4 BLOCK END\n"
LATER = "# ======================================================================== (later stages: add your blocks ABOVE this line)\n"
s = FACTS.read_text()
if B0 in s:
    head, rest = s.split(B0, 1)
    _, tail = rest.split(B1, 1)
    tail = tail[2:] if tail.startswith("\n\n") else tail
    base = head + tail
else:
    base = s
assert hashlib.md5(base.encode()).hexdigest() == BASE_MD5, "facts.py outside the stage-4 block changed (the MODEL, FILM, STAGE-2 and STAGE-3 BLOCKS are protected)"
i = base.index(LATER)
out = base[:i] + B0 + BLOCK.read_text().rstrip("\n") + "\n" + B1 + "\n\n" + base[i:]
tmp = FACTS.with_suffix('.py.tmp'); tmp.write_text(out); tmp.rename(FACTS)        # atomic (a render worker may load it)
print("stage-4 block inserted:", FACTS)
