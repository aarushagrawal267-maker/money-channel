# 143_nikkei_34_years: FINISHED (26 Dec 2026)

NEW topic (pillar markets, currency USD; figures are index points). Airs Thu 7 Jan 2027 22:30 IST (12:00 pm ET).
STATUS: FINISHED. Title (working title kept, 51 chars): "Japan's Stock Market Took 34 Years to Recover. Why?".
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

## Research (26 Dec 2026; scratch 143/dl)
- Lead CONFIRMED: Japan Times 22 Feb 2024 (38,915.87 in 1989; close 39,098.68 on 22 Feb 2024). Also Reuters 22 Feb 2024
  (via Yahoo Finance) and Nippon.com 6 Mar 2024 (34 years and 2 months; record of 29 Dec 1989; post-bubble low 7,054.98
  in Mar 2009). Low date 10 Mar 2009: Irish Times (Reuters) + RNZ.
- P/E about 60 at the 1989 peak vs about 16 in Feb 2024: Reuters factbox (Rocky Swift, 21 Feb 2024, via Investing.com,
  read with WebFetch).
- Chart line: daily closes 1986-01-06 .. 2024-02-22 from Yahoo Finance chart API (^N225) in data/nikkei225_daily.csv;
  facts.py asserts its anchors match the news figures. indexes.nikkei.co.jp and FRED refused this machine.

## Progress
- [x] facts.py (asserts), script.json (scratch 143/make_script.py + fact_notes.json), beats lint 0 warnings
- [x] pronunciation test (scratch 143/vtest, medium.en beam 5): all fine except "Nikkei" (heard "then a K");
      spoken respelled "Nikkay" -> heard "Nikkei 225"
- [x] make_board.py textures (clay, washi, silk, gold); fonts/ (Potta One, Zen Old Mincho Black subsets, Barlow Cond.)
- [x] voice (Chatterbox): first build 39.8 s; medium.en heard line 12 "the wait can be" as "the weight can be" -> line 12
      re-worded "Buy it all at one peak, and you might be waiting..." and re-voiced (--only T12_loop, KEEP_TAKES=1).
      small.en (audio/voice_check.json, merged): 1.00 on 9 lines; 2 0.94 / 5 0.95 (dates heard as digits "29", "22nd"),
      3 0.86 (spoken respelling "Nikkay" heard as "Nikkei 225"). medium.en beam 5 (audio/voice_check_medium.json): the same
      three, every word right. words.json written. FROZEN (39.79 s).
- [x] scene.py (rounds: tile clipping, weekly line, label placement clear of the line, bubble, band-safe holds, smooth
      glides), probes of every line, strips of all 7 big moves, edge check (scratch 143/tools/edgecheck.py) 0 issues,
      glyph check none missing
- [x] make_score.py (D in-scale koto/drum/sho/flute/bowls), final_steps.sh (music -3 dB), meta.json + credits.md
      (scratch 143/make_meta.py); TOPIX note verified (Japan Times 4 Jul 2024) and added to the description
- [x] final #1 (1194 frames, render 687 s): 27 frames (scratch 143/fin1a.png, fin1b.png), crops1.png (top band /
      caption band): clean. Empty scan: no run (lowest 4.3 mid-whip); loop seam mean 0.98/255, p99 3.0 (grain only).
      Mix -15.0 LUFS, music stem -34.6 LUFS (too quiet -> music-db 0). Whole mix (medium.en beam 5) word for word except
      "bursts" heard "burst" (an auto whoosh + a year-seal tick on the word) -> whoosh moved after it, ticks muted on it.
      Fixes: THE PRICE heading shows as the left scroll lands; wash darker, line + gold strip wider in the pull-back;
      unverified "about 70" P/E dropped from description/notes.
- [x] final #2 (1194 frames, 39.79 s, 1080x1920; render 707 s + captions 78 s): 27 frames (scratch 143/fin2a.png,
      fin2b.png), crops3.png (top band / caption band), crops2.png (small type at 1080). Every number re-read against
      facts.py. Edge check 0 issues; near-empty scan: no run (lowest 4.3 mid-whip); loop seam mean 0.98/255, p99 3.0;
      glyphs none missing. Mix -15.0 LUFS (peak -1.5), ducked music stem -31.6 LUFS; whole mix (medium.en beam 5) word
      for word (only number formatting and the Nikkay respelling differ).
- [x] after the render, on-screen literals (60x, 16x, the 1989/2024 seals and labels) pinned to facts.py in scene.py:
      the strings are identical, so the film is unchanged.
- [x] film_spec.py -> pipeline/specs/143_nikkei_34_years.json, output/143_nikkei_34_years.mp4 (84 MB, = the captioned
      final), output/143_nikkei_34_years_thumb.png (1.54 MB, 810x1440; thumb_t 1.0 = the hook at rest, thumb_cut 0.66:
      the hook card re-centred, no visible seam; 1.0 left the bottom third dark, 0.71 showed a half-faded fixed line)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/143_nikkei_34_years/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Script (12 lines, 122 spoken words, one take per line)
1 34 years. That's how long Japan's stock market took to beat its record. / 2 December 29th, 1989. Japan's bubble is at
its height. / 3 The Nikkei 225 closes at a record, just under 39,000. / 4 Then the bubble bursts. By 2009, it has lost
over 80%. / 5 It doesn't close above that record until February 22nd, 2024. / 6 34 years below the old peak. / 7 The
companies kept earning. The price was just too high. / 8 At the bubble's peak, shares cost about 60 times a year's
profit. / 9 In 2024, near the same level: about 16. / 10 Lesson: the price you pay matters. / 11 Spread your money
across countries and over time. / 12 Buy it all at one peak, and you might be waiting... (loops into 1)

## Look: THE HANGING SCROLL
A dark clay-plastered alcove at night (umber juraku wall with straw, a paper-lantern glow) with three hanging scrolls on
a dark wooden rail: moss-green shippo brocade mounts, washi paper, black lacquer rollers. The centre scroll is a chart
painted in sumi ink: time runs DOWN the scroll (1 year = 400 world px), points run across (0 to 40,000); the 1989
record is a strip of gold leaf laid down the scroll; vermilion seals mark the years. Side scrolls unroll for the price
(60 vs 16 ink squares) and the lesson. Type: Potta One (brush), Zen Old Mincho Black (data), Barlow Condensed (notes).

## Layout (scene.py)
Centre scroll x 0 (paper 3400 wide, header 0..4400 = the hook, chart top CT 7000 = 29 Dec 1989, 400 px a year to
22 Feb 2024 at 20,660, labels beside the gold strip at x 1428). Side scrolls at x -5400 (the price) and +5400 (the lesson),
rolled up until lines 7 / 10. Camera: hook -> chart top (lines 2-3) -> glide down to the 2009 low (4) -> glide to 2024
(5) -> whole scroll (6) -> whip left (7-9) -> whip right (10-12) -> the frame-0 key (last 0.6 s held, wobble cancelled).
Holds use band_safe() so no lettering straddles the band edges; the low labels and 34 YEARS are placed by code clear of
the line.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/143/ (make_script.py, fact_notes.json, make_meta.py, tools/)
- Lead check: the Japan Times lead was confirmed as given; nothing dropped. Added: the 2009 low, the 60 vs 16 P/E
  (Reuters), the TOPIX note (description only). Not used: P/E figures of ~70 seen only in search results.
- Do NOT upload / schedule / commit.
