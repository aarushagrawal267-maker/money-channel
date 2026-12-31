src = open("L039_rupee_vs_dollar/scene.py").read()
i0 = src.index("import importlib.util")
body = src[i0:]
doc = open("/tmp/claude-0/s/304593061043/scratchpad/L040/tools/scene_doc.txt").read()
R = [
("""from items import (ACC, ACC_DK, ACC_LT, BG, BRASS, CARD, COIN, CX, EXTENT, FINK, FMUTE, GHOST, INK, MUTE, NCOL,  # noqa: E402
                   NROW, PLATE_H, PLATE_W, RY, SW_H, SW_W, X_LEFT, X_RIGHT, BoardBand, Disclaimer, Flash, GaddiBoard,
                   JaaliLight, NumeralLit, PayoffPlate, wood_y)""",
"""from items import (ACC, ACC_DK, ACC_LT, BG, BRASS, CARD, COIN, CX, EXTENT, FINK, FMUTE, GHOST, INK, MUTE, NCOL,  # noqa: E402
                   NROW, PLATE_H, PLATE_W, RY, SW_H, SW_W, X_LEFT, X_RIGHT, BoardBand, DawnLight, Disclaimer, Flash,
                   NumeralLit, OtlaBoard, PayoffSlate, wood_y)"""),
("""# the look: white cotton in late-afternoon light (a LIGHT look: dark ink, no glow, a warm grade)
LOOK = dict(LOOKS["studio"], bg=BG, grade=(1.04, 1.0, 0.95), grain=0.020, glow=0.0, vignette=0.32, curve=0.05,
            dim=(150, 140, 126))""",
"""# the look: lipan clay at first light (a DARK-ish look: lime-white type on warm brown clay, a little glow for the milk)
LOOK = dict(LOOKS["wall"], bg=BG, grade=(1.03, 1.0, 0.96), grain=0.024, glow=0.06, vignette=0.40, curve=0.06,
            dim=(34, 25, 18))"""),
("""LINES = {1: (1, 24), 2: (25, 37), 3: (38, 51), 4: (52, 67), 5: (68, 80), 6: (81, 95)}      # first, last line id
FINALE = (96, 97)""", """LINES = {1: (1, 23), 2: (24, 38), 3: (39, 51), 4: (52, 68), 5: (69, 77), 6: (78, 93)}      # first, last line id
FINALE = (94, 95)"""),
("""    film.items.remove(film.board)                          # the engine's tiled board: items.GaddiBoard draws everything""",
 """    film.items.remove(film.board)                          # the engine's tiled board: items.OtlaBoard draws everything"""),
("""    S = kit.use_look("studio")                             # dark ink on the cotton""", """    S = kit.use_look("wall")                               # light (lime-white) type on the clay"""),
("""                    on_accent=(250, 246, 236), dim=LOOK["dim"], glow=0.0, shadow=False)""",
 """                    on_accent=(20, 30, 70), dim=LOOK["dim"], glow=0.0, shadow=False)"""),
('''        """A station's heading, printed on the cotton (dark ink, tracked)."""
        from items import Ink
        return film.add(Ink(text, x, y, size, t, rgb=k.pop("rgb", FINK), track=k.pop("track", 0.04), **k))''',
'''        """A station's heading, lime-painted on the clay (tracked)."""
        from items import Paint
        return film.add(Paint(text, x, y, size, t, rgb=k.pop("rgb", FINK), track=k.pop("track", 0.04), **k))'''),
('''        """A source / assumption line, small, on the cotton (Martel Sans; 74 world px is the floor at the hold zoom)."""''',
 '''        """A source / assumption line, small, on the clay (Hind Vadodara; 66 world px is the floor at the hold zoom)."""'''),
("""    board = film.add(GaddiBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film
    film.add(JaaliLight(BOARD))""", """    board = film.add(OtlaBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film
    film.add(DawnLight(BOARD))"""),
("""    # ---------------------------------------------------------------- the honesty line (fixed in the frame): hidden; the
    # chapters print F.NOT_ADVICE in the world where needed. Stage 4 decides for VI / the finale.
    ctx.disclaimer = film.add(Disclaimer(F.NOT_ADVICE, 1e9))""", """    # ---------------------------------------------------------------- the honesty line (fixed in the frame): hidden; the
    # chapters print F.EDUCATION in the world where needed (V, VI, the finale). Stage 4 decides.
    ctx.disclaimer = film.add(Disclaimer(F.EDUCATION, 1e9))"""),
("""    # ---------------------------------------------------------------- the payoffs (U plaques) and the J numerals""",
 """    # ---------------------------------------------------------------- the payoffs (U slates) and the J numerals"""),
("""        ctx.marks[ch] = film.add(PayoffPlate(ux, uy, t_h, kicker=kick, line=line, accent=acc))""",
 """        ctx.marks[ch] = film.add(PayoffSlate(ux, uy, t_h, kicker=kick, line=line, accent=acc))"""),
("""    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is enamelled from the start""",
 """    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is repainted from the start"""),
('spec = importlib.util.spec_from_file_location(f"l039_ch{ch:02d}", path)', 'spec = importlib.util.spec_from_file_location(f"l040_ch{ch:02d}", path)'),
('spec = importlib.util.spec_from_file_location("l039_finale", path)', 'spec = importlib.util.spec_from_file_location("l040_finale", path)'),
("""    # In the 2.8 s pause after chapter ch: the camera glides to the U plaque (the payoff is engraved at E + 0.30), holds it
    # (E + 0.55 .. E + 1.10), glides DOWN across the sheesham strip to the next J plaque (one row lower) and holds it
    # while its numeral is enamelled peacock (L(next) - 0.30), then the chapter takes over.""",
"""    # In the 2.8 s pause after chapter ch: the camera glides to the U slate (the payoff is chalked at E + 0.30), holds it
    # (E + 0.55 .. E + 1.10), glides DOWN across the cart track to the next J board (one row lower) and holds it while its
    # numeral is repainted neel (L(next) - 0.30), then the chapter takes over."""),
("""        lift = 0.10 * 2160 / 0.62                               # the plaque sits at about 40 % down (above the captions)""",
 """        lift = 0.10 * 2160 / 0.62                               # the board sits at about 40 % down (above the captions)"""),
('''    """No finale yet: from chapter 6's last key (line 95 ends; its 3.0 s gap_after is the lift-off), the camera lifts off
    the U6 plaque and pulls back until the whole room sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (L(96) - 0.4) nothing enters the right 40 %. Lines 96-97 are spoken
    over the whole room. Replace with chapters/finale.py."""''', '''    """No finale yet: from chapter 6's last key (line 93 ends; its 3.0 s gap_after is the lift-off), the camera lifts off
    the U6 slate and pulls back until the whole yard sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (L(94) - 0.4) nothing enters the right 40 %. Lines 94-95 are spoken
    over the whole yard. Replace with chapters/finale.py."""'''),
]
for a, b in R:
    assert a in body, a[:80]
    body = body.replace(a, b)
bad = [l for l in body.split("\n") if any(w in l for w in ("Gaddi", "Jaali", "PayoffPlate", "cotton", "sheesham", "peacock"))]
print("\n".join(bad))
open("L040_amul/scene.py", "w").write(doc + body)
print("written")
