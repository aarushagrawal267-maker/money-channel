"""Stage 4 (TEMPLATE, written by stage 3): put facts/stage4_block.py into films/L044_nirma/facts.py, just above the "later
stages" line, between BEGIN / END markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK, the
STAGE-2 and the STAGE-3 BLOCKS are not touched: the script asserts that everything outside the stage-4 block is byte-identical to
the facts.py stage 3 left (md5 below)."""
import hashlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = ROOT / "films/L044_nirma/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage4_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage4_block.py"
STAGE3_MD5 = "4612a10a4470b556ac3fb92d0063c58c"   # facts.py md5 after stage 3 (STATE.md)
B0, B1 = "# >>> STAGE-4 BLOCK BEGIN (insert_block44_s4.py)\n", "# <<< STAGE-4 BLOCK END\n"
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
