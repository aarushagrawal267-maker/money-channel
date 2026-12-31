"""Stage 4: put facts/stage4_block.py into films/L037_retirement_number/facts.py, just above the "later stages" line,
between BEGIN / END markers (re-running replaces the block in place). The MODEL BLOCK, stage 1's FILM BLOCK and stage 3's
block are not touched: the script asserts that everything outside the stage-4 block is byte-identical to stage 3's
facts.py (md5 below). Usage: python3 insert_block37_s4.py [FACTS.py] (default: the film's; a dev copy works too)."""
import hashlib, os, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
FACTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "films/L037_retirement_number/facts.py"   # or a dev copy
_H = pathlib.Path(__file__).resolve().parent
BLOCK = next(p for p in (_H / "facts" / "stage4_block.py", _H.parent / "facts" / "stage4_block.py") if p.exists())
STAGE3_MD5 = "aea9f12c8c94da720095e0baa99d9f66"
B0, B1 = "# >>> STAGE-4 BLOCK BEGIN (insert_block37_s4.py)\n", "# <<< STAGE-4 BLOCK END\n"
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
tmp = FACTS.with_name(".facts_s4_tmp.py")
tmp.write_text(out)
os.replace(tmp, FACTS)                     # atomic: a render worker never reads a half-written facts.py
print("stage-4 block inserted:", FACTS)
