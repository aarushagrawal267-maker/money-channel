"""Video 066 (global/US): how a 2005 leveraged buyout loaded Toys "R" Us with debt before its 2017 bankruptcy.
Pillar: Case Studies (lesson about debt)."""
import json, os

# ---------------------------------------------------------------- sourced facts (all SEC EDGAR, CIK 1005414)
# Form 10-K for fiscal 2016 (filed Apr 12, 2017): "On July 21, 2005, we were acquired through a $6.6 billion merger
# (the "Merger") by an investment group led by ... Bain Capital ..., Kohlberg Kravis Roberts & Co. ... and Vornado
# Realty Trust". Fiscal 2016 (year ended Jan 28, 2017): operating earnings $460M; interest expense $457M; net loss
# $29M; net sales $11,540M; "As of January 28, 2017, our total indebtedness was $4.8 billion".
DEAL_YEAR, DEAL_PRICE = 2005, 6.6e9
OP_EARNINGS_FY16, INTEREST_FY16, NET_LOSS_FY16 = 460e6, 457e6, 29e6
DEBT_FY16 = 4.8e9
# Form 10-K for fiscal 2005 (filed Apr 28, 2006): balance sheet long-term debt $5,540M + current portion $407M at
# Jan 28, 2006, vs $1,860M + $452M at Jan 29, 2005; interest expense $394M in fiscal 2005 vs $130M in fiscal 2004,
# "primarily due to the substantial increased borrowings as a result of the" Merger.
DEBT_BEFORE = 1_860e6 + 452e6
DEBT_AFTER = 5_540e6 + 407e6
INTEREST_FY04, INTEREST_FY05 = 130e6, 394e6
# Form 8-K (Sept 19, 2017): Chapter 11 petitions filed Sept 18, 2017 (E.D. Virginia).
# Form 8-K exhibit 99.3 (press release, Mar 15, 2018): motion to wind down the U.S. business and liquidate inventory
# "in all 735 of the Company's U.S. stores".
BANKRUPTCY_YEAR, US_STORES_CLOSED = 2017, 735

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert round(OP_EARNINGS_FY16 / 1e6) == 460                          # "made four hundred sixty million"
assert INTEREST_FY16 / OP_EARNINGS_FY16 > 0.99                        # "interest ate nearly all of it"
assert round(DEAL_PRICE / 1e9, 1) == 6.6                              # "six point six billion dollars"
assert round(DEBT_BEFORE / 1e9, 1) == 2.3                             # "two point three"
assert 5.9e9 <= DEBT_AFTER < 6e9                                      # "nearly six billion"
assert round(INTEREST_FY05 / INTEREST_FY04) == 3                      # "interest tripled"
assert round(DEBT_FY16 / 1e9, 1) == 4.8                               # "four point eight billion"
assert BANKRUPTCY_YEAR - DEAL_YEAR == 12                              # "twelve years after the buyout"
print(f"debt ${DEBT_BEFORE/1e9:.1f}B -> ${DEBT_AFTER/1e9:.2f}B; interest ${INTEREST_FY04/1e6:.0f}M -> "
      f"${INTEREST_FY05/1e6:.0f}M; FY16 op ${OP_EARNINGS_FY16/1e6:.0f}M vs interest ${INTEREST_FY16/1e6:.0f}M")

spec = {
    "id": "066_toys_r_us", "hook": "What really killed Toys R Us?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "CASE STUDY",
    "disclaimer": "Sources: Toys \"R\" Us SEC filings (10-K, 8-K) · see description",
    "title": "Why Did Toys R Us Go Bankrupt? Debt From a Buyout",
    "description": (
        "Why did Toys \"R\" Us go bankrupt? In 2005, Bain Capital, KKR and Vornado bought it in a $6.6 billion "
        "leveraged buyout, and much of the price was borrowed and put on the company itself: its debt jumped from "
        "about $2.3 billion to nearly $6 billion, and yearly interest tripled from $130 million to $394 million. "
        "In fiscal 2016 it still owed $4.8 billion; its stores made $460 million of operating profit and interest "
        "took $457 million. It filed for Chapter 11 in September 2017 and in March 2018 moved to close all 735 U.S. "
        "stores. Reporting at the time also pointed to competition from big-box and online sellers. The lesson: "
        "check that you could still pay your debts in a bad year.\n\n"
        "Sources: Toys \"R\" Us Form 10-K for fiscal 2005 (filed Apr 28, 2006) and fiscal 2016 (filed Apr 12, "
        "2017); Form 8-K (Sept 19, 2017) and Form 8-K exhibit 99.3 (Mar 15, 2018), all on SEC EDGAR. Educational "
        "content, not investment advice.\n\n"
        "#toysrus #debt #business #casestudy #privateequity"
    ),
    "tags": ["toys r us", "why did toys r us go bankrupt", "leveraged buyout", "toys r us bankruptcy",
             "private equity", "debt", "business case study", "business lessons", "kkr bain"],
    "localizations": {
        "es": {"title": "¿Por qué quebró Toys R Us? La deuda de una compra",
               "summary": "En 2005 Toys R Us fue comprada por 6.600 millones de dólares, en gran parte con deuda que pasó a la empresa. En 2016 ganó 460 millones operando y pagó 457 millones en intereses. Quebró en 2017. La lección: asegúrate de poder pagar tus deudas en un mal año."},
        "pt": {"title": "Por que a Toys R Us faliu? A dívida de uma compra",
               "summary": "Em 2005 a Toys R Us foi comprada por 6,6 bilhões de dólares, boa parte com dívida colocada na própria empresa. Em 2016 lucrou 460 milhões na operação e pagou 457 milhões em juros. Faliu em 2017. A lição: garanta que conseguiria pagar suas dívidas num ano ruim."},
        "hi": {"title": "Toys R Us दिवालिया क्यों हुई? खरीद का कर्ज़",
               "summary": "2005 में Toys R Us को 6.6 अरब डॉलर में खरीदा गया, जिसका बड़ा हिस्सा कर्ज़ था और वह कंपनी पर ही डाला गया। 2016 में कंपनी ने 46 करोड़ डॉलर का ऑपरेटिंग मुनाफ़ा कमाया और 45.7 करोड़ ब्याज में दिए। 2017 में दिवालिया। सीख: देखें कि बुरे साल में भी कर्ज़ चुका पाएँगे या नहीं।"},
        "id": {"title": "Mengapa Toys R Us Bangkrut? Utang dari Akuisisi",
               "summary": "Pada 2005 Toys R Us dibeli seharga 6,6 miliar dolar, sebagian besar dengan utang yang dibebankan ke perusahaan. Pada 2016 laba operasinya 460 juta dolar dan bunganya 457 juta. Bangkrut pada 2017. Pelajarannya: pastikan utang tetap terbayar di tahun yang buruk."},
        "de": {"title": "Warum ging Toys R Us pleite? Schulden aus dem Kauf",
               "summary": "2005 wurde Toys R Us für 6,6 Milliarden Dollar gekauft, großteils mit Schulden, die die Firma selbst trug. 2016 verdiente sie operativ 460 Millionen und zahlte 457 Millionen Zinsen. 2017 folgte die Insolvenz. Die Lehre: Schulden müssen auch im schlechten Jahr tragbar sein."},
        "fr": {"title": "Pourquoi Toys R Us a fait faillite : la dette du rachat",
               "summary": "En 2005, Toys R Us a été rachetée 6,6 milliards de dollars, surtout avec de la dette mise à sa charge. En 2016, elle a gagné 460 millions en résultat d'exploitation et payé 457 millions d'intérêts. Faillite en 2017. La leçon : pouvoir rembourser même lors d'une mauvaise année."},
    },
    "thumbnail": {"big": f"${INTEREST_FY16 / 1e6:.0f}M", "line": "Interest ate the profit", "color": "red",
                  "photo": {"file": "assets/photos/toys_r_us_store_front.jpg", "focus": [0.62, 0.5]}},
    "scenes": [
        # hook: payoff on frame 0 + open loop (why so much interest?)
        {"say": "Toys R Us made four hundred sixty million. Interest ate nearly all.",
         "visual": {"type": "compare", "title": "Toys \"R\" Us, fiscal 2016",
                    "left": {"label": "Op. profit", "value": OP_EARNINGS_FY16, "color": "green"},
                    "right": {"label": "Interest", "value": INTEREST_FY16, "color": "red"}}},
        {"say": "In twenty oh five, investors bought it for six point six billion.",
         "visual": {"type": "photo", "file": "assets/photos/toys_r_us_store_front.jpg", "focus": [0.72, 0.45],
                    "value": f"${DEAL_PRICE / 1e9:.1f}B", "label": f"buyout by Bain, KKR and Vornado, {DEAL_YEAR}", "color": "gold"}},
        {"say": "Much of it was borrowed. The company itself owed it.",
         "visual": {"type": "equation", "title": "A leveraged buyout",
                    "lines": [{"text": "Buy with borrowed money", "color": "text", "size": 70},
                              {"text": "↓", "color": "muted", "size": 80},
                              {"text": "The company owes it", "color": "red", "size": 90}]}},
        {"say": "Debt jumped from two point three to nearly six billion.",
         "visual": {"type": "bars", "title": "Toys \"R\" Us total debt", "format": "usd",
                    "items": [{"label": "Jan 2005", "value": DEBT_BEFORE, "color": "slate"},
                              {"label": "Jan 2006", "value": DEBT_AFTER, "color": "red"}]}},
        {"say": "Yearly interest tripled to almost four hundred million.",
         "visual": {"type": "stat", "value": f"${INTEREST_FY05 / 1e6:.0f}M", "label": "interest in fiscal 2005",
                    "sub": f"up from ${INTEREST_FY04 / 1e6:.0f}M the year before", "color": "red"}},
        # mid-video re-hook: opens a second loop (what does the interest cost?)
        {"say": "Here's the catch: interest money can't fix stores.",
         "visual": {"type": "pair", "title": "The catch",
                    "left": {"label": "Interest", "sub": "paid to lenders", "color": "red"},
                    "right": {"label": "Stores", "sub": "got what was left", "color": "slate"}}},
        {"say": "By twenty sixteen, it still owed four point eight billion.",
         "visual": {"type": "stat", "value": f"${DEBT_FY16 / 1e9:.1f}B", "label": "debt still owed, January 2017",
                    "sub": f"interest that year: ${INTEREST_FY16 / 1e6:.0f}M", "color": "red"}},
        {"say": "In twenty seventeen it went bankrupt. Its U.S. stores later closed.",
         "visual": {"type": "photo", "file": "assets/photos/toys_r_us_going_out_of_business.jpg", "focus": [0.5, 0.4],
                    "title": f"Chapter 11, September {BANKRUPTCY_YEAR}",
                    "value": str(US_STORES_CLOSED), "label": "U.S. stores to close (March 2018)", "color": "red"}},
        {"say": "The lesson: before you borrow, ask: could I pay in a bad year?",
         "visual": {"type": "pair", "title": "The lesson",
                    "left": {"label": "Good year", "sub": "debt feels easy", "color": "green"},
                    "right": {"label": "Bad year", "sub": "can you still pay?", "color": "red"}}},
        # loop line: runs back into "Toys R Us made four hundred sixty million..."
        {"say": "Debt never takes a year off. Just ask...",
         "visual": {"type": "cta", "lines": ["Profit is yours", "after interest."],
                    "sub": "Follow for daily money lessons"}},
    ],
}
# ---------------------------------------------------------------- retention checks (AUTOPILOT "Retention rules")
words = [len(s["say"].split()) for s in spec["scenes"]]
for s in spec["scenes"]:
    assert len(s["say"].split()) <= 14, s["say"]                        # one visual per ~4 s
assert len(spec["scenes"][0]["say"].split()) <= 12                         # hook: payoff first, ~2 s
for a, b in zip(spec["scenes"], spec["scenes"][1:]):
    assert a["visual"]["type"] != b["visual"]["type"], a["say"]           # never the same visual twice in a row
assert 80 <= sum(words) <= 105, sum(words)                                 # ~30-40 s
assert "follow" not in spec["scenes"][-1]["say"].lower()                   # loop line, not a spoken CTA
assert len(spec["title"]) <= 60, len(spec["title"])
assert 2 <= sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) <= 3
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "066_toys_r_us.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
