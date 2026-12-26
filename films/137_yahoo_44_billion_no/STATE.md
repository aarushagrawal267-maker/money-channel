# 137_yahoo_44_billion_no: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar case_study, currency usd). Airs Tue 5 Jan 2027 22:30 IST (12:00 pm ET).
Title (kept the working title, 53 chars): "Why Did Yahoo Say No to $44.6 Billion From Microsoft?".

## Research (26 Dec 2026)
- All three leads confirmed from primary sources (curl, HTTP 200; scratch 137/dl): Microsoft release 1 Feb 2008 ($31,
  ~$44.6B, 62% over the 31 Jan 2008 close, half cash / half stock); Yahoo release 11 Feb 2008 (8-K: board "unanimously
  concluded", "substantially undervalues Yahoo!"); Yahoo 8-K 25 Jul 2016 ($4,825,800,000); joint release 21 Feb 2017
  (-$350M, ~$4.48B); Altaba 8-K (closed 13 Jun 2017); Reuters/Fortune 13 Jun 2017 ($4.48B, two breaches disclosed 2016,
  Altaba keeps the Alibaba / Yahoo Japan stakes).
- Changed: the lead's SEC link is Microsoft's 11 Feb 2008 statement, not a Yahoo letter (Yahoo's own release used);
  CNBC answers 403 (Fortune, the lead's second outlet, used).
- Added from primary sources: Microsoft's 3 May 2008 letter ($33, "it has proven insufficient", withdrew) + Yahoo's reply
  the same day ("undervalued the company"); SEC XBRL: Google ad revenue $21.1B (2008) -> $79.4B (2016), Yahoo revenue
  $7.2B -> $5.2B.
- Honesty: $44.6B bought ALL of Yahoo; $4.48B was the operating business only -> line 10, the lot card, the bar label
  "FOR ALL OF YAHOO" and the description say so.

## Look: THE SALEROOM AFTER HOURS
An auction house saleroom at night: oxblood silk-damask walls, a gilt picture rail with brass cords, every cluster an
ebonised panel in a carved gilt frame under a brass picture light; a black-glass bid board with gold-leaf figures, ivory
bidder's paddles, gilt columns, a mahogany gavel and sound block, a brass plaque, an ivory lot card and an estimate tag.
Type: Cinzel Black / Bold, Fira Sans Extra Condensed, Pinyon Script. Gold leaf is the unit (1 LEAF = $100 MILLION): a
stack of 48.3 leaves loses 3.5 (Verizon), then the 2008 offer as 446 leaves drains to 44.8 (about 1/10) at true scale.

## Script (13 lines, 124 spoken words, one take per line) -- script.json (scratch 137/make_script.py)
1 $44.6 billion. Microsoft offered it for Yahoo. / 2 Yahoo said no. Nine years later, its core business sold for a tenth.
/ 3 February 2008: $31 a share, a 62% premium. / 4 Yahoo's board said the offer substantially undervalued Yahoo. / 5 Even
$33 wasn't enough. / 6 Then ad money poured into Google, and Yahoo's revenue fell. / 7 In 2016, Verizon agreed to pay
$4.83 billion. / 8 Two data breaches came out. $350 million came off. / 9 June 2017: sold, for $4.48 billion. / 10 That
price left out Yahoo's Asian stakes. / 11 Lesson: a business is worth its future cash, not its past headlines. / 12
Thinking you're worth more is a bet, not a fact. / 13 And Yahoo bet against... (loops into 1)

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 137/vtest, medium.en beam 5): reworded "Yahoo shrank" (heard "shrink") -> "Yahoo's revenue
      fell", "We're worth more" (heard "Where") -> "Thinking you're worth more"; all else heard right
- [x] voice (Chatterbox, first build kept): 42.60 s (speech 37.50 + pauses 5.10). small.en: 1.00 on 11 lines; line 6 0.90
      ("ad" heard "add"), line 10 0.88 ("stakes" heard "steaks"): homophones. medium.en beam 5 (audio/medium_check.py ->
      voice_check_medium.json): 1.00 on 12 lines, line 6 0.90 ("add"). split_takes 0 flagged. FROZEN. words.json written.
- [x] fonts/ + LICENSES.txt (Cinzel instances, Fira Sans Extra Condensed, Pinyon Script; cond/hand via get_fonts)
- [x] make_board.py (damask wall, ivory paper, mahogany, brushed metal, gold-leaf sheet), scene.py (8 gilt frames A-H)
- [x] probes (4 rounds) + strips (A->B, D->E, H->wide->A); edge check (scratch 137/tools/edgecheck.py) 0 issues at rest;
      glyph check none missing
- [x] make_score.py (D minor string pad, plucked pulse, harpsichord-like figure, ticks under the sale, hush after 'sold',
      F major lesson, room tone), final_steps.sh (music -1.5 dB)
- [x] meta.json + credits.md (scratch 137/make_meta.py); description 4,158 bytes; translations es pt hi id de fr <= 60
- [x] finals #1-#2 reviewed (scratch 137/fin1a-b, fin2a-b): fixed labels over undrained leaves, line-5 quotes too brief,
      missing date (FEB 2017) / key on panel F, placeholders touching FEB 2017 / SOLD, music stem -27 -> -29 LUFS.
- [x] final #3 (1276 frames, 42.53 s, 1080x1920): 24 frames of out/final_captions.mp4 (fin3a-b.png) + full-res crops
      (crops3.png): type below 7 % at rest, caption band plain wall; near-empty scan: no run; loop seam mean 1.12/255,
      p99 4.0 (grain only). Mix -15.0 LUFS, -1.5 dBTP, ducked music -29 LUFS; whole mix medium.en word for word (only
      number formatting).
- [x] film_spec.py -> pipeline/specs/137_yahoo_44_billion_no.json, output/137_yahoo_44_billion_no.mp4 (97 MB),
      output/137_yahoo_44_billion_no_thumb.png (1.44 MB, 810x1440; thumb_t 0.1, thumb_cut 1.0 = the hook frame as is)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/137_yahoo_44_billion_no/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/137/
- Do NOT upload / schedule / commit.
