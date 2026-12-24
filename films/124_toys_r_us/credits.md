# Image credits

- P01: a Toys "R" Us store front with its sign (Flickr title: "Toys R Us Store 6/2014 Waterbury CT"), cropped to the
  sign and taped to the stockroom wall (line 3). Photo: JeepersMedia, CC BY 2.0
  (https://creativecommons.org/licenses/by/2.0/), source https://www.flickr.com/photos/39160147@N03/14163478118
  (via Openverse; local copy assets/photos/toys_r_us_store_front.jpg + .json).
- P02: a Toys "R" Us store with a GOING OUT OF BUSINESS banner (Flickr title: "toys r us store"), taped above the store
  parcels (line 9). Photo: watts_photos, Public Domain Mark 1.0 (https://creativecommons.org/publicdomain/mark/1.0/),
  source https://www.flickr.com/photos/126288307@N05/39404150800 (via Openverse; local copy
  assets/photos/toys_r_us_going_out_of_business.jpg + .json).
- The Toys "R" Us name and signs appear only inside these two credited photos; no logo (and no giraffe) is drawn.

# Drawn for this film (illustrations, not photos or records)

Everything else on screen is drawn in code (make_board.py, scene.py): THE STOCKROOM AFTER CLOSING, the back stockroom of
a toy store at night: a painted concrete-block wall, caged lamps, blue-and-orange steel pallet racking, kraft toy
cartons with generic printed toy pictograms (ball, kite, bear, rocket, boat, drum, top, car, duck, blocks), charcoal
DEBT crates, hanging enamel aisle signs, a manila SOLD tag, a red rack-inspection tag and 735 small store parcels. The
company name is set in plain type on the signs; nothing imitates its logo. Not affiliated with or endorsed by
Toys "R" Us, Bain Capital, KKR or Vornado.

To scale: one toy carton = $10 million of a year's money (fiscal 2016 operating profit $460M = 46 cartons; interest
$457M = 45.7; fiscal 2004 interest $130M = 13; fiscal 2005 $394M = 39.4; a part carton is drawn narrower); one debt
crate = $100 million of debt, rounded to the nearest crate (Jan 2005 $2.312B = 23 crates; Jan 2006 $5.947B = 59;
Jan 2017 $4.8B = 48); one parcel = one of the 735 U.S. stores. The orange beams bow in proportion to their load (an
illustration). Every figure on screen comes from facts.py (the old spec 066's constants and asserts).

# Music

A music box over a soft pad, synthesised for this film (make_score.py: additive comb-tine tones, a small room reverb;
nothing sampled, nothing to license). It runs down on "Chapter Eleven" and loops with the film.

# Fonts

Sofia Sans Condensed (Lettersoup, OFL; signs and figures; static weights made with fontTools from the variable font),
Stardos Stencil (Vernon Adams, OFL; crate stencils), Permanent Marker (Font Diner, Apache 2.0; the price on the tag),
Bebas Neue (OFL; captions); sources in fonts/LICENSES.txt.

# Voice

Chatterbox (open voice model, films/_kit/voice.json), checked line by line with Whisper small.en and medium.en
(beam 5).
