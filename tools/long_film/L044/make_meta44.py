"""Writes films/L044_nirma/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py builds it
(photo credits + chapters added).  python3 make_meta44.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps meta.json's
lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, re, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L044_nirma"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                       # "Nirma Success Story: From a Bicycle to Soda Ash and Cement"
assert TITLE == "Nirma Success Story: From a Bicycle to Soda Ash and Cement" and len(TITLE) <= 60
assert not TITLE.startswith("Nirma vs Surf") and "took on a giant" not in TITLE.lower() and "₹" not in TITLE
assert not TITLE.startswith("How Did")     # not L040's "How Did X Start? A to B"
SRC = [
    "Nirma Ltd website (About Nirma; consumer and industrial products; undated, read 31 Dec 2026): https://nirma.co.in/",
    "Nirma Ltd, Our Journey (read 31 Dec 2026): https://nirma.co.in/our-journey/",
    "Nirma Ltd, 46th Annual Report 2025-26 (Board's Report dated 28 May 2026): https://nirma.co.in/wp-content/uploads/2026/09/Annual-Report-2025-26.pdf",
    "Nirma Ltd, unaudited standalone results for the half year to 30 Sep 2026 (approved 5 Nov 2026): https://nirma.co.in/wp-content/uploads/2026/11/Unaudited-Financial-Results-30.09.2026.pdf",
    "Nuvoco Vistas Corporation Ltd, Draft Red Herring Prospectus (6 May 2021): https://www.business.hsbc.co.in/-/media/library/markets-selective/india/pdf/nuvoco-vistas-corporation-limited-draft-red-herring-prospectus.pdf",
    "SEBI, draft letter of offer, Nirma Ltd for Glenmark Life Sciences (public announcement 21 Sep 2023): https://www.sebi.gov.in/sebi_data/commondocs/oct-2023/Glenmark_Life_Sciences_DLOO_p.pdf",
    "Bureau of Indian Standards, IS 4955:2001, Household Laundry Detergent Powders (Dec 2001): https://law.resource.org/pub/in/bis/S02/is.4955.2001.pdf",
    "Supreme Court of India, Collector of Central Excise, Jaipur v. Rajasthan State Chemical Works, 17 Sep 1991 (cites Nirma Chemical Works & Ors. v. Union of India, 1981 E.L.T. 617 (Guj.)): https://www.caseon.in/case/collector-of-central-excise-jaipur-etc-etc-vs-rajasthan-state-chemical-works-deedwana-rajasthan-etcetc",
    "World Bank WDI API, India CPI (2010 = 100) and official exchange rate (updated 16 Dec 2026): https://api.worldbank.org/v2/country/IND/indicator/FP.CPI.TOTL?format=json",
    "Hindustan Unilever, Chronology of Key Events (read 31 Dec 2026): https://www-vercel.hul.co.in/our-company/hul-history/chronology-of-key-events/",
    "Hindustan Unilever, Active Wheel brand page (undated, read 31 Dec 2026): https://www-vercel.hul.co.in/brands/home-care/wheel-hcbpc/",
    "Hindustan Unilever, March quarter and FY2026 results (30 Apr 2026): https://www-vercel.hul.co.in/news/press-releases/2026/march-quarter-and-financial-year-2026-results/",
    "C.K. Prahalad and Stuart L. Hart, The fortune at the bottom of the pyramid, strategy+business (10 Jan 2002): https://www.strategy-business.com/article/11518",
    "Butler and Ghoshal, Hindustan Lever Limited: Levers for Change, INSEAD case 4985 (18 Dec 2002, abstract): https://publishing.insead.edu/case/hindustan-lever-limited-levers-change",
    "Werhane, Gorman, Ahmad, Mead, Hindustan Lever Limited (HLL) and Project STING, Darden School (3 Sep 2004, abstracts): https://store.darden.virginia.edu/hindustan-lever-limited-hll-and-project-sting-a",
    "Outlook, Soap Wars Two (18 Oct 1997): https://www.outlookindia.com/business/soap-wars-two-news-204470",
    "Outlook, Karsanbhai Patel, Nirma (24 Mar 2017): https://www.outlookindia.com/business/karsanbhai-patel-nirma-news-298667",
    "Business Today, visual story on Karsanbhai Patel (URL dated 10 Sep 2023): https://businesstoday.in/visualstories/corporates/from-selling-detergent-door-to-door-on-his-bicycle-to-competing-with-unilever-and-pg-meet-nirma-founder-karsanbhai-patel-and-know-the-tragic-story-behind-the-iconic-nirma-girl-61616-10-09-2023",
    "The Better India (4 Feb 2019): https://www.thebetterindia.com/171504/gujarat-nirma-karsanbhai-patel-make-in-india/",
    "afaqs, 50 years on, Nirma reworks its iconic jingle (15 Dec 2025): https://www.afaqs.com/news/advertising/50-years-on-nirma-reworks-its-iconic-jingle-for-a-changed-india-10910320",
    "OneIndia, Nirma to buy US-based soda ash maker (27 Nov 2007): https://www.oneindia.com/2007/11/27/nirma-to-buy-us-based-soda-ash-maker-1196145345.html",
    "Progressive Railroading (11 Dec 2007): https://progressiverailroading.com/m_a/news/Indian-firm-to-acquire-Trona-Railway-owner-Searles-Valley-Minerals--2951",
    "LafargeHolcim media release on the divestment of Lafarge India (11 Jul 2016): https://www.holcim.com/media/media-releases/lafargeholcim-enters-agreement-nirma-limited-divestment-lafarge-india",
    "Business Today, Nuvoco Vistas market debut (23 Aug 2021; listing date only): https://www.businesstoday.in/markets/company-stock/story/nuvoco-vistas-makes-weak-market-debut-lists-discount-to-issue-price-304956-2021-08-23",
    "Free Press Journal, Nuvoco Vistas FY26 (12 Oct 2026): https://www.freepressjournal.in/business/nuvoco-vistas-capacity-to-reach-35-mmtpa-by-fy28-reports-11362-crore-total-income-in-fy26",
    "Daily Jagran (with PTI), HUL price rise, Wheel 1 kg (10 Nov 2026): https://www.thedailyjagran.com/business/news/household-budget-hit-surf-excel-rin-and-wheel-prices-jump-up-to-11pc-10335763",
    "BW Retail World, HUL price rise (10 Nov 2026): https://bwretailworld.com/fmcg/hul-raises-prices-of-surf-excel-rin-wheel-by-up-to-11",
    "T.V. Ramachandra et al., Foaming or Algal Bloom in Water Bodies of India, ENVIS Technical Report 108, IISc (Mar 2017): https://wgbis.ces.iisc.ac.in/energy/water/paper/ETR108/contents.html",
]
DESC = (
    "Nirma success story, told by the numbers. In 1969 a home-made washing powder was sold door to door in Ahmedabad for "
    "about ₹3 a kilo (Nirma's own website; Outlook, 2017), or ₹3.50 in other accounts (Outlook, 1997; Business Today), when "
    "the cheapest brand cost ₹13. How was it cheap by design, how did Hindustan Lever answer with Wheel, and why did a "
    "detergent maker end up making its own soda ash, buying a soda ash business in California and building a cement group? "
    "And what did it cost?\n\n"
    "Notes on the figures:\n"
    "- The twist is COMPUTED with the World Bank's consumer price index for India (1969 to 2025, prices x53.3): the ₹3 to "
    "₹3.50 kilo of 1969 is about ₹160 to ₹186 in 2025 rupees, nearly twice the ₹93 MRP of a 1 kg pack of Wheel as "
    "reported on 10 Nov 2026. Different products and packs; CPI to 2025 only.\n"
    "- Nirma Ltd, FY2025-26 (annual report of 28 May 2026): consolidated revenue ₹12,005 crore (the group, incl. the US "
    "business and pharma); standalone (the India company) ₹7,091 crore, of which soda ash ₹2,520 crore and soaps and "
    "detergents ₹1,846 crore. US charges: ₹533 crore written down (FY2025-26) and ₹346 crore provided in Jul-Sep 2026 "
    "(results of 5 Nov 2026), on its US business, Searles Valley Minerals (Trona, California; bought Dec 2007), whose own "
    "FY2025-26 turnover was ₹2,371 crore with a loss of ₹211 crore; causes in the company's words. The board proposed a "
    "demerger on 15 Apr 2026 and withdrew it on 25 Aug 2026 ('change in business priorities').\n"
    "- Market shares are dated snapshots from different measures (Outlook, Oct 1997: 40%; Prahalad and Hart, Jan 2002: "
    "38% each), never one line. Wheel: launched 'in the 1980s' (HUL). Nuvoco: 27 million tonnes a year in FY2025-26 "
    "(reported 12 Oct 2026). Website capacities are the company's own undated figures (read 31 Dec 2026).\n"
    "- IISc (Mar 2017) on detergent phosphates and lakes is a general finding, not about Nirma's formula.\n"
    "- Also computed: shares of price and revenue, ratios, ~₹879 crore for the two US charges together, and ~₹9,400 crore "
    "for Lafarge India's ~$1.4 billion enterprise value (2016 average rate).\n"
    "- Documents shown on screen are recreations drawn for this video; quoted words are from the originals. Maps: "
    "Natural Earth (public domain) via world-atlas (ISC).\n\n"
    "Sources (short): Nirma Ltd website and annual report 2025-26 (28 May 2026); half-year results (5 Nov 2026); Nuvoco "
    "DRHP (May 2021); BIS IS 4955 (2001); Supreme Court (17 Sep 1991) citing the 1981 Gujarat High Court case; World Bank "
    "CPI (Dec 2026); HUL chronology, Wheel page, FY26 results (30 Apr 2026); Prahalad and Hart (Jan 2002); INSEAD (Dec 2002) "
    "and Darden (Sep 2004) case abstracts; Outlook (1997, 2017); Business Today; The Better India (2019); afaqs (Dec 2025); "
    "LafargeHolcim (Jul 2016); Daily Jagran/PTI and BW Retail World (10 Nov 2026); IISc (Mar 2017).\n\n"
    "For education only. Not financial advice.\n\n"
    "#Nirma #BusinessCaseStudy #IndianBusiness #SodaAsh #NirmaSuccessStory"
)
CHAPTERS = [("Nirma's 1969 kilo: ₹3 or ₹3.50 vs ₹13, in real terms", 1), ("Four open questions", 10),
            ("A premium-only market, 1959-1969", 14), ("Cheap by design: door to door", 23),
            ("How it was cheaper: pack, selling, process, rules", 26), ("The giant's answer: Wheel", 35),
            ("Market share: two dated snapshots", 43), ("Making the ingredients: LAB and soda ash", 48),
            ("Soda ash in California", 61), ("Cement: Nimbol, Lafarge India, Nuvoco", 64),
            ("FY2025-26: soda ash outsells the powder", 70), ("What cheap costs: cheaper rivals", 76),
            ("US write-down, phosphates and a withdrawn demerger", 79),
            ("Four observations, not advice", 87), ("Back to the first kilo", 92)]
LOC = {
    "es": dict(title="Nirma: de una bicicleta a la ceniza de sosa y el cemento",
               summary="La historia de Nirma con cifras y fechas: en 1969 un detergente hecho en casa se vendía en Ahmedabad "
                       "por unos ₹3 el kilo (₹3,50 según otras fuentes), cuando la marca más barata costaba ₹13. Cómo era barato "
                       "por diseño, cómo respondió Hindustan Lever con Wheel, y por qué el fabricante acabó produciendo su "
                       "propia ceniza de sosa y creando un grupo cementero. En el año fiscal 2025-26 la ceniza de sosa (₹2.520 "
                       "crore) vendió más que los jabones y detergentes (₹1.846 crore). Solo con fines educativos; no es "
                       "asesoramiento financiero."),
    "pt": dict(title="História da Nirma: da bicicleta à barrilha e ao cimento",
               summary="A história da Nirma com números e datas: em 1969 um sabão em pó caseiro era vendido em Ahmedabad por "
                       "cerca de ₹3 o quilo (₹3,50 em outras fontes), quando a marca mais barata custava ₹13. Como era barato "
                       "por projeto, como a Hindustan Lever respondeu com a Wheel e por que a empresa passou a fazer a própria "
                       "barrilha e um grupo de cimento. No ano fiscal 2025-26 a barrilha (₹2.520 crore) vendeu mais que sabões "
                       "e detergentes (₹1.846 crore). Apenas educativo; não é aconselhamento financeiro."),
    "hi": dict(title="Nirma की कहानी: साइकिल से सोडा ऐश और सीमेंट तक",
               summary="Nirma की कहानी, आँकड़ों और तारीख़ों के साथ: 1969 में अहमदाबाद में घर पर बना वॉशिंग पाउडर लगभग ₹3 किलो "
                       "(कुछ स्रोतों में ₹3.50) बिकता था, जब सबसे सस्ता ब्रांड ₹13 का था। यह बनावट से ही सस्ता कैसे था, "
                       "Hindustan Lever ने Wheel से कैसे जवाब दिया, और कंपनी अपना सोडा ऐश और सीमेंट कारोबार क्यों बनाने लगी। "
                       "वित्त वर्ष 2025-26 में सोडा ऐश (₹2,520 करोड़) की बिक्री साबुन और डिटर्जेंट (₹1,846 करोड़) से ज़्यादा रही। "
                       "सिर्फ़ शिक्षा के लिए; यह वित्तीय सलाह नहीं है।"),
    "id": dict(title="Kisah Sukses Nirma: Dari Sepeda ke Soda Abu dan Semen",
               summary="Kisah Nirma dengan angka dan tanggal: pada 1969 deterjen buatan rumah dijual di Ahmedabad sekitar ₹3 "
                       "per kilo (₹3,50 menurut sumber lain), saat merek termurah ₹13. Bagaimana ia murah karena dirancang "
                       "begitu, bagaimana Hindustan Lever menjawab dengan Wheel, dan mengapa pembuatnya membuat soda abu sendiri "
                       "dan membangun grup semen. Pada tahun fiskal 2025-26 soda abu (₹2.520 crore) terjual lebih banyak "
                       "daripada sabun dan deterjen (₹1.846 crore). Hanya untuk edukasi; bukan nasihat keuangan."),
    "de": dict(title="Nirma-Erfolgsgeschichte: Vom Fahrrad zu Soda und Zement",
               summary="Die Geschichte von Nirma in Zahlen und Daten: 1969 wurde in Ahmedabad ein selbst gemischtes Waschpulver "
                       "für etwa ₹3 pro Kilo verkauft (in anderen Quellen ₹3,50), als die billigste Marke ₹13 kostete. Wie es "
                       "von Grund auf billig war, wie Hindustan Lever mit Wheel antwortete und warum der Hersteller eigenes "
                       "Soda und eine Zementgruppe aufbaute. Im Geschäftsjahr 2025-26 brachte Soda (₹2.520 Crore) mehr Umsatz "
                       "als Seifen und Waschmittel (₹1.846 Crore). Nur zur Bildung; keine Finanzberatung."),
    "fr": dict(title="Nirma : du vélo au carbonate de soude et au ciment",
               summary="L'histoire de Nirma en chiffres et en dates : en 1969, une lessive faite maison se vendait à Ahmedabad "
                       "environ 3 ₹ le kilo (3,50 ₹ selon d'autres sources), quand la marque la moins chère coûtait 13 ₹. "
                       "Comment elle était bon marché par conception, comment Hindustan Lever a répondu avec Wheel, et pourquoi "
                       "le fabricant a produit son propre carbonate de soude et bâti un groupe cimentier. Sur l'exercice 2025-26, "
                       "le carbonate de soude (2 520 crores ₹) a dépassé savons et lessives (1 846 crores ₹). À but éducatif ; "
                       "pas un conseil financier."),
}
TAGS = ["nirma success story", "nirma history", "nirma washing powder", "karsanbhai patel", "nirma case study",
        "hindustan lever wheel", "nirma soda ash", "soda ash india", "backward integration", "business case study india",
        "low cost strategy", "bottom of the pyramid", "indian business history", "detergent market india", "nuvoco history"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L044/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(tim["total_duration"] - 16.0, 3)
meta = {
    "id": "L044_nirma", "format": "long", "pillar": "case_study", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 4.5), "currency": "INR (lakh / crore)",
    "airs": "Mon 15 Feb 2027, 23:30 IST (= 2027-02-15T18:00:00Z)",
    "title": TITLE, "title_alternates": list(F.TITLE_ALTERNATES),
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": "For education only. Not financial advice.",
    "care": ("Left out entirely: the family tragedy and the brand name's origin; jingle lyrics beyond the title phrase 'Washing "
             "powder Nirma' (a dated fact). No logo, pack or mascot as artwork: drawn packs are plain pouches and cartons with "
             "typed tags only. No hero worship (many hands; roles and dates; Karsanbhai Patel's 1997 Outlook quote is his only "
             "quote; never drawn). The price by source (₹3 / ₹3.50; ₹13 = the cheapest brand). Process wording: the 1978 BIS "
             "dry-mix grade and the 1981 court case side by side; a court-upheld exemption. Wheel 'in the 1980s'. Causes "
             "attributed. Honest limits in chapter VI. No politics. No share talk (listing and delisting as dates only). "
             "Every 'today' figure dated on screen; CONSOLIDATED / STANDALONE labelled; the voice dates every results figure "
             "and never says today / now / currently / this year / latest (Nirma's Oct-Dec 2026 results may land about 11 Feb "
             "2027)."),
    "photos": "See photos.json: one photograph, P01 (a Searles Valley Minerals facility, Trona, California; Mds08011, CC BY 4.0, "
              "Wikimedia Commons), shown in 5A and again in 6B with its credit on screen; fourteen RECREATION cards R1-R14 (real "
              "words only); everything else drawn in code.",
    "thumbnail": {"big": "CHEAP — AND STILL IN BUSINESS?", "line": "₹3–₹3.50 vs ₹13 a kilo, 1969 (by source)",
                  "color": "rose", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A with both "
                          "troughs filled (₹3 and ₹3.50 by source, ₹13), the quarters and the painted question. Not the 163 "
                          "Short's '₹3 vs ₹13' coins. Stage 4 compared (a) this frame (14.3 s) and (b) the finale's landed composition "
                          "(449.0 s) at 540 px wide and chose (a): bigger type, one clear contrast, nothing mid-move, no '?'"},
    "thumb_t": meta_old.get("thumb_t", round(seg[5]["end"] - 0.4, 1)),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 91,
                   "note": "the last 16.0 s of the film (tail set by set_tail44.py so it starts at L(92) - 0.4): line 91's 3.0 s "
                           "gap_after is the turn onto U6 and the lift-off; lines 92-94 are all spoken over the end-screen "
                           "composition; from the end screen's start nothing enters the right 40 % and closing text stays left "
                           "of about 54 % (stage 4: chapters/finale.py, key figures about 56 px caps)"},
}
assert all(len(v["title"]) <= 60 for v in LOC.values()), [(k, len(v["title"])) for k, v in LOC.items()]
json.dump(meta, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
sys.path.insert(0, str(ROOT / "pipeline"))
import upload  # noqa: E402
photos = json.load(open(P / "photos.json"))["photos"]
spec = {"id": meta["id"], "title": meta["title"], "description": DESC, "tags": meta["tags"],
        "scenes": [{"visual": {"type": "photo", "file": ("assets/photos/" + p["asset"] + ".jpg")
                               if (ROOT / "assets" / "photos" / (p["asset"] + ".json")).exists()
                               else str((P / "assets" / "photos" / p["file"]).relative_to(ROOT))}} for p in photos]}
rows, starts = [], []
for i, (t, l) in enumerate(CHAPTERS):
    tt = 0 if i == 0 else int(seg[l]["start"])
    starts.append(tt)
    rows.append(f"{tt // 60}:{tt % 60:02d} {t}")
body = upload.build_body(spec, "\n".join(rows))
d = body["snippet"]["description"]
print("timing:", seg_path)
print("description bytes (before credits/chapters):", len(DESC.encode()), "| as uploaded (", len(photos), "photos):",
      len(d.encode()), "| title", len(meta["title"]), "| end screen", es0, "-", round(es0 + 16, 3), "of",
      tim["total_duration"], "| thumb_t", meta["thumb_t"])
print("loc titles:", {k: len(v["title"]) for k, v in LOC.items()})
lens = [b - a for a, b in zip(starts, starts[1:] + [int(tim["total_duration"])])]
print("\n".join(f"{r}   ({n} s)" for r, n in zip(rows, lens)))
assert min(lens) >= 11 and starts[0] == 0 and len(rows) >= 3, lens
assert not re.search(r"\b(now|today|current|currently|this year|latest)\b", DESC.replace("Business Today", ""), re.I), "undated word in the description"
assert not re.search(r"share price|market cap|IPO|dividend|net worth", DESC, re.I), "share talk in the description"
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 4700
