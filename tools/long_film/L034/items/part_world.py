HERE = pathlib.Path(__file__).resolve().parent

# ====================================================================== palette (morning light on Kota stone, steel, jute)
KOTA = (118, 134, 128)            # the floor: polished Kota stone slabs (blue-green-grey limestone)
GROUT = (78, 90, 86)
JUTE = (196, 166, 116)            # the relay runner (woven jute)
JUTE_DK = (138, 106, 66)          # its bound edge
STEEL = (204, 208, 210)           # the station trays (brushed stainless steel)
STEEL_HI = (246, 247, 248)
STEEL_LO = (118, 124, 128)
PLY = (214, 186, 138)             # the J / U boards (plywood, hand-painted)
PLY_EDGE = (166, 132, 86)
PAPER = (246, 242, 232)           # printed pages, slips, tags
INK = (28, 32, 36)                # type on the steel (dark ink)
MUTE = (84, 90, 96)               # notes, sources on the steel
DIMTXT = (164, 170, 174)          # LitTxt's unlit colour on the steel (faint, laid out)
GHOST = (176, 182, 186)           # unlit things on the steel (pale tiers, skeleton lines)
ACCENT = (232, 110, 18)           # THE accent: DABBA-CODE ORANGE (the paint the relay codes its carriers with)
ACCENT_DEEP = (176, 66, 0)        # orange as TYPE on the steel / paper
ACCENT_LT = (255, 172, 92)        # orange on the stone / jute
HILITE = (255, 214, 168)          # a pale orange marker band on paper (dark type on top)
CREAM = (240, 236, 224)           # type on the stone
WARM = (255, 222, 170)            # morning sun

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six rows (chapters), six stations per row
RY = 4200.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row
TRAY_W, TRAY_H = 3900.0, 1800.0    # a station tray
SW_W, SW_H = 3600.0, 1600.0        # its content box
TICKET_W, TICKET_H = 3000.0, 1500.0   # the J / U plywood boards
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the board columns: -5400 (left) and 32,400 (right)
FOLD_DX = 2600.0                   # the runner's folds lie this far beyond the board columns
RUN_W = 1300.0                     # the jute runner's width
SLAB = 1300.0                      # one Kota slab (world px)
EXTENT = (-12500.0, -3300.0, 39300.0, (NROW - 1) * RY + 3300.0)   # the world (floor) rect
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def fold_xy(ch):
    """centre x of the fold between row ch and row ch + 1"""
    return (X_RIGHT + FOLD_DX) if ch % 2 == 1 else (X_LEFT - FOLD_DX)
