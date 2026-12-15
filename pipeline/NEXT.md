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
