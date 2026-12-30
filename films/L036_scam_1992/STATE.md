# L036_scam_1992: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 30 Dec 2026 UTC): chapters I-VI and the finale built, sound and score mixed, the full 1080p render
reviewed, thumbnail chosen, upload files written (`tools/film_spec.py`). Nothing is uploaded, scheduled, committed or pushed
(the owner's job: listen once, commit, upload / schedule Wed 27 Jan 2027, 23:30 IST = 2027-01-27T18:00:00Z). See "Done (stage
4)" below.

Long cinematic film, 1920x1080, **7:57.6 (477.577 s)**, 109 lines, **1,471 spoken words** (by `split()` of `spoken`), 6 takes (=
the 6 chapters; lines 108-109, the finale, are inside take 6). **"1992 Scam Explained: How ₹3,500 Crore Slipped Out of
Banks"** (58 characters). Airs **Wed 27 Jan 2027, 23:30 IST** (= 2027-01-27T18:00:00Z). A NEW topic, pillar **markets**,
currency INR (lakh / crore), India audience first. Facts ONLY from the verified research of 29 Dec 2026
(`pipeline/specs/L036_scam_1992_research.py`, `pipeline/specs/L036_scam_1992_sources.md`): no new research; the JPC report
was not read and none of its findings is used. Related films (looks NOT reused; nothing re-explained): L034 (today's share
plumbing: line 99 points to it; T+1, demat, the clearing corporation are NOT explained here), 151 (Sensex long run), 171
(US investment scams). Built in 4 stages by separate agents: stage 1 (this) facts, script, voice, metadata, photos, layout,
scaffold and chapter 1; stage 2 chapters II-III; stage 3 chapters IV-V; stage 4 chapter VI, the finale, continuity, sound,
the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief) - THE HEART OF THIS FILM

- **Official findings in their own words**, attributed and dated ("the RBI's Janakiraman Committee found, in 1992-93, ...").
  Quote only the exact sentences in facts.py (`RF_JC_WORDS`, `BR_JC_WORDS`, `STAGE_SET`, `PAPER_MONEY`, `MUSICAL_CHAIRS`,
  `DIVERSION`, `RF_GUISE`, `RF_PAWNBROKER`, `BR_IOU`, the parking and "no inkling" words in the docstring's [JC-6]). The
  committee's numbers are **"PROBLEM EXPOSURE"**: never "losses", "loot", "stolen", "profit" (line 75-76 say what it is and is
  not). Never "scam money caused the crash".
- **Court outcomes only. Harshad Mehta** (died 31 Dec 2001) is named **ONCE** in the voice (line 84) and may appear on screen
  only with the documented facts: the Special Court convicted him in Sept 1999 in the Maruti Udyog funds case (about ₹39
  crore); he died while his appeal was pending (line 85); on 14 Jan 2003 the Supreme Court, 2-1, confirmed that conviction
  (line 86). `F.COURT_ROWS` holds the three plain dated rows. **No** adjectives ("mastermind", "Big Bull", "kingpin",
  "genius"), motives, lifestyle, wealth, health, family, custody; **never** in the title, thumbnail or the description's first
  line; **no photo of him or anyone**. The committee's "one broker" (line 54, SBI's 35.6%) stays UNNAMED. At most one more
  on-screen mention (5E's court rows); no second spoken mention is possible (the voice is frozen).
- **No living individual named**: brokers, bankers, officials, journalists (the 23 Apr 1992 report's author), committee
  members, relatives, the IIM Ahmedabad researchers (the voice says "two researchers at IIM Ahmedabad"; on screen "IIM
  AHMEDABAD WORKING PAPER · 1 SEP 1992"). Institutions only, as the reports named them, with the date: SBI, the National
  Housing Bank (line 61), "one small co-operative bank" / "one large bank" (lines 40-41; the report names Metropolitan
  Co-operative Bank and Standard Chartered: keep them unnamed unless a station truly needs the report's own names, dated),
  "four foreign banks" (the report's aggregate). Never imply anything about any bank TODAY.
- **No dramatisation as fact**: nothing from the 2020 series or any film or book. Recreated pages (`items.RecPage`) quote only
  the committee's / RBI's real sentences and are labelled RECREATION; a bank receipt is a GENERIC form labelled ILLUSTRATION
  (no bank name, number or signature); the 23 Apr 1992 report appears only as the dated plain card `F.TOI_CARD` = "A TIMES OF
  INDIA REPORT · 23 APR 1992" (no headline, no masthead, no text of the report).
- **No politics** beyond the dates of laws, committees and reports. No party, minister or politician. (The JPC: only its
  appointment, 7 Aug 1992, may be shown; it is not in the voice.)
- **No mockery** of anyone. Ordinary investors who lost money did nothing wrong: line 71 says it plainly.
- **The crash, honestly** (lines 66-70): the Sensex monthly average fell about 47% (Apr 1992 -> Jul 1993); BSE market value
  about 42% (end-Mar 1992 -> end-Mar 1993); the committee's exposure was about 1% of market value; IIM Ahmedabad's 1992 view
  (panic over 'tainted' shares under the Special Court ordinance) is ATTRIBUTED, not settled.
- **What changed** (lines 88-99): only the RBI's June 1992 rules ("following the initial recommendations of the Janakiraman
  Committee"; no bank-to-bank ready forwards in dated securities from 22 Jun 1992), the Special Court Act (Aug 1992) and the
  committee's recommendations (a central depository) follow from the scam; NSE screens (Nov 1994), DvP (Jul 1995), the
  clearing corporation and depositories (1996), the end of carry-forward (2 Jul 2001) and T+1 (2023) are "IN THE YEARS
  AFTER", never "because of". **SEBI's statutory powers (30 Jan / 4 Apr 1992) came BEFORE the 23 Apr 1992 report** (open
  question C; line 88-89).
- **No advice**: on screen `F.NOT_ADVICE` (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE) and `F.PAST_RESULTS` in VI; RBI, SEBI,
  BSE, NSE, SBI, NHB in plain type only; no logo drawn as artwork; building photos are A LATER PHOTO (NOT 1992), never 1992.
- **Units and dates**: ₹ with crore / lakh crore first; "about $1.2 billion at the time" second (`F.SRC_FRED92`). All ₹ figures
  NOMINAL. The Sensex CLOSES are the committee's (956.11, 4,467.32); the LINE is RBI's MONTHLY AVERAGES: label which is which
  (`F.LINE_NOTE`). Never draw a daily path. The 28 Apr 1992 one-day fall is SECOND: not used.

## Honesty rules (screen)

- **Facts land at once**: a figure is static from its station's arrival (laid out pale / on an unlit tag) and lit on its
  word, or lands with `ctx.Land` (no roll). Water levels, bucket fills and the tube's water front MOVE, but no typed number
  ever passes through a wrong value; a date is never shown next to the wrong figure (the tube's x labels are fixed; its tags
  are the committee's closes, fixed).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule436.py`). Accepted
  exceptions: quotes on RECREATION pages (1F; 2C lines 37-38; 3D), the source name on the dated card "A TIMES OF INDIA REPORT"
  (line 4: the brief's own wording for the card) and IIM Ahmedabad's own words “I OWE YOU SECURITIES!” on their attributed tag
  (line 34, stage 2).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year): after take 1 the years in `text`
  are: take 2 none | take 3 1991, 1992 | take 4 1992, 1992 | take 5 1992, 1992, 1999, 2001, 2003 | take 6 NONE (its dates are
  on screen only). Never put a year in `text` (the voice is frozen anyway).

## The look (details in LAYOUT.md)

**THE ROOFTOPS.** Six flat concrete roofs of six neighbouring Bombay buildings seen from straight above in late-afternoon
sun (one roof = one chapter; rows go DOWN; odd rows run right, even rows left), dark lanes between them. A plumbing failure
told as plumbing: **MONEY = WATER**. Weathered cement screed with expansion joints, whitewashed parapets, an open gutter
along each roof's top edge in which **THE STREAM** (the courier: blue water) advances with the story and pours down a
downpipe over the lane at each turn. Stations are rooftop OBJECTS THAT MOVE AND CHANGE (a clear tube filling along the
Sensex line, capped pipe stubs that unscrew, an open cistern whose compartments fill, open channels whose WIDTH is money a
day, steel buckets, a strongbox, valves for VI); manila tags on string for labels and sources only; cream sign-painting on
the concrete; typed RECREATION pages (Courier Prime). ONE accent **WATER BLUE**. The unit **ONE BUCKET = ₹100 CRORE**. Type:
Anek Latin Condensed (cond / fig), Allerta Stencil (sten), Courier Prime (mono). New for the channel (no roof, concrete,
water-as-money, buckets or gutter courier before; L029's pump-room control wall with glass tanks is a different world).

## Done (stage 4, 30 Dec 2026): chapter 6, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; it holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `make_score.py`, `make_sfx.py`,
`mix_final.py`, `burn_captions_end.py`, `render_final.py` (new; L035's methods, this film's sounds, score and settings),
`sfx_cues.json` / `sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score
stem), `audio/mix.m4a` (all derived; rebuilt by the commands below), `facts.py` (a **STAGE-4 BLOCK** above the "later stages"
line: the first 1,250 lines are byte-identical to stage 3's; a copy in `tools/long_film/L036/facts/stage4_block.py`; no name
bound twice), `items.py` (a "stage-4" section listed in its docstring: `type_fade`, `TurnValve`, `Terminal`, `SlideSlip`,
`CoupledValve`, `DematTank`, `EndCap`, `TracePath`, `LiftSlip`, `NarrowFlow`, `Halo`, `TubeGlow`, `PathGlint`; and ONE change
above it: `draw_text` multiplies its alpha by a module factor that is exactly 1.0 except inside the finale's type fade, so
every earlier frame draws as before (pixel-checked)), `script.json` (hero / typed of lines 88-109 by `heroes36_s4.py`; id /
text / spoken / gap_after of all 109 lines asserted unchanged), `beats.md` (0 warnings), `photos.json` (R6 added; P01's
note now says USED in 3C; both photos used, none removed), `credits.md` (rewritten from the film), `meta.json` (`thumb_t` 2.0
and the thumbnail note only), `LAYOUT.md` (VI and the finale as built), this file. **The voice files are unchanged** (md5 of
`audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json` equal to `voice_hash.txt`). scene.py and chapters 1-5
untouched. Chapter 6 and the finale were built in a scratch copy (`scratchpad/L036/s4/dev/L036_scam_1992`; audio / assets /
fonts symlinked, chapters 1-5 symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (VI · WHAT CHANGED, lines 88-107; roof 6, travelled LEFT; all six stations used)
The module's docstring has every detail. Every figure / date lands on its word; tags arrive on their words.
- **6A (88-89) OPEN QUESTION C · SEBI'S POWERS**: a new stub C (r 195) unscrews on "legal" and is ringed; the tag C ·
  ANSWERED / IN FORCE BEFORE THE NEWS (as stub B in 2C); SEBI ACT, 1992 (NO. 15) / DATED 4 APR 1992 (blue) / IN FORCE FROM 30
  JAN 1992 on "legal"; a painted strip JAN – APR 1992 with posts at 4 APR and 23 APR; 30 JAN · IN FORCE lights (ring, ping) on
  "thirtieth"; under it the 19 days enlarged (leaders from the two posts) as 19 cells that fill on "nineteen": 19 DAYS
  BEFORE THE 23 APR REPORT / 4 APR TO 23 APR 1992 · COMPUTED / 23 APR · THE REPORT. Source SEBI ACT, 1992 (NO. 15) ·
  SEBI.GOV.IN.
- **6B (90-95) NEW VALVES · FROM JUN 1992** (1E's bays BANK A with its box, BANK B with its cash): two pipes between the bays;
  on "banking" a valve is fitted on each (drops in); on "barred" the upper valve turns shut and the bank-to-bank route sinks
  to a dashed ghost: NO BANK-TO-BANK READY FORWARDS / IN DATED GOVT SECURITIES / FROM 22 JUN 1992 · RBI / PER THE COMMITTEE'S
  ADVICE; on "ledger" 5D's hand-kept book lands on the lower pipe and the water runs into it (EVERY G-SEC DEAL VIA SGL /
  SUBSIDIARY GENERAL LEDGER · RBI); on "transfer" a generic SGL FORM slides from A to B along the bays' tops, and only on
  "arrived" does the lower valve open and the water run on to A (PAYMENT ONLY ON RECEIPT OF THE SGL FORM); on "broker" 2A's
  painted BROKER box is drawn above the pipes, tied to both banks by dashed lines only (BROKER'S ROLE: BRINGING THE PARTIES
  TOGETHER); on "computerising" the book turns into a small terminal whose screen rows light (SGL PROCESSING COMPUTERISED / RBI
  COMMITTEE · THIRD REPORT · AUG 1992); on "central" a dashed tank CENTRAL DEPOSITORY is drawn with a dashed pipe from the
  banks (RECOMMENDED / RBI COMMITTEE · 29 APR 1993). Source RBI SUMMARY OF REPO INSTRUCTIONS · 6 AUG 1999. The camera frames the
  upper half for 90-91 and moves down as the rows land (92-95).
- **6C (96-99) IN THE YEARS AFTER** (the label painted at E(96) + 0.05, after the voice says it; THE SOURCES DO NOT TIE THESE TO
  THE SCAM from arrival): a terminal's screen lights on "screen" (NOV 1994 · NSE · SCREEN TRADING); DvP as a coupled valve:
  one wheel lifts two gates and a box of securities (right -> left) and the water (left -> right) pass at the same moment on
  "payment" (DvP lit on "delivery" / RBI, MUMBAI · JUL 1995 / SECURITIES FOR MONEY, AT ONCE); a clearing hub fills on
  "clearing" (APR 1996 · CLEARING CORPORATION (NSCCL)), NOV 1996 · DEPOSITORY: NSDL on "depositories", paper certificates drop
  into a depository tank and dissolve on "demat" (DEC 1996 · DEMAT TRADING BEGINS), a cap is screwed onto the carry-forward
  branch on "end" (2 JUL 2001 · NO NEW CARRY-FORWARD POSITIONS); a tag SEE ALSO / WHAT HAPPENS WHEN YOU BUY A SHARE IN INDIA?
  (L034's title) on "another".
- **6D (100-104) THREE LESSONS** (2A's numbered discs 1 2 3, pale from arrival, lit on "One" / "Two" / "Three"; FOR EDUCATION
  ONLY · NOT FINANCIAL ADVICE top right): 1 a bucket fills from a pipe fed by two tanks (BORROWED? on "borrowed", DIVERTED? on
  "diverted"); a dashed blue trace runs back up the pipe to both tanks on "Ask": TRACE THE MONEY / A BORROWED BOOM CAN REVERSE;
  2 two generic receipts slide aside on "behind": a steel box under one (BACKED), nothing under the other (NOTHING BEHIND):
  CHECK THE BACKING / RECORDS > TIPS on "records"; 3 a dashed place CAS '?' from arrival; a generic depository statement
  (STATEMENT (CAS) · NAME: · HOLDINGS: · AS OF: · ILLUSTRATION: labels only) lands on "Three", its NAME row ringed on "name",
  pinged on "depository's": CHECK YOUR CAS / IT LISTS WHAT YOU HOLD.
- **6E (105-106) THE LIMITS**: 1A's tube again (RBI monthly averages, Jan 1991 - Jul 1993) with its line after Apr 1992 hidden
  under the roof (SEEN IN APR 1992: TO HERE, a dashed post); the rest shows on "hindsight" (HINDSIGHT, THE REST: KNOWN ONLY
  LATER); a valve narrows a flow on "reduced" but the water keeps running (RISK REDUCED,), ringed on "remove" (NOT REMOVED).
- **6F (107)**: PAST RESULTS ≠ FUTURE RETURNS (on "past"); a channel with water to its middle (SO FAR) and dry ahead (AHEAD: NOT
  KNOWN) where a '?' is painted on "future"; FOR EDUCATION ONLY · NOT FINANCIAL ADVICE and ALL ₹ FIGURES NOMINAL from arrival;
  the blue arrow out LEFT at E(107) − 0.6; Veil 0.30; last key E(107) − 0.15. (The brief had 105-107 on 6E: line 107 got its
  own station so no station of the far view is empty and the turn onto U6 is a 5,400-px move like every other turn.)
- `PAYOFF_OVERRIDE[6]` (U6): STOP VI · WHAT CHANGED / BANK-TO-BANK READY FORWARDS BARRED · JUN 1992 / RISK REDUCED, NOT REMOVED.

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(107) + 0.1 (the payoff painted), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63); THE STREAM
  runs on from 6F's dock to the far end of roof 6's gutter (`ctx.extra_keys`), so every gutter carries water.
- The lift-off 459.48 -> 461.53 (= L(108) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  roofscape at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across). Every station's small type fades from t_go + 0.25 (Txt /
  Num get a t_out; every other item's own type through `items.type_fade`; U6's payoff stays to t_go + 0.7); the six chapter
  veils lift at t_go (the roofs read evenly); I .. VI painted small (22 px caps) in the dark left of the roofs.
- Line 108: 1A's tube glows water-blue (`TubeGlow`): from Jan 1991 on "fifty-six", up to the Apr 1992 peak on "sixty-seven",
  down to Mar 1993 on "down" (as far as 1A's water ran), then a soft rest glow; above the world, small: **956** and **4,467**
  (blue, 26 px caps; thin leaders to the committee's closes on the tube) and SENSEX CLOSES · 25 JAN 1991 · 22 APR 1992 (21 px).
- Line 109: a bright pulse runs along THE STREAM in every gutter and down every downpipe from "under" to "held" (`PathGlint`,
  which reads `ctx.stream` when drawn: scene.py builds the stream after the finale); 2B's receipt slips glint once on "nobody"
  (`Halo`).
- From L(108) + 0.1 the closing rows under the world: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE (28 px caps) and ALL ₹ FIGURES
  NOMINAL (22 px) at 6.2 % across, 68 % / 71.6 % down (not words of line 109). Everything left of 54 % (asserted). End
  captions centred under the world at 30 % and kept left of 58 % (`burn_captions_end.py`).
- **End screen measured** (`endcheck35.py`, the right 40 %, full height, every 0.5 s from 461.577 s on `out/final.mp4`): only the
  dark beyond the roofs: the largest local edge 7.1 luminance levels (grain; type gives 100+), mean luminance 10.6.

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_turns.jpg`, `out/review_captions.jpg`): the
  three open questions are answered the same way (a new stub unscrewed and ringed: A by 1D's channels, B in 2C, C in 6A, each
  with its ANSWERED tag); 1E's bays return in 2A, 2B and 6B; 2A's painted BROKER box and numbered discs return in 6B and 6D;
  5D's hand-kept ledger returns in 6B and becomes a terminal; 1A's tube returns in 3B, 4E, 6E and glows in the finale; 1A's
  TOI date returns in 4D and 6A; the stream runs gutter to gutter through all six turns and to the end of roof 6. Every
  U payoff and J numeral reads (the 5 -> 6 turn and J6 -> 6A included). Nothing in chapters 1-5 needed a change.
- `camcmp36.py`: camera, focus and the stream front identical for frames 10,500-11,309 with the placeholder chapter 6 and the
  real one; `pixcmp36.py`: frames 300, 9,000, 11,000, 11,300 pixel-identical (max difference 0) with and without stage 4.

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class and adds placed cues; `make_sfx.py` synthesises the
  rooftop world and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **228 cues** after the word guard (51
  turned down, 7 left out): room 48 (a quiet city roof at dusk: very far traffic, under 1 kHz; 12 s segments every 10 s, from
  the end of line 1), air 46 (camera glides, the lift-off), pour 23 (buckets, tanks, the cistern), tag 19 (manila tags, very
  soft), trickle 14 (pipes and channels filling), pen 10 (a page's first highlight, the ledger), tap 10 (joints, stubs, pipes
  laid), brush 8 (J numerals, brackets, the hatched bay), clunk 8 (strongboxes, valves fitted), tick 7, stamp 6 (the U payoffs),
  gurgle 5 (the stream down the downpipe at every turn), valve 5 (6B's two valves, 5F's wheel, DvP, 6E), drip 2 and capon 1
  (6C), capoff 2 (stubs B and C), relay 2 (the terminals), crow 1 (a far crow in the turn after chapter I). **Lines 84-86 (from
  the whip into 5E to the whip out, 354.9-372.8 s): no effect at all**, only the room tone at 60 %; **lines 66-71**: sparse and
  soft (gains × 0.6, at most one hit every 1.5 s: three tags, one pour, two airs). No sting, no "crime" sound. The first line
  (the hook) is the voice alone: the room fades in as it ends and the score enters after it (with a bed under it Whisper heard
  "Sensex" as "Send 6" in some windows).
- Score (`make_score.py`, made in code): **a sober clarinet-like tone (additive odd partials, a slow 0.45 s attack, a breath,
  a late vibrato) over a gentle walking pulse of muted plucked bass in E minor at 72 bpm (Em - Cmaj7 - Am7 - B), a high sparse
  vibraphone-like ping (low-passed) only on the six payoffs and the resolve**; I bass on 1 and 3, II walking, III a slight lift
  (G - D - Em - C, a second clarinet a third below), IV thinning, V near-still; VI a steady, hopeful turn to G major (G - D -
  Em - C); turns: an open fifth on B (into VI on D); the finale: the pulse stops at the lift-off, a rising clarinet phrase on a
  D pedal, Em under "956, to 4,467", C under "and down again", D under the start of line 109, **G major on "nobody" (468.36 s)**,
  held, 4 dB lower after the voice, faded with the picture. **Calm and level under 66-71** (a held low clarinet and one bass
  note every two bars, the pre-duck held, `mix_final.py`'s steady sidechain key: the score's 2-s windows within 3.3 dB, −46.3
  to −43.0 dB); **under 84-86 a very soft held drone only, 6 dB lower still and level** (−55.5 dB rms, no new attack but the
  drone's slow re-entries). Low-passed at 3 kHz (energy above 4 kHz 2e-8 of the total); 8 dB pre-duck, −20 dB above 650 Hz
  under every word, soft words −12 dB, no note in the 0.45 s before a line. The ducked score stem measures **−35.4 LUFS** under
  the −15 LUFS mix. Not L025-L035's instruments, keys or tempi.
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76, the steady duck key over lines 66-71
  and 84-86; `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07
  --music-eq-dip 4`) -> **−15.0 LUFS integrated, true peak −2.0 dBTP, LRA 2.5, flat factor 0** (no clipping). Per word
  (`word_mask35.py`, voice vs score + effects, 1-4 kHz): **1 of 1,470 words under 8 dB** (line 19's "to", 70 ms, 6.1 dB; heard
  right), 23 under 10 dB. `tools/noise_scan.py out/final_captions.mp4`: **0 / 1910**. The ending: −22 dB rms under the G major
  chord after the voice, −30 dB at 476 s, −46 dB in the last half second: clean.
- Whisper medium.en (beam 5) on the final mix, line by line (`mix_check35.py`; `scratchpad/L036/s4/mix_check2.json`):
  **mean 0.950** (the first mix 0.950 too); every line under 0.97 hears the same in the bare voice (stage 1's list: number
  formats; "IOU" / "RBI" / "IIM" / "CB I" as tokens; 36 "Jana Kirman"; 46 "senseiks"; 45, 52, 59 "core" / "Quarry" for crore;
  58 "Januarys"; 88 "CB" for SEBI; 94 "computerizing"; 98 now heard right, "demat"), except 22, where the MIX is the better one:
  it hears "lent" right while the bare voice is heard "lint" (the score is lower only because of "ReadyForwards" written as
  one token). Line 1 (the hook) hears "SENSEX" in the standard window after the opening fix (0.94: number formats). Lines 22,
  36, 46, 98 sound as stage 1 accepted them. No word masked.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 32 chunks of ~452 frames, a fixed cut at frame 11,309 (376.97 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 16. **Chapters 1-5 (25 chunks, 0-376.97 s) rendered first, while chapter 6 was built**
  (2,479 s on 3 workers); then chapter 6 and the finale (7 chunks, 752 s); joined losslessly and muxed with `audio/mix.m4a` ->
  **`out/final.mp4`: 14,327 frames, 477.57 s (7:57.6), 1920x1080, 30 fps, 2.06 GB**. **3,231 s (54 min) of rendering.** The
  chunks were deleted once `out/final.mp4` existed (disk; `out/final_chunks.json` keeps the plan; `render_final.py` re-renders
  missing chunks, but needs all 32 to join again). After the opening's sound fix the new mix was muxed into both finals (video
  copied, not re-encoded).
- Reviewed on the render: `out/review_sheet24.jpg` (24 frames 8.0 ... 475.6 s), `out/review_stations.jpg` (1A, 1E, 2B, 2C, 2D, 3B,
  3C, 4B, 4C, 4E, 4F, 5A, 5B, 5D, 5E (sober: the name once, in the header), 6A-6F), `out/review_turns.jpg` (every U payoff and J
  numeral, U6, the lift-off, the end screen at 461.6 / 465.6 / 469.2 / 477.0 s), `out/review_captions.jpg` (the burned
  captions, incl. the end screen's, centred under the world). Found and fixed: (1) a caption split a range ("... BADLA PAID 35"
  / "TO 40%."): `burn_captions_end.py` now keeps a number with a following "to" (captions burned after the fix); (2) Whisper
  heard line 1's "Sensex" as "Send 6" in the first mix: the opening is now the voice alone (score and room enter after line 1),
  the mix rebuilt and re-muxed. Nothing visual needed a re-render (the dev probes had already fixed: 6B's lower half empty during
  90-91 (camera framed higher), the RF tag's subs and the SGL FORM under 20 px caps, 6D's statement column empty before line
  104 (a dashed CAS place from arrival), 6D's pans cutting the frame edge (no pans), the CAS form's footer over its last field,
  6C's note at the edge, a source line under the 74 % line, 6B's labels overlapping).
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the world
  at 30 % and kept left of 58 %; a figure never split from its unit or the rest of its range; a chunk wider than 88 % split)
  -> **`out/final_captions.mp4`** (1.63 GB); `out/captions.srt` (216 cues; names and figures as script.json's text: Sensex,
  Janakiraman, RBI, SEBI, SBI, NSE, BSE, IIM Ahmedabad, National Housing Bank, Maruti Udyog, CBI, SGL, demat, badla, ₹3,000 to
  ₹4,000 crore, ₹3,23,363 crore, ₹3,542.79 crore: "crore" everywhere, whatever Whisper hears).

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L036/s4/thumb/cmp540.png`, `cmp_crop540.png`): (a) the hook frame on 1A (2.0, 4.8, 10.4,
  13.3 s), (b) 2C's "kind of paper money" page and receipts loop (150.9, 157.5 s), (c) a 1.19x tighter crop of (a).
  **Chosen: (a) at `thumb_t` 2.0 s**: WHERE DID THE MONEY COME FROM?, the Sensex tube full to the Apr 1992 peak, 956 and 4,467 on
  the committee's dated tags and × 4.67 IN 453 DAYS are the biggest things in the frame: a clear subject and an honest promise;
  everything has been on screen since frame 0 (no '?'), no ping ring (4.8 s has one at 956), no motion, the Times of India card
  not yet there (no newspaper), no person. (b) is unreadable at phone size; (c) reads a little bigger but `tools/film_thumb.py`
  takes a long film's frame as is (time only).
- `python3 tools/film_spec.py films/L036_scam_1992` -> `pipeline/specs/L036_scam_1992.json`, `output/L036_scam_1992.mp4` (re-encoded
  crf 21 from the captioned master: 1.10 GB, 477.57 s, 1920x1080, 14,327 frames), `output/L036_scam_1992_thumb.png` (1440 x 810,
  1.89 MB < 2 MB: film_thumb.py shrank it; looked at), `output/L036_scam_1992_chapters.txt`: **18 chapters, the first at 0:00,
  the shortest 16 s** (stage 1's titles, plain and neutral, no name; the court chapter is "The courts"): 0:00 956 to 4,467 in
  15 months, then the fall · 0:24 Three open questions · 0:44 1991: where bank deposits had to sit · 1:06 Two markets, one
  scale · 1:26 Ready forwards: a pawnbroker's loan · 1:51 How the loan changed shape · 2:09 The bank receipt: a kind of paper
  money · 2:39 Small bank, big receipts · 3:00 The boom: market value x3.56 · 3:32 What the committee traced · 3:55 April
  1992: Rs 649 crore short · 4:22 Musical chairs · 4:38 The fall, on an honest scale · 5:10 What the inquiries found · 5:39 Why
  nobody caught it · 5:55 The courts · 6:18 What changed afterwards · 7:09 What an ordinary investor can take from it.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-01-27T18:00:00Z")` builds it (the 18 chapters, the 2 photo credits with their licence links, the AI line,
  the subscribe line, 4 hashtags; `measure_desc36.py`, `scratchpad/L036/s4/description_final.txt`): **3,531 bytes** (under the
  4,700 asked; meta.json's description unchanged); the localized ones 3,941-4,447 bytes (hi the longest). It keeps the sources
  with their dates, "problem exposure" and what it is not, the computed-figures note, "All ₹ figures are nominal", the
  past-results line and "For education only. Not financial advice."; its first line names no person. The research files are
  untouched.
- Disk: the 720p drafts `out/draft_ch0*.mp4`, the render chunks and the caption burner's parts were deleted; `out/` keeps
  `final.mp4` (2.06 GB), `final_captions.mp4` (1.63 GB), `captions.srt`, the contact sheets and the review sheets.

### Unsure (stage 4)
- **Judged without playback**: the effects and the score by measurement only (levels per section, the voice band per word,
  Whisper on the mix). Whether the clarinet-like tone reads as a soft clarinet / bowed glass rather than an organ, the muted bass
  as a plucked string, and the room tone (far traffic) as a quiet roof rather than rumble, is the owner's ear (`make_score.py`'s
  mix line `C * 0.80 + B * 0.62 + V * 0.42`; `finale._sound` room gain 0.022). The score follows the brief's own example closely
  (E minor, 72 bpm, clarinet-like tone, muted plucked bass, a vibraphone-like ping, G major in VI).
- **6F**: the brief put lines 105-107 on 6E; line 107 got its own station (6F) so the far view has no empty station and the
  turn onto U6 is the usual 5,400 px. 6F holds about 2.2 s.
- **6C's label** IN THE YEARS AFTER repeats line 96's first four words, so (rule 5) it is painted at E(96) + 0.05, after the voice
  says them; during line 96 the station shows THE SOURCES DO NOT TIE THESE TO THE SCAM instead.
- **Rule-5 re-wordings** (the brief's examples repeated the voice): "following the committee's first recommendations" -> PER
  THE COMMITTEE'S ADVICE (the RBI's words are "following the initial recommendations of the Janakiraman Committee"); "in dated
  securities" -> IN DATED GOVT SECURITIES; "delivery-versus-payment" -> DvP; "a central depository" -> CENTRAL DEPOSITORY;
  "paper = what stands behind it" -> CHECK THE BACKING; "your name, your statement" -> CHECK YOUR CAS / IT LISTS WHAT YOU HOLD.
- **6E's hidden line** (SEEN IN APR 1992: TO HERE) is a picture of hindsight: in April 1992 the month's own average was not yet
  complete; the post sits at the Apr 1992 point.
- **6B** shows the June 1992 rules as one picture (two banks, two pipes); the SGL form goes from the seller (A, the bank with the
  securities, as in 1E) to the buyer (B) before B's money moves, as the RBI's instruction reads. The terminal and the NSE
  screen are displays of light dashes, not data.
- **The far view** is small by design (the end screen keeps the world in 6-54 %): the roofs read as I-VI, the glowing tube, the
  lit gutters and the glint; the stations' drawings are specks.
- **Line 1** (the hook): medium.en hears "Sensex" as "Censics / Sun Six" in some windows of the mix while the audio in that
  window equals the voice alone through the same chain to −41 dB (decoder chance, as stage 1 found for line 46); the caption
  reads "Sensex".

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_score.py`, `make_sfx.py`, `mix_final.py`, `burn_captions_end.py`,
  `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`, `out/final_chunks.json`,
  `out/review_*.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/captions.srt`.
- `items.py`: `type_fade`, `TurnValve`, `Terminal`, `SlideSlip`, `CoupledValve`, `DematTank`, `EndCap`, `TracePath`, `LiftSlip`,
  `NarrowFlow`, `Halo`, `TubeGlow`, `PathGlint`; `draw_text`'s factor (1.0 outside the finale's fade).
- `facts.py` STAGE-4 BLOCK (asserted against the research docstring, STORY, TIMELINE and CHANGES): `S6_HEAD_A`, `S6_C_TAG`,
  `S6_ACT_S`, `S6_ACT_D`, `S6_ACT_FORCE`, `S6_DAYS`, `S6_DAYS_S`, `S6_DAYS_SUB`, `S6_STRIP_M`, `S6_MARK_FORCE`, `S6_MARK_ACT`,
  `S6_MARK_TOI`, `S6_SRC_A`; `S6_HEAD_B`, `S6_RF_PIPE`, `S6_RF_TAG`, `S6_SHUT`, `S6_SGL`, `S6_FORM`, `S6_PAY`, `S6_BROKER`,
  `S6_BROKER_BOX`, `S6_COMP`, `S6_DEPO`, `S6_SRC_B`; `S6_HEAD_C`, `S6_NOT_TIED`, `S6_NSE`, `S6_DVP`, `S6_CLEAR`, `S6_DEMAT`,
  `S6_CF`, `S6_FILM`; `S6_HEAD_D`, `S6_LESSONS`, `S6_SRC_Q`, `S6_BACKED`, `S6_CAS_FORM`; `S6_HEAD_E`, `S6_HIND`, `S6_RISK`,
  `S6_PAST`, `S6_SOFAR`, `S6_NOT_ADVICE`; `PAYOFF_OVERRIDE[6]`; `END_FIGS`, `END_FIG_SUB`, `END_ROWS`, `END_NUMERALS`.
- Helpers (in `scratchpad/L036/tools/` and `tools/long_film/L036/`, README updated): `heroes36_s4.py`, `still36.py`, `measure_desc36.py`,
  `camcmp36.py`, `pixcmp36.py`, `checks_lib.py` (skips type faded by `type_fade`), `facts/stage4_block.py`,
  `items/stage4_items.py`; from L035 (already there): `endcheck35.py`, `mix_check35.py`, `word_mask35.py`, `measure_desc35.py`,
  `cuekinds35.py`, `vsheet35.py`, `line_retest35.py`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L036_scam_1992; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix.m4a (then rm $P/audio/duck_key.wav)
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 32 chunks, resumable; joins + muxes -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $P/burn_captions_end.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key, the end-screen caption
placement and the caption fixes, and its `fetch_commons.py credits` would overwrite credits.md.)

### Checked (stage 4; final code, final timing)
- `checks36.py films/L036_scam_1992 375 478 0.1`: **0 findings** (the 5 -> 6 turn, chapter 6, the turn onto U6, the lift-off, the
  end screen). `rule436.py films/L036_scam_1992 1 109`: only the accepted exceptions (line 4's card name; the RECREATION pages of
  lines 26-27, 37-38, 63-64, 73; line 34's attributed IIMA quote); nothing from chapter 6 or the finale. `make_beats.py`: **0
  warnings**. `python3 films/L036_scam_1992/facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`.
- `out/contact_ch06.jpg` (31 stills) and `out/contact_ch07.jpg` (the finale, 10 stills) from the final code; 1080p stills of 6A-6C
  and the far view (`scratchpad/L036/s4/st/`).

## Done (stage 1, 29 Dec 2026)

- `facts.py`: a header (the care rules, the layout of the file), the research file's docstring VERBATIM (every source tag
  [JC] [JC-1] [JC-2] [JC-3] [JC-6] [RBI-REPO-1999] [RBI-DVP-2000] [RBI-GSEC-2002] [RBI-HBS-2004] [RBI-HBS-2005] [IIMA-1992]
  [SEBI-ACT-1992] [SEBI-ABOUT] [SEBI-BROKERS-1992] [SEBI-2001] [SPC-ACT-1992] [SC-POPLI-2003] [TRIB-2018] [AFP-DAWN-2002]
  [ISMR-2000] [NSDL-STORY] [BS-BSE150] [L034-T1] [FRED] [BT-2011] [BS-CRASH-2025] [JPC-1993] [COMMONS]), then **lines 237-740
  of `pipeline/specs/L036_scam_1992_research.py` copied VERBATIM between the ==== markers: THE MODEL BLOCK** (conversions, the
  two markets, the mechanism and the reports' sentences, the amounts, the Sensex, the TIMELINE, CHANGES, the derived values,
  TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by
  line by `assemble_facts36.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` / `inr()` / `cr()`
  (Indian grouping: ₹3,23,363); dated source labels (`SRC_JC1/2/6`, `SRC_JC`, `SRC_IIMA`, `SRC_HBS04/05`, `SRC_REPO99`,
  `SRC_SC03`, `SRC_SEBI`, `SRC_ISMR`, `SRC_FRED92`, `TOI_CARD`, `NOMINAL_ALL`, `COMPUTED`, `RECREATION`, `ILLUSTRATION`,
  `NOT_ADVICE`, `PAST_RESULTS`, `DISCLAIMER`); THE UNIT (`UNIT_S` ONE BUCKET = ₹100 CRORE, `buckets()`, asserted counts: 30-40 vs
  0.5-2 a day, the exposure 35.43, market value ≈ 3,234, SBI 6.49, NHB 4.90); every on-screen string of chapter 1 (`CLOSE_*`,
  `RISE_S` × 4.67, `DAYS_S` IN 453 DAYS, `HOOK_Q`, `HOOK_KICK`, `LINE_NOTE`, `MCAP_FALL_S` −42%, `TOI_SUB`, `month_index()`,
  `TUBE_PTS` / `TUBE_PEAK_I` / `TUBE_MAR93_I` / `TUBE_END_I`, `LOOP_A/B/C`, `SLR_S` / `CRR_S` / `LOW_S`, `SLR_LAB` / `CRR_LAB` /
  `SLR_CODE` / `CRR_CODE`, `LOW_LAB`, `TANK_HEAD`, `PSU_S` / `PSU_SUB`, `WANT_S`, `GSEC_*` / `STOCK_*`, `COST_A_S` 18–20% /
  `COST_B_S` 35–40%, `DOUBLE_S` ≈ 2×, `BADLA_RANGE_S`, `WIDTH_NOTE`, `RF_*`, `NEXT_II`); the voice's figures for chapters II-VI
  asserted now (`FAKE_BR_S`, `MCB_S` / `MCB_BR_S` ₹576 CRORE, `FOREIGN_*` 3% / 68%, `MCAP91_S` / `MCAP92_S`, `AVG_JAN92_S` 2,074 /
  `AVG_MAR92_S` 3,487 / `AVG_APR92_S` 4,131, `TRACED_S`, `SBI_X_S` ≈ 8.7×, `ONE_BROKER_S` 35.6%, `SHORT_S` ₹649 CRORE, `REPAID_S`
  ₹622.72 CRORE, `NHB_S` ₹489.75 CRORE, `REPAY_DAYS` 12, `FALL_AVG_S` −47%, `EXPO_OVER_S`, `EXPO_PCT_S` ≈ 1%, `EXPO_S` ₹3,542.79
  CRORE, `EXPO_USD_S` ≈ $1.2 BILLION, `GROSS_S` ₹4,024.45 CRORE, `CBI_CASES_S` 32, `MARUTI_S` ≈ ₹39 CRORE, `COURT_ROWS`,
  `SC_SPLIT_S` 2–1, `SEBI_DAYS_S`, `RF_BAN_DAYS_S`, `CHANGES_AFTER`, `LESSONS` / `LIMITS` (drafts: stage 4 re-words any that repeat
  3+ spoken words)); `CHAPTERS` (the J plates), `PAYOFF` (the U plates: drafts; a later stage may override one with
  `PAYOFF_OVERRIDE` in its own block), `LEGEND`. `python3 films/L036_scam_1992/facts.py` re-runs every assert. (The FILM BLOCK's
  source is `scratchpad/L036/facts/film_block.py`; later stages add their blocks directly at the END of facts.py, above the
  "later stages" line, and never re-run the assembler.)
- `script.json`: 109 lines in 6 takes (= the 6 chapters; lines 108-109 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 25 `fact_notes` (no new research, care, a source note per line group with tag, date and
  URL, the arithmetic, the chronology, the pronunciation test). Lint: **0 warnings**; `beats.md` timed. Written by
  `make_script36.py` (text / spoken / gap; do NOT re-run), hero / typed by `heroes36.py` (lines 1-27 = what chapter 1 builds,
  28-109 = stage 1's PLAN marked "PLAN": refine them with your own heroes36_sN.py), fact_notes by `notes36.py`.
  **Story** (time only moves forward after the hook; each chapter ends on a hand-off): THE HOOK (1-11: 956 on 25 Jan 1991 ->
  4,467 on 22 Apr 1992, almost five times in about fifteen months; the next day the Times of India item on SBI's shortfall; by
  March 1993 the market had lost about 42% of its value; **OPEN LOOP A**: part of the money came from a market most people
  never see, 15-80 times the share market each day (-> 1D); **B**: an RBI committee called one kind of paper "a kind of paper
  money" (-> II, 2C); **C**: the regulator already had its legal powers before any of this came out, so what fixed it? (-> VI,
  6A)) · I TWO MARKETS (12-27: SLR 38.5%, CRR 25% of new deposits, the committee's 63.5% earning little or nothing; banks and PSUs
  wanting returns; ₹3,000-4,000 crore vs ₹50-200 crore a day; 18-20% vs badla 35-40%, about double; the ready forward / repo as
  IIM Ahmedabad's pawnbroker's loan, usually a fortnight; "the stage was set ...") · II THE PAPER (28-44: the loan changes shape
  in three steps (IIMA); the bank receipt, "something like an IOU"; fake receipts a little more than half (IIMA); the
  committee's "kind of paper money" and "stage army"; one small co-operative bank with < ₹10 crore of assets, ₹576 crore of
  its receipts held by one large bank; four foreign banks with 3% of deposits in two-thirds of the deals; "that bank money was
  looking for somewhere to go") · III THE BOOM (45-55: market value ₹90,836 -> ₹3,23,363 crore; monthly averages 2,074 / 3,487 /
  4,131; everyone felt richer; over ₹433 crore traced into shares; SBI's deals ninefold, 35.6% through one broker; the RBI's
  question) · IV THE BREAK (56-72: enquiries since Jan 1992; 2 Apr; only January's statement; ₹649 crore short; ₹623 crore back
  in two weeks, nearly ₹490 crore of it from seven NHB cheques; one hole filled by opening another; musical chairs; the 23 Apr
  report, the committee a week later; −47% in fifteen months; the exposure about 1% of market value; IIMA's view attributed;
  investors did nothing wrong) · V WHAT WAS FOUND (73-87: "systematic diversion" (May 1992); ₹3,542.79 crore problem exposure
  (Jul 1992), what it is and is not, about $1.2 billion; the Special Court law (Aug 1992), 32 CBI cases; the hand-kept ledger,
  "parking regulations", "no inkling"; the one court outcome, 1999 / 2001 / 2003; "Punishment came slowly. The plumbing changed
  faster.") · VI WHAT CHANGED (88-107: SEBI's powers came first, 19 days before the report; the RBI's June 1992 rules following
  the committee; SGL, pay after the transfer form, brokers only bring parties together; the ledger computerised; a central
  depository recommended; in the years after: NSE screens, DvP, clearing, depositories, demat, the end of carry-forward; the
  share-buying film; three lessons and three limits) · FINALE (108-109: "956, to 4,467, and down again. And under the line,
  paper that promised securities nobody held."). Cut from the researcher's STORY: the 87,271 deals / ₹12.86 lakh crore line
  (asserted, screen only if wanted), the JPC in the voice, the gross ₹4,024.45 crore in the voice (screen only), the fourth
  lesson ("prices fell for everyone": said in line 71 instead).
- **Voice: Chatterbox** (see "The voice" below: built, checked, the doubtful lines re-voiced, FROZEN).
- `meta.json`: title **1992 Scam Explained: How ₹3,500 Crore Slipped Out of Banks** (58 characters; the researcher's idea kept:
  the searchable phrase first, "how" is paid off by chapters I-II (ready forwards routed through brokers, receipts with
  nothing behind them), "slipped out of banks" is the committee's "diversion of funds from the banking system" in plain words,
  ₹3,500 crore is IIMA's "over Rs. 3500 crores" / the committee's ₹3,542.79 crore (line 68 says "over ₹3,500 crore"); no name,
  no "stolen" / "looted" / "losses"), description **2,337 bytes before photo credits and chapters** (summary with search
  phrases, the first line names no one; notes: problem exposure and what it is not, closes vs monthly averages, every computed
  figure, nominal ₹, court outcomes as documented, IIMA's view attributed, what changed and when, SEBI before; 4 short sources
  with dates; "Ordinary investors ... did nothing wrong. Past results do not predict future returns ..."; "For education only.
  Not financial advice."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with the 2 photos and the 18 chapters:
  **3,531 bytes** (limit 5,000). Tags (16; one is "harshad mehta case": the owner may drop it), localizations es / pt / hi / id /
  de / fr (titles 52-59 characters; Hindi in Devanagari with Sensex / RBI / Janakiraman Committee / ready forward (repo) / bank
  receipts in Latin script; no person named), `sources` (8, with URLs), `disclaimer`, `care`, a thumbnail block (the real
  thumbnail is the hook frame; `thumb_t` 2.0 is a placeholder: stage 4 picks a frame on the render with no ping ring crossing
  a tag), `pillar` **markets**, `currency` INR, `airs`, YouTube chapters as `{"title", "line"}` (18, the first at line 1, the
  shortest 16 s), `end_screen` {start 461.577, end 477.577, after line 107}, `lead` 0.4, `tail` 8.094 (set by `set_tail36.py`).
  Generator: `make_meta36.py` (re-run after any timing change: it measures the description).
- `photos.json` + `assets/`: 2 credited photos REUSED from `assets/photos/` (graded `natural`; none used in chapter 1): **P01**
  the BSE tower (Niyantha, CC BY 2.0; a later photo: caption A LATER PHOTO (NOT 1992); planned 3C), **P02** Dalal Street
  (Niyantha, CC BY 2.0; a later photo; `crop` [0.36, 0, 1, 1] keeps two distant pedestrians OUT; planned 4E or 3A). **No new
  photo**: one Commons API request for the RBI building (Sailko, CC BY 3.0) answered 429 (29 Dec 2026 ~22:00 UTC); nothing
  downloaded into the repo. Recreations R0 (the world, the stream), R1 (chapter I's objects). `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the stations per chapter (a plan for II-VI with the
  open loops, the callbacks and where each photo goes), the turns, the finale and the end screen.
- `scene.py` (the scaffold: the look, the board (`items.RoofBoard`), the caption mask (`BoardBand`, top 0.80, which also keeps
  the gutter water), the U-plate payoffs (`PayoffPlate` + `Flash`; `F.PAYOFF_OVERRIDE` honoured), the J numerals
  (`NumeralLit`), the turns (down the downpipe over the lane at zoom 0.48, so roof edges, the lane and the pipe fill the
  frame), THE STREAM (`items.Stream`, built LAST from every chapter's `ctx.hop()` and the turns), placeholders, the placeholder
  finale with the end-screen composition), `items.py` (this film's items; the docstring lists them), `probe_ch.py` (contact
  sheet per chapter; `L036_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-27. See below.

### What chapter 1 contains (`chapters/ch01.py`, roof 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **A (lines 1-5), frame 0** (zoom 0.885 easing to 0.905): painted big WHERE DID THE MONEY COME FROM? (fig 200, cream) and
  THE SENSEX, 1991–93; a CLEAR TUBE laid on painted axes (0-5,000, ticks 1,000-4,000; JAN 1991 · APR 1992 · MAR 1993) bent along
  RBI's MONTHLY AVERAGES (`F.TUBE_PTS`, Jan 1991 -> Jul 1993, only the months the file gives, joined by straight runs),
  already FULL of blue water from Jan 1991 to the Apr 1992 peak at t = 0; the committee's two DAILY CLOSES on manila tags tied
  to the tube (956 · CLOSE · 25 JAN 1991; 4,467 · CLOSE · 22 APR 1992, blue), both on screen at t = 0 and pinged on "fifty-six"
  and "four thousand"; × 4.67 / IN 453 DAYS (right, pinged on "five"); `F.LINE_NOTE` under the axis; on "Times" the dated
  plain card A TIMES OF INDIA REPORT / 23 APR 1992 / A SHORTFALL AT SBI tied by a string to the peak; on "March" the water runs
  DOWN the tube to Mar 1993 and −42% · BSE MARKET VALUE · END-MAR 1992 TO END-MAR 1993 lands on "forty". The tube's last months
  (Apr-Jul 1993) stay EMPTY (a callback for IV: "over the next fifteen months ... 47%").
- **B (lines 6-11)** THREE OPEN QUESTIONS: three capped pipe stubs through the roof (`Stub`, r 205, letters A B C painted on the
  caps), each with a manila tag on a string; the stub lights on its word (A "never", B "paper", C "powers"), the tag's lines
  light on the next beat (A "fifteen": DAILY: 15–80× SHARE TRADING / ANSWERED AT STOP 1D; B "What": THE COMMITTEE'S OWN PHRASE
  / ANSWERED AT STOP II; C "fixed": IN FORCE FROM 30 JAN 1992 / SO WHAT FIXED IT? · STOP VI) and stub C is ringed on "fixed".
  **Stage 2 unscrews B (2C), stage 4 unscrews C (6A)**: draw a new `Stub(x, y, r, t_in, "B", cap_off_t=...)` in the answering
  station and ring it (the caps of 1B stay on: the film moves on). A is answered in 1D (its channels).
- **C (lines 12-16)** A BANK'S DEPOSITS · 1991: an open concrete CISTERN (2300 × 1080) in three compartments by width (38.5 /
  25 / 36.5); the SLR compartment fills with water on "thirty-eight" (SLR · 38.5% · GOVERNMENT SECURITIES · OF ALL DEPOSITS),
  the CRR one on "quarter" (CRR · 25% · CASH AT THE RBI · OF NEW DEPOSITS), both hatched with a bracket under them on
  "sixty-three" (63.5% · LITTLE OR NO RETURN · THE COMMITTEE'S SUM); THE REST stays dark; on "higher" a blue arrow out of
  THE REST (WANTED: A HIGHER RETURN) and on "public" the tag ₹20,700 CRORE · PSU BONDS ISSUED · APR 1986 – MAR 1992; the source
  painted top right (SOURCE: RBI COMMITTEE · FINAL REPORT · 29 APR 1993).
- **D (lines 17-21)** TWO MARKETS, ONE SCALE (the unit introduced): a wide open CHANNEL of government securities (width =
  money a day: 0.16 world px per ₹ crore; ₹3,000 crore = 480 px, a pale band to ₹4,000) pours into a grid of BUCKETS (30 fill
  on "three thousand" .. the line's end, 10 more pale on "four thousand"); a hair-thin channel of shares (8 px, a band to 32
  px) into HALF a bucket on "fifty" (the rest of it and one more bucket pale on "two hundred"); labels left (GOVERNMENT
  SECURITIES · ₹3,000–4,000 CRORE · A DAY · ≈ 12 RBI-APPROVED BROKERS; SHARES · ₹50–200 CRORE · A DAY · ≈ 500 BSE BROKERS); ONE
  BUCKET = ₹100 CRORE; WIDTH = MONEY TRADED A DAY · ONE SCALE; IIM AHMEDABAD WORKING PAPER · 1 SEP 1992; tags 18–20% · MONEY ·
  A YEAR ("eighteen") and 35–40% · BADLA ("thirty"); ≈ 2× on "double".
- **E (lines 22-25)** READY FORWARD (REPO): two painted bays BANK A / BANK B (cream lines like parking bays); a steel STRONGBOX
  (GOVT SECURITIES, padlock) in A, five buckets of CASH in B; the tag A PAWNBROKER'S LOAN · IIM AHMEDABAD WORKING PAPER · 1 SEP
  1992 lit on "Ahmedabad"; on "lends" the cash slides to bank A, on "securities" the strongbox slides to bank B (the loan
  against the pawn); on "fortnight" 14 day ticks fill (≈ 14 DAYS, THEN BOUGHT BACK / AT A FIXED, AGREED PRICE); the padlock is
  ringed on "safety". (Nothing slides back: line 26 starts at 1F.)
- **F (lines 26-27)** the committee's sentence on a typed RECREATION page (Courier Prime, header JANAKIRAMAN COMMITTEE · FINAL
  REPORT, footer RECREATION · FINAL REPORT · 29 APR 1993, tilted 1°), highlighted on "stage", "irregular", "disguised"; NEXT: II
  · THE PAPER and the blue arrow out RIGHT on "transactions"; the station sinks back (Veil 0.30) at E(27) + 0.1. Last key
  E(27) − 0.15.
- Then scene.py's turn: the payoff is painted onto U1 at E(27) + 0.30 (STOP I · TWO MARKETS / BANK MONEY 18–20% · BADLA 35–40% /
  THE STAGE WAS SET, the last line blue), held, the camera follows the downpipe over the lane to J2 (II · THE PAPER · THE BANK
  RECEIPT), whose numeral is re-painted blue at L(28) − 0.30; the stream pours down the same pipe; chapter 2 lands on 2A (a
  placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (32 stills: frame 0, t = 0.0, a still per line at its landed moment, 14.0, 22.0 (the water running
  down the tube), 95.5 (the strongbox sliding)); `out/strips_ch01.jpg` (every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6
  frames each) and 1F->U1->J2->2A (8 frames): no empty frame (props and joints between stations; the turn shows roof edges,
  the lane, the downpipe and the stream pouring down)); two 1080p frames looked at full size (`scratchpad/L036/f_0.2.jpg`,
  `f_90.5.jpg`); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-112.5 s, 3 workers) and frames pulled from it
  (`out/draft_ch01_frames.jpg`).
- `checks36.py films/L036_scam_1992 0 111.5 0.2`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`: 0 warnings.
  `rule436.py films/L036_scam_1992 1 27`: only the accepted exceptions (line 4's card name A TIMES OF INDIA REPORT; the
  RECREATION page's quote in 1F). `python3 films/L036_scam_1992/facts.py`: every assert passes.
- Fixed after the passes: the 4,467 tag touched the question and the 956 tag covered the axis labels (vmax 5,000; tags moved
  above the line); the tube's axis labels collided with the line note; hairline "cracks" in the concrete read as stray chart
  lines (removed); visible tile repetition in the concrete (2300-px tile, gentler mottle, aggregate specks, expansion joints
  between stations); a broom prop read as a rake (removed); 1B's tags ran off the right edge; 1C's 63.5% collided with the
  heading (bracket moved under the cistern), the PSU tag's lines were 10 px (wider tag, shorter lines), the CRR label was under
  20 px (codes SLR / CRR painted above, shorter labels) and "CASH WITH THE RBI" repeated the voice (CASH AT THE RBI); 1D's
  price tags overlapped the unit notes (moved under the shares row), the source line sat under the 74 % line, and the shares'
  range showed 2.5 buckets (fractional ghost: ½ + 1½ pale = 2); 1E's day ticks showed as empty boxes before "fortnight" (they
  now arrive on the word), the strongbox and cash slid back before "safety" so the ring circled nothing (no slide-back), the
  bay labels sat under the box (moved up); a blank TOI card stood for a second before "Times", and in the first 720p draft the
  BADLA, 18–20%, PSU and IIMA tags stood blank before their words (all now arrive on their words); the RECREATION page's header
  and footer were under 20 px (84). The draft was rendered again after these fixes (296 s on 3 workers).

## Unsure (stage 1)

- **The look**: THE ROOFTOPS (concrete roofs, money as water in gutters, buckets) is new for the channel and carries the
  film's idea (a plumbing failure; "the fix was plumbing too"). It is warm grey and quiet by design (sober, not a crime drama);
  the blue water is the only colour. The owner may want to look at frame 0, 1D (channels and buckets) and the turn.
- **Water blue** as the one accent: never a gain / loss colour; it means money (and the key figure).
- **1D's channel widths** are on one linear scale of money traded a day (0.16 px per ₹ crore), so the shares' channel is 8-32
  px wide against 480-640: true to scale, hair-thin by design. The buckets carry the same comparison countably (30-40 vs ½-2).
- **1C's cistern** shows the committee's own sum (38.5% SLR + 25% CRR = 63.5%) as compartments "of deposits", though the CRR
  was 25% of NEW deposits; the labels say OF ALL DEPOSITS / OF NEW DEPOSITS and THE COMMITTEE'S SUM.
- **1E's ready forward** is an ILLUSTRATION (two bays, a generic strongbox, five buckets: no amount); the five buckets are not
  a figure.
- **The TOI card** follows the brief's wording (A TIMES OF INDIA REPORT / 23 APR 1992) plus A SHORTFALL AT SBI (the committee's
  description of the item, not the report's text). rule436 lists "A TIMES OF INDIA REPORT" against line 4 (accepted: a source
  name).
- **Words**: 1,471 spoken (number words counted) / 1,324 written, a little over the 1,250-1,450 guide; the film is 7:57.6
  (target 7-9 min). Stage 3 has the most words (460).
- **Voice, accepted by sound** (see "The voice"): Janakiraman heard "Jana Kirman / John Akiraman" (the sound is right);
  "demat" heard "demand / to match" (line 98: an English model's guess at an Indian term); "Maruti Udyog" heard "Maruti Ujog";
  "badla" heard "Badla / Bodla"; "crore" heard "core / Quarry" (lines 45, 52, 59; as L034 / L035 accepted); line 22 "lent" heard
  "lint" by medium.en only; line 46 "Sensex" heard "senseiks" by medium.en only (small.en exact). Stage 4 should listen once to
  lines 22, 36, 46 and 98 in the mix.
- Photos: none in chapter 1 (the brief allows 2-5); 2 reused credited photos are planned for III-IV; no new photo (Commons 429).
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only for film stages): add "THE ROOFTOPS: six concrete
  Bombay roofs from above in late sun, money as blue water in the gutters, buckets (1 bucket = ₹100 crore), manila tags, cream
  sign-painting (L036)" when the film ships.

## Done (stage 2, 29-30 Dec 2026): chapters II-III

- `chapters/ch02.py` (roof 2, y 4,800, travelled LEFT: 2A..2F at x = 27,000 ... 0) and `chapters/ch03.py` (roof 3, y 9,600,
  RIGHT: 3A..3F at x = 0 ... 27,000); each module's docstring lists its stations. All six stations of each roof are used; each
  is laid out on arrival (bays, pipes, pages, PALE empty buckets / fields / channels, "?" figures) and things light on their
  words; tags ARRIVE on their word (no blank tag stands waiting); every station calls `ctx.hop`; each chapter ends with the
  blue arrow out (2F LEFT, 3F RIGHT) and a `Veil` 0.30 at E + 0.1. First keys L(28) + 0.5 / L(45) + 0.5, last keys E(44) − 0.15
  / E(55) − 0.15; 2A holds to E(32) + 0.2 so the lifted strongbox is seen before the move to 2B.
- **Objects that move and change** (tags only for labels and sources): a direct pipe that turns to a ghost while a new route
  draws on through a BROKER box, three numbered joints, a cheque dropping into the broker's bucket, a strongbox lifting away, a
  receipt form laid into an empty bay, receipt slips going hollow, a stub unscrewing, slips going round a pipe loop past a
  counting gate with a tally, a tiny tank beside 5.76 buckets, two 100-cell grids filling, a channel speeding up with floating
  receipts; a bucket field filling, 1A's tube refilling month by month, a second field rising 3.56× beside the first, a glint over
  every bucket, six account tanks draining into one pipe and 4.33 buckets, a channel 8.7× wider filling, a wedge sliding out of a
  round tank. **Camera moves that reveal**: **2D** arrives pushed in (zoom 1.6) on the tiny co-op tank and pulls back on
  "large" to the 5.76 buckets on one scale; **3C** arrives pushed in (1.45) on the 1991 field and pulls back on "market" as the
  1992 field rises beside it. (A push-in on 2C's page was tried and dropped: any frame tight enough cut stub B or the loop at
  its edge.)
- `facts.py` **STAGE-2 BLOCK** at the end (above the "later stages" line; the MODEL BLOCK and stage 1's FILM BLOCK untouched:
  the first 1,025 lines are byte-identical to stage 1's; `scratchpad/L036/facts/facts_stage1_backup.py`): `S2_STEPS`,
  `S2_STEP_HEAD`, `S2_CHEQUE_PAY`, `S2_IOU_Q` / `S2_IOU_SUB`, `S2_HALF_S` (> ½) / `S2_HALF_LAB` / `S2_TOTAL_LAB`, `S2_BR_SLIPS`
  16 / `S2_BR_EMPTY` 9, `S2_B_TAG`, `S2_MCB_B` 0.1 / `S2_MCB_BR_B` 5.76 / `S2_MCB_X_S` > 57× / `S2_MCB_EXACT_S` / `S2_MCB_SRC`,
  `S2_DEP_CELLS` 3 / `S2_DEAL_CELLS` 68 / `S2_DEP_S` / `S2_DEAL_S` / `S2_DEALS_NOTE`, `NEXT_III`, `S3_MCAP91_B` / `S3_MCAP92_B` /
  `_S` (≈ 908 / ≈ 3,234 BUCKETS), `S3_MCAP_X_S` × 3.56, `S3_FIELD_COLS` 42, `S3_MAR91_I` / `S3_JAN92_I` / `S3_MAR92_I`,
  `S3_AVG_TAGS`, `S3_TRACED_B` 4.33 / `S3_TRACED_S` > ₹433 CRORE / `S3_TRACED_WORDS` (asserted verbatim in the research docstring)
  / `S3_ACCOUNTS` 6, `S3_SBI_APR91_S` / `S3_SBI_MAR92_S` / `S3_SBI_PART_S`, `S3_ASK_D` 2 APR 1992 (asserted in TIMELINE),
  `NEXT_IV`. `python3 films/L036_scam_1992/facts.py`: every assert passes.
- `items.py`: the stage-2 items (see "ctx" below) and one optional argument on stage 1's `Buckets` (`empty_rgb`, default
  unchanged: chapter 1 renders exactly as before). `script.json`: hero / typed of 28-55 (`heroes36_s2.py`; the voice fields of
  all 109 lines asserted unchanged); `make_beats.py`: 0 warnings. `photos.json`: R2, R3. `credits.md`: R2, R3, P01 used in 3C.

### What chapter 2 contains (`chapters/ch02.py`)

- **A (28-32) A READY FORWARD, RE-ROUTED** (ILLUSTRATION · NO REAL BANK): 1E's bays BANK A (the strongbox GOVT SECURITIES) and
  BANK B (six buckets of cash) with a DIRECT pipe between them; on "change" it sinks to a dashed ghost and a new route draws on
  from B's bay down into a BROKER box (the broker's own bucket in it) and on to A's bay; on "three" three numbered joints appear
  pale (the tag THREE STEPS · IIM AHMEDABAD WORKING PAPER · 1 SEP 1992 arrives on "Ahmedabad"); joint 1 lit on "through"
  (water runs from B down to the broker: VIA A BROKER); a generic cheque PAY: BANK A slides in on "cheque" and drops into the
  broker's bucket on "broker's" (joint 2, the bucket fills: CHEQUE TO THE BROKER; the pipe on to A stays DRY); joint 3 on
  "dropped": the strongbox lifts away (NO SECURITY DELIVERED).
- **B (33-35) THE BANK RECEIPT (BR)**: the lender's bay BANK B · THE LENDER with a dashed outline SECURITIES DUE; on "bank" a
  GENERIC form is laid in (BANK RECEIPT (BR) · RECEIVED: Rs. · SECURITIES: · HELD FOR THE BUYER · ILLUSTRATION · NO REAL BANK:
  labels only); IIMA's own words on a tag on "I O U" (“I OWE YOU SECURITIES!” · THE BR, IN THEIR WORDS · IIM AHMEDABAD · 1 SEP
  1992); 16 slips of THE TOTAL AMOUNT with a HALF mark: 9 go hollow on "more", > ½ · FAKE RECEIPTS: NOTHING BEHIND THEM · IIM
  AHMEDABAD'S ESTIMATE on "half".
- **C (36-39) OPEN QUESTION B ANSWERED**: the committee's sentence (`F.PAPER_MONEY`, whole) on a RECREATION page (JANAKIRAMAN
  COMMITTEE REPORT / RECREATION · FINAL REPORT · 29 APR 1993); a new stub B unscrews on "became", ringed, tag B · ANSWERED /
  THE BANK RECEIPT; "kind of paper money" highlighted on "kind", "a stage army of soldiers" on "stage"; THE STAGE ARMY (STAGE
  ARMY: THE COMMITTEE'S IMAGE · EACH TANK = A BANK): five numbered receipt slips go round an oval pipe through four unnamed bank
  tanks from "circulated"; from "same" a tally board (TIMES COUNTED) adds a mark at every pass of the gate (no number).
- **D (40-42) ONE SMALL BANK'S PAPER**: arrives pushed in on a CO-OP BANK bay with a tiny square tank (true scale: a tenth of
  one bucket's water); < ₹10 CRORE · ALL ITS ASSETS lands on "ten" (ringed); pulls back on "large": a LARGE BANK bay, 5.76
  buckets fill and ₹576 CRORE · THE CO-OP'S RECEIPTS AND SGL FORMS lands on "five"; ONE BUCKET = ₹100 CRORE · ONE SCALE; > 57× ·
  COMPUTED on "fifty"; the tank ringed again on "small"; source RBI COMMITTEE · ASSETS: 31 MAY 1992 · ₹575.90 CRORE: JUL 1992.
  Both banks unnamed.
- **E (43) 4 BANKS, ALL FOREIGN · THE REPORT'S GROUPING** (RBI JANAKIRAMAN COMMITTEE · SECOND REPORT · JUL 1992): two 100-cell
  grids; 3 cells fill and ≈ 3% (OF BANK DEPOSITS · 1990–91) lands on "three"; 68 fill and ≈ 68% (OF DEALS EXAMINED · 1 APR 1991
  – 23 MAY 1992) on "two-thirds". No bank named.
- **F (44)** a wide channel fed by three pipes carries the water and floating receipt slips LEFT and speeds up (streaks) on
  "somewhere"; NEXT: III · THE BOOM / 1991 – APR 1992; the arrow out LEFT. Then scene.py's turn (U2: STOP II · THE PAPER /
  RECEIPTS FOR SECURITIES NOBODY HELD / A KIND OF PAPER MONEY), the downpipe, J3.

### What chapter 3 contains (`chapters/ch03.py`)

- **A (45) BSE MARKET VALUE**: a field of ≈ 908 buckets (38 columns, pitch 40) laid out as pale empty rims, filling bottom-up
  as ₹90,836 CRORE (END-MAR 1991) and ≈ 908 BUCKETS land on "ninety thousand"; ONE BUCKET = ₹100 CRORE; ALL SHARES LISTED ON
  THE BSE; BSE MARKET VALUE, END-MARCH · RBI HANDBOOK 2004.
- **B (46-48) 1A's TUBE AGAIN** (THE SENSEX, MONTHLY AVERAGES · RBI HANDBOOK OF STATISTICS 2005): `SensexTube` with
  `F.TUBE_PTS` on the same axes (JAN 1991 · APR 1992 · MAR 1993; 0-5,000) at x − 1600 .. x + 1500, y − 480 .. y + 520; water to
  Mar 1991 on arrival, climbing month by month from "kept" to Jan 1992, then to Mar 1992 on "March"-"three", Apr 1992 on
  "April"-"four thousand"; the tags 2,074 · JAN 1992 · MONTHLY AVG ("above"), 3,487 · MAR 1992 ("three"), 4,131 · APR 1992 (blue;
  "four thousand") each arrive with their own month, pinged; LINE AND TAGS: MONTHLY AVERAGES OF DAILY CLOSES. The empty tube
  after Apr 1992 stays (pale).
- **C (49-50) ONE YEAR LATER, ONE SCALE**: two `BucketField`s (42 columns, pitch 16): 1991 (≈ 908, ₹90,836 CRORE) and 1992 (≈
  3,234); arrives pushed in on the 1991 field, pulls back on "market" as the 1992 field fills upward; ₹3,23,363 CRORE (Indian
  grouping) lands on "three lakh", ≈ 3,234 BUCKETS, × 3.56 · COMPUTED · IN ONE YEAR on "three and"; P01 pinned (two tacks), tag A
  LATER PHOTO (NOT 1992) / BSE TOWER, MUMBAI / PHOTO: NIYANTHA · CC BY 2.0; a glint sweeps every bucket on "felt" (twice).
- **D (51-52) WHAT THE COMMITTEE TRACED**: a RECREATION page with an EXCERPT of the committee's words (`F.S3_TRACED_WORDS`,
  "..." both ends; RECREATION · EXCERPT · 29 APR 1993); six square tanks BROKER ACCOUNTS · 6 BANKS drain into one pipe on
  "traced" (TRACED); 4.33 buckets fill and > ₹433 CRORE lands on "four hundred" (the page line highlighted); USED TO BUY SHARES ·
  DEBENTURES · MF UNITS on "shares".
- **E (53-54) SBI · SECURITIES DEALS A MONTH**: two channels on one width scale (0.06 px per ₹ crore a month): APR 1991 ≈ ₹1,000
  CRORE (lit on "monthly") and MAR 1992 (a dry cement channel 8.7× wider, filling on "grew"; ≈ ₹8,700 CRORE and ≈ 8.7× · COMPUTED ·
  WIDTH = DEALS A MONTH on "ninefold"; RBI COMMITTEE · FIRST REPORT · 31 MAY 1992); a round tank whose 35.6% wedge slides out on
  "third": 35.6% · OF SBI'S G-SEC DEALS, 1991–92 · VIA A SINGLE BROKER · ₹17,300 OF ₹48,562 CRORE · 29 APR 1993. The broker is
  not named.
- **F (55)** a generic strongbox stencilled SBI with a tag INVESTMENT STATEMENT? / THE RBI ASKS SBI · 2 APR 1992 / RBI COMMITTEE
  · 31 MAY 1992, arriving on "asked" (the padlock ringed); NEXT: IV · THE BREAK and the arrow out RIGHT on "list". Then the turn
  (U3: STOP III · THE BOOM / MARKET VALUE ₹90,836 TO ₹3,23,363 CRORE / × 3.56 IN A YEAR), J4.

### Checked (stage 2; final code, final timing)

- `out/contact_ch02.jpg` and `out/contact_ch03.jpg` (a still per line + extras at every move and landing); `out/strips_ch02.jpg`
  (1F -> U1 -> J2 -> 2A, every move 2A -> 2F, 2F -> U2 -> J3 -> 3A) and `out/strips_ch03.jpg` (every move 3A -> 3F, the 3C
  pull-back, 3F -> U3 -> J4 -> 4A): no empty frame, the turns clean; 1080p sheets of every station and of every moment a figure
  lands (scratch, looked at: "?" until the word, then the figure, never an in-between value; each month tag lands with its own
  month); the 720p drafts with the voice **`out/draft_ch02.mp4`** (109.0-180.0 s) and **`out/draft_ch03.mp4`** (177.5-236.5 s)
  with frames pulled from them (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`). Every W() of both chapters was
  checked against the heard word (words.json).
- `checks36.py films/L036_scam_1992 0 237 0.1`: **0 findings**. `rule436.py films/L036_scam_1992 1 57`: only the accepted
  exceptions (line 4's card name; 1F's page; line 34's attributed IIMA quote; 2C's page in lines 37-38). `make_beats.py`: 0
  warnings. `facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`.
- Fixed after the passes: the 2A joints floated over the empty roof before the new route was drawn (they now arrive on
  "three"); the IIMA tag covered the ILLUSTRATION note; the broker's bucket sat off the pipe and under the BROKER label, and the
  cheque crossed the label (box re-laid: bucket on the pipe, label under it); GOVT SECURITIES and the 3B tag subs were under 20 px
  caps (box 800 wide; tags 960); the lifted strongbox was seen for 0.5 s before the whip (2A now holds to E(32) + 0.2, the lift
  takes 0.75 s); blank tags stood before their words (now arrive on them); 2B's lender label touched the bay label; the "SECURITIES
  DUE" ghost showed through the landing form; the 2C page header overran the page and its last line ("larger amounts.") was cut
  (lead 1.45, shorter header); the stage-army loop was crowded (bigger loop, smaller tanks and slips, 5 slips, faster laps so the
  tally visibly counts again and again); 3B's MAR tag sat on the source line; 3C's right column was cut at the frame edge during
  the push-in (it now arrives with the pull-back); empty buckets, fields, grid cells and the dry channel read as dark holes (all
  pale dry steel / cement now); 3E's wedge was hard to see (rest dimmed, wedge outlined, 110 px gap); the glint was invisible
  (screen-blended sheen); "OVER ₹433 CRORE" was flagged by make_beats as typed and spoken (now > ₹433 CRORE); "INTO SHARES ·
  DEBENTURES" repeated the voice (USED TO BUY ...); W(48, "four") matched "three thousand FOUR hundred" (now "four thousand");
  2B's slips were relabelled as THE TOTAL AMOUNT (IIMA's share is of the scam's total, not of all receipts) and 2E's grid labels
  say OF BANK DEPOSITS / OF DEALS EXAMINED (the report's statistics).

### For stage 3 (and 4), from stage 2

- **Timing unchanged** (the voice is final). Chapter 4 starts at L(56) = 235.85; the 3 -> 4 turn lands on J4 at L(56) − 0.45;
  the first key is due at L(56) + 0.45 .. 0.55 on 4A (x 27,000, y 14,400; row 4 travels LEFT; arrows out point LEFT).
- **Callbacks now on screen / ready**: (a) stub B is unscrewed (2C); stub C stays for 6A (`Stub(x, y, r, t_in, "C",
  cap_off_t=, lit_t=t_in)` + `Ring`; the cap slides r × 2.6 to the RIGHT: keep that space free); (b) **1A's tube** was drawn
  again in 3B (water to Apr 1992): 4E can draw it once more with the same arguments (rect x − 1600 .. x + 1500, y − 480 .. y + 520,
  vmax 5,000, `F.TUBE_PTS`, `m1=F.TUBE_END_I`, x labels JAN 1991 / APR 1992 / MAR 1993) with `fills` from index 15 down and on to
  Jul 1993 (−47%); (c) the market-value **field** of 3C (`BucketField(x0, y_bot, F.buckets(F.mcap[1992]), 42, 16, ...)`: 672 ×
  1232 world px) is the honest scale for 4F: the exposure's 35.43 buckets beside it on the same pitch (≈ 1%); (d) `SquareTank`
  draws tiny true-scale amounts, `SliceTank` a share of a whole (NHB's 85% of the repayment if wanted), `Grid100` percentages,
  `PipeRun` + `Joint` a route (NHB's tank -> SBI's hole in 4B), `ArmyLoop` a ring of tanks with things moving round (musical
  chairs, 4C: the "hole" could travel round as a slip; never imply anything about any bank today), `Cheque` (NHB's seven cheques:
  keep the slip generic, e.g. pay=F-sourced text only), `LiftBox`, `ReceiptForm`.
- **3F ends on SBI's strongbox and INVESTMENT STATEMENT? · 2 APR 1992**; line 57 says "for its investment statement": 4A must not
  type that phrase (rule 5) and can reuse the dated request as a tag (the strongbox can return in 4B with its hole).
- **Rule 5 habits**: rule436 strips digits, but make_beats checks typed phrases (3+ words, split at · , ; +) against the line's
  text literally ("OVER ₹433 CRORE" was flagged). Phrases that tripped or would trip here: "four foreign banks", "one large bank",
  "one small co-operative bank", "of the deals", "bank to bank", "a stage army", "into shares, debentures", "brokers' accounts at
  six banks", "through one broker", "monthly securities deals", "the lender got". Stage 3 has the most words (460, lines 56-87,
  including line 84's court facts): check every label against its own line.
- **Sizes**: a Tag sub at 84 needs a tag about 270 + 0.38 × 84 × characters wide (else it shrinks under 20 px caps); a stencil
  label in a StrongBox needs w ≥ 770 for 15 characters; mono page text 80 with `lead=1.45` fits 8 lines in a 1300-tall page.
- **Pale, not dark**: empty buckets `Buckets(..., empty_rgb=(126, 130, 132))`, `BucketField` empties, `Grid100` cells,
  `FlowChannel(..., dry_rgb=(126, 130, 132))` (a cement floor). Dark only where "empty" is the point (2A's dry pipe to A).
- **Sound cues from stage-2 items** (for stage 4): 'drop' (Cheque, ReceiptForm), 'pencil' (PipeRun draw-on, SlipRow, RecPage),
  'slide' (PipeRun flow, LiftBox, SliceTank, FlowChannel), 'pop' (Joint, Tag), 'tick' (ArmyLoop tally, Grid100, BucketField,
  SquareTank, Buckets). Good fits: water filling a pipe, a slip dropping into a steel bucket, a strongbox lifted off concrete, a
  cap unscrewing, paper slips fluttering round a loop.
- **Speed**: a contact sheet of a chapter ~5 s; checks36 over 0-237 s a few seconds; the drafts: ch02 ~280 s, ch03 196 s on 3
  workers at 720p (logs `scratchpad/L036/draft_ch02.log`, `draft_ch03.log`). `out/draft_ch01.mp4` is kept (stage 4 may delete it).

### Unsure (stage 2)

- **2A's cheque** reads PAY: BANK A. With stage 1's 1E roles (B lends the cash, A pawns its securities) the cheque made out to a
  bank is the lender's payment to A, credited to the broker; the brief's sketch said "a cheque to BANK B". 2A is labelled
  ILLUSTRATION · NO REAL BANK, and the loan ends in the broker's bucket with the pipe to A dry (IIMA: the RF "had to become an
  unsecured loan to a broker").
- **2B**: "a little more than half" is drawn as 9 of 16 slips of THE TOTAL AMOUNT (≈ 56%) and labelled > ½ (no number). The
  form's HELD FOR THE BUYER paraphrases the committee's BR definition on a generic illustration.
- **Line 34** shows IIMA's own words “I OWE YOU SECURITIES!” on their tag while the voice says them (an attributed quote,
  accepted like the RECREATION pages; the owner may prefer the tag to read THE BR, IN THEIR WORDS only).
- **2D**: the tank is a tenth of a bucket's water for "less than ₹10 crore" (an upper bound); ₹576 CRORE is the report's
  ₹575.90 crore (both on screen). **2E**: whether the committee's 67.68% is by number or value is not in the research: the screen
  says OF DEALS EXAMINED only.
- **3C**: 3,234 buckets at pitch 16 read as a fine texture (one station cannot hold them larger); the glint is a sheen.
- **3D**: the page EXCERPT stops before the committee's clause about ₹408 crore used "to fund losses of banks" (not in the voice).
- 2F is mostly a channel (a 2-s hand-off) and 3F holds about 1.9 s before the turn.

## Done (stage 3, 30 Dec 2026): chapters IV-V

- `chapters/ch04.py` (roof 4, y 14,400, travelled LEFT: 4A..4F at x = 27,000 ... 0) and `chapters/ch05.py` (roof 5, y 19,200,
  RIGHT: 5A..5F at x = 0 ... 27,000); each module's docstring lists its stations and the CARE rules it applies. All six
  stations of each roof are used; each is laid out on arrival (bays, dashed slots, pale rims, dashed card places, "?" figures)
  and things light on their words; tags ARRIVE on their word; every station calls `ctx.hop`; 4F ends with the arrow out LEFT,
  5F RIGHT, and a `Veil` 0.30 at E + 0.1. First keys L(56) + 0.5 / L(73) + 0.5; last keys E(72) − 0.15 / E(87) − 0.15.
  **Line 62 moved from 4C to 4B** (the hole visibly moves from SBI's bay to NHB's in the same picture); 4C is lines 63-64.
- **Camera moves that reveal**: **4F** arrives pushed in (zoom 2.0) on a framed cluster of 35.43 buckets beside 3C's field and
  pulls back on "rupees" (287.45 -> 288.35) so ≈ 1% lands on "one" with the whole field in view; 4B and 5D shift the light /
  frame from one side to the other as the story moves; 5E rests (identical keys).
- `facts.py` **STAGE-3 BLOCK** at the end (above the "later stages" line; everything above it byte-identical to stage 2's,
  backup `scratchpad/L036/s3/facts_stage2_backup.py`; a copy of the block in `tools/long_film/L036/facts/stage3_block.py`):
  `_f2()`, 4A `S4_HEAD_A`, `S4_ENQ_S`, `S4_ASK_S`, `S4_ONLY_S`, `S4_MONTHS`, `S4_MONTH_STRIP`, `S4_SRC_A`; 4B `S4_SHORT_B` 6.49 /
  `S4_REPAID_B` 6.23 / `S4_NHB_B` 4.90, `S4_SHORT_S`, `S4_REPAID_S` ≈ ₹623 CRORE PAID BACK, `S4_REPAID_SUB`, `S4_NHB_S`,
  `S4_CHEQUES` 7, `S4_NHB_SUB`, `S4_HEAD_B`; 4C `S4_CHAIRS_QUOTE` (MUSICAL_CHAIRS verbatim), `S4_CHAIRS_TAG`, `S4_CHAIRS_NOTE`,
  `S4_CAUGHT_S`; 4D `S4_DAYS`, `S4_WEEK_S` 7 DAYS, `S4_COMMITTEE_S`, `S4_TOI` (1A's card); 4E `S4_FALL_S` ≈ −47%, `S4_FALL_SUB`,
  `S4_AVG_JUL93_S` 2,190, `S4_AVG_TAGS`; 4F `S4_EXPO_B` 35.43, `S4_EXPO_B_S`, `S4_EXPO_GT_S` > ₹3,500 CRORE, `S4_PCT_NOTE`,
  `S4_EXPO_LAB`, `S4_MCAP_LAB`, `S4_PCT_LAB`, `S4_IIMA_TAG`, `S4_TAINTED_S` / `S4_TAINTED_SUB`, `S4_KIND_S`, `NEXT_V`; 5A
  `S5_DIV_QUOTE` (DIVERSION verbatim), `S5_DIV_FOOT`, `S5_DIV_LABS`; 5B `S5_PARTS` (JC2_PARTS), `S5_EXPO_LAB`, `S5_GROSS_NOTE`,
  `S5_BAY`, `S5_OUT_S` / `S5_BACK_S`, `S5_NOT_HEAD` / `S5_NOT`, `S5_USD_S` / `S5_USD_SUB`; 5C `S5_ACT_HEAD`, `S5_ACT_D`,
  `S5_ACT_FORCE`, `S5_WINDOW`, `S5_WIN_M`, `S5_CASES` 32, `S5_CASES_LAB`, `S5_CASES_SRC`; 5D `S5_HEAD_D`, `S5_LEDGER_HEAD`,
  `S5_MANUAL`, `S5_PARKING_WORDS` (asserted verbatim in the research docstring), `S5_NOPARK`, `S5_IMAGE_LAB`, `S5_FINE`,
  `S5_INKLING` / `S5_INKLING_SUB`; 5E `S5_COURT_HEAD`, `S5_COURT_CARDS` (asserted against F.COURT_ROWS), `S5_COURT_DATES`,
  `S5_COURT_YEARS`, `S5_COURT_SRC`; 5F `S5_SLOW` / `S5_FAST`, `S5_CAL_YEARS`, `S5_SLOW_NOTE`, `S5_FAST_NOTE`, `NEXT_VI`;
  **`PAYOFF_OVERRIDE` {4, 5}** (IV: STOP IV · THE BREAK / ₹649 CRORE SHORT AT SBI · APR 1992 / SENSEX MONTHLY AVG ≈ −47%; V: STOP V
  · WHAT WAS FOUND / PROBLEM EXPOSURE ₹3,542.79 CRORE · JUL 1992 / THE PLUMBING CHANGED FASTER). `python3 facts.py`: every
  assert passes.
- `items.py`: the stage-3 items at the end, listed in its docstring ("Added in stage 3"): `SlotBuckets`, `SlipTrain`,
  `ChairsRing`, `PaperSlot`, `EmptyBox`, `HandLedger`, `HatchBay`, `TicketSlip`, `CourtCard`, `FileGrid`, `FlipCalendar`,
  `ValveWheel` (stage 1-2 items untouched: chapters 1-3 render as before). `script.json`: hero / typed of 56-87
  (`heroes36_s3.py`; the voice fields of all 109 lines asserted unchanged); `make_beats.py`: 0 warnings. `photos.json`: R4, R5;
  **P02's crop changed** to [0.55, 0.30, 1.0, 0.80] (stage 1's crop still showed a small pedestrian near the far entrance; no
  person now) and `assets/prep/photos/` re-made (`prep_assets.prep_photos` only; P01 unchanged). `credits.md`: P02 used in 4E,
  R4, R5.

### What chapter 4 contains (`chapters/ch04.py`)

- **A (56-58) SBI'S BOOKS · APRIL 1992**: a painted month strip JAN 1992 · FEB · MAR · APR; the blue arrow RBI ENQUIRIES SINCE JAN
  1992 draws along it on "January"; a pin at 2 APR and the tag 2 APR 1992 / THE REQUEST TO SBI on "second"; 3F's strongbox SBI
  and three dashed statement slots (JAN / FEB / MAR 1992, "?"): only the JAN sheet is laid in on "January's" (ringed; ONLY
  JANUARY'S STATEMENT). Source RBI COMMITTEE · FIRST REPORT · 31 MAY 1992.
- **B (59-62) SBI'S HOLE · APRIL 1992**: bays SBI and NHB (plain stencils; NHB lights on "National"); 6.49 dashed bucket slots in
  SBI's bay, ₹649 CRORE SHORT on "six"; 6.23 buckets pour in on "six hundred twenty-three" (≈ ₹623 CRORE PAID BACK · ₹622.72 CRORE ·
  13–24 APR 1992; 0.26 stays dashed); on "four hundred ninety" 4.90 of them are ringed and ₹489.75 CRORE lands; on "traced" a
  pipe draws on from NHB's bay and seven small numbered generic cheque slips ride it (TRACED TO SEVEN NHB CHEQUES); NATIONAL HOUSING
  BANK (NHB) is painted under its bay at E(61) + 0.1 (after the voice says the name: rule 5); on "opening" NHB's 4.90 buckets
  drain (pinged): the hole has moved. Source RBI COMMITTEE · FINAL REPORT · 29 APR 1993.
- **C (63-64) MUSICAL CHAIRS · THE COMMITTEE'S IMAGE**: its sentence on a RECREATION page (an excerpt, 29 Apr 1993; highlighted on
  "musical", "moved", "detected"); a ring of six unnamed tanks on a pipe loop (EACH TANK = A BANK · NO REAL BANK), one empty: the
  hole hops round faster and faster from "musical" and stops on "stopped" on the bottom tank (ringed, CAUGHT HERE).
- **D (65) APRIL 1992**: day cells 23-30; cell 23 and the plain dated card A TIMES OF INDIA REPORT / 23 APR 1992 / A SHORTFALL AT
  SBI (1A's card) on "April"; on "week" the cells fill to 30 with the bracket 7 DAYS; RBI COMMITTEE SET UP / 30 APR 1992 / THE
  JANAKIRAMAN COMMITTEE on "later".
- **E (66-67) THE SENSEX, MONTHLY AVERAGES** (RBI Handbook 2005): 1A's tube (x labels JAN 1991 · APR 1992 · JUL 1993) full to the
  peak (4,131 · APR 1992 · MONTHLY AVG, static: a callback); from "fell" the water runs on down the tube and reaches Jul 1993 on
  "forty-seven" (2,190 · JUL 1993); a dashed line carries the peak's level across and a drop arrow falls to Jul 1993; ≈ −47% /
  SENSEX MONTHLY AVERAGE / APR 1992 TO JUL 1993 · RBI; **P02** pinned top right (A LATER PHOTO (NOT 1992) · DALAL STREET, MUMBAI ·
  PHOTO: NIYANTHA · CC BY 2.0).
- **F (68-72) ONE SCALE · ONE BUCKET = ₹100 CRORE**: pushed in on a blue-framed cluster of 35.43 buckets (> ₹3,500 CRORE on "three"
  · PROBLEM EXPOSURE · JUL 1992 · ≈ 35 BUCKETS) beside 3C's field of ≈ 3,234 (the same pitch 16), pulled back on "rupees"; ≈ 1% on
  "one" (OF BSE MARKET VALUE, END-MAR 1992 · ₹3,542.79 ÷ ₹3,23,363 CRORE · COMPUTED); BSE MARKET VALUE · END-MAR 1992 · ≈ 3,234
  BUCKETS lit on "market"; THEIR VIEW / IIM AHMEDABAD WORKING PAPER / 1 SEP 1992 on "Ahmedabad", the cluster ringed on "alone";
  “TAINTED” SHARES / PANIC, IN THEIR VIEW / ORDINANCE OF 6 JUN 1992 on "tainted"; ORDINARY INVESTORS: NOT AT FAULT on "done";
  NEXT: V · WHAT WAS FOUND and the arrow out LEFT. Then the turn (U4), J5.

### What chapter 5 contains (`chapters/ch05.py`)

- **A (73)** the first report's sentence (`F.DIVERSION`) on a RECREATION page (RECREATION · EXCERPT · FIRST REPORT · 31 MAY 1992),
  highlighted line by line on the spoken words; a tank BANK MONEY with a pipe running on; on "diversion" a branch draws on down
  into three small tanks (BROKERS' ACCOUNTS, unnamed) that fill on "accounts" (DIVERTED).
- **B (74-77) THE COMMITTEE'S COUNT**: the three parts' labels from arrival (NO SECURITIES, SGL FORMS OR BRs HELD · AGAINST PAPER OF
  TWO SMALL BANKS · A SHORTFALL AT ONE BANK SUBSIDIARY), their figures ₹1,967.84 / ₹1,470.12 / ₹104.83 from "total", the sum
  ₹3,542.79 CRORE on "three" (PROBLEM EXPOSURE · JUL 1992 · RBI COMMITTEE · SECOND REPORT · GROSS, FINAL REPORT · 29 APR 1993:
  ₹4,024.45 CRORE); 35.43 buckets fill in THE BANKS' bay, slide out on "paid" (PAID OUT), a generic strongbox slides in and opens
  EMPTY on "real" (IN RETURN: EMPTY); IT IS NOT: A PROFIT and THE FALL IN PRICES struck through on "profit" and "drop"; ≈ $1.2
  BILLION on "one" (AT ₹28.56 PER $ · JUL 1992 AVERAGE · FRED · COMPUTED · DUAL-RATE YEAR).
- **C (78-79) SPECIAL COURT ACT, 1992 (ACT 27)**: a time axis 1991-1992; DATED 18 AUG 1992 / IN FORCE FROM 6 JUN 1992 marked on
  "ninety-two"; the window OFFENCES COVERED: 1 APR 1991 – 6 JUN 1992 fills as a channel on "offences"; 32 generic case files turn
  manila and 32 lands on "thirty-two" (CBI CASES UNDER THE ACT · SOURCE: SUPREME COURT OF INDIA · 14 JAN 2003). No case named.
- **D (80-83) THE FINAL REPORT · 29 APR 1993**: THE LEDGER · RBI PUBLIC DEBT OFFICE, an open ledger book written by a pen from
  "ledger" (ink strokes, no words; “MANUALLY MAINTAINED” · THE COMMITTEE'S WORDS on "hand"); a plain painted bay from arrival,
  hatched NO PARKING on "parking" (THE COMMITTEE'S IMAGE · 29 APR 1993); a bucket of water slides into it on "park", a generic
  FINE slip drops on it on "fine"; “NO INKLING” / THE RBI, IN THE COMMITTEE'S WORDS / FINAL REPORT · 29 APR 1993 on "no inkling".
- **E (84-86) COURT OUTCOMES ONLY**: header THE COURTS · HARSHAD MEHTA (the name's only appearance on screen: plain CMUTE type,
  static from the station's arrival); three plain cards (ink and grey on paper, no colour, no tag, no stamp) over faint dashed
  outlines, printed by a plain fade: SEP 1999 / SPECIAL COURT, BOMBAY: CONVICTED / ≈ ₹39 CRORE · MARUTI UDYOG FUNDS on
  "nineteen"; 31 DEC 2001 / DIED, APPEAL PENDING on "thirty-first"; 14 JAN 2003 / SUPREME COURT, 2–1: / CONVICTION CONFIRMED on
  "January"; a timeline strip 1999-2003 to scale with a thin leader from each card to its date; AS RECORDED IN THE SUPREME
  COURT'S JUDGMENT · 14 JAN 2003. The camera rests (identical keys); NO item in 5E makes a sound (CourtCard sfx False; no Ping).
- **F (87)** a desk calendar turns slowly 1992 -> 1999 -> 2003 from "slowly" (SLOW · THE COURTS · 1992 TO 2003) beside a valve
  wheel that spins fast on a pipe whose water speeds up on "faster" (FAST · THE PLUMBING · FROM JUN 1992); NEXT: VI · WHAT CHANGED
  and the arrow out RIGHT. Then the turn (U5), J6 (chapter 6 is still the placeholder).

### Checked (stage 3; final code, final timing)

- `out/contact_ch04.jpg` (35 stills) and `out/contact_ch05.jpg` (31): a still per line + extras at every landing, fill, drain,
  hop and move; `out/strips_ch04.jpg` (3F -> U3 -> J4 -> 4A, every move 4A -> 4F, the 4F pull-back, 4F -> U4 -> J5 -> 5A) and
  `out/strips_ch05.jpg` (every move 5A -> 5F, 5F -> U5 -> J6 -> 6A): no empty frame (props between stations; the turns show
  the plates, the lane, the downpipe and the stream); 1080p sheets of every station and every institution / RECREATION / 5E
  frame (`scratchpad/L036/s3/s4a.jpg`, `s4b.jpg`, `s5a.jpg`, `s5b.jpg`, `fix1.jpg`, `fix2.jpg`); crops at every figure that
  lands (`scratchpad/L036/s3/lands.jpg`: "?" until the word, then the figure; never an in-between value); the 720p drafts with
  the voice **`out/draft_ch04.mp4`** (233.0-310.6 s, 231 s on 3 workers) and **`out/draft_ch05.mp4`** (307.8-378.6 s, 226 s), with
  frames pulled from them (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`). Every W() checked against words.json.
- `checks36.py films/L036_scam_1992 0 380 0.1`: **0 findings**. `rule436.py films/L036_scam_1992 1 87`: only the accepted
  exceptions (stages 1-2's, plus the RECREATION pages of lines 63-64 (musical chairs) and 73 (the diversion)). `make_beats.py`:
  0 warnings. `facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`.
- Fixed after the passes: 4A's lower right stood empty for 5 s (row re-laid: the request tag hangs under the strip, the slots
  centred); 4B's ₹489.75 placeholder hung over an empty middle for 9 s (now "?" only 0.35 s before its word), a dashed ring at NHB
  cluttered the drained slots (removed), its source touched the 5 % edge (moved in); 4C's hole started and ended on the same
  tank (11 hops); 4D's committee string crossed the tag's title (now to the tag's top edge), the cells filled after the tag
  (faster fill); 4F's cluster read as a grey speck (push-in 1.75 -> 2.0, a blue frame round it), its ring touched ≈ 35 BUCKETS,
  the IIMA tags' last rows touched their edge (taller tags); 5B's ledger column was empty for 1.4 s (part labels now laid out on
  arrival), the open lid covered THE BANKS (box lower), ≈ $?.? BILLION stood 9 s (now 0.9 s); 5D's right half was empty for 7 s
  (a plain painted bay from arrival, hatched on "parking"), the FINE slip hid the bucket, the NO INKLING tag's last row ran out
  of the tag; 5F's calendar had flipped before the camera arrived (two slow flips from "slowly"); 5F's pipe cued a 'slide' while
  line 86 was still spoken (sfx off); make_beats flagged THE RBI'S LEDGER (now THE LEDGER · RBI PUBLIC DEBT OFFICE).

### For stage 4, from stage 3

- **Timing unchanged** (the voice is final). Chapter 6 starts at L(88) = 378.06; the 5 -> 6 turn lands on J6 at L(88) − 0.45;
  the first key is due at L(88) + 0.45 .. 0.55 on 6A (x 27,000, y 24,000; row 6 travels LEFT; arrows out point LEFT). 5F's last
  key is E(87) − 0.15 = 375.11; its arrow out RIGHT draws at W(87, "faster") + 0.1.
- **What changed (VI), tied to the scam or not** (facts.py CHANGES, CARE): TIED: the RBI's June 1992 instructions ("following
  the initial recommendations of the Janakiraman Committee": no bank-to-bank ready forwards in dated securities from 22 Jun 1992;
  every G-sec deal through SGL accounts; pay only after the SGL form; a record of every BR; the broker only brings the parties
  together), the Special Court Act (Aug 1992: already shown in 5C, call back only), the RBI's computerised SGL processing (JC-3,
  Aug 1992: line 94; 5D's `HandLedger` is ready to turn into a meter / screen) and the committee's recommendation of "a central
  depository" (Apr 1993). IN THE YEARS AFTER (never "because of"): repo back only through SGL (1 Jun 1994), NSE screens (Nov
  1994), RBI DvP (Jul 1995), NSCCL clearing, NSDL and demat (1996), no new carry-forward positions (2 Jul 2001), T+1 (2023: link
  to L034). SEBI's statutory powers came BEFORE the report (30 Jan / 4 Apr 1992: stub C, 19 DAYS BEFORE).
- **Callbacks ready**: 5F's `ValveWheel` and pipe (VI's valves: a closed valve = the ban; DvP = a coupled valve); 4A's month
  strip / 4D's day cells (`DayStrip` + painted numbers) for 6A's 19 DAYS BEFORE; 5D's `HandLedger` (line 94); `EmptyBox` (the
  box with nothing in it) against DvP; `SlotBuckets`, `PaperSlot`, `FileGrid`, `FlipCalendar` are reusable. 4F's cluster /
  field (35.43 vs ≈ 3,234, pitch 16) is the honest scale if the finale wants it.
- **PAYOFF_OVERRIDE** is a dict in the STAGE-3 BLOCK with keys 4 and 5: stage 4 adds key 6 in its own block with
  `PAYOFF_OVERRIDE[6] = (...)` (do not rebind the name, or IV / V fall back to stage 1's drafts).
- **Sound (stage 4)**: **lines 84-86 (355.81-371.82): silence or a very soft room tone only** — no item there cues a sound, but
  the camera whip into 5E (355.1-356.0, ~2 screen widths/s) and out of it (371.8-372.7) will get the engine's automatic whoosh:
  make the first one very soft or remove it (it overlaps "In September ..."), and keep the music / score (if any) out from about
  355 to 372. **Calm under 66-71 (278.35-305.17)**: the only cues there are Tag 'pop' (282.61, 291.91, 298.75), Ping 'pop'
  (282.66) and BucketField 'tick' (283.49, 286.43): keep them soft; nothing that gloats or dramatises the fall. New cue kinds are
  all existing ones: SlotBuckets 'tick' (the 623 pour 252.9, NHB's drain 264.1), SlipTrain 'slide' (the cheques, 258.8),
  ChairsRing 'tick' with dur (the hops, 266.7-270.9: a soft clicking that stops dead on "stopped" — no music), PaperSlot 'drop'
  (246.0), EmptyBox 'slide' (in and open: 324.75, 324.85), HandLedger 'pencil' x 2 (a pen scratch, 341.3), HatchBay 'pencil'
  (a brush, 346.7), TicketSlip 'drop' (350.8), FileGrid 'tick' (337.6), FlipCalendar 'slide' (372.95, 373.9), ValveWheel
  'slide' (374.5), the struck words' Rule 'pencil' (326.6, 327.85). Good fits: water poured into steel buckets, paper slips,
  a steel lid, a pen nib on paper, a brush on concrete, a valve wheel spun.
- **The stream** was not made to run dry in IV (the brief's optional idea); it flows as before.
- **Still stage 4's, as planned** (see the checklist): chapter VI (`ch06.py`, lines 88-107; F.NOT_ADVICE and F.PAST_RESULTS on
  screen; stage 1's LESSONS / LIMITS drafts re-worded where they repeat 3+ spoken words), the finale (`finale.py`, lines
  108-109, the right 40 % empty from 461.577 s), continuity (chapters 1-5 are final code; re-probe the 5 -> 6 turn once ch06
  exists), sound and the mix (above), Whisper on the mix (lines 22, 36, 46, 98), the full 1080p render with captions and its
  review, the thumbnail (`meta.json` `thumb_t`, a hook frame with no ping ring over a tag), `credits.md` (R4 / R5 and P02 are
  listed) and the pipeline files. Timing is unchanged, so `make_meta36.py` needs no re-run unless a title changes.
- **Speed**: a contact sheet ~4 s; checks36 over 0-380 s a few seconds; the drafts ~230 s each on 3 workers at 720p (logs
  `scratchpad/L036/draft_ch04.log`, `draft_ch05.log`). Drafts 1-3 are kept (stage 4 may delete them).

### Unsure (stage 3)

- **5E's card wording** differs slightly from the brief's (SEP 1999 · SPECIAL COURT: CONVICTED (A CASE ABOUT ≈ ₹39 CRORE OF MARUTI
  UDYOG'S FUNDS)): that wording repeats "a case about", "of Maruti Udyog's" and "Special Court convicted" of line 84 (rule 5), so
  the card reads SPECIAL COURT, BOMBAY: CONVICTED / ≈ ₹39 CRORE · MARUTI UDYOG FUNDS ("Special Court, Bombay" is the Supreme
  Court judgment's own wording). The other two cards match F.COURT_ROWS exactly.
- **The name on screen**: once, in 5E's header (THE COURTS · HARSHAD MEHTA), from the station's arrival (about 5.7 s before the
  voice says it). The owner may prefer the header THE COURTS alone (the captions carry the name).
- **4B**: the full name NATIONAL HOUSING BANK (NHB) is painted just after line 61 ends (during line 61 only the stencil NHB) so the
  screen does not type the spoken name; the "hole at NHB" (its 4.90 buckets draining) is the voice's picture of "one hole filled
  by opening another", from the committee's finding that seven NHB cheques funded the repayment (NHB's own exposure in the final
  report, ₹1,271.20 crore, is not shown).
- **4A's slots** JAN / FEB / MAR 1992 picture "could give only January's" (the report does not list the missing months).
- **4C's** ring is generic (no bank named); the hole stops on an unnamed tank (CAUGHT HERE), not on SBI.
- **4F**: 35.43 buckets at the field's pitch are tiny by design (one scale); the push-in makes them legible.
- **5B**: the parts' labels paraphrase the second report (the two small banks and the bank subsidiary are named there; unnamed
  here); the final report's gross ₹4,024.45 crore is a small dated note under the July 1992 sum (screen only).
- **5D** quotes two of the committee's words on each label (“MANUALLY MAINTAINED”, “NO INKLING”, attributed and dated); the full
  parking sentence is not on screen (the voice says it; the bay is labelled THE COMMITTEE'S IMAGE).
- **5F's** calendar shows 1992 -> 1999 -> 2003 (the scam, the conviction, the Supreme Court's ruling).
- **P02's crop** was tightened (no pedestrian); the photo is small in 4E (620 world px wide).

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **8.094 s**
  (`meta.json`; set by `set_tail36.py` so the end screen is exactly the last 16.0 s from L(108) − 0.4 = 461.577 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 27, 44, 55, 72, 87), line 107's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps
  0.15-1.0 s. Total **477.577 s (7:57.6)**.
- How it was built (all logged): the pronunciation test first (`name_test36.py`, `scratchpad/L036/names.txt` / `names2.txt`,
  logs `scratchpad/L036/names/name_test.log`, `name_test2.log`; small.en + medium.en, beam 5): Sensex, ready forward, repo, SLR,
  bank receipt / BR, Harshad Mehta, National Housing Bank, lakh, crore, rupees, RBI, SEBI, NSE heard right; Janakiraman ->
  "John O'Kearman / John Akiraman" (the respellings Jaanakiraman / Janaki Raman did no better; the plain spelling kept: the
  sound is Jaa-na-ki-raman), Maruti Udyog -> "Maruti Ujog", badla -> "BODLA" (accepted by sound). "R B I", "S B I", "C B I",
  "I I M", "I O U", "B R" are spelled out in `spoken`. Then `tools/film_build.sh films/L036_scam_1992 voice` voiced all 109 lines
  in one run (21:37-22:43 UTC, `audio/chatterbox.log`, build log `scratchpad/L036/voice_build.log`); split_takes flagged 29 and
  58 (abbreviations read letter by letter: slow letters/s, cuts right). Then **medium.en, beam 5, on ALL 109 lines**
  (`audio/voice_check_medium.json`, `scratchpad/L036/medium.log`).
- **Fixed after the checks** (`splice36.py`, L035's single-line method; first takes in `scratchpad/L036/takes_v1/`; logs
  `scratchpad/L036/splices.log`, `splices2.log`): **56** "The R B I" was heard "The RB, I" by both models (a hitch): re-voiced,
  attempt 2 kept (both: "The RBI had been looking into some banks' securities deals"); **76** "not the fall in share prices"
  was heard "not the fallen share prices" by both: RE-WORDED to "not the drop in share prices" (text and spoken; both models
  exact); **58** "S B I could give only January's" had a questioning tone ("SB, I ... ?"): re-voiced (both models: "SBI could
  give only January's"); **94** "The R B I began computerising" was heard "The RB, I" by both: re-voiced with `REQUIRE=rbi`,
  attempt 1 kept ("The RBI began computerizing that ledger"). A TRAP met on the way (now in the splice notes): after the first
  splice of 58 the re-split mis-cut take 4 (line 58 had almost no pause before it), so a second splice overwrote line 59; take 4
  was rebuilt from the good parts (the backup's lines 59-72 + the spliced 56-58) with a 0.62 s pause restored before 58, then
  re-split (lines 56-72 checked by medium.en and by word times: aligned; split flags only 29). Each fix: `KEEP_TAKES=1 ...
  voice`, then `set_tail36.py`, `word_times.py` (1,471 words). splice36.py's chooser scores "RBI" (one token) below "RB, I"
  (three): ALWAYS pass `REQUIRE=<word>` for an abbreviation and read the attempts.
- **Accepted** (the remaining differences): abbreviations written as one token by Whisper (8, 23, 29, 34, 56, 58, 79, 94, 97:
  "RBI", "IIM", "IOU", "SBI", "CBI" for the spelled-out letters), number formats (1, 2, 18-20, 49: medium.en writes "₹23,363"
  for "three lakh twenty-three thousand ..." while small.en hears "3 lakh, 23,363 crore rupees": the voice says it right),
  spellings (computerizing, cheques -> checks, cooperative), names and Indian terms (36 Janakiraman, 84 Maruti Udyog, 20 badla, 98
  demat), crore heard as core / quarry (45, 52, 59), 22 "lent" -> "lint" and 46 "Sensex" -> "senseiks" by medium.en only.
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be
  edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L036_scam_1992`.) md5 of
  the frozen files: `scratchpad/L036/voice_hash.txt` (and `tools/long_film/L036/voice_hash.txt`); a copy of the frozen
  script.json: `tools/long_film/L036/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 109, the re-voiced lines re-heard and merged) and `audio/voice_check_medium.json`
  (medium.en, all 109, the re-voiced lines and their neighbours re-checked and merged) are complete; `audio/words.json` is
  written. **Commit** `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`,
  `audio/voice_check*.json` and `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Roof, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Two markets | `chapters/ch01.py` | 1-27 | 0.40 | 108.75 | 108.3 s | 339 | roof 1 (y 0), right | BUILT (stage 1) |
| 2 II The paper | `chapters/ch02.py` | 28-44 | 111.55 | 177.50 | 66.0 s | 220 | roof 2 (y 4,800), left | BUILT (stage 2) |
| 3 III The boom | `chapters/ch03.py` | 45-55 | 180.30 | 233.05 | 52.7 s | 169 | roof 3 (y 9,600), right | BUILT (stage 2) |
| 4 IV The break | `chapters/ch04.py` | 56-72 | 235.85 | 307.86 | 72.0 s | 239 | roof 4 (y 14,400), left | BUILT (stage 3) |
| 5 V What was found | `chapters/ch05.py` | 73-87 | 310.66 | 375.26 | 64.6 s | 221 | roof 5 (y 19,200), right | BUILT (stage 3) |
| 6 VI What changed | `chapters/ch06.py` | 88-107 | 378.06 | 458.38 | 80.3 s | 261 | roof 6 (y 24,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 108-109 | 461.98 | 469.48 | 7.5 s + 8.09 s tail (end 477.58) | 22 | U6, then the lift-off to the whole roofscape | BUILT (stage 4) |

Total 477.577 s (7:57.6), 1471 spoken words, 109 lines; end screen 461.577-477.577
lines 1-27: 339 words, 108.3 s
lines 28-55: 389 words, 121.5 s
lines 56-87: 460 words, 139.4 s
lines 88-109: 283 words, 91.4 s

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 461.577-477.577 (`meta.json` `end_screen`), from L(108) − 0.4; line 107 ends at 458.38 and its 3.6 s gap is the lift-off.
Word balance per stage: stage 1 339 (incl. the hook), stage 2 389, stage 3 460 (the heaviest: IV + V), stage 4 283 + the finale.

## What stages 2-4 must know

- **The voice is final** (see above). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json). The chapter table
  above gives each chapter's start / end; the turn lands on chapter n's J plate at L(first) − 0.45 and the chapter's first key
  is due at L(first) + 0.45 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch − 1) × 4800). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **THE STREAM (money = water, the courier)**: call `ctx.hop(ch, k, t_arrive)` for EVERY station you use (t_arrive = about your
  arrival key − 0.1), in order. It may stop, run dry or speed up for a reason in the story (IV: the music stops; VI: valves);
  do it with `ctx.extra_keys` (t, s) or an argument on `items.Stream` (one stream, never a second).
- **No station may arrive half-empty**: lay every station out on arrival (pale tags with `title_early=True`, ghost buckets,
  empty compartments, a dark tube) and light things on their words. **A label that carries a figure is never readable before
  its word** (`Tag(..., title_early=False)`, `ctx.Land(..., spin_from=...)`).
- **One scale per comparison; ONE BUCKET = ₹100 CRORE for amounts** (`items.Buckets`, `F.buckets()`; say `F.UNIT_S` on every
  station that counts with buckets); channel WIDTH = money a day (1D's scale 0.16 px per ₹ crore). Facts land at once. **Blue =
  money / the key figure; nothing else is coloured.**
- **Callbacks set up in ch1**: (a) **1A's tube** (`SensexTube` with `F.TUBE_PTS`; its last months Apr-Jul 1993 are EMPTY): III
  (lines 46-48) draws it again filling month by month (tags 2,074 / 3,487 / 4,131 on their words), IV (66-67) drains it and
  fills the last months to Jul 1993 (−47%), the finale can glint it; (b) **1B's stubs**: B answered in 2C (lines 36-37:
  unscrew a stub B, ring it), C in 6A (lines 88-89: SEBI's Act, 19 days before; unscrew a stub C); A is answered in 1D; (c)
  **1C's cistern** (SLR / CRR) suits V-VI (the banks' own books) as a small callback; (d) **1D's channels and buckets**:
  the unit for SBI's hole (6.49 buckets), NHB's cheques (4.90), the exposure (35.43) vs market value (≈ 3,234 buckets, a
  field tile, 4F), 2D's < ₹10 crore vs ₹576 crore (0.1 vs 5.76 buckets); (e) **1E's bays, strongbox and cash**: II (lines
  28-33) re-routes the same bays through a BROKER box, a cheque into the broker's bucket, the strongbox lifted out leaving the
  bay EMPTY, then a GENERIC receipt form in the empty bay; VI (90-97) fits VALVES to the same bays (DvP = a coupled valve: the
  box and the water pass together); (f) **1F's RECREATION page** style (`RecPage`) for the committee's other sentences
  (2C "a kind of paper money", 4C musical chairs, 5A the diversion, 5D the parking words).
- **CARE** (top of this file) for lines 33-43 (institutions unnamed or as the report named them, dated), 54 (one broker,
  unnamed), 56-65 (SBI, NHB: the committee's findings, attributed; nothing about either bank today), 66-71 (the honest crash),
  73-87 (problem exposure; court outcomes only; one name, once), 88-107 (what changed: only three things tied to the scam; the
  rest "in the years after"; SEBI before; no advice).
- **Sizes** that read in 16:9 (world px at the station zoom 0.885-0.905; one world px ≈ 0.45 px at 1080p): heads 104-112; hero
  figures 150-250 (fig); labels 84-104; notes 80 (the floor); tag subs ≥ 84 (Tag shrinks a line to fit its width: make the tag
  wider rather than accept small type; `checks36.py` flags under 20 px caps); RecPage text 80-82, headers 84.
- **Photos**: P01 (the BSE tower) planned for 3C, P02 (Dalal Street, cropped: no person) for 4E or 3A; `engine.Print(...,
  pin=False, sfx=False)` with two brass tacks (items.py has none yet: copy L035's `Pins` if wanted) and a manila caption tag
  (A LATER PHOTO (NOT 1992) · PHOTO: NIYANTHA · CC BY 2.0). No photo of any person.
- **Sound** (stage 4): items cue their own sounds (`Stub` "pop" lit / "slide" cap off; `Tag` "pop"; `Cistern` "slide" per
  compartment; `Channel` "slide"; `Buckets` "tick" (a run of fills, with dur) and "slide" when they move; `StrongBox` "slide";
  `DayStrip` "tick"; `RecPage` "pencil" per highlight; `Ping` "pop"; `Bracket` "pencil"; `PayoffPlate` / `Flash` "stamp";
  `NumeralLit` "pop"). Good fits for this world: a rooftop room tone (far traffic, crows, a fan from a window, wind), water
  running in a gutter (the stream) and pouring down a downpipe at each turn, steel buckets set down, a cap unscrewing, a
  strongbox scraping on concrete, a rubber stamp; no cash-register ding, nothing that gloats; no newsroom or courtroom cues.
- **The end screen**: `meta.json` `end_screen` {start = L(108) − 0.4, end = start + 16.0}; the placeholder finale already parks
  the world 6-54 % across, above the captions (the right 40 % is the dark beyond the roofs).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line; the stream hops with it), so the film
always builds. Copy the shape of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys
(`hold()`) and its `ctx.hop`). `ctx.Land(...)` RETURNS a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (payoff painted on
   the U plate at `E + 0.30`, held `E + 0.55 .. E + 1.10`, down the downpipe to the next J plate, held `L − 0.45 .. L − 0.10`,
   its numeral re-painted blue at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key at `E(last) − 0.15`.
   Chapter 6 ends on its last station at `E(107) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1800`, `y − 760 ..
   y + 760` of a station centre (type caps not above y − 840; nothing readable below y + 760 at the hold zoom). Do not draw
   on the J / U plates (scene.py owns them). End the chapter with a blue `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, above the "later
   stages" line, never inside the verbatim MODEL BLOCK or stage 1's FILM BLOCK; scan for names already bound first). **A fact
   lands at once** (`add(ctx.Land(...))`, a lit `Tag`, or static); never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (add R2, R3 ... for yours).
5. **Show a phrase one way** (`rule436.py PROJECT first last`; `make_beats.py`).
6. **One accent: WATER BLUE** (`ACCENT` water / fills / rings; `ACCENT_LT` type on the concrete; `ACCENT_DEEP` type on manila /
   paper). `CREAM` type, `CMUTE` notes, `GHOSTP` unlit painted type, `INK` / `MUTE` on manila. No other colour for meaning.
7. **No station may arrive half-empty**; lay a station out on arrival and light things on their words. Build stations from
   **rooftop objects that move and change**; tags only for labels and sources.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go in `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "Janakiraman", "crore", "four thousand") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U plate, `ctx.jlabel(ch)` its J plate, `ctx.along(ch)` the direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.pipe_x(ch)` (the downpipe's x) |
| `ctx.dock(ch, k)`, `ctx.hop(ch, k, t_arrive, dur=1.1)`, `ctx.extra_keys`, `ctx.stream` | the stream: its front's dock on a station (on the gutter, 1300 downstream), its arrival there; `ctx.extra_keys` = more (t, s) keys; `ctx.stream` (the `items.Stream`) exists only after all chapters ran (scene.py builds it last) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block (its centre at 42 % down); returns the zoom |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station header (CMUTE, tracked) and source line |
| `ctx.stubs` | 1B's three `Stub`s (A, B, C) (positions `.x`, `.y`, `.r`): to answer a question, draw a NEW `Stub` at your station with `cap_off_t=` (and ring it); do not move 1B's |
| `ctx.S`, `ctx.CREAM`, `ctx.CMUTE`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.ACCENT_DEEP`, `ctx.ACCENT_LT`, `ctx.GHOSTP`, `ctx.MANILA` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.RoofBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old station back), the caption mask, the payoffs (`items.PayoffPlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(107) + 0.1`) |

Items (items.py docstring): `RoofBoard`, `concrete_tex`, `para_tex`, `water_tex`, `draw_water`, `draw_tag`, `drop`,
`Stream`, `Tag` (+ `string=False` when a drawn string ties it), `Paint`, `LitTxt`, `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`,
`wrap_words`, `BoardBand`, `Veil`, `Flash`, `PayoffPlate`, `NumeralLit`, `SensexTube` (+ `xy(m, v)`, `fills`, `ghost_to`),
`Stub` (+ `cap_off_t`), `Cistern` (+ `comp_rect(i)`, `hatch`), `Channel` (+ `band`), `Buckets` (+ `cell(i)`, `size()`,
fractional `n` and `ghost`, `keys` to slide, (stage 2) `empty_rgb`), `StrongBox` (+ keys, `at(t)`), `DayStrip`, `RecPage` (+ `hi`,
`hsize`, `lead`). **Stage 2 added** (end of items.py): `PipeRun` (polyline pipe: `draw_t` draws it on, `t_flow` water by length,
`ghost_t`, `fast_t`), `Joint` (numbered collar + numeral disc: `num_t` pale, `lit_t` blue; `collar=False`), `LiftBox` (a
StrongBox that lifts away at `lift_t`), `Cheque` (generic slip along keys, drops at `drop_t`), `ReceiptForm` (generic BR form,
field labels only), `SlipRow` (receipt slips, the first k go hollow), `ArmyLoop` (pipe loop, numbered slips going round, a tally
with no number), `Grid100`, `BucketField` (hundreds / thousands of buckets from cached images: fills bottom-up, `glints`),
`FlowChannel` (a Channel running either way, `fast_t` speed-up, `floaters`, `dry_rgb`), `SliceTank` (round tank, a wedge slides
out), `SquareTank` (tiny true-scale tank), `Pins` (two brass tacks). **Stage 3 added**: `SlotBuckets` (bucket slots with a hole: a keyed `level`
fills / drains them, `marks` rings the traced ones), `SlipTrain` (numbered slips travelling to a row), `ChairsRing` (musical
chairs: one empty tank hopping round, stopping on `stop_k`), `PaperSlot` (a dashed place a sheet is laid into), `EmptyBox` (a
StrongBox that opens EMPTY), `HandLedger` (a ledger written by a pen), `HatchBay` (a hatched bay with a stencilled word),
`TicketSlip` (a small generic slip that drops), `CourtCard` (a plain dated card, no sound), `FileGrid` (case files), `FlipCalendar`
(year pages), `ValveWheel` (a spinning valve wheel).

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L036_scam_1992/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L036_scam_1992/probe_ch.py 2 --extra 140.5,150    # add in-between moments
python3 films/L036_scam_1992/probe_ch.py 0 --times 120,121.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L036_scam_1992/probe_ch.py 7                      # the finale (lines 108-109 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L036_scam_1992 --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L036/tools/checks36.py films/L036_scam_1992 T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L036/tools/rule436.py films/L036_scam_1992 FIRST LAST   # rule 5
```
`L036_PROJECT=<dir>` makes probe_ch.py probe a scratch copy (`make_est36.py` builds one with symlinks to the film's code).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L036/tools/`; durable copy with a README: `tools/long_film/L036/` (copy it
back to the scratchpad if the scratchpad is gone). Stage 1 wrote: `make_script36.py` (text / spoken / gap: do NOT re-run),
`heroes36.py` (hero / typed; asserts the voice fields), `notes36.py` (fact_notes), `assemble_facts36.py` (built facts.py: do NOT
re-run once a later block exists), `make_meta36.py` (meta.json + the description measured as upload.py builds it),
`set_tail36.py`, `chtable36.py`, `make_est36.py`, `name_test36.py` (+ `names.txt`, `names2.txt`), `checks36.py` +
`checks_lib.py`, `rule436.py`, `splice36.py` (re-voice ONE line and splice it in), `medium_check.py`, `sheet36.py`; generic
copies from L035: `strips.py`, `still35.py`, `frames.py`, `line_retest35.py`, `merge_vc.py`, `word_mask35.py`,
`landcheck35.py`, `times35.py`. **Stage 2 added** `heroes36_s2.py` (hero / typed of lines 28-55; asserts the voice fields of
all 109 lines; then run make_beats.py). **Stage 3 added** `heroes36_s3.py` (hero / typed of lines 56-87; same asserts; then
run make_beats.py) and `facts/stage3_block.py` (a copy of facts.py's STAGE-3 BLOCK). **Stage 4 added** `heroes36_s4.py`, `still36.py`, `camcmp36.py`, `pixcmp36.py`, `checks_lib.py` (updated: type faded by
`items.type_fade` is skipped), `facts/stage4_block.py`, `items/stage4_items.py` (see "Done (stage 4)", "Added in stage 4").

## Known quirks and traps

- Fonts: `cond` / `fig` Anek Latin Condensed (caps 0.64 em; ₹ ≈ − × · present); `sten` Allerta Stencil (caps 0.72, WIDE
  0.67 em a character; NO ₹ · −: plain words and numerals only); `mono` Courier Prime (caps 0.58; NO ₹: pages say "Rs.").
  **No font has →**: use `items.Arrow` or "TO". `checks36.py` knows these cap heights.
- The 74 % line: the BoardBand masks the bottom 20 %; checks flag LOW from 74 %.
- skia-python has no `Path.makeTransform`: use `items._xf(path, matrix)`.
- `Buckets` draws a fractional last bucket as a pie slice; `ghost` may be fractional (the rest of that bucket first).
- `Tag(x, y, ...)`: (x, y) is the tag's LEFT-centre (the eyelet end); `title_early=False` keeps the title pale until lit.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file
  in the film folder while a render runs (work in a scratch copy).
- Wikimedia answered 429 to the one request made on 29 Dec 2026 (the RBI building photo): one try, no loops.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year.
- (stage 4) Frames before a cut are unchanged by later chapters only if no camera key's tangent can feel them (Fritsch-Carlson):
  `render_final.py` cuts at the 5 -> 6 turn's mid-point; prove it with `camcmp36.py` / `pixcmp36.py` before reusing chunks.
- (stage 4) `items.type_fade(it, t)` fades the type an item draws itself (the finale's lift-off); `checks36.py` / `rule436.py`
  skip it after its fade. `items.PathGlint` takes the film's ctx and reads `ctx.stream` when drawn (the stream is built after
  the finale).
- (stage 4) A worker of `render_final.py` reloads the film per chunk: edit film files only between chunks (write a temp file
  and rename it), or in the scratch copy (`scratchpad/L036/s4/dev/L036_scam_1992`, scene.py / items.py / facts.py copied, the
  rest symlinked; probe it with `L036_PROJECT=<dir> python3 films/L036_scam_1992/probe_ch.py N`).
- (stage 4) The first line of the film is the voice alone (score and room enter after it): with a bed under it medium.en
  heard "Sensex" as "Send 6" in the mix.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en on all 109 lines, 4 lines re-voiced (one re-worded), take 4 repaired, FROZEN),
      meta.json (description 2,337 / 3,531 bytes), photos.json + assets (2 reused: P01-P02), credits.md (draft), LAYOUT.md, the
      scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with its frames sheet;
      helper scripts in `tools/long_film/L036/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`chapters/ch02.py`, `ch03.py`; lines 28-55): OPEN QUESTION B answered (2C: stub B unscrewed),
      the bank receipt as a GENERIC ILLUSTRATION, the stage army, the true-scale small bank vs its receipts, 1A's tube again in
      III, P01 in 3C; hero / typed of 28-55 (make_beats 0 warnings); the 1->2, 2->3, 3->4 turns probed; contact sheets; 720p
      drafts with frames; checks36 0 findings (0-237 s); rule436 clean but for accepted exceptions; R2 / R3 in photos.json and
      credits.md; facts.py STAGE-2 BLOCK (all asserts pass).
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 56-87): the SBI hole and NHB's cheques in buckets, musical chairs,
      the tube's last months (−47%), the honest scale (≈ 1%, push-in / pull-back), IIMA's view attributed, line 71; problem
      exposure and what it is not; the Special Court law and 32 cases; the parking picture; COURT OUTCOMES ONLY (one name, three
      plain cards, no sound); P02 in 4E; hero / typed of 56-87 (make_beats 0 warnings); the 3->4, 4->5, 5->6 turns probed;
      contact sheets, strips, 720p drafts with frames; checks36 0 findings (0-380 s); rule436 clean but for accepted exceptions;
      R4 / R5 in photos.json and credits.md; facts.py STAGE-3 BLOCK (all asserts pass).
- [x] Stage 4: chapter VI (`ch06.py`, lines 88-107: OPEN QUESTION C answered (6A); the June 1992 valves; IN THE YEARS AFTER;
      three lessons and the limits; NOT_ADVICE and PAST RESULTS ≠ FUTURE RETURNS on screen) and the finale (`chapters/finale.py`,
      lines 108-109, the right 40 % measured empty from 461.577 s); continuity; effects and a code-made score; the mix (−15.0
      LUFS, −2.0 dBTP); Whisper medium.en on the mix; the full 1080p render with captions, reviewed; the thumbnail (`thumb_t`
      2.0); `credits.md`; the pipeline files (`tools/film_spec.py`). See "Done (stage 4)".
- [ ] The owner: listen once (the effects and the score are judged by measurement only), commit, upload / schedule (Wed 27 Jan
      2027, 23:30 IST = 2027-01-27T18:00:00Z); add THE ROOFTOPS to `pipeline/briefs/looks_used.txt`.
