"""Pier 99, the West 59th Street Marine Transfer Station.

Local x runs along the pier toward Twelfth Avenue, y toward the park shore on
the north. Heights are lidar levels less 0.9 m, and the whole pier is then
raised 0.3 m to meet the map's street. No neon, seal or lettering.
"""
from math import atan2, cos, hypot, pi, sin
from art import glass, lit, metal, pavers, room_window, standing_seam

PLACE = dict(name="Pier 99 Marine Transfer Station", at=[-73.99505, 40.77355], angle=-29.145,
             group="building", order=90, detail=70, offset=.3, anchor=[-40, -6, 25],
             view=[4, -6, 5, 17.72, 58, -24],
             replace=[[(-104, -23), (107, -23), (107, 11), (-104, 11)]],
             clear=[[(-107, -26), (120, -26), (120, 10), (-107, 10)]],
             pierCut=[[(-108, -26), (118, -26), (118, 11.5), (-108, 11.5)]])

DECK, STREET = 1., .95
CREAM, PALE = "ebe9da", "c9d3d3"
GRAY, DARK = metal("96a3a8"), metal("74848c")
SEAM, HOLE, INSIDE = "a2a9a5", "37424a", "4c585f"
WHITE = standing_seam("dcded7")
SILVER = standing_seam("b3bfc4")
TRIM = metal("5f737c")
TIMBER, PILE, YELLOW, RED = "a48a62", "655d54", "d0a840", "b5423c"
CONCRETE = pavers("bdb9b0")
ASPHALT = "858b8e"
PANE = "4b6672"

W0, W1, NW = -93.9, 5.1, -99.4      # main shed ends and its northwest bay
SOUTH, NORTH, RIDGE = -19.86, 9., -6.1
SLIP = (-18., -9.5, 7.3)            # covered barge berth: both sides and its head
GATE = 104.8
CREST = .85                         # ridge line of the ramp shed


def main_roof(y):
    return 21.4-(.362*(RIDGE-y) if y < RIDGE else .352*(y-RIDGE))


def ramp_ridge(x):
    return 17.1-4.88*max(0, min(1, (x-7)/72))


def ramp_roof(x, y):
    return ramp_ridge(x)-(.366*(CREST-y) if y < CREST else .35*(y-CREST))


def ops_roof(y):
    return 12.3-(.361*(-13.3-y) if y < -13.3 else .336*(y+13.3))


def grade(x):
    return DECK+(STREET-DECK)*max(0, min(1, (x-106)/14))


def gable(m, x, points, tint, east=True):
    """A convex upright polygon across the pier, listed counterclockwise from the east."""
    p = [(x, y, z) for y, z in (points if east else points[::-1])]
    for a, b in zip(p[1:], p[2:]):
        m.tri(p[0], a, b, tint)


def roof(m, x0, x1, y0, yr, y1, top, tint, thick=.32, ends=(True, True), eave=True):
    """Two pitched planes with a visible fascia. top is a function of x and y."""
    def p(x, y, d=0):
        return x, y, top(x, y)-d
    m.quad(p(x0, y0), p(x1, y0), p(x1, yr), p(x0, yr), tint)
    m.quad(p(x0, yr), p(x1, yr), p(x1, y1), p(x0, y1), tint)
    if eave:
        m.quad(p(x0, y0, thick), p(x1, y0, thick), p(x1, y0), p(x0, y0), TRIM)
    m.quad(p(x1, y1, thick), p(x0, y1, thick), p(x0, y1), p(x1, y1), TRIM)
    m.quad(p(x0, yr, thick), p(x1, yr, thick), p(x1, y0, thick), p(x0, y0, thick), DARK)
    m.quad(p(x0, y1, thick), p(x1, y1, thick), p(x1, yr, thick), p(x0, yr, thick), DARK)
    for x, east, on in ((x0, False, ends[0]), (x1, True, ends[1])):
        for a, b in ((y0, yr), (yr, y1)):
            if on:
                gable(m, x, [(a, top(x, a)-thick), (b, top(x, b)-thick), (b, top(x, b)), (a, top(x, a))], TRIM, east)


def slab(m, ring, *under):
    """Concrete deck on piles. A dark inset skirt stands for the pile field."""
    m.sides(ring, DECK-.55, ring, DECK, TIMBER)
    m.cap(ring, DECK, CONCRETE)
    for x0, y0, x1, y1 in under:
        m.box((x0+x1)/2, (y0+y1)/2, -.6, x1-x0, y1-y0, DECK+.05, "46525a", top=False, bottom=False)


def piles(m, a, b, step=5.5):
    length = hypot(b[0]-a[0], b[1]-a[1])
    n = max(1, round(length/(step if m.detail else step*4)))
    for i in range(n+1):
        t = i/n
        m.column(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, -.6, .26, DECK+.32, PILE, 6 if m.detail else 4, cap=TIMBER)


def fence(m, path, height=1.15, step=2.7):
    for a, b in zip(path, path[1:]):
        lo, hi = grade(a[0]), grade(b[0])
        m.beam((*a, lo+height), (*b, hi+height), .045 if m.detail else .08, PALE, 4 if m.detail else 3)
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/step))
        if m.detail:
            for h in (.3, .6, .9):
                m.wire((*a, lo+h*height), (*b, hi+h*height), .018, PALE)
        for i in range(0, n+1, 1 if m.detail else 4):
            t = i/n
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, lo+(hi-lo)*t, .09, .09, height, PALE, bottom=False)


def deck(m):
    slab(m, [(-99.4, -9.5), (5.65, -9.5), (5.65, 9.1), (-104.2, 8.8), (-106.1, 7.4), (-106, -3.2), (-105, -4.1), (-99.4, -5)], (-98, -8.6, 5, 8), (-104.6, -2.8, -98, 7))
    slab(m, [(-98.1, -24.5), (11.24, -24.64), (13.3, -23.2), (12.75, -18.9), (11.5, -17.8), (-98.05, -18), (-99.8, -19.6), (-99.95, -23.4)], (-98.4, -23.5, 11.4, -19))
    slab(m, [(5.65, -5.9), (77.2, -6.7), (77.2, -20.2), (79.3, -22.3), (106, -22.3), (106, 9.35), (5.65, 9.1)], (5, -4.8, 106, 8), (78.6, -21, 106, -4.8))
    # Forecourt eases down to the street at the gate.
    court = [(106, 9.35), (106, -22.3), (111.4, -22.2), (112.95, -20.4), (113, -14.65), (117.3, -10.75), (122.2, -9.5), (121.6, 7.95)]
    for a, b in zip(court[1:], court[2:]):
        m.tri(*[(*p, grade(p[0])) for p in (court[0], a, b)], CONCRETE)
    for a, b in zip(court[1:-2], court[2:-1]):
        m.quad((*a, -.4), (*b, -.4), (*b, grade(b[0])), (*a, grade(a[0])), TIMBER)
    m.quad((*court[-1], -.4), (*court[0], -.4), (*court[0], DECK), (*court[-1], grade(121.6)), TIMBER)
    # Broad asphalt lane from the street into the shed.
    lane = [(x, y, grade(x)+.05) for x, y in ((104, -5.2), (121.9, -5.2), (121.7, 7.2), (104, 8.2))]
    m.quad(lane[0], (106, -5.2, DECK+.05), (106, 8.1, DECK+.05), lane[3], ASPHALT)
    m.quad((106, -5.2, DECK+.05), lane[1], lane[2], (106, 8.1, DECK+.05), ASPHALT)
    # Fender timbers and piles where the deck meets open water.
    piles(m, (-97, -24.75), (10.5, -24.9))
    piles(m, (-104, 9.1), (76, 9.6))
    piles(m, (8, -6.2), (75, -6.9))
    piles(m, (80, -22.5), (110.5, -22.5))
    piles(m, (-106.25, -2.5), (-106.3, 6.7), 3)
    m.box(-5.5, 9.95, DECK-.35, 83, .9, .3, TIMBER)
    rim = [(-98.1, -24.3), (11.1, -24.4), (13, -23.1), (12.5, -19.1)]
    m.rail([(*p, DECK+.12) for p in rim], .13, YELLOW, 4)
    m.rail([(*p, DECK+.12) for p in ((-98.1, -24.3), (-99.7, -23.3), (-99.6, -19.7))], .13, YELLOW, 4)
    if m.detail:
        for x, y in ((-98, -21.5), (-96.4, -23), (10.8, -20.3), (11, -22.7), (-104, 0), (-104, 5)):
            m.column(x, y, DECK, .2, .55, YELLOW, 7, .26)
    # Fences, north parapet, gatehouse and yellow bollards.
    fence(m, [(93.4, -22), (111.3, -21.9), (112.7, -20.3), (112.75, -14.6), (117.2, -10.5), (121.5, -9.4)])
    fence(m, [(77.5, -20), (79.4, -22), (92.5, -22)])
    a, b = (105.6, 9), (121.4, 7.75)
    m.quad((*a[:1], a[1]-.3, DECK), (b[0], b[1]-.3, STREET), (b[0], b[1]-.3, STREET+.85), (a[0], a[1]-.3, DECK+.85), PALE)
    m.quad((*b, STREET), (*a, DECK), (*a, DECK+.85), (*b, STREET+.85), PALE)
    m.quad((a[0], a[1]-.3, DECK+.85), (b[0], b[1]-.3, STREET+.85), (*b, STREET+.85), (*a, DECK+.85), PALE)
    if m.detail:
        for i in range(8):
            t = i/7
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-.15, grade(a[0]+(b[0]-a[0])*t)+.85, .08, .08, 1.3, TRIM, bottom=False)
        for h in (.5, 1.25):
            m.wire((a[0], a[1]-.15, DECK+.85+h), (b[0], b[1]-.15, STREET+.85+h), .025, TRIM)
        for y in (-5, -4.2, 1.2, 2, 7.8):
            m.column(106.5, y, grade(106.5), .16, 1.15, YELLOW, 7)
    m.box(108.5, -17.6, .7, 4.6, 5, 3.1, GRAY, top=SILVER, bottom=False)
    for x, y in ((112, -8.8), (104.5, -21)):
        m.column(x, y, grade(x), .09, 6.5, TRIM, 5 if m.detail else 3, .06)
        m.box(x, y+.45, grade(x)+6.4, .3, 1.1, .14, lit("ffe5b8"), top=TRIM)
        m.light(x, y+.5, grade(x)+6.3, 11, "ffcf94", True)


def clerestory(m, wall, start, z, h, bays, step, panes, width):
    """Small translucent panes. Dark runs merge at a distance; lit rooms stay put."""
    for i in range(bays):
        centre = start+step*(i+.5)
        if not m.detail:
            wall.panel(centre, z, width*panes+.1*(panes-1), h, glass(PANE), .06)
        for j in range(panes):
            s = centre+(j-(panes-1)/2)*(width+.1)
            tint = room_window(PANE, *wall.pt(s, z))
            if m.detail or tint.kind == 67:
                wall.panel(s, z, width, h, tint, .06 if m.detail else .1)


def main_shed(m):
    band = 5.5
    # Long walls: gray working level below pale translucent cladding.
    north, south = m.wall((W1, NORTH), (NW, NORTH)), m.wall((W0, SOUTH), (W1, SOUTH))
    for wall, y, bays in ((north, NORTH, 19), (south, SOUTH, 18)):
        head = main_roof(y)-.3
        wall.panel(wall.length/2, DECK, wall.length, band-DECK, DARK, 0)
        wall.panel(wall.length/2, band, wall.length, head-band, CREAM, 0)
        wall.box(wall.length/2, band-.12, wall.length, .16, .24, TRIM, .04)
        step = wall.length/bays
        clerestory(m, wall, 0, head-2.15, 1.45, bays, step, 3, 1.42)
        for i in range(bays+1):
            if m.detail or i % 3 == 0:
                wall.box(min(max(step*i, .1), wall.length-.1), band, .16, .14, head-band, SEAM, .03)
        for i in range(bays):
            # Openings to the lower barge level come in runs with solid bays between.
            if i % 5 != 4:
                wall.panel(step*(i+.5), DECK+.85, step*.76, 2.35, HOLE, .05)
                if m.detail:
                    wall.box(step*(i+.5), DECK+.85, .16, .1, 2.35, DARK, .06)
            if i % 3 == 1:
                s = step*(i+.5)
                wall.box(s, band+.55, .5, .35, .22, lit("ffe2ae"), .2, top=TRIM)
                m.light(*wall.pt(s, band+.3, .8), 9, "ffcf8c", True)
    # Ends. The covered berth stays open from one end of the shed to the other.
    lo, hi, head = SLIP
    for x, east in ((W0, False), (W1, True)):
        top = lambda y: main_roof(y)-.3
        gable(m, x, [(SOUTH, DECK), (lo, DECK), (lo, head), (SOUTH, head)], DARK, east)
        gable(m, x, [(SOUTH, head), (hi, head), (hi, top(hi)), (SOUTH, top(SOUTH))], GRAY, east)
        inner = NORTH if east else -8.4
        gable(m, x, [(hi, DECK), (inner, DECK), (inner, top(inner)), (max(RIDGE, hi), top(RIDGE)), (hi, top(hi))]
              if east else [(hi, DECK), (inner, DECK), (inner, top(inner)), (hi, top(hi))], GRAY, east)
        out = .1 if east else -.1
        m.box(x+out, (lo+hi)/2, head, .25, hi-lo+.5, .35, TRIM)
        for y in (lo-.12, hi+.12):
            m.box(x+out, y, DECK, .25, .25, head-DECK, TRIM, bottom=False)
    for y, sign in ((lo, 1), (hi, -1)):
        ends = ((W1, y), (W0, y)) if sign < 0 else ((W0, y), (W1, y))
        a, b = ends[::-1]
        m.quad((*a, -.4), (*b, -.4), (*b, head), (*a, head), INSIDE)
    m.quad((W0, hi, head), (W1, hi, head), (W1, lo, head), (W0, lo, head), INSIDE)
    for x in (-86, -62, -38, -14):
        m.box(x, (lo+hi)/2, head-.2, 1.4, .3, .16, lit("ffe0aa"))
    # Northwest bay, stepped out over the end of the pier.
    top = lambda y: main_roof(y)-.3
    gable(m, NW, [(-8.4, DECK), (NORTH, DECK), (NORTH, top(NORTH)), (RIDGE, top(RIDGE)), (-8.4, top(-8.4))], GRAY, False)
    m.quad((NW, -8.4, DECK), (W0, -8.4, DECK), (W0, -8.4, top(-8.4)), (NW, -8.4, top(-8.4)), GRAY)
    if m.detail:
        for y in (-4.6, -.8, 3, 6.8):
            m.box(NW-.04, y, DECK, .12, .16, top(y)-DECK, SEAM, bottom=False)
        for y in (-2.7, 1.1, 4.9):
            gable(m, NW-.06, [(y-1.2, DECK+.1), (y+1.2, DECK+.1), (y+1.2, 4.6), (y-1.2, 4.6)], HOLE, False)
    # Roof with the stepped edge at the river end.
    def over(x, y):
        return main_roof(y)
    roof(m, -94.1, 5.75, -21.6, RIDGE, 9.45, over, WHITE)
    def bay(x, y):
        return main_roof(y)
    m.quad((-99.75, RIDGE, 21.4), (-94.1, RIDGE, 21.4), (-94.1, 9.45, bay(0, 9.45)), (-99.75, 9.45, bay(0, 9.45)), WHITE)
    m.quad((-99.75, -9.3, bay(0, -9.3)), (-94.1, -9.3, bay(0, -9.3)), (-94.1, RIDGE, 21.4), (-99.75, RIDGE, 21.4), WHITE)
    for a, b in ((-9.3, RIDGE), (RIDGE, 9.45)):
        gable(m, -99.75, [(a, bay(0, a)-.32), (b, bay(0, b)-.32), (b, bay(0, b)), (a, bay(0, a))], TRIM, False)
    m.quad((-99.75, -9.3, bay(0, -9.3)-.32), (-94.1, -9.3, bay(0, -9.3)-.32), (-94.1, -9.3, bay(0, -9.3)), (-99.75, -9.3, bay(0, -9.3)), TRIM)
    m.quad((-94.1, 9.45, bay(0, 9.45)-.32), (-99.75, 9.45, bay(0, 9.45)-.32), (-99.75, 9.45, bay(0, 9.45)), (-94.1, 9.45, bay(0, 9.45)), TRIM)
    # Long roof monitor with its own shallow gable and clerestories.
    x0, x1, half = -86.9, -.9, 3.05
    for a, b in (((x0, RIDGE-half), (x1, RIDGE-half)), ((x1, RIDGE+half), (x0, RIDGE+half))):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, main_roof(a[1])-.1, wall.length, 22.75-main_roof(a[1])+.1, CREAM, 0)
        n = 16
        step = wall.length/n
        clerestory(m, wall, 0, 20.95, 1.25, n, step, 3, 1.5)
        if m.detail:
            for i in range(n+1):
                wall.box(min(max(step*i, .08), wall.length-.08), 20.6, .14, .1, 1.95, SEAM, .03)
    for x, east in ((x0, False), (x1, True)):
        gable(m, x, [(RIDGE-half, 20), (RIDGE+half, 20), (RIDGE+half, 22.45), (RIDGE, 23.45), (RIDGE-half, 22.45)], GRAY, east)
    roof(m, x0-.4, x1+.4, RIDGE-3.55, RIDGE, RIDGE+3.55, lambda x, y: 23.7-.325*abs(y-RIDGE), SILVER, .25)


def ramp_shed(m):
    """Truck shed. Its roof climbs with the ramp to the tipping floor."""
    def ramp(x):
        return DECK+4.5*max(0, min(1, (80-x)/72))
    y = NORTH
    for x0, x1 in ((W1, 79), (79, GATE)):
        a, b = ramp_roof(x0, y)-.3, ramp_roof(x1, y)-.3
        m.quad((x1, y, ramp(x1)), (x0, y, ramp(x0)), (x0, y, a), (x1, y, b), GRAY)
        if x0 < 79:
            m.quad((x1, y, DECK), (x0, y, DECK), (x0, y, ramp(x0)), (x1, y, ramp(x1)), DARK)
    y = -4.6
    m.quad((W1, y, DECK), (79.4, y, DECK), (79.4, y, ramp(79.4)), (W1, y, ramp(W1)), DARK)
    m.quad((W1, y, ramp(W1)), (79.4, y, ramp(79.4)), (79.4, y, ramp_roof(79.4, y)-.3), (W1, y, ramp_roof(W1, y)-.3), GRAY)
    m.quad((92.6, -6, DECK), (GATE, -6, DECK), (GATE, -6, ramp_roof(GATE, -6)-.3), (92.6, -6, ramp_roof(GATE, -6)-.3), GRAY)
    for wall, flip in ((m.wall((GATE, NORTH), (W1, NORTH)), True), (m.wall((W1, -4.6), (79.4, -4.6)), False)):
        at = lambda x: GATE-x if flip else x-W1
        for x in (9.5, 14.5, 19.5, 27, 32):
            h = max(1, ramp(x)-DECK-1.5)
            wall.panel(at(x), DECK+.8, 3.5, min(2.1, h), HOLE, .05)
        if m.detail:
            for i in range(18):
                x = 10+5.5*i
                if x < 79 or flip:
                    wall.box(at(x), ramp(x), .14, .12, ramp_roof(x, wall.a[1])-.35-ramp(x), SEAM, .03)
    # Pitched roof in a climbing and a level part. The operations roof meets it in a valley.
    # The wider south eaves share corners with the main plane so no seam opens.
    for x0, x1 in ((5.2, 79), (79, 93.1), (93.1, 105.1)):
        roof(m, x0, x1, -5.5, CREST, 9.45, ramp_roof, SILVER, ends=(False, x1 > 100), eave=x1 == 79)
    for x0, x1, lo, hi in ((79, 93.1, -6, -5.5), (93.1, 105.1, -6, -5.5), (93.1, 105.1, -7.6, -6)):
        def p(x, y, d=0):
            return x, y, ramp_roof(x, y)-d
        m.quad(p(x0, lo), p(x1, lo), p(x1, hi), p(x0, hi), SILVER)
        m.quad(p(x0, hi, .32), p(x1, hi, .32), p(x1, lo, .32), p(x0, lo, .32), DARK)
        if x1 > 100:
            gable(m, x1, [(y, ramp_roof(x1, y)-d) for y, d in ((lo, .32), (hi, .32), (hi, 0), (lo, 0))], TRIM)
        if lo == -7.6:
            m.quad(p(x0, lo, .32), p(x1, lo, .32), p(x1, lo), p(x0, lo), TRIM)
    gable(m, 93.1, [(-7.6, ramp_roof(100, -7.6)-.32), (-6, ramp_roof(100, -6)-.32), (-6, ramp_roof(100, -6)), (-7.6, ramp_roof(100, -7.6))], TRIM, False)
    # Truck portal under the gable, with a dim lined interior behind it.
    x, y0, y1, head = GATE, -5.1, 8.3, 8.5
    top = lambda y: ramp_roof(x, y)-.3
    gable(m, x, [(-6, head), (NORTH, head), (NORTH, top(NORTH)), (CREST, top(CREST)), (-6, top(-6))], GRAY)
    for a, b in ((-6, y0), (y1, NORTH)):
        gable(m, x, [(a, DECK), (b, DECK), (b, head), (a, head)], GRAY)
    m.box(x+.1, (y0+y1)/2, head-.1, .25, y1-y0+.3, .3, TRIM)
    back = 82
    m.quad((x, y0, DECK), (back, y0, DECK), (back, y0, head), (x, y0, head), INSIDE)
    m.quad((back, y1, DECK), (x, y1, DECK), (x, y1, head), (back, y1, head), INSIDE)
    gable(m, back, [(y0, DECK), (y1, DECK), (y1, head), (y0, head)], "3d484f")
    m.quad((back, y1, head), (x, y1, head), (x, y0, head), (back, y0, head), INSIDE)
    m.quad((back, y0, DECK+.05), (x, y0, DECK+.05), (x, y1, DECK+.05), (back, y1, DECK+.05), ASPHALT)
    for i in range(4):
        for y in (-1.8, 5):
            m.box(101.5-5*i, y, head-.25, .8, .5, .16, lit("ffe6bd"))
    m.light(103, 1.6, 2.6, 7, "ffd79f")
    m.box(100.4, 1.3, DECK+.05, 3.4, 2, 2.4, "e6e4db", top=RED, bottom=False)
    gable(m, 102.14, [(.6, 2.2), (2, 2.2), (2, 3.1), (.6, 3.1)], glass(PANE))
    roundel(m, x, CREST, 10.35, 1.2)


def roundel(m, x, y, z, r):
    """Plain vent disc and frame in place of the seal and neon ring."""
    n = 20 if m.detail else 8
    def at(i, q, out):
        a = 2*pi*i/n
        return x+out, y+q*cos(a), z+q*sin(a)
    for i in range(n):
        m.tri((x+.09, y, z), at(i, r, .09), at(i+1, r, .09), PALE)
        if m.detail:
            m.quad(at(i, r, .12), at(i, r+.16, .12), at(i+1, r+.16, .12), at(i+1, r, .12), TRIM)


def operations(m):
    """Two-story offices beside the gate, with small windows in white square panels."""
    x0, x1, y0, y1 = 79.4, 92.6, -19.8, -6
    top = lambda y: ops_roof(y)-.3
    for x, east in ((x0, False), (x1, True)):
        gable(m, x, [(y0, DECK), (y1, DECK), (y1, top(y1)), (-13.3, top(-13.3)), (y0, top(y0))], GRAY, east)
    south, east, west = m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0))
    south.panel(6.6, DECK, south.length, top(y0)-DECK, GRAY, 0)
    rows = ((south, (1.6, 3.7, 6.6, 9.5, 11.6), (1.6, 3.7, 6.6, 9.5, 11.6)),
            (east, (1.5, 4.5, 6.6, 9.2, 11.3), (1.5, 4.5, 11.9)),
            (west, (2.2, 4.3, 9.5, 11.6), (2.2, 4.3, 9.5, 11.6)))
    for wall, upper, lower in rows:
        for z, spots in ((DECK+4.7, upper), (DECK+1.2, lower)):
            for s in spots:
                wall.panel(s, z, 1.8, 1.8, "ecebe3", .05)
                wall.panel(s, z+.45, .95, .95, room_window(PANE, *wall.pt(s, z)), .1)
        if m.detail:
            wall.box(wall.length/2, DECK+4.25, wall.length, .1, .12, TRIM, .03)
    east.panel(7.9, DECK+4.7, .7, 1.8, RED, .06)
    east.panel(8.2, DECK+.05, 3.6, 2.6, RED, .06)
    if m.detail:
        east.box(8.2, DECK+.05, .07, .06, 2.6, "8c332f", .08)
        for s in (6.2, 10.2):
            m.beam((*east.xy(s, .2), DECK+1), (*east.xy(s, 2.6), DECK+1), .04, PALE, 4)
            m.box(*east.xy(s, 2.6), DECK, .08, .08, 1, PALE, bottom=False)
    roof(m, 79.1, 93.1, -21.2, -13.3, -6, lambda x, y: ops_roof(y), SILVER)
    roundel(m, x1, -13.3, 10.15, 1)


def build(m):
    deck(m)
    main_shed(m)
    ramp_shed(m)
    operations(m)
