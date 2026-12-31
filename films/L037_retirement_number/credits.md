# Credits: L037_retirement_number — "How Much Money Do You Need to Retire? 25x or 33x?"

## Photos
None. Every picture in the film is drawn in code (THE HOURGLASS SHELVES: an oak shelving wall, hourglasses of gold sand,
measuring tubes, cards, levers). No photo, no stock footage, no AI image, no person shown.

## Recreations (drawn in code; quotes exact; listed in photos.json "recreations", R0-R23)
- R0, R1: the world (the shelving wall) and the unit (one hourglass = one year of spending; measuring tubes).
- R2: a title page standing for William P. Bengen, "Determining Withdrawal Rates Using Historical Data", Journal of
  Financial Planning, October 1994 (title, author and journal only).
- R3, R4, R9, R21: Bengen's own sentences from that paper, quoted exactly on typeset pages labelled RECREATION (1D, 1E,
  3D, 6A; the 6A quote starts mid-sentence, marked with an ellipsis).
- R5, R6: drawings of Bengen's 51 start years (sorted, the unknown heights shown as a band) and of Cooley, Hubbard &
  Walz's 1999 table (Trinity University).
- R7-R8, R10-R20, R22-R23: drawn ILLUSTRATIONS and pictures of dated research figures (the 25× arithmetic, the two example
  retirees with the same returns in opposite order, Morningstar's estimates by publication date, the ₹ and $ example
  households (separate, never converted), the Indian studies, the long tail, EPS-95, the three levers, the lessons and the
  limits). Every projection is labelled ILLUSTRATION with its assumptions; computed figures are labelled COMPUTED.

## Sources
See meta.json "sources" and script.json "fact_notes" (every figure with its tag, date and URL): Bengen (Oct 1994);
Cooley, Hubbard & Walz (Feb 1998; their 1999 update); Morningstar's State of Retirement Income reports (13 Nov 2023,
11 Dec 2024, 3 Dec 2025) and its 8 Dec 2026 report as reported by Bloomberg; Pfau (Dec 2010); Bengen via Money.com
(15 Aug 2025); World Bank consumer prices (2000-2024); SRS abridged life tables 2016-20; Ravi Saraogi (2022) and Rajan
Raju & Ravi Saraogi (2024) as summarised by Business Today (21 Jul 2025); EPS-95 figures as of 31 Mar 2025 (Labour
Ministry data via PTI). No product, fund, annuity, insurer, broker or advisory firm is named as a recommendation.

## Fonts (fonts/LICENSES.txt)
Mukta (Ek Type), Fraunces (The Fraunces Project Authors), Libre Caslon Text (Pablo Impallari), Caveat (The Caveat Project
Authors): all SIL Open Font License 1.1, from the google/fonts repository.

## Voice
Chatterbox (an open text-to-speech model), settings in films/_kit/voice.json; a synthetic narrator, not a person.

## Sound and score
All synthesised in code for this film, nothing sampled or licensed: the sound effects (make_sfx.py: a quiet room with far
birds, sand running, glass set down on oak, brass weights and a signal-box lever, cards, pages, pencil, a sign-writer's
brush, a ladder creak at the turns, a soft clock under chapter III) and the score (make_score.py: celesta-like FM bells, a
string-like pad and a soft low pulse in F major, 64 bpm). Mixed with the skill's mix_soundtrack.py (mix_final.py).

## Disclaimer
For education only. Not financial advice. Past results don't guarantee future returns.
