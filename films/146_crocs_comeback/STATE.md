# 146_crocs_comeback: FINISHED (26 Dec 2026)

NEW topic (pillar case_study, currency USD). Airs Fri 8 Jan 2027 22:30 IST (Fri 8 Jan, 12:00 pm ET).
Title: "How Crocs Came Back: $185.1M Loss to $4.1B Sales" (48 chars). Working title changed: $183.6M -> $185.1M.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

## Research (26 Dec 2026; pages in scratch 146/dl; SEC EDGAR with curl HTTP 200, Crocs pages via web fetch)
- 10-K FY2008 (filed 17 Mar 2009, audited): revenue 2006 $354.7M, 2007 $847.4M, 2008 $721.6M (-14.8%); net loss 2008
  $185.1M ($185,076K); "Our auditors have expressed substantial doubt about our ability to continue as a going
  concern"; capacity, warehouse space and inventory increased to meet demand; Canadian and Brazilian manufacturing
  closed, personnel and discretionary spending cut; Item 5: Q4 2007 high $75.21, Q4 2008 low $0.79; inventory
  Dec 31 2007 $248.4M.
- FY2008 release (19 Feb 2009, the lead): revenue confirmed; its loss $183.6M is the preliminary figure, superseded by
  the audited 10-K ($185.1M; CNBC 2020 "over $185 million" = this). Lead's 2007 revenue $847.3M -> $847.4M.
- 8-K Ex 99.1 (21 Jul 2014): focus on core molded footwear; streamline products, fewer SKUs; close or convert ~75-100
  company-owned stores. 10-K FY2024 (13 Feb 2025): revenue $4,102.1M, record, incl. HEYDUDE $824.1M; "Our Classic
  Clog is our icon". 10-K FY2025 (12 Feb 2026): $4,040.6M, so 2024 is still the record.
- Nasdaq 2011 article: HTTP 503; its two prices confirmed by the 10-K as quarters (Q4 2007 / Q4 2008).

## Script (13 lines, 123 spoken words; lines 1-2 one take, the rest one take per line)
1 $185.1 million lost in 2008. / 2 $4.1 billion in sales in 2024. Same clog. / 3 In 2007, Crocs more than doubled its
sales. / 4 To keep up, it added capacity, warehouses and inventory. / 5 Then demand fell. Sales dropped to $721.6
million. / 6 Its shares traded as low as 79 cents. / 7 Its auditors raised substantial doubt it could keep going. /
8 So it shut factories, cut jobs and trimmed spending. / 9 In 2014, it cut styles, cut stores, and refocused on core
molded shoes. / 10 By 2024, sales hit a record $4.1 billion. / 11 A fad dies when supply outruns demand. / 12 Brands
survive when they fix the basics. / 13 Remember where it started: (loops into 1)

## Look: THE MOULD SHOP AFTER THE SHIFT
The steel mould wall of a foam-clog moulding plant at night: dark brushed-steel plates, welded seams, bolt rows, a
hazard-striped top beam with caged work lamps, and eight clamped sheets of closed-cell foam in clog colours, each with
a band of punched vent holes. Raised cut-foam letters (Fredoka), pad-printed labels, a stencil-sprayed steel plate for
the auditors' words, crates of stock, style swatches on rails, a generic drawn clog (no logo). TRUE SCALE: 1 lit vent
hole = $10M of sales (2006 35, 2007 85, 2008 72 with 13 going dark, 2024 410: the lime light climbs 5.7x 2008's
block); share-price bars 1 px = $0.025 ($75.21 = 3,008 px, $0.79 = 32 px); 1 crate = $10M of inventory (25).

## Layout (scene.py)
Columns XL/XR = -2500/+2500, sheet tops TY = 0/6300/12600/18900 (sheets 3700 x 5700). A hook (XL,0) -> B boom -> C 2008
-> D shares (down the left) -> whip -> E doubt+cuts (XR,18900) -> F 2014 plan -> G record grid -> H lesson (up the
right) -> wide over the whole wall -> A = the frame-0 key (last 0.6 s held frame by frame, wobble cancelled).
$4.1B shows "?" until 'four' (line 2) and is knocked back to "?" on 'Remember' (line 13).

## Progress
- [x] facts.py (asserts), script.json (scratch 146/make_script.py), beats lint 0 warnings
- [x] pronunciation test (scratch 146/vtest): "Crocs sales" heard "Crock sales" -> reworded; "styles and stores"
      heard "styles in stores" -> "cut styles, cut stores"
- [x] voice (Chatterbox): first build 43.70 s, small.en and medium.en (beam 5) 1.00 on all 13 lines. Line 11 later
      re-worded ("Fads die when supply runs ahead of demand" -> "A fad dies when supply outruns demand": the soft F was
      heard "Bads" in the mix) and re-voiced (--only T11_fads, KEEP_TAKES=1). FROZEN: 44.00 s. audio/voice_check.json
      (merged, small.en) 1.00 x13; audio/voice_check_medium.json (medium.en beam 5) 1.00 x13; split 0 flagged;
      words.json written.
- [x] fonts/ + LICENSES.txt; make_board.py (steel, foam); scene.py; probes of every line and every second, strips;
      scratch 146/tools/check.py (edges, overlaps, glyphs) 0 issues at rests
- [x] make_score.py (D minor ~104 bpm, drops out on 'fell'), final_steps.sh, meta.json + credits.md (scratch
      146/make_meta.py)
- [x] final #1, #2 reviewed (scratch 146/fin1, fin2); fixes: inventory label, swatches, lesson cluster, ILLUSTRATION
      tag on the supply/demand crates, year literals pinned to facts.py, sound kept off first words (whooshes in the
      gaps, lesson strokes silent, no score plucks/kicks/ticks on a line's first word)
- [x] final #3 (1319 frames, 43.97 s, 1080x1920; render 602 s + captions 81 s): 32 frames (scratch 146/fin3
      sheet0-2) + full-res crops (crops3.png): clean; near-empty scan longest 0.47 s; loop seam mean 1.85/255 (grain);
      every on-screen number re-read against facts.py. Mix -15.0 LUFS, peak -1.5 dBTP, ducked music -33.2 LUFS. Whole
      final file (medium.en beam 5): word for word apart from number formatting.
- [x] film_spec.py -> pipeline/specs/146_crocs_comeback.json, output/146_crocs_comeback.mp4 (90 MB = captioned final),
      output/146_crocs_comeback_thumb.png (1.48 MB, 810x1440; thumb_t 7.2 = hook at rest with $4.1B landed and the
      clog lit, thumb_cut 1.0: no re-centring, no seams; 0.66 left a dark seam band)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/146_crocs_comeback/final_steps.sh, then tools/film_spec.py. No shared tool changed.
Note: pipeline/queue.json still has the idea's old wording ($183.6M); not touched.
Scratch: /tmp/claude-0/s/304593061043/scratchpad/146/ (make_script.py, make_meta.py, tools/, dl/, fin1-3/)
