"""A white-clad 1969 office slab, now apartments, stepping above West Street."""
from art import glass, metal, room_window, window

PLACE = dict(name="90 Washington Street", at=[-74.01488, 40.7080565], angle=-25,
             group="tower", detail=85, view=[-4, 0, 54, 18.15, 50, 126],
             anchor=[0, 0, 108.2], replace=[[0, 0, 8, 8]])

# Local X runs from West Street to Washington Street. The slot is on the south.
WEST, EAST, SOUTH, NORTH = -20.3, 20.3, -17.2, 17.2
SLOT = -13.7
LOBBY, TERRACE, TIER, ROOF, STAIR, TOP = 5.2, 44.5, 95.2, 98.9, 102.2, 108.2
LOW = [(WEST, SOUTH), (-2, SOUTH), (-2, SLOT), (.7, SLOT), (.7, SOUTH),
       (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
FRONT = [(-14.8, SOUTH), (-9.1, SOUTH), (-9.1, SLOT), (-7.1, SLOT),
         (-7.1, 11.3), (-14.8, 11.3)]
MAIN = [(-7.1, SLOT), (.7, SLOT), (.7, SOUTH), (15.3, SOUTH), (15.3, 11.3), (-7.1, 11.3)]
CORE = [(.7, SOUTH), (15.3, SOUTH), (15.3, -2.7), (11.9, -2.7), (11.9, -8.4), (.7, -8.4)]

WALL, PIER = "dddcd6", "f0eee8"
DECK, PAVING = "b9ae9b", "a9a196"
FRAME, SHADE = metal("a9adab"), "8f918e"
DARK, STEEL = metal("3b454b"), metal("8d979a")


def grid(m, a, b, z, floors, step, bays):
    """Wide three-light windows between shallow piers. Bays are (start, end)."""
    w = m.wall(a, b)
    top = z+floors*step
    for s, e in bays:
        mid, width = (s+e)/2, e-s-1.25
        for f in range(floors):
            sill = z+f*step+.95
            tint = ("536873", "5d717a", "495c67")[(f+round(s))%3]
            # Two rooms share each strip: one light wide and two lights wide.
            for x, part in ((mid-width/3, width/3), (mid+width/6, width*2/3)):
                w.panel(x, sill, part, 1.95, room_window(tint, *w.pt(x, sill)), .05)
            if m.detail:
                for k in (-1, 1):
                    w.panel(mid+k*width/6, sill, .1, 1.95, FRAME, .1)
                w.panel(mid, sill+1.3, width, .08, FRAME, .1)
                w.panel(mid, sill+1.95, width+.1, .14, SHADE, .06)
                w.panel(mid, sill-.12, width+.1, .12, PIER, .1)
    for s in sorted({v for bay in bays for v in bay}):
        s = min(max(s, .3), w.length-.3)
        if m.detail:
            w.box(s, z, .6, .24, top-z, PIER, .06)
        else:
            w.panel(s, z, .6, top-z, PIER, .16)


def split(start, end, n):
    step = (end-start)/n
    return [(start+i*step, start+(i+1)*step) for i in range(n)]


def curb(m, a, b, z):
    """A thin parapet on one exposed edge, just inside the wall face."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .3, .95, PIER, -.15)


def base(m):
    m.prism(LOW, -1.5, TERRACE, WALL, PAVING)
    west, east = m.wall((WEST, NORTH), (WEST, SOUTH)), m.wall((EAST, SOUTH), (EAST, NORTH))
    for w, bays in ((west, [(0, 5.9)]+split(5.9, 34.4, 4)), (east, split(0, 28.5, 4)+[(28.5, 34.4)])):
        for i, (s, e) in enumerate(bays):
            mid, width = (s+e)/2, e-s-1.1
            # Garage opening beside the north lot line, then dark shopfronts.
            garage = w is west and i == 0
            w.panel(mid, .15, width, 3.8, DARK if garage else glass("42555e"), .06)
            if m.detail and not garage:
                for k in (-1, 0, 1):
                    w.panel(mid+k*width/4, .15, .1, 3.8, FRAME, .11)
        w.panel(w.length/2, 4.35, w.length, .5, PIER, .1)
    # Residential entrance canopy facing the Washington Street plaza.
    east.box(17.8, 3.7, 6.6, 2.2, .3, STEEL, 1.1)
    east.panel(17.8, .15, 3.4, 3.2, window("6d858d"), .13)
    step = (TERRACE-LOBBY)/11
    grid(m, west.a, west.b, LOBBY, 11, step, [(0, 5.9)]+split(5.9, 34.4, 4))
    grid(m, east.a, east.b, LOBBY, 11, step, split(0, 28.5, 4)+[(28.5, 34.4)])
    # Only the lot east of the neighboring tower leaves this wall open.
    grid(m, (EAST, NORTH), (-2.9, NORTH), LOBBY, 11, step, split(0, 23.2, 3))
    grid(m, (WEST, SOUTH), (-14.8, SOUTH), LOBBY+3*step, 8, step, [(0, 5.5)])
    grid(m, (15.3, SOUTH), (EAST, SOUTH), LOBBY+9*step, 2, step, [(0, 5)])


def shaft(m):
    m.prism(FRONT, TERRACE, TIER, WALL, DECK)
    m.prism(MAIN, TERRACE, ROOF, WALL, DECK)
    m.prism([(-9.1, SOUTH), (-2, SOUTH), (-2, SLOT), (-9.1, SLOT)], TERRACE, STAIR, WALL, DECK)
    m.prism(CORE, ROOF, TOP, WALL, DECK)
    step = (TIER-TERRACE)/14
    grid(m, (-14.8, 11.3), (-14.8, SOUTH), TERRACE, 14, step, split(0, 28.5, 4))
    # The main block carries one more floor than the west tier.
    full = (ROOF-TERRACE)/15
    grid(m, (15.3, SOUTH), (15.3, 11.3), TERRACE, 15, full, split(0, 28.5, 4))
    grid(m, (15.3, 11.3), (-7.1, 11.3), TERRACE, 15, full, split(0, 22.4, 3))
    grid(m, (-7.1, 11.3), (-14.8, 11.3), TERRACE, 14, step, [(0, 7.7)])
    grid(m, (-14.8, SOUTH), (-9.1, SOUTH), TERRACE, 14, step, [(0, 5.7)])
    # The blind lot-line wall keeps full-height piers beside the dark slot.
    south = m.wall((WEST, SOUTH), (EAST, SOUTH))
    for x, z, top in ((-9.1, 0, TIER), (-2.3, 0, STAIR), (1, 0, TOP), (15, 0, TOP)):
        south.panel(x-WEST, z, .6, top-z, PIER, .1)
    back = m.wall((-2, SLOT), (.7, SLOT))
    back.panel(1.35, 0, 2.7, ROOF, "55585a", .05)
    # The twenty-seventh floor sits behind the west terrace.
    attic = m.wall((-7.1, 11.3), (-7.1, SLOT))
    for i in range(4):
        z = TIER+.95
        attic.panel(3.1+i*6.2, z, 4.8, 1.95, room_window("536873", *attic.pt(3.1+i*6.2, z)), .05)


def roof(m):
    for a, b in (((15.3, -2.7), (15.3, 11.3)), ((15.3, 11.3), (-7.1, 11.3)),
                 ((-7.1, 11.3), (-7.1, SLOT)), ((-2, SLOT), (.7, SLOT))):
        curb(m, a, b, ROOF)
    for a, b in (((-7.1, 11.3), (-14.8, 11.3)), ((-14.8, 11.3), (-14.8, SOUTH)),
                 ((-14.8, SOUTH), (-9.1, SOUTH))):
        curb(m, a, b, TIER)
    # Round water tank sunk behind a square curb, next to a two-cell cooling tower.
    x, y = -3.4, .3
    for w in m.walls([(-7, -3.3), (.4, -3.3), (.4, 3.9), (-7, 3.9)]):
        w.box(w.length/2, ROOF, w.length, .25, 2.2, WALL, -.13)
    m.column(x, y, ROOF, 3, STAIR+1.4-ROOF-.45, "b9a27a", 20 if m.detail else 10, cap=False)
    m.column(x, y, STAIR+.95, 3.1, .45, "cdb68c", 20 if m.detail else 10, upper=.5)
    m.box(5.85, -1.7, ROOF, 5.9, 5.4, 4.6, STEEL, top="6f797c")
    for v in (-3, -.4):
        m.column(5.85, v, ROOF+4.6, 1.15, .4, DARK, 12 if m.detail else 6)
    if m.detail:
        for w in m.walls([(2.9, -4.4), (8.8, -4.4), (8.8, 1), (2.9, 1)]):
            for k in range(5):
                w.panel(w.length/2, ROOF+.7+k*.75, w.length-.3, .3, DARK, .05)
        for v in (-3, -.4):
            m.box(5.85, v, ROOF+5, 2, .18, .06, FRAME)
            m.box(5.85, v, ROOF+5, .18, 2, .06, FRAME)
        for a, b in (((4, 1.2), (4, 5.4)), ((4, 5.4), (9.5, 5.4))):
            m.beam((*a, ROOF+1), (*b, ROOF+1), .28, STEEL, 6)
        # Low dividers cross the west roof tier.
        for y in (-7.5, -1.2, 5.1):
            m.box(-10.95, y, TIER, 7.1, .22, .7, PIER)
    m.box(1, 6.4, ROOF, 2.2, 1.6, 1.3, STEEL)
    m.box(11.6, 4, ROOF, 1.8, 2.4, 1.2, STEEL)


def terraces(m):
    for a, b in (((WEST, SOUTH), (-14.8, SOUTH)), ((15.3, SOUTH), (EAST, SOUTH)),
                 ((EAST, SOUTH), (EAST, NORTH)), ((EAST, NORTH), (WEST, NORTH)),
                 ((WEST, NORTH), (WEST, SOUTH))):
        curb(m, a, b, TERRACE)
    if m.detail:
        for x, ys in ((-18.9, range(-14, 17, 6)), (18.9, range(-13, 17, 5))):
            for y in ys:
                m.box(x, y, TERRACE, .9, 1.8, .65, "77716a", top="5f7549")
                m.box(x, y, TERRACE+.65, .6, 1.3, .55, "617b4d")


def build(m):
    base(m)
    shaft(m)
    roof(m)
    terraces(m)
