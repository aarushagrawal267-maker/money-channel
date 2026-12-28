# 166_gratuity_formula_india: FINISHED (28 Dec 2026)

NEW topic (pillar money_math, currency INR). Airs Fri 15 Jan 2027 22:30 IST (Fri 15 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief166.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/166/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Gratuity Calculation: ₹50,000 Salary, 10 Years = ₹2.88 Lakh" (59 characters, the working title).

## Look: THE REGISTER IN GRILLE LIGHT
A sun-faded teak office table from above in late-afternoon sun falling through a wrought-iron window grille (its
diamond-and-ring shadow slanted over everything, dust in the light). On it a tall maroon cloth-bound register open at
GRATUITY, filled in blue ballpoint with red-ink totals; its grid of 10 columns x 26 squares is the TRUE-SCALE hero (1
square = 1 day's wages, Rs 1,923; 15 inked per year = 150 squares = Rs 2,88,462); a payslip in shares of pay (the 50%
rule); a white card with a red rubber stamp GRATUITY CAP Rs 20 LAKH and a bar to scale; a yellow lesson chit.
Fonts: Eczar, Rajdhani, Mukta, Kalam (+ Bebas Neue captions).

## Progress
- [x] research (28 Dec 2026): all leads checked against primary sources (details in facts.py): Code on Social
      Security 2020 (PRS gazette copy) s.2(88), s.53, Expl. 3, First Schedule, s.164; PIB 21 + 22 Nov 2025; Social
      Security (Central) Rules 2026 r.33 (8 May 2026); S.O. 1420(E) 2018 (cap Rs 20 lakh, still in force);
      Income-tax Act 2025 s.19 Table Sl. 5-6 (PRS, as passed) + s.536; CBDT 16/2019. 'most people never check' dropped.
- [x] facts.py, make_script.py -> script.json (124 words, 12 lines, 4 takes), look THE REGISTER IN GRILLE LIGHT
- [x] voice (Chatterbox): 40.96 s. small.en: all 1.00 except 1 (0.67: heard '2,88,462 rupees', number format),
      3 (0.89, 'DA'), 11 (0.78, 'DA'/'PF' tokens). medium.en beam 5 (audio/voice_check_medium.json): the same, and
      line 10 first heard '20-like rupees' -> re-worded ('..., and up to that ...'), re-voiced T03 only: now 1.00.
      VOICE FROZEN (takes v1 in scratch 166/takes_v1). words.json written.
- [x] fonts: Eczar ExtraBold (fig, instanced from the variable font), Rajdhani Bold/SemiBold (lab/labm), Mukta
      SemiBold (note), Kalam Bold/Regular (pen/penr); make_board.py (teak, paper, cloth, grille shadow, shadows)
- [x] scene.py (THE REGISTER IN GRILLE LIGHT); probes p1-p5 + strips1 (scratch 166/): grille shadow first invisible
      (an opaque gradient covered it), then far too busy over the ink -> two layers (full on the table, 45% over the
      paper, bigger and softer bays); grid header YR 1..YR 10 collided -> numbers + YEARS OF SERVICE; eligibility
      connectors crossed the labels -> red/blue boxes round the columns; total cut at the band edge in line 7-8 ->
      it leaves with the formula; payslip label/value collision; cap-card label collision; ring off the slip edge;
      lesson chit let slip text peek -> rows fade, chit widened; empty page at the start of line 3 -> WAGES on 'Take'
- [x] make_score.py (tanpura-like drone, plucked five-note motif, hand drum, fan whir, ballpoint/ticks),
      final_steps.sh, make_meta.py -> meta.json, credits.md, fonts/LICENSES.txt, photos.json (no photos)
- [x] final #1 (1229 frames, render 430 s + captions 69 s; mix -15.0 LUFS, music stem -33.7 LUFS): 35 frames (scratch
      166/fin1_a.jpg, fin1_b.jpg). Found: 'PRO RATA · FROM 21 NOV 2025' landed before the fixed-term label (and PRO
      RATA before it was said) -> SINCE 21 NOV 2025: / FIXED-TERM STAFF: 1 YEAR / PRO RATA, each on its word; the
      glide back to the hook crossed ~1 s of bare table -> hold on the payslip, whip back by 'fifty' (the hook page
      shows ₹50,000 A MONTH, AFTER 10 YEARS as it is said)
- [x] final #2 (render ~7 min + captions 62 s): 31 frames (scratch 166/fin2_a.jpg, fin2_b.jpg) + crops
      (crops_fin2.jpg). Found: '5 YEARS' / '1 YEAR' written ~0.8 s before 'five' / 'one' -> split, each figure on its
      word; the page's blue rules crossed text (the grid key looked struck through) -> rules only under the written
      lines; handwriting wipes revealed figures in pieces ('₹50' before '₹50,000') -> rows with figures land whole;
      the top line touched the 7% margin under the line 4-5 push -> taller box, gentler pushes. Loop seam 3.5/255 mean,
      0.63 after a 6 px blur (grain). Render #3 started after the rule fix (#3a was stopped).
- [x] final #3 (1229 frames, render 343 s + captions 62 s; mix -14.9 LUFS, peak -1.7 dBFS, music stem -33.5 LUFS):
      27 frames (scratch 166/fin3_a.jpg, fin3_b.jpg) + crops (crops_fin3.jpg): clean, but at phone size the
      ballpoint comma in '₹1,923' could pass for a point -> pen strokes a touch heavier, formula parts set apart.
      Loop seam 3.5/255 mean, 0.64 after a 6 px blur (grain only). Audit of every on-screen figure (scratch
      166/tools/audit.py): all from facts.py, each landing on/after its word.
- [x] thumbnails compared (scratch 166/thumbs.jpg): thumb_t 1.4, thumb_cut 0.66 (hook re-centred, seams natural)
- [x] final #4 (1229 frames, 40.83 s; render 406 s + captions 77 s): 25 frames (scratch 166/fin4_a.jpg, fin4_b.jpg):
      clean. Mix -14.9 LUFS, peak -1.7 dBFS, music stem -33.5 LUFS. Loop seam 3.5/255 mean, 0.63 after a 6 px blur.
- [x] film_spec.py -> pipeline/specs/166_gratuity_formula_india.json, output/166_gratuity_formula_india.mp4 (=
      out/final_captions.mp4, 102 MB), output/166_gratuity_formula_india_thumb.png (1.63 MB, 810x1440; thumb_t 1.4,
      thumb_cut 0.66)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/166_gratuity_formula_india/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: the ₹20 lakh cap rests on S.O. 1420(E) (2018) kept in force by the Code's s.164 and the ministry's FAQ ('currently
₹20 lakh'); the tax limit on the Income-tax Act 2025 s.19 Table (Sl. 5 still cites the repealed Payment of Gratuity
Act) + CBDT 16/2019 via s.536. No newer notification was found as of 28 Dec 2026; re-check just before 15 Jan 2027.
The 15/26 base is 'wages' (basic + DA + retaining allowance, plus the 50% add-back); the film says 'basic pay plus DA'.
