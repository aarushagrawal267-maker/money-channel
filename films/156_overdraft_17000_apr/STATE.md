# 156_overdraft_17000_apr: FINISHED (27 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Tue 12 Jan 2027 18:30 IST (Tue 12 Jan, 8:00 am ET).
14 days after the 29 Dec payday-loan Short (114, "fee turned into an APR" angle): OK.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Title (the working title): "Overdraft Fees Explained: A $34 Fee Is 17,000% APR". No related long film (checked films/L0*/meta.json).
Scratch: /tmp/claude-0/s/304593061043/scratchpad/156/ (src/ = copies of every source).

## Research (27 Dec 2026)
- CFPB press release 31 Jul 2014: majority of debit card overdraft fees on transactions of $24 or less; majority of
  overdrafts repaid within three days; median fee $34 at the banks studied; $24 for 3 days at $34 = 17,000% APR.
  CONFIRMED (and the Data Point behind it, Jul 2014: median debit transaction leading to a fee $24).
- CFPB fact sheet Jan 2024: "Large banks typically charge $35 ... majority of consumers' debit card overdrafts are for
  less than $26 and are repaid within three days ... over 16,000 percent". Lead said "average about $26": CHANGED
  (majority under $26, no average). Proposed rule NOT mentioned (no status claims).
- Reg E opt-in: Fed final rule 74 FR 59033 (17 Nov 2009; compliance 1 Jul 2010) + 75 FR 31665 (4 Jun 2010, the
  lead; federalregister.gov blocks this machine: read via its API + govinfo PDF) + 12 CFR 1005.17 (eCFR): no fee on
  ATM / one-time debit card overdrafts without opt-in; (f) consent can be revoked at any time. CONFIRMED.
- Arithmetic (facts.py asserts): 34/24*365/3 = 17,236% (CFPB rounds to 17,000%); $34*365/3 = $4,136.67 a year;
  35/26*365/3 = 16,378% > 16,000.

## Look: THE 2 A.M. ALERT
A bed at night seen from above: a slate-navy cotton duvet in soft folds (make_board.py cotton.png + folds.png), a
phone face-up glowing cold blue, a warm bedside-lamp pool. Big words are LIGHT projected onto the cloth (Sora,
with a soft glow). The phone lock screen shows 17,000% APR where the clock would be and an OVERDRAFT FEE alert
(Inter). Three printouts lie on the duvet (recreations, real words only, yellow highlighter): the CFPB press release
(2014), the CFPB fact sheet (2024), Regulation E 12 CFR 1005.17 (Source Serif), with a yellow sticky note (Shadows
Into Light). TRUE SCALE: a tower of $34 fee slips (one per 3 days for 365 days, 4 world px per $) rises out of the
phone on the $24 purchase slip: 172.4 times its height = the 17,000%.

## Progress
- [x] research, facts.py, script.json (scratch 156/tools/make_script.py), beats 0 warnings (125 words, 12 lines)
- [x] fonts + fonts/LICENSES.txt (Inter, Sora, Source Serif 4, Shadows Into Light, IBM Plex Mono), make_board.py
- [x] voice (Chatterbox): v1 small.en 1.00 x11 but line 10 heard "Things can't charge" (for "banks"): re-worded
      to "a bank can't charge ...", re-voiced --only T05_fix + KEEP_TAKES=1 voice: 42.60 s (timeline 42.51).
      small.en 1.00 x12 (merged audio/voice_check.json); medium.en beam 5 (audio/voice_check_medium.json) 1.00 x12,
      every number heard right. VOICE FROZEN. words.json written. (v1 takes: scratch 156/takes_v1)
- [x] scene.py; probes (scratch 156/p1-p4.jpg), strips of all big moves (scratch 156/strips2.jpg; out/probe deleted)
- [x] make_score.py, final_steps.sh, meta.json (scratch 156/tools/make_meta.py), credits.md, photos.json
- [x] final #1 (1275 frames, render 416 s): 30 frames (scratch 156/fin1/sheet.jpg). Fixes: a 1.3 s near-empty run at
      the start of the fee tower (camera now holds on the phone + $24 slip until the slips start); the tops of the two
      lower printouts peeked through the band edge in the tower pull-back (both moved 900 px down).
- [x] final #2 (1275 frames, render 384 s + captions 82 s): 26 frames + crops (scratch 156/fin2/sheet.jpg, crops.jpg):
      clean. Longest low-content run 0.9 s (tower ride); loop seam 2.85/255 (grain only); mix -15.0 LUFS, true peak
      -1.5 dBFS, ducked music stem -35.7 LUFS; whole mix by medium.en beam 5 (scratch 156/mixcheck2.log): word for word.
- [x] film_spec.py -> pipeline/specs/156_overdraft_17000_apr.json, output/156_overdraft_17000_apr.mp4
      (= out/final_captions.mp4, 94 MB), output/156_overdraft_17000_apr_thumb.png (1.46 MB, 810x1440; thumb_t 4.4 =
      question + 17,000% + the alert's three rows lit, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/156_overdraft_17000_apr/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
