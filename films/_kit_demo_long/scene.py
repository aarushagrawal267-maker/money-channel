"""_kit_demo_long: every item of films/_kit/kit.py once, as a 16:9 film in the studio (light) look. NOT FOR UPLOAD.

The same script and voice as films/_kit_demo (audio/ and assets/ are copies), laid out for a wide frame and
a light board: the check that the kit works in both formats and on dark and light looks.
    tools/film_build.sh films/_kit_demo_long probe 0,1.6,3.2,4.4,5.9,7.6,9.5,11.2,12.6,13.4,15.4,17.4,19.6,21.4

The board: 4 columns x 2 rows of clusters, each at most 3500 x 1650 world px (a 16:9 frame at zoom 1 shows
3840 x 2160; its safe box, the top 80 %, is 3840 x 1728). Type is about half the size a Short needs.

    A hook()      B Num, Tag, HiPrint    C Versus             D Bars, HBars, Shade
    H Timeline    G Node, Flow, Coins    F Donut, SplitBar    E LineChart
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # the shared kit (films/_kit/kit.py)
import kit                                                                       # noqa: E402
from kit import (ILLUSTRATION, Bars, Cam, CaptionBand, Coins, Donut, Flow, HBars, HiPrint, LineChart, Node, Num,  # noqa: E402
                 Shade, SplitBar, Tag, Timeline, Timing, Txt, Versus, end_card, hook, steady, wave)
from engine import Film, PenMark                                                 # noqa: E402

USED = ["hook", "Txt", "Num", "Tag", "HiPrint", "Versus", "Bars", "HBars", "Shade", "LineChart", "Donut", "SplitBar",
        "Node", "Flow", "Coins", "Timeline", "CaptionBand", "Cam", "Timing", "end_card"]
XS, YS = (0, 4600, 9200, 13800), (0, 2900)
BW, BH = 3500, 1650                               # a cluster's box


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look="studio")
    S = kit.use_look("studio")                    # dark ink, deep gold / green, no drop shadows, no glow
    add = film.add
    cam = Cam(film, "long")
    add(CaptionBand(film, top=0.84))              # 16:9 subtitles sit lower than a Short's captions

    # ============================================================ A  hook(): frame 0 (photo left, type right)
    ax, ay = XS[0], YS[0]
    hk = hook(film, doc, "WHAT IS IN|THE FILM KIT?", x=ax, y=ay - 800, w=BW, photo="P01", fmt="long",
              kicker="ONE SHARED LIBRARY FOR EVERY FILM",
              payoff=dict(value=len(USED), suffix=" PIECES", t=W(1, "kit")), source="FILMS/_KIT/KIT.PY", cam=cam)
    cam(W(1, "kit") + 0.35, ax + 700, hk.payoff_y - 420, 1.12, 0.2)

    # ============================================================ B  Num, Tag, HiPrint
    bx, by = XS[1], YS[0]
    add(Txt("A COUNTER WITH DECIMALS", bx - 950, by - 560, 120, L(2) - 0.1, rgb=S.mute, track=0.07))
    add(Num(bx - 950, by + 30, 520, 12.5, W(2, "counter") - 0.1, dur=0.8, decimals=1, suffix="%", rgb=S.accent, caption="NUM"))
    add(Tag("A LABEL TAG", bx - 950, by + 330, 150, W(2, "tag") - 0.1, rot=-1.0))
    add(Tag("IN ANY COLOUR", bx - 950, by + 570, 125, W(2, "tag") + 0.15, rgb=kit.GOLD, rot=0.6))
    pr = add(HiPrint("P02", bx + 800, by, 1700, rot=1.2, t_in=W(2, "sharp") - 0.15))
    px, py = doc.on(pr, 0.47, 0.42)
    add(PenMark("ellipse", px, py, 740, 350, t_in=W(2, "print"), dur=0.45, width=13, seed=5, rot=-2, rgb=S.bad))
    cam.block(L(2) + 0.4, bx, by, BW, BH)
    cam(E(2) + 0.45, px, py + 60, 1.9, 0.6, radius=900)

    # ============================================================ C  Versus
    cx, cy = XS[2], YS[0]
    add(Txt("TWO NUMBERS, ONE BLOCK", cx, cy - 640, 120, L(3) - 0.1, rgb=S.mute, track=0.07))
    add(Versus(cx, cy + 330, 3000, dict(value=12, label="LEFT", t=W(3, "Two")),
               dict(value=34.5, decimals=1, label="RIGHT", rgb=S.good, t=W(3, "side"), sub="WITH A LINE UNDER IT"),
               t_in=L(3) - 0.1, size=640, vs="VS"))
    cam.block(L(3) + 0.45, cx, cy, BW, BH)
    cam.block(E(3) + 0.3, cx, cy, BW, BH, zoom=1.08)

    # ============================================================ D  Bars (left), HBars (right), Shade
    dx, dy = XS[3], YS[0]
    t_back = L(10) + 0.1
    bars = add(Bars(dx - 880, dy + 360, [
        dict(label="ONE", value=1, t=L(4) - 0.05, dur=0.4),
        dict(label="TWO", sub="WITH A SUB LINE", value=2, t=L(4) + 0.2, dur=0.5),
        dict(label="THREE", value=3, t=W(4, "grow") - 0.1, dur=0.9, highlight=True),
    ], height=860, bar_w=330, pitch=540, t_in=L(4) - 0.25, fmt="{:.1f}", label_size=120, sub_size=80, value_size=190))
    add(PenMark("ellipse", bars.bar_x(2), bars.bar_top(2) - 95, 480, 290, t_in=E(4) + 0.05, dur=0.4, width=12, seed=3, rot=-3, rgb=S.bad))
    add(HBars(dx + 900, dy - 420, 1600, [
        dict(label="A LONG ROW", value=7.0, t=W(5, "run") - 0.1, dur=0.9, highlight=True),
        dict(label="A SHORT ROW", value=0.6, t=W(5, "sideways"), rgb=S.bad),
    ], t_in=L(5), fmt="{:.1f} UNITS", bar_h=220, gap=130, label_size=140))
    add(Shade.box(dx - 880, dy, 1750, BH + 200, L(5) + 0.1, t_back, strength=0.5))      # the columns step back (light look: a gentler shade)
    cam.block(L(4) + 0.4, dx, dy, BW, BH)
    cam.block(E(5) + 0.3, dx, dy, BW, BH, zoom=1.04)

    # ============================================================ E  LineChart
    ex, ey = XS[3], YS[1]
    add(Txt("A LINE CHART", ex, ey - 720, 120, L(6) - 0.15, rgb=S.mute, track=0.07))
    add(LineChart(ex + 150, ey + 20, 2900, 1150, [
        dict(values=[0.2 + 0.58 * v for v in wave(44, dip=(18, 24, 9))], t=L(6), label="A JAGGED LINE"),
        dict(values=steady(44), t=W(6, "draws") - 0.1, dur=0.7, label="A STEADY LINE", glow=True, width=20),
    ], t_in=L(6) - 0.25, y_min=0, y_max=1, x_labels=[(0, "START"), (1, "END")], y_labels=[(0.5, "HALF WAY")],
        note=ILLUSTRATION, label_size=130, tick_size=90, width=14))
    cam.block(L(6) + 0.45, ex, ey + 40, BW, BH + 100)
    cam.block(E(6) + 0.35, ex, ey + 40, BW, BH + 100, zoom=1.02)

    # ============================================================ F  Donut (left), SplitBar (right)
    fx, fy = XS[2], YS[1]
    rx = fx - 1050
    add(Txt("A SHARE OF THE WHOLE", rx, fy - 680, 120, L(7) - 0.1, rgb=S.mute, track=0.07))
    add(Donut(rx, fy + 60, 520, 0.75, L(7) - 0.1, W(7, "ring") - 0.15, dur=0.9))
    add(Num(rx + 15, fy + 60 + 110, 360, 75, W(7, "ring") - 0.15, dur=0.9, suffix="%", rgb=S.accent))
    sx = fx + 750
    add(Txt("ONE PART IN FIVE", sx, fy - 250, 120, W(7, "and") - 0.1, rgb=S.mute, track=0.07))
    sb = add(SplitBar(sx, fy, 1900, 230, 0.2, W(7, "and") - 0.1, W(7, "split") - 0.1, W(7, "bar") - 0.05, lift=40))
    add(Num(sx - 950, fy + 480, 300, 1, W(7, "split") - 0.05, dur=0.2, suffix=" PART", align="left"))
    add(Num(sx + 950, fy + 480, 300, 4, W(7, "bar"), dur=0.4, suffix=" PARTS", align="right", rgb=S.good))
    add(PenMark("ellipse", sb.part_x(), fy - 15, 520, 440, t_in=W(7, "split") + 0.2, dur=0.4, width=12, seed=14, rot=4, rgb=S.bad))
    cam.block(L(7) + 0.45, fx, fy, BW, BH)
    cam.block(E(7) + 0.3, fx, fy, BW, BH, zoom=1.04)

    # ============================================================ G  Coins, Node, Flow (left to right)
    gx, gy = XS[1], YS[1]
    add(Coins(gx - 1300, gy - 700, 4, L(8) - 0.1, r=90))
    gy -= 150
    n1 = add(Node(gx - 1300, gy, 800, 420, L(8) + 0.05, title="MONEY IN", kind="tint", rgb=S.good))
    n2 = add(Node(gx - 50, gy, 800, 420, W(8, "flowing") + 0.1, title="A BOX", sub="WITH A SUB LINE"))
    n3 = add(Node(gx + 1300, gy, 800, 420, W(8, "boxes") - 0.1, title="MONEY OUT", kind="tint"))
    n4 = add(Node(gx - 50, gy + 580, 700, 320, W(8, "between"), title="A PLAN", kind="dashed", rgb=S.mute,
                  cross_t=E(8) + 0.05, cross_label="NOT USED"))
    add(Flow.link(n1, n2, W(8, "flowing") - 0.1, width=70, rgb=S.ink, coin_rgb=kit.GOLD, label="THICK", label_size=110,
                  head=120, speed=600))
    add(Flow.link(n2, n3, W(8, "between") + 0.1, width=26, rgb=S.good, label="THIN", label_size=110, head=80, speed=600))
    add(Flow.link(n2, n4, W(8, "between") + 0.2, width=10, rgb=S.mute, tokens=False, dash=(36, 24), head=60, gap=20,
                  sound="slide", gain=0.2))
    cam.block(L(8) + 0.45, gx, gy + 150, BW, BH)
    cam.block(E(8) + 0.4, gx, gy + 150, BW, BH, zoom=1.04)

    # ============================================================ H  Timeline (horizontal)
    hx, hy = XS[0], YS[1]
    add(Txt("A TIMELINE", hx, hy - 620, 120, L(9) - 0.15, rgb=S.mute, track=0.07))
    add(Timeline(hx, hy + 60, 3300, [
        dict(label="STEP 1", sub="THE FIRST TICK", t=L(9) + 0.05),
        dict(label="STEP 2", sub="LIGHTS UP NEXT", t=W(9, "timeline")),
        dict(label="STEP 3", sub="THEN THIS ONE", t=W(9, "lights")),
        dict(label="STEP 4", sub="THE NEWEST", t=W(9, "up") + 0.15, rgb=S.good),
    ], t_in=L(9) - 0.2, size=230, rail_w=12))
    cam.block(L(9) + 0.45, hx, hy, BW, BH)
    cam.block(E(9) + 0.4, hx, hy, BW, BH, zoom=1.04)

    # ============================================================ end_card(): the whole board
    end_card(film, doc, "THE FILM KIT", (XS[0] - 1850, YS[0] - 950, XS[3] + 1850, YS[1] + 950), t_move=W(10, "whole") + 0.5,
             sub="FILMS/_KIT/README.MD", fmt="long", rgb=kit.GOLD)
    film.fade_out = 0.6                           # (a real long film keeps the engine's 2.2 s fade to black)
    return film
