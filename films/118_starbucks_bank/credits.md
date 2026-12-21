# Image credits

- P01: a Starbucks Card (an old design printed with a coffee menu), cropped to the card and shown as a print on a
  wooden clip hanger (line 2). Photo: FaceMePLS, CC BY 2.0 (https://creativecommons.org/licenses/by/2.0/), source
  https://www.flickr.com/photos/38891071@N00/6685690413 (via Openverse; local copy assets/photos/starbucks_card_coffee.jpg + .json).
- P02: a Starbucks Coffee store on a city street in Canada (Flickr title: "Starbucks Store Canada"), cropped to the
  storefront and shown as a print on a clip hanger (line 11). Photo: bargainmoose, CC BY 2.0
  (https://creativecommons.org/licenses/by/2.0/), source https://www.flickr.com/photos/31954284@N07/16709850328
  (via Openverse; local copy assets/photos/starbucks_store_street.jpg + .json).

# Recreations drawn in code (not the original documents)

- The 10-K page (line 5): drawn for this film, labelled RECREATION · 10-K NOTE 1, FISCAL 2026 on screen. It shows a
  header STARBUCKS CORPORATION / FORM 10-K, grey rows standing for the rest of the note, and one sentence quoted word
  for word from Note 1 of Starbucks' Form 10-K for fiscal 2026: "Amounts loaded onto stored value cards are initially
  recorded as deferred revenue and recognized as revenue upon redemption."

# Drawn for this film (illustrations, not photos or records)

The cloakroom wall (oxblood-lacquered beadboard, make_board.py); the cast-brass coat hooks; the printed claim tickets
on twine (with punched holes and perforated stubs); the two ticket rolls on brass brackets; the wooden clip hangers;
the signwriter's lettering on the wall; the rubber stamp NOT QUITE (scene.py). No Starbucks logo, siren, green
branding or cup is drawn; only the two credited photos show a Starbucks Card and a Starbucks store. Not affiliated
with or endorsed by Starbucks.

To scale: the two strips of tickets (lines 3-4) are one length per dollar: out ($14,995.1M) = 0.991 of in
($15,130.7M). The grid of 20 hooks (line 9) is an illustration of tickets being claimed and a few left unclaimed (how
many stay is not to scale) and is labelled ILLUSTRATION on screen. Every figure on screen comes from facts.py (the
old spec 060's Starbucks fiscal 2026 10-K constants and asserts).

# Fonts

Limelight (OFL; the signwriting), Abril Fatface (OFL; ticket figures), Asap Condensed (OFL; ticket labels and notes),
Libre Caslon Text (OFL; the 10-K page recreation), Bebas Neue (OFL; captions); sources in fonts/LICENSES.txt.

# Voice

Chatterbox (open voice model, films/_kit/voice.json), checked line by line with Whisper small.en and medium.en
(beam 5); the finished mix also transcribes word for word (small.en, beam 5).
