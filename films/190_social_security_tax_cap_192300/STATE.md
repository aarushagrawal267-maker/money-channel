# 190_social_security_tax_cap_192300: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar money_math, currency USD). Airs Sun 24 Jan 2027 06:30 IST (Sat 23 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief190.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/190/
Not uploaded, not scheduled, not committed.
Title: "Social Security Tax Limit 2027: It Stops at $192,300" (52 characters, the working title).

## Research (2 Jan 2027): see facts.py docstring
- ssa.gov 403 for curl and WebFetch: SSA fact sheet + cbb.html read via ssa.gov-restricted WebSearch. IRS Topic 751
  (17-Dec-2026: "For earnings in 2027, this base limit is $192,300"), IRS Additional Medicare Tax Q&A (25-Oct-2026),
  Topics 554/560/608 and the Journal of Accountancy (Oct 14, 2026) opened directly.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (124 words, 10 lines, 5 takes), beats lint 0 warnings
- [x] fonts: Tilt Neon (neon, OFL), Permanent Marker (marker, Apache 2.0), Barlow Condensed SemiBold/Bold (tape, OFL)
- [x] voice (Chatterbox): small.en 1.00 on all 10 lines; medium.en beam 5: 1.00 on all 10, every figure heard right.
      39.55 s. VOICE FROZEN. word_times.py -> audio/words.json
- [x] make_board.py textures (bench, kraft, tape, rshadow)
- [x] scene.py (THE NEON BENCH AT NIGHT); probes p1-p6 + strips (scratch 190/): fixed cut type at the close-up edges
      (run shot now one steady frame with the heading), the legend moved under the rows, B leaves once the camera is at C
      (no cut type at the L9 pull-back's right edge), the C heading leaves while the camera works on the rows, the stub's
      column heads overlapping its sub-title, the ring crossing GROSS PAY, a 2027 LIMIT tape under B's $192,300
- [x] checks (scratch 190/tools/checks.py: rule4.py logic at 1080x1920, rows of one item/group joined; margins while
      the camera rests): rule 5 0 echoes; margins clean but 2 single samples at the start of moves
- [x] make_score.py (A-minor night-drive groove; bass drops out while the red glass is dark; C major for the lesson;
      strike click+crackle+hum, run buzz, tape tear, week-10 clack, transformer hum + burner hiss), final_steps.sh
- [x] make_meta.py -> meta.json + credits.md, fonts/LICENSES.txt
- [x] final #1 (502 s render, 1186 frames): 22 frames reviewed (scratch 190/fin1_a.jpg, fin1_b.jpg) + crops (crop1.jpg).
      Found: the ring crossing $11,922.60 / GROSS PAY (ring widened, gap 8 deg), ADDITIONAL MEDICARE touching its amount
      (now ADD'L MEDICARE), the C heading fading mid-move (now fades on the held frame before the move), B tape source
      "SSA, IRS" -> "SSA" (the $11,922.60 is SSA's figure)
- [x] final #2 (516 s render, 1186 frames, 39.53 s, 1080x1920, 30 fps): 26 frames (scratch 190/fin2_a.jpg, fin2_b.jpg) +
      full-res crops (crop2.jpg): clean. noise_scan 0/157; loop seam 2.5/255 mean (grain); mix -14.9 LUFS, music stem
      -32.2 LUFS; rule 5: 0 echoes; margins: only 2 single samples at the start of moves
- [x] make_meta.py 3.2 1.0; film_spec.py -> pipeline/specs/190_social_security_tax_cap_192300.json,
      output/190_social_security_tax_cap_192300.mp4 (= out/final_captions.mp4), output/..._thumb.png (810x1440, 1.23 MB;
      thumb_t 3.2: SOCIAL SECURITY · 2027 / WHERE DOES THIS TAX STOP? / $192,300 / 2027 LIMIT; thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav, audio/sfx_base.wav, unused
      fonts/marker.ttf, scratch frames); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/190_social_security_tax_cap_192300/final_steps.sh, then python3 make_meta.py 3.2 1.0 and
tools/film_spec.py. No shared tool was changed (a stale pipeline/__pycache__/upload*.pyc cache was removed by accident;
Python regenerates it). Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives (not done:
the brief says no commits).

## Look: THE NEON BENCH AT NIGHT
A neon sign-maker's workbench seen from straight above after hours: a scratched black steel top with scorch marks,
sheets of kraft pattern paper taped down, every word and figure a bent glass tube that strikes on when spoken (unlit
glass = the "?" placeholders), masking-tape labels in black for the small print, a ribbon burner's blue flames, spare
glass, electrodes and wires. Neon red = Social Security's 6.2%, blue = Medicare's 1.45%, violet = the extra 0.9%.
TRUE SCALE: the EXAMPLE year ($1,000,000, 52 weekly paychecks) as four rows of 13 weeks; the red tube is lit only
for the first 10 weeks ($192,300 = 19.23% of the year) and dark for the other 42.
