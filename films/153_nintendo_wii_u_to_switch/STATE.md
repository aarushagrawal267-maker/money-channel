# 153_nintendo_wii_u_to_switch: FINISHED (27 Dec 2026)

NEW topic (pillar case_study, currency USD). Airs Mon 11 Jan 2027 06:30 IST (Sun 10 Jan, 8:00 pm ET).
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Title: "Why Did the Wii U Fail? Then the Switch Shipped 157 Million" (working title said "Sold": Nintendo reports shipments).

## Research (27 Dec 2026): see facts.py and script.json fact_notes (copies of the sources: scratch 153/src/)
- Nintendo IR units page (as of Sep 30, 2026): Wii U 13.56M, Switch 157.20M, Switch 2 26.35M. The DS is NOT on that page.
- Nintendo historical data (consolidated_sales_e2603.xlsx, consolidated_pl_e2603.xls, to Mar 31, 2026): DS 154.02M, Game
  Boy 118.69M, Wii U launched Nov 18, 2012, Switch Mar 3, 2017; operating profit FY3/2012 -37,320, FY3/2013 -36,410,
  FY3/2014 -46,425 million yen (positive every year FY8/1981-FY3/2011).
- Nintendo results PDFs Apr 26 2012 / Apr 24 2013 / May 7 2014 (Wii U hurt profits in FY3/2013 and FY3/2014); Iwata,
  results briefing Apr 25 2013 (the quote); Nintendo news release Jan 13 2017 (TV + portable).
- Leads: all confirmed. Not used: FY3/2012 loss (before the Wii U), "first in its history", the 9M target (Game Informer only).

## Look: THE ARCADE SCREEN AFTER HOURS
One huge pixel screen at night: deep blue-black LED cell matrix, twinkling pixel stars, every heading and figure built
from glowing square pixels (Press Start 2P rasterised to cells, arcade gradients), CRT terminal labels (VT323), retro
window frames, generic pixel sprites (CRT TV, tablet-style pad, hybrid console + dock + gloved hands, slim box), scan
lines. True scale: 1 block = 1 million consoles: 157.20-block tower vs 13.56-block pile (part-blocks for fractions).

## Progress
- [x] facts.py, script.json (scratch 153/tools/make_script.py), beats 0 warnings (118 words, 12 lines)
- [x] voice tests (scratch 153/vtest, medium.en: all hard lines word for word)
- [x] voice (Chatterbox): small.en 1.00 x11, line 4 0.92 ("Wii" heard as "wee"); medium.en beam 5 1.00 x12
      (audio/voice_check_medium.json). Gaps re-set with KEEP_TAKES=1: 37.19 s. VOICE FROZEN. words.json written.
- [x] fonts (pixel = Press Start 2P, term = VT323, cond = Bebas Neue for captions; fonts/LICENSES.txt), make_board.py
- [x] scene.py; probes (scratch 153/p2..p5.png), strips of every big move (looked at, then deleted with out/probe)
- [x] make_score.py (chip-tune bed), final_steps.sh (music -4.5 dB: ducked music stem -30.6 LUFS in a -15.0 LUFS mix,
      true peak -1.5 dBFS)
- [x] final #1: fixes after review (lesson cursor inside the 5% margin, glass texture had a black band, Game Over /
      source spacing, high-score rows overlapped while passing -> step down + slide in)
- [x] final #3 (1115 frames): 33 frames + crops from out/final_captions.mp4 (scratch 153/fin3, fin3_a/b.png,
      crops3.png): clean. Longest near-empty 0.27 s; loop seam 1.36/255; resting text 8.4-12% from top, 5.2-87.5%
      across; whole mix by medium.en beam 5: word for word (match 1.000).
- [x] meta.json (scratch 153/tools/make_meta.py), credits.md; film_spec.py -> pipeline/specs/153_nintendo_wii_u_to_switch.json,
      output/153_nintendo_wii_u_to_switch.mp4 (65 MB), output/153_nintendo_wii_u_to_switch_thumb.png (1.39 MB, 810x1440;
      thumb_t 6.5 = question + 13.56M + 157.20M, thumb_cut 1.0: 0.67 left visible paste seams)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/153_nintendo_wii_u_to_switch/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
