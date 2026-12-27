"""Pier 11 shed on Atlantic Basin, Red Hook. Three long gables under corrugated
metal, blue cargo doors along the wharf and an open truck dock on the land side.

Local x runs north-east along the basin, y points across the wharf to the water.
Heights are above the wharf paving.
"""
from math import cos, pi, sin
from art import glass, lit, metal, room_window, standing_seam

L = 170.9                      # half length, city footprint
WATER, EDGE = 26.25, -26.25    # basin wall and outer line of the truck dock
SPAN = 15.24                   # three equal 50 ft gables
DOCK = WATER-3*SPAN            # wall behind the open dock
EAVE, RIDGE = 7.7, 10.0        # estimate, city roof height
LIP = EAVE-(RIDGE-EAVE)*(DOCK-EDGE)/(SPAN/2)
FLOOR = 1.15                   # truck dock
BAYS = 28
BAY = 2*L/BAYS
QUAY = 35.5                    # bulkhead line from city hydrography

SHADED = standing_seam("9b9d9c")
ROOF = standing_seam("bbb7ac")
SKIN = standing_seam("b3b6b4")
BASE = "a5a29a"
BLUE = "2f64a4"
DOOR = metal("356fb2")
SHUTTER = metal("8f979b")
DOCKWALL = "5f8fae"
PANEL = "dfdccf"               # translucent sheets in the roof
SEAL = "ebe9e2"                # pale bands over the expansion joints
RUST = "8d6a55"
STEEL = metal("7c8283")
VENT = metal("5d6263")
DUCT = metal("a9afb0")
CONCRETE = "b3aea3"
TIMBER = "75644f"
IRON = metal("6a4a3e")
POLE = "7d6a55"

PLACE = dict(name="Red Hook Pier 11", at=[-74.0110087, 40.6816567], angle=48.237,
             group="building", view=[-20, 0, 4, 17.0, 55, 178], detail=90, anchor=[0, 0, 12],
             replace=[[0, 0, 338, 49]])


def bay(i):
    return -L+BAY*(i+.5)


def slopes():
    """Low and high edge of every roof plane, from the basin to the dock."""
    for k in range(3):
        top = WATER-SPAN*(k+.5)
        yield WATER-SPAN*k, EAVE, top, SHADED
        yield (EDGE, LIP, top, ROOF) if k == 2 else (WATER-SPAN*(k+1), EAVE, top, ROOF)


def sheet(m, x, w, slope, s, t, paint, lift):
    """A patch on a roof plane, from fraction s to t of the way to the ridge."""
    low, z, top, _ = slope
    (y0, z0), (y1, z1) = [(low+(top-low)*q, z+(RIDGE-z)*q+lift) for q in (s, t)]
    a, b = (x-w/2, x+w/2) if y1 > y0 else (x+w/2, x-w/2)
    m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), paint)


def roof(m):
    for slope in slopes():
        sheet(m, 0, 2*L+.5, slope, 0, 1, slope[3], 0)
        shade = slope[3] is SHADED
        # The long plane over the dock has its sheets near the ridge.
        s, t = (.42, .62) if slope[0] == EDGE else (.36, .72)
        for i in range(BAYS):
            sheet(m, bay(i), 2.1, slope, s, t, "b7b7b2" if shade else PANEL, .07)
        for i in (BAYS-5, BAYS-16):
            sheet(m, -L+BAY*i, .8, slope, .01, .99, "8e9090" if shade else SEAL, .12)
    for k in range(3):
        y = WATER-SPAN*(k+.5)
        for i in range(0, BAYS, 2):
            m.box(bay(i)+BAY/2, y, RIDGE-.2, 3, .6, .55, VENT, bottom=False)
    for k in (1, 2):
        m.box(0, WATER-SPAN*k, EAVE-.1, 2*L, .42, .2, RUST, bottom=False)
        # Slim stacks beside the valley toward the south end.
        for i in range(1, 11, 2):
            m.column(bay(i), WATER-SPAN*k-1.1, EAVE+.2, .14, 1.7, DUCT, 8 if m.detail else 4)
    for x, y in ((112, 1.2), (28, 1.4), (-82, 1.2)):
        n = 12 if m.detail else 6
        m.column(x, y, 9.1, .42, .75, DUCT, n, cap=False)
        m.dome(x, y, 9.85, .72, .6, DUCT, n, 3 if m.detail else 1)


def end(m, a, b):
    """One gable end. The wall walks past three equal bays."""
    w = m.wall(a, b)
    w.panel(w.length/2, 0, w.length, .75, BASE, .06 if m.detail else 0)
    w.panel(w.length/2, .75, w.length, EAVE-.75, SKIN, 0)
    for k in range(3):
        s = SPAN*k
        m.tri(w.pt(s, EAVE), w.pt(s+SPAN, EAVE), w.pt(s+SPAN/2, RIDGE), SKIN)
    return w


def shutter(m, w, s, z, width, h, paint):
    w.panel(s, z, width, h, paint, .09)
    if m.detail:
        w.box(s, z+h, width+.5, .3, .3, STEEL, .12)
        for side in (-1, 1):
            w.box(s+side*(width/2+.12), z, .24, .22, h, STEEL, .1)


def walls(m):
    south = end(m, (-L, WATER), (-L, DOCK))
    north = end(m, (L, DOCK), (L, WATER))
    shutter(m, south, SPAN*1.27, .05, 5.5, 6, SHUTTER)
    shutter(m, north, SPAN*1.5, .05, 6, 5.8, glass("33393d"))
    shutter(m, north, SPAN*.5, .05, 4.6, 4.6, SHUTTER)
    south.panel(SPAN*.61, .1, 1, 2.3, STEEL, .1)
    for s in (2.56, 2.88):
        p = south.pt(SPAN*s, 1.3)
        south.panel(SPAN*s, 1.3, 2.1, 1.25, room_window("4d5d67", *p), .1)

    # Tall blue doors to the wharf, one opening in each structural bay.
    w = m.wall((L, WATER), (-L, WATER))
    w.panel(L, 0, 2*L, .75, BASE, 0)
    w.panel(L, .75, 2*L, EAVE-.75, SKIN, 0)
    for i in range(BAYS):
        s = BAY*(i+.5)
        w.panel(s, .1, 5.4, 5.5, DOOR if i % 9 != 4 else SHUTTER, .1)
        if m.detail:
            w.box(s, 5.65, 6.3, .3, .28, BLUE, .15)
            w.box(s, .1, .14, .1, 5.5, BLUE, .12)
            for side in (-1, 1):
                w.box(s+side*2.8, .1, .2, .2, 5.55, BLUE, .1)
    if m.detail:
        w.box(L, EAVE-.18, 2*L, .24, .2, STEEL, .14)


def dock(m):
    """The sheltered loading platform. Trucks back up to its open side."""
    y, depth = (DOCK+EDGE+.7)/2, DOCK-EDGE-.7
    m.box(0, y, 0, 2*L, depth, FLOOR, CONCRETE, bottom=False)
    # Underside of the long roof plane, kept just clear of the roof sheets.
    m.quad((-L, DOCK, EAVE-.25), (L, DOCK, EAVE-.25), (L, EDGE, LIP-.25), (-L, EDGE, LIP-.25), "8b9092")
    m.box(0, EDGE+.05, LIP-.42, 2*L+.5, .2, .4, STEEL)
    w = m.wall((-L, DOCK), (L, DOCK))
    w.panel(L, FLOOR, 2*L, EAVE-FLOOR-.25, DOCKWALL, 0)
    for i in range(BAYS):
        s = BAY*(i+.5)
        if i < 2:                     # offices at the south end
            for d, width in ((-3.6, 2.4), (.4, 3.4), (4, 1.6)):
                w.panel(s+d, 2.2, width, 1.2, room_window("52636d", *w.pt(s+d, 2.2)), .07)
        else:
            shutter(m, w, s, FLOOR+.02, 3.66, 3.5, SHUTTER)
        if i % 3 == 1:
            m.box(bay(i), DOCK-2.2, EAVE-1.35, .9, .3, .14, lit("ffe3b4"))
            m.light(bay(i), EDGE-3.5, 1, 5.5, "ffd09a")
    for i in range(BAYS+1):
        x = -L+.2+(2*L-.4)*i/BAYS
        m.box(x, EDGE+1.05, FLOOR, .26, .26, LIP-FLOOR-.05, STEEL, bottom=False, top=False)
        if m.detail:
            m.box(x, EDGE+1.05, FLOOR, .5, .5, .9, CONCRETE, bottom=False)
            y0, z0 = DOCK, EAVE-.35
            m.beam((x, y0, z0), (x, EDGE+.3, LIP-.3), .12, STEEL, 4)
            if i < BAYS:
                for d in (.25, .5, .75):
                    m.box(x+BAY*d, EDGE+.62, .35, .3, .16, .65, "2e3233", bottom=False)
    # Steps up to the south end of the platform.
    if m.detail:
        for j in range(6):
            m.box(-L-.16-.32*j, y-.4, 0, .32, 5, FLOOR*(6-j)/7, "9a8d7a", bottom=False)
    else:
        m.box(-L-.9, y-.4, 0, 1.8, 5, FLOOR*.5, "9a8d7a", bottom=False)
    # Swan-neck ducts through the dock roof.
    for x in (-151, -148, -128.5, -114, -96, -92.5):
        y = EDGE+3.4
        n, steps = (10, 5) if m.detail else (5, 2)
        bottom = LIP+(RIDGE-LIP)*3.4/(WATER-SPAN*2.5-EDGE)
        m.column(x, y, bottom-.1, .42, 1.35, DUCT, n, cap=False)
        path = [(x, y-.95+.95*cos(pi*.5*q/steps), bottom+1.2+.95*sin(pi*.5*q/steps)) for q in range(steps+1)]
        m.rail(path+[(x, y-1.7, bottom+2.15)], .42, DUCT, n)


def wharf(m):
    """Timber stringpiece and bollards along the bulkhead."""
    m.box(-3, QUAY-.55, -.35, 424, .5, .7, TIMBER, bottom=False)
    for i in range(18):
        x = -208+24.1*i
        n = 10 if m.detail else 5
        m.column(x, QUAY-1.7, -.2, .34, .75, IRON, n, .26, cap=False)
        m.column(x, QUAY-1.7, .55, .42, .28, IRON, n, .36)
    # Floodlight brackets above the cargo doors.
    for i in range(BAYS):
        x = bay(i)+BAY/2
        if i == BAYS-1:
            continue
        m.beam((x, WATER-.4, EAVE+.1), (x, WATER+.75, EAVE+.95), .05, STEEL, 4 if m.detail else 3)
        m.box(x, WATER+.85, EAVE+.8, .5, .35, .22, lit("fff0d2") if i % 4 == 1 else STEEL)
        if i % 4 == 1:
            m.light(x, WATER+4.2, 1.5, 6, "ffdcae")
    # Three timber floodlight masts beside the truck court.
    for x in (-169, -74, 21):
        y = EDGE-1.6
        m.column(x, y, -.2, .22, 13.2, POLE, 8 if m.detail else 4, .15)
        m.box(x, y, 12.4, 1.9, .18, .16, STEEL)
        for d in (-.6, .6):
            m.box(x+d, y-.25, 12.6, .7, .45, .6, STEEL)
            m.box(x+d, y-.5, 12.68, .56, .06, .44, lit("fff1d6"))
        m.light(x, y-7, 1, 8, "ffdfb2")


def build(m):
    roof(m)
    walls(m)
    dock(m)
    wharf(m)
