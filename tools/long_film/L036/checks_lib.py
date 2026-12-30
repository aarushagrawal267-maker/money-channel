import math, kit
W, H = 1920, 1080
S = W / 3840.0
CAP = 0.636
def _tfc(it, res, t):
    """(stage 2) items whose texts move (Slip, StepLabel, FaceCard ...) take the time: texts_for_check(res, t)"""
    try:
        return it.texts_for_check(res, t=t)
    except TypeError:
        return it.texts_for_check(res)


def visible_texts(film, res, t):
    out = []
    cam = film.camera(t)
    cx, cy, z, rot = cam
    k = z * S
    for it in film.items:
        if not it.visible(t) or t < it.t_in:
            continue
        try:
            a = it.fade(t)
        except Exception:
            a = 1.0
        if a <= 0.05:
            continue
        if isinstance(it, kit.Num):
            s = it.text(it.value); size = it.size
        elif isinstance(it, kit.Txt):
            s = it.text; size = it._size(res)
        elif hasattr(it, "texts_for_check") and t >= it.t_in + 0.6 and not (
                getattr(it, "type_out", None) is not None and t >= it.type_out + 0.5):    # (stage 4) its type faded
            for (s2, size2, font, (x, y)) in _tfc(it, res, t):
                dx, dy = x - cx, y - cy
                if abs(dx * k) < W / 2 and abs(dy * k) < H / 2:
                    out.append((it, s2))
            continue
        else:
            continue
        dx, dy = it.x - cx, it.y - cy
        if abs(dx * k) < W / 2 + 200 and abs(dy * k) < H / 2:
            out.append((it, s))
    return out
