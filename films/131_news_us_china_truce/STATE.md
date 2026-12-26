# 131_news_us_china_truce: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, fonts/ not in git yet).

Weekly NEWS Short (pillar news, badge MONEY NEWS), airs Sun 27 Dec 2026 22:30 IST (17:00 UTC). Story of the week
19-26 Dec 2026: on Wed 23 Dec 2026 US Treasury Secretary Scott Bessent and US Trade Representative Jamieson Greer
announced a six-month extension of the US-China trade truce (the "Busan Agreement") to July 10, 2027 (was Jan 10,
2027); China's Ministry of Commerce confirmed it on Thu 24 Dec (AP). Runner-up: US PCE inflation for November (BEA,
Dec 23: 3.8% y/y, core 3.4%) - rejected as US-only and close to last week's rates angle.

## Look: THE NIGHT CONTAINER TERMINAL (seen from straight above)
Wet asphalt under sodium floodlights, yellow road paint, container roofs, a moored ship and black harbour water along
the quay. The six months are a yard block of 181 containers laid out as a calendar (one box = one day, Mon Jan 11 ...
Sat Jul 10, 2027, week rows, coloured by month) loaded by a gantry crane on "one hundred eighty-one". The 2025 peak at
true scale: a $100 goods container and a red tariff container 1.45x as long. Fonts: Overpass Black (figures),
Saira Condensed (headings/labels), Allerta Stencil (markings), Bebas Neue (captions). Not used before (no
port/container/terminal world in films 077-130, L018-L029: grepped STATE.md + scene.py).

## Progress
- [x] research + facts.py (asserts) + script.json (12 lines, 114 words, fact_notes)
- [x] voice (Chatterbox, 26 Dec): 38.97 s; small.en voice_check.json all pass (lines 2, 3 0.92/0.93 = "10th", "181"
      number formatting only); medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 10 lines, 0.92/0.93 same
      formatting. word_times.py -> audio/words.json. Voice FROZEN.
- [x] photo P01 us_treasury_building (Supermac1961, CC BY 2.0) at cluster F. Openverse 429 all session (no port photo).
- [x] make_board.py, scene.py, probes (3 rounds + dense every 1 s + strip of the B->C move)
- [x] make_score.py, final_steps.sh
- [x] MONEY NEWS badge + DEC 23, 2026 added at the top of the hook (world-anchored, as 089)
- [x] final (295 s render + 79 s captions; 38.97 s, 1080x1920, 1169 frames). Reviewed 23 frames of
      out/final_captions.mp4 (scratch 131/fin2a.png, fin2b.png) + full-res crops (crops_top.png: all type >= 8.5 % from
      the top; crops_band.png: caption band plain asphalt, captions at ~79 %). Loop seam: mean diff 1.19/255, p99 4
      (grain). Mix -15.0 LUFS, true peak -1.8 dBFS, ducked music -30.7 LUFS. Placeholders until spoken; figures land whole.
- [x] meta.json (title 57 chars; description 2,528 bytes; 11 tags; es/pt/hi/id/de/fr <= 60 chars; thumb_t 0.1,
      thumb_cut 1.0 (0.665 compared: shows seams at the dark top band), credits.md (hand-written; final_steps.sh does
      not run fetch_commons credits)
- [x] film_spec.py -> pipeline/specs/131_news_us_china_truce.json, output/131_news_us_china_truce.mp4 (92 MB),
      output/131_news_us_china_truce_thumb.png (1.43 MB, 810x1440)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept
- After the final: on-screen "+6" and "2025 PEAK" re-pinned to facts.py constants (MONTHS_TXT, PEAK_YEAR): same
  strings, the render is unchanged.

To rebuild sound + film: films/131_news_us_china_truce/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/131/ (make_script.py, tools/load.py, tools/sheet.py, logs)
- Do NOT upload / schedule / commit.
