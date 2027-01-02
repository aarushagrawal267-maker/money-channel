# Credits: 196_average_stock_return_10_percent ("Average Stock Market Return: 10%, but Rarely in One Year")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the chalk cellar wall, the oak
  rack and its brass plates, the 98 bottles (no labels, no brands: each capsule carries only its year), the branded
  oak signs, barrel head and wine-crate ends, the cream cellar tags, the candles.
- No logo or brand mark is drawn. NYU Stern, Aswath Damodaran and S&P are named only as sources, in type.
- Drawn true to the data: one bottle per calendar year 1928-2025 (98), each on the shelf of its S&P 500 total return
  (25 shelves of 4 percentage points, aligned so 8% to 12% is one shelf; facts.py asserts every year is in exactly one
  shelf and none sits on a shelf edge). Red wax = below 0% (26 years), gold foil = above 20% (36), tin = in between.

## Figures and sources

- Aswath Damodaran, NYU Stern School of Business, 'Historical Returns on Stocks, Bonds and Bills' (histretSP.xls, sheet 'Returns by year'; file updated 24 Aug 2026, data 1928-2025): https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls. Downloaded 2 Jan 2027 (HTTP Last-Modified 24 Aug 2026); sheet
  'Returns by year', column 'S&P 500 (includes dividends)', 1928-2025. Every count and average was recomputed from the
  98 yearly returns (facts.py, with asserts): compounded 10.02%, simple 11.85%, 4 years in 8.00%-12.00% (1968, 1993,
  2004, 2016), 26 below 0%, 36 above 20%, best 1954 +52.56%, worst 1931 -43.84%. The January 2027 update (data to
  2026) was not online yet.
- Damodaran's notes in the same file: the S&P 500 "was created in 1957", earlier years are back-filled with "other
  indices of large market cap companies". S&P Dow Jones Indices, 'Milestones timeline' (S&P 500 launched 4 Mar 1957; 90-stock index from 1926): https://www.spglobal.com/spdji/en/documents/additional-material/milestones-timeline.pdf (page blocked to this machine;
  read through web search results, 2 Jan 2027).
- Leads: all confirmed from the file (10.02%, 11.85%, 1928 +43.81%, 1931 -43.84%, 1968 +10.81%, 1993 +9.97%, 2004
  +10.74%, 2016 +11.77%, 2025 +17.72%, 4 / 26 / 36). Not shown: 2025's return (the data page dated Jan 5, 2026 had
  17.78%, the Aug 2026 file 17.72%).

## Fonts

See fonts/LICENSES.txt: Rokkitt (OFL), Barlow Condensed (OFL), Courier Prime (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a slow candlelit waltz in D minor: a bowed pad, pizzicato bass, a soft felt piano;
F major for the lesson), plus a branding-iron press and sizzle for every branded word, a glass tick for every bottle
laid in the rack, a glassy shimmer when capsules catch the light, paper flicks for the tags, a knock and chain rattle
for the signs and the cellar's low room tone; whooshes by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (beam 5).
