"""Penny to Billion film kit: shared items and helpers for cinematic-film scenes (films/<id>/scene.py).

Everything here was first written inside a pilot film (078 how banks make money, night look; 077 Madoff,
wall look) and then generalised: no film-specific words or numbers, colours as arguments, engine
conventions kept (world units = 4K px at zoom 1, t_in / t_out, bounds(), cues()).

Use it from a scene.py:

    import pathlib, sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))
    import kit
    from kit import GOLD, GREEN, Bars, Cam, Num, Txt

    def build_film(doc):
        film = Film(doc.duration, fps=30, look="night")
        kit.use_look("night")                      # default ink / muted / panel colours for every kit item
        cam = Cam(film, "short")                   # camera + spotlight that keeps heroes in the safe box
        ...

README.md (same folder) has one section per item with a usage example, sizes that read on a phone and
the layout recipes for a vertical Short and a 16:9 long film.
"""
from __future__ import annotations

import json
import math
import pathlib
import re
import sys
import types

import numpy as np
import skia

_SKILL = pathlib.Path(__file__).resolve().parents[2] / ".claude" / "skills" / "cinematic-film" / "scripts"
if str(_SKILL) not in sys.path:                    # render.py has already done this; this is for plain python
    sys.path.insert(0, str(_SKILL))
from engine import (SAMPLING, Item, PenMark, Print, clamp, draw_label, draw_text, ease_in_out,  # noqa: E402
                    ease_out_back, ease_out_cubic, paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ brand colours
GOLD = (245, 197, 66)            # money, the one accent
GREEN = (46, 204, 113)           # money coming in, growth
NAVY = (10, 22, 40)              # brand dark; ink on a gold or light block
RED = (240, 84, 76)              # losses, warnings (bright: reads on dark boards)
REDBAR = (176, 24, 20)           # the engine's name-bar red (evidence-wall tags)
PEN = (196, 34, 28)              # red pen that reads on dark cork
INK = (244, 246, 250)            # type on dark boards
MUTE = (158, 176, 204)           # secondary type on dark boards
PANEL = (17, 33, 60)             # card / node fill on dark boards
PANEL2 = (30, 52, 90)            # empty part of a bar or ring on dark boards
GOLD_DEEP = (168, 118, 8)        # gold that reads as TYPE on a light board
GREEN_DEEP = (20, 132, 70)       # green that reads as type on a light board
RED_DEEP = (190, 40, 34)
ILLUSTRATION = "ILLUSTRATION, NOT REAL DATA"

FW = 3840.0                                              # world px a frame shows left to right at zoom 1
FORMATS = {                                              # fh: world px top to bottom at zoom 1
    "short": dict(fh=3840.0 * 1920 / 1080, safe_w=0.88, safe_h=0.70, ax=0.44, at=0.36, radius=2300),
    "long": dict(fh=2160.0, safe_w=1.0, safe_h=0.80, ax=0.5, at=0.44, radius=1600),
}

# ------------------------------------------------------------------ looks: default colours of kit items
_DARK = dict(ink=INK, mute=MUTE, panel=PANEL, rail=PANEL2, accent=GOLD, good=GREEN, bad=RED, on_accent=NAVY,
             dim=(2, 3, 8), shadow=True, glow=1.0)
STYLES = {
    "night": dict(_DARK),
    "blueprint": dict(_DARK, mute=(170, 192, 226), panel=(8, 24, 52), rail=(40, 66, 112), dim=(4, 10, 24)),
    "charcoal": dict(_DARK, ink=(246, 243, 236), mute=(172, 170, 166), panel=(30, 30, 32), rail=(62, 62, 66), dim=(4, 4, 4)),
    "slate": dict(_DARK, ink=(246, 243, 236), mute=(170, 180, 190), panel=(24, 30, 36), rail=(56, 66, 76), dim=(4, 5, 6)),
    "wall": dict(_DARK, ink=(246, 243, 236), mute=(214, 204, 184), panel=(26, 20, 15), rail=(74, 60, 46), bad=PEN, dim=(6, 4, 3)),
    "paper": dict(ink=(34, 30, 26), mute=(104, 96, 88), panel=(250, 247, 240), rail=(186, 180, 170), accent=GOLD_DEEP,
                  good=GREEN_DEEP, bad=RED_DEEP, on_accent=(255, 252, 244), dim=(70, 64, 58), shadow=False, glow=0.0),
    "studio": dict(ink=(30, 32, 36), mute=(104, 106, 112), panel=(252, 252, 250), rail=(184, 184, 184), accent=GOLD_DEEP,
                   good=GREEN_DEEP, bad=RED_DEEP, on_accent=(255, 255, 255), dim=(96, 92, 88), shadow=False, glow=0.0),
}
_cur = dict(STYLES["night"])


def use_look(look):
    """Set the default colours of every kit item made after this call (call once, right after Film(...)).
    Any item still takes ink=, mute=, panel=, rail=, accent=, good=, bad=, shadow=, glow= to override."""
    if look not in STYLES:
        raise KeyError(f"no kit style for look {look!r}; have {sorted(STYLES)}")
    _cur.clear(); _cur.update(STYLES[look])
    return types.SimpleNamespace(**_cur)


def _style(over):
    bad = set(over) - set(_cur)
    if bad:
        raise TypeError(f"unknown argument(s) {sorted(bad)}; style arguments are {sorted(_cur)}")
    return types.SimpleNamespace(**{**_cur, **over})


def lum(rgb):
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]


def shade_of(rgb, k):
    """rgb scaled by k (k < 1 darker)."""
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


# ------------------------------------------------------------------ text helpers
def fit(res, text, width, font="cond", track=0.04, cap=None):
    """Font size at which `text` is `width` world px wide (cap = never larger than this)."""
    s = width / max(1e-6, text_width(res, text, 1000, font, track)) * 1000
    return min(s, cap) if cap else s


def put(c, res, text, x, y, size, rgb, a=1.0, font="cond", track=0.04, align="center", reveal=None, shadow=True, max_w=None):
    """Clean type with a soft drop shadow (shadow=False on light boards). y is the baseline. Returns the width."""
    if a <= 0 or not text:
        return 0.0
    if max_w:
        size = fit(res, text, max_w, font, track, cap=size)
    if shadow:
        draw_text(c, res, text, x + size * 0.012, y + size * 0.03, size, font, (0, 0, 0), 0.5 * a, track, align, reveal)
    return draw_text(c, res, text, x, y, size, font, rgb, a, track, align, reveal)


def _wear(c, res, x0, y, w, size):
    wp = skia.Paint(); wp.setBlendMode(skia.BlendMode.kDstOut)
    c.drawImageRect(res.wear(), skia.Rect.MakeXYWH(x0 - 20, y - size, w + 40, size * 1.15), SAMPLING, wp)


def _fmt(fmt, v):
    return fmt(v) if callable(fmt) else fmt.format(v)


def _glow_rect(c, rect, rgb, a, st, spread=40, blur=60, k=0.14):
    if st.glow > 0:
        c.drawRect(rect.makeOutset(spread, spread), paint(rgb, k * a * st.glow, blur=blur))


def _grad_bar(c, rect, rgb, a, vertical=True, radius=26.0):
    """A bar with a slight top-to-bottom (or left-to-right) falloff, rounded."""
    p0, p1 = (skia.Point(0, rect.top()), skia.Point(0, rect.bottom())) if vertical else \
             (skia.Point(rect.right(), 0), skia.Point(rect.left(), 0))
    g = skia.GradientShader.MakeLinear([p0, p1], [skia.Color(*[int(v) for v in rgb], int(255 * clamp(a))),
                                                  skia.Color(*shade_of(rgb, 0.66), int(255 * clamp(a)))])
    bp = skia.Paint(AntiAlias=True); bp.setShader(g)
    r = min(radius, rect.height() / 2, rect.width() / 2)
    c.drawRRect(skia.RRect.MakeRectXY(rect, r, r), bp)


# ------------------------------------------------------------------ type
class Txt(Item):
    """Clean type in world space (labels, captions, source lines): rises into place, optional type-on.
    y is the baseline. max_w shrinks the type so it never runs wider than that. grunge=True distresses
    it like the engine's BigText (wall look)."""
    z = 70

    def __init__(self, text, x, y, size, t_in=0.0, rgb=None, font="cond", align="center", track=0.04, type_on=0.0,
                 alpha=1.0, t_out=None, z=None, max_w=None, grunge=False, **style):
        super().__init__(t_in, t_out, z, False)
        self.st = _style(style)
        self.text, self.x, self.y, self.size, self.font = text, x, y, size, font
        self.rgb = rgb if rgb is not None else self.st.ink
        self.align, self.track, self.type_on, self.alpha, self.max_w, self.grunge = align, track, type_on, alpha, max_w, grunge

    def _size(self, res):
        return fit(res, self.text, self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), self.font, self.track)

    def bounds(self, res):
        w = self.width(res)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 150, self.y - self.size * 1.3, x0 + w + 150, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.22) * self.fade(t) * self.alpha
        if a <= 0:
            return
        size = self._size(res)
        reveal = len(self.text) * ramp(t, self.t_in, self.type_on) + 0.999 if self.type_on > 0 else None
        y = self.y + (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) * size * 0.22
        if self.grunge:
            c.saveLayerAlpha(None, 255)
        w = put(c, res, self.text, self.x, y, size, self.rgb, a, self.font, self.track, self.align, reveal, self.st.shadow)
        if self.grunge:
            x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
            _wear(c, res, x0, y, w, size); c.restore()


class Num(Item):
    """A number that rolls up to its value and pops as it lands: decimals, prefix, suffix, any alignment.
    The engine's Counter shows whole numbers only and is always distressed; this one is clean by default
    (grunge=True gives the Counter's worn face for the wall look).

    spin_from=t0  shows question marks from t0 until t_in (an open question the voice then answers;
                  never a wrong number on screen).
    start=        value the roll starts from.   hit=gain  adds an impact as it lands.
    caption=      a small line under the number.  fmt=callable(v) -> str  replaces the built-in format.
    max_w=        shrink so the final text is never wider than this."""
    z = 70

    def __init__(self, x, y, size, value, t_in=0.0, dur=0.8, decimals=0, prefix="", suffix="", rgb=None, align="center",
                 spin_from=None, spin_rgb=None, start=0.0, hit=None, caption=None, caption_rgb=None, fmt=None, font="cond",
                 grunge=False, pop=True, max_w=None, t_out=None, z=None, sfx=True, track=0.03, **style):
        super().__init__(t_in if spin_from is None else spin_from, t_out, z, sfx)
        self.st = _style(style)
        self.x, self.y, self.size, self.value, self.t_land, self.dur = x, y, size, value, t_in, dur
        self.decimals, self.prefix, self.suffix, self.align, self.font = decimals, prefix, suffix, align, font
        self.rgb = rgb if rgb is not None else self.st.ink
        self.spin_rgb = spin_rgb if spin_rgb is not None else self.st.mute
        self.start, self.hit, self.caption, self.fmt, self.track = start, hit, caption, fmt, track
        self.caption_rgb = caption_rgb if caption_rgb is not None else self.st.mute
        self.grunge, self.pop, self.max_w = grunge, pop, max_w

    def text(self, v):
        if self.fmt:
            return self.fmt(v)
        return f"{self.prefix}{v:,.{self.decimals}f}{self.suffix}"

    def _size(self, res):
        return fit(res, self.text(self.value), self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text(self.value), self._size(res), self.font, self.track)

    def bounds(self, res):
        w = self.width(res) * 1.3
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 200, self.y - self.size * 1.4, x0 + w + 200, self.y + self.size * 0.8)

    def cues(self):
        out = [("ticks", self.t_land, 0.55, {})] if self.dur >= 0.4 else []
        if self.hit:
            out.append(("impact", self.t_land, self.hit, {}))
        return out

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        size = self._size(res)
        if t < self.t_land:                                # still unknown: question marks that breathe
            txt = "".join("?" if ch.isdigit() else ch for ch in self.text(self.value))
            k = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = tuple(int(m + (g - m) * k) for m, g in zip(self.spin_rgb, self.st.accent))
            s = 1.0 + 0.03 * k
        else:
            u = ease_out_cubic(ramp(t, self.t_land, self.dur))
            txt = self.text(self.start + (self.value - self.start) * u)
            rgb = self.rgb
            s = 1 + 0.14 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.45))) if (self.pop and self.t_land > 0) else 1.0
        w = text_width(res, txt, size, self.font, self.track)
        cx = self.x if self.align == "center" else self.x - w / 2 if self.align == "right" else self.x + w / 2
        cy = self.y - size * 0.35
        c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        if self.grunge:
            c.saveLayerAlpha(None, 255)
        put(c, res, txt, cx, self.y, size, rgb, a, self.font, self.track, "center", None, self.st.shadow)
        if self.grunge:
            _wear(c, res, cx - w / 2, self.y, w, size); c.restore()
        c.restore()
        if self.caption:
            ca = ramp(t, self.t_land + self.dur * 0.6, 0.4) * self.fade(t)
            put(c, res, self.caption, cx, self.y + size * 0.42, size * 0.24, self.caption_rgb, 0.9 * ca, "cond", 0.1, "center",
                None, self.st.shadow, max_w=self.max_w)


class Tag(Item):
    """A label tag: a colour bar with condensed caps that wipes in (the engine's red name bar, free-standing
    and at any size). (x, y) is the TOP centre of the bar (align="left"/"right" anchors that end instead).
    The bar is about 1.25 x size tall. Red for names on the wall look; GOLD with the default dark ink for
    the brand looks (the ink is picked from the bar's brightness unless text_rgb is given)."""
    z = 72

    def __init__(self, text, x, y, size, t_in=0.0, rot=0.0, rgb=REDBAR, text_rgb=None, align="center", t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.align = text, x, y, size, rot, rgb, align
        self.text_rgb = text_rgb if text_rgb is not None else (NAVY if lum(rgb) > 140 else (250, 246, 238))

    def width(self, res):
        return text_width(res, self.text, self.size, "cond", 0.06) + self.size * 0.9

    def height(self):
        return self.size * 1.25

    def _cx(self, res):
        w = self.width(res)
        return self.x + (w / 2 if self.align == "left" else -w / 2 if self.align == "right" else 0)

    def bounds(self, res):
        cx, r = self._cx(res), self.width(res) / 2 + self.size
        return skia.Rect.MakeLTRB(cx - r, self.y - self.size - abs(self.rot) * 40, cx + r, self.y + self.size * 2.5 + abs(self.rot) * 40)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a > 0:
            draw_label(c, res, self.text, self._cx(res), self.y, a, size=self.size, rot=self.rot, reveal=ramp(t, self.t_in, 0.4),
                       rgb=self.rgb, text_rgb=self.text_rgb)


class HiPrint(Print):
    """A Print whose image is loaded at (up to) max_side px instead of the engine's cap. The engine caps
    photos at 2200 px x render scale, which is about 770 px for a 1080-wide Short: a document or clipping
    the camera pushes into goes soft. Use for the one or two prints that are read close up; ordinary
    photos should stay plain Prints (memory). Same arguments as Print, plus max_side."""

    def __init__(self, *a, max_side=2600, **k):
        super().__init__(*a, **k)
        self.max_side = max_side

    def draw(self, c, res, t):
        if self.key not in res.imgs:
            from PIL import Image
            path = res.prep / self.key if "." in self.key else res.prep / "photos" / f"{self.key}.jpg"
            if not path.exists():
                raise SystemExit(f"image {self.key!r} not found at {path}: run prep_assets.py")
            im = Image.open(path).convert("RGBA")
            if max(im.size) > self.max_side:
                im.thumbnail((self.max_side, self.max_side), Image.LANCZOS)
            arr = np.ascontiguousarray(np.asarray(im))
            res.imgs[self.key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
        super().draw(c, res, t)


# ------------------------------------------------------------------ keeping the frame clean
class CaptionBand(Item):
    """Keeps the caption band clean. Everything below `top` (a fraction of the frame height) is covered
    with the plain board again (the same world-anchored tiles, so it is the board, not a patch), with a
    short soft edge above it. Whatever old cluster the camera leaves below the hero can never sit behind
    the burned captions. Drawn before the spotlight, so the band is lit like the rest of the board.

        film.add(CaptionBand(film))             # vertical Short: captions sit at 79 % of the height
        film.add(CaptionBand(film, top=0.84))   # 16:9: only if something bright would sit under the subtitles

    t_out lifts the band (e.g. for a final pull-back that fills the whole frame)."""
    z = 95

    def __init__(self, film_or_board, top=0.70, soft=0.025, t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.board = getattr(film_or_board, "board", film_or_board)
        self.top, self.soft = top, soft

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y0, y1 = H * (self.top - self.soft), H * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, W, H)
        lp = skia.Paint(); lp.setAlphaf(a)
        c.saveLayer(band, lp)
        c.setMatrix(m)
        tile_image(c, res.image(self.board.texture, 1024), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Shade(Item):
    """Dims one region of the board: a soft sheet in the look's dim colour over an old cluster while the
    camera is elsewhere, lifted again (t_out) for the final pull-back. Corners are world px.
    Shade.box(cx, cy, w, h, ...) takes a centre and a size instead."""
    z = 90

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, strength=0.86, rgb=None, blur=110, **style):
        super().__init__(t_in, t_out, None, False)
        self.rect, self.strength, self.blur = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), strength, blur
        self.rgb = rgb if rgb is not None else _style(style).dim

    @classmethod
    def box(cls, cx, cy, w, h, t_in, t_out=None, **k):
        return cls(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, t_in, t_out, **k)

    def bounds(self, res):
        return self.rect.makeOutset(400, 400)

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, 0.6)) * self.fade(t)
        if a > 0:
            c.drawRect(self.rect, paint(self.rgb, self.strength * a, blur=self.blur))


# ------------------------------------------------------------------ charts
class Bars(Item):
    """Vertical bar chart: columns grow from one baseline, each on its own cue, with the value riding on
    top of its bar and counting up. One scale for all bars (so a small value really is a sliver).

    x = centre of the chart, base_y = the baseline, height = world px of the tallest bar.
    bars = [dict(label="SAVINGS", value=0.39, t=W(7, "zero"), ...), ...]   optional keys per bar:
        sub        a second, smaller line under the label        sub_rgb
        rgb        bar colour (default: the look's green)        vrgb   value colour (default: the bar's)
        highlight  True = accent colour, stronger glow, bigger value
        dur        seconds to grow (>= 0.9 adds ticks)           t_label  when its label appears
        fmt        its own value format                          vsize    its own value size
    fmt = "{:.2f}%" or a function v -> str.  vmax = value at full height (default: the largest value).
    Negative values hang below the baseline in the look's red.
    bar_x(i), bar_top(i) give world points for pen marks and the camera."""
    z = 20

    def __init__(self, x, base_y, bars, height=2400, bar_w=720, pitch=1150, t_in=0.0, fmt="{:,.0f}", vmax=None,
                 label_size=240, sub_size=165, value_size=380, baseline=True, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = _style(style)
        self.x, self.base, self.bars, self.h, self.bw, self.pitch, self.fmt = x, base_y, [dict(b) for b in bars], height, bar_w, pitch, fmt
        self.ls, self.ss, self.vs, self.baseline = label_size, sub_size, value_size, baseline
        vals = [b["value"] for b in self.bars]
        self.vmax = vmax or max(max(abs(v) for v in vals), 1e-9)
        self.k = height / self.vmax
        self.xs = [x + (i - (len(bars) - 1) / 2) * pitch for i in range(len(bars))]
        self.low = max(0.0, -min(vals)) * self.k                       # how far negative bars reach below the baseline

    def bar_x(self, i):
        return self.xs[i]

    def bar_top(self, i):
        return self.base - self.bars[i]["value"] * self.k

    def _rgb(self, b):
        if "rgb" in b:
            return b["rgb"]
        if b.get("highlight"):
            return self.st.accent
        return self.st.bad if b["value"] < 0 else self.st.good

    def bounds(self, res):
        half = self.pitch * len(self.bars) / 2 + 300
        return skia.Rect.MakeLTRB(self.x - half, self.base - self.h - self.vs * 1.6 - 200, self.x + half,
                                  self.base + self.low + self.vs * 1.4 + self.ls * 1.6 + self.ss * 1.6 + 300)

    def cues(self):
        out = []
        for b in self.bars:
            long = b.get("dur", 0.6) >= 0.9
            out.append(("whoosh" if long else "pop", b["t"], 0.5, {}))
            if long:
                out.append(("ticks", b["t"], 0.5, {}))
        return out

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        st = self.st
        half = self.pitch * len(self.bars) / 2
        if self.baseline:
            wipe = ease_out_cubic(ramp(t, self.t_in, 0.5))
            c.drawLine(self.x - half, self.base, self.x - half + 2 * half * wipe, self.base, paint(st.mute, 0.8 * a, stroke=14))
        ly = self.base + self.low + (self.vs * 1.15 if self.low else 0) + self.ls * 1.25
        for i, b in enumerate(self.bars):
            x = self.xs[i]; rgb = self._rgb(b)
            la = a * ramp(t, b.get("t_label", self.t_in + 0.1 * i), 0.3)
            put(c, res, b.get("label", ""), x, ly, self.ls, st.ink, la, "cond", 0.04, "center", None, st.shadow, max_w=self.pitch * 0.94)
            if b.get("sub"):
                put(c, res, b["sub"], x, ly + self.ss * 1.35, self.ss, b.get("sub_rgb", st.mute), la, "cond", 0.06, "center", None,
                    st.shadow, max_w=self.pitch * 0.94)
            u = ease_out_cubic(ramp(t, b["t"], b.get("dur", 0.6)))
            if u <= 0:
                continue
            v = b["value"]; hgt = max(10.0, abs(v) * self.k * u); neg = v < 0
            rect = skia.Rect.MakeLTRB(x - self.bw / 2, self.base + 7, x + self.bw / 2, self.base + hgt) if neg else \
                skia.Rect.MakeLTRB(x - self.bw / 2, self.base - hgt, x + self.bw / 2, self.base - 7)
            if rect.height() > 2:
                _glow_rect(c, rect, rgb, a, st, k=0.24 if b.get("highlight") else 0.14)
                _grad_bar(c, rect, rgb, a)
            txt = _fmt(b.get("fmt", self.fmt), v * u)
            vs = b.get("vsize", self.vs * (1.15 if b.get("highlight") else 1.0))
            vy = self.base + hgt + vs * 0.95 if neg else self.base - hgt - vs * 0.22
            put(c, res, txt, x, vy, vs, b.get("vrgb", rgb), a * ramp(t, b["t"], 0.2), "cond", 0.03, "center", None, st.shadow,
                max_w=self.pitch * 0.96)


class HBars(Item):
    """Horizontal bar chart: rows that grow left to right on their cues, the label above each bar and the
    value at the bar's end (inside the bar when it fits, after it when the bar is short). One scale.

    x = centre, y = TOP of the block, w = length of a full-scale bar.
    bars = [dict(label="CLIENTS ASKED FOR", value=7.0, t=...), ...]   optional keys per bar:
        rgb, highlight, dur, fmt (as Bars), sub (small line at the right end of the label line), t_label
    height() = the block's height; row_y(i) = the centre line of bar i."""
    z = 20

    def __init__(self, x, y, w, bars, t_in=0.0, bar_h=430, gap=230, label_size=290, value_size=None, fmt="{:,.0f}",
                 vmax=None, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = _style(style)
        self.x, self.y, self.w, self.bars, self.bh, self.gap, self.ls, self.fmt = x, y, w, [dict(b) for b in bars], bar_h, gap, label_size, fmt
        self.vs = value_size or bar_h * 0.74
        self.vmax = vmax or max(max(abs(b["value"]) for b in self.bars), 1e-9)
        self.row = label_size * 1.32 + bar_h + gap

    def height(self):
        return self.row * len(self.bars) - self.gap

    def row_y(self, i):
        return self.y + i * self.row + self.ls * 1.32 + self.bh / 2

    def _rgb(self, b):
        return b["rgb"] if "rgb" in b else self.st.accent if b.get("highlight") else self.st.good

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - 300, self.x + self.w / 2 + self.vs * 6, self.y + self.height() + 300)

    def cues(self):
        out = []
        for b in self.bars:
            long = b.get("dur", 0.7) >= 0.9
            out.append(("whoosh" if long else "pop", b["t"], 0.5, {}))
            if long:
                out.append(("ticks", b["t"], 0.5, {}))
        return out

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        st = self.st; x0 = self.x - self.w / 2
        for i, b in enumerate(self.bars):
            top = self.y + i * self.row
            rgb = self._rgb(b)
            la = a0 * ramp(t, b.get("t_label", b["t"] - 0.15), 0.25)
            if la <= 0:
                continue
            put(c, res, b.get("label", ""), x0, top + self.ls, self.ls, st.ink, la, "cond", 0.05, "left", None, st.shadow, max_w=self.w)
            if b.get("sub"):
                put(c, res, b["sub"], x0 + self.w, top + self.ls, self.ls * 0.66, st.mute, la, "cond", 0.05, "right", None, st.shadow)
            by = top + self.ls * 1.32
            u = ease_out_cubic(ramp(t, b["t"], b.get("dur", 0.7)))
            if u <= 0:
                continue
            full = self.w * abs(b["value"]) / self.vmax
            bw = max(12.0, full * u)
            rect = skia.Rect.MakeXYWH(x0, by, bw, self.bh)
            _glow_rect(c, rect, rgb, a0, st, k=0.24 if b.get("highlight") else 0.14)
            _grad_bar(c, rect, rgb, a0, vertical=False, radius=22)
            txt = _fmt(b.get("fmt", self.fmt), b["value"] * u)
            final = _fmt(b.get("fmt", self.fmt), b["value"])
            vs = fit(res, final, self.w * 0.9, "cond", 0.04, cap=self.vs)
            ty = by + self.bh / 2 + vs * 0.36
            if text_width(res, final, vs, "cond", 0.04) + self.bh * 0.5 <= full:          # inside the bar, dark or light ink by contrast
                ink = NAVY if lum(rgb) > 140 else (250, 248, 244)
                c.save(); c.clipRect(rect)
                draw_text(c, res, txt, x0 + bw - self.bh * 0.22, ty, vs, "cond", ink, a0, 0.04, "right")
                c.restore()
            else:
                put(c, res, txt, x0 + bw + self.bh * 0.22, ty, vs, st.ink, a0 * ramp(t, b["t"], 0.2), "cond", 0.04, "left", None, st.shadow)


def wave(n, seed=8, trend=0.55, noise=3.6, dip=None):
    """A jagged made-up series of n + 1 points in 0..1 for an ILLUSTRATION chart (never for real data).
    dip=(i0, i1, depth) adds one hard fall between those indices. Always show LineChart(note=ILLUSTRATION)."""
    rng = np.random.default_rng(seed)
    v = np.cumsum(np.concatenate([[0], rng.normal(trend, noise, n)]))
    if dip:
        i0, i1, depth = dip
        v[i0:i1] -= np.linspace(0, depth, i1 - i0); v[i1:] -= depth
    v = (v - v.min()) / max(1e-9, v.max() - v.min())
    return [float(x) for x in v]


def steady(n, lo=0.05, hi=0.95, ripple=0.006):
    """A line that only climbs, n + 1 points in 0..1 (the 'too smooth' line of an illustration chart)."""
    return [lo + (hi - lo) * i / n + ripple * math.sin(i * 1.3) for i in range(n + 1)]


class LineChart(Item):
    """Line chart that draws on: axes first, then each series on its own cue, with an optional label at
    the end of each line and an optional note under the plot (use note=ILLUSTRATION for any schematic).

    (x, y) = centre of the plot box, w x h its size.
    series = [dict(values=[...], t=W(5, "market"), label="THE STOCK MARKET", ...), ...]   optional keys:
        rgb      line colour (first series: ink; later ones: the accent)      width   stroke, world px
        dur      seconds to draw on                 glow   True = soft glow under the line (the hero line)
        label_pos  "above" | "below" the line's end (default: chosen so the labels do not collide)
        xs       its own x positions, 0..1 (default: evenly spaced)
    All series share one y scale: y_min / y_max (default: the data's range).
    x_labels = [(0.0, "2000"), (1.0, "2024")]  along the bottom;  y_labels = [(value, "0%"), ...] with grid lines,
    written LEFT of the axis (leave about 3 x tick_size of room there, or make the plot narrower).
    point(si, i) = world point of value i of series si (pen marks, camera)."""
    z = 14

    def __init__(self, x, y, w, h, series, t_in=0.0, y_min=None, y_max=None, x_labels=(), y_labels=(), note=None,
                 axes=True, label_size=260, tick_size=170, width=26, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = _style(style)
        self.x, self.y, self.w, self.h, self.series = x, y, w, h, [dict(s) for s in series]
        self.x_labels, self.y_labels, self.note, self.axes = list(x_labels), list(y_labels), note, axes
        self.ls, self.ts, self.wd = label_size, tick_size, width
        allv = [v for s in self.series for v in s["values"]]
        self.lo = min(allv) if y_min is None else y_min
        self.hi = max(allv) if y_max is None else y_max
        if self.hi <= self.lo:
            self.hi = self.lo + 1.0
        self.pad = 0.035 * w
        self.paths, self.ends = [], []
        for s in self.series:
            p = skia.Path(); n = len(s["values"])
            for i in range(n):
                (p.moveTo if i == 0 else p.lineTo)(*self._pt(s, i))
            self.paths.append(p); self.ends.append(self._pt(s, n - 1))
        order = sorted(range(len(self.series)), key=lambda i: self.ends[i][1])           # top to bottom on screen
        for rank, i in enumerate(order):
            self.series[i].setdefault("label_pos", "below" if (len(order) > 1 and rank == len(order) - 1) else "above")

    def _pt(self, s, i):
        n = len(s["values"])
        fx = s["xs"][i] if "xs" in s else (i / (n - 1) if n > 1 else 0.5)
        fy = (s["values"][i] - self.lo) / (self.hi - self.lo)
        return (self.x - self.w / 2 + self.pad + (self.w - 2 * self.pad) * fx,
                self.y + self.h / 2 - self.pad - (self.h - 2 * self.pad) * fy)

    def point(self, si, i):
        return self._pt(self.series[si], i)

    def y_of(self, value):
        return self.y + self.h / 2 - self.pad - (self.h - 2 * self.pad) * (value - self.lo) / (self.hi - self.lo)

    def _rgb(self, i):
        s = self.series[i]
        return s["rgb"] if "rgb" in s else (self.st.ink if i == 0 and len(self.series) > 1 else self.st.accent)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300 - self.ts * 6, self.y - self.h / 2 - self.ls * 1.6 - 200, self.x + self.w / 2 + 300,
                                  self.y + self.h / 2 + self.ts * 3.2 + 300)

    def cues(self):
        return [("pencil", s["t"], 0.5, {"dur": round(max(0.3, s.get("dur", 0.9)), 2)}) for s in self.series]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        st = self.st; w, h = self.w, self.h
        L, R, T, B = self.x - w / 2, self.x + w / 2, self.y - h / 2, self.y + h / 2
        ua = ease_out_cubic(ramp(t, self.t_in, 0.45))
        for v, txt in self.y_labels:
            gy = self.y_of(v)
            c.drawLine(L, gy, L + w * ua, gy, paint(st.rail, 0.7 * a, stroke=8))
            put(c, res, txt, L - self.ts * 0.4, gy + self.ts * 0.35, self.ts, st.mute, a * ua, "cond", 0.05, "right", None, st.shadow)
        if self.axes:
            ax = skia.Path(); ax.moveTo(L, T); ax.lineTo(L, B); ax.lineTo(R, B)
            c.drawPath(partial_path(ax, ua), paint(st.mute, 0.85 * a, stroke=16))
        for fx, txt in self.x_labels:
            px = L + self.pad + (w - 2 * self.pad) * fx
            put(c, res, txt, px, B + self.ts * 1.25, self.ts, st.mute, a * ua, "cond", 0.05,
                "left" if fx < 0.08 else "right" if fx > 0.92 else "center", None, st.shadow)
        for i, s in enumerate(self.series):
            dur = s.get("dur", 0.9)
            u = ease_in_out(ramp(t, s["t"], dur))
            if u <= 0:
                continue
            rgb = self._rgb(i); wd = s.get("width", self.wd)
            seg = partial_path(self.paths[i], u)
            if s.get("glow") and st.glow > 0:
                c.drawPath(seg, paint(rgb, 0.35 * a * st.glow, stroke=wd * 2.2, blur=wd))
            c.drawPath(seg, paint(rgb, a, stroke=wd))
            if u < 1:
                pm = skia.PathMeasure(self.paths[i], False); pos = pm.getPosTan(pm.getLength() * u)
                if pos:
                    c.drawCircle(pos[0].x(), pos[0].y(), wd * 1.3, paint(rgb, a))
            if s.get("label"):
                ex, ey = self.ends[i]
                la = a * ramp(t, s["t"] + dur * 0.55, 0.3)
                ly = ey - self.ls * 0.5 if s["label_pos"] == "above" else ey + self.ls * 1.15
                put(c, res, s["label"], R - 20, ly, self.ls, rgb, la, "cond", 0.05, "right", None, st.shadow, max_w=w * 0.9)
        if self.note:
            ny = B + (self.ts * 1.25 if self.x_labels else 0) + self.ts * 1.35
            put(c, res, self.note, R, ny, self.ts, st.mute, 0.8 * a, "cond", 0.06, "right", None, st.shadow, max_w=w)


class Donut(Item):
    """A share ring: the empty ring sweeps on at t_in, then the share sweeps on at t_arc (clockwise from
    12 o'clock). frac = 0..1, or several slices: [(frac, rgb, t_arc), ...] drawn one after another.
    Put the number in the middle with Num(x, y + 0.2 * r, 0.7 * r, ...). width defaults to 0.28 * r."""
    z = 20

    def __init__(self, x, y, r, frac, t_in=0.0, t_arc=None, width=None, dur=1.0, rgb=None, rest=None, t_out=None,
                 sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = _style(style)
        self.x, self.y, self.r, self.wd, self.dur = x, y, r, width or r * 0.28, dur
        self.rest = rest if rest is not None else self.st.rail
        t_arc = t_in + 0.3 if t_arc is None else t_arc
        if isinstance(frac, (int, float)):
            self.parts = [(float(frac), rgb if rgb is not None else self.st.accent, t_arc)]
        else:
            self.parts = [(float(p[0]), p[1], p[2] if len(p) > 2 else t_arc) for p in frac]

    def bounds(self, res):
        R = self.r + self.wd + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("whoosh", p[2], 0.4, {}) for p in self.parts]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        oval = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        tp = paint(self.rest, a, stroke=self.wd); tp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawArc(oval, -90, 360 * ease_out_cubic(ramp(t, self.t_in, 0.6)), False, tp)
        a0 = -90.0
        for frac, rgb, t_arc in self.parts:
            u = ease_in_out(ramp(t, t_arc, self.dur))
            if u > 0:
                sweep = 360 * frac * u
                if self.st.glow > 0:
                    gp = paint(rgb, 0.2 * a * self.st.glow, stroke=self.wd * 1.5, blur=50); gp.setStrokeCap(skia.Paint.kButt_Cap)
                    c.drawArc(oval, a0, sweep, False, gp)
                ap = paint(rgb, a, stroke=self.wd); ap.setStrokeCap(skia.Paint.kButt_Cap)
                c.drawArc(oval, a0, sweep, False, ap)
            a0 += 360 * frac


class SplitBar(Item):
    """Part of a whole as one bar. The empty track wipes on at t_in; the part (frac of the width, from the
    left) lights up at t_part; the rest fills at t_rest (None = the rest stays empty track).

    lift > 0 makes the part pop up out of the bar (a thin slice you want noticed); lift=0 and a longer
    part_dur makes it fill like a progress bar (outline=True draws a frame round the track for that).
    (x, y) = centre of the bar. part_x(), rest_x() = centres of the two pieces, for labels and pen marks."""
    z = 20

    def __init__(self, x, y, w, h, frac, t_in=0.0, t_part=None, t_rest=None, part_rgb=None, rest_rgb=None, part_dur=0.4,
                 rest_dur=0.7, lift=70, outline=False, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = _style(style)
        self.x, self.y, self.w, self.h, self.frac = x, y, w, h, clamp(frac)
        self.t_part, self.t_rest = t_in + 0.3 if t_part is None else t_part, t_rest
        self.part_rgb = part_rgb if part_rgb is not None else self.st.ink
        self.rest_rgb = rest_rgb if rest_rgb is not None else self.st.good
        self.part_dur, self.rest_dur, self.lift, self.outline = part_dur, rest_dur, lift, outline

    def part_x(self):
        return self.x - self.w / 2 + self.w * self.frac / 2

    def rest_x(self):
        return self.x + self.w * self.frac / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h - 300, self.x + self.w / 2 + 200, self.y + self.h + 300)

    def cues(self):
        out = [("pop" if self.part_dur < 0.9 else "ticks", self.t_part, 0.7, {})]
        if self.t_rest is not None:
            out.append(("whoosh", self.t_rest, 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        st = self.st
        x0, y0 = self.x - self.w / 2, self.y - self.h / 2
        wipe = ease_out_cubic(ramp(t, self.t_in, 0.5))
        track = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, self.w, self.h), min(30, self.h / 2), min(30, self.h / 2))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x0 - 20, y0 - 200, (self.w + 40) * wipe, self.h + 400))
        c.drawRRect(track, paint(st.rail, a))
        c.restore()
        sw = self.w * self.frac
        gap = 26 if self.lift else 0
        if self.t_rest is not None:
            ur = ease_in_out(ramp(t, self.t_rest, self.rest_dur))
            if ur > 0 and self.w - sw - gap > 1:
                rest = skia.Rect.MakeLTRB(x0 + sw + gap, y0, x0 + sw + gap + (self.w - sw - gap) * ur, y0 + self.h)
                _glow_rect(c, rest, self.rest_rgb, a, st, 30, 50)
                c.drawRRect(skia.RRect.MakeRectXY(rest, 22, 22), paint(self.rest_rgb, a))
        if self.lift:
            us = ease_out_back(ramp(t, self.t_part, self.part_dur), 1.6)
            if us > 0:
                up = self.lift * us
                sl = skia.Rect.MakeXYWH(x0, y0 - up, sw, self.h + up)
                _glow_rect(c, sl, self.part_rgb, a, st, 40, 45, 0.22)
                r = min(18, sw / 2)
                c.drawRRect(skia.RRect.MakeRectXY(sl, r, r), paint(self.part_rgb, a * clamp(us)))
        else:
            us = ease_out_cubic(ramp(t, self.t_part, self.part_dur))
            if us > 0:
                c.save(); c.clipRRect(track, skia.ClipOp.kIntersect, True)
                c.drawRect(skia.Rect.MakeXYWH(x0, y0, sw * us, self.h), paint(self.part_rgb, a))
                c.restore()
        if self.outline:
            c.drawRRect(track, paint(st.ink, 0.9 * a * wipe, stroke=14))


# ------------------------------------------------------------------ flow diagrams
class Node(Item):
    """A box in a flow diagram: a title in big condensed caps and an optional smaller line under it.
    kind = "solid" (panel fill, coloured frame), "tint" (see-through colour wash, coloured frame and type:
    the hero box) or "dashed" (a dashed outline: a promise, a plan, something that is not really there).
    cross_t = when it is crossed out with two pen strokes; cross_label = a Tag slapped under it then.
    (x, y) = centre. edge("top" | "bottom" | "left" | "right", f=0.5, out=0) = a point on that side
    (f = position along it, out = world px outside it): the ends of a Flow."""
    z = 14

    def __init__(self, x, y, w, h, t_in=0.0, title="", sub="", rgb=None, kind="solid", title_size=None, sub_size=None,
                 text_rgb=None, cross_t=None, cross_label=None, cross_rgb=None, radius=56, t_out=None, z=None, sfx=True, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = _style(style)
        self.x, self.y, self.w, self.h, self.title, self.sub, self.kind, self.radius = x, y, w, h, title, sub, kind, radius
        self.rgb = rgb if rgb is not None else self.st.accent
        self.text_rgb = text_rgb if text_rgb is not None else (self.rgb if kind == "tint" else self.st.ink)
        self.ts = title_size or h * (0.30 if sub else 0.36)
        self.ss = sub_size or self.ts * 0.6
        self.cross_t, self.cross_label = cross_t, cross_label
        self.cross_rgb = cross_rgb if cross_rgb is not None else self.st.bad

    def edge(self, side, f=0.5, out=0.0):
        x0, y0 = self.x - self.w / 2, self.y - self.h / 2
        return {"top": (x0 + self.w * f, y0 - out), "bottom": (x0 + self.w * f, y0 + self.h + out),
                "left": (x0 - out, y0 + self.h * f), "right": (x0 + self.w + out, y0 + self.h * f)}[side]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300,
                                  self.y + self.h / 2 + (700 if self.cross_label else 300))

    def cues(self):
        out = [("pencil", self.t_in, 0.4, {"dur": 0.4})] if self.kind == "dashed" else [("pop", self.t_in, 0.7, {})]
        if self.cross_t is not None:
            out.append(("snip", self.cross_t, 0.9, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        st = self.st; W, H = self.w, self.h
        ux = ramp(t, self.cross_t, 0.3) if self.cross_t is not None else 0.0
        ba = a * (1 - 0.5 * ux)                                   # a crossed-out box steps back
        u = ease_out_back(ramp(t, self.t_in, 0.4), 1.2)
        s = 0.93 + 0.07 * u
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), self.radius, self.radius)
        c.save(); c.translate(self.x, self.y)
        c.save(); c.scale(s, s)
        if self.kind == "dashed":
            sp = paint(self.rgb, 0.85 * ba, stroke=14); sp.setPathEffect(skia.DashPathEffect.Make([70, 50], 0))
            bp = skia.Path(); bp.addRRect(rr)
            c.drawPath(partial_path(bp, ease_out_cubic(ramp(t, self.t_in, 0.5))), sp)
        elif self.kind == "tint":
            c.drawRRect(rr, paint((0, 0, 0) if st.shadow else st.panel, 0.35 * ba))
            c.drawRRect(rr, paint(self.rgb, 0.2 * ba))
            c.drawRRect(rr, paint(self.rgb, ba, stroke=24))
        else:
            c.save(); c.translate(0, 26); c.drawRRect(rr, paint((0, 0, 0), 0.3 * ba, blur=40)); c.restore()
            c.drawRRect(rr, paint(st.panel, ba))
            c.drawRRect(rr, paint(self.rgb, ba, stroke=16))
        ty = self.ts * 0.36 - (self.ss * 0.62 if self.sub else 0)
        put(c, res, self.title, 0, ty, self.ts, self.text_rgb, ba, "cond", 0.05, "center", None, st.shadow, max_w=W * 0.86)
        if self.sub:
            put(c, res, self.sub, 0, ty + self.ss * 1.3, self.ss, st.mute if self.kind != "tint" else self.text_rgb,
                ba * ramp(t, self.t_in + 0.15, 0.3), "cond", 0.05, "center", None, st.shadow, max_w=W * 0.86)
        c.restore()
        if ux > 0:
            m = 60
            for i, (x0, y0, x1, y1) in enumerate(((-W / 2 - m, -H / 2 - m, W / 2 + m, H / 2 + m), (W / 2 + m, -H / 2 - m, -W / 2 - m, H / 2 + m))):
                uu = ease_out_cubic(ramp(t, self.cross_t + 0.1 * i, 0.14))
                if uu > 0:
                    c.drawLine(x0, y0, x0 + (x1 - x0) * uu, y0 + (y1 - y0) * uu, paint(self.cross_rgb, 0.95 * a, stroke=max(30, H * 0.045)))
            if self.cross_label:
                la = ramp(t, self.cross_t + 0.22, 0.15) * a
                if la > 0:
                    size = fit(res, self.cross_label, W * 0.9, "cond", 0.06, cap=self.ts * 0.8)
                    draw_label(c, res, self.cross_label, 0, H / 2 + 110, la, size=size, reveal=ramp(t, self.cross_t + 0.22, 0.35),
                               rgb=REDBAR if lum(self.cross_rgb) < 140 else self.cross_rgb)
        c.restore()


class Flow(Item):
    """Money (or anything) moving along a path: the stream draws on behind an arrowhead, then tokens keep
    travelling along it for as long as it is on screen. Its WIDTH can carry the amount (a $723 stream
    drawn 18 times as thick as a $39 one makes the diagram a small Sankey).

    pts = [(x, y), (x, y), ...]: two points make a straight arrow (bend=0.2 curves it), more make an
    elbow path with rounded corners. Flow.link(node_a, node_b, t_in, ...) picks the facing sides of two
    Nodes (or Cards / Prints: anything with x, y and a size).
    width = stream thickness (16 = a thin arrow, 120 = a pipe, 300 = a river); tokens=False for a plain
    arrow; dash=(70, 50) for a dashed one; label= a short text at the middle of the path: beside a vertical
    run (label_side=-1: on its left), above a horizontal one (shrunk to the path's length, so keep it short)."""
    z = 30

    def __init__(self, pts, t_in=0.0, dur=0.7, width=60, rgb=None, coin_rgb=None, t_out=None, bend=0.0, speed=1100,
                 head=None, tokens=True, dash=None, label=None, label_size=240, label_rgb=None, label_side=1, corner=260,
                 sfx=True, sound="whoosh", gain=0.35, z=None, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = _style(style)
        self.dur, self.wd, self.speed, self.sound, self.gain = dur, width, speed, sound, gain
        self.rgb = rgb if rgb is not None else self.st.good
        self.coin_rgb = coin_rgb or tuple(min(255, int(v * 0.45 + 255 * 0.55)) for v in self.rgb)
        self.head = head if head is not None else max(110.0, width * 0.95)
        self.tokens, self.dash, self.label, self.ls, self.lside = tokens, dash, label, label_size, label_side
        self.lrgb = label_rgb if label_rgb is not None else self.rgb
        pts = [tuple(p) for p in pts]
        p = skia.Path(); p.moveTo(*pts[0])
        if len(pts) == 2 and bend:
            (x0, y0), (x1, y1) = pts
            d = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / d, (x1 - x0) / d
            p.quadTo((x0 + x1) / 2 + nx * d * bend, (y0 + y1) / 2 + ny * d * bend, x1, y1)
        else:
            for i in range(1, len(pts) - 1):
                p.arcTo(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], corner)
            p.lineTo(*pts[-1])
        self.p = p
        self.pm = skia.PathMeasure(p, False)
        self.len = self.pm.getLength()
        self.box = p.getBounds().makeOutset(width + 200 + (label_size * 6 if label else 0), width + 200 + (label_size if label else 0))

    @classmethod
    def link(cls, a, b, t_in=0.0, gap=40, fa=0.5, fb=0.5, **k):
        """A Flow from box a to box b, leaving and entering by the sides that face each other.
        fa / fb = where along those sides (0..1), so two flows between the same boxes can run side by side."""
        def box(n):
            if hasattr(n, "edge"):
                return n.x, n.y, n.w, n.h
            return n.x, n.y, n.w, getattr(n, "h", n.w)
        ax, ay, aw, ah = box(a); bx, by, bw, bh = box(b)
        if abs(by - ay) * max(aw, bw) >= abs(bx - ax) * max(ah, bh):               # mostly above / below each other
            sy = 1 if by > ay else -1
            p0 = (ax - aw / 2 + aw * fa, ay + sy * (ah / 2 + gap)); p1 = (bx - bw / 2 + bw * fb, by - sy * (bh / 2 + gap))
            pts = [p0, p1] if abs(p0[0] - p1[0]) < 1 else [p0, (p0[0], (p0[1] + p1[1]) / 2), (p1[0], (p0[1] + p1[1]) / 2), p1]
        else:
            sx = 1 if bx > ax else -1
            p0 = (ax + sx * (aw / 2 + gap), ay - ah / 2 + ah * fa); p1 = (bx - sx * (bw / 2 + gap), by - bh / 2 + bh * fb)
            pts = [p0, p1] if abs(p0[1] - p1[1]) < 1 else [p0, ((p0[0] + p1[0]) / 2, p0[1]), ((p0[0] + p1[0]) / 2, p1[1]), p1]
        return cls(pts, t_in, **k)

    def at(self, f):
        """World point at fraction f of the path (for labels and the camera)."""
        pos = self.pm.getPosTan(self.len * clamp(f))
        return (pos[0].x(), pos[0].y()) if pos else (0.0, 0.0)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [(self.sound, self.t_in, self.gain, {})]

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        st = self.st
        tip = self.len * u
        body = skia.Path()
        self.pm.getSegment(0, max(1.0, tip - self.head * 0.55), body, True)
        if st.glow > 0:
            c.drawPath(body, paint(self.rgb, 0.16 * a * st.glow, stroke=self.wd * 1.9 + 30, blur=self.wd * 0.5 + 14))
        bp = paint(self.rgb, 0.95 * a, stroke=self.wd); bp.setStrokeCap(skia.Paint.kButt_Cap)
        if self.dash:
            bp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(body, bp)
        if self.tokens:
            gap = max(self.wd * 2.2, 240.0)
            d = ((t - self.t_in) * self.speed) % gap
            r = max(self.wd * 0.2, 20.0) if self.wd >= 60 else max(self.wd * 1.3, 24.0)
            while d < tip - self.head * 0.8:
                pos = self.pm.getPosTan(d)
                if pos:
                    edge = clamp(min(d, tip - self.head * 0.8 - d) / 120.0)
                    c.drawCircle(pos[0].x(), pos[0].y(), r, paint(self.coin_rgb, 0.95 * a * edge))
                d += gap
        pos = self.pm.getPosTan(clamp(tip, 0.5, self.len))                       # the arrowhead rides the tip
        if pos:
            (px, py), (tx, ty) = (pos[0].x(), pos[0].y()), (pos[1].x(), pos[1].y())
            hd = self.head
            bx, by = px - tx * hd * 0.75, py - ty * hd * 0.75
            tri = skia.Path(); tri.moveTo(px + tx * hd * 0.25, py + ty * hd * 0.25)
            tri.lineTo(bx - ty * hd * 0.62, by + tx * hd * 0.62); tri.lineTo(bx + ty * hd * 0.62, by - tx * hd * 0.62); tri.close()
            c.drawPath(tri, paint(self.rgb, a))
        if self.label:
            mid = self.pm.getPosTan(self.len * 0.5)
            if mid:
                (mx, my), (tx, ty) = (mid[0].x(), mid[0].y()), (mid[1].x(), mid[1].y())
                la = a * ramp(t, self.t_in + self.dur * 0.5, 0.3)
                off = self.wd / 2 + self.ls * 0.35
                if abs(ty) > abs(tx):                                             # vertical run: text beside it
                    put(c, res, self.label, mx + self.lside * off, my + self.ls * 0.35, self.ls, self.lrgb, la, "cond", 0.04,
                        "left" if self.lside > 0 else "right", None, st.shadow)
                else:                                                             # horizontal run: text above (or below)
                    put(c, res, self.label, mx, my - off if self.lside > 0 else my + off + self.ls * 0.7, self.ls, self.lrgb, la,
                        "cond", 0.04, "center", None, st.shadow, max_w=max(self.len - self.head * 0.5, self.ls * 2))


class Coins(Item):
    """A row of coins that pop in one after another (money arriving, money paid out). (x, y) = centre of
    the row; gap = centre-to-centre distance. coin_x(i) gives each coin's x."""
    z = 16

    def __init__(self, x, y, n=5, t_in=0.0, r=160, gap=None, symbol="$", rgb=GOLD, ink=NAVY, stagger=0.06, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.n, self.r, self.gap, self.symbol, self.rgb, self.ink, self.stagger = x, y, n, r, gap or r * 2.5, symbol, rgb, ink, stagger

    def coin_x(self, i):
        return self.x + (i - (self.n - 1) / 2) * self.gap

    def bounds(self, res):
        half = self.gap * self.n / 2 + self.r + 100
        return skia.Rect.MakeLTRB(self.x - half, self.y - self.r * 1.6, self.x + half, self.y + self.r * 1.6)

    def cues(self):
        return [("shimmer", self.t_in, 0.45, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i in range(self.n):
            u = ramp(t, self.t_in + self.stagger * i, 0.25)
            if u <= 0:
                continue
            x = self.coin_x(i); r = self.r * ease_out_back(u)
            c.drawCircle(x + r * 0.05, self.y + r * 0.1, r, paint((0, 0, 0), 0.45 * a, blur=r * 0.09))
            c.drawCircle(x, self.y, r, paint(self.rgb, a))
            c.drawCircle(x, self.y, r * 0.8, paint(shade_of(self.rgb, 0.62), 0.55 * a, stroke=r * 0.06))
            if self.symbol:
                draw_text(c, res, self.symbol, x, self.y + r * 0.49, r * 1.44, "cond", self.ink, a * u, 0.0, "center")


# ------------------------------------------------------------------ time and comparison
class Timeline(Item):
    """A timeline strip: a rail with dated ticks that light up in order, each on its cue, while a bright
    line runs along the rail to the newest one.

    (x, y) = centre of the rail; length = its length. vertical=True runs it top to bottom with the
    labels on the right (side=-1: on the left), which is what fits a vertical Short.
    events = [dict(label="2000", t=W(5, "two thousand"), sub="FIRST WARNING"), ...]   optional keys:
        rgb (lit colour, default the accent), pos (0..1 along the rail, default evenly spaced)
    preview=True shows the ticks not yet reached as dim outlines from t_in; False hides them until their cue.
    size = the date type; sub_size the line under it.  event_xy(i) = world point of tick i."""
    z = 20

    def __init__(self, x, y, length, events, t_in=0.0, vertical=False, size=300, sub_size=None, preview=True, side=1,
                 rail_w=18, t_out=None, sfx=True, **style):
        super().__init__(t_in, t_out, None, sfx)
        self.st = _style(style)
        self.x, self.y, self.len, self.events, self.vertical = x, y, length, [dict(e) for e in events], vertical
        self.size, self.ss, self.preview, self.side, self.rw = size, sub_size or size * 0.56, preview, side, rail_w
        n = len(self.events)
        for i, e in enumerate(self.events):
            e.setdefault("pos", (i + 0.5) / n)
        self.step = length / n

    def event_xy(self, i):
        f = self.events[i]["pos"] - 0.5
        return (self.x, self.y + self.len * f) if self.vertical else (self.x + self.len * f, self.y)

    def bounds(self, res):
        s = self.size
        if self.vertical:
            return skia.Rect.MakeLTRB(self.x - s * 9, self.y - self.len / 2 - s * 2, self.x + s * 9, self.y + self.len / 2 + s * 2)
        return skia.Rect.MakeLTRB(self.x - self.len / 2 - s * 3, self.y - s * 2.2, self.x + self.len / 2 + s * 3, self.y + s * 2.6)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] + [("tick", e["t"], 0.7, {}) for e in self.events]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        st = self.st; s = self.size
        wipe = ease_out_cubic(ramp(t, self.t_in, 0.5))
        prog = 0.0
        for e in sorted(self.events, key=lambda e: e["t"]):
            prog += (e["pos"] - prog) * ease_in_out(ramp(t, e["t"] - 0.3, 0.35))
        h = self.len / 2

        def pt(f):                                              # f = 0..1 along the rail
            return (self.x, self.y - h + self.len * f) if self.vertical else (self.x - h + self.len * f, self.y)
        c.drawLine(*pt(0), *pt(wipe), paint(st.rail, a, stroke=self.rw))
        if prog > 0:
            lit = self.events[0].get("rgb", st.accent)
            if st.glow > 0:
                c.drawLine(*pt(0), *pt(prog), paint(lit, 0.2 * a * st.glow, stroke=self.rw * 3, blur=30))
            c.drawLine(*pt(0), *pt(prog), paint(lit, a, stroke=self.rw))
        r = s * 0.17
        for i, e in enumerate(self.events):
            px, py = self.event_xy(i)
            rgb = e.get("rgb", st.accent)
            u = ramp(t, e["t"], 0.3)
            pa = a * ramp(t, self.t_in + 0.08 * i, 0.3) * (1.0 if self.preview else 0.0)
            if u <= 0 and pa > 0:                                # not reached yet: a dim outline and a dim date
                c.drawCircle(px, py, r, paint(st.panel if st.shadow else st.rail, pa))
                c.drawCircle(px, py, r, paint(st.rail, pa, stroke=self.rw * 0.7))
            if u > 0:
                k = ease_out_back(u, 2.0)
                if st.glow > 0:
                    c.drawCircle(px, py, r * 2.4, paint(rgb, 0.22 * a * st.glow, blur=r))
                c.drawCircle(px, py, r * 1.25 * k, paint(rgb, a))
                c.drawCircle(px, py, r * 0.5 * k, paint(st.on_accent, a))
            la = a * u if u > 0 else pa * 0.5
            if la <= 0:
                continue
            lrgb = st.ink if u > 0 else st.mute
            if self.vertical:
                al = "left" if self.side > 0 else "right"; lx = px + self.side * s * 0.55
                put(c, res, e.get("label", ""), lx, py + s * 0.34, s, rgb if u > 0 else lrgb, la, "cond", 0.04, al, None, st.shadow)
                if e.get("sub"):
                    put(c, res, e["sub"], lx, py + s * 0.34 + self.ss * 1.25, self.ss, lrgb, la, "cond", 0.05, al, None, st.shadow)
            else:
                mw = self.step * 0.92
                put(c, res, e.get("label", ""), px, py - s * 0.5, s, rgb if u > 0 else lrgb, la, "cond", 0.04, "center", None, st.shadow, max_w=mw)
                if e.get("sub"):
                    put(c, res, e["sub"], px, py + s * 0.45 + self.ss, self.ss, lrgb, la, "cond", 0.05, "center", None, st.shadow, max_w=mw)


class Group(Item):
    """Several items that behave as one (added with one film.add). Children draw in the order given."""

    def __init__(self, children, z=None, sfx=True):
        children = list(children)
        outs = [ch.t_out for ch in children]
        super().__init__(min(ch.t_in for ch in children), None if any(o is None for o in outs) else max(outs), z, sfx)
        self.children = children
        if z is None:
            self.z = max(ch.z for ch in children)

    def visible(self, t):
        return any(ch.visible(t) for ch in self.children)

    def bounds(self, res):
        b = None
        for ch in self.children:
            r = ch.bounds(res)
            if r is None:
                return None
            b = r if b is None else skia.Rect.MakeLTRB(min(b.left(), r.left()), min(b.top(), r.top()), max(b.right(), r.right()), max(b.bottom(), r.bottom()))
        return b

    def cues(self):
        return [cu for ch in self.children if ch.sfx for cu in ch.cues()]

    def shakes(self):
        return [sh for ch in self.children for sh in ch.shakes()]

    def draw(self, c, res, t):
        for ch in self.children:
            if ch.visible(t):
                ch.draw(c, res, t)


class Versus(Group):
    """Two big numbers side by side, each with a small label above (and an optional line under it), split
    by a thin divider or a "VS". The numbers shrink to fit their half, so nothing overflows.

    (x, y) = centre and the numbers' BASELINE; w = total width.
    left / right = dict(value=39, t=..., label="YOU GET", prefix="$", ...)   optional keys:
        suffix, decimals, rgb, dur, start, hit, sub, spin_from (question marks until t), fmt
    t = when that number lands (t <= 0: already there at frame 0). vs="VS" puts the word between them.
    .left / .right are the two Num items (for pen marks: num.x, num.y)."""

    def __init__(self, x, y, w, left, right, t_in=0.0, size=900, label_size=None, sub_size=None, vs=None, divider=True,
                 t_out=None, sfx=True, **style):
        st = _style(style)
        self.x, self.y, self.w, self.size = x, y, w, size
        ls = label_size or size * 0.24
        ss = sub_size or size * 0.17
        kids = []
        self.nums = []
        g = size * (0.5 if vs else 0.16)                        # the gutter between the two halves
        hw = (w - g) / 2
        for sgn, d in ((-1, left), (1, right)):
            d = dict(d); cx = x + sgn * (g + hw) / 2
            t = d.pop("t", t_in); label = d.pop("label", None); sub = d.pop("sub", None)
            lt = d.pop("t_label", min(t_in, t) if d.get("spin_from") is None else d["spin_from"])
            num = Num(cx, y, size, d.pop("value"), t, max_w=hw * 0.96, t_out=t_out, sfx=sfx, **{"dur": 0.6, **d}, **style)
            self.nums.append(num); kids.append(num)
            if label:
                kids.append(Txt(label, cx, y - size * 0.95, ls, lt, rgb=st.mute, track=0.07, max_w=hw, t_out=t_out, **style))
            if sub:
                kids.append(Txt(sub, cx, y + size * 0.20 + ss, ss, t + 0.2 if t > 0 else lt, rgb=st.mute, track=0.06, max_w=hw, t_out=t_out, **style))
        self.left, self.right = self.nums
        if vs:
            kids.append(Txt(vs, x, y - size * 0.27, size * 0.2, t_in, rgb=st.mute, track=0.08, t_out=t_out, **style))
        elif divider:
            kids.append(_Rule(x, y - size * 0.86, x, y + size * 0.08, t_in, st.rail, 10, t_out))
        super().__init__(kids, sfx=sfx)


class _Rule(Item):
    z = 18

    def __init__(self, x0, y0, x1, y1, t_in, rgb, width=10, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.p, self.rgb, self.wd = (x0, y0, x1, y1), rgb, width

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 100, min(y0, y1) - 100, max(x0, x1) + 100, max(y0, y1) + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a > 0:
            x0, y0, x1, y1 = self.p; u = ease_out_cubic(ramp(t, self.t_in, 0.4))
            c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, paint(self.rgb, a, stroke=self.wd))


# ------------------------------------------------------------------ camera: the safe box
def frame(zoom, fmt="short"):
    """(width, height) in world px of what the frame shows at this zoom."""
    return FW / zoom, FORMATS[fmt]["fh"] / zoom


def safe(cam_x, cam_y, zoom, fmt="short"):
    """The safe rectangle (left, top, right, bottom, world px) for a camera at (cam_x, cam_y, zoom): the
    part of the frame no caption or platform button covers. Short: the top 70 % and the left 88 %
    (captions sit at 72-86 % of the height, YouTube's buttons on the right 12 % and the bottom 18 %).
    Long: the top 80 %, full width. Everything that must be read has to sit inside it."""
    F = FORMATS[fmt]; fw, fh = FW / zoom, F["fh"] / zoom
    left, top = cam_x - fw / 2, cam_y - fh / 2
    return left, top, left + fw * F["safe_w"], top + fh * F["safe_h"]


def aim(x, y, zoom, fmt="short", at=None, ax=None):
    """Camera position that puts world point (x, y) at fraction (ax, at) of the frame (defaults: the
    middle of the safe box, a little above its centre for a Short). The engine's camera looks at the
    frame CENTRE, so a hero is brought into the top 70 % by aiming below (and a little right of) it."""
    F = FORMATS[fmt]
    ax = F["ax"] if ax is None else ax; at = F["at"] if at is None else at
    return x + (0.5 - ax) * FW / zoom, y + (0.5 - at) * F["fh"] / zoom


def fit_zoom(w, h, fmt="short", margin=0.94):
    """The zoom at which a block w x h world px just fills the safe box (times margin)."""
    F = FORMATS[fmt]
    return margin * min(F["safe_w"] * FW / max(w, 1), F["safe_h"] * F["fh"] / max(h, 1))


class Cam:
    """Camera + spotlight keys that keep the hero inside the safe box (both pilots wrote this as look()).

        cam = Cam(film, "short")
        cam(t, x, y, zoom, rot=0.0, radius=None, strength=0.5, light=None, at=None, ax=None)

    puts world point (x, y) at fraction (ax, at) of the frame at time t and the spotlight on it
    (light=(x, y) puts the light somewhere else). Short default: 44 % across, 36 % down. Long: 50 %, 44 %.
    cam.fit(w, h) = zoom for a block; cam.safe(x, y, zoom) = the safe box when the hero point is (x, y)."""

    def __init__(self, film, fmt="short", at=None, ax=None):
        F = FORMATS[fmt]
        self.film, self.fmt, self.F = film, fmt, F
        self.at = F["at"] if at is None else at
        self.ax = F["ax"] if ax is None else ax

    def pos(self, x, y, zoom, at=None, ax=None):
        return aim(x, y, zoom, self.fmt, self.at if at is None else at, self.ax if ax is None else ax)

    def __call__(self, t, x, y, zoom, rot=0.0, radius=None, strength=0.5, light=None, at=None, ax=None):
        cx, cy = self.pos(x, y, zoom, at, ax)
        self.film.cam(t, cx, cy, zoom, rot)
        lx, ly = light or (x, y)
        self.film.focus(t, lx, ly, radius or self.F["radius"] / zoom, strength)
        return cx, cy

    def fit(self, w, h, margin=0.94):
        return fit_zoom(w, h, self.fmt, margin)

    def safe(self, x, y, zoom, at=None, ax=None):
        return safe(*self.pos(x, y, zoom, at, ax), zoom, self.fmt)

    def block(self, t, x, y, w, h, rot=0.0, margin=0.94, strength=0.4, zoom=None):
        """Frame a whole block (centre x, y; size w x h) inside the safe box. Returns the zoom used."""
        F = self.F
        z = zoom or self.fit(w, h, margin)
        self(t, x, y, z, rot, radius=max(w, h) * 0.75, strength=strength, at=F["safe_h"] / 2, ax=F["safe_w"] / 2)
        return z


# ------------------------------------------------------------------ the standard opening and ending
def hook(film, doc, question, x=0.0, y=0.0, w=3200, payoff=None, photo=None, kicker=None, source=None, accent=None,
         fmt="short", cam=None, underline=True, photo_w=None, photo_max_h=None, rot=-0.8, grunge=False, layout=None, **style):
    """The standard frame-0 opening of a Short: the question in huge type, the key photo, the payoff number,
    all ALREADY on screen at t = 0 (55.7 % of our Shorts viewers leave in the first second or two; nothing
    may 'arrive' before there is something to look at). Also sets film.fade_in = 0 (and fade_out 0.25).

    question  "HOW DO BANKS|MAKE MONEY?" (| = line break) or a list of lines; the last line takes the accent.
    photo     a photos.json id ("P01"): a clean print under the question.
    kicker    one small line above the payoff ("ON $10,000 IN SAVINGS, IN ONE YEAR").
    payoff    the number that pays the question off, one of:
                dict(value=39, prefix="$", ...)                  one Num, already landed at frame 0
                dict(value=723, prefix="$", t=W(2, "seven"))     question marks until the voice says it
                dict(left=dict(...), right=dict(...))            a Versus (labels, t per side)
                "ONE BIG LIE"                                    plain words in huge type
    source    the small source line under the payoff.
    (x, y) = centre and TOP of the block, w = its width (3000-3300 fills a vertical frame at zoom 0.8).
    cam       a Cam: adds the t = 0 key that frames the whole block in the safe box.
    layout    "stack" (default for a Short: question, photo, kicker, payoff, source top to bottom) or
              "side" (default for fmt="long": the photo on the left, the type stacked on the right).

    Returns a namespace: items, x, top, bottom, cy, h, zoom (the zoom that frames the block), question
    (Txt items), photo, payoff (the Num / Versus / Txt), payoff_y, and y positions of each part."""
    st = _style(style)
    res = doc.res()
    acc = accent if accent is not None else st.accent
    lines = [s.strip() for s in question.split("|")] if isinstance(question, str) else list(question)
    out = types.SimpleNamespace(items=[], x=x, top=y, question=[], photo=None, payoff=None, kicker=None, source=None, payoff_y=None)
    add = lambda it: (out.items.append(film.add(it)), it)[1]   # noqa: E731
    side = (layout or ("stack" if fmt == "short" else "side")) == "side" and photo is not None
    full_w, full_x = w, x
    if side:                                                    # the type column is the right 54 % of the block
        w = full_w * 0.54; x = full_x + full_w / 2 - w / 2
    qs = min(fit(res, ln, w, "cond", 0.04, cap=w * 0.23) for ln in lines)
    cur = y
    for i, ln in enumerate(lines):
        cur += qs * (0.80 if i == 0 else 1.0)
        out.question.append(add(Txt(ln, x, cur, qs, -2.0, rgb=acc if (i == len(lines) - 1 and len(lines) > 1) else st.ink,
                                    grunge=grunge, **style)))
    if underline:
        add(PenMark("underline", x, cur + qs * 0.15, text_width(res, lines[-1], qs, "cond", 0.04) * 1.02, qs * 0.05, t_in=0.08, dur=0.55,
                    width=max(20, qs * 0.038), seed=2, rgb=acc))
    cur += qs * 0.32
    if photo and not side:
        pw = photo_w or w
        m = doc.meta.get(photo)
        if m is None:
            raise SystemExit(f"hook(): photo {photo!r} is not in assets/prep/photos/meta.json (photos.json + prep_assets.py)")
        ph = pw * m["h"] / m["w"]
        cap = photo_max_h or w * 0.62
        if ph > cap:
            pw, ph = pw * cap / ph, cap
        out.photo = add(Print(photo, x, cur + ph / 2 + 40, pw, rot=rot, t_in=-1.0, pin=False, border=0.02, sfx=False))
        cur += ph + 80 + pw * 0.02
    if kicker:
        ks = w * 0.073
        cur += ks * 1.45
        out.kicker = add(Txt(kicker, x, cur, ks, -1.0, max_w=w, **style))
    if payoff is not None:
        if isinstance(payoff, str):
            ps = fit(res, payoff, w, "cond", 0.04, cap=w * 0.27)
            cur += ps * 1.05
            out.payoff = add(Txt(payoff, x, cur, ps, -1.0, rgb=acc, grunge=grunge, **style))
            cur += ps * 0.1
        elif "left" in payoff:
            ps = payoff.get("size", w * 0.27)
            lab = any(payoff[k].get("label") for k in ("left", "right"))
            cur += ps * (0.95 + (0.42 if lab else 0.0))
            fix = lambda d: {"t": -1.0, "dur": 0.5, **d}        # noqa: E731
            out.payoff = add(Versus(x, cur, w, fix(payoff["left"]), fix(payoff["right"]), t_in=-1.0, size=ps,
                                    vs=payoff.get("vs"), divider=payoff.get("divider", False), **style))
            sub = any(payoff[k].get("sub") for k in ("left", "right"))
            cur += ps * (0.45 if sub else 0.1)
        else:
            d = dict(payoff); ps = d.pop("size", w * 0.3); t = d.pop("t", -1.0)
            cur += ps * 0.95
            if t > 0:
                d.setdefault("spin_from", -1.0); d.setdefault("hit", 0.5); d.setdefault("dur", 0.5)
            else:
                d.setdefault("sfx", False)
            out.payoff = add(Num(x, cur, ps, d.pop("value"), t, max_w=w, grunge=grunge, **{"rgb": acc, **d}, **style))
            cur += ps * 0.1
        out.payoff_y = cur
    if source:
        ss = w * 0.046
        cur += ss * 1.9
        out.source = add(Txt(source, x, cur, ss, -1.0, rgb=st.mute, track=0.06, max_w=w, **style))
        cur += ss * 0.4
    if side:
        pw = photo_w or full_w * 0.42
        m = doc.meta.get(photo)
        if m is None:
            raise SystemExit(f"hook(): photo {photo!r} is not in assets/prep/photos/meta.json (photos.json + prep_assets.py)")
        ph = pw * m["h"] / m["w"]
        cap = photo_max_h or (cur - y)
        if ph > cap:
            pw, ph = pw * cap / ph, cap
        out.photo = add(Print(photo, full_x - full_w / 2 + full_w * 0.21, (y + cur) / 2, pw, rot=rot, t_in=-1.0, pin=False, border=0.02, sfx=False))
        w, x = full_w, full_x
    out.bottom, out.h, out.cy, out.w = cur, cur - y, (y + cur) / 2, w
    out.zoom = fit_zoom(w, out.h, fmt)
    film.fade_in = 0.0
    if fmt == "short":
        film.fade_out = 0.25
    if cam is not None:
        cam.block(0.0, x, out.cy, w, out.h, rot=-0.5, strength=0.35, margin=0.92)
    return out


def end_card(film, doc, text, board, t_move, t_in=None, sub=None, fmt="short", rgb=None, text_rgb=None, where="top",
             frac=0.05, margin=0.95, keys=True, rot=0.0, strength=0.25, light=None, **style):
    """The composed final pull-back: frames the WHOLE board in the safe box and sets a label over it, sized
    as a fraction of the frame so it reads on a phone however far the camera has pulled back.

    text     the label (short: the title, the lesson, or the question again so the Short loops).
    board    (left, top, right, bottom) of everything that should be in the last shot, world px.
    t_move   when the camera arrives at the wide shot (it then drifts until film.duration).
    t_in     when the label wipes in (default t_move - 0.25).   sub = one smaller line under the label.
    where    "top" (above the board) or "bottom" (under it, still above the caption band).
    frac     label type height as a fraction of the frame height (0.05 = about 96 px on a 1080x1920 Short).
    keys     False = do not add camera keys (place the label only; use the returned zoom and cam yourself).
    light    (x, y) of the spotlight in the last shot (default: the board centre, wide and gentle).

    Lift every Shade (t_out <= t_move) so the board comes back for this shot. Returns a namespace:
    zoom, cam (the camera position), label (Tag), sub (Txt or None), rect (board + label)."""
    st = _style(style)
    F = FORMATS[fmt]
    L, T, R, B = board
    bw, bh = R - L, B - T
    k_label = frac * 1.25 + (frac * 0.95 if sub else 0) + frac * 0.9           # label bar + sub line + gap, in frame heights
    zoom = margin * min(F["safe_w"] * FW / bw, (F["safe_h"] - k_label) * F["fh"] / bh)
    size = frac * F["fh"] / zoom
    block = size * 1.25 + (size * 0.95 if sub else 0)
    gap = size * 0.9
    cx = (L + R) / 2
    if where == "top":
        top = T - gap - block; rect = (L, top, R, B)
    else:
        top = B + gap; rect = (L, T, R, top + block)
    rgb = rgb if rgb is not None else st.accent
    t_in = t_move - 0.25 if t_in is None else t_in
    res = doc.res()
    room = F["safe_w"] * FW / zoom * 0.92                                       # the label may be wider than the board, not than the safe box
    size_fit = fit(res, text, room - size * 0.9, "cond", 0.06, cap=size)
    tag = film.add(Tag(text, cx, top, size_fit, t_in, rgb=rgb, text_rgb=text_rgb if text_rgb is not None else
                       (st.on_accent if rgb == st.accent else None), sfx=True))
    tag.z = 96                                                                  # above the caption band
    sub_item = None
    if sub:
        sub_item = film.add(Txt(sub, cx, top + size_fit * 1.25 + size_fit * 0.78, size_fit * 0.62, t_in + 0.2, rgb=st.ink, track=0.06,
                                max_w=room, z=96, **style))
    rcx, rcy = cx, (rect[1] + rect[3]) / 2
    cam_xy = aim(rcx, rcy, zoom, fmt, at=F["safe_h"] / 2, ax=F["safe_w"] / 2)
    if keys:
        lx, ly = light or (cx, (T + B) / 2)
        z1 = zoom * 0.975
        end_xy = aim(rcx, rcy, z1, fmt, at=F["safe_h"] / 2, ax=F["safe_w"] / 2)
        film.cam(t_move, *cam_xy, zoom, rot); film.focus(t_move, lx, ly, max(bw, bh) * 0.9, strength)
        film.cam(film.duration, *end_xy, z1, rot); film.focus(film.duration, lx, ly, max(bw, bh) * 0.9, strength)
    return types.SimpleNamespace(zoom=zoom, cam=cam_xy, label=tag, sub=sub_item, rect=rect, size=size_fit)


# ------------------------------------------------------------------ take timing
class Timing:
    """Word times with corrections. doc.W(i, word) spreads a line's pauses evenly over its letters, so a
    word next to a long pause in the take lands 0.15-0.6 s off. Two fixes, both through this class:

        T = Timing(doc, adj={(1, "sixty"): -0.6, (5, "three"): -0.35})
        L, E, W = T.L, T.E, T.W

    1. adj: seconds to ADD to doc.W for (line, word) or (line, word, nth), measured by hand.
    2. measured words: `python3 films/_kit/word_times.py films/<id>` listens to the take (faster-whisper
       word times) and writes audio/words.json; when that file is there and still matches timing.json,
       W() uses the heard time of the word (words the listener could not match, mostly numbers, are placed
       by letter share between their matched neighbours). adj still applies on top. Re-run it after
       every new `voice` build; a stale file is ignored with a warning.

    T.report() lists every W() call of the build: estimate, measured, correction used."""

    def __init__(self, doc, adj=None, measured=True):
        self.doc, self.adj, self.log = doc, dict(adj or {}), []
        self.L, self.E = doc.L, doc.E
        self.words = None
        wp = pathlib.Path(measured) if isinstance(measured, (str, pathlib.Path)) else doc.dir / "audio" / "words.json"
        if measured and wp.exists():
            data = json.loads(wp.read_text())
            now = [[s["id"], round(s["start"], 2), round(s["end"], 2)] for s in doc.timing["segments"]]
            if data.get("segments") == now:
                self.words = {int(k): v for k, v in data["lines"].items()}
            else:
                print(f"kit.Timing: {wp} is from an older take, ignoring it (re-run films/_kit/word_times.py)", file=sys.stderr)

    def _measured(self, i, word, nth):
        toks = self.words.get(i) if self.words else None
        if not toks:
            return None
        vo = self.doc.seg[i]["vo"]
        idx, start = -1, 0
        for _ in range(nth + 1):
            idx = vo.lower().find(word.lower(), start); start = idx + 1
            if idx < 0:
                return None
        spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", vo)]
        k = next((j for j, (a, b) in enumerate(spans) if a <= idx < b), None)
        if k is None or len(spans) != len(toks):
            return None
        if toks[k][0] is not None:
            return toks[k][0]
        letters = lambda s: len(re.sub(r"[^a-z]", "", s.lower()))               # noqa: E731
        lo = next((j for j in range(k - 1, -1, -1) if toks[j][0] is not None), None)
        hi = next((j for j in range(k + 1, len(toks)) if toks[j][0] is not None), None)
        t0 = toks[lo][1] if lo is not None else self.L(i); c0 = spans[lo][1] if lo is not None else 0
        t1 = toks[hi][0] if hi is not None else self.E(i); c1 = spans[hi][0] if hi is not None else len(vo)
        tot = max(1, letters(vo[c0:c1]))
        return t0 + (t1 - t0) * letters(vo[c0:idx]) / tot

    def W(self, i, word, nth=0):
        est = self.doc.W(i, word, nth)
        got = self._measured(i, word, nth)
        fix = self.adj.get((i, word, nth), self.adj.get((i, word), 0.0) if nth == 0 else 0.0)
        t = (got if got is not None else est) + fix
        self.log.append((i, word, nth, est, got, fix, t))
        return t

    def report(self):
        rows = [f"{'line':>4} {'word':<18} {'est':>7} {'heard':>7} {'adj':>6} {'used':>7}"]
        for i, word, nth, est, got, fix, t in self.log:
            rows.append(f"{i:>4} {word[:18]:<18} {est:7.2f} {got if got is None else format(got, '7.2f')!s:>7} {fix:6.2f} {t:7.2f}")
        return "\n".join(rows)
