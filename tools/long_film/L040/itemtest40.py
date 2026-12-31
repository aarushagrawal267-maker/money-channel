"""render a few items on plain clay colour: python3 itemtest.py out.png"""
import sys, pathlib
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts"); sys.path.insert(0, "/home/user/money-channel/films/_kit")
sys.path.insert(0, "/home/user/money-channel/films/L040_amul")
import skia, items as I
W, H = 1600, 900
surf = skia.Surface(W, H)
with surf as c:
    c.clear(skia.Color(116, 94, 74))
    c.scale(0.5, 0.5)
    for it in eval(sys.argv[2]):
        it.draw(c, None, 50.0)
surf.makeImageSnapshot().save(sys.argv[1], skia.kPNG)
