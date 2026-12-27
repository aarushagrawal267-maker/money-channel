# 159: updating the film for a new CPI print (December 2026 CPI, due about 12 Jan 2027)

The film airs Wed 13 Jan 2027. MoSPI publishes the December 2026 CPI about one day earlier. Every inflation figure
comes from ONE constant, `CPI` in `facts.py`, with its month label `CPI_MONTH`. Nothing else in the film is typed by
hand: `make_script.py` writes `script.json`, `make_meta.py` writes `meta.json`, and `scene.py` / `make_score.py` read
`facts.py` and the new voice timing.

## What depends on CPI

| Where | What | Changes when |
| --- | --- | --- |
| `facts.py` | `CPI`, `CPI_MONTH`, `CPI_MONTH_SHORT`, `CPI_MONTH_SPOKEN`, `CPI_STATUS`, `CPI_NAME`, `CPI_URL`, `CPI_DATE`, `CPI_DATE_TXT` | you edit them |
| computed in `facts.py` | `REAL` (-1.53%), `REAL_1` (-1.5), `REAL_TAXFREE` (+0.31%), `TAXFREE_1` (0.3), `REAL_CESS`, `PRICE_NEXT` (Rs 1,061.70), `BOWLS_REAL` (98.47), `BOWLS_GAP` (1.53), `BOWLS_EATEN` (6.08), `BOWLS_TAXFREE` (100.31), every `*_TXT` / `*_F` below | automatically |
| line 2, take **T02_real_hook** | "after tax and inflation, earns minus one point five percent." | only if `REAL_1` changes |
| line 7, take **T05_cpi** | "But retail inflation was six point one seven percent in November twenty twenty-six." | ALWAYS (new figure and month) |
| line 8, take **T06_real** | "At that pace, your real return is about minus one point five percent." | only if `REAL_1` changes |
| line 9, take **T07_taxfree** | "Even tax-free, you'd gain only about zero point three percent." | only if `TAXFREE_1` changes |
| screen: HOOK (frame 0, the thumbnail) | `HOOK_REAL` "−1.5%", `HOOK_NOTE` "... CPI INFLATION 6.17%, NOV 2026" | automatically |
| screen: A YEAR ON | `CPI_TXT` "PRICES +6.17%", `CPI_LAB` "RETAIL INFLATION · NOV 2026", `CPI_SRC` "ALL-INDIA CPI · PROVISIONAL · MOSPI, 14 DEC 2026", `PRICE_TXT` "A YEAR ON, 1 BOWL COSTS ₹1,061.70"; the bowls empty down to `BOWLS_REAL`; the chilli ring spans the empty bowls; `REAL_TXT`, `REAL_SUB` "₹1,04,550 BUYS ≈98.5 BOWLS", `REAL_F` "(1.0455 ÷ 1.0617) − 1 = −1.53%"; `TAXFREE_TXT` "+0.3%", `TAXFREE_F`; the ghost bowls up to `BOWLS_TAXFREE` | automatically |
| fixed line | `SOURCES_TXT` "... MoSPI CPI (14 Dec 2026) ..." (from `CPI_DATE`) | automatically |
| `meta.json` | title "... -1.5% ...", description (maths, sources, CPI URL/date), localisations, `thumbnail.big`, `cpi` | `make_meta.py` |
| `script.json` | lines 2, 7, 8, 9 (`text`, `spoken`, `hero`, `typed`) and `fact_notes` | `make_script.py` |
| `credits.md`, `STATE.md` | the CPI source line and the bowl numbers | edit by hand (2 lines) |

The story needs `4.55 < CPI < 6.5` (negative after tax, still positive with zero tax). `facts.py` asserts it: if the
new CPI falls outside, the script must be rewritten (lines 2, 8-11), not just re-voiced. The scene asserts the empty
bowls stay inside the last row of the first hundred (a gap under 10 bowls).

## Steps (from the repo root, /home/user/money-channel)

```bash
P=films/159_fd_real_return_india
# 1. the new figure: open the MoSPI press release for December 2026 (www.mospi.gov.in, "Latest Releases") and edit
#    CPI, CPI_MONTH ("December 2026"), CPI_MONTH_SHORT ("DEC 2026"), CPI_MONTH_SPOKEN ("December twenty twenty-six"),
#    CPI_STATUS, CPI_NAME, CPI_URL, CPI_DATE, CPI_DATE_TXT in $P/facts.py. Also recheck SBI's rate sheet (RATE_URL).
python3 $P/facts.py | grep -E "^(CPI|REAL|TAXFREE|BOWLS_REAL|PRICE_NEXT)"     # the asserts run on import
python3 $P/make_script.py && python3 $P/make_meta.py

# 2. re-voice ONLY the takes whose words changed (T05_cpi always; T02_real_hook and T06_real if REAL_1 changed;
#    T07_taxfree if TAXFREE_1 changed). chatterbox_film.py --only rewrites audio/voice_check.json with just those
#    lines, so keep the old file and merge.
cp $P/audio/voice_check.json /tmp/voice_check_old.json
/home/user/tts-venv/bin/python tools/chatterbox_film.py $P --only T05_cpi            # e.g. T02_real_hook,T05_cpi,T06_real
python3 - <<'EOF'
import json
P = "films/159_fd_real_return_india/audio/"
old = {r[0]: r for r in json.load(open("/tmp/voice_check_old.json"))}
for r in json.load(open(P + "voice_check.json")):
    old[r[0]] = r
json.dump([old[k] for k in sorted(old)], open(P + "voice_check.json", "w"), indent=1)
EOF
KEEP_TAKES=1 tools/film_build.sh $P voice          # split, narration, timing (keeps every other take as it is)
python3 films/_kit/word_times.py $P                # audio/words.json (hits land on the heard words)
/home/user/tts-venv/bin/python $P/audio/medium_check.py $P 2,7,8,9      # medium.en, beam 5 -> voice_check_medium.json
# every line >= 0.9 in both checks (Whisper may print "$1,950" for line 5: a formatting artefact, not a word)

# 3. look before rendering: one still per CPI screen
tools/film_build.sh $P probe 0,4.2,24.8,28.2,31.8   # times shift with the new take: use the hits printed by
                                                    # scene's film._hits if lines moved (A YEAR ON = lines 7-9)

# 4. render, mix, captions (about 6-8 min; one heavy render at a time), then the upload files
nohup setsid $P/final_steps.sh > /tmp/159_final.log 2>&1 &    # wait for FINAL_DONE in the log
python3 tools/film_spec.py $P                      # pipeline/specs/159_fd_real_return_india.json, output/*.mp4, *_thumb.png
```

Then look at `output/159_fd_real_return_india_thumb.png` (the hook frame, `thumb_t` 0.0) and 4-5 frames of
`out/final_captions.mp4` (the hook, lines 7, 8, 9), re-read every CPI-derived number against the new press release,
update the CPI line in `credits.md` and `STATE.md`, and delete `out/chunks` / `out/burn` / `out/probe` and
`audio/mix_music.wav` afterwards.
