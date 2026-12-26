# 139_jio_100m_170_days: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar business, currency INR). Airs Wed 6 Jan 2027 18:30 IST (Wed 6 Jan, 8:00 am ET).
Title (kept the working title, 46 chars): "How Did Jio Get 100 Million Users in 170 Days?". Related long film L013_dhirubhai later
(its title is not used; no life story of the founder here).

## Research (26 Dec 2026, scratch 139/dl, curl HTTP 200, PDFs read with pdftotext)
- All three leads confirmed: RIL media release 21 Feb 2017 (100 million in 170 days, "7 new members per second", Prime
  one-time Rs 99, Rs 303/month introductory, tariffs from 1 Apr 2017); Mukesh D. Ambani speech 21 Feb 2017 ("launched its
  services on Sept 5th", "nearly 7 customers ... every single second"); Fortune 28 Feb 2017 (page metadata 1 Mar 00:29 UTC:
  100 million in the first 170 days "by giving away free wireless service"; pay service from 303 rupees).
- Added (primary, RIL): release 1 Sep 2016 (Welcome Offer: data, voice, video, apps free to 31 Dec 2016), release 2 Sep 2016
  (services from 5 Sep 2016 in all 22 service areas), release 9 Oct 2016 (16 million in Sept 2016), speech 1 Dec 2016
  (50 million "in 83 days"; Happy New Year Offer free till 31 Mar 2017). Canonical URLs (the DownloadFiles links redirect).
- Computed (asserted in facts.py): 100,000,000 / (170 x 86,400) = 6.81 a second; 5 Sep 2016 .. 21 Feb 2017 = 170 days counting
  both ends; 118 Welcome-Offer days + 52 Happy-New-Year days = 170; calendar tiles add up to 170.
- Wording: "paid plans were set to begin" is said as "₹303 a month from April" (as announced); later promotions not covered.
  "Free was the price Reliance paid to buy a market" is the film's reading (fact_notes), backed by Fortune's words on screen.

## Look: THE TOWER IN THE MONSOON
A red-and-white banded steel lattice telecom tower at night in monsoon rain (tiled rain streaks, low clouds lit by a sodium
glow, warmer at the foot), red aviation beacons blinking, white sector antennas sending out signal rings; every cluster is a
white vitreous-enamel tower plate (red header band, navy border, stainless bolts, beaded rain, a work lamp). Each plate's lamp
flickers on as the story reaches it (the dive passes unlit plates). Type: Overpass Black/ExtraBold/Bold/SemiBold, Overpass Mono.
TRUE SCALE: the 7-a-second pace as user dots lighting at 6.81/s in real time beside a ticking station clock; THE 170 DAYS as 170
tiles (1 tile = 1 day, SEP 5 .. FEB 21); 100 SIM cards (1 SIM = 1 million) lit in three steps 16 / 50 / 100 at days 26 / 83 / 170.

## Script (13 lines, 122 spoken words, one take per line) -- script.json (scratch 139/make_script.py)
1 100 million users in 170 days. / 2 Reliance Jio signed up about 7 new users every second. / 3 On September 5, 2016, Jio
switched on its 4G network. / 4 Data, calls and apps were all free, under a Welcome Offer. / 5 In December, free was stretched
to March. / 6 February 21, 2017: Reliance said Jio passed 100 million. / 7 The same day came the bill: Jio Prime, ₹99 to join, /
8 then ₹303 a month from April. / 9 Free wasn't a gift. / 10 It was the price Reliance paid to buy a market, almost overnight. /
11 So when something is free, ask who is paying for it, / 12 and how they plan to earn it back. / 13 Because free is how you
get... (loops into 1)

## Layout (scene.py)
Columns XL/XR = -2300/+2300, rows R0..R3 = 0, 6300, 12600, 18900 (R0 = summit). A hook (XL,R0) -> B pace (XR,R0) -> dive down
the tower -> C launch (XL,R3) -> D 170 days (XL,R2) -> E Prime (XL,R1) -> F price (XR,R1) -> G lesson (XR,R2) -> wide over the top
two sections -> A = the frame-0 key (last 0.6 s held frame by frame, wobble cancelled, as 128-138). H (XR,R3) antennas (decor).

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 139/vtest, medium.en beam 5): Jio heard "Geo"/"GEO" (= jee-oh), rupees, 4G fine
- [x] voice (Chatterbox): first build 39.8 s; line 3 re-voiced (--only T03_launch) as "On September fifth..." because medium.en
      heard "J.O." for Jio there (now "Jio"); line 2 gap_after 0.7 (room for the dive). Final 39.90 s (speech ~35 s).
      small.en (audio/voice_check.json): 1.00 on 9 lines; lines 3/5/6/7 0.73-0.92 = formatting only ("4G", "21st, 2017", "GEO"/
      "Geo", "and December"). medium.en beam 5 (audio/medium_check.py -> voice_check_medium.json): 1.00 on 10 lines, 3 0.88 ("4G"),
      6 0.91 ("21, 2017", "$100 million"), 7 0.86 ("GEOPRIME"). Whole mix (medium.en): word for word (numbers as digits,
      Jio as "Gio"). split 0 flagged. words.json written. FROZEN.
- [x] fonts/ + LICENSES.txt (Overpass static instances, Overpass Mono; cond/hand via get_fonts)
- [x] make_board.py (sky, enamel, drops, rain), scene.py, probes (every line + every 1 s, 4 rounds), strips (dive, ending),
      edge check (scratch 139/tools/edgecheck.py) 0 issues at rest, glyph check none missing
- [x] make_score.py (D minor pad, bass pulse, signal pings running through the 170 days, thunder on the dive, monsoon rain),
      final_steps.sh (music -2.0 dB)
- [x] meta.json + credits.md (scratch 139/make_meta.py); description 2,721 bytes; translations es pt hi id de fr <= 60
- [x] final #1 reviewed (scratch 139/fin1a-b, crops1): fixed clock ticks running under line 3, ₹99 tag now swings in on 'Prime'
      with a placeholder (plate was empty 1.2 s), F tag earlier, JIO PRIME on 'bill', second tag no longer swings over the first.
- [x] final #2 (1197 frames, 39.9 s, 1080x1920): 24 frames of out/final_captions.mp4 (fin2a_s.png) + full-res crops (crops1.png
      top band / caption band, crops2.png small type): every number re-read against facts.py; type below 7 % at rest; caption
      band plain sky; near-empty scan: no run (lowest 4.6 mid-dive); loop seam mean 1.24/255, p99 5.0 (grain only).
      Mix -14.9 LUFS, ducked music stem -30.0 LUFS.
- [x] film_spec.py -> pipeline/specs/139_jio_100m_170_days.json, output/139_jio_100m_170_days.mp4 (99 MB),
      output/139_jio_100m_170_days_thumb.png (1.44 MB, 810x1440; thumb_t 0.1, thumb_cut 0.655 = the hook plate re-centred)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/139_jio_100m_170_days/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/139/
- Do NOT upload / schedule / commit.
