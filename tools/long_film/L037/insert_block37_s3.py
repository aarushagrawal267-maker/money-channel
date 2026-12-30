"""Stage 3: put facts/stage3_block.py into films/L037_retirement_number/facts.py, just above the "later stages" line,
between BEGIN / END markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK and stage 2's
block are not touched: the script asserts that everything outside the stage-3 block is byte-identical to stage 2's
facts.py (md5 below)."""
import hashlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = ROOT / "films/L037_retirement_number/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage3_block.py"
STAGE2_MD5 = "539c9d2e08a54a33618fd0aa2c4c517f"
B0, B1 = "# >>> STAGE-3 BLOCK BEGIN (insert_block37_s3.py)\n", "# <<< STAGE-3 BLOCK END\n"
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
