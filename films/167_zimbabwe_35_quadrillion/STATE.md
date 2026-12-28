# 167_zimbabwe_35_quadrillion: FINISHED (28 Dec 2026)

NEW topic (pillar markets, currency USD). Airs Sat 16 Jan 2027 06:30 IST (Fri 15 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief167.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/167/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Zimbabwe's $100 Trillion Note: Hyperinflation Explained" (55 characters, the working title).

## Look: THE INSPECTION TABLE
A banknote works' long steel sheet-inspection table at night from above, brushed gunmetal under cold tube lights
(their streaky sheen on the steel), dried ink smudges. On it: a cream proof sheet in red numbering ink (Z$35
QUADRILLION, all 17 digits, = US$1 in green), uncut sheets of fresh notes slapping down, a white card with a 24-hour
dial that sweeps 24.7 h, manila price tickets whose height IS the price (100..1,600), a code-drawn RECREATION of the
Z$100 trillion note with a reading loupe, grease-pencil ticks on its 14 zeros, a perforating punch's holes and a red
RETIRED 2015 stamp, a green 2009: US DOLLARS tag, a bank slip, the TRUE-SCALE hero: one press sheet of 14 x 25 = 350
notes = Z$35 quadrillion at face value; savings bars halving; the 2% card with price bars to scale.

## Progress
- [x] research (28 Dec 2026): leads checked (details in facts.py). Smithsonian page and Cato pages answer 403 to this
      machine: the Smithsonian record was read from Smithsonian Open Access metadata (CC0) on S3; Hanke's 24.7 hours
      from the Hanke-Krus table (2012) + Hanke & Bostrom (2017, IDEAS abstract) + Hanke & Kwok (Cato Journal 2009,
      vLex preview). The RBZ's 9 Jun 2015 statement PDF is gone (404) and web.archive.org is blocked: the rate is from
      Fortune + BusinessTech (12 Jun 2015, quoting the statement); the dates from the RBZ's own MPS of Jan 2016.
- [x] facts.py, make_script.py -> script.json (123 words, 13 lines, 5 takes); beats lint 0 warnings
- [x] voice (Chatterbox): 40.63 s. small.en: all 1.00 except line 9 (0.93: 'US$1', number format). medium.en beam 5
      (audio/voice_check_medium.json): 8 0.89 ('U.S.'), 9 0.88 ('$35 quadrillion to $1 USD'): formatting only.
      VOICE FROZEN. words.json written.
- [x] fonts (fonts/LICENSES.txt): Antonio Bold (fig), Cinzel ExtraBold (eng, the note recreation), IBM Plex Sans
      Condensed SemiBold/Bold/Medium (lab/labb/note), IBM Plex Mono Bold (mono, unused), Caveat Brush (pen)
- [x] make_board.py (steel, paper, fibres, guilloche, note_bg, note_s), scene.py THE INSPECTION TABLE; probes p1-p5 +
      strips (scratch 167/): Words rows were left-aligned (labels cut at the right) -> centred by default; hook
      bracket offset; clusters peeking into each other's frames -> spaced (gap >= 1,150 above, 650 below a box);
      tickets push in on the small ones then pull back as they double; '2008' showed in the loop frame -> B lower +
      t_out; target card overlaps; savings labels collided
- [x] make_score.py (tube hum, press pulse, bells, press clack, riser, octave bells per ticket, chord),
      final_steps.sh, make_meta.py -> meta.json
- [x] final #1 (1219 frames, render 341 s + captions 61 s): 39 frames (scratch 167/fin1_a.jpg, fin1_b.jpg) + band
      crops (crop_band1.jpg). Found: a ghost of '350 NOTES' at the caption band's soft edge under the savings card ->
      lesson cards moved up; the 2% card sat ~2 s nearly empty -> the NOV 2008 doubling row lands first (on 'low';
      its numbers were said in lines 4-5), the camera holds the savings bars into line 12 and arrives on 'aim'
- [x] final #2 (render 345 s + captions 61 s): 33 frames (fin2_a.jpg, fin2_b.jpg), close crops (crops_fin2.jpg),
      band crops (crop_band2.jpg): clean. Music raised 2 dB (final_steps.sh --music-db -2.5), re-mixed and re-muxed
      into out/final.mp4 (video unchanged), captions re-burned: mix -15.0 LUFS, peak -1.5 dBFS, music stem -33.8 LUFS.
      15 more frames from the re-burned file (fin3.jpg): clean. Loop seam 3.4/255 mean, 0.65 after a 6 px blur.
      Audit of every on-screen figure (scratch 167/tools/audit.py): all from facts.py, each on/after its word.
- [x] thumbnails compared (scratch 167/thumbs.jpg: cut 0.67 / 0.64 / 1.0): the re-centred ones showed the top shade as
      a seam -> thumb_t 1.6, thumb_cut 1.0
- [x] film_spec.py -> pipeline/specs/167_zimbabwe_35_quadrillion.json, output/167_zimbabwe_35_quadrillion.mp4 (=
      out/final_captions.mp4, 106 MB), output/167_zimbabwe_35_quadrillion_thumb.png (1.58 MB, 810x1440)
- [x] credits.md, fonts/LICENSES.txt, photos.json (no photos; the note listed as a recreation)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/167_zimbabwe_35_quadrillion/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: the 35-quadrillion rate rests on Fortune + BusinessTech (quoting the RBZ's 9 Jun 2015 statement, whose PDF is
now 404); the window 15 Jun - 30 Sep 2015 on the RBZ's MPS of Jan 2016. 24.7 hours is Hanke's estimate (official
data had stopped), said as 'about'. The Smithsonian dates the note 2008 (printed date); the film says dated 2008,
issued Jan 2009 (Dawn/AFP 16 Jan 2009, RBZ MPS Jan 2009).
