# 147_nokia_still_19_billion: FINISHED (26 Dec 2026)

NEW topic (pillar business, currency USD in meta; all figures in euros). Airs Sat 9 Jan 2027 06:30 IST (Fri 8 Jan,
8:00 pm ET). Title: "Is Nokia Dead? It Sold €19.9 Billion Without Phones" (51 chars; working title's "Made" -> "Sold":
the figure is net sales, not profit). Related long film L012_nokia ("The Rise and Fall of Nokia"): title differs.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

## Research (26 Dec 2026; pages in scratch 147/dl; nokia.com and SEC EDGAR with curl, HTTP 200)
- Nokia Q4/FY2025 report (29 Jan 2026): reported net sales 2025 EUR 19,889M, 2024 19,220M (+3%). CONFIRMED.
- Nokia 20-F 2025 (filed 5 Mar 2026): same; 2025 by customer type: telecom 15,313, AI & cloud/MCE&D 3,085,
  licensees 1,501, other -10; Nokia Technologies = patent portfolio; HMD licence (2016, exclusive to Mar 2026,
  feature phones to Mar 2029 in limited countries).
- Release 25 Apr 2014 + 20-F 2014 (filed 19 Mar 2015): sale completed 25 Apr 2014; total purchase price EUR 5,440M =
  3,790 business + 1,650 patent licence (so the film says "the deal", not "the phone business", was €5.44B); Nokia
  emerged with Nokia Networks, HERE, Nokia Technologies; history: 1865 wood pulp mill (Tammerkoski Rapids), 1967 merger
  with Finnish Rubber Works (boots, 1898) and Finnish Cable Works (cables, 1912); mid-1990s-2014 phones.
- finland.fi (undated): agrees. The lead's "12 May 1865" day is not used (year only).

## Script (13 lines, 111 spoken words, 39.3 s)
1 Nokia had €19.9 billion in sales in 2025. / 2 But Nokia doesn't make phones anymore. / 3 It began in 1865, as a wood
pulp mill in Finland. / 4 Later it merged with makers of rubber boots and cables. / 5 From the mid-1990s, phones made it
famous. / 6 In April 2014, it sold its phone business to Microsoft. / 7 The deal: €5.44 billion. / 8 Nokia kept its
network gear and its patents. / 9 Now, in one year, they bring in 3.7 times that. / 10 Pulp, rubber boots, cables,
phones, networks. / 11 A famous product can die while the company lives. / 12 Judge the business, not the logo. /
13 So, is Nokia dead? (loops into 1)

## Look: THE CABLE WORKS FLOOR AT NIGHT
Seen from straight above: dark power-trowelled concrete, worn yellow lane lines, hatched keep-clear boxes, warm lamp
pools; birch-plywood cable drums lying flat (steel hub, bolt heads, black stencil); cables in many jackets (cream
paper 1865, black rubber 1967, orange cable works, grey phones, blue networks, gold patents) with ink-jet jacket print;
white flag tags zip-tied to cables; floor paint for questions and figures. TRUE SCALE: a painted measuring lane, one
mark per €1 billion: deal cable 5.44 marks vs FY2025 sales cable 19.889 marks (blue 18.388 + gold 1.501).

## Progress
- [x] facts.py (asserts), script.json (scratch 147/make_script.py), beats 0 warnings
- [x] voice test (scratch 147/vtest, medium.en): all hard lines heard right
- [x] voice: first build 35.7 s (too close to 35 s) -> lines 3, 5, 6, 10 lengthened, gaps +0.1 s, re-voiced with
      --only + KEEP_TAKES=1: 39.31 s. voice_check.json merged (small.en): 1.00 x12, line 5 0.93 ("mid-90s" =
      formatting). voice_check_medium.json (medium.en beam 5): 1.00 x11, 5 0.93 ("mid-'90s"), 7 0.80 ("€5.44 billion"
      for "euros": formatting). words.json written. VOICE FROZEN.
- [x] fonts/ + LICENSES.txt; make_board.py (concrete, ply, wear); scene.py; probes of every line, strips of the moves;
      scratch 147/tools/check.py: 0 issues at rests
- [x] make_score.py, final_steps.sh, meta.json + credits.md (scratch 147/make_meta.py)
- [x] final #1 reviewed (scratch 147/fin1): fixes: figures press in whole (a wipe showed "€5" / "3." mid-reveal), the
      not-equal sign drawn as strokes (Anton's reads as "="), line-10 drums stay lit from their word to the line end
      (were flashes too faint at zoom 0.23), scale key moved left of the lane and enlarged, deal split notes shown
      earlier and cleared before the pull-back, sound cues kept soft on each line's first word
- [x] final #2 reviewed (scratch 147/fin2): clean; added "FY2025, BY CUSTOMER" over the split labels
- [x] final #3 (1179 frames, 39.30 s, 1080x1920; render ~6 min + captions 61 s): 24 frames (scratch 147/fin3
      sheet0-1) + full-res crops (crops_lane.png): clean; near-empty scan longest 0.70 s (the whip lane -> E between
      lines 7 and 8); loop seam mean 1.65/255 (grain); every on-screen number re-read against facts.py. Mix -15.0
      LUFS, ducked music -31.5 LUFS. Whole final file (medium.en beam 5): word for word apart from number formatting.
- [x] film_spec.py -> pipeline/specs/147_nokia_still_19_billion.json, output/147_nokia_still_19_billion.mp4 (80 MB =
      captioned final), output/147_nokia_still_19_billion_thumb.png (1.28 MB, 810x1440; thumb_t 1.6 = hook at rest,
      question + €19.9B sharp; thumb_cut 1.0: 0.66 / 0.70 showed seam bands)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/147_nokia_still_19_billion/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
Scratch: /tmp/claude-0/s/304593061043/scratchpad/147/ (make_script.py, make_meta.py, tools/, dl/, vtest/, fin1-3/)
