"""Writes films/L029_debt_payoff/meta.json (stage 1) and measures the description as pipeline/upload.py builds it."""
import contextlib
import io
import json
import pathlib
import sys

ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L029_debt_payoff"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
old = json.load(open(ROOT / "pipeline" / "specs" / "L017_debt_payoff.json"))
meta_old = json.load(open(P / "meta.json"))
SRC = [
    "New York Fed, Household Debt and Credit Report, Q3 2026 (Nov 10, 2026): https://www.newyorkfed.org/newsevents/news/research/2026/20261110",
    "Federal Reserve, G.19 Consumer Credit (Nov 6, 2026; Q3 2026 rates preliminary): https://www.federalreserve.gov/releases/g19/current/default.htm",
    "Gal & McShane, Journal of Marketing Research (2012); Kellogg summary (Aug 7, 2012)",
    "Kettle, Trudel, Blanchard & Häubl, Journal of Consumer Research (2016); HBR summary (Dec 27, 2016)",
    "Experian, What Is a Balance Transfer Fee? (Sep 28, 2026)",
    "CFPB, zero percent offers (updated Jun 25, 2026); Ask CFPB #733, interest rate vs APR",
    "Regulation Z, 12 CFR 1026.7(b)(12), minimum payment warning",
    "FTC, How To Get Out of Debt (Dec 2025): https://consumer.ftc.gov/articles/how-get-out-debt",
    "National Foundation for Credit Counseling: https://www.nfcc.org",
]
DESC = (
    "How to pay off debt fast: the debt avalanche vs the debt snowball, raced month by month for one example household "
    "with $25,000 of debt and a fixed $1,000 a month. The avalanche saves about $587 in interest and a month; the "
    "snowball crosses off its first debt 16 months sooner. Paying only the minimums would take more than 21 years. "
    "Plus why card debt costs so much, what research says about small wins, balance transfers, consolidation loans, "
    "the minimum payment trap, credit counseling and a simple 4-step plan.\n\n"
    "Example (ours, an illustration): Card A $9,000 at 24%, Card B $1,500 at 18%, personal loan $4,500 at 12% "
    "($160/month), car loan $10,000 at 7.5% ($260/month). Card minimum = interest + 1% of the balance, at least $35 "
    "(a common formula; our assumption). Rates fixed, no new spending. Balance transfer example: 0% for 15 months, 3% "
    "fee, 24% after. Consolidation example: $10,500 over 24 months at 11.9%. Your terms and results will differ. The "
    "research links small wins to finishing; it does not prove the snowball works better for everyone. The debt list, "
    "offer and statement shown are recreations; the pump room is drawn for this video.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SRC) + "\n\n"
    "For education only. Not financial advice. We don't recommend any lender, card or company.\n\n"
    "#debtfree #personalfinance #creditcarddebt #debtsnowball #moneytips"
)
CHAPTERS = [("$25,000: 30 months or 21 years?", 1), ("Why debt costs so much", 7), ("The card rate: 22.36%", 10),
            ("Step one: list your debts", 17), ("The example household: four debts", 20), ("A fixed $1,000 a month", 25),
            ("Avalanche vs snowball: the rules", 29), ("The avalanche, month by month", 33),
            ("The snowball, month by month", 38), ("Final score: $587 and a month", 41), ("What research says", 47),
            ("Pick the one you'll finish", 54), ("Balance transfers and the 0% trap", 59), ("Consolidation loans", 68),
            ("The minimum payment trap", 77), ("Credit counseling and red flags", 86), ("Your 4-step plan", 93)]
seg_path = P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L029/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[97]["start"] - 0.4, 3)
meta = {
    "id": "L029_debt_payoff", "format": "long", "pillar": "financing_traps", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 7.0), "remake_of": "L017_debt_payoff",
    "airs": "Mon 11 Jan 2027, 23:30 IST",
    "title": old["title"], "description": DESC, "tags": old["tags"], "localizations": old["localizations"],
    "sources": F.SOURCES, "disclaimer": F.DISCLAIMER,
    "thumbnail": dict(old["thumbnail"], note="the real thumbnail is the film's own hook frame (tools/film_thumb.py at "
                      "thumb_t: $25,000 over the four tanks, 30 MONTHS with its short vermilion pipe filled and 21+ YEARS "
                      "with its long pipe filling; stage 4 decides the moment); this block is the old spec's text and "
                      "photo (P02, the fan of cards, which the film shows in 1D)"),
    "chapters": [{"title": t, "line": l} for t, l in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 96,
                   "note": "the last 16.0 s, from L(97) - 0.4: line 96's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole control wall; from the end screen's start the wall sits about "
                           "6.5-54.5 % across and nothing enters the right 40 % (the plain dark plaster); lines 97-98 "
                           "are spoken over it (stage 4: chapters/finale.py)"},
    "thumb_t": meta_old.get("thumb_t", 10.8),
}
assert len(meta["title"]) < 70 and all(len(v["title"]) <= 60 for v in meta["localizations"].values())
json.dump(meta, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
sys.path.insert(0, str(ROOT / "pipeline"))
import upload  # noqa: E402
photos = json.load(open(P / "photos.json"))["photos"]
spec = {"id": meta["id"], "title": meta["title"], "description": DESC, "tags": meta["tags"],
        "localizations": meta["localizations"], "thumbnail": meta["thumbnail"],
        "scenes": [{"say": "", "visual": {"type": "photo", "file": f"assets/photos/{p['asset']}.jpg"}} for p in photos]}
rows, starts = [], []
for i, (t, l) in enumerate(CHAPTERS):
    tt = 0 if i == 0 else int(seg[l]["start"])
    starts.append(tt)
    rows.append(f"{tt // 60}:{tt % 60:02d} {t}")
body = upload.build_body(spec, "\n".join(rows))
d = body["snippet"]["description"]
print("description bytes (before credits/chapters):", len(DESC.encode()), "| as uploaded (all", len(photos), "photos):",
      len(d.encode()), "| title", len(meta["title"]), "| end screen", es0, "-", es0 + 16, "of", tim["total_duration"])
lens = [b - a for a, b in zip(starts, starts[1:] + [int(tim["total_duration"])])]
print("\n".join(f"{r}   ({n} s)" for r, n in zip(rows, lens)))
assert min(lens) >= 10, lens
