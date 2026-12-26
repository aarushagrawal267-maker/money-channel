# 132_new_coke_79_days: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, fonts/ not in git yet).

NEW topic (pillar case_study, USD). Airs Mon 4 Jan 2027 06:30 IST (Sun 3 Jan 8:00 pm ET). Working title "Why Did New
Coke Fail? Coca-Cola Gave Up After 79 Days". Buffett's Coca-Cola dividend Short (150) airs Sun 10 Jan: this one is the
1985 formula flop only, no dividends.

## Research (26 Dec 2026)
- Lead verified on the company page (The Coca-Cola Company, "New Coke: The Most Memorable Marketing Blunder Ever?",
  undated, accessed 26 Dec 2026): Apr 23, 1985; first formula change in 99 years; nearly 200,000 consumers in taste
  tests; share lead slipping 15 consecutive years (1985); 400 -> 1,500 hotline calls a day by June 1985; Jul 11, 1985
  return as Coca-Cola classic, 79 days; 31,600 calls in two days after the return announcement; "more than just a soft
  drink"; "What these tests didn't show ... was the bond". Cross-check: HISTORY.com (Apr 22, 2024, upd May 27, 2025):
  Apr 23, 1985, 99 years, Jul 11, 1985, 79 days.
- Changed from the lead: "sweeter" is NOT on the company page -> not said. "Most preferred it" -> "The new taste won"
  (= "a formula preferred in taste tests"). HISTORY.com's "up to 8,000 calls a day" / "40,000 letters" not used.

## Look: THE BOTTLING LINE AT NIGHT (side-on)
The dark back wall of a bottling hall at night (painted concrete, out-of-focus plant lights), stainless conveyors,
pipes and gauges, and backlit inspection panels with plain glass bottles of dark cola glowing amber in front of them
(no label, no logo; red crown cap = original formula, silver-blue = new). The 79 days = 79 bottles on four conveyor
tiers at frame 0 (a counting wave runs along them on "Seventy-nine days"); the hotline at true scale = 40 vs 150 crown
caps (1 cap = 10 calls). Fonts: Russo One (figures), Teko (headings), Mohave (labels), Share Tech Mono (plates),
Bebas Neue (captions). Not used before: no bottling / conveyor / crown cap world in films 077-131, L018-L029 (grepped
STATE.md + scene.py for bottling, conveyor, crown cap, bottle cap).

## Script (12 lines, 121 spoken words, one line per take) -- script.json (written by scratch 132/make_script.py)
1 79 days: that's how long Coca-Cola's original formula was gone in 1985. / 2 Its lead over its rival had slipped for 15
years. / 3 So it tested a new formula on nearly 200,000 consumers. / 4 The new taste won. / 5 On April 23, 1985, the
original was replaced. / 6 Hotline calls jumped from 400 a day to 1,500 by June. / 7 On July 11, the original came back
as Coca-Cola Classic. / 8 In the next two days, the hotline took 31,600 calls. / 9 The twist: losing it reminded people
how much they loved it. / 10 The lesson: a taste test measures a sip, not loyalty. / 11 Before you change what
customers love, know what they're really buying. / 12 Coca-Cola learned that in just... (loops into 1)

## Layout (scene.py)
Columns XL/XR = -2300/+2300, rows R0..R4 = 0, 6300, ... 25200. Down the left: A hook (R0) -> B share lead (R1) -> C taste
test (R2) -> D valves (R3) -> E hotline (R4); across to F Jul 11 (XR,R4); up the right: G 31,600 (R3) -> H twist (R2) -> I
lesson (R1) -> J QC tag (R0); wide over rows R0-R1 -> A = the frame-0 key (last 0.6 s held frame by frame, wobble
cancelled, as 128-131). The formula main (three pipes) runs down x = 0 between the columns.

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 132/vtest: medium.en beam 5 heard "Coca-Cola's", "nineteen eighty-five",
      "Coca-Cola Classic", "thirty-one thousand six hundred" right)
- [x] voice (Chatterbox, 26 Dec, first build, kept): 41.16 s. small.en (audio/voice_check.json): 1.00 on 10 lines, line 5
      0.92 ("April 23, 1985" digits), line 7 0.95 ("11th"). medium.en beam 5 (audio/medium_check.py ->
      audio/voice_check_medium.json): 1.00 on 10 lines, line 4 0.86 ("won" heard as its homophone "1"), line 5 0.92,
      line 7 0.95 (number formatting). split_takes flagged line 11 as fast (20.6 letters/s, one take per line, so not a
      bad cut); medium.en heard it word for word. Voice FROZEN. word_times.py -> audio/words.json
- [x] fonts/ + LICENSES.txt, make_board.py (hall, diffuser, brushed), scene.py; probes (3 rounds + every 1 s) + strips
      of the A->B, E->F, I->J and J->wide->A moves; edge check (scratch 132/tools/edgecheck.py): 0 issues at rest
- [x] make_score.py (D minor, 99 bpm, glass tinks, stop on "replaced", darker under the hotline, major from "came back",
      A7 back into Dm for the loop), final_steps.sh
- [x] meta.json, photos.json (no photo: Openverse 429 all session), credits.md (scratch 132/make_meta.py)
- [x] final #1 (324 s render + 65 s captions): 24 frames of out/final_captions.mp4 checked (scratch 132/fin1a-b.png) +
      full-res crops (crops_top.png: all type >= 7 % from the top at rest; crops_band.png: caption band plain wall,
      captions at ~79 %). Fixed after it: date labels added under 200,000 (TASTE TESTS BEFORE THE APR 23, 1985 CHANGE)
      and 31,600 (..., JUL 1985); the light panels click as they flicker on
- [x] final #2 (300 s render + 70 s captions; 41.03 s, 1080x1920, 1231 frames): 26 frames checked (scratch
      132/fin2a-b.png) + crops2.png; edge check 0 issues; placeholders until spoken, figures land whole; near-empty scan
      (4 fps, top 64 %): only one sample mid-whip (17.5 s); loop seam mean diff 1.15/255, p99 4 (grain); mix -14.9 LUFS,
      true peak -2.0 dBFS, ducked music -32.2 LUFS; whole mix medium.en word for word (small.en heard "So" as "though")
- [x] film_spec.py -> pipeline/specs/132_new_coke_79_days.json, output/132_new_coke_79_days.mp4 (93 MB),
      output/132_new_coke_79_days_thumb.png (1.44 MB, 810x1440; thumb_t 0.1, thumb_cut 1.0; 0.67 compared (scratch
      132/thumbs.png): it re-centres the hook but shows a texture seam above it, so 1.0; read at 270x480)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/132_new_coke_79_days/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/132/
- Do NOT upload / schedule / commit.
