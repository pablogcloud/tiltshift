"""A folded brick hotel tower with a stepped west crest over a walled podium."""
from math import cos, sin, tau

from art import brick, glass, lit, metal, room_window, warm

PLACE = dict(name="New York Marriott Downtown", at=[-74.014344402, 40.709436688], angle=0,
             group="tower", order=181, detail=84, view=[-6, 4, 58, 17.75, 55, 66],
             anchor=[-11, 9, 117], replace=[[0, -.1, 9, 9]])

CLAY, SEAM, COPING = brick("c48f6c"), "9c7157", "d3ad8f"
SLATE, PANEL, ROOF = brick("5c5c59"), "30343a", "aaa195"
STEEL, IVORY = metal("aeb4b5"), "e2ded2"
PANE = "46586b"

# Local metres. Tower and roof tiers follow the city's surveyed roof planes.
SW, FOLD, SE, EAST = (-28.9, -3.7), (-14, -4.6), (1.7, -9.4), (6.5, 7.1)
CORE_E, CORE_N, NOTCH = (-1.8, 9.6), (-1.6, 10.6), (-8.3, 12.6)
NORTH, NW = (-5.7, 22.8), (-18.8, 30.2)
TOWER = [SW, FOLD, SE, EAST, CORE_E, CORE_N, NOTCH, NORTH, NW]
CORE = [(-4, 2.4), CORE_N, NOTCH, (-7.6, 15.2), (-10.5, 16.1), (-13.6, 5.2)]
YARD = [(-24.9, 8.4), (-13.6, 5.2), (-10.5, 16.1), (-22.3, 17.1)]

# Outline, roof height, wall top, and which edges carry a parapet.
PODIUM = [
    ([(-25.5, -5.85), (-1.7, -19), SE, FOLD, (-25.1, -3.93)], 19.7, 20.7, (0,)),
    ([(-1.7, -19), (12.6, -26.9), (14.9, -20.1), (16.7, -13.9), SE], 18.1, 20.7, (0, 1)),
    ([(12.6, -26.9), (18.8, -30.2), (21.2, -22.1), (19.1, -21.3), (14.9, -20.1)], 13.4, 14.4, (0, 1)),
    ([(21.2, -22.1), (26.1, -6), (23.8, -5.3), (19.1, -21.3)], 19.3, 20.2, (0, 1)),
    ([SE, (16.7, -13.9), (14.9, -20.1), (19.1, -21.3), (23.8, -5.3), (19.6, -4.1), (4.5, .4)],
     23.6, 24.4, (0, 1, 2, 3, 4, 5)),
    ([(26.1, -6), (28.9, 3.4), (22.6, 6.95), (19.6, -4.1), (23.8, -5.3)], 14.2, 15.2, (0, 1)),
    ([(22.6, 6.95), (8.5, 14.9), EAST, (4.5, .4), (19.6, -4.1)], 16.9, 21, (0, 4)),
    ([(8.5, 14.9), NORTH, NOTCH, CORE_N, CORE_E, EAST], 20, 21, (0,)),
]

EAVES, FIRST, FLOORS = 107.5, 21.4, 32
STOREY = (106.2-FIRST)/FLOORS


def parapet(m, ring, z, top, sides):
    walls = m.walls(ring)
    for i in sides:
        w = walls[i]
        w.box(w.length/2, z, w.length, .4, top-z, CLAY, out=-.2, top=COPING)


def rooms(m, w, start, end, count):
    """Dark glazed ribbon with slate brick sills and separate hotel rooms."""
    width, mid = end-start, (start+end)/2
    w.panel(mid, FIRST, width, FLOORS*STOREY, PANEL, .07)
    pitch = width/count
    for floor in range(FLOORS):
        z = FIRST+floor*STOREY
        w.panel(mid, z, width, 1.08, SLATE, .24)
        for i in range(count):
            s = start+(i+.5)*pitch
            paint = room_window(PANE, *w.pt(s, z+1.1))
            if m.detail or paint.kind == 67:
                w.panel(s-pitch*.1, z+1.14, pitch*.74, STOREY-1.2, paint, .15)
            if m.detail:
                w.panel(s-pitch*.19, z+1.14, .09, STOREY-1.2, "22272c", .2)


def punched(m, w, s, width=2):
    """One brick-framed window on each storey."""
    for floor in range(FLOORS):
        z = FIRST+floor*STOREY+.9
        w.panel(s, z, width, 1.42, room_window(PANE, *w.pt(s, z)), .08)
        if m.detail:
            w.panel(s+width*.12, z, .09, 1.42, "22272c", .13)
            w.panel(s, z-.5, width+.9, .08, SEAM, .05)


def west_front(m, w):
    n = w.length
    edge = n*.165
    rooms(m, w, edge, n-edge, 7)
    for s in (edge*.52, n-edge*.52):
        punched(m, w, s, 2.3)
    # Tall lobby glazing, white piers and a louvred plant level.
    left, right = edge+.2, n-edge-.2
    bay = (right-left)/5
    for i in range(5):
        s = left+(i+.5)*bay
        for j, (z, h) in enumerate(((.5, 3.7), (4.4, 4.2), (8.8, 4.1))):
            shine = warm("8b6f50") if (i, j) in ((1, 0), (2, 0), (3, 0), (2, 1)) else glass("35485a")
            w.panel(s, z, bay-.1, h, shine, .08)
            if m.detail:
                for t in (-.17, .17):
                    w.panel(s+bay*t, z, .1, h, "23282d", .14)
        w.panel(s, 15.4, bay-.7, 2.7, "2a2826", .08)
        if m.detail:
            for k in range(6):
                w.panel(s, 15.6+k*.42, bay-.7, .1, "4a4643", .15)
    for i in range(6):
        s = left+i*bay
        w.box(s, 0, .5, .45, 12.95, IVORY, out=.18)
        if 0 < i < 5:
            w.panel(s, 15.4, .7, 2.7, IVORY, .12)
    for z in (4.2, 8.6):
        w.panel(n/2, z, right-left, .24, IVORY, .3)
    # The crest rises in two steps to a square attic opening.
    for width, z, top in ((n, EAVES, 108.6), (n*.72, 108.6, 110.7), (n*.47, 110.7, 113)):
        w.box(n/2, z, width, .6, top-z, CLAY, out=-.3, top=COPING)
    for out in (.08, -.68):
        w.panel(n/2, 109.6, 2.5, 2.5, SEAM, out)
        w.panel(n/2, 109.9, 1.9, 1.9, glass("8fa3b0"), out+(.07 if out > 0 else -.07))
    for i, tint in ((2, "b5383d"), (3, "32436f"), (4, "e6e6e0")):
        s = left+i*bay
        m.beam(w.pt(s, 7.4, .3), w.pt(s, 10.6, 3), .07, IVORY, 4)
        a, b = w.pt(s, 10.4, 2.85), w.pt(s, 8.6, 1.35)
        c, d = w.pt(s+.35, 6.9, 1.45), w.pt(s+.35, 8.6, 2.95)
        m.quad(a, b, c, d, tint)
        m.quad(d, c, b, a, tint)
    if m.detail:
        for s in (1.6, 3.6):
            w.panel(s, 1.4, .22, 1.9, lit("ffd9a0"), .16)


def seams(m, w, top, *, start=5.2, step=5.1):
    z = start
    while z < top-1:
        w.panel(w.length/2, z, w.length, .13, SEAM, .05)
        z += step


def tank(m, x, y):
    n = 16 if m.detail else 10
    m.column(x, y, EAVES, 2.05, 1.1, "655a50", 6, cap=False)
    m.column(x, y, 108.6, 2.35, 3.8, "a47d58", n, cap=False)
    m.column(x, y, 112.4, 2.5, 1.9, "bd9468", n, upper=0)
    if m.detail:
        for z in (109.4, 110.5, 111.6):
            m.column(x, y, z, 2.4, .1, "5b5048", n, cap=False)


def rooftop(m):
    m.prism(CORE, EAVES, 114.5, CLAY, ROOF)
    parapet(m, YARD, EAVES, 111.4, (0, 2))
    for x, y in ((-15.3, 13.1), (-16.9, 8.4)):
        tank(m, x, y)
    # Condenser bank beside the core, then plant on the podium roofs.
    tilt = -.29
    m.box(-12.4, 1.3, EAVES, 7, 1.9, 1.9, STEEL, tilt, bottom=False)
    m.box(-9.5, -2.5, EAVES, 5.2, 1.3, 1.1, "77736c", tilt, bottom=False)
    c, s = cos(tilt), sin(tilt)
    m.box(12.9, -8.6, 23.6, 11.6, 2.7, 2.5, STEEL, tilt, bottom=False)
    for i in range(6):
        u = (i-2.5)*1.85
        m.column(12.9+u*c, -8.6+u*s, 26.1, .8, .22, "4d5557", 10 if m.detail else 6)
    for x, y, w, d, h, tint in ((4.2, -13.2, 3, 2.6, 2.2, "c4b99f"), (4.7, -18.3, 3, 3.2, 2, STEEL),
                                (9.2, -15.5, 6.4, 1.1, 1.3, STEEL), (10, -20.2, 6, 1.1, 1.3, STEEL)):
        m.box(x, y, 18.1, w, d, h, tint, tilt, bottom=False)
    if not m.detail:
        return
    for x, y, w, d, h, tint in ((10, 8.4, 1.8, 5, 2.4, "9a684c"), (15, 6.2, 2.5, 3.4, 2, STEEL),
                                (18.2, 3.2, 1.8, 4.6, 2.3, "9a684c"), (10.4, 2.3, 6, 2, 1.8, "77787a")):
        m.box(x, y, 16.9, w, d, h, tint, tilt, bottom=False)
    for k in range(4):
        x, y = -13.9+k*1.5*c, 3.5+k*1.5*s
        m.column(x, y, EAVES, .12, 1.2, STEEL, 5)
        m.column(x, y, EAVES+1.2, .25, .4, "e1e1dc", 8, upper=.62)
    for k in range(3):
        m.box(7.6+k*2.2, -18+k*-.5, 18.1, 1.1, 1.6, 1.8, STEEL, tilt, bottom=False)
    for x, y in ((-24.5, -1.4), (-3.6, -4), (1.8, 2.1), (-13, 24.6)):
        m.column(x, y, EAVES, .28, .9, "d1cdc2", 7)


def build(m):
    m.prism(TOWER, -2, EAVES, CLAY, ROOF)
    walls = m.walls(TOWER)
    south, southeast, east, notch, _, _, stem, north, west = walls
    west_front(m, west)
    # The long sides run almost to the street corner and end in brick piers.
    rooms(m, south, .7, south.length-1.5, 4)
    rooms(m, southeast, .25, southeast.length-1.5, 5)
    rooms(m, north, 1.5, north.length-.7, 4)
    edge = 3.1
    rooms(m, east, edge, east.length-edge, 3)
    for s in (edge/2, east.length-edge/2):
        punched(m, east, s, 1.8)
    punched(m, notch, notch.length*.3)
    punched(m, notch, notch.length*.7)
    punched(m, stem, stem.length*.68)
    parapet(m, TOWER, EAVES, 108.6, (0, 1, 2, 3, 6, 7))

    for ring, roof, top, sides in PODIUM:
        m.prism(ring, -2, roof, CLAY, ROOF)
        parapet(m, ring, roof, top, sides)
    if m.detail:
        for tier, side in ((0, 0), (1, 0), (2, 0), (2, 1), (3, 0), (5, 0), (5, 1), (6, 0), (7, 0)):
            seams(m, m.walls(PODIUM[tier][0])[side], PODIUM[tier][2])
        for w, top in ((north, FIRST), (west, 2)):
            seams(m, w, top)
        for z in (5.2, 10.3, 14.3, 19.6):
            for s in (2.9, west.length-2.9):
                west.panel(s, z, 5.6, .13, SEAM, .05)

    # Quiet service openings. Their exact arrangement is estimated.
    carlisle, washington, albany = (m.walls(PODIUM[1][0])[0], m.walls(PODIUM[3][0])[0],
                                    m.walls(PODIUM[7][0])[0])
    for s in (4, 9.4):
        carlisle.panel(s, .2, 4, 4.2, "494b4b", .09)
    for s in (4, 8.6, 13.2):
        washington.panel(s, .5, 3.4, 3.3, glass("394a58"), .09)
    albany.panel(8, .2, 2.6, 3, glass("394a58"), .09)
    albany.box(8, 3.2, 3.6, 1.6, .3, "2b3038", out=.8)
    rooftop(m)
