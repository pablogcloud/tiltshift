"""Gantry Plaza State Park, Pier 1 and the north pair of rail float gantries.

Local x runs out of the river toward the plaza, y runs north along the
gantries. Heights sit about 2 m under the survey datum so that the plaza level
meets the map's flat shore. The pier deck is .6 m proud of it on a short ramp,
which leaves its piles in view.
"""
from math import cos, hypot, pi, sin
from art import glass, lit, metal, room_window

PLACE = dict(name="Gantry Plaza State Park Pier 1", at=[-73.9587, 40.745], angle=-13.9,
             group="park", order=20, anchor=[1.6, -25, 18], view=[-25, -16, 4, 19.1, 61, 122],
             detail=90,
             area=[(-83.6, -4), (-3, -6.5), (-4.6, -9), (-4.8, -45.4), (6, -45.4), (6, 2.8),
                   (-33, 2.8), (-33, 4.8), (-83.6, 4.8)],
             replace=[[(-1.6, -43.2), (3.6, -43.2), (3.6, -4.8), (-1.6, -4.8)]],
             pierCut=[[(-83.8, -4.1), (-32.9, -5.7), (-32.9, 4.9), (-83.8, 4.9)],
                      [(-33.1, -5.6), (-2.9, -6.5), (-2.9, 2.8), (-33.1, 2.8)],
                      [(-3.1, -4.2), (5.7, -4.2), (5.7, 2.8), (-3.1, 2.8)],
                      [(-4.4, -18.8), (5.7, -18.8), (5.7, -9), (-4.1, -9)],
                      [(-4.8, -41.6), (5.5, -41.6), (5.5, -31.9), (-4.5, -31.9)]])

PLAZA, DECK = .3, .9
STEEL = metal("343e49")       # weathered blue-black frame
BRACE = metal("414d59")
PLATE = metal("2d3640")
SHED = "28313a"               # corrugated hoods and cabin
RIB = "323d48"
ROOF = metal("46525d")
BLANK = "303a45"              # river face, left without its lettering
SILL = "5d6973"
STONE = "aba79e"
BOARD = ("b9ad99", "ada08b")
FASCIA = "7b7c66"
PILE = "667058"
SHADOW = "3e4a49"
RAIL = metal("a9aca6")
CAP = "c2b7a4"
WOOD = ("a38f78", "8d7862")
POST = metal("c9cfcf")
LAMP = lit("fff1d6")
AMBER = lit("ff8f35")

# Pier outline by side, from the river tip to the plaza.
NORTH = [(-83.31, .26), (-83.18, 1.3), (-82.79, 2.28), (-82.18, 3.13), (-81.37, 3.8),
         (-80.42, 4.25), (-79.91, 4.39), (-33.12, 4.56)]
SOUTH = [(-83.31, .26), (-83.18, -.78), (-82.8, -1.75), (-82.18, -2.6), (-81.38, -3.27),
         (-80.43, -3.72), (-79.92, -3.85), (-3.05, -6.18)]
LAMPS = [(-79.12, 1.98), (-68.42, 1.69), (-57.92, 1.51), (-47.06, 1.81), (-36.33, 1.47),
         (-26.88, 1.41), (-16.16, 1.42), (-5.64, 1.37)]
# Centre line of the long wave bench. It breaks at two lamps.
WAVE = [[(-67.9, 1.55), (-66, .85), (-64.5, .5), (-62, .5), (-60.5, .8), (-59, 1.1), (-58.6, 1.25)],
        [(-57.2, 1.95), (-56, 2.05), (-54.5, 2.5), (-53, 2.95), (-51.5, 2.9), (-50, 2.6), (-47.8, 2.1)],
        [(-46.2, 1.3), (-45, .8), (-43.5, .5), (-42, .4), (-40.5, .5), (-39, .6), (-38, .9), (-36.9, 1.2)]]
# Hoods as (south end, north end, stack positions).
HOODS = [(-44.1, -29.8, (-41, -37.25, -35.75, -31.9)), (-21.1, -6.2, (-18.2, -14.4, -12.9, -9.1))]
TOWERS = [(-44.8, -41.5), (-32, -28.9), (-22, -18.6), (-8.8, -5.4)]
W, E, MID = -1, 4.2, 1.6      # tower faces and the ridge line


def at(line, x):
    for (a, b), (c, d) in zip(line, line[1:]):
        if x <= c:
            return b+(d-b)*max(0, x-a)/(c-a)
    return line[-1][1]


def edge(x):
    """South and north edges of the pier."""
    return (at(SOUTH, x) if x < -3.03 else -3.95), (at(NORTH, x) if x < -33.1 else 2.48)


def level(x):
    return PLAZA+(DECK-PLAZA)*max(0, min(1, (-2-x)/12))


def pier(m):
    d = m.detail
    parts = [(-83.31, -33.12), (-33.12, -3.04), (-3.04, 5.65)]
    count = 0
    for a, b in parts:
        n = round((b-a)/(1.25 if d else 13))
        xs = {a+(b-a)*i/n for i in range(n+1)} | {x for x in (-14, -2) if a < x < b}
        if a < -80:
            xs |= {x for x, _ in SOUTH[1:-1]}
        xs = sorted(xs)
        xs = [x for i, x in enumerate(xs) if not i or x-xs[i-1] > .05]
        for x, u in zip(xs, xs[1:]):
            # Sample just inside each part so that the jogs stay square.
            (s, n1), (t, n2) = edge(x+.02 if x == a and a > -80 else x), edge(u-.02)
            z, w = level(x), level(u)
            m.quad((x, s, z), (u, t, w), (u, n2, w), (x, n1, z), BOARD[count % 2] if d else BOARD[0])
            count += 1
            m.quad((x, s, z-.42), (u, t, w-.42), (u, t, w), (x, s, z), FASCIA)
            m.quad((u, n2, w-.42), (x, n1, z-.42), (x, n1, z), (u, n2, w), FASCIA)
            m.quad((x, n1, z-.42), (u, n2, w-.42), (u, t, w-.42), (x, s, z-.42), SHADOW)
    # The two outside steps in plan.
    z = level(-33.12)
    m.quad((-33.12, 2.48, z-.42), (-33.12, 4.56, z-.42), (-33.12, 4.56, z), (-33.12, 2.48, z), FASCIA)
    z = level(-3.04)
    m.quad((-3.04, -6.18, z-.42), (-3.04, -3.95, z-.42), (-3.04, -3.95, z), (-3.04, -6.18, z), FASCIA)
    step = 3.1 if d else 6.2
    for i in range(int(76/step)+1):
        x = -80.4+i*step
        s, n = edge(x)
        for y in (s+.08, n-.08):
            m.column(x, y, -.6, .2, level(x)+.35, PILE, 6 if d else 4, cap=False)
        if d:
            m.box(x, (s+n)/2, level(x)-.68, .28, n-s-.3, .25, PILE, top=False)
    for y in (-2, 0, 2):
        m.column(-83.1+abs(y)*.18, y+.2, -.6, .2, 1.25, PILE, 6 if d else 4, cap=False)


def fence(m, path, base, h=1.1):
    """Capped steel rail with a post at each bay. Base is a height or function."""
    foot = base if callable(base) else lambda x: base
    d = m.detail
    for (x, y), (u, v) in zip(path, path[1:]):
        length = hypot(u-x, v-y)
        z, w = foot(x)+h, foot(u)+h
        if d:
            # A flat timber cap, wide enough to catch the light.
            c, s = (u-x)/length*.09, (v-y)/length*.09
            a, b, e, f = (x+s, y-c), (u+s, v-c), (u-s, v+c), (x-s, y+c)
            m.quad((*a, z), (*b, w), (*e, w), (*f, z), CAP)
            m.quad((*a, z-.1), (*b, w-.1), (*b, w), (*a, z), CAP)
            m.quad((*e, w-.1), (*f, z-.1), (*f, z), (*e, w), CAP)
            for k in (.16, .4, .64, .86):
                m.wire((x, y, z-h+k), (u, v, w-h+k), .016, "a9aca6")
        else:
            m.beam((x, y, z-.05), (u, v, w-.05), .07, CAP, 3)
        n = max(1, round(length/(2.4 if d else 7.5)))
        for i in range(n+(path[-1] == (u, v))):
            t = i/n
            px, py = x+(u-x)*t, y+(v-y)*t
            m.box(px, py, foot(px), .11, .11, h-.09, RAIL, top=False, bottom=False)


def furniture(m):
    d = m.detail
    for x, y in LAMPS:
        z = level(x)
        m.column(x, y, z, .075, 3, POST, 6 if d else 3, cap=False)
        m.column(x, y, z+3, .09, .33, POST, 6 if d else 3, .58, cap=False)
        m.column(x, y, z+3.33, .66, .1, LAMP, 12 if d else 6, cap=POST)
        m.light(x, y, z+3.1, 11, "ffe0b0", True)
        if d:
            m.column(x, y, z, .2, .1, POST, 8)
    count = 0
    for line in WAVE:
        a, b = line[0][0], line[-1][0]
        n = 22 if d else 7
        rows = []
        for i in range(n+1):
            x = a+(b-a)*i/n
            rows.append((x, at(line, x), DECK+.55+.23*cos((x-a)*2*pi/3.2+pi)))
        for i, ((x, y, z), (u, v, w)) in enumerate(zip(rows, rows[1:])):
            m.quad((x, y-.62, z), (u, v-.62, w), (u, v+.62, w), (x, y+.62, z), WOOD[0] if i % 2 else "ad9a83")
            m.quad((x, y-.62, DECK), (u, v-.62, DECK), (u, v-.62, w), (x, y-.62, z), WOOD[1])
            m.quad((u, v+.62, DECK), (x, y+.62, DECK), (x, y+.62, z), (u, v+.62, w), WOOD[1])
        for (x, y, z), s in ((rows[0], -1), (rows[-1], 1)):
            m.quad((x, y-.62*s, DECK), (x, y+.62*s, DECK), (x, y+.62*s, z), (x, y-.62*s, z), WOOD[1])
    if d:
        for x, y in ((-21.6, 1.05), (-11.1, 1.05), (.1, 1.15)):
            z = level(x)
            m.box(x, y, z+.4, 1.8, .5, .08, WOOD[0])
            m.box(x, y+.27, z+.55, 1.8, .07, .4, WOOD[0])
            for s in (-.7, .7):
                m.box(x+s, y, z, .08, .46, .4, RAIL, top=False, bottom=False)


def aprons(m):
    """Timber landings between the towers, level with the plaza."""
    d = m.detail
    for x, y1, y2 in ((-4.05, -18.45, -9.2), (-4.4, -41.25, -32.2)):
        n = 9 if d else 1
        for i in range(n):
            a, b = x+(5.3-x)*i/n, x+(5.3-x)*(i+1)/n
            m.quad((a, y1, PLAZA), (b, y1, PLAZA), (b, y2, PLAZA), (a, y2, PLAZA), BOARD[i % 2])
        m.box((x+5.3)/2, (y1+y2)/2, -.35, 5.3-x, y2-y1, .65, FASCIA, top=False, bottom=False)
        fence(m, [(5, y1+.15), (x+.15, y1+.15), (x+.15, y2-.15), (5, y2-.15)], PLAZA)
        if d:
            for y in (y1+.15, y2-.15):
                m.box(5.35, y, 0, .85, .85, 1.5, STONE, top="bdb9af")
                m.box(1.6, y, PLAZA+.1, 5.2, .06, .85, RAIL)
    # Plaza edge behind the towers, where the rail closes the open slips.
    for a, b in ((-8.4, -4.4), (-31.5, -19.2), (-45.4, -42)):
        fence(m, [(6, a), (6, b)], .02, 1.15)


def tower(m, y1, y2):
    d = m.detail
    top, k = 10.95, .19
    m.box((W+E)/2, (y1+y2)/2, -.6, E-W+1.7, y2-y1+.7, .98, STONE)
    corners = [(W, y1), (E, y1), (E, y2), (W, y2)]
    for x, y in corners:
        m.box(x+(k if x == W else -k), y+(k if y == y1 else -k), .38, 2*k, 2*k, top-.38, STEEL,
              top=False, bottom=False)
    n = 5 if d else 4
    zs = [.75+(top-1.2)*i/n for i in range(n+1)]
    for (a, b), (c, e) in zip(corners, corners[1:]+corners[:1]):
        # Pull each face just inside the outer skin of the legs.
        cx, cy = MID, (y1+y2)/2
        def pt(x, y, z):
            return (x+(.12 if x < cx else -.12), y+(.12 if y < cy else -.12), z)
        for z, w in zip(zs, zs[1:]):
            m.beam(pt(a, b, z), pt(c, e, w), .075, BRACE, 3)
            m.beam(pt(c, e, z), pt(a, b, w), .075, BRACE, 3)
            if d:
                m.beam(pt(a, b, w), pt(c, e, w), .1, STEEL, 3)
        if not d:
            m.beam(pt(a, b, zs[2]), pt(c, e, zs[2]), .1, STEEL, 3)
    m.box((W+E)/2, (y1+y2)/2, top-.75, E-W+.05, y2-y1+.05, .75, STEEL, bottom=d)
    # White uplighting inside the frame, amber bulbs on the plaza side.
    for z, r in ((1.8, 8), (7, 7.5)):
        m.light(MID, (y1+y2)/2, z, r, "e6ecff")
    for z in (4.2, 7.3):
        for y in (y1+.2, y2-.2):
            m.box(E+.1, y, z, .2, .2, .2, AMBER, bottom=False)
    m.light(E+.8, (y1+y2)/2, 4.6, 7.5, "ff9f4c")


def gantry(m, y1, y2, stacks, low, high):
    """One portal: plate girder, corrugated hood, stacks and hoisting gear."""
    d = m.detail
    west, east, eave, ridge = -.42, 3.62, 15.2, 16.15
    foot, sill = 10.95, 13
    a, b = low[0], high[1]
    # The plate girder is flush with the hood. Its ends rake out to the towers.
    gw, ge = west+.12, east-.12
    lower = [(gw, a+.15), (ge, a+.15), (ge, b-.15), (gw, b-.15)]
    upper = [(gw, y1+.12), (ge, y1+.12), (ge, y2-.12), (gw, y2-.12)]
    m.sides(lower, foot, upper, sill, PLATE)
    m.quad((gw, high[0], foot), (ge, high[0], foot), (ge, low[1], foot), (gw, low[1], foot), PLATE)
    # Sloped gussets step the narrow girder down onto the wider tower heads.
    # The end pairs follow the rake of the girder.
    ends = [(a+.17, y1+.14), (b-.45, y2-.42)]
    if d:
        ends += [(low[1]-.4, low[1]-.4), (high[0]+.1, high[0]+.1)]
    for y, v in ends:
        for x, u, s in ((W+.1, gw, 1), (E-.1, ge, -1)):
            south = [(x, y, foot), (u, y, foot), (u, v, sill)]
            north = [(p, q+.28, z) for p, q, z in south]
            m.tri(*(south if s > 0 else (south[1], south[0], south[2])), PLATE)
            m.tri(*(north if s < 0 else (north[1], north[0], north[2])), PLATE)
            face = (south[0], south[2], north[2], north[0])
            m.quad(*(face if s < 0 else face[::-1]), STEEL)
    hood = [(west, y1), (east, y1), (east, y2), (west, y2)]
    m.sides(hood, sill, hood, eave, SHED)
    for y, s in ((y1, 1), (y2, -1)):
        tri = [(west, y, eave), (east, y, eave), (MID, y, ridge)]
        m.tri(*(tri if s > 0 else (tri[1], tri[0], tri[2])), SHED)
    o = .16
    drop = eave-o*(ridge-eave)/(MID-west)
    m.quad((MID, y1-o, ridge+.04), (MID, y2+o, ridge+.04), (west-o, y2+o, drop+.04), (west-o, y1-o, drop+.04), ROOF)
    m.quad((east+o, y1-o, drop+.04), (east+o, y2+o, drop+.04), (MID, y2+o, ridge+.04), (MID, y1-o, ridge+.04), ROOF)
    # Blank river panel where the painted name would be.
    m.quad((west-.05, y2-.7, sill+.12), (west-.05, y1+.7, sill+.12),
           (west-.05, y1+.7, eave-.2), (west-.05, y2-.7, eave-.2), BLANK)
    for y in stacks:
        m.column(1.75, y, ridge-.15, .15, 1.3, STEEL, 8 if d else 5)
    # Long ledger beams at the tower tops, both faces.
    for x in (W-.25, E+.45):
        m.box(x, (a+b)/2, foot-.22, .3, b-a+1, .24, SILL if x > 0 else STEEL, bottom=d)
    # Portal cross beams and knee braces.
    for x in (W+.3, E-.3):
        m.box(x, (low[1]+high[0])/2, 8.95, .3, high[0]-low[1], .8, STEEL)
        for y, s in ((low[1], 1), (high[0], -1)):
            m.beam((x, y, 7.1), (x, y+s*2.3, 9.1), .12, BRACE, 4 if d else 3)
    # Hoisting gear hangs from the middle and beside each tower.
    mid = (low[1]+high[0])/2
    for y, z in ((mid-.4, 5.6), (mid+.4, 5.6), (low[1]+.55, 5.9), (high[0]-.55, 5.9)):
        m.box(MID, y, z, .4, .3, 9-z, STEEL, top=False)
        if d:
            m.beam((MID, y, .35), (MID, y, z), .07, BRACE, 4)
            m.box(MID, y, 3.2, .3, .24, .5, STEEL)
            m.box(MID, y, .3, .3, .24, .6, STEEL)
            for x in (MID-.24, MID+.24):
                m.beam((x-.03, y, 8.1), (x+.03, y, 8.1), .52, STEEL, 10)
                ring = [(x+(.04 if x > MID else -.04), y+.52*cos(t*pi/5), 8.1+.52*sin(t*pi/5)) for t in range(10)]
                if x < MID:
                    ring.reverse()
                for i in range(1, 9):
                    m.tri(ring[0], ring[i], ring[i+1], BRACE)
    # Three small windows on each long face and one in each gable.
    for i, t in enumerate((.15, .5, .85)):
        y = y1+(y2-y1)*t
        for x, s in ((west-.09, -1), (east+.05, 1)):
            pane(m, x, y, 13.45, 1, 1, s, glass("8796a0"))
    if d:
        for y, s in ((y1-.05, 1), (y2+.05, -1)):
            m.quad((MID-.4*s, y, 13.8), (MID+.4*s, y, 13.8), (MID+.4*s, y, 15), (MID-.4*s, y, 15), glass("8796a0"))
        # Stiffeners on the girder and corrugation on the hood.
        n = 11
        for i in range(n+1):
            t = i/n
            y, v = a+.4+(b-a-.8)*t, y1+.35+(y2-y1-.7)*t
            for x, u, s in ((gw-.02, gw-.02, -1), (ge+.02, ge+.02, 1)):
                m.beam((x, y, foot+.05), (u, v, sill), .06, STEEL, 3)
        n = 24
        for i in range(n):
            y = y1+(y2-y1)*(i+.5)/n
            if min(abs(y-(y1+(y2-y1)*t)) for t in (.15, .5, .85)) > .55:
                m.box(east+.02, y, sill+.05, .05, .1, eave-sill-.1, RIB, top=False, bottom=False)
        for x in (west, east):
            m.box(x, (y1+y2)/2, sill-.07, .16, y2-y1+.1, .14, STEEL)
        # Two shaded work lamps under the girder.
        for y in (mid-2.4, mid+2.4):
            m.column(3, y, 10.5, .28, .2, LAMP, 8, .1, cap=False)
            m.quad((2.8, y+.2, 10.49), (3.2, y+.2, 10.49), (3.2, y-.2, 10.49), (2.8, y-.2, 10.49), LAMP)


def pane(m, x, y, z, w, h, s, paint):
    """A window facing west (s=-1) or east, with its glazing bars."""
    m.quad((x, y-s*w/2, z), (x, y+s*w/2, z), (x, y+s*w/2, z+h), (x, y-s*w/2, z+h), paint)
    if m.detail:
        for t in (-.5, -.17, .17, .5):
            m.box(x+s*.02, y+t*w, z, .04, .05, h, SILL, top=False, bottom=False)
        for t in (0, .5, 1):
            m.box(x+s*.02, y, z+t*h-.025, .05, w+.05, .05, SILL)


def cabin(m):
    """Control cabin hung on the river side, with the bridge and stair behind it."""
    d = m.detail
    w, e, a, b, floor = -3.6, .45, -31, -19.2, 4.5
    lo, hi = 7.95, 9.1
    m.quad((w, b, floor), (w, a, floor), (w, a, lo), (w, b, lo), SHED)
    m.quad((e, a, floor), (e, b, floor), (e, b, hi), (e, a, hi), SHED)
    m.quad((w, a, floor), (e, a, floor), (e, a, hi), (w, a, lo), SHED)
    m.quad((e, b, floor), (w, b, floor), (w, b, lo), (e, b, hi), SHED)
    m.quad((w, b, floor), (e, b, floor), (e, a, floor), (w, a, floor), PLATE)
    k = (hi-lo)/(e-w)*.2
    m.quad((w-.2, a-.2, lo-k+.06), (e+.2, a-.2, hi+k+.06), (e+.2, b+.2, hi+k+.06), (w-.2, b+.2, lo-k+.06), ROOF)
    m.quad((w-.2, b+.2, lo-k-.06), (w-.2, a-.2, lo-k-.06), (w-.2, a-.2, lo-k+.06), (w-.2, b+.2, lo-k+.06), SILL)
    for y in (-29.6, -27.4, -25.1, -22.8, -20.6):
        pane(m, w-.05, y, 5.7, 1, 1.35, -1, room_window("8796a0", w, y, 5.7))
    for x in (-2.5, -.7):
        for y, s in ((a-.05, 1), (b+.05, -1)):
            m.quad((x-.45*s, y, 5.7), (x+.45*s, y, 5.7), (x+.45*s, y, 7), (x-.45*s, y, 7), glass("8796a0"))
    # Raking struts from the inner towers.
    for y in (-30.6, -28.9, -21.6, -19.6):
        m.beam((W, y, 1.9), (w+.3, y, floor), .13, BRACE, 4 if d else 3)
        if d:
            m.beam((W, y, floor-.12), (w+.1, y, floor-.12), .12, STEEL, 4)
    if d:
        for i in range(20):
            y = a+(b-a)*(i+.5)/20
            if min(abs(y-t) for t in (-29.6, -27.4, -25.1, -22.8, -20.6)) > .6:
                m.box(w-.02, y, floor+.05, .05, .1, lo-floor-.15, RIB, top=False, bottom=False)
    # Bridge between the two hoods and the A-frame above it.
    y1, y2 = HOODS[0][1], HOODS[1][0]
    y = (y1+y2)/2
    m.box(1.2, y, 12.1, 2.7, y2-y1, .35, STEEL)
    m.beam((1.7, y1, 14.8), (1.7, y2, 14.8), .09, STEEL, 4 if d else 3)
    for s in (-.85, .85):
        m.beam((1.7, y+s, 12.45), (1.7, y, 15.5), .08, STEEL, 4 if d else 3)
    for x in (-.05, 2.45):
        for z in ((12.95, 13.5) if d else (13.5,)):
            m.beam((x, y1, z), (x, y2, z), .04, STEEL, 3)
        if d:
            for i in range(1, 7):
                m.box(x, y1+(y2-y1)*i/7, 12.45, .06, .06, 1.05, STEEL, top=False, bottom=False)
    # Stair from the south hood down to the north gantry.
    p, q = (2.2, -28.7, 11.1), (2.2, -22.1, 3.2)
    for x in (1.8, 2.6) if d else (2.2,):
        m.beam((x, *p[1:]), (x, *q[1:]), .12, STEEL, 4 if d else 3)
        if d:
            m.beam((x, p[1], p[2]+1), (x, q[1], q[2]+1), .035, STEEL, 3)
    if d:
        for i in range(1, 22):
            t = i/22
            m.box(2.2, p[1]+(q[1]-p[1])*t, p[2]+(q[2]-p[2])*t, .8, .26, .05, BRACE)


def build(m):
    pier(m)
    rail = lambda line, s: [(x+(.2 if x < -82.5 else 0), y+s*.2) for x, y in line]
    north = rail(NORTH[1:], -1)
    south = rail(SOUTH[1:], 1)
    fence(m, south[::-1][1:]+[(-83.1, .26)]+north[:-1]+[(-33.32, 4.36), (-33.32, 2.28), (-14, 2.28), (5.4, 2.28)], level)
    fence(m, [south[-2], (-14, -5.65), (-3.24, -5.98), (-3.24, -3.75), (4.9, -3.75)], level)
    furniture(m)
    aprons(m)
    for y1, y2 in TOWERS:
        tower(m, y1, y2)
    gantry(m, *HOODS[0], TOWERS[0], TOWERS[1])
    gantry(m, *HOODS[1], TOWERS[2], TOWERS[3])
    cabin(m)
