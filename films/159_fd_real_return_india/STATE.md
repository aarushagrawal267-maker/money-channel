# 159_fd_real_return_india: FINISHED (27 Dec 2026)

NEW topic (pillar money_math, currency INR). Airs Wed 13 Jan 2027 18:30 IST (Wed 13 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief159.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/159/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Related long film: L024_inflation "Inflation Explained: Why Your Money Quietly Shrinks" (title differs).
Title: "FD Real Return: 6.5% Interest, -1.5% After Tax & Inflation" (58 characters; the working title, "&" for ",").

## Research (27 Dec 2026): see facts.py docstring and script.json fact_notes
- MoSPI CPI press release, 14 Dec 2026 (PDF copy: scratch 159/dl/cpi_nov2026.pdf): All-India CPI inflation, base
  2024=100, Nov 2026 over Nov 2025 = 6.17% (Provisional). CONFIRMED.
- SBI rate sheet (sbi.co.in -> sbi.bank.in, "Last Updated On : Monday, 14-12-2026"): retail TD below Rs 3 crore, w.e.f.
  15.12.2026, "1 Year to less than 2 years" public 6.50%. CONFIRMED on the primary page (the Upstox lead was
  second-hand; its "up to 30 bps" was not checked and is not used).
- Income Tax Dept e-filing portal (AY 2026-27 page, updated 18 Aug 2026): top slab 30% (new regime above Rs 24 lakh,
  old above Rs 10 lakh); 4% Health & Education cess. Business Today, 1 Apr 2026: slabs unchanged for FY 2026-27.
- SBI FD page: interest payable quarterly (or at maturity; yearly on request for 12 months+): Rs 6,500 a year on
  Rs 1 lakh holds for interest PAID OUT (on screen "PAID OUT, NOT REINVESTED"); reinvested ~Rs 6,660 (not shown).
- Computed (asserted in facts.py): keep 4.55%; real (1.0455/1.0617)-1 = -1.53%; zero tax +0.31%; with cess -1.60%
  (description only). Every inflation figure derives from facts.CPI: see update_cpi.md (Dec CPI due ~12 Jan 2027).

## Look: STEEL ON GRANITE
An Indian kitchen counter at night from above: polished black galaxy granite with bronze flecks under a warm bulb,
steel katoris of rice, a thali and tumblers at the edges, spilled grains; words cut into the stone (Teko), gains in
turmeric, losses in chilli red, kirana price stickers (Hind Bold), notes in Hind. TRUE SCALE: 1 bowl = what Rs 1,000
buys today: 100 bowls; +6.5 turmeric; tax empties 1.95 (chilli stain); a year on inflation empties 6.08: 98.47 of the
first 100 stay full; the 1.53 empty bowls (ringed) ARE the -1.5%; zero tax: ghost turmeric up to 100.31 (+0.3%).

## Progress
- [x] facts.py, make_script.py -> script.json (119 words, 12 lines, 8 takes; CPI lines in T02/T05/T06/T07), beats 0 warnings
- [x] voice test (scratch 159/voicetest): "one lakh rupees" heard as "one lakh" (Whisper prints ₹1,000,000: formatting)
- [x] voice v1 (Chatterbox): small.en 1.00 x12; medium.en beam 5 1.00 x12 (line 5 printed "$1,950": formatting; with
      a rupee prompt "1,950"). 38.53 s. VOICE FROZEN. words.json written.
- [x] fonts + fonts/LICENSES.txt (Teko 600/500, Hind Medium/SemiBold/Bold; Bebas Neue captions)
- [x] make_board.py (granite, bowl, rice, riceY, thali, tumbler, shadow), scene.py; probes + strips (scratch 159/p*.jpg,
      strips1.jpg); fixes: hook arrow spacing, != sign, empty bowls arrive before the rice (no empty frame after the
      whip into TODAY), top margin at line 7, adaptive gap ring, tighter lesson.
- [x] make_score.py (tanpura drone, reed pad, dulcimer, steel ting), final_steps.sh
- [x] final #1 (1153 frames, 291 s): review (scratch 159/fin1a/b.jpg, crops1.jpg): sticker above the 7% line at 24.9 s
      -> fixed; loop seam 3.3/255 (grain); mix -15.0 LUFS, peak -1.5 dBFS.
- [x] final #2 stopped (a date label for the 30% slab and the FD rate added on screen); final #3 (1156 frames): 26 frames
      (scratch 159/fin3a/b.jpg) + crops (crops3.jpg): clean except the zero-tax formula crowding "+0.3%" -> moved under it.
      Whole mix (medium.en, beam 5): word for word.
- [x] final #4 (1156 frames, render 253 s + captions 64 s): 18 frames (scratch 159/fin4.jpg) + crops (crops4.jpg): clean.
      Loop seam 3.3/255 (grain only); mix -15.0 LUFS, true peak -1.5 dBFS; 38.5 s.
- [x] film_spec.py -> pipeline/specs/159_fd_real_return_india.json, output/159_fd_real_return_india.mp4 (= out/final_captions.mp4,
      93 MB, 38.5 s), output/159_fd_real_return_india_thumb.png (1.31 MB, 810x1440; thumb_t 0.0 = the hook frame, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept
- [x] meta.json (make_meta.py), credits.md, photos.json (no photos), update_cpi.md

To rebuild sound + film: films/159_fd_real_return_india/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
