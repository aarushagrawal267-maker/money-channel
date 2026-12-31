"""Stage 4: put facts/stage4_block.py into films/L038_maruti_800/facts.py, just above the "later stages" line (after the
STAGE-3 block), between BEGIN / END markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK
and the STAGE-2 / STAGE-3 BLOCKS are not touched: the script asserts that everything outside the stage-4 block is byte-identical to
facts.py as stage 3 left it (md5 below)."""
import hashlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
import sys
FACTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "films/L038_maruti_800/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage4_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage4_block.py"
STAGE3_MD5 = "7dfd536833177b4f0b1b943684269d5e"
B0, B1 = "# >>> STAGE-4 BLOCK BEGIN (insert_block38_s4.py)\n", "# <<< STAGE-4 BLOCK END\n"
LATER = "# ======================================================================== (later stages: add your blocks ABOVE this line)\n"
s = FACTS.read_text()
if B0 in s:
    head, rest = s.split(B0, 1)
    _, tail = rest.split(B1, 1)
    tail = tail[2:] if tail.startswith("\n\n") else tail
    base = head + tail
else:
    base = s
assert hashlib.md5(base.encode()).hexdigest() == STAGE3_MD5, "facts.py outside the stage-4 block changed"
i = base.index(LATER)
out = base[:i] + B0 + BLOCK.read_text().rstrip("\n") + "\n" + B1 + "\n\n" + base[i:]
FACTS.write_text(out)
print("stage-4 block inserted:", FACTS)
