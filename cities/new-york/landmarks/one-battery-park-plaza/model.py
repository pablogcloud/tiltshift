"""One Battery Park Plaza · 24 State Street, also 24 Whitehall Street.

Local +X runs east from State Street to Whitehall, +Y north to Bridge Street.
The bronze curtain wall rises straight to a tall blank screen around a sunken roof.
"""
from art import glass, leaf, metal, pavers, rectangle, room_window, warm

HX, HY = 30.87, 16.98           # half of the surveyed footprint
PLAN = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
SHOP, ATTIC, DECK, WALK, RIM = 9.0, 136.2, 136.6, 146.1, 147.05
ROWS = 33
LOUVERS = (10, 11)              # vented middle bays, seen on State Street

PLACE = dict(name="One Battery Park Plaza", at=[-74.0137728, 40.7033804], angle=-1.54,
             group="tower", order=128, detail=84, view=[0, 0, 72, 17.3, 57, 128],
             anchor=[0, 0, 150.9], replace=[[0, 0, 20, 12]])

BRONZE = metal("574e49")
SHADE = metal("463f3c")
FRAME = "bbb7aa"
STEEL = "8d8c86"
BUFF = "c8bb9a"


def levels():
    """The two lowest office floors are taller than the rest."""
    z = [SHOP, SHOP+4.35, SHOP+8.7]
    h = (ATTIC-z[-1])/(ROWS-2)
    return z+[z[-1]+h*i for i in range(1, ROWS-1)]


def windows(m, w, bays, vents):
    step = w.length/bays
    zs = levels()
    for f, (z, top) in enumerate(zip(zs, zs[1:])):
        sill, h = z+.72, top-z-1.02
        for i in range(bays):
            s = step*(i+.5)
            if vents and f in LOUVERS and 0 < i < bays-1:
                pane = metal("393634")
            else:
                # Drawn blinds make some rooms paler by day.
                tint = "7d8386" if (i*i*31+f*f*17+i*f*13+f*7+bays*5) % 23 < 6 else "5f6e78"
                pane = room_window(tint, *w.pt(s, sill))
            if not m.detail:
                w.panel(s, sill, step*.87, h, pane, .06)
                continue
            # A wide sash of three lights between two narrow ones.
            for x, width, lights in ((-.352, .150, 1), (0, .505, 3), (.352, .150, 1)):
                c, width = s+x*step, width*step
                w.panel(c, sill, width, h, FRAME, .05)
                bar = .11
                size = (width-bar*(lights+1))/lights
                w.panel(c, sill+bar, width-2*bar, .46, pane, .1)
                for k in range(lights):
                    w.panel(c-width/2+bar+size/2+k*(size+bar), sill+.68,
                            size, h-.68-bar, pane, .1)


def crown(m, w, bays):
    """Blank bronze sheets between upright ribs, over a plain belt."""
    step = w.length/bays
    for i in range(bays):
        s = step*(i+.5)
        for x, width in ((-.352, .15), (0, .505), (.352, .15)):
            w.panel(s+x*step, ATTIC+1.35, width*step, RIM-ATTIC-2.0, SHADE, .06)
        if m.detail:
            for x in (-.265, 0, .265):
                w.box(s+x*step, ATTIC+1.35, .22, .3, RIM-ATTIC-2.0, BRONZE, .15)


def street(m):
    """Glazing set back behind the piers. The tower's weight reaches the plaza."""
    back = 1.25
    inner = rectangle(0, 0, 2*(HX-back), 2*(HY-back))
    m.prism(inner, -1.2, SHOP, SHADE, cap=False)
    m.quad(*[(x, y, SHOP) for x, y in PLAN[::-1]], BRONZE)
    walls = m.walls(PLAN)
    for side, (w, n) in enumerate(zip(walls, (7, 4, 7, 4))):
        step = w.length/n
        for i in range(n+1):
            wide = 1.5
            if i in (0, n):
                # Each corner pier belongs to one wall only.
                if i == 0:
                    m.box(*w.xy(wide/2, -wide/2), -1.2, wide, wide, SHOP+1.2,
                          BRONZE, w.angle, top=False, bottom=False)
                continue
            w.box(step*i, -1.2, 1.05, back, SHOP+1.2, BRONZE, -back/2, top=False)
        for i in range(n):
            s = step*(i+.5)
            entry = (side == 3 and i == 1) or (side == 1 and i in (1, 2))
            service = side == 2 and i in (1, 2, 5) or side == 0 and i in (3, 4)
            pane = warm("8b7864") if entry else metal("4e4a48") if service else glass("71868d")
            width = step-1.5
            w.panel(s, .9, width, 7.1, pane, -back+.06)
            if m.detail:
                rows = 6 if service else 1
                for k in range(rows):
                    z = 1.7+k*.7 if service else 4.35
                    w.panel(s, z, width, .1 if service else .22, STEEL if service else BRONZE, -back+.12)
                if not service:
                    for x in (-1/6, 1/6):
                        w.panel(s+x*width, .9, .12, 7.1, FRAME, -back+.12)
            if entry:
                # Plain door surround without its building name.
                w.box(s, .85, 3.3, .9, 2.85, metal("77706a"), -back+.5)
                w.panel(s, .95, 2.7, 2.2, warm("a18a6d"), -back+1.0)


def plaza(m):
    """Raised granite terraces at both ends, each with one lower step."""
    stone, edge = pavers("a9a59d"), "918e88"
    west = [(-HX+1.3, 17), (-41, 17), (-41, -2.5), (-43, -3.5), (-43, -15.4), (-HX+1.3, -15.4)]
    east = [(HX-1.3, -16.6), (45.8, -16.6), (45.8, -3), (41, -2), (41, 17.6), (HX-1.3, 17.6)]
    m.prism(west, -1.2, .85, edge, stone)
    m.prism(east, -1.2, .85, edge, stone)
    m.box(-41.6, 7.2, -1.2, 1.2, 19.4, 1.62, edge, bottom=False)
    m.box(42, 7.8, -1.2, 2, 19.6, 1.62, edge, bottom=False)
    for x, y, w, d in ((-38.6, 14.6, 4.2, 3.6), (-41.2, -9.6, 2.6, 9.6),
                       (39, 16.3, 3.4, 1.9), (44, -9.8, 2.6, 10)):
        m.box(x, y, .85, w, d, .55, edge, bottom=False)
        m.box(x, y, 1.4, w-.6, d-.6, .7, leaf("5f7b4b"), bottom=False)


def fan(m, x, y, z, r, h):
    n = 14 if m.detail else 8
    m.column(x, y, z, r, h, "b3b4ae", n, cap="3f4547")
    if m.detail:
        for a in (0, .785, 1.571, 2.356):
            m.box(x, y, z+h+.03, 2*r-.3, .26, .07, "8f9695", a, bottom=False)
        m.column(x, y, z+h+.1, r*.2, .16, "c0c1bb", 8)


def roof(m):
    # The walkway leaves a notch where the west plant room meets the screen.
    lip = rectangle(0, 0, 2*(HX-.55), 2*(HY-.55))
    well = [(-27, -13), (27.2, -13), (27.2, 13.6), (-1.6, 13.6),
            (-1.6, 16.1), (-18, 16.1), (-18, 13.6), (-27, 13.6)]
    m.cap(PLAN, RIM, metal("7c736c"), holes=[lip])
    m.sides(lip[::-1], WALK, lip[::-1], RIM, BRONZE)
    m.cap(lip, WALK, "6a5650", holes=[well])
    m.sides(well[::-1], DECK, well[::-1], WALK, "8a8378")
    m.cap(well, DECK, BUFF)
    if m.detail:
        for i in range(-13, 14):
            x = i*2.2
            m.box(x, -14.7, WALK, .2, 3.4, .1, "93796f", bottom=False)
            if not -18.6 < x < -1:
                m.box(x, 15, WALK, .2, 2.7, .1, "93796f", bottom=False)
        for i in range(-5, 7):
            for x, wide in ((-28.6, 3.2), (28.7, 3)):
                m.box(x, i*2.2, WALK, wide, .2, .1, "93796f", bottom=False)

    def block(x, x2, y, y2, z, top, side, cap=None):
        m.box((x+x2)/2, (y+y2)/2, z, x2-x, y2-y, top-z, side, top=cap, bottom=z > DECK+1.5)

    # Plant rooms
    block(-17.95, -1.65, 5, 16.05, DECK, 145.3, "a29c91", "b1aca3")
    block(-17, -11.6, 3, 5, DECK, 140, "a29c91", BUFF)
    block(-1.6, 9.2, 5.4, 13.55, DECK, 142.3, "a29c91", BUFF)
    block(12, 27.15, -12.95, 13.55, DECK, 137.9, "9b9688", BUFF)
    if m.detail:
        block(-17.95, -1.65, 5, 5.35, 145.3, 146, "a29c91")
        for x, y, z in ((-14.4, 12.2, 145.3), (-14.4, 8.2, 145.3), (1.8, 9.9, 142.3)):
            m.column(x, y, z, .9, 1.35, "77766f", 10)
        # Small condensers on the west deck
        for x, y in ((-14.7, -8.4), (-18.6, -7.5), (-14.7, -4.7)):
            m.box(x, y, DECK, 2.35, 1.3, 1.6, "aeb0ab", bottom=False)
    # Three-cell cooling tower
    block(-1, 9.9, -12.7, 5.3, DECK, 145.2, "85877f", "b9b8ae")
    for y in (2.1, -3.8, -9.7):
        fan(m, 4.45, y, 145.2, 2.35, .95)
    if m.detail:
        for z in range(138, 145, 2):
            for x in (-1.04, 9.94):
                m.box(x, -3.7, z, .1, 17.6, .7, "5f625e", bottom=False)
    # Two drum tanks on a steel stand
    for y in (4.3, 10.6):
        m.column(17.2, y, 140.8, 2.5, 5, "a3977f", 16 if m.detail else 10, cap=False)
        m.column(17.2, y, 145.8, 2.5, .4, "cdbb94", 16 if m.detail else 10, upper=.3)
        m.box(17.2, y, 137.9, 3, 3, 2.9, "5e5c58", bottom=False, top=False)
    block(13, 13.8, 3, 13.4, 137.9, 143, STEEL)
    block(23.6, 26.3, 4.2, 13.4, 137.9, 140.8, "aaa99f")
    # Raised two-fan cooler, the highest point
    block(13.7, 22, -12, .1, 143.5, 143.9, STEEL)
    for x in (14.1, 21.6):
        for y in (-11.6, -.3):
            m.box(x, y, 137.9, .35, .35, 5.6, STEEL, top=False, bottom=False)
    block(14.3, 21.7, -8.4, -1.5, 143.9, 150.1, "b2b8b7", "c5cac7")
    for x in (16.2, 19.8):
        fan(m, x, -4.9, 150.1, 1.55, .5)
    if m.detail:
        for y in (-8.44, -1.46):
            for z in (144.6, 146.4, 148.2):
                m.box(18, y, z, 6.8, .08, 1.2, "6e7879", bottom=False)
    # Window-washing davits at the east walkway
    for y in (-1.5, -6.6):
        m.box(28, y, WALK, .3, .3, 3.9, "c9c8c0", bottom=False)
        m.box(28.6, y, WALK+3.6, 1.5, .3, .3, "c9c8c0")


def build(m):
    street(m)
    plaza(m)
    m.sides(PLAN, SHOP, PLAN, RIM, BRONZE)
    for side, (w, bays) in enumerate(zip(m.walls(PLAN), (7, 4, 7, 4))):
        windows(m, w, bays, side == 3)
        crown(m, w, bays)
    roof(m)
