# 142_dyson_5127_prototypes: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar founder, currency USD). Airs Thu 7 Jan 2027 18:30 IST (Thu 7 Jan, 8:00 am ET).
Title (working title kept, 55 chars): "How Did Dyson Start? 5,127 Prototypes Before One Worked".

## Research (26 Dec 2026, scratch 142/dl, curl HTTP 200 unless noted)
- 5,127 prototypes: dyson.com "Only a Dyson works like a Dyson" (lead, CONFIRMED) + dyson.com/james-dyson + James Dyson
  Foundation + Dyson in the Globe and Mail (11 Aug 2014). 5,126 failed: dyson.com/james-dyson.
- Gizmodo lead (10 Apr 2011, curl 403, read with WebFetch): commentary on Dyson's Wired column, NOT an interview, and it
  does not contain 5,126 -> 5,126 sourced to dyson.com/james-dyson instead.
- 1979, clogged bag, sawmill, cardboard + gaffer tape: Dyson careers timeline, JDF, Fortune 9 Sep 2017 (Dyson's account).
- "British manufacturers didn't take it" -> "big vacuum makers said no" (dyson.com: "rejected by all major vacuum
  manufacturers"; bag market "over $500m in Europe alone at the time"). Not mentioned: a small UK licence (Kleeneze
  Rotork Cyclon 1983-84, 550 made, Dyson "Invention: A Life" ch. 5).
- 1986 licence to Apex, Japan, G-Force: Fortune 2017 (Dyson) + V&A M.64:1 to 5-1993 ("G-force, 1986 ... APEX, Japan").
  Dyson's careers timeline heads its G-Force entry "1983" (noted in fact_notes).
- Price: Fortune 2017 "a quarter-million yen each, nearly $2,000 at the time" (lead said "about $2,000").
- DC01 1993: dyson.com/james-dyson; careers "first DC01 ... 1 July 1993"; Design Museum: G-Force "in 1993 funded his
  production of the DC01"; Fortune: also a 1993 Lloyds bank loan for tooling -> "helped fund", "+ A BANK LOAN" on screen.
- 14 years = 1993 - 1979 (asserted); Dyson writes "15 years" (Globe 2014) - in description notes.
- "Shed from 1979 to 1984": end year not confirmed (Dyson pages say four or five years) -> only FROM 1979 shown; "shed"
  not said.

## Progress
- [x] facts.py (asserts), script.json (scratch 142/make_script.py + fact_notes.json), beats lint 0 warnings
- [x] pronunciation test (scratch 142/vtest, medium.en beam 5): numbers, G-Force, 1993 fine; "bagless" heard
      "backless" -> line 1 re-worded without it
- [x] voice (Chatterbox): first build 43.7 s; line 8 re-voiced (--only T08_price) "Each one sold for..." because medium.en
      heard "It's sold"; final 43.98 s. small.en (audio/voice_check.json, merged): 1.00 on 9 lines, 3 0.96 ("sawmill"),
      6 0.91 ("maker"), 11 0.95 ("a big bet"). medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 10 lines,
      3 0.96 ("sawmill"), 11 0.95 ("a big bet"). words.json written. FROZEN.
- [x] fonts/ + LICENSES.txt (Permanent Marker, Knewave, Kalam Bold, Barlow Condensed; cond/hand via get_fonts)
- [x] make_board.py (wall, kraft, tape, grime), scene.py, probes (every line, 4 rounds), strips (A->B, C->D whip, wide ->
      A), edge check (scratch 142/tools/edgecheck.py) 0 issues
- [x] make_score.py (E minor workshop groove), final_steps.sh (music -3 dB), meta.json + credits.md (scratch
      142/make_meta.py)
- [x] final #1 (1319 frames, 43.97 s, 1080x1920; render 473 s + captions 89 s): 26 frames (scratch 142/fin1a-c.png),
      crops1.png (top band / caption band), crops2.png (small type). Fixes: 50-bag grid overlapped OVER $500M; price-tag
      grime under NEARLY $2,000; the whole-mix check heard 'no bad' (a whoosh and a marker scrape on 'bag').
- [x] final #2 (render 487 s + captions 89 s): 26 frames (fin2a.png, fin2b.png), crops3.png (top/caption bands), crops4.png
      (small type). Every number re-read against facts.py. Type below 7 % at rest (edge check 0 issues); caption band plain
      wall; near-empty scan: no run (lowest 6.15 mid-move at 19.75 s); loop seam mean 1.02/255, p99 4.0 (grain only);
      glyph check none missing. Whooshes now kept off line-final words (scene.py), cues/sfx/mix rebuilt and the audio
      remuxed into out/final.mp4 + out/final_captions.mp4 (video stream copied, 1319 frames unchanged). Mix -15.0 LUFS,
      ducked music stem -31.8 LUFS; whole mix (medium.en beam 5) word for word except "sawmill's" heard "sawmill".
- [x] film_spec.py -> pipeline/specs/142_dyson_5127_prototypes.json, output/142_dyson_5127_prototypes.mp4 (108 MB, = the
      captioned final), output/142_dyson_5127_prototypes_thumb.png (1.56 MB, 810x1440; thumb_t 1.0 = the hook sheet at
      rest, thumb_cut 1.0: 0.655 showed a dark seam band top and bottom)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

## Script (12 lines, 122 spoken words, one take per line)
1 5,127 prototypes. That's what James Dyson's vacuum took. / 2 In 1979, dust kept clogging his vacuum bag. / 3 A sawmill's
cyclone gave him the idea: spin the dust out, no bag. / 4 His first one was cardboard and tape. / 5 Then came prototype
after prototype. 5,126 failed. / 6 Big vacuum makers said no. Bags were worth over $500 million in Europe. / 7 In 1986, a
small Japanese firm licensed it: the G-Force. / 8 Each one sold for nearly $2,000. / 9 That money helped fund his own
machine in 1993. / 10 14 years, from cardboard to store shelves. / 11 Lesson: fail small and cheap. Let a license help
fund the big bet. / 12 So when a test fails, remember: (loops into 1)

To rebuild sound + film: films/142_dyson_5127_prototypes/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Look: THE CARDBOARD SHED
A tinkerer's shed at night: six sheets of kraft corrugated cardboard gaffer-taped in two columns to a dark corrugated-iron
wall (worn green-grey paint, rust streaks) under one caged work lamp. Everything is lettered and drawn on the cardboard
in black marker, red marker and white paint pen, with masking-tape labels for the years; Permanent Marker, Knewave,
Kalam, Barlow Condensed. TRUE SCALE: the prototype log, 1 marker box = 1 prototype (5,127 boxes, 5,126 struck in red,
the last ringed green), full under the hook and drawn box by box in line 5; 50 drawn bags = Europe's $500M bag market.

## Layout (scene.py)
Columns XL/XR = -2300/+2300; sheets 3400 x 5250, rows R0/R1/R2 = 0/6750/13500. A hook (XL,R0) -> B bag/cyclone (XL,R1)
-> C cardboard/log (XL,R2) -> whip -> D no/bags (XR,R2) -> E G-Force/DC01 (XR,R1) -> F years/lesson (XR,R0) -> wide ->
A = the frame-0 key (last 0.6 s held frame by frame, wobble cancelled, as 128-141). C's top half fades out while the log
is drawn (line 5) and returns for the wide shot.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/142/
- Do NOT upload / schedule / commit.
