# Production state (update at the end of every run)

- 15 Dec 2026, evening IST: pilots `077_madoff` and `078_how_banks_make_money` are finished, reviewed and have
  upload specs, but are NOT scheduled yet: the owner is choosing a narrator voice (7 samples sent; default stays
  `af_heart` in `films/_kit/voice.json`). At the next run: if the owner named a voice, set it, re-run
  `tools/film_build.sh films/<id> voice` + `final` + `tools/film_spec.py` for 077, 078 and any finished remake, check
  frames, then schedule; if not, schedule them with the current voice at the next free Short slots.
  (Chatterbox, the more natural voice, is installed only in this container at /home/user/tts-venv; if chosen, write
  `tools/chatterbox_take.py`, commit the generated `audio/takes/*.wav` since it is not deterministic, and add the
  install to setup.sh.)
- Remakes in progress: `079_raise_vs_switch` (old 033), `080_credit_score` (old 037). Review both (contact sheet,
  facts only from the old spec), then `film_spec.py`, schedule, upload.
- Next in line: a long film (start with `L005_airlines` -> `L018_airlines`, target 5-7 min), then the Shorts with
  the most old views in `pipeline/remake_queue.json`.

- 15 Dec, late evening IST: `079_raise_vs_switch` and `080_credit_score` are finished, reviewed, with upload specs
  (not scheduled; same voice question as the pilots). Long film `L018_airlines` (old L005) is being built in
  stages: stage 1 (script, voice, LAYOUT.md, scaffolding, chapter 1) is running; then one agent per 1-2 chapters
  reading `films/L018_airlines/STATE.md`, then a finishing agent (pull-back, full render, captions, review).
  The account's 5-hour usage limit stopped two agents once: run ONE film agent at a time.

- 16 Dec, ~02:30 IST: `L018_airlines` (6:52, six chapters) is FINISHED and reviewed (final contact sheet clean;
  one 0.3 s label overlap at 6:17.9 is fixed in source but not in the rendered file: it will be right after any
  re-render). Upload spec, thumbnail and chapters file are built. Staged method that worked for a long film:
  stage 1 (script, voice, LAYOUT.md, scaffolding, ch 1), then 2 chapters per agent reading STATE.md, then a final
  agent (last chapter, finale, continuity pass, full render, review). About 350-400k tokens per stage, 51 min render.
- Ready to schedule (5 films): 077_madoff, 078_how_banks_make_money, 079_raise_vs_switch, 080_credit_score,
  L018_airlines. Owner has not named a voice yet: at the morning run, schedule them with the current voice unless
  the owner has answered (Shorts: next free 06:30 / 18:30 / 22:30 IST slots, at least 3 h ahead; L018: Wed 16 Dec
  23:30 IST), run tools/upload_pending.sh, then continue the queue ONE film agent at a time.

- 16 Dec, ~10:30 IST: uploaded and scheduled (voice af_heart): 077 Wed 18:30, 078 Wed 22:30, L018 Wed 23:30,
  080 Thu 06:30, 079 Thu 18:30, 081 Thu 22:30, 082 Fri 06:30 (all IST). Next free Short slot: Fri 18 Dec 18:30.
  Next long slot: Fri 18 Dec 23:30 -> `L019_costco` (old L001), stage 1 running; then 2 chapters per agent,
  then the final stage (as for L018). After L019: Shorts 083 (old 039 DCA vs lump sum), then by old views.
  Thumbnails: check every `output/<id>_thumb.png` by eye (cut-outs of low-res photos look rough; a photo with a
  second person must be swapped for one showing only the subject).

- 16 Dec, ~21:00 IST: scheduled so far (all uploaded): 077 Wed 18:30 (public), 078 Wed 22:30, L018 Wed 23:30,
  080 Thu 06:30, 079 Thu 18:30, 081 Thu 22:30, 082 Fri 06:30, 083 Fri 18:30, 084 Fri 22:30, L019 Fri 23:30,
  085 Sat 06:30. Next free slots: Sat 19 Dec 18:30 and 22:30 (Shorts), Sun 20 Dec 06:30 / 18:30, Sun 22:30 = news
  Short (made Saturday), Mon 21 Dec 23:30 (long -> next long: L003 index funds as `L020_index_funds`).
  Next Shorts by old views: 023 inflation $100, 024 expense ratio, 030 Zerodha, 049 Amul, 064 Tata Nano,
  027 lifestyle inflation, 019 real hourly wage, 017 UPI, 050 dividends vs buybacks.
  The 5-hour usage limit stops agents about once per window (a long film ~1.5M tokens, a Short ~0.4M): when an
  agent fails with a rate-limit error its files are intact; check `out/` before resuming (L019's final render had
  finished and only the review was missing).
- 16 Dec, ~22:20 UTC (owner orders): (1) "stop making videos, just upload what is made; after the stock is over,
  make new videos" -> no new films until the scheduled stock is nearly used up (last slot Sat 19 Dec 22:30 IST).
  `films/088_tata_nano` is paused (script + Kokoro voice, no scene): rebuild its voice with the natural narrator
  before building it. (2) Thumbnails changed: every film's thumbnail is now its own hook frame
  (`tools/film_thumb.py`, called by `tools/film_spec.py`); all 13 uploaded films got new thumbnails. (3) "Use a
  human voice": the narrator is now Chatterbox (`films/_kit/voice.json`, venv /home/user/tts-venv, setup.sh
  installs it; `tools/chatterbox_film.py` checks every line with Whisper). The 10 films not yet public were
  re-voiced, re-rendered and swapped into their slots (old copies deleted). 077, 078, L018 (already public) keep
  the old Kokoro voice. Short re-voice + render takes ~12-14 min, a 6-min long film ~95 min.

- 19 Dec, ~17:40 IST: stock ran out on the 19th, production resumed (owner order: "after the stock gets over, make
  new videos"). Made, reviewed, uploaded and scheduled (natural Chatterbox voice): 088 Tata Nano Sun 06:30, 090 real
  hourly wage Sun 18:30, 089 news BoJ Sun 22:30, 091 Zerodha Mon 06:30, 092 lifestyle inflation Mon 18:30, 093 Rule of
  72 Mon 22:30, L020 index funds Mon 23:30 (6:47, blueprint running track, 4 stages). Next: Tuesday Shorts 094
  dividends vs buybacks (old 050, running) 06:30, 095 Kodak (old 042) 18:30, 096 minimum payment trap US (old 014)
  22:30; then Wed 23 Dec 23:30 long `L021_apple_1997` (old L014, case study; staged like L020), then Wed/Thu Shorts
  (049 Amul for an India slot; keep India stories ~1 in 5), Fri long L002 compounding.
  Lessons: a Short agent takes ~35 min; a long film ~5 h over 4 stages; one heavy agent at a time.
- 19 Dec, ~20:45 UTC: Tuesday done: 094 dividends vs buybacks 06:30, 095 Kodak 18:30, 096 minimum payment trap
  22:30. L021 Apple 1997 (old L014; paper ledger look, money column of net income, 6:36, 4 stages) uploaded for
  Wed 23 Dec 23:30 IST (https://youtu.be/aD1pQwG8UQY). Its description was over YouTube's 5,000 bytes with the
  photo credits: keep long-film descriptions under ~3,900 bytes before credits (film_spec re-adds the
  "recreations" line unless the description already says "recreat"). Next: Wed Shorts 097 market cap (old 028)
  06:30, 098 Amul (old 049, India story) 18:30, 099 4% rule (old 067) 22:30; Fri 25 Dec 23:30 long
  `L022_compounding` (old L002).
- 19 Dec, ~23:00 UTC: Wednesday 23 Dec done: 097 market cap 06:30 (black LED market wall), 098 Amul 18:30 (kraft
  dispatch carton; Chatterbox says "Uh-mool", captions "Amul"), 099 4% rule 22:30 (walnut desk, brass coins), L021
  23:30. Next: Thu 24 Dec Shorts 100 buying a share (old 016, markets) 06:30, 101 gyms (old 059, business) 18:30,
  102 car loan (old 031, money_math) 22:30; Fri 25 Dec 23:30 long `L022_compounding` (old L002); Sat 26 Dec makes
  the Sun 27 Dec 22:30 news Short.

## 20 Dec 2026 ~05:00 UTC: L022 compounding uploaded
- `L022_compounding` (remake of L002; look "SNOW: THE LONG HILL", natural voice, 6:31, 10 chapters, thumb_t 2.6) uploaded as
  https://youtu.be/3hx-0vTNeXQ, airs **Fri 25 Dec 23:30 IST**. Description 2,283 bytes. Built in 4 stages (STATE.md FINISHED).
  Note: its score is mixed outside `tools/film_build.sh final` (mix command in its STATE.md).
- Scheduled through Fri 25 Dec 23:30 IST, except Fri's three Shorts.
- Next: Fri 25 Dec Shorts 06:30 `103` UPI free (old 017, business, ₹), 18:30 `104` Phil Knight (old 062, founder),
  22:30 `105` bonds (old 046, markets); then Sat 26 Dec Shorts + the Sun 27 Dec 22:30 news Short (made Sat 26 Dec);
  next long for Mon 28 Dec 23:30: L010 Netflix vs Blockbuster or L006 inflation.
- 103 UPI free (old 017; look "the shop counter", teal wood, marigold sign) uploaded https://youtu.be/QHv4IsL1Jpw,
  airs Fri 25 Dec 06:30 IST. Next: 104 Phil Knight (Fri 18:30), 105 bonds (Fri 22:30).
- 104 Phil Knight (old 062; look "the cinder track", 1960s track at dusk) uploaded https://youtu.be/pxSxEd45vQA,
  airs Fri 25 Dec 18:30 IST. Next: 105 bonds (Fri 22:30).
- 105 bonds (old 046; look "black marble bank counter", gold leaf) uploaded https://youtu.be/6UuVXIuCH54, airs
  Fri 25 Dec 22:30 IST. **Friday 25 Dec complete.**
- Next: Sat 26 Dec 06:30 `106` save for a million (old 041, money_math), 18:30 `107` Narayana Murthy (old 054,
  founder, ₹), 22:30 `108` side income (old 043, earn_more); Sun 27 Dec 06:30 Sara Blakely (old 047), 18:30 no-cost
  EMI (old 045), 22:30 news Short (made Sat 26 Dec); Mon 28 Dec 23:30 long L010 Netflix vs Blockbuster.
- 106 save for a million (old 041; look "pantry wall at dusk", jars and gold taps) uploaded https://youtu.be/C-NtsgNR8DQ,
  airs Sat 26 Dec 06:30 IST. Lesson from its review: keep a Short's top line of text >= 7% below the top edge (YouTube
  icons); agents now told so. Next: 107 Narayana Murthy (Sat 18:30), 108 side income (Sat 22:30).
- 107 Narayana Murthy (old 054; look "1980s office desk under glass", oxblood felt, gold leaf) uploaded
  https://youtu.be/joEM23Q3gos, airs Sat 26 Dec 18:30 IST. Note: its two Eczar weights in `fonts/` are custom
  builds (not in git); rebuild steps at the top of its scene.py. Next: 108 side income (Sat 22:30).
- 108 side income (old 043; look "the honey house wall", charred cedar, beehive frames, 1 cell = $500) uploaded
  https://youtu.be/yCGDcMDj8Rs, airs Sat 26 Dec 22:30 IST. **Saturday 26 Dec complete.** Next: Sun 27 Dec 06:30
  `109` Sara Blakely (old 047, founder), 18:30 `110` no-cost EMI (old 045, financing_traps, ₹), 22:30 news Short
  (made Sat 26 Dec); Mon 28 Dec 23:30 long L010 Netflix vs Blockbuster.
- 109 Sara Blakely (old 047; look "the cutting table", green cutting mat, sewing pattern, chalk) uploaded
  https://youtu.be/qa2z9oLiVwg, airs Sun 27 Dec 06:30 IST. Next: 110 no-cost EMI (Sun 18:30).
- 110 no-cost EMI (old 045; look "the weigh-house wall", indigo tiles, brass merchant's balance, weights) uploaded
  https://youtu.be/XIre3ZVrVCY, airs Sun 27 Dec 18:30 IST. Shared credit file for the rawpixel card photo now names
  "rawpixel.com (photographer not named)" instead of "unknown". Next: long L010 Netflix vs Blockbuster (Mon 28 Dec
  23:30), then Mon 28 Dec Shorts; news Short for Sun 27 Dec 22:30 is made Sat 26 Dec.
- L023 Netflix vs Blockbuster (old L010; look "the cutting room", one 35mm strip of six reels on a light table,
  cerise grease pencil, one token = $100M; disputed 2000 meeting shown as TAKE 1 / TAKE 2) uploaded
  https://youtu.be/MtKO61mwFes, 7:42, airs Mon 28 Dec 23:30 IST. Built in 4 stages (20 Dec).
  Next Shorts for Mon 28 Dec: 06:30 `111` car depreciation (old 068, money_math; agent started 20 Dec), 18:30
  McDonald's rent (old 056, business), 22:30 stock splits (old 071, markets).
- 111 car depreciation (old 068; look "used-car lot at night from above", asphalt, stall lines, pennants, hatched
  value lost) uploaded https://youtu.be/XBbUFxerhTs, airs Mon 28 Dec 06:30 IST. Note: says $14,311 (51,109 x 0.28 =
  14,310.52; the old spec truncated to 14,310). `tools/film_thumb.py` now shrinks very grainy thumbs further until
  under 1.9 MB. Next: 112 McDonald's rent (old 056, Mon 18:30), then stock splits (old 071, Mon 22:30).
- 112 McDonald's rent (old 056; look "the surveyor's plat", ivory drafting linen, red property lines, engineer's
  scale) uploaded https://youtu.be/nt_qXyhl40w, airs Mon 28 Dec 18:30 IST. Next: 113 stock splits (old 071, Mon 22:30).
- 113 stock splits (old 071; look "the broker's window at night", leaded glass, gold leaf, lit panes) uploaded
  https://youtu.be/Hk-XkZEUing, airs Mon 28 Dec 22:30 IST. **Monday 28 Dec complete** (111, 112, 113 + long L023).
  Plan: Wed 30 Dec 23:30 long `L024_inflation` (old L006, 4 stages, started 21 Dec). Tue 29 Dec Shorts: 06:30 payday
  loans (old 069, financing_traps), 18:30 LEGO (old 065, case_study), 22:30 side hustle tax (old 074, earn_more).
  Wed 30 Dec: 06:30 mortgage prepay (old 048, money_math), 18:30 Starbucks (old 060, business), 22:30 S&P top 10
  (old 072, markets).
- 21 Dec 09:15 IST daily production run: nothing pending to upload; every video due so far is public, and every
  scheduled one (through Mon 28 Dec 23:30) is processed and waiting. The 10 "MISSING" rows are the old copies the
  owner deleted (each has a public new-film entry). The trigger's "don't start new films while >24 h is scheduled"
  check was for the 16-19 Dec pause (stock ran out on 19 Dec and production resumed per the owner's order); production
  continues one film at a time. In progress: L024 inflation stage 4 (Wed 30 Dec 23:30).
- L024 inflation (old L006; look "the penny", a giant polished copper coin with a spiral groove, verdigris accent, one
  bill = $100 with hollow bills) uploaded https://youtu.be/27l_OaGg_RI, 8:13, airs Wed 30 Dec 23:30 IST. Built in 4
  stages (21 Dec). Dating: screen and description say "as of 25 Nov 2026" (Fed 9 Dec decision and 10 Dec CPI not
  included). Note: `tools/film_build.sh final` would drop its coin cues and score; rebuild steps are in its STATE.md.
  Next: 114 payday loans (old 069, Tue 29 Dec 06:30; agent started 21 Dec), then LEGO (Tue 18:30), side hustle tax
  (Tue 22:30), mortgage prepay / Starbucks / S&P top 10 (Wed 30 Dec), next long for Fri 1 Jan 23:30.
- 114 payday loans (old 069; look "the time-clock wall", hammered steel, manila time cards, dot-matrix imprints)
  uploaded https://youtu.be/GnvDsGCZKlQ, airs Tue 29 Dec 06:30 IST. Next: 115 LEGO (old 065, Tue 18:30).
- 115 LEGO comeback (old 065; look "the workshop shadow board", brown pegboard with painted outlines, pine boards,
  cash cabinet; no drawn bricks/studs/logo) uploaded https://youtu.be/bVs2bJwBkTc, airs Tue 29 Dec 18:30 IST. Note:
  re-running `film_build.sh final` overwrites its hand-written credits.md. Next: 116 side hustle tax (old 074, Tue 22:30).
- 116 side hustle tax (old 074; look "the baker's bench", maple bench at night, a lattice pie cut to scale, powder
  lettering, bakery boxes) uploaded https://youtu.be/SIR4-8YsUwk, airs Tue 29 Dec 22:30 IST. **Tuesday 29 Dec
  complete.** Kit tip from its agent: tile textures with drawImageRect, not skia image shaders (2-3 s/frame -> 0.25 s).
  Next: 117 mortgage prepay (old 048, Wed 30 Dec 06:30), then Starbucks (old 060, Wed 18:30), S&P top 10 (old 072,
  Wed 22:30); long for Fri 1 Jan 23:30 (next long topic: L004 credit cards business).
- 117 mortgage prepay (old 048; look "the drywall and tape measure", 1 ft = 1 year, painter's-tape money strips,
  stencilled numbers) uploaded https://youtu.be/fBO4aAp6Pf4, airs Wed 30 Dec 06:30 IST. Rate kept at the old 7.28%
  (Freddie Mac, Nov 19, 2026), dated on screen ("late November" in the voice) per the owner's old-research-only
  order. Next: 118 Starbucks (old 060, Wed 18:30), then S&P top 10 (old 072, Wed 22:30).
- 118 Starbucks bank (old 060; look "the theatre cloakroom", oxblood beadboard, brass hooks, claim tickets, Art-Deco
  signwriting; no logo drawn) uploaded https://youtu.be/bptwGylj_NY, airs Wed 30 Dec 18:30 IST. Next: 119 S&P top 10
  (old 072, Wed 22:30), then the long for Fri 1 Jan 23:30.
- 119 S&P top 10 (old 072; look "the timber yard", 500 log ends in a yellow steel rack, log-end area = weight, top
  10 ringed in marking paint) uploaded https://youtu.be/098Xk0zzoxc, airs Wed 30 Dec 22:30 IST. **Wednesday 30 Dec
  complete** (117, 118, 119 + long L024). Next: long `L025_credit_cards_business` (old L004) for Fri 1 Jan 23:30
  (4 stages, started 21 Dec); then Thu 31 Dec Shorts (06:30 / 18:30 / 22:30) and Fri 1 Jan Shorts.
- 22-24 Dec: the account hit its weekly usage limit on 21 Dec (stage 4 of L025 stopped) and the session moved to a new
  machine, losing everything not in git (models, tts-venv, renders, L025's voice and fonts). 24 Dec: setup.sh rebuilt
  the tools; daily checks caught up (all 28 due films public, 22 scheduled ones processed, nothing missing); analytics
  note docs/analytics/2026-12-24.md (watched share 53.6%, about double the pre-restart videos; Tata Nano Short 1,015
  views; still 0 subscribers). L025's voice re-recorded with the same seeds: identical timings; audio and fonts now
  committed (new .gitignore rule + FILM_BRIEF "Saving work across machines"). L025 stage 4 restarted 24 Dec.
  Still to make: Sun 27 Dec 22:30 news Short (on Sat 26 Dec), Thu 31 Dec and Fri 1 Jan Shorts (3 each).
- L025 credit cards business (old L004; look "the payment circuit", a green circuit board with chips for the five
  parties, gold money beads on copper traces, one pad = $1B) uploaded https://youtu.be/i6i2ZuQvjB0, 7:02, airs Fri
  1 Jan 23:30 IST. Built in 4 stages (stage 4 redone 24 Dec on the new machine with the re-recorded, identical voice).
  Next: Thu 31 Dec Shorts: 06:30 `120_wework` (old 052, case_study; agent started 24 Dec), 18:30 IPL (old 057,
  business, India), 22:30 avalanche vs snowball (old 070, financing_traps). Fri 1 Jan: 06:30 start early (old 018,
  money_math, New Year), 18:30 Toys R Us (old 066, case_study), 22:30 quick commerce (old 058, business, India).
  News Short for Sun 27 Dec 22:30 is made Sat 26 Dec. Next long for Mon 4 Jan 23:30.
- 120 WeWork (old 052; look "the office tower at night", face-on facade, lit windows spell the figures and draw the
  bars at $100M / $1B a window, a red IPO banner unrolls and is pulled) uploaded https://youtu.be/cgG0giqsr60, airs
  Thu 31 Dec 06:30 IST. Next: 121 IPL money (old 057, Thu 18:30), then avalanche vs snowball (old 070, Thu 22:30).
- 121 IPL money (old 057; look "the hand-operated cricket scoreboard", green timber boards, steel number plates
  dropping onto brass hooks, cream name boards, marquee bulbs) uploaded https://youtu.be/taSNVsOXiA4, airs Thu 31 Dec
  18:30 IST. Next: 122 avalanche vs snowball (old 070, Thu 22:30).
- 122 avalanche vs snowball (old 070; look "the goods line at dawn", two rail lines on a blue-brick wall, AVALANCHE
  and SNOWBALL engines hauling the same three coal wagons, heaps shrink month by month to scale, interest shown as
  ember troughs) uploaded https://youtu.be/0GqN4UnoQXw, airs Thu 31 Dec 22:30 IST. **Thursday 31 Dec complete**
  (120, 121, 122). Next: 123 start early (old 018, Fri 06:30), then Toys R Us (old 066, Fri 18:30), quick commerce
  (old 058, Fri 22:30).
- 123 start early (old 018; look "the organ loft", a carved walnut organ, one pair of pipes per age 30-65, Maya's
  gold and Jake's tin, pipe height = balance to one scale, dull lower part = money put in; quiet synthesised organ
  bed) uploaded https://youtu.be/PCyhX4-uwD4, airs Fri 1 Jan 06:30 IST. Next: 124 Toys R Us (old 066, Fri 18:30),
  then quick commerce (old 058, Fri 22:30).
- 124 Toys R Us (old 066; look "the toy store stockroom at night", blue-and-orange pallet racking, kraft cartons =
  $10M, charcoal DEBT crates = $100M bow the beams, 735 parcels stamped CLOSED; synthesised music box) uploaded
  https://youtu.be/DUgb7qauNDY, airs Fri 1 Jan 18:30 IST. Next: 125 quick commerce (old 058, Fri 22:30).
- 125 quick commerce (old 058; look "the ten-minute city", an invented Indian city at night from above, dark stores
  as cool-white roofs with dashed 10-minute rings, riders as headlight trails, neon words; no photos) uploaded
  https://youtu.be/GuyfQRJAYyY, airs Fri 1 Jan 22:30 IST (one fix after review: line 10 had a ~2 s empty hold, now
  a to-scale 2,751 vs 1,240 bar pair). **Friday 1 Jan complete** (123, 124, 125 + long L025). Still open: Sun 27 Dec
  22:30 news Short (make Sat 26 Dec), Sat 2 / Sun 3 Jan Shorts, long for Mon 4 Jan 23:30.
- Long for Mon 4 Jan 23:30: `L026_rent_vs_buy` (old L009, the only remaining long with low overlap: L017 debt payoff
  repeats 122, L016 McDonald's repeats 112, L015 Nike repeats 104). Stage 1 started 24 Dec. Suggested order after:
  Wed 6 Jan L016 McDonald's, Fri 8 Jan L015 Nike, Mon 11 Jan L017 debt payoff. L007 UPI, L008 stock market, L011
  Buffett, L012 Nokia, L013 Dhirubhai were only ideas (no old spec, never made): they need new research.
- L026 rent vs buy (old L009; look "the quilt under the lamp", one patchwork quilt on dark floorboards, cream muslin
  stations, a marigold thread, renter indigo / buyer terracotta, one button = $1,000; felt-piano waltz score) built
  in 4 stages 24 Dec, uploaded https://youtu.be/BvifoYcg0tc, airs Mon 4 Jan 23:30 IST (7:35, 12 chapters,
  description 4,666 bytes). Still open: Sun 27 Dec 22:30 news Short (make Sat 26 Dec, next free id), Sat 2 / Sun 3 Jan
  Shorts (6 slots; remaining old topics 051 insurance types, 073 online income ads, 063 Ray Kroc, 075 Costco hot
  dog, 061 extended warranty; the 6th slot needs a new topic), next long Wed 6 Jan (L016 McDonald's).
- 126 term vs whole life (old 051) started 24 Dec for Sat 2 Jan 06:30 IST.
- 126 term vs whole life (old 051): THE LANTERN GARDEN, 41 s, 110 words, voice checked 1.00, -15.0 LUFS. Uploaded
  https://youtu.be/yT_Mi5Q5XDg, airs Sat 2 Jan 06:30 IST. Still open for Sat 2 / Sun 3 Jan: 5 Short slots
  (old 073, 063, 075, 061 + one new topic).
- 127 Ray Kroc (old 063) started 25 Dec for Sat 2 Jan 18:30 IST.
- 127 Ray Kroc (old 063): 1950s soda-fountain back bar, 43 s, 124 words, voice medium.en 12/12, -15.0 LUFS. Uploaded
  https://youtu.be/xvX31WOjXiY, airs Sat 2 Jan 18:30 IST. Still open for Sat 2 / Sun 3 Jan: 4 Short slots
  (old 073, 075, 061 + one new topic).
- 128 Costco hot dog (old 075) started 25 Dec for Sat 2 Jan 22:30 IST.
- 128 Costco hot dog (old 075): walk-in freezer at night, 40 s, 119 words, voice medium.en 12/12, -14.9 LUFS. Uploaded
  https://youtu.be/zlNZeCZKeqY, airs Sat 2 Jan 22:30 IST. Still open for Sun 3 Jan: 3 Short slots (old 073, 061 +
  one new topic).
- 129 online income ads (old 073) started 25 Dec for Sun 3 Jan 06:30 IST.
- 129 online income ads (old 073): floodlit billboard at night, 43 s, 124 words, voice medium.en 12/12, -15.0 LUFS.
  Uploaded https://youtu.be/n0RxROrrBmQ, airs Sun 3 Jan 06:30 IST. Still open for Sun 3 Jan: 18:30 (old 061
  extended warranty) and 22:30 (new topic).
- 130 extended warranty (old 061) started 25 Dec for Sun 3 Jan 18:30 IST.
- 130 extended warranty (old 061): fortune teller's table at a night fair, 44 s, 124 words, voice medium.en 13/13,
  -15.0 LUFS. Uploaded https://youtu.be/DWxsStFMRDo, airs Sun 3 Jan 18:30 IST. All old Short topics with research are
  now remade. Still open: Sun 27 Dec 22:30 news Short (make Sat 26 Dec), Sun 3 Jan 22:30 (news Short, Sat 2 Jan run),
  longs from Wed 6 Jan (L016 McDonald's, L015 Nike, L017 debt payoff), then new Short topics from Mon 4 Jan.
- L027 McDonald's long (old L016) stage 1 started 25 Dec for Wed 6 Jan 23:30 IST (4-stage build).
- L027 stage 1 committed (3f87aa7; voice frozen, hash in scratchpad/L027/voice_hash.txt). Stage 2 (ch2-3) started 25 Dec.
- L027 stage 2 committed (c7c9f4a: ch2 where the money comes from, ch3 what it keeps). Stage 3 (ch4-5) started 25 Dec.
- L027 stage 3 committed (c981339: ch4 the landlord, ch5 one restaurant's checks). Stage 4 (ch6, finale, sound, render, thumb, spec) started 25 Dec.
- L027 McDonald's finished and uploaded 25 Dec: BsvH97Csw-o, private, public Wed 6 Jan 23:30 IST (8:02, thumbnail set). L028 Nike (remake of L015, airs Fri 8 Jan 23:30 IST) stage 1 started 25 Dec.
- L028 Nike stage 1 committed (c4e8835: the pattern bench, 93 lines, 8:01.7, ch1 the shoe dog). Stage 2 (ch2-3) started 25 Dec.
- L028 Nike stage 2 committed (36f2241: ch2 the breakup and $35 logo, ch3 the waffle iron). Stage 3 (ch4-5) started 25 Dec.
- L028 Nike stage 3 committed (864463f: ch4 the cash gap, ch5 going public and the Jordan bet). Stage 4 (ch6, finale, sound, render, thumbnail, spec) started 25 Dec.
- L028 Nike finished and uploaded (rQB6KVUb6sw, private, goes public Fri 8 Jan 23:30 IST). Next long: L029 debt payoff (from L017 spec) for Mon 11 Jan; news Short 131 for Sun 27 Dec 22:30 IST on the Sat 26 Dec run.
- L029 debt payoff (remake of L017, airs Mon 11 Jan 23:30 IST) stage 1 started 25 Dec, brief adapted from L028's.
- L029 debt payoff stage 1 committed (12d9fc4: the pump room, ch1 why debt costs so much). Stage 2 (ch2-3) started 25 Dec.
- L029 debt payoff stage 2 committed (e841c51: ch2 one household four debts, ch3 the race). Stage 3 (ch4-5) started 25 Dec.
- L029 debt payoff stage 3 committed (9072bd5: ch4 what research says, ch5 lower the rate?). Stage 4 (ch6, finale, sound, render, thumbnail, spec) started 25 Dec.
- L029 debt payoff finished and uploaded 26 Dec (mytcnh3Hhes, private, public Mon 11 Jan 23:30 IST, 8:09, thumbnail set). All remakes with old research are now done. News Short 131 (Sun 27 Dec 22:30 IST) started; a Trend Researcher is picking new Short topics for Mon 4 Jan onward. Next longs: the 5 planned topics with no old spec (fresh research allowed by AUTOPILOT), first for Wed 13 Jan.
- News Short 131 US-China truce uploaded 26 Dec (Cdsk8HAXTk8, private, public Sun 27 Dec 22:30 IST). New Shorts 132-151 planned for 4-10 Jan (pipeline/topics/new_shorts_2027-01.json); 132 New Coke started. Briefs: python3 pipeline/briefs/make_brief.py NUM (looks list: pipeline/briefs/looks_used.txt, add each new look).
- Schedule lines: use printf '%-28s %s\n' (with a space): a 28-character id ran into its date once (133) and the upload skipped it.
- 26-27 Dec: Shorts 148 Ambassador (Sat 9 Jan 18:30), 149 degree earnings (Sat 22:30), 150 Buffett Coke (Sun 10 Jan
  06:30), 151 Sensex (Sun 18:30; line 7 re-voiced to "dipped below 80,000 more than once"), 152 negative equity car
  loan (Mon 11 Jan 18:30) made, reviewed, uploaded. 32 more new topics researched and planned as 153-191 for 11-24 Jan
  (planned_id/planned_slot_ist in pipeline/topics/new_shorts_2027-01.json; reserves: rupee_1947_myth,
  cost_of_raising_child). News Shorts take ids 192+ (Sun 3, 10, 17, 24 Jan 22:30, made each Saturday).
- L030 UPI long (fresh research, b1af7e9; airs Wed 13 Jan 23:30 IST) stage 1 started 27 Dec. Order from here, one film
  agent at a time: L030 stage 1 -> Short 153 -> stage 2 -> 154 -> stage 3 -> 155 -> stage 4. Before L030's final
  render, re-check the 0.4% UPI fee status and the 30% market-cap deadline (FEE_STATUS / STATUS_AS_OF in facts.py).
  Next longs after L030: Fri 15 Jan and Mon 18 Jan from L011 Buffett, L008 stock market, L012 Nokia, L013 Dhirubhai
  (each needs a fresh research step like L030's).
- L030 UPI stage 1 committed (deaa069: the exchange switchboard, 102 lines, 7:50.2, ch1 a cash country). Short 153 Nintendo started 27 Dec; L030 stage 2 brief ready (scratchpad/briefL030_2.txt).
- 27 Dec: Short 153 Wii U uploaded (GPgpo-UcpIo, public Mon 11 Jan 06:30 IST). L030 stage 2 committed (8d76642: ch2 one address, ch3 the shock). Short 154 Titan started; L030 stage 3 brief ready (scratchpad/briefL030_3.txt).

- 27 Dec: Short 154 Titan approved (1646856) and uploaded: k04uHrTb99M, private, publishAt 2027-01-11T17:00Z (Mon 11 Jan 22:30 IST), PT41S, thumbnail set. L030 stage 3 (ch4-5) agent started with scratchpad/briefL030_3.txt. Brief 155 (net_worth_median_vs_average, Tue 12 Jan 06:30) generated; launch after stage 3 is reviewed.
- 27 Dec: L030 stage 3 reviewed and committed (6b1849d): ch4 the curve, ch5 who pays; facts OK, voice hash OK, only hero/typed changed. Two carry-over fixes for stage 4: 4A left block crowding (tags on the source block, NO MONTHLY FIGURE overlap, "•" used twice) and 4E's "THE OTHER 90.3% -> RTGS" wording. Short 155 (net worth median vs average) agent started. Stage 4 brief written (scratchpad/briefL030_4.txt): ch6 + finale + fixes + sound + 1080p render + thumbnail + spec + rerender_status.sh. Status re-checked 27 Dec: fee still ON HOLD (no new date), cap deadline 31 Dec 2026 with an extension reported as weighed. HOLD the L030 upload until the cap status is known after 31 Dec; then update constants, run rerender_status.sh, film_spec, upload for Wed 13 Jan 23:30 IST.
- 2026-12-27: Short 155 (median vs average net worth) uploaded TGsg6M_WOU4, private, publishAt 2027-01-12T01:00Z (06:30 IST), PT40S, thumbnail set. L030 stage 4 agent started (only film agent). brief156 (overdraft) ready to launch after L030 stage 4.
- 2026-12-27: L030 stage 4 reviewed and committed (b43a7fd): ch6 + finale + ch4 fixes (4A spacing, 4E 'OTHER SYSTEMS'), 7:50.2, -15.0 LUFS / -1.5 dBTP, FACTS_OK, voice hash OK, script diff hero/typed only, rerender_status.sh tested (33 min, byte-identical). NOT scheduled yet: reminder trig_01XWFxbnYGXFAwb35ERp36Dc fires 1 Jan 2027 11:13 IST to re-check cap/fee status, re-render the status spans if needed, then schedule Wed 13 Jan 23:30 IST and upload. Note: Whisper hears line 16 'N-P-C-I' as 'and PCI' in the full mix only (fine in voice-only/stems). Short 156 (overdraft) agent started.
- 2026-12-27: Short 156 (overdraft 17,000% APR) uploaded XMwGD5ldJIs, private, publishAt 2027-01-12T13:00Z (18:30 IST), PT43S, thumbnail set. Short 157 (Quibi) agent started.
- 2026-12-27: Short 157 (Quibi) uploaded, see posted.json; Short 158 (AWS) agent started.
- 2026-12-27: Short 158 (AWS) uploaded, see posted.json. Short 159 (FD real return) agent started; HOLD its upload until India's Dec 2026 CPI (~12 Jan 16:00 IST), then update CPI constant if needed (films/159_fd_real_return_india/update_cpi.md), schedule 2027-01-13T18:30:00+05:30 and upload.
- 2026-12-27: Short 159 (FD real return) made and committed (8079846), NOT scheduled: reminder trig_01J4qSKPoG2oboEHuKTcy2gh fires 12 Jan 2027 17:13 IST to check Dec CPI (MoSPI release 12 Jan), update via update_cpi.md if needed, then schedule 2027-01-13T18:30:00+05:30 and upload. Short 160 (freelance rate) agent started.
- 2026-12-27: Short 160 (freelance rate) uploaded, see posted.json. Short 161 (Google pays Apple) agent started.
- 2026-12-27: Short 161 google_pays_apple_20b uploaded w8FZtUkOZP0, private, publishAt 2027-01-14T01:00Z (06:30 IST), PT41S, thumbnail set. Appeal argument set 28 Jan 2027, so no ruling before air. Short 162 (toblerone_shrinkflation) in production.
- 2026-12-27: Short 162 toblerone_shrinkflation uploaded xtuC7aF70D4, private, publishAt 2027-01-14T13:00Z (18:30 IST), PT42S, thumbnail set. Short 163 (nirma_vs_surf) in production.
- 2026-12-27: Short 163 nirma_vs_surf uploaded 14unNjVAALQ, private, publishAt 2027-01-14T17:00Z (22:30 IST), PT39S, thumbnail set. Short 164 (bessembinder_4_percent_stocks) in production.
- 2026-12-27: disk housekeeping: deleted out/final_captions.mp4 masters for L025, L026, L027 (all uploaded; crf-21 copies kept in output/).
- 2026-12-27: Short 164 bessembinder_4_percent_stocks uploaded vxzuTXInx0M, private, publishAt 2027-01-15T01:00Z (06:30 IST), PT38S, thumbnail set. Short 165 (rent_to_own_tv) in production.
- 2026-12-28: Short 165 rent_to_own_tv uploaded 6VgSGXx6Fwo, private, publishAt 2027-01-15T13:00Z (18:30 IST), PT37S, thumbnail set (true peak -1.0 dBTP, within YouTube's -1). Short 166 (gratuity_formula_india) in production, with an extra rules-check note in its brief.
- 2026-12-28: Short 166 gratuity_formula_india finished and reviewed (40.8 s, -15.0 LUFS, -1.7 dBTP, FACTS_OK). HELD, not in schedule.txt: a proposal to raise the gratuity ceiling to Rs 25 lakh for bank employees was forwarded 14-16 Dec 2026, and the film says 'capped at Rs 20 lakh'. Re-check folded into reminder trig_01J4qSKPoG2oboEHuKTcy2gh (12 Jan 2027 17:13 IST); target slot 2027-01-15T22:30:00+05:30.
- 2026-12-28: Short 167 zimbabwe_35_quadrillion uploaded Q9NKSAkbLeg, private, publishAt 2027-01-16T01:00Z (06:30 IST), PT41S, thumbnail set. Short 168 (penny_doubling_30_days) in production.
- 2026-12-28: Short 168 penny_doubling_30_days uploaded qK-GEYgg6PI, private, publishAt 2027-01-16T13:00Z (18:30 IST), PT41S, thumbnail set. Short 169 (sebi_fno_0_5_percent) in production.
- 2026-12-28: daily production task's stored prompt rewritten to the current continuous new-topic workflow. Long film L031_buffett (for Fri 15 Jan 23:30 IST) started: research stage running alongside Short 169.
- 2026-12-28: disk housekeeping: deleted out/final_captions.mp4 masters for L028, L029 (uploaded; crf-21 copies kept in output/). Buffett died 1 Dec 2026 (Berkshire release via Business Wire; CNBC): L031 must treat it factually, past tense, not as a hook. Shorts 082/150 checked: historical wording, fine.
- 2026-12-28: Short 169 sebi_fno_0_5_percent uploaded wgeIKY-1e-s, private, publishAt 2027-01-16T17:00Z (22:30 IST), PT40S, thumbnail set. L031 Buffett stage 1 running (only film agent).
- 28 Dec: L031 Buffett stage 1 reviewed and committed (57560c7; mill look, 93 lines voiced, 8:01, ch1 built). Stage 2 started (ch II-III) with one voice fix first: line 73 "now trades above $860,000" -> "more than $800,000" (the 18 Dec close $863K is too close to the threshold for a 15 Jan air date; screen keeps the dated close).
- 28 Dec: L031 stage 2 reviewed and committed (bbea191; ch II-III, line 73 re-voiced, film now 8:00.4). Stage 3 started (ch IV-V incl. line 75 under the care rules).
- 28 Dec: L031 stage 3 reviewed and committed (6c52a1f; ch IV-V, line 75 handled per care rules). Stage 4 started (ch VI, finale, sound/score, 1080p render, thumbnail, spec). Housekeeping: deleted 48 duplicate out/final_captions.mp4 of uploaded Shorts (byte-identical to output/<id>.mp4; kept 159 and 166, held), freed 4.6 GB; disk 15 GB free.
- 28 Dec: L031 Buffett stage 4 reviewed (e834827): 8:00.4, -15.0 LUFS / -1.8 dBTP, end screen right 40% empty, thumbnail 1B (portrait + $1.2 TRILLION), 11 chapters, description 3,036 bytes (build_body); death facts re-checked by WebSearch (1 Dec 2026, aged 96; Class A ~$860k). Scheduled (aeba5b2) and uploaded: jF5C1fVtywY, private, publishAt 2027-01-15T18:00:00Z (Fri 15 Jan 23:30 IST), PT8M1S, thumbnail set, playlist added. Score judged by measurement only (no listen).
- 28 Dec: Short 170 Meta Reality Labs $83.6B started (slot Sun 17 Jan 06:30 IST). L032_dhirubhai research started (long for Mon 18 Jan 23:30 IST; picked over Nokia/L008 because India company stories lead the analytics).
- 28 Dec: L032 Dhirubhai research reviewed and committed (77c3464): title idea "How Dhirubhai Ambani Built Reliance From a Table and a Chair"; CARE rules (one attributed Reuters 2002 sentence + his reply; split as one dated 2005 fact); folklore figures dropped (Rs 15,000 capital, office size, AGM crowd). Jio IPO size checked by WebSearch (Rs 30,188 vs 30,213 crore reported: say "about Rs 30,000 crore"). Stage 1 brief ready (scratchpad briefL032_1.txt); starts after Short 170 (one film agent at a time).
- 28 Dec: Short 170 meta_reality_labs_83b reviewed (42.8 s, -15.0 LUFS / -1.6 dBTP, loop ok, facts re-checked vs Meta's FY2025 release) and committed (a02adf9); uploaded mspIM119kxM, private, publishAt 2027-01-17T01:00Z (06:30 IST), PT43S, thumbnail set. L032 Dhirubhai stage 1 started (only film agent).

- 28 Dec 2026: L032 Dhirubhai stage 1 reviewed and committed (31f21f2): THE THAAN look (teak counter, one bolt yarn→suiting→shirting→polyester→steel→pipeline, rani pink, ONE SWATCH), 7:26.6, 1,249 words, frozen Chatterbox voice, ch1 built. Description fixed to Reliance's own wording "India's largest private sector company" (its boilerplate; "conglomerate" had no Reliance page). Stage 2 launched (briefL032_2.txt): first re-voices line 6 with "company", then builds ch2-3.
- 28 Dec 2026: L032 stage 2 reviewed and committed (6919f44): line 6 re-voiced ("India's largest private sector company", both Whisper checks exact; lines 7-83 now 0.245 s earlier, length 446.334 s); ch2 (Naroda 1966, THE CHAIN strip, Vimal, 1975 World Bank, VOA clipping, BSE photo, 1977 card) and ch3 (₹2.82 cr / 58,000 / ≈₹486, 7× swatches, debentures 6 vs 94 swatches ≈16×, AGM paper crowd, trust + Dalal Street, chain link 3 "?"). Stage 3 launched (briefL032_3.txt: ch4 the chain + crude payoff, ch5 with the CARE rules for lines 58-62).
- 28 Dec 2026: L032 stage 3 reviewed and committed (a307ad6): ch4 (1982 Patalganga polyester spool, 1991 Hazira steel plate + delicensing page, Jamnagar 27 MTPA gauge, 1999 feedstock page, 1C's open question answered CRUDE OIL on line 49, ₹25,000 cr / <36 months / >25% his claim, all five chain links lit on line 52, shareholder ladder 1 → 37.9 figures, 1 IN 4) and ch5 (400× + 60.3 figures, Aden dream, line 58 plain card no motion/pink/sound, Reuters sentence + his reply plain, June 2005 two plain columns, ₹150 desk card + ?). Stage 4 launched (briefL032_4.txt): ch6, finale, sound/score (tanpura/santoor-like, no sfx on line 58, level score 58-62), full render, thumbnail, spec.
- 28 Dec 2026: L032 Dhirubhai stage 4 reviewed and committed (ccbb1e1): ch6 (Fresh 2006 / Jio 542M / Jamnagar 1.4 mb/d stencils, ₹1,000→₹56,88,750 account book + past-results slip, ladder 87.5 figures ≈87×, 10,705 swatches for Jio Platforms ₹30,188 cr, ₹18.25 lakh cr log rod ≈1.8 lakh×, three copy tickets, four can't-copy limits), finale (whole counter, right 40% empty), 110 code sfx (none 292.0-300.8 s), tanpura/santoor-like score 80 bpm; 7:26.3, -15.0 LUFS / -2.5 dBTP, FACTS_OK, thumbnail = hook frame at 18.1 s, 11 chapters (line-55 chapter renamed "2002-2005: the handover"), description 3,515 bytes. Facts re-checked by WebSearch (Jio listing 28 Oct 2026; 542M is Reliance's 30 Sep 2026 figure; BT ₹18.25 lakh cr on 2 Dec after the Nov rally). Scheduled (1cebaa0) and uploaded: 2m-R8peYL94, private, publishAt 2027-01-18T18:00:00Z (Mon 18 Jan 23:30 IST), PT7M27S, thumbnail set, playlist added. Masters out/final*.mp4 deleted (output/L032_dhirubhai.mp4 kept). Sound judged by measurement only (no listen). looks_used now lists L030-L032 (deef9a8). Short 171 (investment_scams_8_6_billion, Sun 17 Jan 18:30 IST) in production. Next long: Wed 20 Jan or later (L012 Nokia or L008 stock market).
- 28 Dec 2026: Short 171 investment_scams_8_6_billion reviewed (37.1 s, -15.0 LUFS / -1.4 dBTP, loop ok, FACTS_OK; $8.6B / $20.9B / 41% / $7.2B checked vs FBI IC3 2025 report and news coverage; 'Americans' wording as the FBI and press frame it, screen says 'reported to the FBI') and committed (8cc287a); uploaded EMeBzsmRArg, private, publishAt 2027-01-17T13:00Z (18:30 IST), PT38S, thumbnail set. Duplicate out/final_captions.mp4 deleted. Short 172 (us_64_percent_world_stocks, Mon 18 Jan 06:30 IST) in production.
- 2026-12-28: Short 172_us_64_percent_world_stocks uploaded -4QHsGu1LJU (private, publishAt 2027-01-18T01:00Z = Mon 18 Jan 06:30 IST). Short 173 flipkart_walmart_1_lakh_crore in production (Mon 18 Jan 18:30 IST).
- 2026-12-28: Short 172 had white-noise bursts (make_score.py read build_sfx's 24-bit sfx.wav as 16-bit). Fixed (637c02a), re-mixed -15.0 LUFS, swapped: new ejMXmOMqK0o for the same slot (2027-01-18T01:00Z), broken private copy -4QHsGu1LJU deleted (posted.json superseded). All other masters scanned clean; new tools/noise_scan.py + brief template check. Short 173_flipkart_walmart_1_lakh_crore reviewed (41.9 s, -15.0 LUFS / -1.1, loop 3.08, noise 0; description adds PhonePe's Dec 2022 separation, UPI about 45% = 11.1/24.72 bn), uploaded mY2NHQgCrSU, private, publishAt 2027-01-18T13:00Z (18:30 IST), PT42S, thumbnail set, playlists 2 added. Short 174 deferred_interest_trap in production (Mon 18 Jan 22:30 IST).
- 2026-12-28: Short 174_deferred_interest_trap reviewed (38.7 s, -15.0 LUFS / -1.5, loop 2.24, noise 1 = whoosh, FACTS_OK; CFPB 2017 example and Bankrate 2025 30.14% checked) and committed (a58fe23); uploaded GRIXkf7QYM4, private, publishAt 2027-01-18T17:00Z (22:30 IST), PT39S, thumbnail set, playlist added. Short 175 youtube_1_65_billion in production (Tue 19 Jan 06:30 IST).

- Short 175 uploaded: 9ZMTtHpQG8M, private, publishAt 2027-01-19T01:00:00Z (Tue 19 Jan 06:30 IST), PT39S, processed, thumbnail set, playlist added. Title changed "Makes" -> "Brings In" (revenue).

- Short 176 uploaded: dxjPt_3dSOI, private, publishAt 2027-01-19T13:00:00Z (Tue 19 Jan 18:30 IST), PT41S, processed, thumbnail set, playlist added.

- Short 177 uploaded: 2XorNMp8kCM, private, publishAt 2027-01-19T17:00:00Z (Tue 19 Jan 22:30 IST), processed, thumbnail set, playlist added.

- Short 178 uploaded: dHXwJ_RobBs, private, publishAt 2027-01-20T01:00:00Z (Wed 20 Jan 06:30 IST), processed, thumbnail set. L033_nokia research started (long for Wed 20 Jan 23:30 IST); Short 179 big_mac_index_9_04 in production.

- 29 Dec: L033_nokia research done and committed (b6f6f7e). Stage-1 brief ready at scratchpad/briefL033_1.txt; stage 1 starts after Short 179 (one film agent at a time). Scratch cleanup removed the L031/L032 helper-script folders by mistake; the L030 helpers are now kept in the repo at tools/long_film/ (d74f4af). Lesson: never delete scratchpad/L0xx folders; delete only Short review folders.

- Short 179 uploaded: kKLqzb5F_uU, private, publishAt 2027-01-20T13:00:00Z (Wed 20 Jan 18:30 IST), processed, thumbnail set. Figures checked against The Economist big-mac-data CSV (2026-07-01, 54 places). L033 stage 1 started.

- 29 Dec 03:45 UTC daily check: L033 stage 2 running (one film agent). Next long slot Fri 22 Jan 23:30 IST: L034_buy_a_stock (from L008 "What Actually Happens When You Buy a Stock", India-first) research started alongside. Disk 13 GB free.

- L033 Nokia uploaded: 1AQjAvyCN9Q, private, publishAt 2027-01-20T18:00:00Z (Wed 20 Jan 23:30 IST), PT8M7S, processed, thumbnail set, playlist added, description 3,525 bytes. Masters out/final*.mp4 deleted (output/L033_nokia.mp4 kept). Uploaded Shorts 120-179 uncaptioned out/final.mp4 deleted for disk (output/ copies kept; 159/166 held, untouched). L034_buy_a_stock stage 1 started (long for Fri 22 Jan 23:30 IST).

- L034 buy-a-stock uploaded: sHq0Yd7Cd1Y, private, publishAt 2027-01-22T18:00:00Z (Fri 22 Jan 23:30 IST), processed, thumbnail set. Masters out/final*.mp4 deleted (output copy kept). Short 180 lijjat_papad_80_rupees in production (Wed 20 Jan 22:30 IST).
- Next longs: L035_infosys (Mon 25 Jan 23:30 IST) research started; L036 for Wed 27 Jan still to pick (idea: the 1992 securities scam as documented by the RBI Janakiraman committee, markets pillar, follows L034).

- Short 180 uploaded: G4lMxr4NJ4E, private, publishAt 2027-01-20T17:00:00Z (Wed 20 Jan 22:30 IST), processed, thumbnail set. L035 Infosys stage 1 started.
- L035 Infosys stages 1-3 committed; stage 4 running. Reminder trig_01Krb7oV56eGMrZ3AMFCWADF (17 Jan 2027 10:00 IST) re-checks Infosys Q3 FY27 guidance vs line 82 before air (dated wording keeps the film true; add a dated description note if guidance changed).

- L035 Infosys uploaded: uUUGxnLkKiA, private, publishAt 2027-01-25T18:00:00Z (Mon 25 Jan 23:30 IST), processed, thumbnail set. Masters out/final*.mp4 deleted (output copy kept). Short 181 pixar_10m_to_7_4b in production.

- Short 181 uploaded: B-O-Hv3Ox-s, private, publishAt 2027-01-21T01:00:00Z (Thu 21 Jan 06:30 IST), processed, thumbnail set. L036 scam_1992 stage 1 started (long for Wed 27 Jan 23:30 IST).

- L036 1992 scam uploaded: hGK7MjwSd2o, private, publishAt 2027-01-27T18:00:00Z (Wed 27 Jan 23:30 IST), processed, thumbnail set. Masters out/final*.mp4 deleted (output copy kept). Short 182 sports_betting_10_percent in production. Longs now scheduled to Wed 27 Jan; next long slot Fri 29 Jan.
- 30 Dec daily check + Wednesday analytics review (docs/analytics/2026-12-30.md): 357 views/7d, 59.2% watched, search up to 35%; next long L037 = retirement number / 4% rule (Fri 29 Jan), research started; Short 182 in production.

- Short 182 uploaded: O2xkG9nhAJY, private, publishAt 2027-01-21T13:00:00Z (Thu 21 Jan 18:30 IST), processed, thumbnail set. Short 183 loss_recovery_math in production; L037 retirement research running.

- Short 183 uploaded: jbIjv5niMWs, private, publishAt 2027-01-21T17:00:00Z (Thu 21 Jan 22:30 IST), processed, thumbnail set. L037 retirement stage 1 started; L038 Maruti research committed.
- L037 retirement: stage 1 committed (098f750), stage 2 running. Stage-4 note: the fixed top disclaimer strip spans the top right: hide or move it left of 54% during the end screen (right 40% must be empty).
- 31 Dec 03:45 UTC: daily upload check OK (52 due videos public and processed). L037 stage 4 had stopped at a usage limit (renders and sound scripts kept on disk); resumed the same agent. Next: L038 Maruti build after L037, then Shorts 184+. Shorts uploaded through Thu 21 Jan 22:30 IST; longs through Wed 27 Jan.

- L037 retirement uploaded: 97xtGbYKvbA, private, publishAt 2027-01-29T18:00:00Z (Fri 29 Jan 23:30 IST), processed, thumbnail set. Masters and chunks deleted (output copy kept). Short 184 tax_refund_3366 in production; next long L038 Maruti (Mon 1 Feb).

- Short 184 uploaded: iijQwo0aBZQ, private, publishAt 2027-01-22T01:00:00Z (Fri 22 Jan 06:30 IST), processed, thumbnail set. L038 Maruti stage 1 started.

- 31 Dec: Short 184 uploaded (iijQwo0aBZQ). L038 Maruti stage 1 reviewed and committed (e3e3162; THE LINE look, 7:21.8, 96 lines, title "Maruti 800 History: How a ₹47,500 Car Put India on Wheels"); stage 2 (ch2-3) started. Next long L039_rupee_vs_dollar (Wed 3 Feb 23:30 IST): research started alongside (brief scratchpad/briefL039_research.txt).

- L039 rupee research committed (01b3f66): title idea "Why Does the Rupee Keep Falling? And Is a Weaker Rupee Bad?"; latest FBIL ₹92.9061 (23 Dec 2026), reserves $700.9bn (18 Dec 2026). Stage-1 brief note: ₹96.8441 (20 May 2026) is the weakest FBIL REFERENCE rate; market reports put the intraday record at about ₹96.96-96.97 (May 2026; Business Today 7 Oct 2026), so the film must say "reference rate" or "about ₹97 at its weakest", never "record ₹96.84". Stage 1 of L039 starts after L038 stage 4 (one film agent at a time).

- 31 Dec: L038 Maruti stages 2 (bdf366f) and 3 (457938a) reviewed and committed; stage 4 (ch6, finale, sound, render, thumbnail, film_spec) started. Disk: pip cache purged and uploaded Shorts 178/179/181/182 scratch folders removed (14 GB free). Output copies of public videos were already all deleted earlier.

- 31 Dec: L038 Maruti stage 4 reviewed and approved (2530b4f): 7:21.8, −15.0 LUFS / −1.5 dBTP, 16 chapters, description 3,236 bytes, thumbnail 2D (≈₹47,500 · ≈15.6 YEARS), end-screen right 40% clear. Q2 −26.9% re-checked (standalone ₹2,414.9 cr vs ₹3,302.8 cr; consolidated −26.4%). Upload for Mon 1 Feb 23:30 IST running. L039 rupee stage 1 started (brief: DATE RULE + "weakest FBIL reference rate of 2026", never "record"). Next long L040_amul (Fri 5 Feb 23:30 IST, pillar business; deepens Short 098_amul): research started alongside.
- 31 Dec: L038 uploaded as mVDqlo3JHJw: private, publishAt 2027-02-01T18:00:00Z (Mon 1 Feb 23:30 IST), PT7M22S, processed, thumbnail and playlist set, description 3,235 bytes. Masters (final.mp4, final_captions.mp4) deleted; output/L038_maruti_800.mp4 kept until it is public.
- 31 Dec: L040 Amul research committed (pipeline/specs/L040_amul_research.py + _sources.md; runs rc=0). Title idea "Amul History: From 250 Litres a Day to 3.1 Crore" (stage 1 should make the unit clear, e.g. "3.1 Crore Litres"). Spot-checked: GCMMF FY26 ₹73,450 cr (+11.4%) and brand >₹1 lakh cr (5 Apr 2026, includes the 18 unions' sales); India milk 253.81 MT and 492 g/day in 2025-26 (BAHS 2026, Nov 2026). Rules for stage 1: "two societies in June 1948" (NDDB: 5 at registration); the 80% farmer share is Amul's own claim (attribute); the repo's two Amul photos show the mascot/ad: never use; no mascot or logo artwork.
- 31 Dec: L039 rupee stage 1 reviewed and committed: THE GADDI look (exchange-house floor of white tufted gaddis from above, peacock blue-green, ONE COIN = ₹1), 7:41.7, 97 lines, 1,371 words, title "Why Does the Rupee Keep Falling? And Is a Weaker Rupee Bad?" (59), 16 chapters, description 2,654 bytes; Chatterbox voice frozen (lines 1, 13, 22 re-voiced). The 2026 low is worded "weakest reference rate of 2026 (to 23 Dec)", never "record". Photo: RBI Mumbai HQ (DesiBoy101, CC BY 4.0, no people). Contact sheet reviewed: ch1 OK. Next: stage 2 (ch2-3, lines 25-51).
- 31 Dec: L039 stage 2 (ch2-3, lines 25-51) started. Queue after it: L039 stages 3-4, then L040 Amul stage 1; the Sun 3 Jan 22:30 IST news Short is made Sat 2 Jan between film stages.
- 31 Dec: L039 stage 2 (ch2-3) reviewed and committed: ch2 tokens 3.1 → 0.975 vs 584.6 (≈600×, same measure), the 20 t / 47 t crates, the two July steps (≈18%, New York rates), the fortnight quote, LERMS 60/40 and 1 Mar 1993; ch3 ledger A answered, ×7.5 vs ×2.2, 337 vs 279 (close, not the same) with the 1960 check, 2013's 98 days, the current account with remittances separate, $25.2 bn = 0.6% of GDP. Stage 3 base md5 f100aa66…; stage 3 to add a small 'other imports and exports not shown' note at 3D/3E (oil+gold vs services alone reads like a surplus).
- 31 Dec: L039 stage 3 (ch4-5, lines 52-80, plus the 3D 'other imports and exports not shown' note) started.
- 31 Dec: L039 stage 3 DONE and reviewed: ch4 (RBI 2026 slide at FBIL ₹96.84 low label, reserves strongbox $700.9 bn, -$61.6 bn split gold/FCA, swap window as history, $785.7 bn 4 Sep, level vs speed) and ch5 (₹1 arithmetic ₹22,140/₹15,071/-₹17,390 cr, pump +7.4/+8.4%, tuition +18%, NEER 91.03 vs REER 105.41). Voice fields + narration md5 unchanged; facts additions only, rc=0; 3D/3E note in. My fix: swap first leg labelled FIRST (not NOW; window closed 16 Oct). Next: stage 4 (ch6, finale, sound, render, thumbnail).
- 31 Dec: L039 stage 4 (ch6, finale, sound/score, full render, thumbnail, film_spec) started; STATE.md protected facts md5 now 7a1c8537 (after the FIRST fix).
- 31 Dec: next long L041_home_loan (Mon 8 Feb 23:30 IST, pillar financing_traps; India home-loan EMI mechanism, EBLR, 2023 reset rule, prepayment; deepens Short 117) research started (brief scratchpad/briefL041_research.txt).
- 31 Dec: L041 home loan research committed (pipeline/specs/L041_home_loan_research.py + _sources.md; rc=0). Title idea "Home Loan EMI Explained: Why ₹50 Lakh Costs ₹1.04 Crore" (55). ILLUSTRATION ₹50 lakh/20y/8.5%: EMI ₹43,391, interest ₹54.1 lakh, first EMI 82% interest, crossover EMI 143; ₹5 lakh prepay after yr 5 saves ₹10.7 lakh (keep EMI). Rules read on RBI pages (EBLR 4 Sep 2019; reset 18 Aug 2023; prepayment Directions 2 Jul 2025 from 1 Jan 2026). Tax: IT Act 2025 s.22 (₹2 lakh), s.123, s.202. Spot-checked: SBI EBLR 8.65% after the Dec 2026 hike (SBI pages; Univest 22 Dec); s.22/s.202 on incometaxindia.gov.in. Stage 1: say "as of December 2026" (MPC 3-5 Feb 2027); look at each Commons photo before use.
- 31 Dec: L039 stage 4 DONE and approved (commit 646c77e): 7:41.7, −15.0 LUFS / −1.7 dBTP, noise 0/1846, layout checks 0 findings over 365-462 s, rule 5 clean (RBI quote on a RECREATION card only), voice fields + narration md5 unchanged, facts additions only (rc=0), end screen right 40% dark, 16 chapters, description 4,395 bytes, thumbnail = 1A frame (₹3.32 → ₹92.91, ×28). THE GADDI added to looks line 45; queue + schedule (Wed 3 Feb 23:30 IST) written; upload started.
- 31 Dec: L040 Amul stage 1 started (brief scratchpad/briefL040_1.txt: title must state the unit, no "Business Model", no logo/mascot/photos of Amul ads, no politics, 80% attributed to GCMMF, dated FY2025-26 figures).
- 31 Dec: next long L042_india_salary (Wed 10 Feb 23:30 IST, pillar earn_more; what Indians really earn from PLFS, average vs median, ITR lens, real growth) research started (brief scratchpad/briefL042_research.txt).
- 31 Dec: L039 UPLOADED as Sp9Cwy-8RhY (private, publishAt 2027-02-03T18:00:00Z = Wed 3 Feb 23:30 IST, processed, thumbnail set, playlist added). Masters final.mp4/final_captions.mp4 deleted; output/L039_rupee_vs_dollar.mp4 kept until public.
- 31 Dec: L042 salary research committed (pipeline/specs/L042_india_salary_research.py + _sources.md; rc=0). PLFS moved to calendar years: PLFS 2025 (Jan-Dec 2025, released 27 Mar 2026; revised file 29 May 2026). Salaried avg ₹22,699/month (men ₹24,217, women ₹18,353); self-employed ₹14,861 gross/30 days; casual ₹453/day; shares 56.2 / 23.6 / 20.2% of 61.6 crore workers. WIL 2022-23 per-adult income avg ₹2,34,551 vs median ₹1,05,413. Real salaried pay 2022->2024 +0.2% (COMPUTED; 2025 not strictly comparable per MoSPI). No official median salary (the ₹15,000 is unofficial: keep out). Title idea 'Average Salary in India: ₹22,699 a Month. Who Earns It?' (55). Spot-checked: men/women figures (Tribune) and 56.2/23.6% shares (MoSPI press note, Policy Edge).
- 31 Dec 2026: L040 Amul stage 1 reviewed and approved (facts rc=0, model block verbatim, voice frozen 95/95 ok, ch1 checks 183 holds 0 findings, rule 5 only the hook unit phrase + RecCard quote). facts.py md5 ca571d1be331a0dd8242925006a0116a = stage 2 base. Stage 2 (ch2-3) started.
- 31 Dec 2026: next long L043_sip_explained (Fri 12 Feb 23:30 IST, pillar money_math; how a SIP works in India: mechanics, honest rupee-cost averaging, real index windows, TER/direct vs regular, tax in force, AMFI scale; deepens Short 177) research started (brief scratchpad/briefL043_research.txt), alongside L040 stage 2.
- 31 Dec 2026: L043 SIP research done (rc=0): real Nifty 50 TRI monthly SIP windows computed from niftyindices data (best 10y Oct 2000-Sep 2010 ₹12L→₹40.8L, 23.2%; worst Apr 2010-Mar 2020 ₹12L→₹15.2L, 4.6%; 211 ten-year windows, none negative, median 13.5%); AMFI Nov 2026 (rel. 10 Dec): ₹31,965 cr, 9.99 cr contributing accounts, SIP AUM ₹19.47 lakh cr (confirmed by WebSearch); SEBI MF Regs 2026 BER slabs 2.10→0.95% from 1 Apr 2026 (read from the regulations; press says caps cut 10-15 bp); tax 20%/12.5% above ₹1.25 lakh (from 23 Jul 2024). TIME_SENSITIVE: AMFI Jan 2027 data ~9-11 Feb, Budget ~1 Feb. Title idea 'SIP Explained: Same ₹10,000 a Month, ₹15 Lakh or ₹41 Lakh' (PAST · INDEX label required).
- 31 Dec 2026: L040 Amul stage 2 reviewed and approved: ch2 (creamery + Kurien role chit, buffalo ×2.5 rows with 'ratio, not litres', spoils/keeps, Dalaya RecCard, spray-dryer ILLUSTRATION, UNICEF/NZ Colombo Plan/FAO crates, ₹50 lakh, Mon 31 Oct 1955, AMUL SAYS, winter pile → sacks, 'amulya', answer A) and ch3 (passbook 1 share, fat+SNF slip, bonus by litres, one vote each, society→union→federation flows, hire/fire + 'first find a Bombay' RecCards, answer B part 1, pyramid 36 lakh/≈18,600/18/1 NOT TO SCALE, ≈194 farmers ≈1,700 L = 6.8 cans COMPUTED). HEAD facts md5 ca571d1b base, 0 removals, rc=0; only hero/typed of lines 24-51 changed; narration md5 unchanged; checks40 97-233 s 224 holds 0 findings; rule440 1-51 only RecCard quotes + line-2 hook unit. New facts md5 045e55e38c3087920d85c1aefac4d12b = stage 3 base. Note for stage 3: 1B buffalo icon still reads beetle-like at small size.
- 31 Dec 2026: L040 Amul stage 3 (ch4-5 + 1B buffalo fix) started (brief scratchpad/briefL040_3.txt; protected base 045e55e3). Long research ready through Fri 12 Feb (L041, L042, L043). News Short for Sun 3 Jan 22:30 IST to be made Sat 2 Jan; Shorts 185+ wait for a free film-agent slot.
- 31 Dec 2026: L040 Amul stage 3 reviewed and approved: 1B buffalo now BuffaloTop (reads at 1080p); ch4 (1964 nobody named, NDDB 1965; 0-260 MT axis 17/21.2, glasses 124→107 g consumption; EEC/WFP gift → 18 milksheds tied to 4 cities, pump RecCard; 1973 GCMMF ₹121 cr, unions 6→12→18, World Bank, societies 13,300→34,500→72,500, ≈73,000, ≈₹1,700 cr; under 1%→over 4%, largest since 1998, 253.81 MT ×12, ≈30 days; 492 vs 333 g AVAILABILITY) and ch5 (two ledgers ₹73,450 cr / over ₹1 lakh cr never added; 12.4 pools; ≈15× after inflation; 80/100 squares attributed NOT AN AUDIT + B part 2; ≈1 litre in 20 COMPUTED; NEXT VI). HEAD facts md5 045e55e3 base, 0 removals, rc=0; only hero/typed 52-77; narration unchanged; checks40 230-363 s 224 holds 0 findings; rule440 1-77 no new hits. New facts md5 3d59d600772e91e9e027971c4f355ae3 = stage 4 base.
- 31 Dec 2026: L040 Amul stage 4 (ch6, finale, sound/score, full render, thumbnail, film_spec) started (brief scratchpad/briefL040_4.txt; protected base 3d59d600). Score brief: handpan-like tones + viola-like line + ghatam-like tick, A major ~72 bpm.
- 31 Dec 2026: L040 Amul stage 4 reviewed and approved (ea17703): ch6 (6A farmers' own route, 6B outside money + Narayanan, 6C limits + answer C, 6D board 2006 + fat +2.3% vs feed +11.6% one union one month, 6E Kurien 1987, 6F four lessons), finale, sound/score; facts base 3d59d600 unchanged (0 removals, rc=0), only hero/typed 78-95, narration unchanged; checks40 357-458 s 0 findings, rule440 1-95 only line 2 + RecCard quotes; -15.0 LUFS / -1.5 dBFS; end screen right 40% dark; 7:37.9; desc 3,570 bytes. GCMMF re-check: nothing newer than the 5 Apr 2026 FY2025-26 statement. UPLOADED: ATJrx0Iia0c, private, publishAt 2027-02-05T18:00:00Z (Fri 5 Feb 23:30 IST), thumbnail set, processed. films/L040_amul/out/final*.mp4 deleted; keep output/L040_amul.mp4 until public. TODO when public: set 098_amul's Related video to it (Studio only).
- 31 Dec 2026: L041 home loan stage 1 started (brief scratchpad/briefL041_1.txt). TIME_SENSITIVE: RBI decision Fri 5 Feb 2027 and Budget ~1 Feb: voice says only "as of December 2026" / "tax year 2026-27"; re-check both before L041 goes public (Mon 8 Feb).
- 1 Jan 2027 (IST): L044 Nirma research started for Mon 15 Feb 2027 23:30 IST (pillar case_study; deepens the planned Short nirma_vs_surf; brief scratchpad/briefL044_research.txt). L041 stage 1 running.
- 1 Jan 2027 (IST): L044 Nirma research done (rc=0; pipeline/specs/L044_nirma_research.py 93 KB + _sources.md 21 KB). Title idea "Nirma Success Story: From a Bicycle to Soda Ash and Cement" (58). Launch price shown as both ₹3 (Nirma website) and ₹3.50 (Outlook 1997) vs ₹13 cheapest brand; 1981 Gujarat HC excise ruling (READ* via SC 17 Sep 1991); Wheel "launched in the 1980s" (HUL; 1987/88 SECOND); listed BSE 4 Apr 1994, delisted 28 Mar 2012; SVM 27 Dec 2007 (terms undisclosed); Lafarge India 11 Jul 2016 EV ~$1.4 bn (my check: confirmed; rupee figure differs by report, ₹9,407 vs ₹9,478 cr -> say "$1.4 billion" / "over ₹9,000 crore"); FY26 consolidated ₹12,005 cr, loss ₹274 cr (audited results 28 May 2026; my search saw only standalone FY26 PAT ₹84.62 cr, consistent). TIME_SENSITIVE: Oct-Dec 2026 results may land before 15 Feb. Family tragedy and "named after daughter" OUT; jingle title phrase only; politics OUT.
- 1 Jan 2027 (IST): L041 home loan stage 1 reviewed and approved: title "Home Loan EMI Explained: Why ₹50 Lakh Costs ₹1.04 Crore" (55); look THE STAIRWELL AT NIGHT (housing-society stairwell from above, charcoal terrazzo landings with brass strips, granite chapter plates, green notice boards; 1 tread = 1 EMI in red-oxide interest / white repayment; society green); 94 lines, 7:38.0, 1,357 words (327/380/353/297); model block verbatim (0 research lines missing), facts rc=0, md5 2fb8a897; narration md5 19445c69; voice 0.977/0.979 (lines 59, 84, 85, 94 re-voiced); no "today/now/currently" in rate/tax lines (repo "as of December 2026", tax year 2026-27); checks41 0-104 s 0 findings, rule441 1-26 clean; contact sheet viewed; desc 2,182 bytes. Photos P01 RBI building (CC BY 4.0), P02 housing construction (CC0) not yet placed. TODO stage 4: listen to lines 56, 85, 87, 94; description's "the RBI decides again on 5 Feb 2027" must be re-worded after the decision.
- 1 Jan 2027 (IST): L041 home loan stage 2 (II tenure trade, III who moves your rate; lines 27-51) started (brief scratchpad/briefL041_2.txt; protected base 2fb8a897, narration 19445c69).
- 1 Jan 2027 (IST): L041 stage 2 reviewed and approved: II (three stairs 20/25/30 y with tread widths to scale; interest columns ₹54.1/70.8/88.4 lakh on one scale; ₹4,945 less vs +₹34.3 lakh; 8/8.5/9% treads + SBI card slip 15 Dec 2026; "more than ₹1 crore" at 8% COMPUTED; LTV bands as tile floors, ≥₹62.5 lakh home with P02 credit; floating tread) and III (P01 + the 1 Oct 2019 rule with limits; benchmarks, benchmark + spread, reset RecCard, month ring 3/12; repo/EBLR lines from 0; +25/+50/−50 bp as wider tread or more treads; WHO CHOOSES? with file C). My review sent back two fixes, both done: the repo line had drawn a flat dashed 4% through 2022 then one jump (false) -> now 4.00 -> 4.40 (4 May 2022) -> gap "RISES IN BETWEEN NOT SHOWN" -> 6.50 (8 Feb 2023), +2.5 as a brace; the II/III boards now fully chalked and in frame ~1 s (U1 still chalks late: stage 4). Base 2fb8a897 unchanged, 0 removals, rc=0, hero/typed 27-51 only, narration unchanged; checks41 100-227 s 0 findings; rule441 1-51 only the RecCard. New facts md5 b131cadb.
- 1 Jan 2027 (IST): L041 stage 3 (IV tenure-creep trap, V paying early; lines 52-75) started (brief scratchpad/briefL041_3.txt; protected base b131cadb).
- 1 Jan 2027 (IST): L041 stage 3 reviewed and approved: IV (2022-23 ILLUSTRATION 6.75% -> 9.25% from EMI 13 with ASSUME_SHOCK; EMI 13 ₹37,598 of ₹38,018 = 98.9% interest; the stair runs on to 599 EMIs / 49 y 11 m; ₹45,498 (+20%) to keep the end date; ₹1.78 crore vs ₹41.2 lakh; above 9.35% never ends, negative amortisation forbidden; RBI 10 Aug 2023 RecCard (exact, in research); answer B; the 2023 rules lit one by one, quarterly statement, fixed-rate switch "shall provide the option" -> "may, at its option, provide a choice" since 1 Oct 2025) and V (2012/2014/2019 slips + 7 May 2014 RecCard; 2 Jul 2025 Directions, four lender types; ₹5 lakh after EMI 60: 36 treads out, last EMI no. 204, −₹10.7 lakh; same end date −₹4,924 to ₹38,467, −₹3.9 lakh, three balance curves; A TRADE-OFF · NOT ADVICE). U1/U4/U5 boards chalk early (ch01.py +3 lines only). Base b131cadb unchanged, 0 removals, rc=0, hero/typed 52-75 only, narration unchanged; checks41 224-352 s 0 findings; rule441 1-75 only RecCard quotes. New facts md5 ef4c13ad. Note: line 58's voice is close to the required ASSUME_SHOCK label (accepted: mandatory disclaimer).
- 1 Jan 2027 (IST): Disk cleanup: deleted 26 local output mp4s (4.22 GB) whose videos are uploaded, processed (verified via videos.list) and public or going public by 7 Jan (120-130, 132-143, L025, L026, L027). Free 14 GB.
- 1 Jan 2027 (IST): L041 stage 4 (VI, finale, sound/score, full render, thumbnail, film_spec) started (brief scratchpad/briefL041_4.txt; protected base ef4c13ad). Score brief: flugelhorn-like line + electric-bass-like pulse + hollow guitar swells + woodblock tick, D major ~76 bpm, B minor in IV. Plan after approval: schedule Mon 8 Feb 23:30 IST and upload; add a trigger for 5 Feb (after the RBI decision, ~12:00 IST) to re-check the repo and the 1 Feb Budget (sections 22/123/202) and add a dated update line to the description.
- 1 Jan 2027 (IST): L041 stage 4 reviewed and approved (commit 1f892db): VI (6A repo 2025 four cuts −1.25 points, 2026 rises to 6.00% AS OF DEC 2026 · RBI · 4 DEC 2026, SBI EBLR 8.65% + card 8.00-9.30% SBI · 15 DEC 2026; 6B +75 bp from EMI 13: keep EMI +39 EMIs +₹16.6 lakh vs raise +₹2,321 to ₹45,712 +₹5.3 lakh, MORE THAN 3×, answer C; 6C sections 22/123/202, year-1 interest ₹4.21 lakh ≈ 2.1× cap; 6D 100-cell square ₹34.92 lakh crore ~15%; 6E-6F five habits incl. generic KFS recreation) + finale (₹50 lakh / ₹1.04 crore bars, RATE · TENURE · PAYING EARLY, closing rows; right 40% dark). Base ef4c13ad unchanged, 0 removals, rc=0, hero/typed 76-94 only, narration md5 19445c69 unchanged; output 1920x1080 457.97 s, −15.0 LUFS, −1.9 dBTP; checks41 349-458 s: 395 holds 0 findings; rule441 1-94 only RecCard quotes (43, 59, 60). Description 3,537 bytes, no stale "5 Feb" wording. P02 credit pair copied to assets/photos/housing_unit_construction.{jpg,json} (upload.py reads credits there). Looks line, queue entry, schedule line L041_home_loan 2027-02-08T23:30:00+05:30 added; upload started.
- 1 Jan 2027 (IST): L042 salary stage 1 started (brief scratchpad/briefL042_1.txt). Voice must never say today/now about tax or earnings; nil-tax line worded "for the tax years 2025-26 and 2026-27".
- 1 Jan 2027 (IST): L041 UPLOADED: video doGogoIKWYo, private, publishAt 2027-02-08T18:00:00Z, PT7M38S, processing succeeded, thumbnail set, playlist added (verified via videos.list). films/L041_home_loan/out/final*.mp4 deleted; output/L041_home_loan.mp4 kept until public. TODO when public: set 117_mortgage_prepay's Related video to L041 (Studio, owner). 5 Feb re-check scheduled task created (repo decision + Budget sections 22/123/202 -> dated description update line).
- 1 Jan 2027 (IST): L042 stage 1 reviewed and approved. Title 'Average Salary in India: ₹22,699 a Month. Who Earns It?' (55). Look THE PLATFORMS AT 7:40 (suburban station from above, one platform per chapter, footbridge turns; 1 painted figure = 1 in 100 workers ≈ 62 lakh; blue salaried / terracotta self-employed / green casual; signal-yellow accent; question tickets punched when answered). 95 lines, 7:41.8, chapters I 1-25 (0.4-103.7), II 26-40, III 41-54, IV 55-67, V tax mirror 68-79, VI 80-92, finale 93-95; end screen 445.8-461.8. Voice small.en 0.982 / medium.en 0.978, lines 21/27/43/50/53/54 re-voiced; 21 'vary' and 53 'pay beat' accepted; frozen (narration md5 0ae5044d). MODEL BLOCK verbatim (only the research's print block left out). Tax line voiced 'under the rules for the tax years 2025-26 and 2026-27' (Budget-safe). Hook sent back once (16 s static): now push-in, survey ticket + RELEASED stamp, pull-back with 100 filled figures painting in. checks42 0-106 s 0 findings; rule442 1-25 clean. Protected facts md5 b2a71f91 = stage 2 base. Photo P01 india_vegetable_market (CC BY 2.0, already in assets/photos) planned for VI.
- 1 Jan 2027 (IST): L042 stage 2 (II average vs typical, III nominal vs real; lines 26-54) started (brief scratchpad/briefL042_2.txt; protected base b2a71f91).
- 1 Jan 2027 (IST): L042 stage 2 reviewed and approved: II (2A ILLUSTRATION average lifted by two tall bars; 2B Table 51 nine job-group averages ₹12,270-₹50,408 on one scale, ≈4.1× COMPUTED, 5 OF 9 under ₹22,699, MoSPI sampling note RecCard + SELF-REPORTED; 2C AVERAGE published / MEDIAN not; WIL slip, month page ≠ 1 YEAR dial, NOT SALARY; 2D queue of 100 adults, median no. 50 ≈ ₹1.05 lakh, average near no. 90 ≈ ₹2.35 lakh, MORE THAN 2× (2.2 COMPUTED); 2E WIL quote RecCard (exact) + 100-cell bars 15/27.3/57.7, WIR 2026 58% in 2024; 2F ticket B punched) and III (3A ₹19,316/₹20,408/₹21,455 2022-24 +11.1%; 3B pay vs CPI index lines straight between years, ×6 loupe, REAL +0.2% 2022-24; 2025 hatched NEW SURVEY DESIGN / NOT STRICTLY COMPARABLE, pay 117.5 vs prices 113.3, REAL +3.5%, Oct 2025 0.25% slip; 3C ₹19,316 × 195.08 ÷ 172.15 = ₹21,889 vs ₹22,699; 3D six years Jul-Sep 2017→2023 rural/urban: salaried +0.4/+1.7 roughly flat, self-employed −1.7/−4.1, casual +22.4/+21.7 low base (₹232→₹387, ₹294→₹497); 3E IHD-ILO quote RecCard (exact); 3F ticket C punched). Base b2a71f91 unchanged, 0 removals, rc=0, hero/typed 26-54 only, narration unchanged; checks42 103-252 s: 507 holds 0 findings; rule442 1-54 only RecCard quotes (30, 37, 52). New facts md5 1b722ab8 = stage 3 base.
- 1 Jan 2027 (IST): L030 UPI hold check done (trigger fired): NPCI extended the 30% cap deadline to 31 Dec 2027 (announced 31 Dec 2026; IANS/Millennium Post reports of the NPCI circular); the 0.4% MDR is still on hold (Finance Ministry Rajya Sabha reply 22 Dec 2026, via IBTimes/CIOL/Angel One). facts.py status lines only: CAP_STATUS 'EXTENDED TO 31 DEC 2027 · ANNOUNCED 31 DEC 2026', STATUS_AS_OF '1 JAN 2027'. rerender_status.sh rc=0 (two status chunks re-rendered, 9 frames outside bit-identical, audio unchanged, captions re-burned, film_spec re-run). Voice line 94 'pushed back more than once' still true. Description 3,824 bytes. Scheduled Wed 13 Jan 2027 23:30 IST; upload started. L042 stage 3 (IV, V; lines 55-79) started (brief scratchpad/briefL042_3.txt; protected base 1b722ab8).
- 1 Jan 2027 (IST): L030 UPLOADED: video 2lRAT8arV6E, private, publishAt 2027-01-13T18:00:00Z, PT7M51S, processing succeeded, thumbnail set, playlist added (verified via videos.list; description carries the 1 Jan 2027 status line). films/L030_upi/out/final*.mp4 deleted; output/L030_upi.mp4 kept until public.
- 1 Jan 2027 (IST): L042 stage 3 reviewed and approved: IV (4A cities ₹26,247 vs villages ₹17,841 ≈1.5×; 4B job bars ≈4.1×; 4C women ₹18,353 vs men ₹24,217 ≈₹76 per ₹100 GROUP AVERAGES, hours 42.9 vs 50.8 (+7.9), per hour ≈₹90 per ₹100 COMPUTED rough, NOT 'EQUAL WORK, LESS PAY'; 4D paperwork squares 58.2/47.3/51.7; 4E generic appointment letter, 21 Nov 2025 codes in force, 8 May 2026 floor-wage METHOD not amount, ₹176 non-statutory as stated Mar 2021; 4F recap) and V (5A most never file, no share computed; 5B 6.37 crore returns AY 2021-22, ≈+90% from 3.36 crore, 3.47 crore up to ₹5 lakh 54.5%, department caveat RecCard exact; 5C ≈₹7 lakh average declared FILERS ONLY, over 2.16 lakh above ₹1 crore AY 2023-24 not combined; 5D nil-tax line dated NEW REGIME · TAX YEARS 2025-26 AND 2026-27 (Budget 2025-26, 1 Feb 2025), ₹22,699 vs ₹1,00,000 a month ≈4.4× COMPUTED, earnings vs taxable income; 5E mirror; 5F empty 5-slot rack for VI). Base 1b722ab8 unchanged, 0 removals, rc=0, hero/typed 55-79 only, narration unchanged; checks42 249-380 s: 436 holds 0 findings; rule442 1-79 only RecCard quotes (30, 37, 52, 72). New facts md5 46b80578 = stage 4 base.
- 1 Jan 2027 (IST): L042 stage 4 (VI questions/habits, finale 100-figure grid in three colours/units, sound + score, full render, thumbnail, film_spec) started (brief scratchpad/briefL042_4.txt; protected base 46b80578). Score brief: nylon-guitar-like two-beat rail figure + sarangi/cello-like line + muted-piano chords + felt rail-joint tick, E major ~88 bpm, C-sharp minor in IV.

- 1 Jan 2027: L042 salary film approved after stage 4 review (checks42 376-462 s 0 findings; rule442 only RecCard quotes 30/37/52/72; -15.0 LUFS, -2.7 dBTP; 7:41.8; end screen right 40% dark; thumbnail 1A at 18.0 s; description 3,734 bytes). Commit bbe4a95; upload running for Wed 10 Feb 23:30 IST. L043 SIP stage 1 agent started (brief in scratchpad briefL043_1.txt).
- 1 Jan 2027: L042 UPLOADED: video R8OUn9cdm6Q, private, publishAt 2027-02-10T18:00:00Z (Wed 10 Feb 23:30 IST), PT7M42S, processing succeeded, maxres thumbnail, 7 localizations, playlist added. films/L042_india_salary/out/final*.mp4 deleted; keep output/L042_india_salary.mp4 until public. TODO when public: set Related video of 090_real_hourly_wage and 149_degree_earnings_774 to L042 (Studio, owner).
- 1 Jan 2027: L043 SIP stage 1 reviewed and approved (commit c536734). Title 'How Does SIP Work? ₹10,000 a Month: ₹15 Lakh or ₹41 Lakh' (56). Look THE GODOWN AT DUSK (grain godown from above; 1 sack = one month's ₹10,000; jute = put in, wheat = growth; vermilion accent). 96 lines, 7:53.6; I 1-24 (0.4-109.7), II 25-40, III 41-53, IV 54-66, V 67-77, VI 78-93, finale 94-96; end screen 457.6-473.6. Voice small.en mean 0.988 min 0.90 / medium 0.986, lines 3/57/63/67 re-voiced; frozen (narration md5 a3eae4e7). MODEL BLOCK verbatim (research lines 215-1063). Dated voice: AMFI 'November 2026, released 10 December 2026'; tax 'rates in place since 23 July 2024, under the tax law in force in December 2026'; 'a Union Budget can change the tax'. Hook moves from frame 0 (bins fill). checks43 0-112 s 412 holds 0 findings; rule443 1-24 only the RecCard quote (12, 13). Description 2,699 bytes, dated, Budget-safe. Protected facts md5 f13bb4c7 = stage 2 base. TODO stage 4: YouTube chapter 'What an SIP is' only ~10 s -> merge with NAV chapter. Before upload: AMFI January 2027 data (~9-11 Feb) does not change the voice (dated); re-check Budget 2027-28 capital-gains rules (5 Feb task).
- 1 Jan 2027: L043 stage 2 (II averaging, III maths of time; lines 25-53) started (brief scratchpad/briefL043_2.txt; protected base f13bb4c7).
- 1 Jan 2027: L045_car_true_cost research started for Wed 17 Feb 2027 23:30 IST (pillar financing_traps; US-first 'what a car really costs': AAA yearly cost in parts, KBB prices, Experian/Edmunds loans, depreciation, BLS budget share, used-vs-new ILLUSTRATION; doors = Shorts 111 car depreciation (96% watched), 102 car loan, 152 negative equity; brief scratchpad/briefL045_research.txt). Balances the run of India longs (L035-L044). Queue has <6 long ideas: add new ones at the next Wednesday review.
- 1 Jan 2027: L045 car research done (rc=0; research.py 94 KB + sources.md 15 KB). Title idea 'How Much Does a New Car Really Cost? $1,072 a Month' (51). AAA YDC 2026 (rel. 15 Sep 2026): $12,863/yr = $1,071.92/mo, depreciation $4,422 (34%), 5 yrs/75k mi; AAA says NOT comparable with 2025's $11,577 (method change) -> no trend. KBB ATP Nov 2026 $51,091 (rel. 9 Dec 2026; Dec 2019 $38,948, real ≈ flat). Experian Q3 2026 (rel. 3 Dec 2026): new loan $43,898, 6.36%, 69 mo, $773/mo; >72 mo 35.5%; $1k+ 19.1%. BLS CE 2025: transport 16.5% ($13,492). Edmunds figures SECOND (site refuses this machine). AAA gas $4.152 ≠ EIA avg -> say 'AAA priced fuel at $4.15'. My checks: AAA $12,863/$1,071.92 and Experian $773 confirmed by search. TIME_SENSITIVE: KBB Jan 2027 ATP ~10-12 Feb; Fed G.19 ~5 Feb; CPI ~10-11 Feb.
- 1 Jan 2027: L043 stage 2 reviewed and approved (commit cda6c1b): II (2A five heaps by area 1,000/833/667/500/400, 3,400 units, ₹14.71 vs ₹16.40; 2B reversed, hatched loss band, worth ₹34,000 vs ₹50,000; 2C ₹85,000 / ₹34,000 one scale + B answered slate; 2D 24 heaps from UNITS_2008 with push-out, ≈2,270 in Dec 2008; 2E 319 tally marks, 223 OF 319 ≈7 in 10 with its condition, 195 ≈61% at 6%; 2F FINRA RecCard 19 May 2026 + salary flip side) and III (3A formula + 120 sacks ₹20.7 lakh; 3B 30-year bin ₹2.28 crore climb, 3× years 11× money, years 21-30 add +₹1.51 crore; 3C starts 30/35/40 ₹2.28 cr/₹1.34 cr/₹76.6 lakh, ₹29,768 catch-up; 3D step-up ₹39.7 lakh in -> ₹1.08 crore, year 20 ₹25,270; 3E 8%/12% faint marks + AMFI disclaimer RecCard; 3F 'same 10% every year?' struck). Base f13bb4c7 unchanged, 0 removals, rc=0, hero/typed 25-53 only, narration unchanged; checks43 109-252 s 486 holds 0 findings; rule443 1-53 only RecCard quotes (12, 13, 52). New facts md5 f956ce2e = stage 3 base.
- 1 Jan 2027: L043 stage 3 (IV real history, V costs and tax; lines 54-77) started (brief scratchpad/briefL043_3.txt; protected base f956ce2e).

- 1 Jan 2027 UTC: L043 stage 3 (IV real history, V costs and tax) reviewed and approved (commit 47bc05e): facts base f956ce2e kept (0 removals, rc=0),
  only hero/typed of 54-77 changed, narration md5 a3eae4e7 unchanged, checks43 247-384 s 0 findings, rule443 1-77 only RecCard quotes,
  contact sheets + 1080p stills (262.7 / 296.6 / 306.6 / 355.2 s) viewed: true scales, PAST / COMPUTED / MAXIMUMS / ILLUSTRATION labels,
  answers A (4D) and C (5C). New on-screen figure ₹19.7 lakh / XIRR 9.8% (28 Feb 2020) = model's sip_window(2010, 4, 119), asserted, labelled COMPUTED.
  P01 not placed (stage 4 decides; spec/credits must match). New facts md5 796fa0fe = stage 4 base.
- 1 Jan 2027 UTC: L043 stage 4 (VI, finale, sound, full render, thumbnail, film_spec, 10-s chapter merge) started (brief briefL043_4.txt).
  Before upload: check AMFI Jan 2027 data (~10 Feb) vs the dated voice, and the Budget capital-gains lines (5 Feb task).
- 1 Jan 2027 UTC: Fri 19 Feb 2027 long slot: topic L046_credit_score (US, money_math; searchable question; Shorts 037/080 are doors).
  Light research agent started (brief briefL046_research.txt); writes pipeline/specs/L046_credit_score_research.py + _sources.md.
- 1 Jan 2027 UTC: L046_credit_score research done and checked (rc=0, all asserts pass). Average FICO 714 (FICO, Apr 2026 data,
  released 25 Aug 2026; confirmed by search); factors 35/30/15/10/10 (myFICO, updated Oct 2026); mortgage gap on $300,000 30-yr:
  7.49% (780-850) vs 8.25% (620-639) = $158/mo, $56,956 (COMPUTED; myFICO rates as of 31 Dec 2026, read 1 Jan 2027; my arithmetic check OK);
  car gap (Experian Q3 2026, released 3 Dec 2026, VantageScore 4.0 tiers) super prime 4.37% vs subprime 13.69% on $43,898/60 mo = $11,915.
  Title idea "How Does a Credit Score Work? The $57,000 Difference" (52) depends on weekly myFICO rates: at stage 1 decide between it
  and the stable "How Does a Credit Score Work? What Really Moves Your FICO"; re-run mortgage_gap() on build day AND before upload.
  TIME_SENSITIVE: Experian Q4 2026 (~early Mar 2027, after airing), FICO next average (~Mar 2027), FHFA rules.
- 1 Jan 2027 (UTC): L043_sip_explained APPROVED after stage 4 + 3 review rounds (6A axis label into FY chart; finale values enlarged 30 -> 56 px caps; 4F "1 OF 271 BELOW 0%" over the 2015 tick; 3E "₹0" vs label). New check tools/long_film/L043/clear43.py (24 px text clearance) - use it on every future film. Uploaded XmIgF_cwY0Q, private, publishAt 2027-02-12T18:00:00Z (Fri 12 Feb 23:30 IST), 7:54, thumbnail set, processed, description 4,114 bytes. films out/final*.mp4 deleted; keep output/L043_sip_explained.mp4 until public. BEFORE AIRING: AMFI January 2027 data (~9-11 Feb) must not contradict the dated voice (it says "November 2026"); Union Budget 2027-28 (~1 Feb) capital-gains check (5 Feb trigger covers it; the voice already says "any Union Budget may rewrite it").
- 1 Jan 2027 (UTC): L044_nirma stage 1 started (brief scratchpad/briefL044_1.txt; Mon 15 Feb 23:30 IST). Q3 FY27 results may land ~11 Feb: the voice is dated to FY2025-26 / Apr-Sep 2026.
- 1 Jan 2027 (UTC): L044_nirma stage 1 APPROVED: title "Nirma Success Story: From a Bicycle to Soda Ash and Cement" (58); look THE SALT WORKS AT NOON (salt-crust pans, brine canals, footbridges, tin boards; accent brine rose; 1 POUCH = 1 KILO); 94 lines, 7:32.6, 1,332 words (289/362/398/283); no photos (Commons 429); voice frozen (small 0.977 / medium 0.964; 5 lines spliced; Nirma heard right 15/19). Checks ch1: clear44 / checks44 0, rule 5 only RECREATION quotes. facts md5 0b9488d3 = stage 2 base. Stage 2 next.
- 1 Jan 2027 (UTC): L044_nirma stage 2 APPROVED (II cheap by design, III the giant's answer; answers A and B ticked). clear44 / checks44 over 93-220 s: 0; rule 5 only RECREATION quotes; ch I pixel-identical; Prahalad & Hart's exact 'MNC' quote on its card; Wheel pouch plain; share cards dated, DIFFERENT MEASURES. facts md5 6f2cd8112f09c491118b399e4c12f729 = stage 3 base. Stage 3 next.

- 1 Jan 2027 UTC: L044_nirma stage 3 APPROVED (commit 7250cf9). Chapters IV (LAB + soda ash, Alindra / Kalatalav / Porbandar, salt + limestone
  vs natural soda ash) and V (Searles Valley 2007 with P01 Trona photo CC BY 4.0, delisting as a date, cement panels, EV ≈ ₹9,400 crore
  COMPUTED, 74.87% stake, 27 MMTPA, 71-pan FY2025-26 grid, the ingredient outsells the powder). Review fixes: map-label halos, stamp
  clearance, legend swatches. Stage 4 protected base = facts.py md5 4612a10a4470b556ac3fb92d0063c58c. Stage 4 brief: scratchpad
  briefL044_4.txt (VI, finale with ₹93 never on the nominal ₹0-14 axis, continuity fixes for U-slate payoffs and 2A/3D typed figures,
  sound, render, thumbnail, chapter 79 retitle). Before airing: Nirma Q3 FY27 results (~11 Feb) and the Wheel ₹93 MRP report.
- 2 Jan 2027 UTC: L044 Nirma stage 4 approved after one review fix (finale real-terms note now reads "1969'S KILO ≈ 2× THIS / IN REAL TERMS · COMPUTED"); commit 054fd24. Uploaded as vjIVn06BvWg (private, publishAt 2027-02-15T18:00:00Z = Mon 15 Feb 23:30 IST, 7:33, thumbnail set, description 4,112 bytes). Whisper "rubies" for "rupees" in lines 2/79 accepted (small.en hears rupees in every crop; medium.en with context in line 2). Keep output/L044_nirma.mp4 until public. Before airing: check Nirma Q3 FY27 results (~11 Feb) and the Wheel ₹93 MRP; owner Studio task: set Short 163's Related video to L044 once public.
- News Short 192 (gold's worst year since 2013, -17% in 2026; research d9247ae) is being built for Sun 3 Jan 22:30 IST (brief scratchpad/brief192.txt). Related video: 040 gold. Then Shorts 185+ (185 tata_jlr_2_3_billion first; rent_to_own_tv was already made as 165), then L045 car stages, L046 credit score stages.
- 2 Jan 2027 UTC: News Short 192 gold_worst_year uploaded fmd-wcAWO3Q (private, publishAt 2027-01-03T17:00Z = Sun 3 Jan 22:30 IST, PT41S, thumbnail set). Owner Studio task: set its Related video to 040 (gold). Short 185 tata_jlr_2_3_billion in production (brief adds FY26 / cyberattack / Tata Motors split checks).
- 2 Jan 2027 UTC: Short 185 tata_jlr_2_3_billion approved (commit 5bd935f) and uploaded WWziSAozHk0 (private, publishAt 2027-01-22T13:00Z = Fri 22 Jan 18:30 IST, PT42S, thumbnail set, description 4,570 bytes). Title "Jaguar Land Rover: Tata Paid $2.3B. Was It a Bargain?"; look THE TAPE-DRAWING WALL AFTER HOURS; no photos. FY26 £14M / -£244M, Q2 FY27 £6M / £530M one-offs / -£451M, Q1 £109M all checked by me against JLR's results pages. Before airing: the 17 Jan re-check task now also checks whether JLR's Q3 FY27 results are out ("latest quarter" in line 9). Keep output/185 mp4 until public. Next: Short 186 timeshare_24740 in production (brief scratchpad/brief186.txt with ARDA/FTC checks).
- 2 Jan 2027 UTC: Short 186 timeshare_24740 approved after three review fixes (line 5 now "Ten years at the 2025 fee: $15,500 more." since "at that level" followed $1,120; the fee chart now lands fully and holds ~1 s; duplicate photo credit removed). Commit e69ebc9. Uploaded 5THPJYF_Q_s (private, publishAt 2027-01-22T17:00Z = Fri 22 Jan 22:30 IST, PT39S, thumbnail set). ARDA 2026 figures (pdf) and all five FTC quotes checked by me. Keep output/186 mp4 until public. Next: Short 187 401k_match_50_percent in production (brief scratchpad/brief187.txt with Vanguard / vesting checks), slot Sat 23 Jan 06:30 IST.

## 2 Jan 2027: Short 187 uploaded (401(k) match 50%)
- 187_401k_match_50_percent -> HtEGHClAfFo, private, publishAt 2027-01-23T01:00Z (Sat 23 Jan 06:30 IST), PT37S, processed, thumbnail set.
- Review: all figures re-checked in Vanguard HAS 2026 (most common 50% on 6% = 12% of plans; avg promised match 4.7%, median 4.0%; nearly half vest at once; 22% 5/6-yr graded) and Better match formulas (July 2026; ~20% of $150k+ earners miss the full match). Rule-5 echoes fixed ("SOME MATCH / UNCLAIMED", "51% VEST LATER", "DON'T SAVE ENOUGH / TO CLAIM IT ALL", "= CLAIMS IT ALL"). Whisper small.en transcript clean.
- Next: Short 188 jobs_no_degree_109910 (Sat 23 Jan 18:30 IST) in production; brief in scratchpad brief188.txt with my extra checks.

## 2 Jan 2027: Short 188 uploaded (jobs without a degree, elevator installers)
- 188_jobs_no_degree_109910 -> YiQQILY3mkc, private, publishAt 2027-01-23T13:00Z (Sat 23 Jan 18:30 IST), PT41S, processed, thumbnail set.
- Review: BLS OOH pages fetched (elevator installers last modified 29 Oct 2026: $109,910 May 2025, $52.84/h, 10% <$59,270, 90% >$158,890, 24,700 jobs, HS diploma, 4-yr apprenticeship, apprentices ~50% pay, most states license, physically demanding, on call 24h; electricians last modified 30 Nov 2026: $63,190, 821,000 jobs). Rule-5 checker clean; line 10 re-transcribed clean with small.en and medium.en.
- Next: Short 189 ticket_fees_27_percent (Sat 23 Jan 22:30 IST) in production; brief189.txt with my extra checks (GAO 2018 dating, FTC rule status, TICKET Act).

## 2 Jan 2027: Short 189 uploaded (ticket fees 27%)
- 189_ticket_fees_27_percent -> zsHpnJk6PEY, private, publishAt 2027-01-23T17:00Z (Sat 23 Jan 22:30 IST), PT40S, processed, thumbnail set.
- Review: GAO-18-347 full PDF read (pdftotext of the fetched copy): 27% / 31% averages (nongeneralizable sample), white-label "sometimes in excess of 40 percent", 3 of 11 resale sites showed fees only after payment info, venues' exclusive contracts and shared fee revenue "according to primary ticketing companies". Rule-5 checker clean; transcript clean.
- Description fix: fee-sharing line now says "according to the primary ticketing companies GAO spoke with". Made in films/189/meta.json (upload_pending regenerates specs from meta.json, so edit meta.json, not the spec) and pushed to the live video with videos().update (snippet + localizations; status untouched).
- Next: Short 190 social_security_tax_cap_192300 (Sun 24 Jan 06:30 IST) in production; brief190.txt (extra checks: SSA pages, 0.9% Additional Medicare Tax, no policy debate).

## Short 190 Social Security tax limit 2027 — uploaded (2 Jan 2027)
- NHf0mfYt1tk, private, publishAt 2027-01-24T01:00Z (Sun 24 Jan 06:30 IST), PT40S, processed, thumbnail set. Look THE NEON BENCH AT NIGHT.
- Facts checked: IRS Topic 751 (reviewed 17 Dec 2026) states the 2027 wage base $192,300, 6.2% / 1.45%, no Medicare limit; IRS Additional Medicare Tax Q&A (25 Oct 2026) and Topic 560 (25 Nov 2026): employers withhold 0.9% above $200,000, no employer match; Journal of Accountancy 14 Oct 2026: $184,500 in 2026. ssa.gov refuses curl and the web-fetch agent (403); an ssa.gov-only WebSearch confirmed the figures and showed the fact sheet URL is https://www.ssa.gov/news/en/cola/factsheets/2027.html (the agent had /cola/factsheets/; fixed in meta.json before upload).
- Land timing checked against Whisper word times (6.2%, 1.45%, 0.9% all light on the spoken word). Pay-stub example figures recomputed (Medicare $278.85, Add'l $173.08, YTD $230,769.23).

## Short 191 Campa Cola comeback — uploaded (2 Jan 2027)
- VZaDhMgu4Pc, private, publishAt 2027-01-24T13:00Z (Sun 24 Jan 18:30 IST), PT44S, processed, thumbnail set. Look THE CARROM BOARD AT NIGHT.
- Facts checked: RIL Q4 FY26 presentation (24 Apr 2026, curl) "Campa brand has achieved ₹4,700+ Cr gross sales in FY26 making it India's 4th largest carbonated soft drinks brand" and "greenfield plants in 12 states"; PTI/Tribune 1 Sep 2022 (₹22 crore, "said sources"); PTI/Tribune 22 Jun 2025 (60% of shares + formula; comeback Oct 1993); ₹10 for 200 ml confirmed by WebSearch (Deccan Herald refuses curl).
- I changed the title (and all six translated titles) to say the ₹22 crore was REPORTED: "Campa Cola Comeback: Reported ₹22 Cr Buy, ₹4,700 Cr Sales".
- Next: L045 car stage 1 (brief scratchpad/briefL045_1.txt). Shorts buffer now runs to Sun 24 Jan 18:30 IST; news Short 193 on Sat 9 Jan for Sun 10 Jan 22:30.
- 2 Jan 2027 UTC: L045_car_true_cost STAGE 1 started (brief scratchpad/briefL045_1.txt). Voice rounds and dates the KBB price ('about fifty-one thousand dollars, November 2026'); screen shows the exact figure 'as first published'. Before air (~12 Feb): check KBB Jan 2027 release and Experian (Q4 due ~Mar).
- 2 Jan 2027 UTC: L045_car_true_cost STAGE 1 DONE and reviewed (title "How Much Does a New Car Really Cost? $1,072 a Month"; look THE GARAGE FLOOR AT FOUR; 7:38, 1,355 words, 92 lines; voice frozen; ch I built; facts, rule 5 and description (2,989 bytes) checked). Stage 2 (ch II-III) next.
- 2 Jan 2027 UTC: L045 STAGE 2 started (ch II-III, lines 24-47; brief in scratchpad briefL045_2.txt: yearly axis for II, AAA rounding $12,864 vs $12,863, depreciation unnamed until line 38).
- 2 Jan 2027 UTC: Shorts 196-215 planned for Mon 25 - Sun 31 Jan (06:30/18:30/22:30 IST; Sun 31 Jan 22:30 stays the news slot) in pipeline/topics/new_shorts_2027-01.json: 18 new topics + the two reserves (200 rupee_1947_myth now ₹3.32 from the RBI table, FBIL ₹92.8311 on 24 Dec 2026; 201 cost_of_raising_child). News Shorts: 193 (10 Jan), 194 (17 Jan), 195 (24 Jan); the 31 Jan news Short takes the next free id. Extra brief checks: 209 penny, no politician or order named (dates and the Mint's cost only); 214 top 1%, no inequality politics; re-check the weekly/monthly figures listed in each scheduling_note at production.
- 2 Jan 2027 UTC: L045 STAGE 2 reviewed and approved: II (PER YEAR axis, AAA's six parts with definitions, EIA $3.82 beside AAA's $4.15, the unnamed dashed $4,422 block + empty receipt spike, AAA'S TOTAL $12,863 $35/DAY 86¢/MILE, 7 categories, 3 mileages, medium sedans EV/gas/hybrid with the no-bill blocks glowing) and III (DEPRECIATION named on its word, answer A, $22,110 = $4,422 × 5, 34%, sold · traded · written off tag, KBB year marks 84/72/61/52/45, iSeeCars 41.8% and 9.6-63.1% with no model names, DIFFERENT MEASURES spread held 2.15 s, tag B teaser + NEXT: IV). Review fixes: III card sub 'ONE BLOCK · THREE MEASURES' (no early reveal), 3E hold. Only hero/typed changed; narration md5 fa199fba unchanged; facts rc=0, +193 lines only; new facts md5 9cd9bc5c = stage 3 base.
- 2 Jan 2027 UTC: Short 196 average_stock_return_10_percent started (brief scratchpad/brief196.txt: recompute every count from histretSP.xls, say compounded/with dividends/nominal, pre-1957 90-stock note, title <= 60). L045 stage 3 brief next; launch after 196.
- 2 Jan 2027: Short 196 average_stock_return_10_percent reviewed, fixed and uploaded: 47p5HEYPzj4, private, publishAt 2027-01-25T01:00:00Z (Mon 25 Jan 06:30 IST), PT43S, processed, thumbnail set, playlist added. Title 'Average Stock Market Return: 10%, but Rarely in One Year' (56). Look THE CHALK CELLAR BY CANDLELIGHT (98 bottles, one per year 1928-2025). All figures recomputed by me from histretSP.xls (file of 24 Aug 2026, data to 2025): 10.02% compounded, 11.85% simple, 4 years in 8-12% (1968/1993/2004/2016), 26 < 0, 36 > 20, 14 / 18, $1,157,009. Review fixes: line 3 'WITH DIVIDENDS · BEFORE INFLATION' -> 'DIVIDENDS REINVESTED / INFLATION NOT SUBTRACTED'; line 12 'THE RANGE BEHIND' -> 'ITS FULL RANGE'; barrel '10% A YEAR' -> '10% PER YEAR' (rule 3 echoes; the old checker misses split/typed-on text, the agent's new films/196.../scripts/echo.py joins visible type per line). Masters deleted. L045 stage 3 (IV-V) started with briefL045_3 (line-52 check: Experian EXP_PAY_DIST Loan $1,000+ 19.08%, not Edmunds). Brief 197 (DMart) ready in scratch.
- 2 Jan 2027: L045 stage 3 reviewed and committed (9f303f1): IV the loan (Experian slip $43,898 / 6.36% / 69.3 mo + formula once; term tapes 29.0 -> 31.1 -> 35.5%; 100-tile grid 19.1% = Experian Loan row; ILLUSTRATION grid $1,038/$856/$735/$649, interest $5,936/$7,464/$9,022/$10,609, -$389, answer B +$4,673; value vs balance cushions YR 1-5 +$4,161/3,510/3,729/5,352/8,404; SHORTFALL? schematic, no figure). V (BLS 16.5% $13,492 ≈ $1,124 #2 after housing; 1.9 vehicles, 89%; AAA ÷ BLS ≈ 95% DIFFERENT MEASURES; six assumption receipts; used vs new $64,315 / $55,401, -$9,312 / +$396, gap $8,914 -> $4,515 (×1.5) -> $116 (×2), answer C). All maths re-checked by me. Review fix: 4E year labels inside the push-in; stray tape-measure hook hidden. facts.py md5 5df1a2b7 = stage 4 base. Stage 4 brief ready in scratch (briefL045_4.txt); launches after Short 197. Short 197 (DMart) in production.
- 2 Jan 2027: Short 197 dmart_4_81_per_100 reviewed and uploaded: zlRufqHmi1c, private, publishAt 2027-01-25T13:00:00Z (Mon 25 Jan 18:30 IST), PT44S, processed, thumbnail set, playlist step run. Title 'How DMart Makes Money: ₹4.81 Profit on Every ₹100' (49). Look THE CRATE FLOOR AT NIGHT (100 crates = ₹100 of sales). I re-parsed the NSE iXBRL (standalone, audited, FY to 31 Mar 2026): revenue 66,96,803 lakh, purchases 58,21,611 − 82,499 stock build = COGS 57,39,112 (85.70), staff 2.02, other 4.43, dep 1.40 + fin 0.19 = 1.59, tax 1.63, other income 0.19, PAT 3,22,393 = 4.814%; inventory 5,63,044 → 35.8 days; payables 1,27,344 / purchases → 8.0 days; ROUNDED tag (parts sum 95.37). BRSR: 500 stores 'as on 31 March 2026'; EDLC/EDLP quote matches p. 89 text. Rule 5 clean (checker + by eye), −15.0 LUFS, small.en transcript clean. Masters deleted. L045 STAGE 4 started (brief scratchpad/briefL045_4.txt). Brief 198 (mortgage 15 vs 30, anchored on the 31 Dec 2026 PMMS week) ready in scratch; launches after L045 stage 4.
