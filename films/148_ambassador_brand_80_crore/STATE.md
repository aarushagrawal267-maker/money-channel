# 148_ambassador_brand_80_crore: FINISHED (26 Dec 2026)

NEW topic (pillar case_study, currency INR). Airs Sat 9 Jan 2027 18:30 IST (Sat 9 Jan, 8:00 am ET).
Title: "Why Did the Ambassador Fail? Its Name Sold for ₹80 Crore" (56 chars; the working title). No related long film.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

## Research (26 Dec 2026; pages + PDFs in scratch 148/dl; BSE PDFs and news pages with curl, HTTP 200)
- HM Annual Report 2016-17 (BSE, Directors' Report 29 May 2017): agreement with Peugeot S.A. 10 Feb 2017, Ambassador
  brand incl. trademarks + related rights, ₹80 crore (note 44: ₹8,000 lakh); suspension of work at Uttarpara from 24 May
  2014 (low productivity, growing indiscipline, shortage of funds, lack of demand). CONFIRMED.
- HM AR 2017-18 (filed 27 Sep 2018): nearly ₹80 crore received (₹7,897 lakh net of ₹103 lakh exchange loss), debts cut,
  no secured bank loans on 31 Mar 2018.
- HM AR six months to 31 Mar 2014 (notice 22 Aug 2014): taxis/institutional/commercial buyers; competition from mid-size
  cars and utility vehicles; high cost of production made it uncompetitive.
- Business Standard 11 Feb 2017 (₹80 crore, dues of employees, lenders and others) and editorial 31 May 2014 (peak 24,000
  a year; led until the Maruti 800 arrived in the 1980s; licence raj blocked imports of cars and technology).
- Autocar India 25 May 2014 + CarTrade 26 May 2014: 2,214 sold in 2013-14 (3,471 in 2012-13). CarDekho 6 Jun 2014:
  1980s ~24,000; "only 2,200 units in the last fiscal". The lead's "20,000" was not found: dropped. Start year not stated.
- Photos: Openverse answered 429; nothing suitable in assets/photos: built without photos.

## Script (13 lines, 122 spoken words, 41.0 s): scratch 148/make_script.py -> script.json; beats 0 warnings
1 ₹80 crore: what Peugeot paid, in 2017, for the Ambassador's name. / 2 Not the cars. Just the name. / 3 For decades, it
was India's official car and taxi. / 4 At its peak: about 24,000 a year. / 5 Licence rules kept foreign cars out. It
barely changed. / 6 In the '80s, the Maruti 800 arrived. / 7 Then mid-size cars and SUVs. It was too costly to make. /
8 Its last full year: just 2,214 sold. / 9 May 2014: the plant stopped, short of buyers and cash. / 10 Its name went to
Peugeot, to clear its dues to workers and lenders. / 11 A protected market is not a moat. / 12 When rivals arrive, the
product must win on its own. / 13 So, why did the Ambassador fail? (loops into 1)

## Look: THE LAST AMBASSADORS UNDER A GARAGE BULB
The bodywork of the last cars seen from above, never washed since the plant stopped: taxi-yellow and white panels under
road dust and soot with rain runs, rubber seams, dulled chrome; every word and figure wiped into the grime with a finger
(clean paint shows through), red grease-pencil marks; the car's parts tell the story: a chrome nameplate (unbolted
letter by letter in line 10), a red beacon dome, a taxi roof sign, a paper (recreation) under a wiper blade, a manila
tag, an enamel LICENCE RAJ plate on a chrome rail fence. TRUE SCALE: 24,000 wiped dots (200 x 120, one per car in a peak
year); in line 8 the grime runs back until 2,214 stay clean (one per car sold in 2013-14).

## Progress
- [x] facts.py (asserts), script.json, beats (0 warnings), voice test (scratch 148/vtest, medium.en)
- [x] voice: line 7 heard "costs" -> "It was too costly to make"; line 10: medium.en heard "Pojo" for Peugeot in two
      chatterbox_film.py takes, so line 10 of takes/T04_fall.wav is SPLICED from a verified generation (scratch
      148/vtest/w0.wav, seed 11, heard right by small.en and medium.en) after line 9 + 0.65 s. NOTE: re-voicing T04_fall
      with chatterbox_film.py brings the misheard version back. voice_check.json (small.en): 1.00 x10, 5 0.89
      ("license" spelling), 6 0.91 ("80s"), 7 0.91 ("midsize"); voice_check_medium.json: same, 10 1.00. VOICE FROZEN.
- [x] fonts/ + LICENSES.txt; make_board.py (grime, wipe, speck); scene.py; probes of every line; strips of the moves;
      scratch 148/tools/check.py: 0 issues at rests
- [x] make_score.py, final_steps.sh, meta.json + credits.md (scratch 148/make_meta.py)
- [x] final #1 (scratch 148/fin1): grime tile offset used hash() (salted per process) -> grime jumped between render
      chunks, loop seam 6.6/255 -> stable per-panel offsets; tiles overlapped 0.5 px and drew faint seam lines on the
      alpha grime -> edge to edge, antialiasing off
- [x] final #2 (scratch 148/fin2): loop seam 1.89/255, chunk joins clean; line 12 kept the rival cars until the lesson
- [x] final #3 (1230 frames, 41.0 s, render ~10 min + captions 87 s): 30 frames + crops (scratch 148/fin3): clean;
      longest near-empty 0.57 s; loop seam 1.89/255 (grain). Whole-file medium.en: a wipe sound on "what" and on "a year"
      gave "but" / "the year" -> texture sounds capped at 0.035 under spoken words (words.json), the line-4 string run
      moved after the line; sfx/score/mix rebuilt and remuxed (video copied): now word for word apart from number
      formatting. Mix -14.9 LUFS, peak -1.6 dBTP; ducked music -30.6 LUFS.
- [x] film_spec.py -> pipeline/specs/148_ambassador_brand_80_crore.json, output/148_ambassador_brand_80_crore.mp4 (98 MB
      = captioned final), output/148_ambassador_brand_80_crore_thumb.png (1.76 MB, 810x1440; thumb_t 1.6 = hook at rest,
      thumb_cut 0.66: hook re-centred, reads better on a phone than 1.0, which left the bottom third empty)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/148_ambassador_brand_80_crore/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
Scratch: /tmp/claude-0/s/304593061043/scratchpad/148/ (make_script.py, make_meta.py, tools/, dl/, vtest/, fin1-3/)
