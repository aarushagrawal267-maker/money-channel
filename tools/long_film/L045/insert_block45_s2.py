"""Stage 2: put facts/stage2_block.py into films/L045_car_true_cost/facts.py, just above the "later stages" line, between BEGIN /
END markers (re-running replaces the block in place). The MODEL BLOCK and stage 1's FILM BLOCK are not touched: the script
asserts that everything outside the block is byte-identical to stage 1's facts.py (md5 below)."""
import hashlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = ROOT / "films/L045_car_true_cost/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage2_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage2_block.py"
STAGE1_MD5 = "50d86aaf75aa1d96bfeb4790f894951e"   # facts.py md5 after stage 1 (STATE.md)
B0, B1 = "# >>> STAGE-2 BLOCK BEGIN (insert_block45_s2.py)\n", "# <<< STAGE-2 BLOCK END\n"
LATER = "# ======================================================================== (later stages: add your blocks ABOVE this line)\n"
s = FACTS.read_text()
if B0 in s:
    head, rest = s.split(B0, 1)
    _, tail = rest.split(B1, 1)
    tail = tail[2:] if tail.startswith("\n\n") else tail
    base = head + tail
else:
    base = s
assert hashlib.md5(base.encode()).hexdigest() == STAGE1_MD5, "facts.py outside the stage-2 block changed"
i = base.index(LATER)
out = base[:i] + B0 + BLOCK.read_text().rstrip("\n") + "\n" + B1 + "\n\n" + base[i:]
FACTS.write_text(out)
print("stage-2 block inserted:", FACTS)
