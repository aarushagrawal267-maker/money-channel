# 133_social_security_62_vs_70: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, fonts/ not in git yet).

NEW topic (pillar money_math, USD). Airs Mon 4 Jan 2027 18:30 IST (8:00 am ET). Title "Social Security at 62 vs 70:
Wait 8 Years, Get 77% More" (working title kept).

## Research (26 Dec 2026)
- ssa.gov answers 403 (Akamai) to this machine for WebFetch and curl; SSA pages confirmed through ssa.gov-restricted
  WebSearch (standard), which returned the pages' text: delayret.html (1943 or later: 8%/yr, 2/3 of 1%/month, stops at
  70), 1960-delay.html (124% at 70, 100% at 67, 36 months), 1960.html (FRA 67; 70.0% at 62), Program Explainer
  "Benefit Claiming Age" (30% permanent reduction at 62 for 1960+). AARP page opened directly (HTTP 200): Phil Pruitt,
  "Collecting Social Security at 62 vs 67 vs 70", published Oct 12, 2026: 70% at 62, 8%/yr to 70, "77 percent more than
  if you'd claimed at 62". Break-even computed (80.37 -> "about 80"). All leads confirmed; none dropped.

## Look: A SMALL-TOWN POST OFFICE LOBBY AFTER HOURS
Dark walnut panelling, banks of brass P.O. box doors (glass windows, combination dials), gold leaf on the glass of the
service window, sheets of postage stamps (1 STAMP = 1% OF THE FULL BENEFIT: 70 vs 124 at true scale), postmarks, a
96-box wall (1 box = 1 month of waiting, windows empty row by row), a running-total chart, a sorting case, a lobby
clock. Fonts: Abril Fatface (gold-leaf figures), Fjalla One, PT Sans Narrow, Courier Prime, Bebas Neue (captions).
Not used before (grepped films/*/STATE.md, scene.py, make_board.py for post office / mailbox / pigeonhole / postage).

## Script (12 lines, 124 spoken words, one take per line) -- script.json (scratch 133/make_script.py)
1 77% more, every month: that's the gap between claiming Social Security at 62 and at 70. / 2 Born in 1960 or later?
Your full retirement age is 67. / 3 Claim at 62, and you get 70% of your full benefit, for life. / 4 Waiting past 67?
Each year adds another 8%. / 5 At 70, you get 124%. / 6 124 divided by 70 is 1.77. / 7 So why doesn't everyone wait? /
8 Because for those 8 years, you collect nothing. / 9 Add up every check, and waiting only pulls ahead at about age
80. / 10 A simple sum, ignoring cost-of-living raises and interest. / 11 The right age depends on health, other savings
and a spouse. / 12 Whatever you choose, know the number: (loops into 1)

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 133/vtest, medium.en beam 5: all four hard phrases heard right)
- [x] voice (Chatterbox): first build line 4 0.80 ("way past ... adds a percent"); re-worded twice and re-voiced with
      --only T04_credit -> 1.00; KEEP_TAKES=1 build: 41.88 s. small.en: 1.00 on all 12 (audio/voice_check.json, merged).
      medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 11, line 10 0.94 ("raises an interest": weak-form
      "and"). Voice FROZEN. word_times.py -> audio/words.json
- [x] fonts/ + LICENSES.txt, make_board.py (walnut, brass, paper, door sprites, stamp sprites), scene.py
- [x] probes (3 rounds) + strips A->B, B->C, C->D, D->E, E->F, F->wide->A; edge check fixed (C4 box, AGE label)
- [x] make_score.py (F major lounge, 86 bpm, clock ticks, band drops out under line 8), final_steps.sh
- [x] meta.json, credits.md (scratch 133/make_meta.py), photos.json (P01 garryknight CC BY 2.0)
- [x] final #1 (301 s render + 62 s captions; 41.87 s, 1080x1920, 1256 frames): 24 frames of out/final_captions.mp4
      (scratch 133/fin1a-b.png) + full-res crops (crops1.png: all type below 7 % at rest, caption band plain walnut);
      edge check 0 issues; near-empty scan: lowest samples only mid-whip; loop seam mean diff 1.27/255, p99 4 (grain);
      mix -15.0 LUFS, true peak -1.7 dBFS, ducked music -29.4 LUFS; whole mix medium.en word for word except line 10
      "raises an interest" (weak-form "and"). Fixed after it: EDUCATION, NOT ADVICE tag lands on "depends" (was 0.5 s
      before the pull-back).
- [x] final #2 (the session machine restarted mid-render; render + captions re-run from the saved mix: 338 s + 82 s;
      41.87 s, 1080x1920, 1256 frames): 26 frames checked (scratch 133/fin2a-b.png) + crops2.png; edge check 0 issues;
      near-empty scan: lowest only mid-whip, no run; loop seam mean diff 1.28/255, p99 4; mix -15.0 LUFS, true peak
      -2.4 dBFS; glyph check: every character exists in its font (scratch 133/tools/glyphs.py)
- [x] film_spec.py -> pipeline/specs/133_social_security_62_vs_70.json, output/133_social_security_62_vs_70.mp4 (108 MB),
      output/133_social_security_62_vs_70_thumb.png (1.59 MB, 810x1440; thumb_t 0.1, thumb_cut 1.0; 0.67 compared
      (scratch 133/thumbs.png, seam067.png): it re-centres the hook but pastes the film's dark top band mid-image, so 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/133_social_security_62_vs_70/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/133/ (tools/: load, sheet, frames, edgecheck, seam, mixcheck)
- Do NOT upload / schedule / commit.
