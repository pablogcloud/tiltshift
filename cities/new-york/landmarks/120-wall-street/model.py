"""120 Wall Street. Kahn's stepped limestone and brick office ziggurat.

Plan axes follow the streets. U runs along South Street from Wall Street
toward Pine Street, V runs inland. Both start at the Wall and South corner.
"""
from art import ashlar, brass, brick, glass, metal, room_window, warm

U0, V0 = 28.98, 17.96
PLACE = dict(name="120 Wall Street", at=[-74.0059613, 40.7047765], angle=40.73,
             group="tower", detail=74, view=[0, 0, 62, 17.85, 58, -16],
             anchor=[1, 4, 132.4], replace=[[0, 0, 8, 8]])

WALL = brick("d3c3a9")
SPANDREL = "b3a58e"
PALE = ashlar("e8dfcc")
BASE = ashlar("e2d5b6")
GRANITE = ashlar("8f655a")
FRAME = metal("343a3d")
ROOF = "9b9588"
PANES = ("41525c", "4b5d66", "36464f")
STOREY = 3.62

# City footprint, turned to the street axes.
PLAN = [(0,0), (61.2,0), (55.5,36.3), (55.3,37.2), (51.9,36.9), (45.5,36.3),
        (45.2,37.7), (44.7,39.4), (36.6,38.6), (22.3,37.1), (22.4,36.4),
        (17.9,35.8), (18.1,34.5), (-4.2,31.4)]
# South Street divides into wing, shaft, centre, shaft, wing.
SPLIT = [16.35, 23.1, 38.4, 45.2]
# bottom, top, (wings, shafts, centre) front lines, Wall and Pine corners
# front/rear, and an optional recess in Pine Street (v, v, u).
TIERS = [
    (39.5, 62.0, (0, 0, 0), (0, -4.2), (61.2, 55.9), None),
    (62.0, 69.4, (2.3, 0, 2.2), (1.6, -3), (59.2, 53.9), (18.3, 21.3, 51.5)),
    (69.4, 76.6, (5.2, 4.8, 2.2), (3.6, -.3), (56, 51.1), (18.3, 21.3, 51.5)),
    (76.6, 80.4, (5.2, 4.8, 5.2), (3.6, -.3), (56, 51.1), (18.3, 21.3, 51.5)),
    (80.4, 87.3, (6.4, 4.8, 6.4), (5.5, 1.4), (53.9, 49.2), None),
    (87.3, 94.6, (9.7, 9.3, 6.4), (7.6, 4), (50.4, 46.5), None),
    (94.6, 98.2, (9.7, 9.3, 9.7), (7.6, 4), (50.4, 46.5), None),
    (98.2, 105.4, (11.6, 9.3, 11.6), (9.1, 6.2), (48.7, 45), None),
    (105.4, 112.6, (14, 14, 11.6), (11.5, 8.6), (45.2, 41.9), (20, 24.7, 40.7)),
    (112.6, 116.3, (14, 14, 14), (11.5, 8.6), (45.2, 41.9), (20, 24.7, 40.7)),
]


def bays():
    """Window centres and widths on South Street, 22 across."""
    out = [(1.75+2.56*i, 1.75) for i in range(5)]+[(14.95, 1.15)]
    out += [(18.35, 1.6), (21.1, 1.6), (24.15, 1.15)]
    out += [(26.75+2.67*i, 1.75) for i in range(4)]
    out += [(37.35, 1.15), (40.4, 1.6), (43.2, 1.6), (46.5, 1.15)]
    return out+[(49.2+2.56*i, 1.75) for i in range(5)]


FRONT = bays()
SIDE = [(1.8+2.79*i, 1.75) for i in range(13)]
REAR = [(12.4+2.75*i, 1.7) for i in range(16)]


def local(p):
    return p[0]-U0, p[1]-V0


def ring_of(front, left, right, recess):
    """Counterclockwise corners, each with the name of the edge that follows."""
    wing, shaft, centre = front
    cuts = [left[0], *SPLIT, right[0]]
    pts = []
    for i, v in enumerate((wing, shaft, centre, shaft, wing)):
        a, b = max(cuts[i], left[0]), min(cuts[i+1], right[0])
        if b-a < .1:
            continue
        if pts and abs(pts[-1][0][1]-v) < .01:
            pts.pop()
        else:
            pts.append(((a, v), "front"))
        pts.append(((b, v), None))
    pts[-1] = (pts[-1][0], "pine")
    v0 = pts[-1][0][1]
    if recess:
        a, b, u = recess
        def side(v):
            return right[0]+(right[1]-right[0])*(v-v0)/(33.9-v0)
        pts += [((side(a), a), None), ((u, a), None), ((u, b), None), ((side(b), b), "pine")]
    return pts+[((right[1], 33.9), "rear"), ((left[1], 31.4), "wall")]


def inset(ring, d):
    """Offset a counterclockwise ring inward by d."""
    out = []
    n = len(ring)
    for i in range(n):
        lines = []
        for a, b in ((ring[i-1], ring[i]), (ring[i], ring[(i+1)%n])):
            x, y = b[0]-a[0], b[1]-a[1]
            k = (x*x+y*y)**.5
            nx, ny = -y/k, x/k
            lines.append((nx, ny, nx*a[0]+ny*a[1]+d))
        (a, b, c), (e, f, g) = lines
        det = a*f-b*e
        out.append(((c*f-b*g)/det, (a*g-c*e)/det) if abs(det) > .02
                   else (ring[i][0]+a*d, ring[i][1]+b*d))
    return out


def terrace(m, ring, top, depth=.8):
    """Parapet with a coping, over a lowered roof."""
    if not m.detail:
        m.cap(ring, top, ROOF)
        return
    inner = inset(ring, .4)
    m.cap(ring, top, PALE, [inner])
    m.sides(inner[::-1], top-depth, inner[::-1], top, WALL)
    m.cap(inner, top-depth, ROOF)


def positions(edge, a, b):
    """Local wall distance and width of every bay fitting on this edge."""
    length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    axis, grid = {"front": (0, FRONT), "rear": (0, REAR),
                  "pine": (1, SIDE), "wall": (1, SIDE)}[edge]
    for q, w in grid:
        s = (q-a[axis])/(b[axis]-a[axis])*length
        if w/2+.35 < s < length-w/2-.35:
            yield s, w


def windows(m, edge, a, b, bottom, top):
    wall = m.wall(local(a), local(b))
    first = round((bottom-62)/STOREY)
    last = round((top-62)/STOREY)
    slots = list(positions(edge, a, b))
    for s, w in slots:
        if edge == "rear" and bottom < 105 and a[0]-s < 37:
            continue       # Hard against the neighbouring tower
        if m.detail:
            wall.panel(s, bottom+.05, w, top-bottom-.9, SPANDREL, .035)
        for k in range(first, last):
            z = 62+k*STOREY+.72
            pane = room_window(PANES[(k*5+round(s*3)) % 3], *wall.pt(s, z))
            wall.panel(s, z, w, 2.05, pane, .08)
            if m.detail and edge != "rear":
                wall.panel(s, z+1.93, w, .14, "746d62", .11)
    if m.detail and edge != "rear" and top-bottom > 6:
        # Shallow brick piers cast the vertical rhythm between the bays.
        for (s, w), (t, x) in zip(slots, slots[1:]):
            left, right = s+w/2+.14, t-x/2-.14
            if .3 < right-left < 3:
                p, r = wall.pt(left, bottom, .2), wall.pt(right, bottom, .2)
                h = top-.82
                m.quad(p, r, (*r[:2], h), (*p[:2], h), WALL)
                i, j = wall.pt(left, bottom), wall.pt(right, bottom)
                m.quad(i, p, (*p[:2], h), (*i[:2], h), WALL)
                m.quad(r, j, (*j[:2], h), (*r[:2], h), WALL)


def band(m, a, b, top, tint=PALE, h=.8, out=.24):
    """A projecting stone course with its own upper and lower faces."""
    w = m.wall(local(a), local(b))
    p = [w.xy(-.0, 0), w.xy(w.length, 0), w.xy(w.length+out*.6, out), w.xy(-out*.6, out)]
    z = top-h
    m.quad((*p[3], z), (*p[2], z), (*p[2], top), (*p[3], top), tint)
    m.quad((*p[3], top), (*p[2], top), (*p[1], top), (*p[0], top), tint)
    if m.detail:
        m.quad((*p[0], z), (*p[1], z), (*p[2], z), (*p[3], z), tint)
        m.quad((*p[0], z), (*p[3], z), (*p[3], top), (*p[0], top), tint)
        m.quad((*p[2], z), (*p[1], z), (*p[1], top), (*p[2], top), tint)


def block(m, u, v, z, w, d, h, tint, top=None):
    m.box(*local((u, v)), z, w, d, h, tint, 0, top, False)


def portal(m, a, b, s):
    """Red granite surround, brass grille and a dark curved marquee, unlettered."""
    w = m.wall(local(a), local(b))
    for q in (-2.35, 2.35):
        w.box(s+q, 0, 1.1, .7, 10.7, GRANITE, .2)
    w.box(s, 9.5, 3.6, .7, 1.2, GRANITE, .2)
    w.panel(s, 0, 3.6, 3, warm("a88e5c"), .12)
    w.panel(s, 3.9, 3.6, 5.6, brass("b9924a"), .12)
    w.box(s, 3, 3.6, .9, .9, FRAME, .4)
    if m.detail:
        for q in (-1.35, -.45, .45, 1.35):
            # Tapered fretwork reduced to plain rising chevrons.
            for i in range(5):
                z = 4+i*1.1
                m.tri(w.pt(s+q-.33, z, .16), w.pt(s+q+.33, z, .16),
                      w.pt(s+q, z+1, .16), "3a3225")
        for q in (-.9, 0, .9):
            w.panel(s+q, 0, .1, 3, brass("b9924a"), .16)
        w.panel(s, 3.12, 3.5, .1, brass("b9924a"), .88)
        w.panel(s, 3.68, 3.5, .1, brass("b9924a"), .88)
        for q in (-2.6, -2.1, 2.1, 2.6):
            w.panel(s+q, .3, .07, 10.1, "6f4c44", .58)


def street(m):
    m.prism([local(p) for p in PLAN], -1, 39.5, WALL, cap=False)
    m.cap([local(p) for p in PLAN], 39.5, ROOF)
    corners = [((0, 0), (61.2, 0), 11, 7, "front"),
               ((61.2, 0), (55.5, 36.3), 6, None, "pine"),
               ((-4.2, 31.4), (0, 0), 5, 2, "wall")]
    for a, b, count, door, edge in corners:
        w = m.wall(local(a), local(b))
        # Limestone lower floors, capped by a belt course.
        w.panel(w.length/2, -1, w.length, 23.2, BASE, .02)
        band(m, a, b, 22.35, BASE, .4, .3)
        step = w.length/count
        for i in range(count):
            s = (i+.5)*step
            if i == door:
                portal(m, a, b, s)
                continue
            wide = step-1.15
            if m.detail:
                w.panel(s, .1, wide, 7.35, FRAME, .06)
            lights = warm if (i*3+count) % 5 == 0 else glass
            w.panel(s, .55, wide-.3, 3.75, lights("465963"), .11)
            w.panel(s, 6, wide, 1.45, GRANITE, .11)
            if m.detail:
                w.panel(s, 4.4, wide-.3, .7, "aeb1ab", .11)
                w.panel(s, .55, .12, 3.75, FRAME, .16)
                w.panel(s, 1.45, wide-.3, .09, FRAME, .16)
                for z in (5.3, 5.55, 5.8):
                    w.panel(s, z, wide-.3, .1, "687074", .11)
        for s, width in positions(edge, a, b):
            if door is not None and abs(s-(door+.5)*step) < 3:
                rows = (-14, -13, -12)
            else:
                rows = (-15, -14, -13, -12)
            for k in rows:
                z = 62+k*STOREY+.8
                x = width+.25 if k < -12 else width
                w.panel(s, z, x, 1.95, room_window(PANES[(k+round(s)) % 3], *w.pt(s, z)), .08)
                if m.detail and k < -12:
                    for q in ((-x/6, x/6) if width > 1.2 else (0,)):
                        w.panel(s+q, z, .13, 1.95, BASE, .12)
        windows(m, edge, a, b, 62-11*STOREY, 62)
    w = m.wall(local((-4.2, 31.4)), local((0, 0)))
    for s in (w.length/2-3.7, w.length/2+3.7):
        m.beam(w.pt(s, 11.3, .1), w.pt(s, 14.4, 4), .075, metal("c8c8c0"), 4)


def shaft_top(m, u, v, top):
    """Serrated stone finial above the paired-window shafts."""
    for q in (-2.75, 2.75):
        block(m, u+q, v+.35, top-.8, 1.3, 1.1, 1.15, PALE)
    if m.detail:
        for q in (-1.5, -.5, .5, 1.5):
            block(m, u+q, v+.25, top-1.5, .38, 1.1, 1.75, PALE)


def tower(m):
    rings = [ring_of(*t[2:]) for t in TIERS]
    for i, (z, top, front, *_) in enumerate(TIERS):
        ring = rings[i]
        points = [local(p) for p, _ in ring]
        # Walls run below the parapet of the terrace in front of them.
        m.sides(points, z if i == 0 else z-.8, points, top, WALL)
        terrace(m, points, top)
        above = TIERS[i+1] if i+1 < len(TIERS) else None
        for j, (a, edge) in enumerate(ring):
            b = ring[(j+1) % len(ring)][0]
            if edge is None:
                continue
            if i or edge == "rear":
                windows(m, edge, a, b, z, top)
            if edge == "rear":
                continue
            if edge == "front" and above:
                mid = (a[0]+b[0])/2
                part = 0 if mid < SPLIT[0] or mid > SPLIT[3] else 2 if SPLIT[1] < mid < SPLIT[2] else 1
                if i == 0:
                    # Only wings and centre stop here. The shafts carry on.
                    for c, d in ((0, SPLIT[0]), (SPLIT[1], SPLIT[2]), (SPLIT[3], 61.2)):
                        band(m, (c, 0), (d, 0), top)
                    continue
                if above[2][part] == front[part]:
                    continue
            if edge in ("wall", "pine") and above and above[3] == TIERS[i][3]:
                continue
            band(m, a, b, top)
    for v, top in ((0, 69.4), (4.8, 87.3), (9.3, 105.4)):
        for u in (19.72, 41.8):
            shaft_top(m, u, v, top)


def crown(m):
    # Lower western shoulder beside the last full tier.
    west = [(12.4, 16.5), (21, 16.5), (21, 32.6), (10, 31.9)]
    m.prism([local(p) for p in west], 115.5, 122.9, WALL, cap=False)
    terrace(m, [local(p) for p in west], 122.9)
    main = [(20, 14), (41.5, 14), (38.7, 30.9), (17.6, 29.7)]
    m.prism([local(p) for p in main], 115.5, 128.4, WALL, cap=False)
    terrace(m, [local(p) for p in main], 128.4, .3)
    rear = [(38.7, 30.9), (38.3, 33.4), (17.4, 32.4), (17.6, 29.7)]
    m.prism([local(p) for p in rear], 115.5, 122.9, WALL, cap=ROOF)
    for a, b, edge in ((main[0], main[1], "front"), (main[1], main[2], "pine"),
                       (main[2], main[3], "rear")):
        windows(m, edge, a, b, 116.3, 127.16)
        band(m, a, b, 128.4, PALE, 1.1)
    windows(m, "wall", west[3], west[0], 116.3, 122.9)
    windows(m, "front", west[0], (20, 16.5), 116.3, 122.9)
    band(m, west[3], west[0], 122.9, PALE, .7)
    band(m, west[0], (20, 16.5), 122.9, PALE, .7)
    band(m, main[3], main[0], 128.4, PALE, 1.1)

    # A serrated parapet hides the roof plant.
    top = [(20.9, 15.4), (39.9, 15.4), (37.8, 29.4), (19.3, 28.8)]
    points = [local(p) for p in top]
    inner = inset(points, .55)
    m.sides(points, 128.1, points, 131.3, PALE)
    m.cap(points, 131.3, PALE, [inner])
    m.sides(inner[::-1], 129.7, inner[::-1], 131.3, WALL)
    m.cap(inner, 129.7, "77756f")
    for i in range(4):
        w = m.wall(points[i], points[(i+1) % 4])
        for s in (1.6, w.length-1.6):
            w.box(s, 128.1, 3.2, .8, 4.3, PALE, -.1)
        n = 5 if i % 2 == 0 else 3
        for j in range(n):
            s = 3.2+(w.length-6.4)*(j+.5)/n
            w.box(s, 128.1, 1.25, .95, 4.3, PALE, .05)
            if m.detail and i != 2:
                # Ribs descend over the shoulder toward the top storey.
                w.box(s, 126.6, .45, .5, 2.5, PALE, 1.5 if i == 0 else 1.7)
    # Roof hatch, two small units and pipe run seen from above.
    block(m, 29.8, 22.3, 129.7, 3, 3, .8, "8a8780", "2c3233")
    block(m, 32, 23.4, 129.7, 1.4, 1.5, 1.3, "d8d8d0")
    block(m, 26.4, 23.7, 129.7, 1.3, 1.3, .9, "dedcd3")
    if m.detail:
        m.beam((*local((31.5, 24.2)), 129.95), (*local((33.8, 27.7)), 129.95), .14, "aaa9a2", 4)
        for i in range(5):
            block(m, 22.2, 18.2+1.75*i, 129.7, .9, 1.1, .7+.15*(i % 2), "a19f98")
    # Flat grey plant deck on the western terrace.
    block(m, 15.2, 24, 122.1, 4.1, 12.6, .55, "a5a5a1")


def build(m):
    street(m)
    tower(m)
    crown(m)
