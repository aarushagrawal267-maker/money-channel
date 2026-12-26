"""The textures and sprites of this film: A SMALL-TOWN POST OFFICE LOBBY AFTER HOURS. scene.py draws the glass, the
frames, the postmarks, the chart, the sorting case and every word; this file makes the surfaces and the small
repeated pieces (all tiled or placed with drawImageRect, never an image shader).

Writes (once; --force redoes it) into assets/prep/:
  walnut.png        dark walnut wall panelling: vertical boards, long grain with darker figure, V-grooves between the
                    boards, a little wax sheen. 1024 px = WALNUT_W world px, seamless.
  brass.png         brushed brass (RGB, warm streaks running left-right). 512 px = BRASS_W world px, seamless.
  paper.png         cream paper (RGB, soft fibre mottle). 512 px = PAPER_W world px, seamless.
  door_empty.png    one brass P.O. box door (RGBA): bevelled brass, a small dark glass window, a blank number plate,
                    a combination dial. door_mail.png is the same door with a cream envelope behind the glass.
  stamp_blue.png    one postage stamp (RGBA, perforated edge): slate-blue frame, engraved wavy lines, "1%".
  stamp_gold.png    the same stamp in gold (the delayed retirement credits).
  stamp_plain.png   a red stamp with a plain oval vignette and no value (the envelope's postage).

    python3 films/133_social_security_62_vs_70/make_board.py [--force] [name ...]
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
PREP = HERE / "assets" / "prep"
FONTS = HERE / "fonts"

WALNUT_W = 3072.0
BRASS_W = 1400.0
PAPER_W = 1600.0
DOOR_PX = (256, 300)          # sprite size; drawn at the box pitch in scene.py
STAMP_PX = (128, 154)


def pnoise(h, w, sy, sx, seed):
    """Periodic (tileable) noise, unit std: sy / sx = cut-off in cycles across the tile."""
    rng = np.random.default_rng(seed)
    n = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None] * h / sy
    fx = np.fft.fftfreq(w)[None, :] * w / sx
    out = np.real(np.fft.ifft2(np.fft.fft2(n) * np.exp(-(fx ** 2 + fy ** 2))))
    return ((out - out.mean()) / (out.std() + 1e-9)).astype(np.float32)


def _save(img, name, mode="RGB"):
    PREP.mkdir(parents=True, exist_ok=True)
    out = PREP / name
    tmp = out.with_suffix(".tmp.png")
    Image.fromarray(img, mode).save(tmp)
    tmp.replace(out)                                   # atomic: render workers may call make() at once
    return out


def make_walnut(n=1024):
    """Walnut boards: 4 per tile, long vertical grain (noise squeezed across, stretched down), dark figure lines,
    V-grooves with a lit edge, a soft wax sheen."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    v = np.zeros((n, n), np.float32)
    bw = n // 4
    for b in range(4):
        sl = slice(b * bw, (b + 1) * bw)
        g = pnoise(n, n, 1.2, 60.0, 10 + b)                 # long streaks
        f = pnoise(n, n, 3.0, 18.0, 20 + b)                 # figure
        rings = np.sin((xx / n * 40 + 3.0 * f + 1.7 * b) * 2 * np.pi * 0.5) * 0.5 + 0.5
        board = 0.34 + 0.05 * g + 0.06 * (rings ** 6) * -1 + 0.03 * pnoise(n, n, 6.0, 6.0, 30 + b) + 0.02 * (b % 2)
        v[:, sl] = board[:, sl]
    for b in range(4):                                      # V-grooves
        x = b * bw
        v[:, (x - 3) % n] -= 0.10
        v[:, (x - 2) % n] -= 0.16
        v[:, (x - 1) % n] -= 0.12
        v[:, x % n] += 0.05
        v[:, (x + 1) % n] += 0.025
    v += 0.012 * pnoise(n, n, 300.0, 300.0, 40)             # fine pores
    v = np.asarray(Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5)),
                   np.float32) / 255
    rgb = np.stack([v * 1.25, v * 0.80, v * 0.52], -1) * 150
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "walnut.png")


def make_brass(n=512):
    s = pnoise(n, n, 200.0, 1.2, 51) * 0.6 + pnoise(n, n, 50.0, 0.8, 52) * 0.5 + pnoise(n, n, 300.0, 300.0, 53) * 0.12
    v = 0.66 + 0.07 * s
    rgb = np.stack([v * 1.0, v * 0.80, v * 0.47], -1) * 255
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "brass.png")


def make_paper(n=512):
    v = 0.92 + 0.02 * pnoise(n, n, 6.0, 6.0, 61) + 0.012 * pnoise(n, n, 90.0, 90.0, 62) + 0.006 * pnoise(n, n, 250, 250, 63)
    rgb = np.stack([v * 1.0, v * 0.955, v * 0.87], -1) * 250
    return _save(np.clip(rgb, 0, 255).astype(np.uint8), "paper.png")


# ------------------------------------------------------------------ skia sprites
def _c(rgb, a=255):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(a))


def _lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [_c(*c) if isinstance(c[0], tuple) else _c(c) for c in cols], pos))
    return p


def _pt(rgb, a=255, stroke=None, blur=None):
    p = skia.Paint(AntiAlias=True, Color=_c(rgb, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def _surface_png(w, h, draw, name):
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    c.clear(skia.Color(0, 0, 0, 0))
    draw(c)
    arr = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType,
                                           alphaType=skia.AlphaType.kUnpremul_AlphaType)
    return _save(np.ascontiguousarray(arr), name, "RGBA")


BR_HI, BR_MID, BR_LO, BR_DK = (255, 228, 160), (204, 158, 82), (132, 92, 40), (64, 42, 18)


def _door(c, mail):
    w, h = DOOR_PX
    c.drawRect(skia.Rect.MakeWH(w, h), _pt((18, 12, 7)))                                  # the recess between doors
    r = skia.Rect.MakeLTRB(7, 7, w - 7, h - 7)
    c.drawRoundRect(r, 6, 6, _lin(0, 7, 0, h - 7, [BR_HI, BR_MID, BR_LO], [0.0, 0.35, 1.0]))
    c.drawRoundRect(r, 6, 6, _pt(BR_DK, 255, stroke=3))
    c.drawLine(10, 10, w - 10, 10, _pt((255, 244, 210), 200, stroke=2))                     # bevel light
    c.drawLine(10, 10, 10, h - 10, _pt((255, 240, 200), 120, stroke=2))
    c.drawLine(w - 9, 12, w - 9, h - 9, _pt((40, 26, 10), 200, stroke=2))
    # a raised moulding round the window
    wr = skia.Rect.MakeLTRB(38, 30, w - 38, 150)
    c.drawRoundRect(wr.makeOutset(9, 9), 5, 5, _lin(0, 20, 0, 160, [(150, 108, 50), (236, 196, 120), (120, 84, 36)], [0, 0.5, 1]))
    c.drawRoundRect(wr, 3, 3, _lin(0, 30, 0, 150, [(26, 26, 26), (10, 11, 12)]))
    if mail:                                                                                 # an envelope behind the glass
        er = skia.Rect.MakeLTRB(52, 62, w - 52, 146)
        c.drawRect(er, _lin(0, 62, 0, 146, [(214, 200, 170), (168, 152, 122)]))
        c.drawLine(52, 62, w / 2, 106, _pt((120, 104, 80), 200, stroke=2))
        c.drawLine(w - 52, 62, w / 2, 106, _pt((120, 104, 80), 200, stroke=2))
        c.drawRect(skia.Rect.MakeLTRB(w - 86, 70, w - 62, 96), _pt((150, 60, 50), 220))
    glint = skia.Path()
    glint.moveTo(wr.left() + 20, wr.bottom()); glint.lineTo(wr.left() + 70, wr.top())
    glint.lineTo(wr.left() + 100, wr.top()); glint.lineTo(wr.left() + 50, wr.bottom()); glint.close()
    c.save(); c.clipRect(wr)
    c.drawPath(glint, _pt((255, 255, 255), 34))
    c.drawRect(skia.Rect.MakeLTRB(wr.left(), wr.top(), wr.right(), wr.top() + 6), _pt((255, 255, 255), 30))
    c.restore()
    # number plate (blank: scene.py writes the number)
    pr = skia.Rect.MakeLTRB(70, 168, w - 70, 202)
    c.drawRoundRect(pr, 3, 3, _pt((30, 22, 14)))
    c.drawRoundRect(pr, 3, 3, _pt((230, 200, 140), 120, stroke=1.5))
    # combination dial
    cx, cy, rr = w / 2, 246, 30
    c.drawCircle(cx, cy, rr + 7, _lin(0, cy - rr, 0, cy + rr, [(255, 236, 180), (120, 84, 36)]))
    c.drawCircle(cx, cy, rr, _lin(0, cy - rr, 0, cy + rr, [(70, 50, 24), (170, 128, 62)]))
    for k in range(20):
        a = 2 * math.pi * k / 20
        c.drawLine(cx + math.cos(a) * (rr - 8), cy + math.sin(a) * (rr - 8), cx + math.cos(a) * (rr - 2),
                   cy + math.sin(a) * (rr - 2), _pt((255, 236, 190), 170, stroke=1.6))
    c.drawCircle(cx, cy, 9, _pt((230, 190, 110)))
    c.drawLine(cx, cy, cx + 6, cy - 22, _pt((40, 28, 12), 255, stroke=3))
    c.drawCircle(cx - 70, cy, 5, _pt((60, 40, 16)))                                          # hinge pins
    c.drawCircle(cx + 70, cy, 5, _pt((60, 40, 16)))


def make_door_empty():
    return _surface_png(*DOOR_PX, lambda c: _door(c, False), "door_empty.png")


def make_door_mail():
    return _surface_png(*DOOR_PX, lambda c: _door(c, True), "door_mail.png")


def _stamp(c, frame, light, dark, label=True):
    w, h = STAMP_PX
    # paper with perforations: a rect with round bites along every edge
    body = skia.Path()
    body.addRect(skia.Rect.MakeLTRB(3, 3, w - 3, h - 3))
    holes = skia.Path()
    step = 11.0
    for k in range(int((w - 6) / step) + 1):
        x = 3 + k * step
        holes.addCircle(x, 3, 3.6); holes.addCircle(x, h - 3, 3.6)
    for k in range(int((h - 6) / step) + 1):
        y = 3 + k * step
        holes.addCircle(3, y, 3.6); holes.addCircle(w - 3, y, 3.6)
    paper = skia.Op(body, holes, skia.PathOp.kDifference_PathOp)
    c.drawPath(paper, _pt((246, 240, 226)))
    inner = skia.Rect.MakeLTRB(13, 13, w - 13, h - 13)
    c.drawRect(inner, _pt(frame))
    vig = skia.Rect.MakeLTRB(21, 21, w - 21, h - 40)
    c.drawRect(vig, _lin(0, vig.top(), 0, vig.bottom(), [light, frame]))
    c.save(); c.clipRect(vig)
    for k in range(14):                                                                      # engraved wavy lines
        y0 = vig.top() + 6 + k * 6.5
        p = skia.Path(); p.moveTo(vig.left(), y0)
        for x in range(int(vig.left()), int(vig.right()) + 4, 4):
            p.lineTo(x, y0 + 2.2 * math.sin(x * 0.16 + k * 0.7))
        c.drawPath(p, _pt(dark, 90, stroke=1.2))
    c.restore()
    c.drawRect(vig, _pt(dark, 200, stroke=1.5))
    if not label:                                                                            # a plain vignette: an oval
        c.drawOval(vig.makeInset(16, 12), _pt((255, 246, 220), 150, stroke=3))
        c.drawOval(vig.makeInset(30, 26), _pt((255, 246, 220), 90))
        return
    tf = skia.Typeface.MakeFromFile(str(FONTS / "fig.ttf"))
    f = skia.Font(tf, 54)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    s = "1%"
    tw = f.measureText(s)
    c.drawString(s, w / 2 - tw / 2, vig.bottom() - 22, f, _pt((0, 0, 0), 110, blur=2))
    c.drawString(s, w / 2 - tw / 2, vig.bottom() - 24, f, _pt((255, 250, 236)))
    for k in range(3):                                                                       # a value tablet
        c.drawRect(skia.Rect.MakeLTRB(30 + k * 24, h - 30, 46 + k * 24, h - 24), _pt((255, 248, 230), 200))


def make_stamp_blue():
    return _surface_png(*STAMP_PX, lambda c: _stamp(c, (46, 86, 128), (120, 162, 196), (18, 40, 66)), "stamp_blue.png")


def make_stamp_gold():
    return _surface_png(*STAMP_PX, lambda c: _stamp(c, (176, 120, 30), (246, 206, 120), (96, 58, 8)), "stamp_gold.png")


def make_stamp_plain():
    return _surface_png(*STAMP_PX, lambda c: _stamp(c, (150, 44, 40), (220, 120, 100), (80, 16, 12), label=False), "stamp_plain.png")


MAKERS = {"walnut": make_walnut, "brass": make_brass, "paper": make_paper, "door_empty": make_door_empty,
          "door_mail": make_door_mail, "stamp_blue": make_stamp_blue, "stamp_gold": make_stamp_gold,
          "stamp_plain": make_stamp_plain}


def make(force=False, names=None):
    for name, fn in MAKERS.items():
        if names and name not in names:
            continue
        if force or not (PREP / f"{name}.png").exists():
            fn()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    make(force="--force" in sys.argv, names=args or None)
    print("textures in", PREP)
