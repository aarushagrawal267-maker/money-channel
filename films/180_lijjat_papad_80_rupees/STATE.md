# 180_lijjat_papad_80_rupees: FINISHED (29 Dec 2026)

NEW topic (pillar founder, currency INR). Airs Wed 20 Jan 2027 22:30 IST (Wed 20 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief180.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/180/.
Not uploaded, not scheduled, not committed.
Title: "Lijjat Papad Started With ₹80. Seven Women Built It" (51 characters; the working title).
Length 42.2 s (final_captions.mp4, 1267 frames), 117 spoken words, 12 lines.

## Look: THE DRYING COTS
An old Mumbai red-oxide cement floor seen from straight above in late warm sun (slanted pools of light, no window
bars), charpais (string cots: sheesham rails, jute weave) holding white muslin sheets of sun-dried papads, a wooden
rolling board and pin, papad packets of thin paper tied with cotton string; every word POURED in white rice flour
(grain, powder halo, a puff when a figure lands), the accent in turmeric, labels on the cloth in laundry-mark indigo.
TRUE SCALE: 1 papad = 1 woman: line 9 starts on the seven founders' papads and rises over 15 charpais of 75 x 40 =
45,000 papads (AFP, 2021), the papads spreading out from the seven. No photo (Openverse answered 429), no logo.

## Research (29 Dec 2026): facts.py docstring
- lijjat.com: 509 Bandwidth Limit Exceeded on every page; Wayback refuses this machine; Business Insider India does
  not resolve. Facts from WIPO (24 Jul 2013), AFP via Gulf News (15 Apr 2021), Al Jazeera (1 Oct 2013), Financial
  Express (8 Sep 2023), The Better India (14 Jul 2020), PIB release 1692337 (25 Jan 2021; the Padma Shri, primary).
- Rs 1,600 crore: REPORTED for 2019 only (FE citing Livemint; TBI citing Femina); YourStory (the lead) is an "AI Gen"
  page with no year. 45,000: AFP's own 2021 report (replaces the lead's second-hand 2019 figure). Popat's death not
  used. Also on screen: just over Rs 6,000 first-year sales (AFP), no donations (FE, Al Jazeera), the president's
  words to AFP, the salt / whole lot destroyed rule (Al Jazeera 2013, WIPO).

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (117 words, 12 lines, 5 takes); beats lint 0
- [x] voice v1 (Chatterbox) 40.0 s: 'papad' heard as 'Pop-Odd' -> respelled 'pah-pud' in spoken (lines 1, 3, 6), line 9
      re-worded so the number comes last ('By 2021, the seven had grown to 45,000 women.'); voice v2 (all takes):
      42.35 s, small.en (audio/voice_check.json): 1 0.78, 6 0.86, 10 0.90, rest 0.96-1.00 (only the respellings and
      the name differ); medium.en beam 5 (audio/voice_check_medium.json): 1 0.78 'Lijat Paap[ud]', 3 0.83 'paw pud',
      6 0.86 'pawpods', 8 0.88 '1,600 crores rupees', 10 0.90 'Jaswantibin Popat', rest 1.00; every number heard right
      (80, 1959, 15, 4, 6,000, 1,600, 2021, 45,000) -> VOICE FROZEN; word_times.py -> audio/words.json
- [x] fonts (Baloo 2 instances 800/700/600, Kalam Bold; fonts/LICENSES.txt), make_board.py, scene.py, make_score.py,
      make_meta.py, final_steps.sh
- [x] probes p1-p3 + strips of every move (scratch 180/): fixed 4 PACKETS off-centre, line-6 frame cutting EVERY
      MEMBER at the top (D5 rows fade at L(6)), the lot of papads muddled (4 x 3, smaller wedges), field papads low
      contrast (deeper gold on whiter muslin, smaller discs), the field heading small (2400), the rolling pin resting
      on the quote (now upright beside the board), the spread circle visible at the start of line 9 (cots all there,
      only the papads spread out from the seven), the dive into H landing 2021 in motion blur
- [x] final #1: crashed once (skia: a fully clear tint colour gives no colour filter -> None; fixed in draw_papad;
      every frame scanned at 270 px with 3 sub-frames: 0 errors); 27 frames (scratch 180/fin1_a/b.jpg), crops
      (crops1.jpg), noise_scan 0/168. Found: far field dots faint (deeper papad colour), NO DONATIONS box near the margins
- [x] final #2 (1267 frames): 29 frames (fin2_a/b.jpg) clean; noise_scan 0/168; mix -15.0 LUFS, music stem -32.7 LUFS;
      loop seam 2.83/255 mean (grain only); edge audit (scratch 180/tools/edges.py) 0 issues; every figure from facts.py,
      each lands on/after its word (dashed flour blanks before)
- [x] thumbnail: thumb_t 1.2, thumb_cut 0.665 (hook re-centred; soft dark fade top and bottom); 810x1440, 1.42 MB
- [x] film_spec.py -> pipeline/specs/180_lijjat_papad_80_rupees.json, output/180_lijjat_papad_80_rupees.mp4 (92.6 MB),
      output/180_lijjat_papad_80_rupees_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/180_lijjat_papad_80_rupees/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.2 0.665 and tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav (24-bit,
round-trip asserted). audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit audio/takes,
audio/*.json, narration and fonts/ so the frozen voice survives.
Check: Rs 1,600 crore is second-hand (no filing could be opened); lijjat.com was down (509) so its own pages were
not read. 'papad' is respelled 'pah-pud' in spoken; Whisper hears 'Lijat Paapud' / 'paw pud' (worth one listen).
