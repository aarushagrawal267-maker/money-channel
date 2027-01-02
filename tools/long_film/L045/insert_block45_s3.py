"""Stage 3 (READY, written by stage 2): put facts/stage3_block.py into films/L045_car_true_cost/facts.py, just above the "later
stages" line, between BEGIN / END markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK and the
STAGE-2 BLOCK are not touched: the script asserts that everything outside the stage-3 block is byte-identical to the facts.py
stage 2 left (md5 below). Optional args for a dry test: insert_block45_s3.py [FACTS_PATH] [BLOCK_PATH]."""
import hashlib, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "films/L045_car_true_cost/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage3_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage3_block.py"
if len(sys.argv) > 2:
    BLOCK = pathlib.Path(sys.argv[2])
STAGE2_MD5 = "9cd9bc5cca33e28ab22c9ffac96d329a"   # facts.py md5 after stage 2 (STATE.md)
B0, B1 = "# >>> STAGE-3 BLOCK BEGIN (insert_block45_s3.py)\n", "# <<< STAGE-3 BLOCK END\n"
LATER = "# ======================================================================== (later stages: add your blocks ABOVE this line)\n"
s = FACTS.read_text()
if B0 in s:
    head, rest = s.split(B0, 1)
    _, tail = rest.split(B1, 1)
    tail = tail[2:] if tail.startswith("\n\n") else tail
    base = head + tail
else:
    base = s
assert hashlib.md5(base.encode()).hexdigest() == STAGE2_MD5, "facts.py outside the stage-3 block changed"
i = base.index(LATER)
out = base[:i] + B0 + BLOCK.read_text().rstrip("\n") + "\n" + B1 + "\n\n" + base[i:]
FACTS.write_text(out)
print("stage-3 block inserted:", FACTS)
