# Image credits

- P01: an IPL stadium under floodlights at night, the stands full (Flickr title: "IPL-5"), cropped to the stadium and
  shown through the scoreboard's first operator window (line 2). Photo: ramnath bhat, CC BY 2.0
  (https://creativecommons.org/licenses/by/2.0/), source https://www.flickr.com/photos/31341155@N07/6911345138
  (via Openverse; local copy assets/photos/ipl_stadium_floodlights.jpg + .json).
- P02: a stadium crowd waving Indian flags at the 2015 Cricket World Cup (Flickr title: "Cricket World Cup 2015"),
  cropped below the stadium's score ribbon and shown through the second operator window (line 5), labelled on screen
  PHOTO: CRICKET WORLD CUP 2015 (it is not an IPL crowd). Photo: Visit Victoria, CC BY 2.0
  (https://creativecommons.org/licenses/by/2.0/), source https://www.flickr.com/photos/49768282@N04/16432255010
  (via Openverse; local copy assets/photos/cricket_fans_india_flags.jpg + .json).

# Drawn for this film (illustrations, not photos or records)

The hand-operated scoreboard (make_board.py: timber boards painted scoreboard green, worn and chipped, nail rows),
its steel number plates on brass hooks, the cream name boards on steel rails, the flap boards, the operator's windows
and their plank shutters, the marquee bulbs, painted arrows and sign-written words. It is an illustration, not a real
scoreboard. No team, league or sponsor logo is drawn: IPL, TATA IPL, BCCI and ROYAL CHALLENGERS BENGALURU appear only
as plain lettering. Not affiliated with or endorsed by the BCCI, the IPL, Tata or any team.

To scale: line 4's tally plates, one plate = ₹2,000 crore (2018-22 ₹16,347.5 crore = 8.17 plates; 2023-27
₹48,390.32 crore = 24.20 plates); each bracket under the new row is the old row's length (the third ends just past
it: 2.96, not 3). Every figure on screen comes from facts.py (the old spec 057's constants and asserts). Dollar
figures are at the exchange rate of each deal (June 2022, Jan 2024, March 2026).

# Fonts

Oswald (OFL; number plates), Khand (Indian Type Foundry, OFL; sign-writing and name boards), Rajdhani (Indian Type
Foundry, OFL; notes and the fixed source line), Bebas Neue (OFL; captions); sources in fonts/LICENSES.txt.

# Voice

Chatterbox (open voice model, films/_kit/voice.json), checked line by line with Whisper small.en and medium.en
(beam 5).
