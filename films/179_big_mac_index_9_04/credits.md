# Credits: 179_big_mac_index_9_04 ("Big Mac Index: Same Burger, $9.04 vs $2.38. Why?")

## Images

- One photo: "Big Mac at McDonalds" by pointnshoot, CC BY 2.0 (https://creativecommons.org/licenses/by/2.0/), https://www.flickr.com/photos/18244673@N00/432984523
  (assets/photos/mcdonalds_big_mac.jpg; cropped to the burger, so the box's wordmark is out of frame). Shown as a
  print clipped to the order rail in the opening, with its credit written on the print.
- Everything else is drawn for this video (no licence needed): the black-steel griddle, the chrome order rail, the
  guest-check order tickets, the grease-pencil words, the stylised burgers (no logo, no box, no wrapper art), the beef
  and chicken patties, the spatula.
- Drawn to scale: 1 patty = $1: rows of 9.04, 6.22, 2.45 and
  2.38 patties (the last patty of each row cut to its share by area); one Swiss Big Mac ($9.04) next to
  3.8 Indonesian Big Macs (four burgers, the fourth cut at 80%).

## Figures and sources

- The Economist, Big Mac index data (big-mac-data on GitHub), July 2026 edition: https://github.com/TheEconomist/big-mac-data (output-data/big-mac-raw-index.csv, rows dated 2026-07-01; downloaded 29 Dec 2026).
- DataHub, big-mac-index (mirror of The Economist's data, 'July 2026 update'), updated Dec 9, 2026: https://datahub.io/core/big-mac-index
- Calcalist (CTech), 'Israel ranks second in The Economist's Big Mac Index', Aug 2, 2026: https://www.calcalistech.com/ctechnews/article/rj73az6rgx
- CNBC Indonesia, 'Pesan tersembunyi di balik harga Big Mac Indonesia termurah di dunia', Aug 2, 2026: https://www.cnbcindonesia.com/research/20260802095711-128-755781/pesan-tersembunyi-di-balik-harga-big-mac-indonesia-termurah-di-dunia
- The Week, 'What does the Big Mac Index really measure?', updated Jan 11, 2015: https://theweek.com/articles/451922/what-does-big-mac-index-really-measure
- Computed in facts.py (asserted): CHF 7.30 / 0.80735 = $9.0419; IDR 43,000 / 18,065 = $2.3803;
  INR 236.25 / 96.26375 = $2.4542; 9.0419 / 6.22 - 1 = +45.4%;
  2.3803 / 6.22 - 1 = -61.7%; 9.0419 / 2.3803 = 3.799.

## Fonts

See fonts/LICENSES.txt: Permanent Marker (Font Diner, Apache 2.0), Barlow Condensed (The Barlow Project Authors,
OFL), Kalam (Indian Type Foundry, OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a soft kick and rim, a shaker, a sine bass, vibraphone chords, a service bell;
patty sizzles, grease-pencil squeaks, pencil scratches, burger thuds, the cooling griddle); effects by the skill's
build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
