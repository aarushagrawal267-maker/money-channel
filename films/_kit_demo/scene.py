"""_kit_demo: every item of films/_kit/kit.py once, as a vertical Short in the night look. NOT FOR UPLOAD.

It is the kit's test film and its worked example: change the kit, then
    tools/film_build.sh films/_kit_demo probe 0,1.6,3.2,4.4,5.9,7.6,9.5,11.2,12.6,13.4,15.4,17.4,19.6,21.4
and look at the stills. films/_kit_demo_long is the same content laid out for 16:9 in a light look.

The board: 3 columns x 3 rows of clusters, each at most 3300 x 5200 world px (a vertical frame at zoom
0.9 shows 4267 x 7585, and its safe box, top 70 % x left 88 %, is 3755 x 5310). The camera snakes
A -> B -> C, down to D, back along E -> F, down to G -> H, then pulls back over the whole board.

    A hook()            B Num, Tag, HiPrint      C Versus
    F Donut, SplitBar   E LineChart              D Bars, HBars, Shade
    G Node, Flow, Coins H Timeline
"""
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # the shared kit (films/_kit/kit.py)
import kit                                                                       # noqa: E402
from kit import (ILLUSTRATION, Bars, Cam, CaptionBand, Coins, Donut, Flow, HBars, HiPrint,  # noqa: E402
                 LineChart, Node, Num, Shade, SplitBar, Tag, Timeline, Timing, Txt, Versus, end_card, hook, steady, wave)
from engine import Film, PenMark                                                 # noqa: E402

USED = ["hook", "Txt", "Num", "Tag", "HiPrint", "Versus", "Bars", "HBars", "Shade", "LineChart", "Donut", "SplitBar",
        "Node", "Flow", "Coins", "Timeline", "CaptionBand", "Cam", "Timing", "end_card"]
XS, YS = (0, 4400, 8800), (0, 6600, 13200)
CW = 3300                                         # cluster width
LOOK = os.environ.get("KIT_DEMO_LOOK", "night")   # KIT_DEMO_LOOK=wall (or paper, slate, ...) probes the kit on another look


def build_film(doc):
    T = Timing(doc)                               # doc.L / doc.E / doc.W, with heard word times when audio/words.json exists
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)                        # S.ink, S.mute, S.accent, S.good, S.bad: this look's colours
    if LOOK == "night":
        film.look["grain"] = 0.016
    add = film.add
    cam = Cam(film, "short")                      # cam(t, x, y, zoom): (x, y) lands 44 % across, 36 % down the frame
    add(CaptionBand(film))                        # nothing from the board ever sits behind the captions

    # ============================================================ A  hook(): frame 0
    ax, ay = XS[0], YS[0]
    hk = hook(film, doc, "WHAT IS IN|THE FILM KIT?", x=ax, y=ay - 2500, w=3200, photo="P01",
              kicker="ONE SHARED LIBRARY FOR EVERY FILM",
              payoff=dict(value=len(USED), suffix=" PIECES", t=W(1, "kit")), source="FILMS/_KIT/KIT.PY", cam=cam)
    cam(W(1, "kit") + 0.35, ax, hk.payoff_y - 1500, 0.92, 0.3, radius=2800)

    # ============================================================ B  Num, Tag, HiPrint
    bx, by = XS[1], YS[0]
    add(Txt("A COUNTER WITH DECIMALS", bx, by - 2150, 230, L(2) - 0.1, rgb=S.mute, track=0.07))
    add(Num(bx, by - 1200, 950, 12.5, W(2, "counter") - 0.1, dur=0.8, decimals=1, suffix="%", rgb=S.accent, caption="NUM"))
    add(Tag("A LABEL TAG", bx, by - 620, 300, W(2, "tag") - 0.1, rot=-1.0))
    add(Tag("IN ANY COLOUR", bx, by - 130, 250, W(2, "tag") + 0.15, rgb=kit.GOLD, rot=0.6))
    pr = add(HiPrint("P02", bx, by + 1650, 3000, rot=1.2, t_in=W(2, "sharp") - 0.15))
    px, py = doc.on(pr, 0.47, 0.42)
    add(PenMark("ellipse", px, py, 1300, 620, t_in=W(2, "print"), dur=0.45, width=22, seed=5, rot=-2, rgb=S.accent))
    cam(L(2) + 0.4, bx, by - 800, 0.90, -0.3)
    cam(W(2, "sharp") + 0.35, bx, by + 400, 0.88, 0.2, radius=3000)
    cam(E(2) + 0.45, px, py + 250, 1.5, 0.8, radius=1500)          # push into the print: this is what HiPrint is for

    # ============================================================ C  Versus
    cx, cy = XS[2], YS[0]
    add(Txt("TWO NUMBERS, ONE BLOCK", cx, cy - 1650, 230, L(3) - 0.1, rgb=S.mute, track=0.07))
    add(Versus(cx, cy, CW, dict(value=12, label="LEFT", t=W(3, "Two")),
               dict(value=34.5, decimals=1, label="RIGHT", rgb=S.good, t=W(3, "side"), sub="WITH A LINE UNDER IT"),
               t_in=L(3) - 0.1, size=1000, vs="VS"))
    cam(L(3) + 0.45, cx, cy - 500, 0.90, -0.4)
    cam(E(3) + 0.3, cx, cy - 450, 0.93, -0.2)

    # ============================================================ D  Bars, HBars, Shade
    dx, dy = XS[2], YS[1]
    t_back = L(10) + 0.1                           # when the shades lift for the pull-back
    bars = add(Bars(dx, dy - 500, [
        dict(label="ONE", value=1, t=L(4) - 0.05, dur=0.4),
        dict(label="TWO", sub="WITH A SUB LINE", value=2, t=L(4) + 0.2, dur=0.5),
        dict(label="THREE", value=3, t=W(4, "grow") - 0.1, dur=0.9, highlight=True),
    ], height=1500, bar_w=640, pitch=1080, t_in=L(4) - 0.25, fmt="{:.1f}"))
    add(PenMark("ellipse", bars.bar_x(2), bars.bar_top(2) - 190, 950, 560, t_in=E(4) + 0.05, dur=0.4, width=20, seed=3, rot=-3, rgb=S.accent))
    add(HBars(dx, dy + 700, 3200, [
        dict(label="A LONG ROW", value=7.0, t=W(5, "run") - 0.1, dur=0.9, highlight=True),
        dict(label="A SHORT ROW", value=0.6, t=W(5, "sideways"), rgb=S.bad),
    ], t_in=L(5), fmt="{:.1f} UNITS"))
    add(Shade.box(dx, dy - 1250, CW + 400, 2700, L(5) + 0.1, t_back, strength=0.72))     # the columns step back
    cam(L(4) + 0.4, dx, dy - 1250, 0.90, 0.3)
    cam(E(4) + 0.3, dx, dy - 1150, 0.92, 0.1)
    cam(W(5, "run") + 0.35, dx, dy + 1500, 0.90, -0.2)
    cam(E(5) + 0.3, dx, dy + 1550, 0.92, -0.3)

    # ============================================================ E  LineChart
    ex, ey = XS[1], YS[1]
    add(Txt("A LINE CHART", ex, ey - 1750, 230, L(6) - 0.15, rgb=S.mute, track=0.07))
    add(LineChart(ex + 200, ey, 2850, 2500, [
        dict(values=[0.2 + 0.58 * v for v in wave(44, dip=(18, 24, 9))], t=L(6), label="A JAGGED LINE"),
        dict(values=steady(44), t=W(6, "draws") - 0.1, dur=0.7, label="A STEADY LINE", glow=True, width=34),
    ], t_in=L(6) - 0.25, y_min=0, y_max=1, x_labels=[(0, "START"), (1, "END")], y_labels=[(0.5, "HALF")],
        note=ILLUSTRATION))
    cam(L(6) + 0.45, ex, ey - 150, 0.90, 0.4)
    cam(E(6) + 0.35, ex, ey - 100, 0.93, 0.2)

    # ============================================================ F  Donut, SplitBar
    fx, fy = XS[0], YS[1]
    ry = fy - 1150
    add(Txt("A SHARE OF THE WHOLE", fx, ry - 1250, 230, L(7) - 0.1, rgb=S.mute, track=0.07))
    add(Donut(fx, ry, 900, 0.75, L(7) - 0.1, W(7, "ring") - 0.15, dur=0.9))
    add(Num(fx + 30, ry + 190, 640, 75, W(7, "ring") - 0.15, dur=0.9, suffix="%", rgb=S.accent))
    sy = fy + 1150
    add(Txt("ONE PART IN FIVE", fx, sy - 470, 230, W(7, "and") - 0.1, rgb=S.mute, track=0.07))
    sb = add(SplitBar(fx, sy, 3200, 400, 0.2, W(7, "and") - 0.1, W(7, "split") - 0.1, W(7, "bar") - 0.05))
    add(Num(fx - 1600, sy + 820, 560, 1, W(7, "split") - 0.05, dur=0.2, suffix=" PART", align="left"))
    add(Num(fx + 1600, sy + 820, 560, 4, W(7, "bar"), dur=0.4, suffix=" PARTS", align="right", rgb=S.good))
    add(PenMark("ellipse", sb.part_x(), sy - 30, 900, 780, t_in=W(7, "split") + 0.2, dur=0.4, width=20, seed=14, rot=4, rgb=S.bad))
    cam(L(7) + 0.45, fx, ry + 200, 0.90, -0.3)
    cam(W(7, "split") + 0.35, fx, fy + 150, 0.88, 0.1, radius=3000)
    cam(E(7) + 0.3, fx, fy + 250, 0.90, 0.3, radius=3000)

    # ============================================================ G  Coins, Node, Flow
    gx, gy = XS[0], YS[2]
    nx = gx - 750
    add(Coins(nx, gy - 1900, 4, L(8) - 0.1, r=170))
    n1 = add(Node(nx, gy - 950, 1700, 800, L(8) + 0.05, title="MONEY IN", kind="tint", rgb=S.good))
    n2 = add(Node(nx, gy + 550, 1700, 800, W(8, "flowing") + 0.1, title="A BOX", sub="WITH A SUB LINE"))
    n3 = add(Node(nx, gy + 2050, 1700, 800, W(8, "boxes") - 0.1, title="MONEY OUT", kind="tint"))
    n4 = add(Node(gx + 1100, gy + 550, 1100, 800, W(8, "between"), title="A PLAN", kind="dashed", rgb=S.mute,
                  cross_t=E(8) + 0.05, cross_label="NOT USED"))
    add(Flow.link(n1, n2, W(8, "flowing") - 0.1, width=120, rgb=S.ink, coin_rgb=kit.GOLD, label="A THICK FLOW"))
    add(Flow.link(n2, n3, W(8, "between") + 0.1, width=44, rgb=S.good, label="A THIN ONE"))
    add(Flow.link(n2, n4, W(8, "between") + 0.2, width=16, rgb=S.mute, tokens=False, dash=(60, 40), sound="slide", gain=0.2))
    cam(L(8) + 0.45, gx, gy - 500, 0.90, 0.3)
    cam(W(8, "boxes") + 0.3, gx, gy + 450, 0.88, 0.0, radius=3000)
    cam(E(8) + 0.4, gx, gy + 500, 0.90, -0.2, radius=3000)

    # ============================================================ H  Timeline
    hx, hy = XS[1], YS[2]
    add(Txt("A TIMELINE", hx, hy - 2150, 230, L(9) - 0.15, rgb=S.mute, track=0.07))
    add(Timeline(hx - 1100, hy, 3600, [
        dict(label="STEP 1", sub="THE FIRST TICK", t=L(9) + 0.05),
        dict(label="STEP 2", sub="LIGHTS UP NEXT", t=W(9, "timeline")),
        dict(label="STEP 3", sub="THEN THIS ONE", t=W(9, "lights")),
        dict(label="STEP 4", sub="THE NEWEST", t=W(9, "up") + 0.15, rgb=S.good),
    ], t_in=L(9) - 0.2, vertical=True, size=340))
    cam(L(9) + 0.45, hx, hy - 300, 0.90, -0.3)
    cam(E(9) + 0.4, hx, hy + 100, 0.92, 0.1)

    # ============================================================ end_card(): the whole board
    end_card(film, doc, "THE FILM KIT", (XS[0] - 1750, YS[0] - 2550, XS[2] + 1750, YS[2] + 2650), t_move=W(10, "whole") + 0.5,
             sub="FILMS/_KIT/README.MD", light=(XS[1], YS[1]))
    return film
