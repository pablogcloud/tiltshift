"""55 Wall Street, the former National City Bank Building.

Local -Y faces Wall Street, +X William Street, +Y Exchange Place and -X
Hanover Street. Plan and roof levels follow NYC records. Facade divisions
between those levels are estimated.
"""
from math import hypot, pi
from art import ashlar, glass, metal, room_window, standing_seam, window

PLACE = dict(name="National City Bank Building", at=[-74.0093465688, 40.7059500344],
             angle=148, group="building", detail=80, replace=[[0, 0, 7, 7]],
             anchor=[0, -8, 50.5], view=[0, -4, 27, 19.48, 39, 230])

# Municipal footprint corners, counterclockwise from Wall and Hanover.
PLAN = [(-29.36, -22.46), (31.23, -22.47), (24.81, 29.74), (-34.81, 20.24)]
WALL, WILLIAM, EXCHANGE, HANOVER = range(4)
BAYS = {WILLIAM: 10, EXCHANGE: 13, HANOVER: 8}

STONE = ashlar("cbc3b5")
BASE = ashlar("b9b1a4")
TRIM = "d9d1c2"
SHAFT = "d6cebf"
SHADE = "9d968b"
DEEP = "8b857c"
BRONZE = metal("4d443b")
IRON = metal("30353a")
PANE = "4c5c66"
ROOF = "6f706e"
DECK = "8a8780"
PENT = "a8a297"
STEEL = metal("858987")

LEDGE = 4.7           # stylobate of the lower order
LOW = LEDGE + 9.35    # published 30 ft 8 in Ionic columns
MID = 18.1            # floor of the upper order
HIGH = 29.3           # top of the Corinthian capitals
ATTIC = 30.6
CORNICE = 38.3
RIM = 40.0
CENTRE = .94          # middle of the Wall Street front
PITCH = 4.27          # published 14 ft column spacing
OPEN = 25.8           # half width of the open colonnades
HALL = 7.3            # half width of the deeper entrance porch


def inset(ring, d):
    """Move every side of the four-sided plan inward by d metres."""
    lines = []
    for a, b in zip(ring, ring[1:]+ring[:1]):
        n = hypot(b[0]-a[0], b[1]-a[1])
        ux, uy = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append((a[0]-uy*d, a[1]+ux*d, ux, uy))
    out = []
    for i in range(len(ring)):
        x, y, a, b = lines[i-1]
        u, v, c, e = lines[i]
        t = ((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t, y+b*t))
    return out


BODY = inset(PLAN, 1.1)
FRONT = BODY[0][1]
COLUMNS = [CENTRE+(i-5.5)*PITCH for i in range(12)]


def recessed(depth, hall=0):
    """The body behind an open colonnade. The porch deepens at the entrance."""
    a, b, c, d = BODY
    l, r = CENTRE-OPEN, CENTRE+OPEN
    back = FRONT+depth
    deep = [(CENTRE-HALL, back), (CENTRE-HALL, back+hall),
            (CENTRE+HALL, back+hall), (CENTRE+HALL, back)] if hall else []
    return [a, (l, FRONT), (l, back), *deep, (r, back), (r, FRONT), b, c, d]


def ring_course(m, z, top, d, paint, soffit=False, cap=None):
    ring = inset(PLAN, d)
    if z < MID:
        m.prism(ring, z, top, paint, cap, bottom=soffit)
        return
    # Upper ledges stay narrow so the light court is open to the sky.
    core = inset(PLAN, 3.2)
    m.sides(ring, z, ring, top, paint)
    if cap is not False:
        m.cap(ring, top, cap or paint, [core[::-1]])
    if soffit:
        m.cap(ring[::-1], z, paint, [core])


def dentils(m, d, z, step, size, height, paint):
    for w in m.walls(inset(PLAN, d)):
        n = round(w.length/step)
        for i in range(n):
            x, y = w.xy((i+.5)*w.length/n, size/2-.04)
            m.box(x, y, z, step*.5, size, height, paint, w.angle, top=False)


def envelope(m):
    ring_course(m, -1.7, 4.1, .8, BASE, cap=False)
    ring_course(m, 4.1, LEDGE, .55, TRIM, True, cap=DECK)
    m.prism(recessed(4.2, 3.6), LEDGE, LOW, STONE, False)
    # Continuous entablature of the 1842 building.
    ring_course(m, LOW, 15.25, .95, TRIM, True)
    ring_course(m, 15.25, 16.45, 1.05, STONE, cap=False)
    ring_course(m, 16.45, 17.3, .3, TRIM, True)
    ring_course(m, 17.3, MID, .85, TRIM, cap=DECK)
    m.prism(recessed(1.9), MID, HIGH, STONE, False)
    ring_course(m, HIGH, ATTIC, .95, TRIM, True)
    ring_course(m, ATTIC, 36, 1.1, STONE, cap=False)
    ring_course(m, 36, 37.2, .75, TRIM, True)
    ring_course(m, 37.2, CORNICE, 0, TRIM, True, cap=False)
    m.cap(PLAN, CORNICE, DECK, [TOP[::-1]])
    # The parapet encloses a gutter below the survey's main roof.
    outer, inner = inset(PLAN, .9), inset(PLAN, 1.5)
    m.prism(outer, CORNICE, RIM, STONE, False)
    m.cap(outer, RIM, TRIM, [inner[::-1]])
    if m.detail:
        m.prism(inner[::-1], CORNICE, RIM, STONE, False)
        dentils(m, .95, 15.85, 1.15, .45, .55, SHADE)
        dentils(m, .75, 36.45, 1.35, .62, .7, SHADE)


def ionic(m, x, y):
    if not m.detail:
        m.column(x, y, LEDGE, .66, 8.75, SHAFT, 8, upper=.56, cap=False)
        m.box(x, y, LOW-.62, 1.75, 1.3, .62, TRIM, top=False)
        return
    m.column(x, y, LEDGE, .86, .22, TRIM, 12)
    m.column(x, y, LEDGE+.22, .76, .23, TRIM, 12)
    m.column(x, y, LEDGE+.45, .66, 8.1, SHAFT, 14, upper=.55, cap=False)
    m.box(x, y, LOW-.24, 1.6, 1.4, .24, TRIM, top=False)
    m.box(x, y, LOW-.6, 1.25, 1.2, .37, TRIM, top=False)
    for side in (-1, 1):
        sx = x+side*.66
        z = LOW-.58
        m.beam((sx, y+.66, z), (sx, y-.66, z), .34, TRIM, 8)
        for r, off, paint in ((.34, .66, TRIM), (.17, .69, SHADE)):
            for i in range(8):
                p = [(sx+r*c, y-off, z+r*s) for c, s in (OCT[i], OCT[(i+1) % 8])]
                m.tri((sx, y-off, z), p[0], p[1], paint)


OCT = [(1, 0), (.707, .707), (0, 1), (-.707, .707),
       (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)]


def corinthian(m, x, y):
    if not m.detail:
        m.column(x, y, MID, .58, 9.9, SHAFT, 8, upper=.5, cap=False)
        m.column(x, y, HIGH-1.3, .52, 1.3, TRIM, 4, upper=.98, cap=False, phase=pi/4)
        return
    m.box(x, y, MID, 1.5, 1.5, .2, TRIM, bottom=False)
    m.column(x, y, MID+.2, .7, .28, TRIM, 12)
    m.column(x, y, MID+.48, .58, HIGH-1.35-MID-.48, SHAFT, 14, upper=.49, cap=False)
    # Two flared leaf tiers beneath a square abacus.
    m.column(x, y, HIGH-1.35, .5, .5, TRIM, 8, upper=.72, cap=SHADE)
    m.column(x, y, HIGH-.85, .53, .62, TRIM, 8, upper=.86, cap=False, phase=pi/8)
    m.box(x, y, HIGH-.23, 1.5, 1.5, .23, TRIM, top=False)


def colonnades(m):
    for x in COLUMNS:
        ionic(m, x, FRONT+.72)
        corinthian(m, x, FRONT+.68)
    # Four inner columns bring the lower order to its recorded sixteen.
    for x in COLUMNS[4:8]:
        ionic(m, x, FRONT+4.7)
    l, r = CENTRE-OPEN, CENTRE+OPEN
    # Porch behind the Ionic order: two window floors in each of 13 bays.
    outer = m.wall((l, FRONT+4.2), (r, FRONT+4.2))
    halls = m.wall((l, FRONT+7.8), (r, FRONT+7.8))
    loggia = m.wall((l, FRONT+1.9), (r, FRONT+1.9))
    marks = [l]+COLUMNS+[r]
    for i in range(13):
        s = (marks[i]+marks[i+1])/2-l
        x = s+l
        porch = halls if 5 <= i <= 7 else outer
        if i != 6:
            for z, h in ((LEDGE+.55, 3.35), (LEDGE+5.1, 2.8)):
                porch.panel(s, z-.12, 1.95, h+.24, BRONZE, .05)
                porch.panel(s, z, 1.65, h, room_window(PANE, x, FRONT+4.2, z), .1)
                if m.detail:
                    porch.panel(s, z+h*.5, 1.7, .1, BRONZE, .15)
                    porch.panel(s, z, .09, h, BRONZE, .15)
        else:
            porch.panel(s, LEDGE, 2.9, 7.6, BRONZE, .05)
            for k in (-1, 0, 1):
                porch.panel(s+k*.9, LEDGE+.1, .75, 3.1, window("9c7a4d"), .1)
                porch.panel(s+k*.9, LEDGE+3.5, .75, 3.8, glass(PANE), .1)
        # Bronze framed triple windows fill the upper bays.
        wide = min(PITCH, marks[i+1]-marks[i])-1.05
        loggia.panel(s, MID+.1, wide, HIGH-MID-.5, BRONZE, .06)
        for z, h in ((MID+.35, 1.5), (MID+2.05, 3.75), (MID+7.25, 2.75)):
            paint = room_window(PANE, x, FRONT+1.9, z if h != 1.5 else MID+2.05)
            if m.detail:
                for k in (-1, 0, 1):
                    loggia.panel(s+k*wide*.318, z, wide*.27, h, paint, .12)
                if h > 2:
                    loggia.panel(s, z+h*.5, wide, .1, BRONZE, .17)
            else:
                loggia.panel(s, z, wide*.9, h, paint, .14)
        if m.detail:
            loggia.box(s, MID+6.25, wide+.1, .3, .55, SHADE, .1)
            for k in (-1, 1):
                loggia.box(s+k*wide*.159, MID+.1, .14, .24, 6.1, BRONZE, .1, top=False)
            # Low iron guard between the lower columns.
            a, b = marks[i]+(.72 if i else .05), marks[i+1]-(.72 if i < 12 else .05)
            guard = m.wall((a, FRONT+.45), (b, FRONT+.45))
            for z in (.12, .52, .95):
                guard.panel(guard.length/2, LEDGE+z, guard.length, .08, IRON, 0)
            for k in range(7):
                guard.panel(guard.length*(k+.5)/7, LEDGE+.12, .07, .85, IRON, 0)


def front_base(m):
    a, b = inset(PLAN, .8)[:2]
    w = m.wall(a, b)
    c = CENTRE-a[0]
    marks = [c+(i-6)*PITCH for i in range(13)]
    for i, s in enumerate(marks):
        if 5 <= i <= 7:
            w.panel(s, .1, 3.4, 3.65, DEEP, .05)
            w.panel(s, .1, 3, 3.45, BRONZE, .09)
            for k in (-1, 1):
                w.panel(s+k*.7, .2, 1.2, 2.5, window("a77f4c"), .13)
        elif i in (2, 10, 11):
            w.panel(s, 0, 2.35, 3.5, BRONZE, .05)
            w.panel(s, .1, 2, 3.2, room_window(PANE, s, a[1], 1), .1)
        else:
            w.panel(s, 1.1, 1.75, 2.35, BRONZE, .05)
            w.panel(s, 1.2, 1.5, 2.1, room_window(PANE, s, a[1], 1), .1)
    for x in COLUMNS[4:8]:
        w.box(x-a[0], -.6, 1.75, .5, 4.7, BASE, .1, top=False)
    for i in (10, 11):      # Blank glass-and-iron awnings near William Street.
        s = marks[i]
        p, q = w.pt(s-1.9, 3.75, .05), w.pt(s+1.9, 3.75, .05)
        u, v = w.pt(s-1.9, 3.05, 1.7), w.pt(s+1.9, 3.05, 1.7)
        m.quad(p, u, v, q, metal("59645f"))
        m.quad(q, v, u, p, metal("454d4a"))
    if m.detail:
        for z in (.7, 1.75, 2.8, 3.72):
            for s, n in ((2.6, 4.4), (w.length-2.1, 3.8)):
                w.panel(s, z, n, .07, SHADE, .03)


def corner_piers(m):
    """Broad corner pilasters with shallow capitals on both orders."""
    for z, top in ((LEDGE, LOW), (MID, HIGH)):
        for i, w in enumerate(m.walls(BODY)):
            ends = [1.65, w.length-1.65]
            if i == WALL:
                ends = [(CENTRE-OPEN-BODY[0][0])/2, w.length-(BODY[1][0]-CENTRE-OPEN)/2]
            for s, n in zip(ends, (ends[0]*2, (w.length-ends[1])*2)):
                w.box(s, z, n+.1, .2, .5, TRIM, .06)
                w.panel(s, top-.75, n+.1, .75, TRIM, .12)
                if m.detail:
                    w.box(s, top-.85, n+.16, .34, .16, SHADE, .04)
                    w.box(s, top-.22, n+.2, .4, .22, TRIM, .04)
                    if i != WALL:
                        inner = s+(n/2 if s < w.length/2 else -n/2)
                        w.box(inner, z+.5, .22, .2, top-z-1.3, TRIM, .02, top=False)


def pair(m, w, s, z, wide, h, gap=.46):
    """Two one-over-one sashes, each a stable choice of room."""
    for k in (-1, 1):
        x = s+k*(wide+gap)/2
        tint = room_window(PANE, *w.pt(x, z))
        if m.detail:
            w.panel(x, z-.07, wide+.14, h+.14, DEEP, .04)
            w.panel(x, z+h*.5, wide, .09, BRONZE, .13)
        w.panel(x, z, wide, h, tint, .09)


def sides(m):
    for i, w in enumerate(m.walls(BODY)):
        if i == WALL:
            continue
        n = BAYS[i]
        edge = 3.3
        step = (w.length-2*edge)/n
        at = [edge+(j+.5)*step for j in range(n)]
        # Upper order: engaged pilasters and paired sash on three floors.
        for j, s in enumerate(at):
            for z, h in ((MID+.75, 2.45), (MID+4.45, 2.2), (MID+7.85, 2.0)):
                pair(m, w, s, z, 1.08, h)
        for j in range(1, n):
            s = edge+j*step
            if m.detail:
                w.box(s, MID, .98, .42, .42, TRIM, .05)
                w.box(s, MID+.42, .78, .3, HIGH-MID-1.5, SHAFT, .05, top=False)
                w.box(s, HIGH-1.1, .95, .5, .8, TRIM, .05)
                w.box(s, HIGH-.3, 1.2, .62, .3, TRIM, .05, top=False)
            else:
                w.panel(s, MID, .8, HIGH-MID, SHAFT, .16)
        # The 1842 stage has a large tripartite arch between framed openings.
        mid = w.length/2
        for j, s in enumerate(at):
            if abs(s-mid) < 3.6:
                continue
            for z, h, lintel in ((LEDGE+.8, 3.2, True), (LEDGE+5.15, 2.3, False)):
                w.panel(s, z-.2, 1.75, h+.42, TRIM, .06)
                w.panel(s, z, 1.28, h, room_window(PANE, *w.pt(s, z)), .11)
                if m.detail:
                    w.panel(s, z+h*.5, 1.28, .09, BRONZE, .15)
                    w.panel(s, z, .07, h, BRONZE, .15)
                    w.box(s, z-.33, 1.95, .34, .16, TRIM, .1)
                    if lintel:
                        w.box(s, z+h+.2, 2.1, .5, .26, TRIM, .12)
            if m.detail:
                w.panel(s, LOW-1.05, 1.05, .5, DEEP, .05)
        steps = 12 if m.detail else 7
        w.arch(mid, LEDGE+.1, 5.9, 8.75, TRIM, .07, steps)
        w.arch(mid, LEDGE+.1, 5.0, 8.3, BRONZE, .12, steps)
        for k in (-1, 0, 1):
            glow = window("8c7350") if k == 0 else glass(PANE)
            w.panel(mid+k*1.56, LEDGE+.35, 1.28, 4.6, glow, .17)
            w.panel(mid+k*1.4, LEDGE+5.95, 1.05, 2.0 if k == 0 else 1.2, glass(PANE), .17)
        w.box(mid, LEDGE+5.15, 5.1, .4, .5, TRIM, .12)
        # Low service openings below the ledge.
        low = m.walls(inset(PLAN, .8))[i]
        for j, s in enumerate(at):
            door = (j*5+i) % 7 == 0
            z, h = (-.6, 3.3) if door else (1.15, 1.9)
            low.panel(s, z, 1.75, h, DEEP, .04)
            low.panel(s, z+.12, 1.42, h-.24, BRONZE if door else
                      room_window(PANE, *low.pt(s, 1)), .08)


def attic(m):
    """One paired opening per bay in the storey over the upper order."""
    for i, w in enumerate(m.walls(BODY)):
        if i == WALL:
            c = CENTRE-BODY[0][0]
            at = [c+(j-6)*PITCH for j in range(13)]
        else:
            step = (w.length-6.6)/BAYS[i]
            at = [3.3+(j+.5)*step for j in range(BAYS[i])]
        for s in at:
            pair(m, w, s, 32.1, 1.12, 1.95, .2)
            if m.detail:
                w.box(s, 31.85, 2.9, .3, .17, TRIM, .06)
        if m.detail:
            for s, t in zip(at, at[1:]):
                w.panel((s+t)/2, 32.05, t-s-3.05, 2.1, TRIM, .05)


# Survey roof pieces, rounded to 0.1 m.
TOP = [(-28, -18.7), (29.5, -18.8), (23.6, 27.1), (-32.7, 18.4)]
COURT = [(-11.9, -6.5), (9.8, -3.5), (8.3, 8.9), (-13.5, 6.2)]
PENTHOUSES = [
    ([(-13.9, 8.7), (5.4, 11.3), (3.9, 21.9), (-15.3, 19.6), (-14.9, 16.7),
      (-17.5, 16.5), (-17.2, 14.7), (-14.5, 15.2)], 49.2),
    ([(17.7, 14), (23.8, 14.8), (22.2, 26.9), (9.1, 24.9), (9.4, 22.7),
      (6, 22.3), (6.9, 16.7), (9.4, 16.9), (9.7, 13.9), (17.6, 15)], 46.0),
    ([(-10.8, -16.4), (-2, -15.2), (-3.1, -5.9), (-12, -7.2)], 47.7),
    ([(5.8, -15.8), (14.3, -16.7), (13.5, -7.7), (13.4, -5.5), (5, -6.3)], 46.6),
    ([(14.4, -18.7), (20.4, -18.7), (18.9, -7.7), (13.6, -7.7)], 49.8),
]


def roof(m):
    m.sides(TOP, CORNICE, TOP, 42.5, PENT)
    m.cap(TOP, 42.5, ROOF, [COURT[::-1]])
    # Open light court over the banking hall and its low circular dome.
    m.prism(COURT[::-1], 26, 42.5, "b4a998", False)
    m.cap(COURT, 26, "57544f")
    if m.detail:
        m.dome(-1.9, 1.2, 26, 5.6, 2.5, "74564b", 20, 4)
        m.column(-1.9, 1.2, 28.35, 1.3, .35, glass("596a70"), 12)
    else:
        m.dome(-1.9, 1.2, 26, 5.6, 2.5, "74564b", 10, 2)
    for a, b in zip(COURT[::-1], (COURT[::-1])[1:]+(COURT[::-1])[:1]):
        w = m.wall(a, b)
        n = round(w.length/3.6)
        for j in range(n):
            for z in (28, 31.7, 35.3, 38.9):
                s = (j+.5)*w.length/n
                w.panel(s, z, 1.35, 1.9, room_window(PANE, *w.pt(s, z)), .06)
    for ring, top in PENTHOUSES:
        m.prism(ring, 42.5, top, PENT, ROOF)
        if m.detail:
            for w in m.walls(ring):
                w.box(w.length/2, top-.3, w.length, .16, .34, TRIM, .04)
                # Estimated louvers and service doors on the larger walls.
                n = int(w.length/4)
                for j in range(n):
                    door = j == 0 and top > 47
                    w.panel((j+.5)*w.length/n, 42.6 if door else 43.7,
                            1.1 if door else 1.7, 2.2 if door else 1.3,
                            BRONZE if door else DEEP, .05)
    # Openings of the set-back top storey facing the perimeter terrace.
    for i, w in enumerate(m.walls(TOP)):
        n = round(w.length/4.4)
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s, 39.8, 1.9, 2.1, room_window(PANE, *w.pt(s, 40)), .06)
        w.box(w.length/2, 42.3, w.length+.2, .3, .3, TRIM, .02)
    # Twin-cell cooling tower, centered by estimate between the surveyed south
    # penthouse and the Hanover Street roof edge.
    m.box(-24, 13, 42.5, 6, 4, 2.7, STEEL, .13, bottom=False)
    for x, y in ((-25.5, 12.8), (-22.5, 13.2)):
        m.column(x, y, 45.2, 1.36, .4, metal("c9cac5"), 12 if m.detail else 8, cap=IRON)
        if m.detail:
            for a in (0, pi/3, 2*pi/3):
                m.box(x, y, 45.61, 2.3, .22, .05, STEEL, a, bottom=False)
    # Mechanical plant between the Wall Street penthouses.
    m.box(1.8, -12.6, 42.5, 4.2, 4.4, 1.9, STEEL, .13, bottom=False)
    m.box(-19.5, -11, 42.5, 6.5, 6, 1.1, PENT, .13, top=ROOF, bottom=False)
    if not m.detail:
        return
    for x, y in ((1, -13.6), (2.6, -11.7)):
        m.column(x, y, 44.4, .62, .3, IRON, 10)
    for x, y, r, h in ((12.2, 19, 1.0, 1.1), (15.3, 20.6, .75, .8), (8, -9.5, .55, .9),
                       (10.8, -13, .7, .8), (-9, 14, .4, .7), (-6.5, 14.6, .4, .7)):
        z = 46 if y > 16 else 46.6 if y < 0 else 49.2
        m.column(x, y, z, r, h, STEEL, 10)
    # Low dividing walls of the west and east roof terraces.
    walls = [((12.1, -4.2), (11, 11.4)), ((25.6, -5), (23.9, 12.6)),
             ((12.1, -4.2), (25.6, -5)), ((11.6, 2), (24.9, 3.2)),
             ((11.2, 7.6), (24.3, 8.7)), ((-16.5, -3.5), (-17.8, 7.5)),
             ((-26.4, -3.9), (-27.8, 6)), ((-16.5, -3.5), (-26.4, -3.9)),
             ((-17.2, 2), (-27.2, 1)), ((-17.8, 7.5), (-27.8, 6))]
    for a, b in walls:
        n = hypot(b[0]-a[0], b[1]-a[1])
        w = m.wall(a, b)
        w.box(n/2, 42.5, n+.2, .22, 1.15, TRIM)


def flags(m):
    """Three angled staffs over the lower cornice, with blank banners."""
    for k, x in enumerate((COLUMNS[1], CENTRE, COLUMNS[9]+PITCH/2)):
        y = FRONT-.45
        tip = (x, y-6.2, MID+3.3)
        m.beam((x, y, MID), tip, .085, "d8d5cc", 5)
        # Cloth hangs in the plane of the staff. Draw both faces.
        def at(t, drop):
            return (x+.18*drop, y-6.2*t, MID+3.3*t-drop)
        tone = ("e4ddd2", "433440", "a53a32")[k]
        parts = [(0, 3.1, tone)]
        if k == 0:
            # Generic striped national flag.
            parts = [(j*.44, (j+1)*.44, "a83f3c" if j % 2 == 0 else "e8e2d8") for j in range(7)]
        for lo, hi, paint in parts:
            q = [at(.5, lo), at(.97, lo), at(.97, hi), at(.5, hi)]
            m.quad(*q, paint)
            m.quad(*q[::-1], paint)
        if k == 0:
            for off in (-.03, .03):
                q = [(p[0]+off, p[1], p[2]) for p in
                     (at(.76, 0), at(.97, 0), at(.97, 1.6), at(.76, 1.6))]
                m.quad(*(q if off < 0 else q[::-1]), "35476b")


def build(m):
    envelope(m)
    colonnades(m)
    corner_piers(m)
    front_base(m)
    sides(m)
    attic(m)
    roof(m)
    flags(m)
    for x in (-18, CENTRE, 20):
        m.light(x, FRONT+2.4, LEDGE+.4, 7, "ffc98c")
