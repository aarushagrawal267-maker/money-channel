"""Stage 4: put facts/stage4_block.py into films/L041_home_loan/facts.py (or the facts.py given as argv[1]), just above the
"later stages" line, between BEGIN / END markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM
BLOCK and the STAGE-2 / STAGE-3 BLOCKS are not touched: the script asserts that everything outside the block is byte-identical
to stage 3's facts.py (md5 below)."""
import hashlib, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "films/L041_home_loan/facts.py"
BLOCK = pathlib.Path(__file__).resolve().parent.parent / "facts" / "stage4_block.py"
if not BLOCK.exists():
    BLOCK = pathlib.Path(__file__).resolve().parent / "facts" / "stage4_block.py"
BASE_MD5 = "ef4c13ad35cb7d6aeeda1398d5801cd2"
B0, B1 = "# >>> STAGE-4 BLOCK BEGIN (insert_block41_s4.py)\n", "# <<< STAGE-4 BLOCK END\n"
LATER = "# ======================================================================== (later stages: add your blocks ABOVE this line)\n"
s = FACTS.read_text()
if B0 in s:
    head, rest = s.split(B0, 1)
    _, tail = rest.split(B1, 1)
    tail = tail[2:] if tail.startswith("\n\n") else tail
    base = head + tail
else:
    base = s
assert hashlib.md5(base.encode()).hexdigest() == BASE_MD5, "facts.py outside the stage-4 block changed"
i = base.index(LATER)
out = base[:i] + B0 + BLOCK.read_text().rstrip("\n") + "\n" + B1 + "\n\n" + base[i:]
tmp = FACTS.with_suffix(".py.tmp")
tmp.write_text(out)
tmp.replace(FACTS)                           # atomic: a render worker never reads a half-written facts.py
print("stage-4 block inserted:", FACTS)
