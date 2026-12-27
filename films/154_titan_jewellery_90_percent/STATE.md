# 154_titan_jewellery_90_percent: FINISHED (27 Dec 2026)

NEW topic (pillar business, currency INR). Airs Mon 11 Jan 2027 22:30 IST (Mon 11 Jan, 12:00 pm ET).
Working title: "How Titan Really Makes Money: 90% Isn't Watches". No related long film.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Title: "How Titan Really Makes Money: 90% Isn't Watches" (the working title).

## Research (27 Dec 2026): see facts.py and script.json fact_notes (copies of sources: scratch 154/src/)
- Basis: Titan Company Annual Report 2025-26 (Jul 2026), consolidated note 27(b) segment table, revenue incl. other
  income, FY to 31 Mar 2026, Rs crore: Jewellery 79,660 / Watches 5,267 / Eyecare 916 / Others 2,006 / Corporate 287 /
  total 88,136 -> jewellery 90.4 %, watches 6.0 %. Jewellery segment includes Rs 10,568 cr gold-ingot (bullion) sales;
  without them still 89.1 % (description says so).
- History: AR timeline 1984 incorporated (Tata Group + TIDCO), 1987 watch production, 1994 jewellery facility, 1996
  Tanishq launched; heritage page 1996; jewellery-division page "began in 1994 with Tanishq" -> film says "in the nineties".
- Gold: AR MD&A "gold prices, from about 33% year on year in Quarter 1 to 78% year on year in Quarter 4"; "festive and
  wedding-led occasions".
- Leads: Goodreturns figures CONFIRMED by the AR; Titan results page CONFIRMED (not used); Business Today 76,078 / PAT
  not used (other base).

## Look: THE JEWELLER'S SHOWCASE AT NIGHT (from above)
Deep emerald crushed-velvet trays in black lacquer frames with brass inlay, warm pin-spots; cast-gold lettering
(Playfair Display Black, lining figures) with a moving glint and sparkles; ivory swing tags on red thread (Fira
Sans Condensed); a giant steel watch dial = TRUE SCALE pie of FY26 revenue (60 min = 100 %: gold 54.2 min, steel 3.6 min).

## Progress
- [x] facts.py, script.json (scratch 154/tools/make_script.py), beats 0 warnings (109 words, 13 lines)
- [x] voice tests (scratch 154/vtest, medium.en): "Tanishq" spelled as is (Tanishk / Tuh-nishk add a vowel); line 4
      re-worded "In the nineties came Tanishq jewellery" ("...brand, Tanishq" ended "Tanishko"); "jewelry" in spoken
      (Whisper's spelling); "And watches get less than four" (without "And" misheard)
- [x] voice (Chatterbox) v1, line 4 re-voiced (--only T02_then) + KEEP_TAKES=1 voice: 40.59 s. small.en 1.00 x12, line 4
      0.73 (heard "Tanishk jewelry": spelling only); medium.en beam 5 (audio/voice_check_medium.json) 1.00 x12, line 4
      0.55 ("Tanishk jewellery": spelling only). VOICE FROZEN. words.json written.
- [x] fonts (gold = Playfair Display Black with lining figures, tag/fixed = Fira Sans Condensed SemiBold, cond = Bebas;
      fonts/LICENSES.txt); make_board.py (velvet, paper)
- [x] scene.py; probes (scratch 154/p1-p3.png), strips of all 7 moves (looked at)
- [x] make_score.py, final_steps.sh, meta.json (scratch 154/tools/make_meta.py), credits.md
- [x] final #1 (1217 frames, render ~5 min): 29 frames from out/final_captions.mp4 (scratch 154/fin1/sheet.jpg, crops):
      clean overall. Longest near-empty 0.2 s; loop seam 2.37/255; mix -15.1 LUFS, true peak -1.7, ducked music -29.4
      LUFS (a touch loud: music -6.0 dB now); whole mix by medium.en: word for word but for spelling (Tanishk) and two
      soft ASR slips ('opened', 'The company's'; the line clips were exact). Fixes: loupe magnification 1.15 (text was
      garbled under the lens), LOOP = floor(dur*30)/30 (the video has 1217 frames), tag MOVE TITAN MORE THAN ->
      MATTER MORE THAN (it repeated the narration word for word).
- [x] final #2 (music -6 dB, loupe 1.15, MATTER MORE THAN): 35 frames + crops (scratch 154/fin2/sheet.jpg, crops2.png):
      clean; mix -15.1 LUFS, ducked music -30.9 LUFS.
- [x] final #3 (whooshes capped 0.12 near line starts, 0.16 under speech; the B3 headline silent), then sound only
      (no visual change, so the frames of final #3 were re-muxed with the new mix, as render.py does, and captions
      re-burned): score bells/bass kept 0.65 s clear of line starts; sfx room tone dropped (the score has its own hush;
      it masked the soft 'A' of line 12); no whoosh into line 12. Mix -15.0 LUFS, true peak -1.5 dBFS, ducked music
      -34.0 LUFS. Whole mix by medium.en beam 5: word for word except spelling (Tanishk, 90s) and 'The company's' for
      'A company's' (narration alone and a short mix cut both hear 'A'). Review of out/final_captions.mp4: 20 frames
      (scratch 154/fin4/sheet.jpg) + crops: clean. Longest near-empty 0.2 s; loop seam 2.38/255 (grain); nothing bright
      in the top 6 %; 1217 frames.
- [x] film_spec.py -> pipeline/specs/154_titan_jewellery_90_percent.json, output/154_titan_jewellery_90_percent.mp4
      (= out/final_captions.mp4, 70 MB), output/154_titan_jewellery_90_percent_thumb.png (1.36 MB, 810x1440; thumb_t 1.5
      = question + 90.4% + dial + both tags; thumb_cut 1.0: 0.655 left a hard seam at the top)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/154_titan_jewellery_90_percent/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
