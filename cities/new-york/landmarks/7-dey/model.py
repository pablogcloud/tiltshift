"""7 Dey Street: a dark masonry podium, staggered glass bays and an open loggia.

Local +X runs along the south lot line toward Broadway, +Y toward Dey Street.
The plan steps and the overhang above the corner subway pavilion come from
the footprint survey. That pavilion is a separate building and stays on the map.
"""
from art import brick, curtain, glass, metal, room_window, warm

PLACE = dict(name="7 Dey Street", at=[-74.0100214, 40.7104196], angle=-30.88,
             group="tower", detail=84, view=[4, -1, 74, 18.15, 54, 281],
             anchor=[-3, -4, 125], replace=[[3, -1, 16, 6]])

PODIUM = [(-20.22, -11.39), (26.74, -11.39), (26.70, 2.69), (-3.34, 2.66),
          (-3.39, 16.38), (-20.25, 16.32)]
WING = [(-20.25, 3), (-10, 3), (-10, 16.35), (-20.25, 16.32)]
TOWER = [(-12.5, -11.39), (24.9, -11.39), (24.9, 3.64), (18.6, 3.87),
         (18.6, 4.45), (12.05, 4.85), (12.05, 6.43), (1.15, 7.13),
         (1.10, 13.94), (-10, 13.94), (-10, 3), (-12.5, 3)]
GRADE, PODIUM_TOP, WING_TOP = 7.4, 26.4, 86.0
LOGGIA, DECK, TOP = 101.5, 107.8, 123.44
STONE = brick("444a53")
FRAME = metal("2c333b")
PALE = "c9ced1"
PANE = curtain("587d97")


def openings(m, w, first, last, z, floors, step, height, width):
    """Tall room windows. Distant dark panes merge down each column."""
    n = max(1, round((last-first)/width))
    pitch = (last-first)/n
    size = pitch*.56
    for k in range(n):
        s = first+pitch*(k+.5)
        if not m.detail:
            w.panel(s, z, size, step*(floors-1)+height, glass("4b6171"), .05)
        for j in range(floors):
            b = z+j*step
            pane = room_window("607c8e", *w.pt(s, b))
            if m.detail:
                w.panel(s, b-.14, size+.3, height+.28, FRAME, .05)
                w.panel(s, b, size, height, pane, .10)
                w.panel(s, b+height*.68, size, .12, FRAME, .14)
            elif pane.kind == 67:
                w.panel(s, b, size, height, pane, .12)
            if not m.detail and j:
                w.panel(s, b-(step-height), size, step-height, STONE, .09)


def podium(m):
    m.prism(PODIUM, -2.5, PODIUM_TOP, STONE, "7f8685")
    south, broadway, pavilion, court, dey, rear = m.walls(PODIUM)
    step = (PODIUM_TOP-GRADE-.8)/4
    # Every facade offset faces outward from the counterclockwise plan.
    openings(m, broadway, .7, broadway.length-.5, GRADE+1.0, 4, step, 3.5, 1.65)
    openings(m, dey, .7, dey.length-.6, GRADE+1.0, 4, step, 3.5, 1.7)
    openings(m, pavilion, 1.2, pavilion.length-1, GRADE+1.0+step, 3, step, 3.5, 1.95)
    openings(m, court, .6, court.length-.4, GRADE+1.0+step, 3, step, 3.5, 2.1)
    # Two pale street portals on Broadway, then commercial bays on Dey.
    w = broadway
    w.panel(w.length/2, -.2, w.length-.2, GRADE, PALE, .06)
    for s, tint in ((3.7, glass("536e7c")), (10.3, warm("a8794b"))):
        w.panel(s, 0, 5.3, 6.2, tint, .12)
        if m.detail:
            for k in range(4):
                w.panel(s-2.65+k*5.3/3, 0, .13, 6.2, FRAME, .17)
            w.panel(s, 3.1, 5.3, .14, FRAME, .17)
            w.box(s, 6.2, 5.7, .55, .3, PALE, .27)
    n = 4
    for k in range(n):
        s = dey.length*(k+.5)/n
        width = dey.length/n-.8
        dey.panel(s, 0, width, 5.9, warm("80715d") if k == 1 else glass("536e7c"), .10)
        if m.detail:
            dey.panel(s, 0, .13, 5.9, FRAME, .15)
            dey.panel(s, 3.9, width, .14, FRAME, .15)
    if m.detail:
        dey.box(dey.length/2, GRADE-.5, dey.length, .5, .35, PALE, .22)
        # Planted edge where the tower steps back from Broadway.
        m.box(25.95, -4.5, PODIUM_TOP, .75, 12.4, .75, "64704f", top="6c8051")


def wing(m):
    m.prism(WING, PODIUM_TOP, WING_TOP, STONE, "858b8a")
    south, east, dey, rear = m.walls(WING)
    step = (WING_TOP-PODIUM_TOP-.8)/19
    openings(m, dey, .4, dey.length-.4, PODIUM_TOP+.75, 19, step, 2.0, 2.45)
    openings(m, rear, .8, rear.length-.8, PODIUM_TOP+.75, 19, step, 2.0, 3.9)
    if m.detail:
        for w in (dey, rear):
            w.panel(w.length/2, WING_TOP-.45, w.length, .45, FRAME, .16)
        m.box(-15.1, 15.4, WING_TOP, 8.8, .9, .7, "667253", top="6f8354")


def tower(m):
    # The loggia is carved from the upper two floors at the Broadway end.
    m.prism(TOWER, PODIUM_TOP, LOGGIA, PANE, "9ba09d", bottom=True)
    core = [(-12.5, -11.39), (17.4, -11.39), (17.4, 4.53)] + TOWER[5:]
    m.prism(core, LOGGIA, DECK, PANE, cap=False)
    m.cap(TOWER, DECK, "b9b4a6")
    storey = (DECK-PODIUM_TOP)/26
    for i, w in enumerate(m.walls(TOWER)):
        size = w.length
        if i in (0, 9, 10):
            continue
        high = LOGGIA if i in (1, 2, 3) else DECK
        floors = round((high-PODIUM_TOP)/storey)
        w.panel(size/2, PODIUM_TOP-.35, size, .85, PALE, .12)
        if size < 1:
            w.panel(size/2, PODIUM_TOP, size, high-PODIUM_TOP, FRAME, .06)
            continue
        for j in range(1, floors+1):
            w.panel(size/2, PODIUM_TOP+j*storey-.32, size, .6, PALE, .19)
        # A single deep pier marks each projecting bay.
        for s in ([size-.45] if size < 5 else [size*.32]):
            w.box(s, PODIUM_TOP-.35, .8, .5, high-PODIUM_TOP+.35, FRAME, .2)
        if m.detail:
            n = max(2, round(size/1.45))
            for k in range(n+1):
                w.panel(.07+(size-.14)*k/n, PODIUM_TOP, .11, high-PODIUM_TOP, FRAME, .13)
    # The lot-line elevation is dark sheet metal with narrow panel seams.
    south = m.wall((-12.5, -11.39), (24.9, -11.39))
    south.panel(south.length/2, PODIUM_TOP, south.length, LOGGIA-PODIUM_TOP, FRAME, .05)
    south.panel(14.95, LOGGIA, 29.9, DECK-LOGGIA, FRAME, .05)
    if m.detail:
        for k in range(1, 9):
            south.panel(k*south.length/9, PODIUM_TOP, .10, LOGGIA-PODIUM_TOP, metal("535d66"), .09)
        for j in range(1, 13):
            south.panel(south.length/2, PODIUM_TOP+j*2*storey, south.length, .09,
                        metal("4a545d"), .08)


def loggia(m):
    canopy = [(16.4, -11.39), (25.6, -11.39), (25.6, 4.3), (16.4, 5.1)]
    m.prism(canopy, DECK-1.0, DECK+.1, FRAME, "b9b4a6", bottom=True)
    for x, y in ((24.2, -10.7), (24.2, 3.0), (19.0, 3.2)):
        m.box(x, y, LOGGIA, .75, .75, DECK-1-LOGGIA, FRAME, top=False, bottom=False)
    if m.detail:
        for a, b in (((24.8, -11.2), (24.8, 3.5)), ((24.8, 3.5), (18.7, 3.75))):
            m.wall(a, b).panel(m.wall(a, b).length/2, LOGGIA, m.wall(a, b).length,
                               1.1, glass("81a5b1"), 0)
            m.rail([(*a, LOGGIA+1.1), (*b, LOGGIA+1.1)], .05, FRAME, 4)
        # Roof terrace: planters, benches and the small lounge enclosure.
        for x, y, w, d in ((24.4, -3.5, 1, 13.5), (15.5, 3.5, 5, 1), (8, 5.3, 6, 1)):
            m.box(x, y, DECK+.1, w, d, .75, "746e61", top="6f8453")
        m.box(-4.4, 13.3, DECK, 10.4, .8, .75, "746e61", top="6f8453")
        m.box(-4.0, 9.3, DECK, 3.0, 1.8, .5, "656863", top="697e50")
        for y in (-8.5, -5.6, -2.7, .2):
            m.box(20.6, y, DECK+.1, 2.6, 1.0, .5, "776c5c", top="c6bda7")
        m.box(13.3, -2.6, DECK+.1, 3.7, 2.3, .55, "656863", top="697e50")
        m.box(8.0, 1.9, DECK+.1, 2.8, .9, .5, "776c5c", top="c6bda7")
        m.rail([(25.4, -11.1, DECK+1.15), (25.4, 4.1, DECK+1.15),
                (12.0, 4.9, DECK+1.15)], .05, FRAME, 4)
    # Stair bulkhead near the south lot line.
    m.box(13.8, -9.0, DECK+.1, 3.0, 3.0, 2.8, FRAME, top="747f84")


def bulkhead(m):
    """Glass corner, louvered plant floors and an open well under a roof frame."""
    outer = [(-12.5, -11.39), (3.6, -11.39), (3.6, 3.2), (-12.5, 3.2)]
    well = [(-8.2, -9.2), (1.4, -9.2), (1.4, .8), (-8.2, .8)]
    rim, floor = 121.2, 117.2
    m.prism(outer, DECK, rim, metal("4c5968"), cap=False)
    m.cap(outer, rim, "aeb4b4", [well[::-1]])
    inner = well[::-1]
    m.sides(inner, floor, inner, rim, FRAME)
    m.cap(well, floor, "59646a")
    walls = m.walls(outer)
    for w in walls[1:]:
        for z in (DECK+3.1, DECK+6.3, DECK+9.7, rim-.5):
            w.panel(w.length/2, z, w.length, .5, PALE, .12)
        if m.detail:
            for j in range(16):
                z = DECK+6.95+j*.42
                if abs(z-(DECK+9.85)) > .4:
                    w.panel(w.length/2, z, w.length, .11, FRAME, .07)
    # The corner lounge projects slightly from the plant floors.
    m.box(.7, 1.2, DECK, 6.4, 4.6, 6.6, PANE, top="aeb4b4", bottom=False)
    if m.detail:
        for w in m.walls([(-2.5, -1.1), (3.9, -1.1), (3.9, 3.5), (-2.5, 3.5)])[1:3]:
            for k in range(5):
                w.panel(.08+(w.length-.16)*k/4, DECK, .12, 6.6, FRAME, .06)
            for z in (DECK+3.1, DECK+6.2):
                w.panel(w.length/2, z, w.length, .4, PALE, .09)
    for y in (-6.5, -1.9):
        m.box(-3.4, y, floor, 5.0, 4.0, 1.8, "8b9699", bottom=False)
        m.column(-3.4, y, floor+1.8, 1.65, .45, "c1c8c8", 16 if m.detail else 8,
                 cap="3d484e")
        if m.detail:
            for a in range(3):
                m.box(-3.4, y, floor+2.27, 3.0, .26, .07, "aab3b5", a*1.0472)
    # Perimeter roof frame reaches the surveyed height at both scales.
    for x in (-12.1, 3.2):
        m.box(x, -4.1, TOP-.85, .8, 14.58, .85, FRAME)
        for y in (-10.99, 2.8):
            m.box(x, y, rim, .5, .5, TOP-.85-rim, FRAME, top=False, bottom=False)
    for y in (-10.99, 2.8):
        m.box(-4.45, y, TOP-.85, 14.5, .8, .85, FRAME)


def build(m):
    podium(m)
    wing(m)
    tower(m)
    loggia(m)
    bulkhead(m)
