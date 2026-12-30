"""Builds films/L035_infosys/items.py (stage 1 only) from scratchpad/L035/items/*.py and the generic items of L034's
items.py (line ranges checked). Later stages edit items.py directly and never re-run this."""
import pathlib
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L035/items")
L34 = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock/items.py").read_text().split("\n")
OUT = pathlib.Path("/home/user/money-channel/films/L035_infosys/items.py")


def take(a, b, first):
    blk = L34[a - 1:b]
    assert blk[0].startswith(first), (a, blk[0])
    return "\n".join(blk)


parts = [(D / "a_head.py").read_text().rstrip("\n"), "",
         "# ====================================================================== helpers (from L034)", "",
         take(196, 273, "def _rgba_img"), (D / "c_world.py").read_text().rstrip("\n"), "",
         "# ===================================================================== generic items (from L034 / L033, recoloured)", "",
         take(673, 850, "class BoardBand"), take(851, 947, "class SpeechPage"), take(948, 970, "class Pins"),
         take(1024, 1037, "class LitTxt"), take(1038, 1277, "def _chalky"), take(1278, 1282, "class DocPage"),
         take(1389, 1468, "def _card"), (D / "e_new.py").read_text().rstrip("\n"), ""]
s = "\n".join(parts)
# NumeralLit: re-ink exactly where FoldBoard._jboard prints the numeral
s = s.replace('draw_text(c, res, self.numeral, R.left() + 300, self.y + 260, 640, "sten", ACCENT_DEEP, a, 0.0, "left")',
              'draw_text(c, res, self.numeral, R.left() + 300, self.y + 230, 600, "sten", ACCENT_DEEP, a, 0.0, "left")')
s = s.replace("A J ticket's numeral is re-inked ORANGE", "A J panel's numeral is re-inked CORAL")
s = s.replace("The chapter's payoff STAMPED onto its U ticket", "The chapter's payoff PRINTED onto its U panel")
OUT.write_text(s)
print("items.py written:", len(s.split(chr(10))), "lines")
