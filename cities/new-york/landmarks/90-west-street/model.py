"""90 West Street, Cass Gilbert's 1907 West Street Building. Axes stay true north.

The C plan opens east. Walls run counterclockwise, so `s` grows left to right
when a facade is seen from outside.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brick, ceramic, edges, glass, metal, room_window,
                 standing_seam, warm)

PLACE = dict(name="90 West Street", at=[-74.0142765, 40.7099999], angle=0,
             group="building", detail=60, replace=[[0, 0, 5, 5]],
             anchor=[-6, 2, 99], view=[-2, 4, 50, 18.15, 60, 183])

STONE = ashlar("d3bd96")
GRANITE = ashlar("cdbfa7")
PALE = "e2cfa9"
SHADE = "a88f69"
FLORAL = "b79a62"
BUFF = brick("bfa57e")
JADE = ceramic("6d9484")
TILE = "80594a"
MARBLE = "93463b"
PANE = "35414b"
SASH = "3a3835"
SEAM = standing_seam("574c46")
COPPER = metal("7f5540")
DECK = "8d8983"

# Survey footprint, metres from the lot point.
PLAN = [(-7.8, 29.7), (-21.3, -14.7), (-20, -18), (4.6, -32.4), (7.1, -31.3),
        (13.8, -10.2), (1.9, -6.5), (5.2, 4.3), (21.3, -.6), (25.4, 12.2),
        (25.1, 13.9), (-4.8, 31)]
STREET = {0, 1, 2, 3, 9, 10, 11}        # edges on a street or a corner
WINGS = {4, 8}                          # east ends of the two wings
# Survey roof deck. Same corner order as the mansard foot below.
CREST = [(-2.6, 21.4), (-12.9, -12.4), (2.9, -21.9), (5.7, -12.9),
         (-.5, -11), (5.7, 10.5), (17.4, 6.9), (18.2, 9.7)]
FOOT_EDGES = [0, 2, 4, 5, 6, 7, 8, 10]

BASE, SHAFT, UPPER, ARCADE, LOFT, EAVE = 9.4, 14, 56, 60, 72.6, 78
DECKZ, CRESTZ = 92, 93.4
STEP = (UPPER-SHAFT)/12


def shifted(lines):
    """Intersect each moved edge with the one before it. Positive is outward."""
    out = []
    for ((a, b), d), ((c, e), f) in zip(lines[-1:]+lines[:-1], lines):
        def move(p, q, k):
            x, y = q[0]-p[0], q[1]-p[1]
            n = (x*x+y*y)**.5
            return p[0]+y/n*k, p[1]-x/n*k, x/n, y/n
        x, y, u, v = move(a, b, d)
        p, q, r, t = move(c, e, f)
        k = ((p-x)*t-(q-y)*r)/(u*t-v*r)
        out.append((x+u*k, y+v*k))
    return out


SIDES = list(edges(PLAN))


def outline(street, wing=-.05, court=-.05):
    return shifted([(e, street if i in STREET else wing if i in WINGS else court)
                    for i, e in enumerate(SIDES)])


BODY = outline(-.55)
FOOT = shifted([(SIDES[i], -2.9 if i not in (5, 6, 7) else -.4) for i in FOOT_EDGES])


def pier(w, s, z, width, depth, h, tint):
    """Three visible faces of an upright. Bands close its ends."""
    a, b = s-width/2, s+width/2
    m = w.model
    p, q, r, t = [(a, 0), (a, depth), (b, depth), (b, 0)]
    for u, v in ((p, q), (q, r), (r, t)):
        m.quad(w.pt(u[0], z, u[1]), w.pt(v[0], z, v[1]),
               w.pt(v[0], z+h, v[1]), w.pt(u[0], z+h, u[1]), tint)


def bow(w, s, z, width, h, rise, tint, out, n=8):
    """A flat panel under a low elliptical arch."""
    w.panel(s, z, width, h-rise, tint, out)
    y = z+h-rise
    at = [w.pt(s+width/2*cos(pi*i/n), y+rise*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(at[1:-1], at[2:]):
        w.model.tri(at[0], a, b, tint)


def pane(w, s, z, width, h, out=.05, bar=True):
    """One room window. Far away only lit rooms need their own panel."""
    tint = room_window(PANE, *w.pt(s, z))
    if w.model.detail:
        w.panel(s, z, width, h, tint, out)
        if bar:
            w.panel(s, z+h*.49, width, .1, SASH, out+.03)
    elif tint.kind == 67:
        w.panel(s, z, width, h, tint, out+.07)


def bays(w, n):
    """End bays sit 2.9 m from the corners, with n wide bays between them."""
    pitch = (w.length-14.5)/(n-1)
    return [2.9, w.length-2.9], [7.25+pitch*i for i in range(n)], pitch


def band(m, z, h, out, tint, wing=None, top=None):
    ring = outline(out-.55, -.05 if wing is None else wing)
    m.prism(ring, z, z+h, tint, top or tint, bottom=m.detail)


def ground(m, w, n, door):
    ends, wide, pitch = bays(w, n)
    for i, s in enumerate(ends+wide):
        broad, k = i > 1, i-2
        width = 3.55 if broad else 1.75
        entry = broad and k == door[0]
        lamp = (i*5+n) % 4 == 1 or entry
        if entry:
            w.box(s, 0, 5, .7, BASE-.1, GRANITE, .1)
            out = .5
        else:
            out = .04
        if m.detail:
            bow(w, s, .35, width+.55, 8.05, .95, SHADE, out)
        bow(w, s, .5, width, 7.6, .8, glass(PANE), out+.05, 6 if m.detail else 3)
        w.panel(s, .65, width*.9, 3.5, warm("776852") if lamp else glass("46525a"), out+.1)
        w.panel(s, 4.75, width, .95, SASH, out+.12)
        if broad and k == door[1]:
            w.panel(s, .1, 3.3, 4.4, metal("6e6961"), out+.16)
        if m.detail:
            for d in ((-width/6, width/6) if broad else (0,)):
                w.panel(s+d, .5, .13, 7, SASH, out+.15)
            w.panel(s, 3.3, width, .12, SASH, out+.17)
        if entry:
            for d in (-2.1, 2.1):
                m.column(*w.xy(s+d, .72), 0, .26, 6.1, MARBLE, 8 if m.detail else 4)
            w.box(s, 4.35, 4.5, 2.1, .42, metal("544b43"), 1.45)
            m.light(*w.pt(s, 4, 1.6), 7, "ffc587")
        # Third floor
        for d in ((-.82, .82) if broad else (0,)):
            pane(w, s+d, 10.4, 1.15, 2.2)
            if m.detail:
                w.panel(s+d, 10.2, 1.45, 2.6, SHADE, .025)
        if not m.detail:
            w.panel(s, 10.4, 2.8 if broad else 1.15, 2.2, glass(PANE), .05)
    for a, b in zip(wide, wide[1:]):
        if m.detail:
            pier(w, (a+b)/2, 0, 1.1, .22, BASE, GRANITE)


def shaft(m, w, n):
    ends, wide, pitch = bays(w, n)
    for f in range(12):
        z = SHAFT+f*STEP+.95
        for s in ends:
            pane(w, s, z, 1.15, 2)
        for s in wide:
            for d in (-.82, .82):
                pane(w, s+d, z, 1.15, 2)
            if m.detail:
                w.panel(s, z-.62, 2.8, .3, SHADE, .04)
    top = UPPER-SHAFT
    if not m.detail:
        # Dark shafts crossed by one spandrel per floor use far fewer faces.
        for s in ends+wide:
            w.panel(s, SHAFT+.95, 2.8 if s in wide else 1.15, top-1.5, glass(PANE), .05)
        for f in range(11):
            w.panel(w.length/2, SHAFT+f*STEP+2.95, w.length, STEP-2, STONE, .09)
    for s in wide:
        if not m.detail:
            w.panel(s, SHAFT, .4, top-.8, PALE, .16)
        else:
            pier(w, s, SHAFT, .32, .24, top-1.1, PALE)
            # Foliate heads close each bay over floor fifteen.
            bow(w, s, UPPER-.62, 3, .55, .35, FLORAL, .09, 4)
    marks = [wide[0]-2.5]+[(a+b)/2 for a, b in zip(wide, wide[1:])]+[wide[-1]+2.5]
    for s in marks:
        broad = pitch-3.05
        if m.detail:
            pier(w, s, SHAFT, broad, .24, top, STONE)
        pier(w, s, SHAFT, broad*(.4 if m.detail else .75), .5, top, PALE)
        if m.detail:
            w.box(s, UPPER-.8, broad*.6, .75, .75, FLORAL, .3)


def sixteenth(m, w, n):
    ends, wide, pitch = bays(w, n)
    for i, s in enumerate(ends+wide):
        for d in ((-.92, .92) if i > 1 else (0,)):
            if m.detail:
                w.panel(s+d, UPPER+.65, 1.5, 2.7, PALE, .06)
            else:
                w.panel(s+d, UPPER+.8, 1.15, 2.2, glass(PANE), .08)
            pane(w, s+d, UPPER+.8, 1.15, 2.2, .1)
    if m.detail:
        for a, b in zip(wide, wide[1:]):
            x = (a+b)/2
            w.box(x, UPPER+.6, .85, .3, 2.7, PALE, .12)
            w.box(x, UPPER+1.6, .5, .3, .5, FLORAL, .3)


def crown(m, w, ends, wide, pitch):
    """Three storeys under one arch, then a loft with grouped windows."""
    z0, tall = ARCADE+.75, 10.7
    for s in wide:
        if m.detail:
            bow(w, s, z0-.15, 3.75, tall+.4, 1.65, FLORAL, .05, 6)
        bow(w, s, z0, 2.95, tall-.2, 1.3, JADE, .15, 6 if m.detail else 4)
        for f in range(3):
            z = z0+.25+f*3.62
            h = 2.25 if f < 2 else 2.75
            if not m.detail:
                w.panel(s, z, 2.6 if f < 2 else 2.3, h, glass(PANE), .2)
            for d, width in ((-1.0, .55), (0, 1.15), (1.0, .55)):
                pane(w, s+d, z, width, h-(.35 if d and f == 2 else 0), .2, not d)
        # Loft
        if not m.detail:
            w.panel(s, LOFT+.75, 3.3, 2.1, glass(PANE), .06)
        for d in (-1.15, 0, 1.15):
            pane(w, s+d, LOFT+.75, .85, 2.1, .06)
    for s in ends:
        for f in range(3):
            z = z0+.25+f*3.62
            if m.detail:
                bow(w, s, z-.15, 1.5, 2.9 if f == 2 else 2.5, .5 if f == 2 else .05,
                    FLORAL if f == 2 else PALE, .05, 6)
            else:
                w.panel(s, z, 1.1, 2.25, glass(PANE), .1)
            pane(w, s, z, 1.1, 2.25, .1)
        for d in (-.62, .62):
            if not m.detail:
                w.panel(s+d, LOFT+.75, .85, 2.1, glass(PANE), .06)
            pane(w, s+d, LOFT+.75, .85, 2.1, .06)
    marks = ([wide[0]-pitch/2]+[(a+b)/2 for a, b in zip(wide, wide[1:])]
             + [wide[-1]+pitch/2])
    for s in marks:
        if m.detail:
            m.column(*w.xy(s, .3), ARCADE+.6, .34, LOFT-ARCADE-.7, PALE, 6, cap=False)
            w.box(s, LOFT-1, .95, .85, 1.1, FLORAL, .3)
            w.box(s, LOFT+.5, .6, .55, 1.6, SHADE, .3)      # plain creature plinths
            w.box(s, LOFT+2.7, .75, .7, .9, JADE, .32)
        else:
            pier(w, s, ARCADE+.6, .6, .55, LOFT-ARCADE-.6, PALE)
            w.panel(s, LOFT+.5, .7, 3.4, SHADE, .3)
    if m.detail:
        for s in wide:
            w.panel(s, LOFT-.62, pitch-1.25, .34, TILE, .13)
            for d in (-.58, .58):
                pier(w, s+d, LOFT+.6, .2, .2, 2.5, PALE)
        # Hanging arches of the screen above the loft.
        count = round((w.length-1)/1.18)
        for i in range(count):
            s = .5+(w.length-1)*(i+.5)/count
            bow(w, s, LOFT+3.15, .82, 1.05, .5, SHADE, .4, 2)
        w.panel(w.length/2, LOFT+3.1, w.length-.2, 1.35, PALE, .36)


def gable(m, w, s):
    """An ogee terra cotta screen in front of a floor-21 dormer."""
    if m.detail:
        half = [(1.95, 0), (1.95, 3.35), (2.15, 3.95), (1.5, 4.15), (.95, 4.75),
                (.6, 5.5), (.6, 6.2), (.3, 6.45)]
    else:
        half = [(1.95, 0), (1.95, 3.6), (.8, 4.9), (.45, 6.45)]
    ring = half+[(-x, z) for x, z in half[::-1]]
    c = (0, 3)
    back = -.7 if m.detail else -3.8
    for (a, b), (d, e) in edges(ring):
        p, q = w.pt(s+a, EAVE+b, 0), w.pt(s+d, EAVE+e, 0)
        r, t = w.pt(s+a, EAVE+b, back), w.pt(s+d, EAVE+e, back)
        m.tri(w.pt(s, EAVE+c[1], 0), p, q, STONE)
        if b or e:
            m.quad(p, r, t, q, PALE)
    if m.detail:
        m.box(*w.xy(s, -2.55), EAVE, 3.3, 3.9, 3.5, SEAM, w.angle, bottom=False)
        bow(w, s, EAVE+.45, 3.1, 3.5, 1.1, PALE, .06, 6)
        w.panel(s, EAVE+4.3, .8, .75, FLORAL, .08)
    for d in (-.72, .72):
        bow(w, s+d, EAVE+.65, .95, 2.35, .45, room_window(PANE, *w.pt(s+d, EAVE)), .13,
            6 if m.detail else 3)


def turret(m, x, y, r, w0, w1):
    phase = w0.angle+pi/8
    m.column(x, y, EAVE, r, 4.7, STONE, 8, phase=phase, cap=DECK)
    if m.detail:
        m.column(x, y, EAVE+3.9, r+.16, .35, PALE, 8, phase=phase)
    for i in range(8):
        a = phase+tau*i/8
        inward = -(x*cos(a)+y*sin(a)) > .6*(x*x+y*y)**.5     # buried in the mansard
        if not inward and (m.detail or i % 2 == 0):
            m.box(x+cos(a)*(r-.3), y+sin(a)*(r-.3), EAVE+4.7, .75, .75,
                  1.05, PALE, a, bottom=False)
    ring = [(x+r*cos(phase+tau*i/8), y+r*sin(phase+tau*i/8)) for i in range(8)]
    for w in m.walls(ring):
        facing = max(w.sn*v.sn+w.cs*v.cs for v in (w0, w1))
        if facing > .6:
            bow(w, w.length/2, EAVE+.7, min(1.05, w.length*.6), 2.45, .5,
                room_window(PANE, *w.pt(w.length/2, EAVE)), .05, 6 if m.detail else 3)


def roof(m, walls):
    m.sides(FOOT, EAVE, CREST, DECKZ, SEAM)
    rim = shifted([(e, .22) for e in edges(CREST)])
    m.prism(rim, DECKZ-.45, DECKZ, COPPER, DECK)
    # Openwork cresting, solid only in the overview.
    for w in m.walls(rim):
        n = max(1, round(w.length/1.3))
        if m.detail:
            w.box(w.length/2, CRESTZ-.25, w.length, .28, .25, COPPER, -.14)
            w.box(w.length/2, DECKZ, w.length, .28, .2, COPPER, -.14, top=False)
            for i in range(n+1):
                for out, flip in ((-.06, 1), (-.22, -1)):
                    w.panel(w.length*i/n, DECKZ+.2, .55*flip, CRESTZ-DECKZ-.45, COPPER, out)
        else:
            w.box(w.length/2, DECKZ, w.length, .2, CRESTZ-DECKZ, COPPER, -.14)
    # Hooded dormers, two for every interval between the gables.
    for face, count in ((0, 12), (1, 6), (7, 8), (2, 2), (6, 1), (5, 3)):
        a, b = FOOT[face], FOOT[(face+1) % 8]
        c, d = CREST[face], CREST[(face+1) % 8]
        for tier, z in enumerate((82.9, 86)):
            t = (z-EAVE)/(DECKZ-EAVE)
            low = [tuple(p+(q-p)*t for p, q in zip(u, v)) for u, v in ((a, c), (b, d))]
            w = m.wall(*low)
            n = count if tier else max(1, count//2)
            if not tier and (not m.detail or face not in (0, 1, 7)):
                continue
            for i in range(n):
                s = w.length/2
                if tier and count > 3:
                    gap = (w.length-3.6)/(count/2)
                    s = 1.8+(i//2+.5)*gap+(i % 2*2-1)*gap*.23
                elif n > 1:
                    s = w.length*(i+.75)/(n+.5)
                m.box(*w.xy(s, -.35), z, 1.25, 1.75, 2.15, COPPER, w.angle,
                      top=False if tier else COPPER, bottom=False)
                w.panel(s, z+.35, .78, 1.45, room_window(PANE, *w.pt(s, z)), .56)
                if tier:
                    at = w.xy(s, -.2)
                    m.column(*at, z+2.15, 1.12, 1.75, COPPER, 4, upper=0, phase=w.angle+pi/4)


def rooftop(m):
    # The surveyed penthouse reaches 98.1 m. Placement of the rest is judged by eye.
    pent = [(6.2, 14.7), (-.1, 18.3), (-5.1, 1.5), (2.4, -.7), (5.7, 10.5),
            (8.9, 9.6), (10, 13.1)]
    m.prism(pent, DECKZ, 98.1, metal("77776f"), standing_seam("9b978d"))
    tilt = m.wall(PLAN[0], PLAN[1]).angle+pi/2
    for x, y in ((-3.7, -2.5), (-5.2, -7.6)):
        m.box(x, y, DECKZ, 5.6, 4.5, 4.4, metal("aeb0ad"), tilt, bottom=False)
        m.column(x, y, DECKZ+4.4, 1.75, .45, metal("80827f"), 8 if m.detail else 6, cap="3d4142")
        if m.detail:
            for k in (0, pi/2):
                m.box(x, y, DECKZ+4.86, 3.2, .3, .1, metal("b9bcb8"), tilt+k+.4, bottom=False)
    m.column(-1.2, -14.8, DECKZ, 2.05, 3, metal("807d76"), 10 if m.detail else 6, cap=False)
    m.column(-1.2, -14.8, DECKZ+3, 2.25, 1.1, metal("a5a49d"), 10 if m.detail else 6, upper=0)
    for i in range(5 if m.detail else 2):
        x, y = 1.2+i*(1.1 if m.detail else 3.2), 16.2-i*(.6 if m.detail else 1.75)
        m.column(x, y, 98.1, .2, 1.15, metal("b5b3ab"), 6)
        if m.detail:
            m.column(x, y, 99.25, .34, .25, metal("b5b3ab"), 6)
    if m.detail:
        for x, y in ((-7.6, -11.4), (-5.8, -12.6), (13, 10), (14.6, 9.4)):
            m.box(x, y, DECKZ, 1.3, 1.5, 1.2, metal("a3a39d"), tilt, bottom=False)
    # Flagpole
    m.column(3.4, 17.2, DECKZ, .11, 12, "d9d5cb", 5)
    for i in range(5 if m.detail else 1):
        h = 1.25/(5 if m.detail else 1)
        z = 102.5+i*h
        for flip in (0, 1):
            p = [(3.5, 17.2, z), (5.6, 16.6, z-.2), (5.6, 16.6, z+h-.2), (3.5, 17.2, z+h)]
            m.quad(*(p[::-1] if flip else p), ("ad493f" if i % 2 == 0 else "e4ddd0"))


def rear(m, walls):
    """Plain brick around the light court, and above the hotel next door."""
    for i, columns, low in ((4, 6, 44), (8, 4, 44), (5, 4, 10), (6, 4, 10), (7, 5, 10)):
        w = walls[i]
        top = UPPER+3 if i in WINGS else EAVE-2
        z = SHAFT+.95
        while z < top:
            if z > low:
                margin = 1.2
                if not m.detail:
                    if i in WINGS:
                        w.row(columns, z, 2, 1.1, glass(PANE), margin, .05)
                    else:
                        w.panel(w.length/2, z, w.length-3, 1.9, glass(PANE), .05)
                for k in range(columns):
                    s = margin+(w.length-2*margin)*(k+.5)/columns
                    pane(w, s, z, 1.1, 1.9, .05, False)
            z += STEP
    # A low roof covers the bottom of the court.
    yard = [PLAN[6], (13.9, -10.2), (18.2, -10.6), (21.4, -.7), PLAN[7]]
    m.prism(yard, 0, BASE-.4, BUFF, DECK)
    # The highest of the braces across the mouth of the court.
    a, b = (13.2, -9.9), (20.7, -.4)
    if m.detail:
        for z in (UPPER+.4, UPPER+3.3):
            m.beam((*a, z), (*b, z), .2, SHADE, 4)
        for i in range(4):
            p, q = [tuple(u+(v-u)*(i+k)/4 for u, v in zip(a, b)) for k in (0, 1)]
            m.beam((*p, UPPER+(.4 if i % 2 else 3.3)), (*q, UPPER+(3.3 if i % 2 else .4)),
                   .13, SHADE, 4)
    else:
        m.beam((*a, UPPER+1.8), (*b, UPPER+1.8), .3, SHADE, 4)


def build(m):
    walls = m.walls(BODY)
    for i, (a, b) in enumerate(edges(BODY)):
        tints = (GRANITE, STONE, STONE) if i in STREET else (BUFF, BUFF, STONE if i in WINGS else BUFF)
        for z, top, tint in zip((0, SHAFT, ARCADE), (SHAFT, ARCADE, EAVE), tints):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    m.cap(BODY, EAVE, DECK)

    for z, h, out, tint, wing in [
            (BASE, .55, .5, PALE, None), (SHAFT-.75, .7, .6, PALE, None),
            (UPPER, .5, .6, PALE, .3), (ARCADE-.35, .7, .8, PALE, .5),
            (LOFT, .5, .75, PALE, .45), (EAVE-.95, .95, 1.1, PALE, .75)]:
        band(m, z, h, out, tint, wing)
    if m.detail:
        band(m, SHAFT-1.15, .4, .3, FLORAL)
        band(m, EAVE-1.25, .3, .75, SHADE, .5)
        band(m, 0, .5, .12, "8c5b4e")

    # West Street, Albany Street, Cedar Street: wide bays, entrance, freight door.
    for i, n, door in ((0, 7, (3, -1)), (2, 4, (-1, 3)), (10, 5, (3, -1))):
        w = walls[i]
        ground(m, w, n, door)
        shaft(m, w, n)
        sixteenth(m, w, n)
        ends, wide, pitch = bays(w, n)
        crown(m, w, ends, wide, pitch)
        for s in wide:
            gable(m, w, s)
        for a, b in zip(wide, wide[1:]):
            w.box((a+b)/2, EAVE, pitch-3.9, .5, 1.9, PALE, -.3)
    for i, ends, wide in ((4, [2.3, 19.8], [7.8, 14.3]), (8, [], [3.9, 9.5])):
        crown(m, walls[i], ends, wide, 5.4)
        for s in wide:
            gable(m, walls[i], s)
    for i, j, r in ((10, 0, 2.6), (0, 2, 2.6), (2, 4, 2.4), (8, 10, 2.1)):
        p = walls[i].xy(walls[i].length-2.9, -r+.1)
        q = walls[j].xy(2.9, -r+.1)
        turret(m, (p[0]+q[0])/2, (p[1]+q[1])/2, r, walls[i], walls[j])
    rear(m, walls)
    roof(m, walls)
    rooftop(m)
