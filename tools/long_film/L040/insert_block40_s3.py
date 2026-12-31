"""Stage 3: put facts/stage3_block.py into films/L040_amul/facts.py, just above the "later stages" line, between BEGIN / END
markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 BLOCK are not touched: the script
asserts that everything outside the block is byte-identical to stage 2's facts.py (md5 below): the STAGE-2 BLOCK included."""
import hashlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = ROOT / "films/L040_amul/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage3_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage3_block.py"
BASE_MD5 = "045e55e38c3087920d85c1aefac4d12b"   # facts.py after stage 2 (the protected base)
B0, B1 = "# >>> STAGE-3 BLOCK BEGIN (insert_block40_s3.py)\n", "# <<< STAGE-3 BLOCK END\n"
LATER = "# ======================================================================== (later stages: add your blocks ABOVE this line)\n"
s = FACTS.read_text()
if B0 in s:
    head, rest = s.split(B0, 1)
    _, tail = rest.split(B1, 1)
    tail = tail[2:] if tail.startswith("\n\n") else tail
    base = head + tail
else:
    base = s
assert hashlib.md5(base.encode()).hexdigest() == BASE_MD5, "facts.py outside the stage-3 block changed (the MODEL, FILM and STAGE-2 BLOCKS are protected)"
i = base.index(LATER)
out = base[:i] + B0 + BLOCK.read_text().rstrip("\n") + "\n" + B1 + "\n\n" + base[i:]
FACTS.write_text(out)
print("stage-3 block inserted:", FACTS)
