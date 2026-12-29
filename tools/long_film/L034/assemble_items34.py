"""Builds films/L034_buy_a_stock/items.py (stage 1): docstring + imports/helpers copied from L033's items.py + THE RELAY's
palette, geometry, textures and board (scratchpad/L034/items/part_world.py, part_board.py) + L033's generic items
(BoardBand ... DocPage, recoloured by name) + THE RELAY's stage-1 items (part_new.py). Stage 1 only; later stages edit
items.py directly (add a docstring line for every new item)."""
import pathlib, re
S = pathlib.Path("/home/user/money-channel/films/L033_nokia/items.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L034/items")
OUT = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock/items.py")
def idx(prefix, start=0):
    for i in range(start, len(S)):
        if S[i].startswith(prefix):
            return i
    raise KeyError(prefix)
imp0 = idx("import math")
imp1 = idx("HERE = pathlib.Path")
h0 = idx("def _rgba_img")
h1 = idx("def paper_tex")
g0 = idx("class BoardBand")
g1 = idx("class DocPage")
gen = "\n".join(S[g0:g1])
gen = gen.replace("Lets an old cluster sink back into the bolt", "Lets an old cluster sink back into the floor")
gen = gen.replace("pink ring", "accent ring").replace("rani pink", "the accent").replace("RANI PINK", "ORANGE")
doc = (D / "docstring.txt").read_text().rstrip("\n")
parts = ['"""' + doc + '\n"""', "\n".join(S[imp0:imp1]), (D / "part_world.py").read_text(),
         "\n".join(S[h0:h1]), (D / "part_board.py").read_text(),
         "\n# ===================================================================== generic items (from L033 / L032, recoloured)\n", gen,
         (D / "part_new.py").read_text()]
OUT.write_text("\n".join(parts))
print("items.py", len(OUT.read_text().split("\n")), "lines")
