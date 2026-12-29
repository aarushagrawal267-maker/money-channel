"""Stage 1: writes films/L033_nokia/scene.py from L032's scaffold (the geometry, board and names changed). Do NOT re-run
after stage 1: later stages edit scene.py by hand only if they must."""
s = open("/home/user/money-channel/films/L032_dhirubhai/scene.py").read()
i0 = s.index("import importlib.util")
body = s[i0:]
doc = open("/tmp/claude-0/s/304593061043/scratchpad/L033/tools/scene_doc.txt").read()
R = [
 ('''from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CREAM, CX, DIMTXT, FOLD_DX, GHOST, INK, MUTE, NCOL, NROW, PAPER,  # noqa: E402
                   ROLL_X, RY, SW_H, SW_W, TICKET_H, TICKET_W, X_LEFT, X_RIGHT, BoardBand, CounterBoard, Flash,
                   NumeralLit, PaintMark)''', '''from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CREAM, CX, DIMTXT, EXTENT, FOLD_DX, GHOST, INK, MUTE, NCOL,  # noqa: E402
                   NROW, PAPER, RY, SW_H, SW_W, TICKET_H, TICKET_W, X_LEFT, X_RIGHT, BoardBand, Flash, NumeralLit,
                   PaintMark, RiverBoard)'''),
 ('''# the look: a teak counter under a warm lamp (the board itself is items.CounterBoard)
LOOK = dict(LOOKS["charcoal"], bg=(18, 14, 12), grade=(1.05, 1.0, 0.95), grain=0.03, glow=0.10, vignette=0.55, curve=0.10,
            dim=(14, 8, 6))''', '''# the look: a northern river at evening (the board itself is items.RiverBoard)
LOOK = dict(LOOKS["charcoal"], bg=(10, 14, 12), grade=(1.02, 1.0, 0.98), grain=0.03, glow=0.10, vignette=0.50, curve=0.10,
            dim=(6, 10, 10))'''),
 ('LINES = {1: (1, 18), 2: (19, 29), 3: (30, 40), 4: (41, 54), 5: (55, 63), 6: (64, 81)}      # first, last line id\nFINALE = (82, 83)',
  'LINES = {1: (1, 21), 2: (22, 31), 3: (32, 44), 4: (45, 65), 5: (66, 76), 6: (77, 98)}      # first, last line id\nFINALE = (99, 100)'),
 ("BOARD = (-11000.0, -8500.0, 38000.0, 17500.0)             # the counter (CounterBoard's extent)",
  "BOARD = EXTENT                                             # the world (RiverBoard's land rect)"),
 ("END_AT = (0.30, 0.37)                                      # where the counter's centre sits in the final frame",
  "END_AT = (0.30, 0.39)                                      # where the world's centre sits in the final frame"),
 ("Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole counter in the left 54 % of the frame",
  "Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole river in the left 54 % of the frame"),
 ("    board = film.add(CounterBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND, props=PROPS, sw_n=F.SW_FY26_N))",
  "    board = film.add(RiverBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND, buildings=BUILDINGS))"),
 ("\"\"\"unit vector of the route's direction along chapter ch's row (right for odd, left for even)\"\"\"",
  "\"\"\"unit vector of the river's flow along chapter ch's reach (right for odd, left for even)\"\"\""),
 ('''        """A source / assumption line (the smallest type allowed: 96 world px Teko = 26 px caps at the station zoom)."""''',
  '''        """A source / assumption line (84 world px Fira Condensed is the floor: about 23 px caps at the station zoom)."""'''),
 ('spec_from_file_location(f"l032_ch{ch:02d}", path)', 'spec_from_file_location(f"l033_ch{ch:02d}", path)'),
 ('spec_from_file_location("l032_finale", path)', 'spec_from_file_location("l033_finale", path)'),
 ("    # In the 2.8 s pause after chapter ch: the camera follows the bolt to the U ticket (the payoff is stamped at E + 0.30),\n    # holds it (E + 0.55 .. E + 1.10), follows the fold DOWN to the next J ticket (one row lower) and holds it while its\n    # numeral is re-inked rani pink (L(next) - 0.30), then the chapter takes over.",
  "    # In the 2.8 s pause after chapter ch: the camera follows the river to the U board (the payoff is stencilled at\n    # E + 0.30), holds it (E + 0.55 .. E + 1.10), follows the bend DOWN to the next J board (one reach lower) and holds it\n    # while its numeral is re-painted violet (L(next) - 0.30), then the chapter takes over."),
 ("lift = 0.10 * 2160 / 0.62                               # the ticket sits at about 40 % down (above the captions)",
  "lift = 0.10 * 2160 / 0.62                               # the board sits at about 40 % down (above the captions)"),
 ("items.CounterBoard draws everything", "items.RiverBoard draws everything"),
 ('''    """No finale yet: from chapter 6's last key (line 81 ends; its 3.6 s gap_after is the lift-off), the camera lifts off
    the U6 ticket and pulls back until the whole counter sits LEFT of the middle (its centre at END_AT, 6-54 % across,
    above the captions); from the end screen's start (L(82) - 0.4) nothing enters the right 40 % (the dark shop floor).
    Lines 82-83 are spoken over the whole counter. Replace with chapters/finale.py."""''',
  '''    """No finale yet: from chapter 6's last key (line 98 ends; its 3.6 s gap_after is the lift-off), the camera lifts off
    the U6 board and pulls back until the whole river sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (L(99) - 0.4) nothing enters the right 40 % (the dark forest edge).
    Lines 99-100 are spoken over the whole river. Replace with chapters/finale.py."""'''),
 ("dark ink on the light bolt", "dark ink on the pale pine"),
 ("    # ---------------------------------------------------------------- the payoffs (U tickets) and the J numerals",
  "    # ---------------------------------------------------------------- the payoffs (U boards) and the J numerals"),
]
for a, b in R:
    assert a in body, a[:80]
    body = body.replace(a, b)
i_p = body.index("# the merchant's things on the counter")
i_q = body.index("def st_xy(ch, k):")
body = body[:i_p] + '''# things on the banks, seen from above (decoration; later stages may add theirs): (kind, x, y, w, h, rot)
BUILDINGS = [("mill", 14700, -2380, 1500, 760, -3), ("mill", 17400, -2480, 900, 520, 4),        # the pulp mills (1D)
             ("works", 21600, -2420, 1300, 700, 0), ("works", 24700, -2380, 1600, 780, 2)]      # rubber, cable works (1E)


''' + body[i_q:]
for bad in ("CounterBoard", "PROPS", "SW_FY26", "swatch"):
    assert bad not in body, bad
open("/home/user/money-channel/films/L033_nokia/scene.py", "w").write(doc + body)
print("scene.py written")
