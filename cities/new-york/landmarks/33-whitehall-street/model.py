"""33 Whitehall Street, a flush blue mirror sheared at every corner."""
from math import atan2, cos, sin

from art import edges, glass, metal, room_window, silvered, window

PLACE = dict(name="33 Whitehall Street", at=[-74.0126416, 40.7034], angle=0,
             group="tower", view=[-2, -1, 68, 17.85, 56, 122], detail=70,
             anchor=[0, 0, 129], replace=[[0, 0, 8, 8]])

# City footprint, counterclockwise. Vertices within 0.9 m of a straight run or
# a sheared corner are merged, so each facade is one plane.
PLAN = [(-18.58, -18.79), (24.92, -5.74), (26.97, -1.76), (22.20, 13.99),
        (18.33, 16.12), (-8.95, 16.04), (-10.94, 12.47), (-9.58, 7.11),
        (-25.03, 2.48), (-27.03, -1.27), (-22.37, -16.84)]
SOUTH, EAST, NORTH, WEST = 0, 2, 4, 9
TOP = 128.86                       # 422.77 ft in the city record
ROWS = 62                          # A vision and a spandrel light per storey
ROW = TOP/ROWS
BASE = 7                           # Rows beside the tall recessed entrances
YARD, HOUSE = 122.9, 126.9

SKIN = silvered("2f6d9c")
DEEP = silvered("1d3f58")
BAR = "7f9cb1"  # Matte, so the grid stays quiet at night
RIM = metal("d3dde2")
DARK = metal("2b3136")
STEEL = metal("b3b9ba")
GRAVEL = "a3927d"
TILT = atan2(13.05, 43.5)          # Pearl Street frontage

# Recessed bays, as (first pane, last pane) from the start of each wall.
BAYS = {WEST: [(2, 5), (7, 10)],
        SOUTH: [(21, 24), (26, 29), (1, 4), (6, 9)]}


def inset(ring, d):
    """Offset every wall inward by d and rejoin at the corners."""
    out = []
    for (px, py), (x, y), (qx, qy) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        a, b = atan2(y-py, x-px), atan2(qy-y, qx-x)
        k = d/(1+cos(b-a))
        out.append((x-k*(sin(a)+sin(b)), y+k*(cos(a)+cos(b))))
    return out


def recess(m, wall, step, first, last):
    """A lobby bay set behind the skin, framed by the piers beside it."""
    a, b, back, top = first*step, last*step, -1.5, BASE*ROW
    mid, width = (a+b)/2, b-a
    wall.panel(mid, 0, width, top, DEEP, back)
    m.quad(wall.pt(a, 0, back), wall.pt(a, 0), wall.pt(a, top), wall.pt(a, top, back), SKIN)
    m.quad(wall.pt(b, 0), wall.pt(b, 0, back), wall.pt(b, top, back), wall.pt(b, top), SKIN)
    m.quad(wall.pt(a, top, back), wall.pt(a, top), wall.pt(b, top), wall.pt(b, top, back), DARK)
    # Lobby light stays in the door lights, below a dark tall screen.
    wall.panel(mid, .15, width-.5, 2.6, window("6d8391"), back+.05)
    if m.detail:
        for row in range(1, BASE):
            wall.panel(mid, row*ROW+.75, width, .08, BAR, back+.09)
        for i in range(1, last-first):
            wall.panel(a+i*step, 0, .07, top, BAR, back+.1)
        wall.box(mid, 2.95, width, 1.1, .2, BAR, back+.6)


def facade(m, side, wall):
    panes = max(3, round(wall.length/1.48))
    step = wall.length/panes
    bays = sorted(BAYS.get(side, []))
    split = BASE*ROW if bays else 0
    wall.panel(wall.length/2, split, wall.length, TOP-split, SKIN, 0)
    # Piers between the recesses carry the skin to the pavement.
    runs, start = [], 0
    for first, last in bays:
        runs.append((start, first))
        recess(m, wall, step, first, last)
        start = last
    runs.append((start, panes))
    if bays:
        for a, b in runs:
            wall.panel((a+b)*step/2, 0, (b-a)*step, split, SKIN, 0)
    # Bury the skirt so gently sloping ground never opens a gap.
    wall.panel(wall.length/2, -1.5, wall.length, 1.5, DARK, 0)

    for row in range(1, ROWS):
        if not m.detail and row % 2:
            continue
        height = .085 if m.detail else .17
        if row >= BASE or not bays:
            wall.panel(wall.length/2, row*ROW-height/2, wall.length, height, BAR, .05)
        else:
            for a, b in runs:
                wall.panel((a+b)*step/2, row*ROW-height/2, (b-a)*step, height, BAR, .05)
    for i in range(1, panes):
        if not m.detail and i % 3:
            continue
        inside = any(first <= i <= last for first, last in bays)
        z = split if inside else 0
        wall.panel(i*step, z, .06 if m.detail else .1, TOP-z, BAR, .06)
    # Slim bright joint at each fold of the skin.
    wall.panel(.06, 0, .12, TOP, "a4bac8", .07)
    wall.panel(wall.length-.06, 0, .12, TOP, "a4bac8", .07)

    # One occupied room spans two lights in the vision row of a storey.
    for row in range(BASE+1, ROWS-3, 2):
        for i in range(0, panes-1, 2):
            s, z = (i+1)*step, row*ROW
            paint = room_window("4c8fbd", *wall.pt(s, z))
            if paint.kind == 67:
                wall.panel(s, z+.1, 2*step-.16, ROW-.2, paint, .035)


def bridge_street(m, wall):
    """Service door near the Broad Street end of the north face."""
    wall.panel(5.7, 0, 7.4, 4.6, DARK, .11)
    if m.detail:
        for j in range(1, 11):
            wall.panel(5.7, j*.42, 7.2, .05, metal("4b5358"), .14)
        wall.box(5.7, 4.6, 7.8, .35, .3, BAR, .12)
        # Louvred intake in the row above the low neighbour.
        wall.panel(5.7, 3*ROW+.15, 2.7, ROW-.3, DARK, .1)


def fan(m, x, y, z, r, height=.55):
    n = 16 if m.detail else 8
    m.column(x, y, z, r, height, STEEL, n, cap="394146")
    if m.detail:
        for j in range(8):
            a = j*.7854
            m.quad((x+.2*r*cos(a), y+.2*r*sin(a), z+height+.05),
                   (x+.92*r*cos(a-.13), y+.92*r*sin(a-.13), z+height+.05),
                   (x+.92*r*cos(a+.13), y+.92*r*sin(a+.13), z+height+.05),
                   (x+.2*r*cos(a+.4), y+.2*r*sin(a+.4), z+height+.05), "77827f")
        m.column(x, y, z+height+.06, r*.2, .12, STEEL, 8)


def roof(m):
    # The skin rises past a sunken service yard as an open screen.
    inner = inset(PLAN, .5)
    m.cap(PLAN, TOP, RIM, holes=[inner[::-1]])
    m.sides(inner[::-1], YARD, inner[::-1], TOP, metal("65727a"))
    m.cap(inner, YARD, "535754")
    # Broad tan plant roof wraps three sides of the central well.
    house = [(-3.5, -11.6), (4.2, -9.4), (.6, 7.2), (8, 9.2), (11.6, -6),
             (20, -3.6), (16.6, 14.2), (-8.2, 14.2), (-9, 7)]
    m.prism(house, YARD, HOUSE, "827a70", cap=GRAVEL)
    m.box(6.7, -3.2, YARD, 5.6, 4.2, 1.6, "8f8475", TILT, bottom=False)
    m.column(5.1, 3.2, YARD, 3.3, 2.3, STEEL, 20 if m.detail else 10, cap=False)
    m.column(5.1, 3.2, YARD+2.3, 3.3, .7, metal("8b938f"),
             20 if m.detail else 10, upper=.35)
    # Two pairs of cooling cells beside the Pearl Street parapet.
    for x, y in ((-18.6, -10.7), (-12.4, -8.8)):
        m.box(x, y, YARD, 5.9, 4.4, 3.3, metal("bfc2bb"), TILT, bottom=False)
        for d in (-1.42, 1.42):
            fan(m, x+d*cos(TILT), y+d*sin(TILT), YARD+3.3, 1.22)
    # Slatted platform behind the Whitehall end.
    m.box(-16.4, -.9, YARD+1.8, 12.4, 5.4, .3, metal("747d7c"), TILT)
    # Air handlers on the eastern plant roof, below the screen top.
    m.box(14.2, 1.7, HOUSE, 2.9, 3.4, 1.45, STEEL, TILT, bottom=False)
    m.box(14.9, -1.9, HOUSE, 2.7, 2.2, 1.2, STEEL, TILT, bottom=False)
    m.box(12, 12.3, HOUSE, 6, 2.2, .45, metal("7b8280"), bottom=False)
    if m.detail:
        for j in range(12):
            u = (j-5.5)*1.03
            m.box(-16.4+u*cos(TILT), -.9+u*sin(TILT), YARD+2.11, .22, 5.2, .08,
                  "a8adaa", TILT, bottom=False)
        for j in range(4):
            y = 1.9-j*.42
            m.beam((15.8, y, HOUSE+.55), (18.6, y+.75, HOUSE+.55), .13, RIM, 5)
        m.beam((-9.6, -8.1, YARD+2.4), (-6.7, -7.2, YARD+2.4), .28, STEEL, 6)
        m.column(-1.4, 2.2, HOUSE, .55, .9, "d8d8d2", 10, upper=.3)
        for x, y in ((-6.2, 12.6), (-2.4, 12.8), (-1.1, 12.8), (3.4, 12.5)):
            m.box(x, y, HOUSE, .7, .7, .5, "c9c4b4", bottom=False)
        m.box(2.7, 9.8, HOUSE, 11, .22, .5, "766d61", TILT*.9, bottom=False)
        # Low curb at the edge of the plant roof.
        for a, b in edges(house):
            w = m.wall(a, b)
            w.box(w.length/2, HOUSE, w.length, .22, .28, "b9ac99", -.11)


def build(m):
    walls = m.walls(PLAN)
    for side, wall in enumerate(walls):
        facade(m, side, wall)
    bridge_street(m, walls[NORTH])
    roof(m)
