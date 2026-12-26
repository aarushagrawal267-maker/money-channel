# 140_subscriptions_86_vs_219: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar financing_traps, currency USD). Airs Wed 6 Jan 2027 22:30 IST (Wed 6 Jan, 12:00 pm ET).
Title (working title kept): "Subscription Trap: You Guess $86, the Average Is $219".

## Research (26 Dec 2026, scratch 140/dl, curl HTTP 200)
- C+R Research "Subscription Service Statistics and Costs" (published 18 May 2022, page updated 26 Jul 2024) confirms:
  $86 guess (10 seconds), $219 itemised, $133 gap, 72% all on auto-pay, 42% stopped using but still paying, 1,000
  consumers, 22 Apr - 2 May 2022. CNBC 2 Jun 2022 (NBC4 syndication) confirms 86/219/133/1,000.
- Business Insider India lead: host unreachable from this machine; its figures are on C+R's page (cited instead).
- Lead wording changed: "US adults" -> "consumers/people" (C+R says "across the country"); categories -> C+R's own
  (streaming, apparel, cosmetics, food, other).

## Progress
- [x] facts.py (asserts), script.json (scratch 140/make_script.py), beats lint 0 warnings
- [x] pronunciation test (scratch 140/vtest, medium.en beam 5): all numbers and "autopay" heard right
- [x] voice (Chatterbox, first build, 41.52 s, speech 35.6 s): small.en 1.00 on all 13 lines; medium.en beam 5
      (audio/medium_check.py -> voice_check_medium.json) 1.00 on all 13; split 0 flagged; words.json written. FROZEN.
- [x] fonts/ + LICENSES.txt (Martian Mono, Instrument Sans, JetBrains Mono static instances; Caveat Brush; cond/hand)
- [x] make_board.py (room, paper, inkwear), scene.py, probes (every line, 4 rounds), strips (A->B, C->D whip, wide, return),
      edge check 0 issues, glyph check none missing
- [x] make_score.py (E minor pad, bass, FM e-piano, printer groove, hush under line 9, lift for the lesson, hum + fans),
      final_steps.sh (music -2.0 dB); meta.json + credits.md (scratch 140/make_meta.py)
- [x] final #1 (1245 frames, 41.5 s, 1080x1920, render 397 s + captions 84 s): 28 frames of out/final_captions.mp4
      (scratch 140/fin1a.png, fin1b.png), full-res crops (crops1.png top band / caption band, crops2.png small type):
      every number re-read against facts.py; type below 7 % at rest (edge check 0 issues); caption band plain wall;
      near-empty scan: no run (lowest 7.2 mid-move at 6.75 s); loop seam mean 1.07/255, p99 4.0 (grain only).
      Mix -14.9 LUFS, ducked music stem -31.5 LUFS; whole mix (medium.en) word for word (numbers as digits).
- [x] film_spec.py -> pipeline/specs/140_subscriptions_86_vs_219.json, output/140_subscriptions_86_vs_219.mp4 (86 MB),
      output/140_subscriptions_86_vs_219_thumb.png (1.50 MB, 810x1440; thumb_t 5.6 = the hook page after $219 lands,
      $86 ringed; thumb_cut 0.655 = re-centred, seams checked; the 1.0 version left a dark bottom third)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

## Script (13 lines, 116 spoken words, one take per line) -- script.json (scratch 140/make_script.py)
1 $86 a month: what people guessed they spend on subscriptions. / 2 The real average? $219. / 3 In 2022, a research firm
gave 1,000 people ten seconds to guess their monthly total. / 4 Later, they listed each one: streaming, clothes, cosmetics,
food. / 5 The gap: $133 a month. / 6 That's about $1,600 a year. / 7 72% set every subscription to autopay. / 8 42% had
stopped using one, but forgot they were still paying. / 9 No bill to open. Nothing to approve. / 10 So once a year, pull
up three months of statements. / 11 Circle every charge that repeats. / 12 Didn't use it last month? Cancel it. / 13 Then
ask again: what do your subscriptions really cost? (loops into 1)

To rebuild sound + film: films/140_subscriptions_86_vs_219/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Look: THE NIGHT BILLING RUN
A 1970s data-centre print room after midnight: two putty-and-slate line printers on wall brackets under fluorescent tubes
feed green-bar continuous-form paper (green bands, tractor holes, perforated folds) down a dark wall of steel cabinets;
tape drives turn between them. Every cluster is printed in black/red impact ink; the lesson is marked up in red felt-tip.
Type: Martian Mono ExtraBold condensed, Instrument Sans Bold/SemiBold condensed, JetBrains Mono, Caveat Brush.
TRUE SCALE: one printed $ per dollar (86 black + 133 red = 219); 10 timer cells fill one a second in real time; 100 cells
for each percentage.

## Layout (scene.py)
Paper columns XL/XR = -2300/+2300; clusters are two pages, pitch three pages (a blank page between, so neighbours never
show at the frame edges): rows R0/R1/R2 = 0/7545/15090. A hook (XL,R0) -> B test (XL,R1) -> C gap (XL,R2) -> whip -> D why
(XR,R2) -> E autopay (XR,R1) -> F lesson (XR,R0) -> wide over both printers -> A = the frame-0 key (last 0.6 s held frame
by frame). The $219 is masked again ($***) on 'really' in line 13 and the felt ring on $86 lifts in the wide shot, so the
last frame is the first.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/140/
- Do NOT upload / schedule / commit.
