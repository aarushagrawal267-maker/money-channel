"""111_car_depreciation: every figure the film may say or show.

REMAKE of 068_car_depreciation (owner order, 15 Dec 2026: no new research). The sourced facts (Kelley Blue Book / Cox
Automotive average transaction price, October 2026; Kelley Blue Book's average depreciation table), the worked example
and the asserts are copied from pipeline/specs/068_car_depreciation.py; nothing is added. Importing this module (or
running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of
them to the computed values, so a typo cannot reach the picture.

The cars on the lot are drawn to scale from these numbers: in the bay of year y the car is solid for RESIDUAL[y] of
its length (from the nose) and only a painted outline behind that; the slice lost in that year is hatched brightly."""

# ---------------------------------------------------------------- sourced facts (old spec, verbatim; checked 2026-12-02)
# Kelley Blue Book / Cox Automotive, October 2026 Average Transaction Price report (released Nov 10, 2026):
# "The average price paid for a new vehicle in the U.S. reached a record $51,109 in October".
ATP = 51_109
ATP_MONTH = "Oct 2026"
# Kelley Blue Book, "Car depreciation" page (kbb.com/car-depreciation, read 2026-12-02), average depreciation table:
# value left after year 1: 84%, year 2: 72%, year 3: 61%, year 4: 52%, year 5: 45%. Same page: "On average, new cars
# depreciate about 30% over the first 2 years". (The page's FAQ also says "about 20% or more" in year one and
# "about 60%" in five years; we use the table, the more conservative figures, and say real cars vary.)
RESIDUAL = {0: 1.00, 1: 0.84, 2: 0.72, 3: 0.61, 4: 0.52, 5: 0.45}
KBB_2YR_QUOTE = "about 30% over the first 2 years"

# ---------------------------------------------------------------- worked example (old spec): the average new car
value = {y: ATP * r for y, r in RESIDUAL.items()}
loss = {y: ATP - v for y, v in value.items()}
lost_in_year = {y: value[y - 1] - value[y] for y in range(1, 6)}

assert round(value[1]) == 42_932                       # worth about $42,932 after one year
assert 8_100 < lost_in_year[1] < 8_200                 # "about eight thousand dollars gone" in year one
assert round(value[2]) == 36_798                       # worth $36,798 after two years
assert 14_250 < loss[2] < 14_350                       # "fourteen thousand dollars in two years" (14,310)
assert abs(loss[2] / ATP - 0.28) < 1e-9                # 28% in two years ("about 30%" per KBB)
assert 3_550 < lost_in_year[5] < 3_600                 # "year five, about thirty-six hundred" (3,578)
assert 5_600 < lost_in_year[3] < 5_650                 # year three bar (5,622)
assert lost_in_year[1] > 2 * lost_in_year[5]           # the drop slows: year 1 more than double year 5
assert all(lost_in_year[y] > lost_in_year[y + 1] for y in range(1, 5))   # every year loses less than the one before
assert 51_000 < ATP < 51_200                           # "about fifty-one thousand"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(loss[2], -3) == 14_000                    # line 1  "about fourteen thousand dollars in two years"
assert ATP == 51_109                                   # line 2  "fifty-one thousand, one hundred nine dollars"
assert round(RESIDUAL[1] * 100) == 84                  # line 3  "eighty-four percent"
assert round(lost_in_year[1], -2) == 8_200             # lines 4, 7 "about eight thousand two hundred"
assert round(RESIDUAL[2] * 100) == 72                  # line 5  "seventy-two percent"
assert round(loss[2]) == 14_311                        # line 5  "fourteen thousand, three hundred eleven dollars"
assert round(loss[2]) == ATP - round(value[2])         # = $51,109 - $36,798 as shown (the old spec's comment "14,310"
                                                       # truncated 14,310.52; rounded it is 14,311)
assert round(lost_in_year[3], -2) == 5_600             # line 7  "about fifty-six hundred"
assert round(lost_in_year[5], -2) == 3_600             # line 7  "about thirty-six hundred"
assert lost_in_year[1] == max(lost_in_year.values())   # line 8  "the first owner pays the steepest part"
assert loss[2] / ATP > 0.25 and loss[3] / ATP > 0.35   # line 9  a car 2-3 years old has skipped 28-39% of the price
assert all(lost_in_year[y] > lost_in_year[y + 1] for y in range(2, 5))   # line 10 "each extra year ... loses less"


def usd(v):
    return f"${round(v):,}"


def minus(v):
    return f"−${round(v):,}"                            # a real minus sign (U+2212)


# ---------------------------------------------------------------- what the film puts on screen
ATP_TXT = usd(ATP)                                     # "$51,109"
DATE_TXT = "OCT 2026"
PCT_TXT = {y: f"{round(r * 100)}%" for y, r in RESIDUAL.items()}        # "100%", "84%", "72%", "61%", "52%", "45%"
WORTH_TXT = {y: usd(value[y]) for y in RESIDUAL}                         # "$42,932", "$36,798", ...
YEAR_LOSS_TXT = {y: minus(lost_in_year[y]) for y in lost_in_year}         # "−$8,177", "−$6,133", "−$5,622", ...
LOSS2_TXT = minus(loss[2])                                                # "−$14,311"
LOSS2_PCT_TXT = f"−{round(loss[2] / ATP * 100)}%"                         # "−28%"
KBB_TXT = "KELLEY BLUE BOOK AVERAGE"
KBB_30_TXT = "KBB: “ABOUT 30% OVER THE FIRST 2 YEARS”"
ATP_SRC_TXT = "AVERAGE PRICE PAID, NEW VEHICLE, US · KBB / COX AUTOMOTIVE, OCT 2026"
DISCLAIMER_TXT = "KBB AVERAGE · REAL CARS VARY · NOT FINANCIAL ADVICE"
YEAR_TXT = {0: "NEW", 1: "1 YR", 2: "2 YRS", 3: "3 YRS", 4: "4 YRS", 5: "5 YRS"}

assert ATP_TXT == "$51,109" and LOSS2_TXT == "−$14,311" and LOSS2_PCT_TXT == "−28%"
assert [PCT_TXT[y] for y in range(6)] == ["100%", "84%", "72%", "61%", "52%", "45%"]
assert (WORTH_TXT[1], WORTH_TXT[2]) == ("$42,932", "$36,798")
assert (YEAR_LOSS_TXT[1], YEAR_LOSS_TXT[3], YEAR_LOSS_TXT[5]) == ("−$8,177", "−$5,622", "−$3,578")
assert KBB_2YR_QUOTE in KBB_30_TXT.lower().replace("“", "").replace("”", "")
assert ATP_MONTH.upper() == DATE_TXT
# the spoken roundings fit the exact figures on screen
assert abs(int(YEAR_LOSS_TXT[1][2:].replace(",", "")) - 8_200) < 50
assert abs(int(YEAR_LOSS_TXT[3][2:].replace(",", "")) - 5_600) < 50
assert abs(int(YEAR_LOSS_TXT[5][2:].replace(",", "")) - 3_600) < 50
assert abs(int(LOSS2_TXT[2:].replace(",", "")) - 14_000) < 500

if __name__ == "__main__":
    print({y: round(v) for y, v in value.items()})
    print({y: round(v) for y, v in lost_in_year.items()}, round(loss[2]), f"{loss[2] / ATP:.4f}")
    print(ATP_TXT, PCT_TXT, WORTH_TXT, YEAR_LOSS_TXT, LOSS2_TXT, LOSS2_PCT_TXT, sep="\n")
