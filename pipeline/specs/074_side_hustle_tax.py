"""Video 074 (US/USD): taxes on side-hustle income: self-employment tax, the $400 threshold, quarterly estimated tax.
Pillar: Earn More. Rules from the IRS; the $10,000 profit and the 12% bracket are our example. Not tax advice."""
import json, os

# ---------------------------------------------------------------- sourced rules (checked 2026-12-02)
# IRS, "Self-employment tax (Social Security and Medicare taxes)": rate 15.3% = 12.4% Social Security + 2.9% Medicare;
# you must pay it and file Schedule SE if net earnings from self-employment were $400 or more; the
# "employer-equivalent portion" (half) of SE tax is deductible in figuring AGI; 2026 Social Security wage base
# $184,500 (not reached in our example).
SE_RATE, SS_RATE, MEDICARE_RATE = 0.153, 0.124, 0.029
SE_THRESHOLD = 400
SS_WAGE_BASE_2026 = 184_500
# IRS Topic no. 554 / Schedule SE line 4a: SE tax applies to 92.35% of net earnings from self-employment.
SE_BASE = 0.9235
# IRS, "Estimated taxes": individuals "generally have to make estimated tax payments if they expect to owe tax of
# $1,000 or more when their return is filed"; four payment periods. 2026 tax year, 4th payment due Jan 15, 2027
# (Form 1040-ES 2026 schedule: Apr 15, Jun 15, Sep 15 2026, Jan 15 2027).
EST_THRESHOLD = 1_000
NEXT_DUE = "Jan 15"
# Qualified business income deduction (IRC 199A): 20% of QBI, made permanent by the 2025 reconciliation law
# (Public Law 119-21, July 4, 2025). QBI is reduced by the deductible part of SE tax.
QBI_RATE = 0.20

# ---------------------------------------------------------------- worked example (ours)
PROFIT = 10_000              # net side-hustle profit for the year, after business expenses
BRACKET = 0.12               # federal income tax bracket the extra income falls in (example; 2026 single filers
                             # are in the 12% bracket up to about $50K of taxable income)
assert abs(SS_RATE + MEDICARE_RATE - SE_RATE) < 1e-12
se_base = PROFIT * SE_BASE
se_tax = se_base * SE_RATE
half_se = se_tax / 2
qbi = PROFIT - half_se
qbi_ded = QBI_RATE * qbi
taxable_add = PROFIT - half_se - qbi_ded
income_tax = taxable_add * BRACKET
total = se_tax + income_tax
share = total / PROFIT

assert round(se_base) == 9_235                       # "$10,000 x 92.35% = $9,235"
assert round(se_tax) == 1_413                        # "about fourteen hundred dollars" (1,412.96)
assert se_base < SS_WAGE_BASE_2026                   # wage base not reached
assert 880 < income_tax < 900                        # "roughly nine hundred more" (892.18)
assert round(total) == 2_305                         # hook / bars total "about twenty-three hundred"
assert 0.22 < share < 0.25                           # "a quarter or more": 23% here (12% bracket, federal only)
assert se_tax + income_tax > EST_THRESHOLD           # this example would owe $1,000+ -> estimated payments apply
# cross-check: in the 22% bracket the same profit costs ~30% (plus any state tax), hence "a quarter or more"
assert 0.29 < (se_tax + taxable_add * 0.22) / PROFIT < 0.31
print(f"SE ${se_tax:,.2f}, income tax ${income_tax:,.2f}, total ${total:,.2f} ({share:.1%})")

spec = {
    "id": "074_side_hustle_tax", "hook": "How much tax on a side hustle?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "EARN MORE",
    "disclaimer": "Educational, not tax advice · US federal only · example",
    "title": "How Much Tax Do You Pay on a Side Hustle? (US)",
    "description": (
        "How much tax do you pay on side hustle income in the US? On top of income tax, self-employment tax is 15.3% "
        "(12.4% Social Security + 2.9% Medicare) on 92.35% of your net profit, and it applies once net self-employment "
        f"earnings reach $400 a year. Example: ${PROFIT:,} of profit means about ${se_tax:,.0f} of self-employment "
        f"tax plus roughly ${income_tax:,.0f} of federal income tax in the 12% bracket: about ${total:,.0f} in all. "
        "If you expect to owe $1,000 or more after withholding and credits, the IRS generally expects quarterly "
        "estimated payments (if you also have a job, raising your paycheck withholding can cover it instead); the "
        "last one for 2026 income is due January 15, 2027. Many people set aside 25% or more of side income for "
        "taxes; the right share depends on your bracket and state.\n\n"
        f"Example assumptions (ours): ${PROFIT:,} net profit after business expenses, extra income taxed in the 12% "
        "federal bracket, half of the self-employment tax deducted, and the 20% qualified business income deduction "
        "applied. State and local taxes, credits and other income are not included; in the 22% bracket the same "
        "profit costs about 30%. Educational only, not tax advice: check IRS.gov or a tax professional for your "
        "situation.\n\n"
        "Sources: IRS, Self-employment tax (Social Security and Medicare taxes); IRS Topic no. 554, Self-employment "
        "tax; IRS Schedule SE (2026); IRS, Estimated taxes and Form 1040-ES (2026); IRC section 199A as amended by "
        "Public Law 119-21 (2025).\n\n"
        "#sidehustle #taxes #selfemployed #personalfinance #moneytips"
    ),
    "tags": ["side hustle taxes", "self employment tax", "how much tax on side hustle", "1099 taxes",
             "quarterly estimated taxes", "freelancer taxes", "15.3% tax", "side income", "personal finance"],
    "localizations": {
        "es": {"title": "¿Cuánto impuesto pagas por un trabajo extra? (EE. UU.)",
               "summary": "En EE. UU., el impuesto de autoempleo es 15,3% sobre el 92,35% de tu ganancia neta, además del impuesto sobre la renta. Ejemplo: 10.000 dólares de ganancia pueden costar unos 2.305 en impuestos. Solo educativo, no es asesoría fiscal."},
        "pt": {"title": "Quanto imposto se paga sobre renda extra? (EUA)",
               "summary": "Nos EUA, o imposto de autônomo é de 15,3% sobre 92,35% do lucro líquido, além do imposto de renda. Exemplo: US$ 10.000 de lucro podem custar cerca de US$ 2.305 em impostos. Apenas educativo, não é consultoria tributária."},
        "hi": {"title": "साइड हसल पर कितना टैक्स लगता है? (अमेरिका)",
               "summary": "अमेरिका में इनकम टैक्स के ऊपर 15.3% सेल्फ़-एम्प्लॉयमेंट टैक्स लगता है, नेट मुनाफ़े के 92.35% पर। उदाहरण: $10,000 के मुनाफ़े पर करीब $2,305 टैक्स। सिर्फ़ जानकारी के लिए, टैक्स सलाह नहीं।"},
        "id": {"title": "Berapa Pajak Penghasilan Sampingan? (AS)",
               "summary": "Di AS, pajak wiraswasta 15,3% atas 92,35% laba bersih, di luar pajak penghasilan. Contoh: laba 10.000 dolar bisa kena pajak sekitar 2.305 dolar. Hanya edukasi, bukan saran pajak."},
        "de": {"title": "Wie viel Steuer zahlt man auf einen Nebenjob? (USA)",
               "summary": "In den USA kommt zur Einkommensteuer die Selbstständigensteuer von 15,3 % auf 92,35 % des Nettogewinns. Beispiel: 10.000 Dollar Gewinn können rund 2.305 Dollar Steuern kosten. Nur zur Information, keine Steuerberatung."},
        "fr": {"title": "Combien d'impôts sur un revenu d'appoint ? (États-Unis)",
               "summary": "Aux États-Unis, la taxe sur le travail indépendant est de 15,3 % sur 92,35 % du bénéfice net, en plus de l'impôt sur le revenu. Exemple : 10 000 dollars de bénéfice peuvent coûter environ 2 305 dollars. À titre éducatif, pas un conseil fiscal."},
    },
    "thumbnail": {"big": f"${total:,.0f}", "line": "Tax on a $10K side gig", "color": "red",
                  "photo": {"file": "assets/photos/tax_form_1040_pencil.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: the payoff number on frame 0 + open loop (where does it go?)
        {"say": "Make ten thousand on the side? About twenty-three hundred could be tax.",
         "visual": {"type": "photo", "file": "assets/photos/tax_form_1040_pencil.jpg", "focus": [0.5, 0.5],
                    "value": f"${total:,.0f}", "label": "possible tax on $10K side profit (example)",
                    "color": "red"}},
        {"say": "First, self-employment tax: fifteen point three percent, for Social Security and Medicare.",
         "visual": {"type": "stat", "value": "15.3%", "label": "self-employment tax",
                    "sub": "12.4% Social Security + 2.9% Medicare (IRS)", "color": "gold"}},
        {"say": "On ten thousand of profit, that's about fourteen hundred dollars.",
         "visual": {"type": "equation", "title": "On 92.35% of profit (IRS)",
                    "lines": [{"text": f"${PROFIT:,} × 92.35%", "color": "text", "size": 96},
                              {"text": "× 15.3%", "color": "muted", "size": 96},
                              {"text": f"≈ ${se_tax:,.0f}", "color": "red", "size": 130}]}},
        # mid-video re-hook
        {"say": "But here's the catch: income tax comes on top.",
         "visual": {"type": "pair", "title": "The catch",
                    "left": {"label": "SE tax", "sub": "15.3%", "color": "red"},
                    "right": {"label": "Income tax", "sub": "your bracket", "color": "gold"}}},
        {"say": "In the twelve percent bracket, that's roughly nine hundred more.",
         "visual": {"type": "bars", "title": "Example: $10K profit, 12% bracket", "format": "usd",
                    "items": [{"label": "SE tax", "value": round(se_tax), "color": "red"},
                              {"label": "Income", "value": round(income_tax), "color": "gold"},
                              {"label": "Total", "value": round(total), "color": "slate"}]}},
        {"say": "Self-employment tax applies once net earnings reach four hundred dollars a year.",
         "visual": {"type": "photo", "file": "assets/photos/food_delivery_cyclist.jpg", "focus": [0.6, 0.4],
                    "value": f"${SE_THRESHOLD}", "label": "net earnings a year: SE tax applies (IRS)",
                    "color": "gold"}},
        {"say": "Owe a thousand or more? The I-R-S expects quarterly payments.",
         "visual": {"type": "equation", "title": "Estimated tax (IRS)",
                    "lines": [{"text": f"Owe ${EST_THRESHOLD:,}+?", "color": "text", "size": 110},
                              {"text": "Pay 4 times", "color": "gold", "size": 110},
                              {"text": "a year", "color": "gold", "size": 90}]}},
        {"say": "Last payment for twenty twenty-six income: January fifteenth.",
         "visual": {"type": "stat", "value": NEXT_DUE, "label": "last estimated payment, 2026 income",
                    "sub": "due Jan 15, 2027 (IRS)", "color": "green"}},
        {"say": "Simple habit: set aside a quarter or more of every payment.",
         "visual": {"type": "photo", "file": "assets/photos/dollar_bills_100s.jpg", "focus": [0.5, 0.05],
                    "value": "25%+", "label": "of each payment, into a tax pot", "color": "green"}},
        # loop line: runs back into "Make ten thousand on the side?..."
        {"say": "So that ten thousand doesn't surprise you in April.",
         "visual": {"type": "cta", "lines": ["Set it aside", "before spending."], "sub": "Follow for daily money lessons"}},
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
assert sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) in (2, 3)
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "074_side_hustle_tax.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
