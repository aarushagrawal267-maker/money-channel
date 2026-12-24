"""123_start_early: every figure the film may say or show.

REMAKE of 018_start_early_us ("Start Investing at 25 vs 35: $792K vs $368K"; owner order, 15 Dec 2026: no new
research). MONTHLY / ANNUAL / END, fv(), the age arrays and every assert are copied from
pipeline/specs/018_start_early_us.py unchanged; nothing is added but checks. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
computed values, so a typo cannot reach the picture.

The film's world is THE ORGAN LOFT: one pipe-organ facade, a pipe per friend for every fifth birthday (30, 35 ... 65),
Maya's gilded, Jake's tin, side by side. A pipe's height is that friend's balance at that age, to one scale for every
pipe (fv() below); its dull lower part (the pipe's foot, up to the mouth) is the money put in by then."""

# ---------------------------------------------------------------- the example (old spec 018, verbatim)
MONTHLY, ANNUAL, END = 300, 0.07, 65
r = ANNUAL / 12


def fv(months):
    """Future value of a monthly investment made at the start of each month, compounded monthly."""
    return MONTHLY * (((1 + r) ** months - 1) / r) * (1 + r) if months > 0 else 0


ages = list(range(25, END + 1))
maya = [fv((a - 25) * 12) for a in ages]
jake = [fv(max(0, (a - 35) * 12)) for a in ages]
M65, J65 = maya[-1], jake[-1]
M_inv, J_inv = MONTHLY * 12 * (END - 25), MONTHLY * 12 * (END - 35)

# sanity checks behind every spoken / shown claim (old spec 018, verbatim)
assert 785_000 < M65 < 800_000, M65          # "about seven hundred and ninety thousand"
assert 360_000 < J65 < 370_000, J65          # "under three hundred and seventy thousand"
assert M_inv == 144_000 and J_inv == 108_000 # "one hundred forty-four thousand" / "one hundred eight"
assert M_inv - J_inv == 36_000               # "just thirty-six thousand more"
assert M65 - J65 > 400_000                   # "over four hundred thousand more"
assert abs(maya[ages.index(55)] - J65) < 1   # Maya at 55 == Jake at 65
assert M65 / J65 > 2                         # "more than double"; also "less than half" (scene 8)

# ---------------------------------------------------------------- the old spec's own on-screen forms
# title "Start Investing at 25 vs 35: $792K vs $368K"; description "about ${M65/1e3:,.0f}K ... about ${J65/1e3:,.0f}K";
# equation visual f"+${(M65 - J65)/1e3:,.0f}K at 65"
assert f"{M65 / 1e3:,.0f}" == "792" and f"{J65 / 1e3:,.0f}" == "368" and f"{(M65 - J65) / 1e3:,.0f}" == "424"
assert round(M65) == 792_037 and round(J65) == 368_126 and round(M65 - J65) == 423_911

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert MONTHLY == 300                                     # line 1 "same three hundred dollars a month"
assert M65 / J65 > 2                                      # line 1 "one ends up with more than double"
assert END == 65 and round(M65, -3) == 792_000            # line 2 "at sixty-five, about seven hundred ninety-two thousand"
assert round(J65, -3) == 368_000                          # line 2 "versus three hundred sixty-eight thousand"
assert ANNUAL == 0.07                                     # line 3 "an assumed seven percent a year" (monthly: r = 7% / 12)
assert maya[ages.index(25)] == 0 and jake[ages.index(34)] == 0 and jake[ages.index(36)] > 0   # lines 5-6: 25 / 35
assert M_inv == 144_000 and J_inv == 108_000              # line 8 "one hundred forty-four thousand ... one hundred eight"
assert M_inv - J_inv == 36_000 and M65 - J65 > 400_000    # line 9 "only thirty-six thousand more ... over four hundred
                                                          #   thousand ahead"
assert abs(maya[ages.index(55)] - J65) < 1                # line 10 "by fifty-five, Maya already has what Jake ends with
                                                          #   at sixty-five"; line 11 "ten years early" (65 - 55)
assert 65 - 55 == 10 and 35 - 25 == 10
# lines 12-13 "compounding saves its biggest gains for the end ... waiting cuts them off": Jake's balance at every age
# is Maya's ten years earlier (same fv(), started ten years later), so what he lacks at 65 is exactly her last ten years
assert all(abs(jake[i] - maya[i - 10]) < 1e-6 for i in range(10, len(ages)))
LAST10 = M65 - maya[ages.index(55)]                       # her last ten years add the whole gap
assert abs(LAST10 - (M65 - J65)) < 1 and f"{LAST10 / 1e3:,.0f}" == "424"
gains = [maya[i + 5] - maya[i] for i in range(0, len(ages) - 5, 5)]   # gain in each five-year span, 25-30 ... 60-65
assert all(b > a for a, b in zip(gains, gains[1:])) and gains[-1] == max(gains)   # each span gains more: biggest last

# ---------------------------------------------------------------- the pipes (one per friend per fifth birthday)
PIPE_AGES = list(range(30, END + 1, 5))                   # 30, 35, ..., 65
MAYA_PIPE = {a: maya[ages.index(a)] for a in PIPE_AGES}   # balance at that age
JAKE_PIPE = {a: jake[ages.index(a)] for a in PIPE_AGES}   # 0 at 30 and 35: empty slots
MAYA_IN = {a: MONTHLY * 12 * (a - 25) for a in PIPE_AGES}  # money put in by then (the pipe's foot)
JAKE_IN = {a: MONTHLY * 12 * max(0, a - 35) for a in PIPE_AGES}
assert JAKE_PIPE[30] == 0 and JAKE_PIPE[35] == 0 and JAKE_PIPE[40] > 0
assert MAYA_PIPE[65] == M65 and JAKE_PIPE[65] == J65 and MAYA_IN[65] == M_inv and JAKE_IN[65] == J_inv
assert all(MAYA_IN[a] < MAYA_PIPE[a] for a in PIPE_AGES) and all(JAKE_IN[a] <= JAKE_PIPE[a] for a in PIPE_AGES)


def balance(who, age):
    """Balance at a fractional age (the build-up animation): fv() of the whole months invested so far, plus the
    part-month in a straight line, so a pipe never shows a value the model does not reach."""
    start = 25 if who == "maya" else 35
    m = max(0.0, (age - start) * 12)
    i = int(m)
    f = m - i
    return fv(i) * (1 - f) + fv(i + 1) * f if m > 0 else 0.0


assert abs(balance("maya", 65) - M65) < 1e-6 and abs(balance("jake", 65) - J65) < 1e-6 and balance("jake", 35) == 0


def kusd(v):
    return f"${v / 1e3:,.0f}K"


def usd(v):
    return f"${v:,.0f}"


# ---------------------------------------------------------------- what the film puts on screen
MONTHLY_TXT = f"${MONTHLY}"                               # "$300"
RATE_TXT = f"{ANNUAL * 100:.0f}%"                         # "7%"
M65_TXT, J65_TXT = kusd(M65), kusd(J65)                   # "$792K", "$368K"  (the old title's forms)
M_INV_TXT, J_INV_TXT = usd(M_inv), usd(J_inv)             # "$144,000", "$108,000"
INV_GAP_TXT = "+" + usd(M_inv - J_inv)                    # "+$36,000"
GAP_TXT = "+" + kusd(M65 - J65)                           # "+$424K"  (the old spec's "+$424K at 65")
LAST10_TXT = "+" + kusd(LAST10)                           # "+$424K"  (her last ten years)
END_TXT = str(END)                                        # "65"
# ages on screen: Maya from 25, Jake from 35 (old spec), both to END; Maya at 55 = Jake at 65; ten years apart
AGE_MAYA, AGE_JAKE, AGE_LEVEL = 25, 35, 55
assert maya[ages.index(AGE_MAYA)] == 0 and maya[ages.index(AGE_MAYA) + 1] > 0
assert jake[ages.index(AGE_JAKE)] == 0 and jake[ages.index(AGE_JAKE) + 1] > 0
assert abs(maya[ages.index(AGE_LEVEL)] - J65) < 1
WAIT_YEARS = AGE_JAKE - AGE_MAYA
assert WAIT_YEARS == 10 == END - AGE_LEVEL
HB_MAYA_TXT, HB_JAKE_TXT = f"MAYA · FROM {AGE_MAYA}", f"JAKE · FROM {AGE_JAKE}"            # hymn boards
TAG_MAYA_TXT, TAG_JAKE_TXT = f"FROM AGE {AGE_MAYA}", f"FROM AGE {AGE_JAKE}"                # name tags
WAIT_TXT = f"WAITS {WAIT_YEARS} YEARS"                                                    # Jake's empty slots
LEVEL_M_TXT, LEVEL_J_TXT = f"MAYA AT {AGE_LEVEL}", f"JAKE AT {END}"                        # the gold thread
SOONER_TXT = f"{END - AGE_LEVEL} YEARS SOONER"                                            # the arrow 55 <- 65
LAST10_LABEL_TXT = f"HER LAST {END - AGE_LEVEL} YEARS"                                    # under +$424K
UNTIL_TXT = f"UNTIL AGE {END}"                                                            # knob plate
assert (HB_MAYA_TXT, HB_JAKE_TXT, TAG_MAYA_TXT, TAG_JAKE_TXT) == ("MAYA · FROM 25", "JAKE · FROM 35", "FROM AGE 25", "FROM AGE 35")
assert (WAIT_TXT, LEVEL_M_TXT, LEVEL_J_TXT, SOONER_TXT, LAST10_LABEL_TXT, UNTIL_TXT) == (
    "WAITS 10 YEARS", "MAYA AT 55", "JAKE AT 65", "10 YEARS SOONER", "HER LAST 10 YEARS", "UNTIL AGE 65")
DISCLAIMER_TXT = f"EXAMPLE · ASSUMES {RATE_TXT} A YEAR · RETURNS VARY · NOT FINANCIAL ADVICE"

assert (MONTHLY_TXT, RATE_TXT, M65_TXT, J65_TXT) == ("$300", "7%", "$792K", "$368K")
assert (M_INV_TXT, J_INV_TXT, INV_GAP_TXT, GAP_TXT, LAST10_TXT) == ("$144,000", "$108,000", "+$36,000", "+$424K", "+$424K")
assert DISCLAIMER_TXT == "EXAMPLE · ASSUMES 7% A YEAR · RETURNS VARY · NOT FINANCIAL ADVICE"
assert PIPE_AGES == [30, 35, 40, 45, 50, 55, 60, 65]


if __name__ == "__main__":
    print(f"M65={M65:,.0f} J65={J65:,.0f} diff={M65 - J65:,.0f}")          # the old spec's own print
    for a in PIPE_AGES:
        print(a, f"maya {MAYA_PIPE[a]:>10,.0f} (in {MAYA_IN[a]:>7,})", f"jake {JAKE_PIPE[a]:>10,.0f} (in {JAKE_IN[a]:>7,})")
    print("gains per 5 years", [round(g) for g in gains])
    print(M65_TXT, J65_TXT, M_INV_TXT, J_INV_TXT, INV_GAP_TXT, GAP_TXT, LAST10_TXT, DISCLAIMER_TXT)
