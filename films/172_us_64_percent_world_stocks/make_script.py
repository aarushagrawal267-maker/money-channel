"""Writes script.json for 172 from facts.py (every on-screen string comes from there).

    python3 films/172_us_64_percent_world_stocks/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Much of the World Stock Market Is American? 64.66%"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="64.66%.",
             spoken="Sixty-four point six six percent.",
             hero="frame 0, THE DEPARTURES HALL AT 3 A.M.: smoked-oak acoustic slat wall under cool wall-wash scallops; "
                  "HOW MUCH OF THE / WORLD STOCK MARKET / IS AMERICAN? in white and signal yellow; 64.66% on six black "
                  "split-flap modules in yellow (flare on 'Sixty'); the top of the 10,000-flap wall below, yellow",
             typed=J(F.Q_TXT + [F.HOOK_NUM, F.HOOK_KICK, F.HOOK_SUB]), gap_after=0.12),
        dict(id=2, text="That's how much of MSCI's All Country World Index is American.",
             spoken="That's how much of MSCI's All Country World Index is American.",
             hero="TRUE SCALE: down to the flap wall, 100 x 100 flaps, 1 flap = 0.01%; a refresh ripple clatters across it "
                  "and lands: 6,466 yellow flaps = UNITED STATES 64.66% (black type on the yellow block)",
             typed=J([F.B_HEAD, F.B_SUB, F.B_KEY, F.B_KEY2, F.B_US, F.B_US_PCT, F.B_SRC]), gap_after=0.12),
        dict(id=3, text="Yet America has about 4% of the world's people.",
             spoken="Yet America has about four percent of the world's people.",
             hero="the same wall flips to the world's people: 420 yellow flaps (4.2%) and 9,580 grey; a dashed ghost "
                  "outline keeps the 64.66% block for comparison; 4.2% lands on 'four'",
             typed=J([F.B_PPL_HEAD, F.B_PPL_SUB, F.B_PPL_PCT, F.B_PPL_TXT, F.B_PPL_GHOST, F.B_PPL_SRC]),
             gap_after=0.4)]),
    ("T02_board", [
        dict(id=4, text="Next comes Japan, at about 5%.",
             spoken="Next comes Japan, at about five percent.",
             hero="the wall flips back to the stock market; down to the departures list under it: 02 JAPAN 5.03% flips "
                  "in on 'Japan' and its band on the wall lights",
             typed=J(F.LIST_HEAD + [" ".join(F.LIST_ROWS[0]), " ".join(F.LIST_ROWS[1])]), gap_after=0.12),
        dict(id=5, text="Then Britain, Taiwan and Canada, about 3% each.",
             spoken="Then Britain, Taiwan and Canada, about three percent each.",
             hero="03 UNITED KINGDOM 3.12%, 04 TAIWAN 3.06%, 05 CANADA 3.04% flip in on their names, their bands light",
             typed=J([" ".join(r) for r in F.LIST_ROWS[2:5]]), gap_after=0.12),
        dict(id=6, text="And India, about 1.6%.",
             spoken="And India, about one point six percent.",
             hero="INDIA 1.56%* flips in; its 156 flaps light up at the end of the wall; the footnote gives the "
                  "calculation",
             typed=J([" ".join(F.LIST_ROWS[5]), F.LIST_NOTE, F.B_SRC]), gap_after=0.4)]),
    ("T03_giants", [
        dict(id=7, text="Why? The index weights companies by their market value.",
             spoken="Why? The index weights companies by their market value.",
             hero="whip right to a hanging wayfinding sign: WHY? / WEIGHTED BY MARKET VALUE; under it $97.7T on "
                  "split flaps (all 2,414 stocks, free-float value)",
             typed=J([F.C1_Q] + F.C1_SIGN + [F.C1_NUM, F.C1_NUM_TXT, F.C1_SRC]), gap_after=0.12),
        dict(id=8, text="And America has the giants.",
             spoken="And America has the giants.",
             hero="up to a departures board: TOP 10 HOLDINGS; the ten names and weights cascade in",
             typed=J([F.C2_HEAD, F.C2_SUB] + F.C2_COLS + [f"{n} {w}" for n, _, w in F.C2_ROWS]), gap_after=0.12),
        dict(id=9, text="Nine of the ten biggest holdings are American.",
             spoken="Nine of the ten biggest holdings are American.",
             hero="the CTRY column flips: US in yellow nine times, TW once; 9 OF 10 ARE AMERICAN lands on 'ten'",
             typed=J([c for _, c, _ in F.C2_ROWS] + [F.C2_NINE, F.C2_NINE_TXT]), gap_after=0.12),
        dict(id=10, text="Apple alone is 5.32%. More than all of Japan.",
             spoken="Apple alone is five point three two percent. More than all of Japan.",
             hero="up to two blocks of flaps at one scale: APPLE 532 flaps (5.32%) vs ALL OF JAPAN 503 flaps (5.03%); "
                  "Apple's block stands taller",
             typed=J([F.C3_HEAD, F.C3_A, F.C3_A_PCT] + F.C3_J + [F.C3_J_PCT, F.C3_KEY, F.C3_SRC]), gap_after=0.4)]),
    ("T04_shift", [
        dict(id=11, text="But the mix changes. In early 1989, Japan was about 40% of the world market.",
             spoken="But the mix changes. In early nineteen eighty-nine, Japan was about forty percent of the world "
                    "market.",
             hero="whip back to the flap wall: it clatters to START OF 1989: 4,000 white flaps JAPAN 40% (lands on "
                  "'forty')",
             typed=J([F.B89_HEAD, F.B89_SUB, F.B89_JP, F.B89_JP_PCT, F.B89_SRC]), gap_after=0.12),
        dict(id=12, text="America, just 29%.",
             spoken="America, just twenty-nine.",
             hero="2,900 yellow flaps: UNITED STATES 29% lands on 'twenty-nine'",
             typed=J([F.B89_US, F.B89_US_PCT]), gap_after=0.15),
        dict(id=13, text="So when headlines say \u201cthe market\u201d, they mostly mean American companies.",
             spoken="So when headlines say the market, they mostly mean American companies.",
             hero="down to a signal-yellow wayfinding sign in black type: IN THE HEADLINES / \u201cTHE MARKET\u201d / "
                  "= MOSTLY US COMPANIES; small: AND THE MIX SHIFTS OVER THE DECADES",
             typed=J(F.D_SIGN + [F.D_SUB]), gap_after=0.15),
        dict(id=14, text="Today, America's share is...",
             spoken="Today, America's share is",
             hero="the wall flips back to Nov 2026; pull back over the whole hall and glide into the frame-0 hook (the "
                  "loop into line 1: '64.66%')",
             typed="", gap_after=0.0)]),
]

N1 = f"{F.MSCI_NAME}, data as of {F.MSCI_ASOF} (PDF {F.MSCI_PUB})"
U1 = F.MSCI_URL
notes = [
    f"64.66%: {N1}, p.2 country weights: United States 64.66%. {U1}",
    f"That's how much of MSCI's All Country World Index is American: {N1}: 'MSCI ACWI' = All Country World Index, "
    f"{F.N_STOCKS:,} constituents across {F.N_DM} developed and {F.N_EM} emerging markets ({F.N_COUNTRIES} countries); "
    f"United States 64.66% (6,466 of 10,000 flaps, 1 flap = 0.01%). Same weights in the lead's CAD factsheet "
    f"(https://www.msci.com/documents/10199/255599/msci-acwi-cad-gross.pdf). {U1}",
    f"Yet America has about 4% of the world's people: {F.CENSUS_NAME}, {F.CENSUS_PUB}: US {F.US_POP:,} people on 1 Jul "
    f"2026; world population projected to reach 8.2 billion in July 2026; {F.US_POP:,} / 8.2 billion = 4.18% -> 4.2% "
    f"(420 flaps; asserted). Corroborated by {F.USAF_NAME} ({F.USAF_PUB}): '4.2%' share of world population (2025). "
    f"{F.CENSUS_URL} {F.USAF_URL}",
    f"Next comes Japan, at about 5%: {N1}, p.2: Japan 5.03%. {U1}",
    f"Then Britain, Taiwan and Canada, about 3% each: {N1}, p.2: United Kingdom 3.12%, Taiwan 3.06%, Canada 3.04%. {U1}",
    f"And India, about 1.6%: computed from same-date MSCI factsheets: India 13.87% of the MSCI Emerging Markets Index "
    f"({F.EM_NAME}, {F.MSCI_ASOF}, {F.EM_URL}); EM index market cap USD 10,980,767.02 million / ACWI USD 97,720,828.59 "
    f"million = 11.24%; 13.87% x 11.24% = 1.56% (asserted; the same method gives Taiwan 3.06%, matching the ACWI sheet; "
    f"World 86,740,061.57 + EM = ACWI, {F.WORLD_URL}). {U1}",
    f"Why? The index weights companies by their market value: {N1}: weights by float-adjusted market capitalisation "
    f"('Float Adj Mkt Cap'); index market cap USD 97,720,828.59 million = $97.7 trillion across {F.N_STOCKS:,} stocks. "
    f"{U1}",
    f"And America has the giants: {N1}, p.2 top 10 constituents: Apple 5.32%, NVIDIA 3.59%, Microsoft 3.52%, "
    f"Amazon.com 2.56%, Alphabet A 1.77%, Taiwan Semiconductor 1.74%, Broadcom 1.50%, Meta Platforms A 1.42%, "
    f"Alphabet C 1.40%, Tesla 1.21%. {U1}",
    f"Nine of the ten biggest holdings are American: {N1}, p.2: 9 of the 10 largest constituents are US (Taiwan "
    f"Semiconductor is TW; Alphabet's A and C shares are listed separately, so the screen says 'holdings'). {U1}",
    f"Apple alone is 5.32%. More than all of Japan.: {N1}, p.2: Apple 5.32% (largest constituent) vs Japan 5.03% (country "
    f"weight); 532 vs 503 flaps (asserted). {U1}",
    f"But the mix changes. In early 1989, Japan was about 40% of the world market.: {F.DMS_NAME} ({F.DMS_PUB}), ch.1: "
    f"'At its peak, at start-1989, Japan accounted for 40% of the world index, versus 29% for the US.' (DMS all-country "
    f"world index, by market value; not MSCI ACWI, labelled on screen. The same PDF's Japan page says 45% 'by the start "
    f"of the 1990s'; the film uses the start-1989 figure and says 'about'.) {F.DMS_URL}",
    f"America, just 29%.: {F.DMS_NAME} ({F.DMS_PUB}): '... versus 29% for the US' (start-1989). {F.DMS_URL}",
    "So when headlines say 'the market', they mostly mean American companies.: lesson drawn from the weights above "
    "(US 64.66% of MSCI ACWI, 30 Nov 2026); no figure; no stock or country tip.",
    "Today, America's share is...: loops into line 1 (64.66%, MSCI ACWI, 30 Nov 2026).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
