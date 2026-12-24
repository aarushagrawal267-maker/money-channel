# Cinematic film brief (Penny to Billion)

Owner order, 15 Dec 2026: new videos are made with the `cinematic-film` skill "at its max extent", and must be
outstanding. One film = one folder `films/<id>/`. Repo root: `/home/user/money-channel`.

## Read first (in this order)
1. `.claude/skills/cinematic-film/SKILL.md`, then `references/story.md`, `references/film.md`, `references/sound.md`,
   `references/performance.md`.
2. `.claude/skills/cinematic-film/assets/wright-flyer/scene.py` + its `script.json` / `photos.json` (every item type),
   and `assets/template/scene.py` (cards, arrows, counter).
3. `.claude/skills/cinematic-film/scripts/engine.py`: read the classes you use (signatures and `draw`), and
   `Film`, `Renderer`, `LOOKS`.
4. Channel rules: `docs/AUTOPILOT.md` section A step 4 ("Retention rules", "From Analytics", voice respellings).

## Our tools (use these, not the skill's raw commands)
- `tools/film_build.sh films/<id> voice` : beats lint -> Kokoro voice (`af_heart`) -> split -> timing -> fonts, map, assets.
  Fix every lint warning and every line `split_takes.py` flags.
- `tools/film_build.sh films/<id> probe 2,5.5,9` : stills (540x960 for Shorts, 1280x720 for long) in `out/probe/`.
  `... strip 16.8:21.7:12` : a camera move as a contact sheet.
- `tools/film_build.sh films/<id> final` : sound effects, mix, full render, burned captions ->
  `films/<id>/out/final_captions.mp4`, `out/captions.srt`, `credits.md`.
- Photos: the skill's `fetch_commons.py` search does NOT work here (Wikimedia answers 429 to this machine). Use
  `python3 tools/fetch_photo.py search "QUERY" --out <scratch dir>` (look at `sheet.jpg`), then
  `python3 tools/fetch_photo.py get <openverse_id> <name>` (only CC BY / CC0 / PD), then
  `python3 tools/film_photo.py films/<id> P01 <name> "what it shows" [--kind doc] [--crop l,t,r,b]`.
  ~150 credited photos already exist in `assets/photos/` (`ls assets/photos/*.jpg`); reuse where they fit.
  Openverse allows ~20 searches a minute. Right person, right company, nothing implying endorsement.
- `films/<id>/meta.json` (you write it):
  `{"id": "...", "format": "short"|"long", "pillar": "<the old spec's pillar from pipeline/remake_queue.json: financing_traps | money_math | markets | business | earn_more | case_study | founder | news>", "speed": 1.0, "title": "...", "description": "...", "tags": [...],
    "localizations": {"es": {"title","summary"}, "pt", "hi", "id", "de", "fr"}, "sources": ["..."],
    "thumbnail": {"big": "...", "line": "...", "color": "gold", "photo": {"file": "assets/photos/x.jpg", "focus": [0.5,0.5]}}}`
  Title <= 60 characters, the question people type into search first, no "#shorts". Description: 2-3 sentence
  summary with natural search phrases, then assumptions / sources (name + date + URL) / "For education only. Not
  financial advice.", 3-5 hashtags on the last line. Hindi in Devanagari with brand and person names in Latin script.

## Use the kit (read `films/_kit/README.md` before writing a scene)
- `films/_kit/kit.py` is the shared library made from the two pilots: `Num` (counter with decimals), `Txt`, `Tag`,
  `HiPrint`, `CaptionBand`, `Shade`, `Bars`, `HBars`, `LineChart`, `Donut`, `SplitBar`, `Node` / `Flow` / `Coins`
  (money-flow diagrams), `Timeline`, `Versus`, the helpers `hook()` (frame-0 opening), `end_card()` (final
  pull-back with its label), `Cam` / `safe()` (keeps heroes in the top 70 %, left 88 %), `Timing` (word times
  corrected from the take) and the brand colours. The README has a signature, an example and phone-readable
  sizes for each, and the layout recipes for a vertical Short and a 16:9 film.
- **Import from the kit first.** Write a new item in your `scene.py` only when the kit has nothing suitable; if
  it is reusable, add it to `kit.py` (README, "Adding to the kit") instead of leaving it in one film.
- Top of every `scene.py`:
  `sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit")); import kit`, then
  `kit.use_look(<the film's look>)` right after `Film(...)`.
- After every `voice` build run `python3 films/_kit/word_times.py films/<id>` and take `L, E, W` from
  `kit.Timing(doc)`: hits then land on the heard word, not on the letter-count estimate.
- Worked examples (never upload): `films/_kit_demo/` (Short, night) and `films/_kit_demo_long/` (16:9, studio).

## Format
- **Short**: vertical 1080x1920, 35-50 s, 90-125 spoken words, 12-16 lines. The renderer scales by width
  (world 3840 px wide at zoom 1), so a vertical frame at zoom 1 shows 3840 x 6827 world px: lay the board out
  for a tall frame (stack things vertically, heroes about 3000 world px wide at most at zoom 1).
  - Captions are burned by `tools/film_captions_short.py` (automatic in `final`): big, centred at 79% of the
    height, so the band from about 72% to 86% of the height must stay EMPTY or very dark at every moment (no dimmed
    old cluster showing through behind the caption). YouTube's own buttons cover the right edge and the bottom ~18%.
    Keep every hero, number and label inside the top 70% of the frame and away from the right 12%.
    (Camera looks at the frame centre: aim it BELOW the hero so the hero sits in the upper half.)
  - Frame 0 must hook: set `film.fade_in = 0.0`, and have the hook question (huge type) + the payoff number or
    the key photo already on screen at t=0 (`t_in` negative or 0). 55.7% of our Shorts viewers swipe away in the
    first second or two; nothing may "arrive" before there is something to look at.
  - Pace: a new thing appears or the camera moves at least every ~2.5 s. No dead holds.
  - Last line flows back into the first line (the Short loops). `film.fade_out = 0.25`.
- **Long**: 1920x1080, 8-10 min, 1,300-1,600 words, built section by section (probe each before the next).

## Story and facts (non-negotiable)
- **Remake of an old topic (you are given an old id): do NOT research again (owner order).** The old spec
  `pipeline/specs/<old_id>.py` is the fact base: use its numbers, dates, quotes, computed examples (keep the
  arithmetic), sources, title, description, tags, localizations and thumbnail text, and keep every figure's
  original date ("as of ...") on screen and in the description. Copy its source comments into `fact_notes`.
  You may cut facts and re-order or re-word the script for the film's story shape, but add no new fact or number.
  Reuse its photos from `assets/photos/` (find more only if the board needs them). The rest of this section
  applies in full only to topics with no old spec.
- Every number, date and quote: confirmed from a primary or reputable source you actually opened today
  (filings, court records, regulators, company releases, major outlets). Put each in `script.json` `fact_notes`
  with source + date + URL. Computed numbers: show the arithmetic in `fact_notes` and re-check it in Python.
  If you cannot confirm it, leave it out. Disputed anecdotes are flagged as such or dropped.
- No stock tips, no "buy this", no get-rich-quick. Founder / company stories: no myths, no hero worship, end
  with one usable lesson. Allegations about real people: only what a court or regulator found, named as such.
- Skill rule 7: nothing invented that looks real. A document drawn in code (`PaperDoc`, `Ledger`) quotes only
  words that were really written, and is listed in `photos.json` `recreations`. No AI images of real people or events.
- The narrator never speaks as a person or expert ("I", "we"). No spoken "follow / subscribe".
- Voice (Kokoro): numbers as words in `spoken`; no hyphenated acronyms; respell names it mangles and check with
  `python3 -c "from kokoro_onnx import Kokoro; k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin'); print(k.tokenizer.phonemize('Name','en-us'))"`.
  `text` keeps the real spelling (captions show `text`).

## Use the engine fully (this is the point)
- One board, one continuous camera: push-ins to land on a hero, pull-backs to show connections, whips between
  clusters along `StringLine` / `Route`, a composed final pull-back. Every hit lands on its spoken word (`doc.W`).
- Use the right item for each beat: `Print` (+ `label`, torn `paper=True` clippings, `FilmFrame`), `PaperDoc` with
  highlighted phrase (`phrase_spans` + `PenMark("highlight")`), `Ledger` / `OpenLedger`, `Stamp`, `Counter`,
  `BigText` (bars, type-on), `PenMark` (ellipse, underline, strike, arrow), `Chalk`, `DotField`, `Card`,
  `GeoMap` + `RegionFill` + `XMarker` / `MapPin` + `Route` when the story moves between places.
- Money needs charts: write your own `Item` subclasses in `scene.py` for bars / lines / flows that draw on in
  time with the voice (give them `bounds()`; see "Write a new item" in `references/film.md`).
- Pick one look per film: `wall` / `slate` (case studies, founders, scandals; photos graded `bw`), `night` or
  `charcoal` (markets, money math; photos `natural`), `blueprint` / `studio` (how it works). One accent colour.
  Brand colours when they fit: gold (245, 197, 66), green (46, 204, 113), navy (10, 22, 40).
- Dark ink never on a dark board. Typed labels >= 3% of frame height (Shorts: bigger, phone-readable).

## Self-review (do it, don't claim it)
- Probe one still per line (at the moment its hit has landed) plus t=0 and the final frame; build ONE contact
  sheet image of all of them and look at it with the Read tool. Check: hero lit and readable, nothing cut by the
  frame edge or hidden under the caption band / YouTube buttons, no dark-on-dark, no colliding labels, spotlight
  follows camera, no empty frame mid-move. Strip every big camera move. Fix, re-probe, repeat until clean.
- Then `final`, and look at 6+ frames pulled from `out/final_captions.mp4` (ffmpeg) incl. the very first frame.
- Run `python3 tools/voice_check.py` equivalent: listen is impossible, so transcribe `audio/narration.m4a` with
  faster-whisper (see `tools/voice_check.py` for the numpy trick) and diff against the spoken text; fix real
  mispronunciations (not number formatting) by respelling and re-running `voice`.

## Do not
- Do not upload, schedule, `git commit` or `git push`. Do not touch `pipeline/`, other films, or the skill folder.
- Do not hammer Wikimedia (it rate-limits this machine).

## Lessons from the pilots (15 Dec 2026)
- `voice` builds Shorts with 0.3 s lead and 1.2 s tail, so the hook is spoken at once and the loop is tight.
- `Counter` cannot show decimals (subclass it, or use `BigText`). `film.fade_out` dims the last frames: keep it
  at 0.25 for Shorts so the final pull-back stays readable.
- Kokoro: write "is not" for "isn't", "US" for "U.S.". Openverse sometimes answers 429: wait a minute, don't loop.
- Old clusters that stay on the board must be dimmed hard (or leave the frame) before the camera moves on, and
  must never sit behind the caption band.
- Good reference: `films/078_how_banks_make_money/scene.py` (custom Flow / Bars / Donut items, night look).

## Lessons from the first remakes (079, 080)
- A rolling `Num` passes through other real figures on the way up (35% briefly reads 30%): for facts use
  `dur=0.01` (or 0.0) so the number lands at once; roll only decorative counts.
- `hook()` lights frame 0 too tightly and sets the question near the left edge: check the t=0 probe and widen the
  focus / re-aim if needed (see how 079 and 080 did it).
- `Shade` leaves a dark patch on light or patterned boards (blueprint, studio, paper): use 080's `Veil`, which
  redraws the board texture. Reusable items written so far outside the kit: `ScoreTower`, `CardFan`, `Veil` (080),
  `GapFill`, `Ping`, `ShrinkBar` (079).
- Kokoro: "FICO" -> spoken "Fyco". Run `final` in the background (6-10 min) and wait for it.

## More lessons (films 081-083, L018, L019)
- `HBars` / `Bars` roll their value labels through wrong figures: pass a `fmt` that returns "" until the bar lands.
- Light looks (studio, paper): `film.fade_out = 0` (a fade to black flashes on every loop), dark ink, `Veil` not `Shade`.
- Thumbnails: the photo must show only the subject (no second person) and no rough cut-out; LOOK at
  `output/<id>_thumb.png` after `tools/film_spec.py`.
- An item whose `t_in` is past the film's end never shows. `cam.block` margins above 0.93 clip top tags.
- Vary the look from the previous films (see `pipeline/NEXT.md` / recent `films/*/scene.py`): night, charcoal,
  blueprint, studio, slate, paper and wall have all been used once; pick by topic, not by habit.
- Long films: build in stages (see `films/L018_airlines/STATE.md`); freeze the voice after stage 1.

## Voice and thumbnails since 16 Dec (films 080 onward, owner order: a natural human-sounding voice)
- The voice is **Chatterbox** (`films/_kit/voice.json` engine `chatterbox`), not Kokoro: `tools/film_build.sh ... voice`
  runs `tools/chatterbox_film.py`, which voices line by line and checks every line with Whisper (retries up to 4x).
  Read `audio/voice_check.json`; lines under 0.9 need a listen-by-transcript (beam 5) and, if really wrong, a re-word
  and `--only <TAKE>` re-voice. A Short's voice takes ~10-20 min on 4 CPUs. Chatterbox reads plain words well;
  still write numbers as words in `spoken`. Kokoro respellings (above) are not needed unless a name is misheard.
- Numbers that are facts: use a helper that never rolls (L020 `Land`), because even `Num(dur=0.01)` can show one
  wrong in-between frame.
- Thumbnail = the film's own hook frame (`tools/film_thumb.py`, called by `film_spec.py`): `meta.json` `thumb_t`
  (default 1.6 s) picks the frame; Shorts also `thumb_cut` (default 0.67, share of the height kept). Choose a moment
  where the hook question and the payoff number are both sharp (no motion blur), then LOOK at the png.

## Saving work across machines (lesson of 24 Dec 2026)
- The session's machine can be replaced at any time; only what is pushed to git survives. On 22-24 Dec a new
  machine lost L025's frozen voice and fonts (both were git-ignored then), so the voice had to be re-recorded.
- `.gitignore` now keeps each film's `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
  `audio/words.json`, `audio/voice_check.json` and its `fonts/`. Commit them as soon as the voice is frozen (and
  fonts as soon as they are chosen), so a later stage can resume without re-voicing. `out/` stays ignored: renders
  are rebuilt from code + audio.
- Fonts: `cond`/`hand` come back with `get_fonts.py --project <film> --force`; record any other font's source and
  licence in `fonts/LICENSES.txt`.
- Chatterbox needs `/home/user/tts-venv` and the models: `./setup.sh` rebuilds them (about 5 minutes).

## Report back (<= 300 words)
Title, length, look, items used, photos (file + licence), every fact with its source, anything uncertain or left
out, what you checked in the stills, the path of the final file, and any engine quirk the next writer should know.
