# 165_rent_to_own_tv: FINISHED (28 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Fri 15 Jan 2027 18:30 IST (Fri 15 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief165.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/165/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Is Rent-to-Own Worth It? A $300 TV for $832" (43 characters, the working title).

## Look: THE COUCH IN TV LIGHT
A wide-wale rust corduroy sofa seen from above at night, lit by the cold blue flicker of a generic 19-inch CRT TV lying
on the cushions (VCR-blue screen carrying the question), a manila $300 swing tag tied to its knob. Fluorescent store
cards in black marker (TAKE IT HOME TODAY! / NO CREDIT CHECK! / $16 A WEEK), a CRS citation card, a tear-off pad that
deals 52 canary weekly payment slips into a 4 x 13 grid (TRUE SCALE: the $300 price is used up after 18.75 slips, red
marker line through slip 19; the other slips blush red = +$532; the blue run of 19 slips = saving $16 a week), a white
254% rate card, three $300 tags under a red $832 ribbon (2.8x), a white lease card. Fonts: Bowlby One (fig), Saira
Condensed Bold (lab), Saira Semi Condensed Medium (note), Kalam Bold (mark), Courier Prime Bold (mono).

## Research (27 Dec 2026) -- details and quotes in facts.py
- CRS RS21467 (updated 18 Apr 2007): 19-inch TV, $300 retail, $16 x 52 = $832, about 254% APR. CONFIRMED (example from
  12 Jul 2001 House testimony). APR re-computed 254.1%.
- FTC prepared statement 26 Jul 2011: "two to three times higher than retail prices". CONFIRMED (ftc.gov PDF 404;
  read on financialservices.house.gov/UploadedFiles/072611harwood.pdf).
- Consumer Reports 22 Jun 2011: up to 311% (laptop $612 -> $1,872). CONFIRMED; description only.
- 70% purchase rate: disputed in the same FTC statement (industry data < 40%): DROPPED.

## Progress
- [x] research, facts.py, make_script.py -> script.json (121 words, 13 lines, 4 takes)
- [x] voice test (scratch 165/voicetest): numbers, "Congressional Research Service", "F T C" all heard right
- [x] voice (Chatterbox, 36.45 s): small.en all 1.00 except line 8 0.86 (heard "FTC" for spoken "F T C": a tokenising
      difference, the words are right); medium.en beam 5 (audio/voice_check_medium.json): the same (all 1.00, line 8
      0.86 for the same reason). Every number heard right ($832, $300, $16, 52, 254%, $532, 19). Gaps widened once
      (KEEP_TAKES=1) to 36.5 s. VOICE FROZEN. words.json written.
- [x] fonts: Bowlby One (fig), Saira Condensed Bold (lab), Saira Semi Condensed Medium (note), Kalam Bold (mark),
      Courier Prime Bold (mono); make_board.py (cord, paper, shadows)
- [x] scene.py (THE COUCH IN TV LIGHT), probes p1-p3 + strips1 (scratch 165/): hook text fades when the camera leaves
      (back for the loop), B1 source fades after line 3, column C moved to x 5600 (was visible at the right edge of
      the wide grid shots), tear-off pad added for line 4 (slips fly off it), line 6 pulls back to the whole grid,
      tag text fitted, paper grain multiplied once (no tile seams), TV glow toned down
- [x] make_score.py (FM electric piano, A minor, 80 bpm; hum + static; paper flicks; a swell under 254%), final_steps.sh
- [x] meta.json (make_meta.py), credits.md, fonts/LICENSES.txt, photos.json (no photos)
- [x] final #1 (36.4 s, render ~4 min + captions 63 s; mix -15.0 LUFS, music stem -35.4 LUFS): 27 frames (scratch
      165/fin1_a.jpg, fin1_b.jpg). Found: line 4 opened on a blank card over empty cloth for 2.3 s; line 8 opened
      nearly empty for 1.3 s; the $16 card cut at the top edge in line 6; the TV flicker not at its frame-0 phase on the
      last frame (seam 3.9/255). Fixed: CRS citation card on 'Congressional' (the $16 card slaps over it on 'sixteen'),
      the pad lands at once with a blank amount that prints on 'sixteen'; the three $300 tags land as line 8 starts; the
      $16 card and its source fade after line 5; the flicker's period ends where the final hold starts (held there);
      'PRICE USUALLY INCLUDES DELIVERY AND REPAIRS' (CRS wording)
- [x] final #2: 28 frames (scratch 165/fin2_a.jpg, fin2_b.jpg) + crops (crops_fin2.jpg): clean except the $16 card
      still cut at the top edge during line 5 -> it now fades as line 5 starts. Loop seam 3.8/255 mean, 0.66 after a
      6 px blur (grain only). Audit of every on-screen figure (scratch 165/tools/audit.py): 19-INCH, $300, $832, $16,
      52, 254%, 2-3x, 2.8x, +$532, 19 WEEKS, 19 x $16 = $304, $16.00, WK 01-52, 2001, 2007, 18 APR 2007, 26 JUL 2011.
- [x] thumbnail: thumb_t 0.0 (the hook frame), thumb_cut 0.66 (recentred; no visible seam; 1.0 left the hook high
      over a dark third: scratch 165/thumbs.jpg)
- [x] final #3 (1093 frames, 36.43 s; render 263 s + captions 59 s): 17 frames (scratch 165/fin3_a.jpg): clean.
      Mix -15.0 LUFS, peak -1.4 dBFS, music stem -35.4 LUFS. Loop seam 3.8/255 mean, 0.66 after a 6 px blur (grain).
- [x] film_spec.py -> pipeline/specs/165_rent_to_own_tv.json, output/165_rent_to_own_tv.mp4 (= out/final_captions.mp4,
      92 MB), output/165_rent_to_own_tv_thumb.png (1.64 MB, 810x1440; thumb_t 0.0, thumb_cut 0.66)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/165_rent_to_own_tv/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: the TV example's prices are from 2001 testimony (CRS report updated 2007); labelled 2001 EXAMPLE on screen and
in the description. The ftc.gov PDF from the lead answers 404; the same FTC statement was read on the House committee's
site. The 70% purchase-rate claim is left out (disputed: FTC 2000 survey 70% of items vs industry data under 40%).
