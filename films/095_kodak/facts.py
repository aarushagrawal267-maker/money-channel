"""095_kodak: every figure the film may say or show.

REMAKE of 042_kodak (owner order, 15 Dec 2026: no new research). Constants, source comments and asserts are copied
from pipeline/specs/042_kodak.py; nothing is added. Importing this module (or running it) re-runs the asserts. The
*_LABEL / *_SRC strings are the date labels that go on screen next to their figure; the checks at the bottom pin
every string the film puts on screen to the constants, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# IEEE Spectrum, "The First Digital Camera" history piece (Joanna Goodrich, The Institute, Apr 6, 2022): Kodak
# engineer Steven Sasson built the prototype in Rochester in 1975, first photo December 1975; 100 x 100 pixels,
# black and white; 3.6 kg, about the size of a toaster; "It only took 50 milliseconds to capture the image, but it
# took 23 seconds to record it to the tape"; executives saw no market, so it never went into production; US patent
# 1978.
PROTO_YEAR = 1975
PROTO_PIXELS = 100 * 100
PROTO_KG = 3.6
SAVE_SECONDS = 23
LB_PER_KG = 2.20462
# Eastman Kodak Form 10-K for 1996 (SEC EDGAR, filed Mar 14, 1997), consolidated statement of earnings
# ($ millions): Sales 15,968; Cost of goods sold 8,326; net earnings 1,288.
SALES_1996, COGS_1996 = 15_968e6, 8_326e6
NET_1996 = 1_288e6
# AP via NBC News (Feb 9, 2006), citing IDC: Kodak No. 1 in the US digital-camera market for the second straight
# year in 2005, with a 24.9% share (up from 21% in 2004); digital sales passed film-based sales for the first time
# in 2005. Kodak's own 10-K for 2005 confirms "digital revenues ... exceeded traditional revenues" in 2005.
US_SHARE_2005 = 24.9
TOP_SELLER_YEAR = 2005
# Eastman Kodak Form 10-K for 2011 (SEC EDGAR, filed Feb 29, 2012): total net sales 2011 $6,022 million;
# "Gross profit margin 15%"; Chapter 11 petitions filed "On January 19, 2012"; "As announced on February 9, 2012,
# the Company plans to phase out its dedicated capture devices business, including digital cameras, pocket video
# cameras, and digital picture frames in the first half of 2012."
SALES_2011 = 6_022e6
GROSS_MARGIN_2011 = 15
CH11_YEAR, CH11_MONTH, CH11_DAY = 2012, 1, 19
PHASE_OUT_MONTH, PHASE_OUT_DAY = 2, 9
# Kodak 8-K, Ex. 99.1 (Sept 3, 2013) / 10-Q: plan effective and Kodak emerged from chapter 11 on Sept 3, 2013
# (description only).
EMERGED_YEAR = 2013

# ---------------------------------------------------------------- the real words the film quotes on a recreated page
# 2011 Form 10-K (see above). The page drawn in the film (photos.json "recreations") carries this sentence and no
# other words of Kodak's; the highlighter runs over "including digital cameras".
PHASE_OUT_QUOTE = ("As announced on February 9, 2012, the Company plans to phase out its dedicated capture devices "
                   "business, including digital cameras, pocket video cameras, and digital picture frames in the first "
                   "half of 2012.")
PHASE_OUT_HILITE = "including digital cameras"
# 1996 Form 10-K, consolidated statement of earnings: the row names and figures ($ millions) the recreated statement
# shows. Only these three rows; every other row of the page is a grey bar.
STATEMENT_ROWS = (("Sales", 15_968), ("Cost of goods sold", 8_326), ("Net earnings", 1_288))

# ---------------------------------------------------------------- date labels (on screen and in the description)
PROTO_SRC = "IEEE SPECTRUM, APR 6, 2022"
SALES96_SRC = "KODAK FORM 10-K FOR 1996 · ALL OF KODAK"
SHARE_SRC = "IDC VIA AP, FEB 9, 2006"
MARGIN_SRC = "KODAK 10-Ks · 1996 (COMPUTED) AND 2011 · ALL OF KODAK"
CH11_LABEL = "JAN 19, 2012"
PHASE_OUT_LABEL = "FEB 9, 2012"
TENK11_SRC = "KODAK FORM 10-K FOR 2011"

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec)
assert PROTO_PIXELS == 10_000                                 # "100 × 100 pixels" (shown)
assert round(PROTO_KG * LB_PER_KG) == 8                       # "≈ 8 lb" (shown)
assert SAVE_SECONDS == 23                                     # "twenty-three seconds"
assert 15.9e9 < SALES_1996 < 16e9                             # "almost sixteen billion dollars"
gm_1996 = (SALES_1996 - COGS_1996) / SALES_1996 * 100
assert round(gm_1996) == 48, gm_1996                          # "forty-eight percent"
assert GROSS_MARGIN_2011 == 15                                # "fifteen" (10-K figure)
assert round(SALES_2011 / 1e9) == 6                           # "$6B" (shown)
assert TOP_SELLER_YEAR == 2005 and US_SHARE_2005 > 20         # "number one digital camera seller" (per IDC/AP)
assert (CH11_YEAR, CH11_MONTH) == (2012, 1)                   # "January twenty twelve"
days_to_phase_out = (31 - CH11_DAY) + PHASE_OUT_DAY
assert days_to_phase_out == 21                                # "three weeks later" (21 days)
assert CH11_YEAR - PROTO_YEAR == 37

# ---------------------------------------------------------------- checks behind the film's own screen text
PROTO_KG_TXT = f"{PROTO_KG} KG  ·  ≈ {round(PROTO_KG * LB_PER_KG)} LB"
assert PROTO_KG_TXT == "3.6 KG  ·  ≈ 8 LB"
PIXELS_TXT = f"{int(PROTO_PIXELS ** 0.5)} × {int(PROTO_PIXELS ** 0.5)} PIXELS"
assert PIXELS_TXT == "100 × 100 PIXELS"
SECONDS_TXT = f"{SAVE_SECONDS} SECONDS"
assert SECONDS_TXT == "23 SECONDS"
SALES96_TXT = f"${SALES_1996 / 1e9:.2f}B"
assert SALES96_TXT == "$15.97B"
assert [f"{v:,}" for _, v in STATEMENT_ROWS] == [f"{SALES_1996 / 1e6:,.0f}", f"{COGS_1996 / 1e6:,.0f}", f"{NET_1996 / 1e6:,.0f}"]
GM96 = round(gm_1996)
assert GM96 == 48 and f"{GM96}%" == "48%"
assert f"{GROSS_MARGIN_2011}%" == "15%"
SALES11_TXT = f"${SALES_2011 / 1e9:.2f}B"
assert SALES11_TXT == "$6.02B"
SHARE_TXT = f"{US_SHARE_2005}%"
assert SHARE_TXT == "24.9%"
assert CH11_LABEL == f"JAN {CH11_DAY}, {CH11_YEAR}" and PHASE_OUT_LABEL == f"FEB {PHASE_OUT_DAY}, {CH11_YEAR}"
assert PHASE_OUT_HILITE in PHASE_OUT_QUOTE and "February 9, 2012" in PHASE_OUT_QUOTE
assert SALES_2011 / SALES_1996 < 0.4                           # the sales bars are drawn to scale (2011 well under half)
SPAN_YEARS = CH11_YEAR - PROTO_YEAR                            # 37 (shown on the spine: 1975 -> 2012)

if __name__ == "__main__":
    print(f"1996 gross margin {gm_1996:.2f}% -> 2011 {GROSS_MARGIN_2011}%; sales {SALES96_TXT} -> {SALES11_TXT} "
          f"({SALES_2011 / SALES_1996:.1%} of 1996); {PROTO_KG} kg = {PROTO_KG * LB_PER_KG:.2f} lb; "
          f"phase-out {days_to_phase_out} days after Chapter 11; {SPAN_YEARS} years from prototype to Chapter 11")
