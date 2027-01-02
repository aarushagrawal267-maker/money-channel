# Credits: 197_dmart_4_81_per_100 ("How DMart Makes Money: ₹4.81 Profit on Every ₹100")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the distribution centre's
  concrete floor, yellow lane lines, the generic ventilated plastic crates, a generic pallet truck, floor paint,
  white barcode labels and the clipboard.
- No logo, store front, uniform colour or mascot is drawn (no DMart green); "DMart" and "Avenue Supermarts" appear
  only as type.
- Recreation (photos.json R1): the clipboard page quotes only the BRSR's own words, with ellipses, and is labelled
  "BRSR FY2025-26, P. 89 · RECREATION".
- Drawn true to the figures: 1 crate = ₹1 of ₹100 of revenue from operations; 85.70 / 2.02 / 4.43 / 1.59 / 1.63
  crates of costs and tax (part crates cut at the exact fraction), 4.62 yellow crates + a 0.19-crate sliver of other
  income = ₹4.81 kept; 500 dots = 500 stores; 1 calendar square = 1 day (36 and 8).

## Figures and sources

- Avenue Supermarts Ltd, financial results for the quarter and year ended 31 March 2026 (standalone, audited; Integrated Filing, iXBRL on NSE; board meeting 2 May 2026) (May 2, 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_155301_02052026191318_iXBRL_WEB.html
  Downloaded 2 Jan 2027; every lakh figure read from the file and recomputed in facts.py with asserts (cost of goods
  sold, total expenses, profit before tax, net profit, the per-₹100 split, the days).
- Avenue Supermarts Ltd, Business Responsibility and Sustainability Report FY 2025-26 (Annual Report FY 2025-26, pp. 85, 89, 119; filed on NSE) (July 23, 2026): https://nsearchives.nseindia.com/corporate/DMART_23072026180842_ASLBRSR202526.pdf
  Downloaded 2 Jan 2027: 500 stores (p. 85; "as on 31 March 2026", p. 119), the EDLC/EDLP sentence (p. 89).
- STANDALONE figures only; no consolidated figure is used. No later store count is mentioned: no NSE/BSE filing or
  company release with a 31 Dec 2026 count was found on 2 Jan 2027.
- The two-decimal parts do not add to the paisa (95.37 + 4.81 = 100.18 vs 100 + 0.19): a ROUNDED sticker is on screen
  and the description says so.

## Fonts

See fonts/LICENSES.txt: Anek Latin (OFL), Source Serif 4 (OFL), Bebas Neue (OFL).

## Music and sound

Synthesised by make_score.py (a night-shift pulse in A minor: a soft pad, sub-bass, muted electric-piano stabs, a
brushed hat; C major for the lesson), plus a paint roller for every painted word, label peels, plastic crate clacks,
taps for the dots and calendar squares, a clipboard clack, a marker squeak and the hall's ventilation hum; whooshes by
the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (beam 5).
