"""Adams Express Building. Local +X faces Broadway, -Y faces Exchange Alley."""
from math import hypot
from art import ashlar, brick, brass, glass, metal, room_window, warm

PLACE = dict(name="Adams Express Building", at=[-74.0128296, 40.7071102], angle=-31.2,
             group="building", detail=60, replace=[[0, 0, 6, 6]],
             anchor=[0, 0, 147], view=[0, -4, 88, 17.6, 52, 62])

SHAFT = brick("dcd7ca")
REAR = brick("e0d3ae")
STONE = ashlar("cfc4b3")
LIP = "ddd6c8"
COPPER = metal("5f9583")
PATINA = metal("79aa97")
SHADE = metal("456a5f")
SASH = metal("2d3935")
PANE = "526b69"
DARK = glass(PANE)
BLACK = metal("292a2b")
PARAPET = "c9c6bd"
ROOF = "66676a"
PLANT = "8d8c86"

# City footprint, simplified to its corners. The court comes from the roof survey.
SITE = [(-30.9, -16.89), (31.94, -16.39), (32.15, 16.26), (-32.59, 16.68)]
PLAN = [SITE[0], (-6.9, -16.7), (-6.9, -5), (10.3, -5), (10.3, -16.56), *SITE[1:]]
NORTH = 6
GRADE, COURT = -2.4, 8.7
FIRST, STOREY, ROWS = 19.9, 3.8, 28
FRIEZE = FIRST + STOREY * ROWS
CORNICE, DECK, RIM = 133.7, 136.1, 137
PITCH, WIDE = 1.6, 1.2

# Windows in each group from left to right, seen from outside.
GROUPS = {0: (4, 4, 4), 1: (4, 3), 2: (4, 4), 3: (3, 4), 4: (4, 3, 4), 5: (4, 4, 4, 4)}


def offset(ring, amount, north=0):
    """Move each wall by its own distance and meet the corners again."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        d = north if i == NORTH else amount
        lines.append((a[0]+dy/n*d, a[1]-dx/n*d, dx/n, dy/n))
    out = []
    for (px, py, ux, uy), (qx, qy, vx, vy) in zip(lines[-1:]+lines[:-1], lines):
        t = ((qx-px)*vy - (qy-py)*vx) / (ux*vy - uy*vx)
        out.append((px+t*ux, py+t*uy))
    return out


def layout(face, w):
    """Centre and window count for every group on a wall."""
    if face == NORTH:
        return [(3.5, 1), (10.5, 1), (23, 4), (40, 4), (53, 1), (59.5, 3)]
    if face == 5:
        w = w.length
        return [(1.1+(i+.5)*(w-2.2)/4, 4) for i in range(4)]
    if face == 7:
        # A narrow single window sits beside the northern party wall.
        return [(1.9, 1)] + [(3.1+(i+.5)*(w.length-4.2)/4, 4) for i in range(4)]
    counts = GROUPS[face]
    edge = 1.0
    step = (w.length-2*edge)/len(counts)
    return [(edge+(i+.5)*step, n) for i, n in enumerate(counts)]


def spread(n):
    return [(i-(n-1)/2)*PITCH for i in range(n)]


def group(m, w, s, n, z, h, face, sill=True):
    span = (n-1)*PITCH+WIDE
    w.panel(s, z, span, h, SASH if m.detail else DARK, .04)
    for d in spread(n):
        tint = room_window(PANE, *w.pt(s+d, z))
        if m.detail:
            w.panel(s+d, z+.1, WIDE-.18, h-.2, tint, .08)
        elif tint != DARK:
            w.panel(s+d, z+.1, WIDE-.18, h-.2, tint, .16)
    if m.detail and sill:
        w.panel(s, z-.24, span+.5, .24, LIP, .14)


def mullions(m, w, s, n, z, top, paint):
    """Long brick strips divide the groups without a separate jamb per floor."""
    for i in range(n-1):
        w.panel(s+(i-(n-2)/2)*PITCH, z, PITCH-WIDE, top-z, paint, .12)


def shaft(m, face, w):
    paint = REAR if face == NORTH else SHAFT
    # 65 Broadway covers the lower party wall. The court starts above its low roof.
    start = 20 if face == NORTH else -3 if face in (1, 2, 3) else 0
    for s, n in layout(face, w):
        for j in range(start, ROWS):
            group(m, w, s, n, FIRST+STOREY*j+.95, 2.2, face, face != NORTH)
        mullions(m, w, s, n, FIRST+STOREY*start+.7, FRIEZE-.1, paint)
        if face == NORTH:
            group(m, w, s, n, FRIEZE+1.2, 2.2, face, False)
            mullions(m, w, s, n, FRIEZE+1, FRIEZE+3.6, paint)


def bracket(m, w, s, width):
    z, top = FRIEZE+.7, CORNICE-1.05
    low, high = .38, .86
    a, b = s-width/2, s+width/2
    p = [w.pt(a, z, low), w.pt(b, z, low), w.pt(b, top, high), w.pt(a, top, high)]
    q = [w.pt(a, z), w.pt(b, z), w.pt(b, top), w.pt(a, top)]
    m.quad(*p, PATINA)
    m.quad(q[0], p[0], p[3], q[3], COPPER)
    m.quad(p[1], q[1], q[2], p[2], COPPER)


def crown(m, walls):
    """Copper loggia and cornice on every side except the party wall."""
    m.prism(offset(PLAN, .5, -.15), FRIEZE, FRIEZE+.7, COPPER, bottom=True)
    m.prism(offset(PLAN, .95, -.15), CORNICE-1.05, CORNICE, PATINA, LIP, bottom=True)
    for face, w in enumerate(walls):
        if face == NORTH:
            continue
        w.panel(w.length/2, FRIEZE+.7, w.length, CORNICE-FRIEZE-1.75, SHADE, .04)
        bays = [(s, n) for s, n in layout(face, w) if n > 1]
        for s, n in bays:
            for d in spread(n):
                tint = room_window(PANE, *w.pt(s+d, FRIEZE+1.4))
                if m.detail or tint != DARK:
                    w.panel(s+d, FRIEZE+1.4, WIDE-.1, 3.5, tint, .09)
            for i in range(n-1):
                w.panel(s+(i-(n-2)/2)*PITCH, FRIEZE+.7, .34, 4.9, PATINA, .2)
        cuts = [.75] + [(a[0]+b[0])/2 for a, b in zip(bays, bays[1:])] + [w.length-.75]
        for s in cuts:
            if m.detail:
                for d in (-.42, .42):
                    bracket(m, w, s+d, .6)
            else:
                bracket(m, w, s, 1.4)
        if m.detail:
            n = round(w.length/1.35)
            for i in range(n):
                w.box((i+.5)*w.length/n, CORNICE-1.4, .4, .62, .36, COPPER, .42, False)


def base(m, walls):
    # The low roof across the court completes the surveyed footprint.
    m.prism([(-6.9, -16.7), (10.3, -16.56), (10.3, -5), (-6.9, -5)], GRADE, COURT, STONE, ROOF)
    low = m.wall((-6.9, -16.7), (10.3, -16.56))
    for s in (3.2, 8.6, 14):
        w = 3.4
        low.panel(s, 2, w, 4.6, SASH, .05)
        low.panel(s, 2.2, w-.4, 4.2, DARK, .1)
    for face in (0, 4, 5, 7):
        w = walls[face]
        bays = layout(face, w)
        for s, n in bays:
            group(m, w, s, n, 15.9, 2.3, face, False)
            mullions(m, w, s, n, 15.7, 18.4, STONE)
        for z, h, out in ((13.9, .5, .34), (14.4, .5, .62), (19.1, .35, .28), (19.45, .4, .48)):
            w.box(w.length/2, z, w.length+out, 2*out, h, LIP)
        if face == 5:
            broadway(m, w, bays)
            continue
        for s, n in bays:
            span = (n-1)*PITCH+WIDE
            group(m, w, s, n, 9.6, 2.9, face, False)
            w.panel(s, 1.3, span, 6.9, SASH, .05)
            for k, d in enumerate(spread(n)):
                w.panel(s+d, 1.5, WIDE-.16, 6.5, DARK, .1)
            mullions(m, w, s, n, 1.3, 12.6, STONE)
        if m.detail:
            w.box(w.length/2, 8.5, w.length, .3, .4, LIP)


def broadway(m, w, bays):
    for i, (s, _) in enumerate(bays):
        entry = i > 1
        w.panel(s, 1.2, 4.9, 11.7, BLACK, .06)
        w.panel(s, 8.9, 4.1, 3.6, warm("a49578") if i == 2 else DARK, .13)
        if entry:
            w.panel(s, 1.5, 4.2, 4.9, brass("a98a4c"), .1)
            for d in (-1.38, 0, 1.38):
                w.panel(s+d, 1.6, 1.16, 2.5, DARK, .16)
                w.panel(s+d, 4.3, 1.16, 1.95, warm("9c8a68"), .16)
        else:
            w.panel(s, 1.9, 4.1, 5, warm("9b9078") if i == 0 else DARK, .13)
        if m.detail:
            # Blank bronze spandrel, without the address lettering.
            w.box(s, 7.1, 4.6, .3, 1.35, BLACK, .1)
            w.panel(s, 7.4, 3.5, .7, metal("454544"), .28)
            for d in (-1.3, 1.3):
                w.panel(s+d, 8.9, .13, 3.6, BLACK, .19)
            w.panel(s, 11.75, 4.1, .13, BLACK, .19)
            for z in (3.2, 5.1, 7, 8.9, 10.8):
                for d in (-2.95, 2.95):
                    w.panel(s+d, z, .85, .09, "a99e8f", .05)
            # The fifth floor has pale surrounds and small pilasters.
            z = FIRST+.55
            for d in (-3.25, 3.25):
                w.box(s+d, z, .4, .36, 3, LIP)
            w.box(s, z+3, 6.9, .4, .3, LIP)
            for d in (-PITCH, 0, PITCH):
                w.box(s+d, z+.3, .3, .5, 2.6, LIP)
    cuts = [(a[0]+b[0])/2 for a, b in zip(bays, bays[1:])]
    for s in [1, *cuts, w.length-1]:
        w.box(s, GRADE, 1.5, .44, 16.2, STONE)
        w.box(s, GRADE, 1.8, .7, 5, "aaa198")
    for s in cuts:
        m.beam(w.pt(s, 15.2, .2), w.pt(s, 21.2, 3.3), .09, metal("77736b"), 4)
    if m.detail:
        for d in (-3.05, 3.05):
            s = bays[3][0]+d
            w.box(s, 4.4, .42, .42, .85, warm("d8bd89"), .5)
            w.box(s, 5.25, .55, .55, .16, BLACK, .5)
            w.box(s, 4.25, .3, .6, .15, BLACK, .3)


def roof(m):
    outer, inner = offset(PLAN, -.35, -.02), offset(PLAN, -.9, -.55)
    m.sides(outer, CORNICE, outer, RIM, PARAPET)
    m.cap(outer, RIM, LIP, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], RIM, PARAPET)
    m.cap(inner, DECK, ROOF)

    def block(x1, y1, x2, y2, top, paint=PLANT, z=DECK):
        m.box((x1+x2)/2, (y1+y2)/2, z, x2-x1, y2-y1, top-z, paint, top=ROOF, bottom=False)

    # Surveyed bulkheads. The northern pair continues the yellow party wall.
    block(7.9, 5, 19.3, 10.6, 140.1)
    block(12.4, 1.6, 17.5, 5, 140.1)
    block(1.5, 5, 7.9, 10.6, 142.4)
    block(-15.5, 5.4, 1.5, 10.1, 138.1)
    block(-16.5, 1.9, -11.5, 5.4, 138.1)
    block(-7.7, 10.1, -1, 15.8, 140.2, REAR)
    block(-15.5, 10.1, -7.7, 15.8, 140.1, REAR)
    tall = [(-14.29, 12.39), (-8, 10.13), (-7.71, 10.2), (-7.71, 15.79), (-14.25, 15.79)]
    m.prism(tall, 140.1, 146.5, REAR, ROOF)
    block(.1, 13.2, 2.3, 15.3, 141.4, "cfcbc2")
    # Three cooling cells beside the court, positioned from the city survey.
    for i in range(3):
        x = -5.8+i*4.1
        block(x-1.95, -3.25, x+1.95, 3.05, 138.1, "c2c0b8")
        m.column(x, -.1, 138.1, 1.6, .55, metal("aaaead"), 14 if m.detail else 8, cap=SASH)
        if m.detail:
            for a in (0, 1.05, 2.09):
                m.box(x, -.1, 138.68, 2.9, .24, .07, metal("bfc4c3"), a, bottom=False)
            m.column(x, -.1, 138.7, .3, .18, SASH, 6)
    for x, y in ((15, 3.3), (-14, 3.6)):
        z = 140.1 if x > 0 else 138.1
        k = 1 if m.detail else .98
        ring = [(x-1.6*k, y-1.2), (x+1.6*k, y-1.2), (x+1.6*k, y+1.2), (x-1.6*k, y+1.2)]
        m.prism(ring, z, z+.8, glass("71827a"), roof=[(x+(a-x)*.35, y+(b-y)*.35) for a, b in ring])
    # Communications mast on the western wing.
    m.beam((-15.5, -13, DECK), (-15.5, -13, 143), .13, metal("9b9d9b"), 4)
    if m.detail:
        for z in (138.5, 140.3, 142.1):
            m.beam((-16.6, -13, z), (-14.4, -13, z), .07, metal("9b9d9b"), 3)
        pipe = metal("b9b8b1")
        for path in ([(4.6, -2.2), (22, -2.2), (22, 12.4), (12, 12.4)], [(4.6, 1), (12.3, 1)]):
            m.rail([(x, y, 137) for x, y in path], .27, pipe, 5)
        for x, y, a, b, h in ((25.5, 9.5, 5, 1.3, 1.2), (24.8, -4, 4.6, 1.1, 1.3), (24.8, -6, 4.6, 1.1, 1.3),
                              (18.2, -7, 4, 4.3, .7), (-24, 6, 4.2, 5, .8), (-23, -5, 5, 2.2, 1.2),
                              (-22, 11.5, 6, 2.4, 1.3), (25, 13, 4, 1.8, 1.2)):
            m.box(x, y, DECK, a, b, h, PLANT, bottom=False)
        # Pale railing supports and rail, visible in the city aerials.
        for i, w in enumerate(m.walls(offset(PLAN, -1.35, -1.35))):
            if i == NORTH:
                continue
            n = round(w.length/2.2)
            for j in range(n):
                w.box((j+.5)*w.length/n, DECK, .75, .6, .5, "d9d7cf")
        rail = offset(PLAN, -.6)
        for i in range(8):
            if i != NORTH:
                a, b = rail[i], rail[(i+1) % 8]
                m.beam((*a, RIM+.75), (*b, RIM+.75), .05, "dedcd4", 3)


def build(m):
    walls = m.walls(PLAN)
    for i, w in enumerate(walls):
        a, b = PLAN[i], PLAN[(i+1) % 8]
        paint = REAR if i == NORTH else SHAFT
        foot = COURT if i in (1, 2, 3) else 19.2 if i != NORTH else GRADE
        m.quad((*a, foot), (*b, foot), (*b, CORNICE), (*a, CORNICE), paint)
        if i in (0, 4, 5, 7):
            m.quad((*a, GRADE), (*b, GRADE), (*b, 19.2), (*a, 19.2), STONE)
        shaft(m, i, w)
    base(m, walls)
    crown(m, walls)
    roof(m)
