# The film kit (`films/_kit/kit.py`)

Shared, tested items for `cinematic-film` scenes, generalised from the two pilots (078 how banks make money,
077 Madoff). **Import from here first.** Write a new item in your own `scene.py` only when the kit has nothing
suitable, and if it is reusable move it into `kit.py` (see "Adding to the kit").

![every item, vertical night look on top, 16:9 studio look below](demo_contact_sheet.jpg)

- Worked examples: `films/_kit_demo/scene.py` (vertical Short, night look) and `films/_kit_demo_long/scene.py`
  (16:9, studio look). Both use every item once. Never upload them.
- Demo photos: office by mdanys, tax form by Philip Taylor PT, both CC BY 2.0 (sources in `films/_kit_demo/photos.json`).
- The engine's own items (`Print`, `Card`, `BigText`, `Stamp`, `PenMark`, `PaperDoc`, `StringLine`, maps ...) are
  still imported from `engine`; the kit adds what the engine lacks.

## Start of every scene.py

```python
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit
from kit import GOLD, GREEN, Bars, Cam, CaptionBand, Num, Shade, Timing, Txt, end_card, hook
from engine import Card, Film, PenMark, Print

def build_film(doc):
    T = Timing(doc); L, E, W = T.L, T.E, T.W     # word times, corrected (see "Timing")
    film = Film(doc.duration, fps=30, look="night")
    S = kit.use_look("night")                    # kit colours for this look: S.ink, S.mute, S.accent, S.good, S.bad
    cam = Cam(film, "short")                     # camera + spotlight that keep the hero in the safe box
    film.add(CaptionBand(film))                  # Shorts: nothing ever sits behind the captions
```

`render.py` loads `scene.py` by path, so the two `sys.path` lines are all the wiring there is: no change to
`tools/film_build.sh`, and it works the same in the parallel render workers.

## Colours and looks

`GOLD (245,197,66)`, `GREEN (46,204,113)`, `NAVY (10,22,40)`, `RED (240,84,76)`; also `REDBAR` (name-bar red),
`PEN` (red pen on cork), `INK`, `MUTE`, `PANEL`, `PANEL2`, and `GOLD_DEEP` / `GREEN_DEEP` / `RED_DEEP` (the same
hues dark enough to be TYPE on a light board).

`kit.use_look(look)` sets the default colours of every kit item made after it and returns them
(`S.ink, S.mute, S.panel, S.rail, S.accent, S.good, S.bad, S.on_accent, S.dim`). Styles exist for `night`,
`blueprint`, `charcoal`, `slate`, `wall` (dark) and `paper`, `studio` (light: dark ink, deep gold and green, no
drop shadows, no glow). Use `S.accent` / `S.good` in your scene instead of `GOLD` / `GREEN` when the film may be
on a light look. Any item takes `ink=`, `mute=`, `panel=`, `rail=`, `accent=`, `good=`, `bad=`, `shadow=`,
`glow=` to override one colour for itself. Every item also takes `t_out` and (where it makes a sound) `sfx=False`.

## Sizes that read on a phone

Type is readable when it is at least 3 % of the frame height: `size >= 0.03 * frame_height_world / zoom`
(`kit.frame(zoom, fmt)` gives the frame in world px). World px, at the usual cluster zoom:

| | Short (zoom 0.85-0.95) | Long (zoom 0.95-1.05) |
| --- | --- | --- |
| hook question | 600-700 | 380-420 |
| hero number | 900-1700 (never under 560) | 400-640 |
| labels, chart labels | 230-300 | 110-150 |
| source / note lines (the floor) | 150-215 | 80-100 |
| `Tag` | 250-400 | 125-160 |
| value on a bar | 330-420 | 180-200 |
| pen stroke (`PenMark` width) | 20-30 | 12-16 |
| chart line / axis | 26-34 / 16 | 14-20 / 16 |
| `Flow` width (arrow / pipe / river) | 16 / 60-120 / 300 | 10 / 26-70 / 150 |

`max_w=` on `Txt` / `Num` (and inside the charts) shrinks type so it never overflows its column; if something
came out small, the text is too long for the width, shorten it.

---

## Items

### Txt: clean type
`Txt(text, x, y, size, t_in=0, rgb=None, font="cond", align="center", track=0.04, type_on=0, alpha=1, max_w=None, grunge=False)`
`y` is the baseline. Rises in; `type_on=0.6` types it. `grunge=True` for the wall look.
```python
add(Txt("ON $10,000 IN SAVINGS, IN ONE YEAR", x, 1230, 240, L(1)))
add(Txt("FDIC  ·  NOV 16, 2026", x, 1500, 170, L(1) + 0.3, rgb=S.mute, track=0.06, max_w=3200))
```

### Num: counter with decimals, prefix, suffix
`Num(x, y, size, value, t_in=0, dur=0.8, decimals=0, prefix="", suffix="", rgb=None, align="center", spin_from=None, start=0, hit=None, caption=None, fmt=None, grunge=False, max_w=None)`
The engine's `Counter` is whole numbers only and always distressed. `spin_from=t0` shows question marks from t0
until the voice says the number (never a wrong number on screen). `fmt=lambda v: f"${v/1e6:.1f}M"` for any format.
```python
add(Num(x, y, 600, 7.23, W(4, "seven") - 0.05, decimals=2, suffix="%", rgb=S.good))
add(Num(x, y, 900, 723, W(2, "seven"), prefix="$", spin_from=-1.0, hit=0.5, start=663))   # "$???" until spoken
add(Num(x, y, 1700, 64.8, -3.3, dur=3.2, decimals=1, prefix="$", grunge=True, sfx=False))  # wall look, rolling at frame 0
```

### Tag: label bar
`Tag(text, x, y, size, t_in=0, rot=0, rgb=REDBAR, text_rgb=None, align="center")`
`(x, y)` = top centre; the bar is 1.25 x size tall; `tag.width(doc.res())` measures it. Red for names on a wall,
`rgb=GOLD` (ink turns navy by itself) for brand labels.
```python
add(Print("P01", x, y - 2380, 2000, rot=-1.2, t_in=-1.0))
add(Tag("885 THIRD AVENUE", x, y - 1090, 300, L(3) + 0.1, rot=-1.2))
```

### HiPrint: a print that stays sharp close up
`HiPrint(key, x, y, w, ..., max_side=2600)`: same arguments as `Print`.
The engine caps photos at about 770 px for a 1080-wide render. Use `HiPrint` only for the one or two documents
or clippings the camera pushes into (zoom > 1.2); everything else stays `Print`.
```python
clip = add(HiPrint("P05", x, y, 3700, rot=1.0, t_in=W(9, "employees"), paper=True))
qx, qy = doc.on(clip, 0.615, 0.60)
cam(W(9, "all just") + 0.2, qx, qy, 1.4, radius=1500)
```

### CaptionBand: the caption mask
`CaptionBand(film, top=0.70, soft=0.025, t_in=-1, t_out=None)`
Re-draws the plain board over everything below `top` of the frame, so no old cluster shows behind the burned
captions. Add it once in every Short. 16:9: `top=0.84`, only if something bright would sit under the subtitles.
```python
film.add(CaptionBand(film))
```

### Shade: dim an old cluster
`Shade(x0, y0, x1, y1, t_in, t_out=None, strength=0.86)` or `Shade.box(cx, cy, w, h, t_in, t_out, strength=...)`
A soft sheet in the look's dim colour. Put one over each cluster the camera has left but can still see, and give
them all the same `t_out` (just before the final pull-back) so the board comes back. Light looks: 0.45-0.6.
```python
t_back = E(11) + 0.15
add(Shade.box(XR, 7500, 4100, 5200, L(8) + 0.25, t_back))
```

### Bars: vertical bars that grow on cue
`Bars(x, base_y, bars, height=2400, bar_w=720, pitch=1150, t_in=0, fmt="{:,.0f}", vmax=None, label_size=240, sub_size=165, value_size=380)`
One scale for all bars; the value rides on top and counts up. Per bar: `label, value, t` and optionally `sub,
rgb, highlight=True, dur, t_label, fmt, vsize, vrgb`. Negative values hang below the line in red.
`bars.bar_x(i)`, `bars.bar_top(i)` for pen marks and the camera.
```python
bars = add(Bars(XR, 9950, [
    dict(label="SAVINGS", sub="PAYS YOU", value=0.39, rgb=S.ink, t=L(7), dur=0.4),
    dict(label="MORTGAGE", sub="CHARGES", value=7.23, t=L(7) + 0.2),
    dict(label="CREDIT CARD", sub="CHARGES", value=22.36, t=W(7, "Twenty"), dur=1.1, highlight=True),
], height=3350, t_in=L(7) - 0.2, fmt="{:.2f}%"))
cam(W(7, "Twenty") + 0.9, bars.bar_x(2), bars.bar_top(2) + 900, 0.82)      # ride the tall bar up
```

### HBars: horizontal bars
`HBars(x, y, w, bars, t_in=0, bar_h=430, gap=230, label_size=290, value_size=None, fmt="{:,.0f}", vmax=None)`
`x` = centre, `y` = TOP of the block, `w` = a full-scale bar. Label above each bar; the value sits inside the
bar when it fits and after it when the bar is short. `hb.height()`, `hb.row_y(i)`.
```python
add(HBars(x, y, 3400, [
    dict(label="CLIENTS ASKED FOR", value=7.0, t=W(8, "seven"), dur=1.0, highlight=True, fmt="ABOUT ${:.0f} BILLION"),
    dict(label="CASH LEFT", value=0.25, t=W(9, "wasn't"), rgb=S.bad, fmt=lambda v: "ABOUT $200-300 MILLION"),
]))
```

### LineChart: lines that draw on
`LineChart(x, y, w, h, series, t_in=0, y_min=None, y_max=None, x_labels=(), y_labels=(), note=None, label_size=260, tick_size=170, width=26)`
`(x, y)` = centre of the plot. Per series: `values, t` and optionally `label` (written at the line's end),
`rgb, dur, width, glow=True, label_pos="above"|"below", xs`. All series share one y scale.
`y_labels=[(0, "0%")]` are written LEFT of the axis: keep the plot 400-500 px narrower than the cluster.
A schematic MUST carry `note=ILLUSTRATION` ("ILLUSTRATION, NOT REAL DATA"); `wave()` and `steady()` make the
made-up lines. Real data: pass the sourced values and put the source in a `Txt` under the chart.
```python
add(LineChart(x, y, 3450, 2500, [
    dict(values=[0.2 + 0.58 * v for v in wave(44, dip=(18, 24, 9))], t=L(12), label="THE STOCK MARKET"),
    dict(values=steady(44), t=W(12, "returns"), label="HIS REPORTED RETURNS", glow=True, width=34),
], t_in=L(12) - 0.2, y_min=0, y_max=1, note=ILLUSTRATION))
```

### Donut: share ring
`Donut(x, y, r, frac, t_in=0, t_arc=None, width=None, dur=1.0, rgb=None, rest=None)`
`frac` 0..1, or slices `[(frac, rgb, t_arc), ...]`. The number goes in the middle as a `Num`.
```python
add(Donut(x, y, 900, 0.69, L(9), W(9, "sixty") - 0.15))
add(Num(x + 30, y + 190, 640, 69, W(9, "sixty") - 0.1, dur=1.0, suffix="%", rgb=S.accent))
```

### SplitBar: part of a whole
`SplitBar(x, y, w, h, frac, t_in=0, t_part=None, t_rest=None, part_rgb=None, rest_rgb=None, part_dur=0.4, rest_dur=0.7, lift=70, outline=False)`
The part (from the left) pops up out of the bar at `t_part`; the rest fills at `t_rest`. `lift=0, outline=True,
part_dur=1.0, t_rest=None` makes it a progress bar ("$15.5 of $17.5 billion recovered").
`sb.part_x()`, `sb.rest_x()` for labels and pen marks.
```python
sb = add(SplitBar(x, y, 3400, 400, 0.054, L(8), W(8, "five") - 0.1, W(8, "every")))
add(Num(x - 1700, y + 800, 560, 5, W(8, "five"), dur=0.3, suffix="¢", align="left"))
add(PenMark("ellipse", sb.part_x(), y - 30, 560, 780, t_in=W(8, "five") + 0.25, width=20, rgb=S.bad))
```

### Node, Flow, Coins: money-flow diagrams
`Node(x, y, w, h, t_in=0, title="", sub="", rgb=None, kind="solid"|"tint"|"dashed", cross_t=None, cross_label=None)`
`Flow(pts, t_in=0, dur=0.7, width=60, rgb=None, coin_rgb=None, bend=0, tokens=True, dash=None, label=None, label_size=240, label_side=1)`
`Flow.link(a, b, t_in, gap=40, fa=0.5, fb=0.5, **flow_args)` joins the facing sides of two boxes (Nodes, Cards, Prints).
`Coins(x, y, n=5, t_in=0, r=160, gap=None, symbol="$")`
The stream draws on behind an arrowhead, then tokens keep moving while it is on screen. Let the WIDTH carry the
amount (a $723 stream 18 times as thick as a $39 one). `kind="dashed"` + `cross_t` = something promised that was
never there. `fa` / `fb` slide the ends along the sides so money can go down the left and come back up the right.
Leave 600-750 px between boxes on a Short (350-450 on a long) so the arrow and its label fit.
```python
you = add(Node(x, 4250, 3400, 1100, L(3), title="YOU DEPOSIT", sub="$10,000 IN SAVINGS"))
bank = add(Node(x, 7050, 3400, 1100, W(3, "bank"), title="THE BANK", kind="tint"))
add(Flow.link(you, bank, W(3, "deposit"), fa=0.15, fb=0.15, width=120, rgb=S.ink, coin_rgb=GOLD, label="$10,000"))
add(Flow.link(bank, you, W(3, "pays"), fa=0.85, fb=0.85, width=16, label="$39 A YEAR", label_side=-1, sound="slide"))
add(Coins(x, 3300, 5, L(3) - 0.1))
```

### Timeline: dated ticks that light up in order
`Timeline(x, y, length, events, t_in=0, vertical=False, size=300, sub_size=None, preview=True, side=1)`
Per event: `label, t` and optionally `sub, rgb, pos` (0..1 along the rail; default evenly spaced). A bright line
runs to the newest tick. `vertical=True` (labels beside the rail) is the one that fits a Short; on a horizontal
rail the labels share the length, so 3-4 short dates across 3300 px (longer ones shrink). `tl.event_xy(i)`.
```python
tl = add(Timeline(x - 1100, y, 3600, [
    dict(label="2000", sub="FIRST WARNING", t=W(5, "three")),
    dict(label="2001", sub="SECOND", t=W(5, "three") + 0.25),
    dict(label="2005", sub="THE 19-PAGE MEMO", t=W(5, "times"), rgb=S.bad),
], t_in=L(5), vertical=True, size=340))
```

### Versus: two big numbers side by side
`Versus(x, y, w, left, right, t_in=0, size=900, vs=None, divider=True)`
`y` = the numbers' baseline. Each side: `value, t` and optionally `label, sub, prefix, suffix, decimals, rgb,
dur, start, hit, spin_from, fmt`. Numbers shrink to fit their half. `v.left`, `v.right` are the two `Num`s.
```python
v = add(Versus(x, 2460, 3300,
               dict(value=39, prefix="$", label="YOU GET", t=-1.0),
               dict(value=723, prefix="$", label="THE BANK CAN EARN", rgb=S.good, t=W(2, "seven"), spin_from=-1.0, hit=0.5),
               t_in=-1.0, size=900))
add(PenMark("underline", v.left.x, 2560, 1150, 50, t_in=W(1, "thirty"), width=30, rgb=S.bad))
```

### Group
`Group([item, item, ...])`: several items added (and culled, and faded) as one. `Versus` is one.

---

## Helpers

### Cam, safe(), aim(), fit_zoom(): the safe box
`cam = Cam(film, "short" | "long")`, then `cam(t, x, y, zoom, rot=0, radius=None, strength=0.5, light=None, at=None, ax=None)`
puts world point `(x, y)` at 44 % across / 36 % down the frame (long: 50 % / 44 %) with the spotlight on it;
`light=(x, y)` aims the light elsewhere; `at=` / `ax=` move the hero for one key.
`cam.block(t, x, y, w, h, zoom=None)` centres a whole block in the safe box (and returns the zoom).
`cam.fit(w, h)` = that zoom; `cam.safe(x, y, zoom)` = the safe box around a hero point.
`safe(cam_x, cam_y, zoom, fmt)` -> `(left, top, right, bottom)` of the safe rectangle for a raw camera position:
Short = top 70 %, left 88 % of the frame; long = top 80 %. `aim(x, y, zoom, fmt)` is the inverse (hero -> camera).
```python
cam(L(3) + 0.3, x, y, 0.92, -0.3)                  # land on a hero
cam(W(3, "zero") + 0.6, x, y + 300, 0.97, 0.2, radius=2400)
z = cam.block(E(6) + 0.2, x, 7050, 3400, 6700)     # pull back: the whole diagram
l, t, r, b = safe(*film.cam_keys[-1][1:4])          # assert a label is inside: l < label_x < r, t < label_y < b
```

### hook(): the frame-0 opening
`hook(film, doc, question, x=0, y=0, w=3200, payoff=None, photo=None, kicker=None, source=None, cam=None, fmt="short", layout=None, grunge=False)`
Question in huge type (`|` breaks lines, last line in the accent), the photo, a kicker, the payoff number and a
source line, all on screen at t = 0; sets `film.fade_in = 0` (and `fade_out = 0.25` on a Short). `(x, y)` =
centre and TOP. `payoff` = `dict(value=..., prefix=...)` (a `Num`; add `t=W(...)` for question marks until
spoken), `dict(left={...}, right={...})` (a `Versus`), or a string. `fmt="long"` puts the photo left and the type
right. Returns `.top .bottom .cy .h .zoom .payoff .payoff_y .photo .question`.
```python
hk = hook(film, doc, "HOW DO BANKS|MAKE MONEY?", x=XL, y=-2700, w=3300, photo="P01",
          kicker="ON $10,000 IN SAVINGS, IN ONE YEAR",
          payoff=dict(left=dict(value=39, prefix="$", label="YOU GET"),
                      right=dict(value=723, prefix="$", label="THE BANK CAN EARN", rgb=S.good, t=W(2, "seven"), spin_from=-1.0)),
          source="AVERAGE U.S. SAVINGS RATE 0.39%  ·  FDIC, NOV 16, 2026", cam=cam)
cam(W(1, "thirty") + 0.45, XL, hk.payoff_y - 600, 0.9)      # then push in on the numbers
```

### end_card(): the composed final pull-back
`end_card(film, doc, text, board, t_move, t_in=None, sub=None, fmt="short", rgb=None, where="top", frac=0.05, keys=True, light=None)`
`board = (left, top, right, bottom)` of everything that should be in the last shot. Works out the zoom at which
the board plus a label fit the safe box, adds the camera keys (arrive at `t_move`, drift to the end) and sets the
label above the board, sized as a fraction of the FRAME (`frac`) so it reads however far back the camera is.
Lift every `Shade` by `t_move`. For a Short that loops, make the label the question again.
```python
end_card(film, doc, "HOW DO BANKS MAKE MONEY?", (XL - 1800, -2900, XR + 1800, 11000),
         t_move=E(12) + 0.15, sub="THE SPREAD", light=(XL, 1500))
```

### Timing + word_times.py: hits that land on the word
`doc.W(i, word)` spreads a line's pauses evenly over its letters, so a word next to a pause (or a slowly spoken
number) lands 0.15-0.6 s off. The Madoff pilot fixed 22 words by hand with an `ADJ` table. Now:
```bash
python3 films/_kit/word_times.py films/<id>      # after every `voice` build; a few seconds; writes audio/words.json
```
```python
T = Timing(doc, adj={(5, "three"): -0.1})        # adj is optional: seconds to add for (line, word[, nth])
L, E, W = T.L, T.E, T.W                          # W() now returns the heard time of the word
```
`word_times.py` finds the pauses inside each line from the sound, lines the heard words (faster-whisper) up with
the spoken text and stores a start per word. Checked against the pilot's 22 hand corrections: 0.05 s apart on
average, 0.2 s at worst. Without `words.json` `Timing` is plain `doc.W` (+ `adj`); a file older than
`timing.json` is ignored with a warning. `print(T.report())` lists estimate, heard and used time of every `W()`.

### Small ones
`fit(doc.res(), text, width, cap=None)` font size at which text is `width` wide. `put(c, res, text, x, y, size,
rgb, ...)` clean type with shadow, for your own items' `draw`. `frame(zoom, fmt)` what the frame shows.
`wave()`, `steady()` made-up series (illustrations only). `lum(rgb)`, `shade_of(rgb, k)`.

---

## Layout recipe: vertical Short (1080x1920)

Taken from 078 (two columns) and 077 (3 x 2 clusters).

1. **Geometry.** At zoom z the frame shows 3840/z x 6827/z world px; the safe box (top 70 %, left 88 %) is
   3380/z x 4780/z. At the working zoom of 0.9 that is 3755 x 5310.
2. **Clusters.** One per beat or pair of beats, 3300-3400 wide and at most 4600-5200 tall, stacked content
   (title line, hero, numbers, source). Column pitch 4400-5100, row pitch 6400-7000 (9800 if a cluster is two
   screens tall, as in 077). 6 to 9 clusters for 45 s.
3. **Camera.** `cam(t, x, y, zoom)` with the hero's own centre: the kit aims below and right of it so it sits
   44 % across, 36 % down. Land at zoom 0.82-0.95, 0.3 s after the hero appears; push to 1.0-1.5 for a detail;
   0.6 to show one whole diagram; a new key at least every 2.5 s, roll between -1 and +1 degrees.
   Snake through the board (down one column, up the next) so every move is a short whip to a neighbour.
4. **Caption band.** `CaptionBand(film)` always. Whatever is below the hero is hidden from 70 % down, so the next
   cluster in the column may start 2600 px below a hero point. What is ABOVE the hero is not hidden: put a
   `Shade` on a cluster when the camera moves on to the one under it, all with the same `t_out`.
5. **Frame 0.** `hook(...)` with the payoff already on screen; `meta.json` voice build gives 0.3 s lead.
6. **Ending.** `end_card(...)` over the whole board in the last 1.2-1.5 s (the Short loops: keep
   `film.fade_out = 0.25`, and never more than about 1.4 s of tail).
7. **Check.** Probe one still per line; nothing readable below the magenta 70 % line or right of 88 %.

## Layout recipe: 16:9 long film (1920x1080)

No long pilot exists yet; this is what worked in `films/_kit_demo_long` plus the engine's own guidance.

1. **Geometry.** At zoom 1 the frame is 3840 x 2160; subtitles take the bottom 20 %, so the safe box is
   3840 x 1728. There is no right-hand margin.
2. **Clusters.** 3400-3500 wide, 1600-1650 tall, laid out SIDE BY SIDE inside (chart left, number and labels
   right; photo left, type right), pitch 4600 x 2900. One row per section of the film; start a new row for each
   chapter so the section pull-back (zoom 0.2-0.25) shows one tidy strip.
3. **Type.** About half the Short sizes (table above). Charts: `Bars(height=800-1000, bar_w=330, pitch=540)`,
   `LineChart(w=2900, h=1150, label_size=130, tick_size=90, width=14)`, `Donut(r=520)`, `Timeline(size=230)`
   horizontal, `Versus(size=640)`.
4. **Camera.** `cam = Cam(film, "long")`; `cam.block(t, x, y, 3500, 1650)` frames a cluster in the safe box,
   `cam(...)` lands on one hero (50 % across, 44 % down). Push in to 1.5-1.9 for a document (`HiPrint`).
5. **Hook and ending.** `hook(..., fmt="long")` (photo left, type right); `end_card(..., fmt="long")` per
   section or once at the end. Keep the engine's default fades (0.9 s in is replaced by `hook`; 2.2 s out).
6. **Light looks** (`studio`, `paper`): `S = kit.use_look("studio")` and use `S.accent / S.good / S.bad`; gold
   and green FILLS (bars, tags, coins) may stay `GOLD` / `GREEN`, type may not. `Shade` strength 0.45-0.6.

## Testing and adding to the kit

```bash
tools/film_build.sh films/_kit_demo voice          # once per checkout (audio is not in git); then word_times.py
tools/film_build.sh films/_kit_demo probe 0,0.8,1.5,2.9,3.7,4.5,5.9,7.5,9.4,11.1,12.4,13.3,15,15.9,17.4,19.4,21.4
KIT_DEMO_LOOK=wall tools/film_build.sh films/_kit_demo probe 3.7,9.4,13.3      # the same board on another look
tools/film_build.sh films/_kit_demo_long voice && tools/film_build.sh films/_kit_demo_long probe 0,5.9,9.4,11.1,15.2,19.4
```

Adding an item: write it in your film first; when it works, move it to `kit.py` with (1) no film words or
numbers inside, (2) world units, `t_in` / `t_out`, `bounds()` (an item without bounds is drawn every frame),
`cues()` if it makes a sound, (3) colours from `self.st = _style(style)` so it follows the look, (4) one use in
both demo scenes and a section here. Probe the demos (night + one light look) before any film depends on it.
Changing an existing item's defaults re-styles every film that uses it: add an argument instead.

## What did not generalise (still per film)

- `PonziFlow` (077) as one item: it is a specific diagram. It is now `Node` + `Flow.link` + `Coins`, composed
  in the scene. Likewise `RunBars` -> `HBars`, `RecoveryBar` -> `SplitBar(lift=0, outline=True)`,
  `SmoothChart` -> `LineChart` + `wave()` / `steady()`.
- The pilots' hand-written `ADJ` numbers belong to their takes; `Timing` + `word_times.py` replace the method.
- Cluster coordinates and camera choreography: the recipes above give the grid, the film gives the story.

## Engine quirks worth knowing

- Photos are capped at 2200 px x render scale (about 770 px on a 1080-wide render): `HiPrint` for close-ups.
- `Counter` has no decimals and is always distressed: use `Num`.
- The camera looks at the frame centre; `film.shot()` puts the hero dead centre, which on a Short is under the
  captions' upper edge. Use `Cam`.
- `film.fade_out` defaults to 2.2 s (to black): right for a long film, wrong for a Short that loops.
- `doc.W` is a letter-share estimate (see Timing). It searches the SPOKEN text ("seven", not "7").
- Small type under a rolled camera can step by a pixel in 540-px probes; judge it at 1080 (a `final` frame).
- Whisper puts a word's START too early when a pause precedes it; only its word ENDS are steady
  (`word_times.py` relies on that).
- `film.add()` order does not matter; `z` does: text 70, tags 72, `Shade` 90, `CaptionBand` 95, end label 96.
