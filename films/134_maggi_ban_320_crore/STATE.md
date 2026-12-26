# 134_maggi_ban_320_crore: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, fonts/ not in git yet).

NEW topic (pillar case_study, INR). Airs Mon 4 Jan 2027 22:30 IST (12:00 pm ET). Working title "Why Was Maggi Banned?
Nestlé Burned ₹320 Crore of It".

## Research (26 Dec 2026)
- business-standard.com, nestle.in, deccanherald.com, moneylife.in, qz.com: 403 to WebFetch here -> read through
  domain-restricted web search (standard); every figure also confirmed on a page that opened directly (FoodNavigator
  16 Jun 2015: Rs 320 cr = 210 market + 110 factories/DCs, "insisted they are safe"; Swissinfo 16 Jun 2015: burned in
  incinerators of cement factories, 27,420 t, five facilities; Al Jazeera 5 Jun 2015: FSSAI "unsafe and hazardous",
  Nestlé "completely safe"; Al Jazeera 13 Aug 2015 + Legally India: court called the ban "arbitrary", three labs;
  Down To Earth 14 Aug 2015: set aside, June 5 ban, 2.5 ppm; Reuters/Yahoo 16 Oct 2015 + Swissinfo 4 Nov 2015: all 90
  samples cleared, Jaipur/Mohali/Hyderabad; domain-b 19 Apr 2016: relaunched 9 Nov; Retail4Growth 20 Apr 2016: 51% by
  Mar 2016 (Nielsen); siliconindia 18 Apr 2016: 77% a year earlier).
- Leads: all five confirmed. Changed: Down To Earth does not use "arbitrary" (Al Jazeera and Legally India do); "three
  labs" from Al Jazeera / Legally India / Swissinfo. Added: 42% Jan 2016 (BS 22 Feb 2016), 90 samples cleared, 9 Nov
  relaunch, 27,420 t / 5 plants.

## Look: THE KIRANA LANE AT NIGHT (and the kiln)
A row of Indian corner shops after closing, seen straight on: corrugated steel rolling shutters in faded enamel (maroon,
blue, grey, green, ochre) between steel guides under bare tube lights, on a lime-washed lane wall; one bay open on a
steel shelf of 100 plain pillow packs (1 PACK = 1% OF THE MARKET: 77 turmeric-yellow = Maggi, no logo), which fall off
when the regulator's order comes and the shutter slams down; FSSAI's order and Nestlé's statement (recreations) pasted
on it side by side; 32 recalled cartons (1 CARTON = ₹10 CRORE: 21 + 11) that ride a chute into a cement plant's
white-hot furnace; the court's page on the next shutter; three sample bags ticked CLEARED; the same shutter rolls up on
the same shelf, now full of rivals' packs, and 42 then 51 turn yellow; the shopkeeper's red bahi-khata ledger (TRUST,
HABIT). Frame 0: ₹320 CRORE over a burning heap of cartons in front of a scorched shutter. Fonts: Rozha One (figures),
Saira Extra Condensed ExtraBold (headings), Hind Bold (labels), Special Elite (notices), Kalam Bold (ledger), Bebas Neue
(captions). Not used before (grepped films/*/STATE.md, scene.py, make_board.py: no kirana / shutter / kiln / furnace).

## Script (14 lines, 124 spoken words with FSSAI as one word, one take per line) -- script.json (scratch 134/make_script.py)
1 ₹320 crore of Maggi noodles, burned. / 2 Why? And how did it win back half the market? / 3 It once held 77% of India's
instant noodle market. / 4 In June 2015, regulator FSSAI ordered it off the shelves. / 5 It cited lab tests showing too
much lead. / 6 Nestlé said Maggi was safe. / 7 Still, it destroyed about ₹320 crore of stock. / 8 It was burned as fuel
in cement plants. / 9 In August, the Bombay High Court set the ban aside as arbitrary. / 10 Fresh tests at three labs
cleared it. / 11 Maggi returned in November. / 12 By January, 42%. By March, 51%. / 13 The lesson: trust and habit are a
brand's real balance sheet. / 14 Protect them before a crisis. Nestlé had to rebuild them after... (loops into 1)

## Layout (scene.py)
Columns XL/XR = -2300/+2300, rows R0..R3 = 0, 6300, 12600, 18900; each cluster is one shop bay (3500 wide). Left column
down: A hook/fire (R0) -> B shop shelf (R1, lines 3-6) -> C cartons (R2) -> D furnace (R3); E court (XR,R3) -> F labs
(XR,R2) -> back to B (lines 11-12) -> G ledger (XR,R1); H (XR,R0) a shut bay (decor). Wide over rows R0-R1 -> A = the
frame-0 key (last 0.6 s held frame by frame, wobble cancelled, as 128-133).

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 134/vtest): "Maggi" heard "maki" -> spoken respelled "Maggie" (heard "Maggi");
      FSSAI as "F S S A I" heard "FSSAI"; "crore" once heard "core" (seed-dependent)
- [x] voice (Chatterbox, 26 Dec, first build, kept): 42.13 s (speech 36.80 s + pauses). small.en (audio/voice_check.json):
      1.00 on 10 lines, line 10 0.91 ("3Labs"), lines 1/4/6 0.80-0.83 = spelling only ("Maggie"->"Maggi", "F S S A I"->
      "FSSA I", "Nestlé"->"Nestle": the checker drops the é). medium.en beam 5 (audio/medium_check.py ->
      audio/voice_check_medium.json): every word heard right on all 14 lines (same three spelling-only scores).
      split_takes: 0 flagged. Voice FROZEN. word_times.py -> audio/words.json
- [x] fonts/ + LICENSES.txt, make_board.py (shutters x5, plaster, firebrick, kraft, paper, cloth, wood, packs x4), scene.py
- [x] probes (4 rounds, one per line + every 1 s) + strips of every move; edge check (scratch 134/tools/edgecheck.py) 0
      issues at rest; glyph check: none missing. Fixed: flames were a glow band (now gradient tongues + flares), cartons
      hidden behind the shutter (z), inside labels drawn over the closed shutter (z), L6 frame cut the FSSAI paper (full
      frame now), court push-in cut the page top (dropped), dead hold in L4 (tube light stutters, packs shiver)
- [x] make_score.py (drone, tabla-like pulse, santoor-like plucks, fire, shutter rattle), final_steps.sh
- [x] meta.json, credits.md (scratch 134/make_meta.py), photos.json (no photos; 3 recreations listed)
- [x] final #1 (516 s render + 89 s captions; 1261 frames, 42.03 s): 24 frames of out/final_captions.mp4 (scratch
      134/fin1a-b.png) + full-res crops (crops1.png: all type below 7 % at rest, caption band plain wall); near-empty scan:
      no run (lowest samples mid-whip); mix -15.0 LUFS, ducked music -34.1 LUFS (too low: music +2 dB for #2); loop seam
      p99 25 (the flames moved on) -> flame/flicker frequencies now whole cycles over the delivered 1261 frames (LOOP in
      scene.py; probe 0 vs 42.0: p99 4 = grain). Also fixed after it: the bags' CLEARED word (dark green on green),
      FACTORIES & DEPOTS too small (two lines, 175), carton seams.
- [x] final #2 (render + captions; 1261 frames, 42.03 s, 1080x1920): 26 frames of out/final_captions.mp4 (scratch
      134/fin2a-b.png) + full-res crops (crops2.png: all type below 7 % at rest, caption band plain wall); edge check 0
      issues; glyph check none missing; near-empty scan: no run; loop seam mean 0.75/255, p99 5 (grain only).
      Whole-mix medium.en first heard "FSFAI" on line 4: the falling packs' drop cue sat on the spelled letters -> moved to
      when they land (12.25 s), and the tabla pulse now stops at the tube-light stutter (9.64 s); new mix remuxed into
      out/final.mp4 and out/final_captions.mp4 (video untouched): whole mix medium.en word for word (only number
      formatting / Maggie->Maggi / Nestlé accent). Mix -15.0 LUFS, true peak -1.6 dBFS, ducked music -32.4 LUFS.
- [x] film_spec.py -> pipeline/specs/134_maggi_ban_320_crore.json, output/134_maggi_ban_320_crore.mp4 (114 MB),
      output/134_maggi_ban_320_crore_thumb.png (1.56 MB, 810x1440; thumb_t 0.1, thumb_cut 1.0 = the hook frame as is:
      WHY WAS MAGGI BANNED? / ₹320 CRORE over the burning cartons; no 'lead' in it). Description 4,519 bytes.
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept
- After the final: PACK_KEY_TXT / PLAN_DATE_TXT moved into facts.py (same strings as rendered; no re-render needed).

To rebuild sound + film: films/134_maggi_ban_320_crore/final_steps.sh, then tools/film_spec.py. No shared tool changed.
Note: scene.py LOOP = (round(dur*30) - 3) / 30 because the AAC mux (-shortest) delivers 1261 of 1264 frames; if the voice
changes, check the delivered frame count and the loop seam (scratch 134/tools/seam.py).
- Photos: none. assets/photos has nothing on Maggi / noodles / kilns; Openverse search ("Maggi noodles") hung >60 s
  (killed), so the world is built without a photo.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/134/
- Do NOT upload / schedule / commit.
