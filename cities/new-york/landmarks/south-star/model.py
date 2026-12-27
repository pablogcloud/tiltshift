"""The South Star, 80 John Street. Local +y faces John, +x Gold, -y Platt."""
from shapely.geometry import Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from art import ashlar, brick, glass, metal, rectangle, room_window, warm

PLACE = dict(name="The South Star", at=[-74.00685895, 40.70815182], angle=-39.3,
             group="tower", view=[0, 0, 56, 18.35, 52, -118], detail=95,
             anchor=[-2, 0, 105], replace=[[0, 0, 8, 8]])

BRICK = brick("dcc8ad")
STONE = ashlar("e2d8c5")
TRIM = "e3d9c5"
GROOVE = "a79c89"
BRONZE = "8b7665"
LATTICE = "b39b83"
GREEN = "71877b"
GRANITE = "5c5654"
TILE = "a06a55"
ROOF = "8d857b"
SHADOW = glass("29343a")
PANES = ("3b4a50", "4a5a5e", "2f3d44", "75807c", "435358")

FOOT = [(-9.81, -18.24), (6.5, -18.2), (16.15, -18.17), (14.24, -10.02), (13.67, -7.6),
        (12.77, 4.63), (11.82, 17.52), (-16.75, 17.51), (-13.69, 1.74), (-10.78, -13.26)]
SITE = Polygon(FOOT)
RECESS = .28
HALF = .58


def west(right, south, north):
    """A floor plate running from the party wall to a given Gold Street line."""
    return SITE.intersection(box(-30, south, right, north))


def columns(first, pitch, groups):
    out, at = [], first
    for n in groups:
        out += [at+pitch*i for i in range(n)]
        at += pitch*n+.55
    return out


JOHN = columns(-15.26, 1.95, (2, 3, 3, 3, 2))
PLATT = columns(-8.65, 1.95, (2, 3, 2, 3, 2))
GOLD = columns(-16.7, 2., (2, 3, 3, 3, 3, 2))

second = west(10.5, -15.9, 15.35)
third = west(7.45, -13.3, 12.45)
fourth = west(5.8, -11.3, 10.66)
fifth = unary_union([west(4.2, -9.6, 9.2), west(-5.1, -10.9, 0)])
pavilions = [west(-11.1, 15.35, 18), west(-6.2, -19, -15.9),
             SITE.intersection(box(6.6, 15.35, 20, 18)),
             SITE.intersection(box(10.5, 10, 20, 15.35)),
             SITE.intersection(box(10, -19, 20, -15.9)),
             SITE.intersection(box(10.5, -15.9, 20, -11.1))]
bays2 = [west(-5.5, 12.45, 14.6), west(.9, -15.3, -13.3)]
bays3 = [west(-5.5, 10.66, 12.4), west(-5.15, -13.2, -11.3)]

# Plan, floor, deck, parapet height and storeys, from the first setback up.
LEVELS = [
    (SITE, 14.2, 42.3, 1.25, 8),
    (unary_union([second]+pavilions), 42.3, 45.7, 1.5, 1),
    (second, 45.7, 52.7, 1., 2),
    (unary_union([third]+bays2), 52.7, 59.8, 1.2, 2),
    (third, 59.8, 66.7, 1.3, 2),
    (unary_union([fourth, box(5.8, -4.2, 7.45, 3.5)]+bays3), 66.7, 70.2, 1.1, 1),
    (unary_union([fourth]+bays3), 70.2, 73.7, 1.2, 1),
    (fourth, 73.7, 77.4, 1.6, 1),
    (fifth, 77.4, 84.2, 1.3, 2),
    (unary_union([box(-8.8, -8.5, 1.2, 7.6), box(1.2, -3.9, 2.9, 3.7)]), 84.2, 88, 1.2, 1),
    (box(-5.55, -8.5, 1.2, 7.6), 88, 94.2, 1.6, 1),
]


def outline(poly):
    p = orient(poly.simplify(.02))
    return list(p.exterior.coords)[:-1]


def pieces(shape):
    return [p for p in getattr(shape, "geoms", [shape]) if p.geom_type == "Polygon" and p.area > .15]


def windows(wall):
    """Common column lines keep the windows stacked through every setback."""
    if abs(wall.cs) > abs(wall.sn):
        lines, start, direction = (JOHN if wall.cs < 0 else PLATT), wall.a[0], wall.cs
    elif wall.sn > 0:
        lines, start, direction = GOLD, wall.a[1], wall.sn
    else:
        return []
    out = [(at-start)/direction for at in lines]
    out = sorted(s for s in out if HALF+.3 < s < wall.length-HALF-.3)
    # The short facet at the bend in Gold Street carries one centered bay.
    return out or ([wall.length/2] if lines is GOLD and 2 < wall.length < 3 else [])


def pier(wall, s0, s1, z, top, paint, deep=RECESS):
    m = wall.model
    m.quad(wall.pt(s0, z), wall.pt(s1, z), wall.pt(s1, top), wall.pt(s0, top), paint)
    if s0 > .01:
        m.quad(wall.pt(s0, z, -deep), wall.pt(s0, z), wall.pt(s0, top), wall.pt(s0, top, -deep), paint)
    if s1 < wall.length-.01:
        m.quad(wall.pt(s1, z), wall.pt(s1, z, -deep), wall.pt(s1, top, -deep), wall.pt(s1, top), paint)


def pane(wall, s, z, w, h, out, salt=0):
    x, y, _ = wall.pt(s, z)
    tint = PANES[(int(abs(x)*13)+int(abs(y)*29)+int(z*7)+salt) % len(PANES)]
    wall.panel(s, z, w, h, room_window(tint, x, y, z), out)


def facade(m, ring, z, top, storeys):
    step = (top-z)/storeys
    back = -RECESS if m.detail else 0
    for wall in m.walls(ring):
        at = windows(wall)
        if not m.detail:
            m.quad(wall.pt(0, z), wall.pt(wall.length, z),
                   wall.pt(wall.length, top), wall.pt(0, top), BRICK)
        else:
            stops = [0]+[v for s in at for v in (s-HALF, s+HALF)]+[wall.length]
            for a, b in zip(stops[::2], stops[1::2]):
                pier(wall, a, b, z, top, BRICK)
        for s in at:
            # Pierced brown spandrels form a continuous dark reveal.
            wall.panel(s, z, HALF*2, top-z, BRONZE, back+(.01 if m.detail else .05))
            for j in range(storeys):
                q = z+j*step
                if m.detail:
                    wall.panel(s, q+1.04, 1.16, 2.1, GREEN, back+.05)
                pane(wall, s, q+1.14, .96, 1.9, back+.1)
                if m.detail:
                    wall.panel(s, q+2.06, .98, .09, GREEN, back+.14)
                    # Two-sided sill, front and weathered top.
                    wall.panel(s, q+.93, 1.16, .12, GREEN, back+.2)
                    m.quad(wall.pt(s-HALF, q+1.05, back+.2), wall.pt(s+HALF, q+1.05, back+.2),
                           wall.pt(s+HALF, q+1.05, back+.05), wall.pt(s-HALF, q+1.05, back+.05), GREEN)
                    for a, b in ((-.54, .54), (.54, -.54)):
                        m.quad(*[wall.pt(s+u, q+v, back+.06) for u, v in
                                 ((min(a, b), .16 if a < b else .72), (max(a, b), .72 if a < b else .16),
                                  (max(a, b), .84 if a < b else .28), (min(a, b), .28 if a < b else .84))],
                               LATTICE)


def crown(m, shape, above, deck, height, terrace):
    """Roof plus a thin parapet along the edges left exposed by the next tier."""
    m.cap(outline(shape), deck, terrace)
    rim = shape.difference(shape.buffer(-.36, join_style=2))
    if above is not None:
        rim = rim.difference(above.buffer(.01, join_style=2))
    for p in pieces(rim):
        p = orient(p.simplify(.03))
        ring = list(p.exterior.coords)[:-1]
        holes = [list(h.coords)[:-1] for h in p.interiors]
        for path in [ring]+holes:
            m.sides(path, deck, path, deck+height, BRICK)
        m.cap(ring, deck+height, TRIM, holes)
    for wall in m.walls(outline(shape)):
        at = windows(wall)
        ends = [0]+[(a+b)/2 for a, b in zip(at, at[1:]) if b-a > 2.3]+[wall.length]
        for s in ends:
            s = min(max(s, .34), wall.length-.34)
            if at and (above is None or not above.buffer(.1).contains(Polygon(rectangle(*wall.xy(s), .1, .1)))):
                # Low brick finials mark the principal piers.
                if m.detail:
                    wall.box(s, deck+height, .62, .46, .5, TRIM, -.2)


def base(m):
    m.prism(FOOT, -1, 14.2, STONE, cap=False)
    for k, wall in enumerate(m.walls(FOOT)):
        if k >= 7:
            continue
        length = wall.length
        wall.panel(length/2, -1, length, 1.75, GRANITE, .06)
        # Three commercial storeys below the upper, ribbed limestone storey.
        n = max(1, round(length/5.5))
        if length > 4:
            for i in range(n):
                s = (i+.5)*length/n
                w = min(3.75, length/n-1.35)
                door = k == 6 and i == n//2
                garage = k == 0 and i == 0
                for j, (z, h) in enumerate(((.8, 2.75), (4.75, 2.05), (7.65, 2.05))):
                    if j == 0 and (door or garage):
                        continue
                    wall.panel(s, z-.12, w+.3, h+.24, BRONZE if j == 0 else GREEN, .08)
                    for d in (-1, 0, 1):
                        pane(wall, s+d*w/3, z, w/3-.13, h, .13, d)
                if garage:
                    wall.panel(s, 0, 3.7, 3.5, metal("4d5051"), .1)
        # A slim ledge, incised piers and the chevron band.
        wall.box(length/2, 10.32, length+.3, .5, .28, TRIM, .1)
        if m.detail:
            for z in (10.98, 11.58, 12.18):
                wall.panel(length/2, z, length, .13, GROOVE, .035)
        for s in windows(wall):
            wall.panel(s, 10.6, 1.42, 2.3, GREEN, .07)
            pane(wall, s, 10.7, 1.18, 2.1, .12)
            if m.detail:
                wall.panel(s, 11.7, 1.2, .09, GREEN, .16)
        wall.panel(length/2, 13.02, length, .92, GROOVE, .05)
        wall.box(length/2, 13.94, length+.3, .5, .26, TRIM, .1)
        if m.detail:
            teeth = max(1, round(length/1.15))
            w = length/teeth
            for i in range(teeth):
                for a, b, lo, hi in ((0, .5, 13.08, 13.66), (.5, 1, 13.66, 13.08)):
                    m.quad(wall.pt((i+a)*w, lo, .1), wall.pt((i+b)*w, hi, .1),
                           wall.pt((i+b)*w, hi+.22, .1), wall.pt((i+a)*w, lo+.22, .1), TRIM)

    # John Street entry with a plain bronze canopy and a bare flagpole.
    john = m.walls(FOOT)[6]
    s = (round(john.length/5.5)//2+.5)*john.length/round(john.length/5.5)
    john.panel(s, 0, 4.3, 4, BRONZE, .1)
    john.panel(s, .35, 2.5, 2.75, warm("8a7056"), .15)
    john.box(s, 3.35, 4.2, 2.2, .36, BRONZE, 1.1)
    if m.detail:
        for d in (-.62, 0, .62):
            john.panel(s+d, .35, .08, 2.75, BRONZE, .2)
    m.beam(john.pt(s-3.1, 10.6, .3), john.pt(s-3.1, 14.4, 3.2), .055, metal("c3c5bf"), 4)
    m.light(*john.pt(s, 2.9, 1.8), 6, "ffc58d")


def build(m):
    base(m)
    for i, (shape, z, deck, height, storeys) in enumerate(LEVELS):
        above = LEVELS[i+1][0] if i+1 < len(LEVELS) else None
        ring = outline(shape)
        facade(m, ring, z, deck, storeys)
        crown(m, shape, above, deck, height, TILE if i < 8 else ROOF)

    # Louvered cooling enclosure, fan and hipped bulkheads above the penthouse.
    steel = "7f847f"
    m.box(-2.2, -.25, 94.2, 5.6, 6.5, 9.2, steel, top="999c96", bottom=False)
    m.column(-2.2, -.25, 103.4, 1.75, .25, metal("555a5a"), 14 if m.detail else 8, cap=metal("343a3c"))
    for y, d in ((5.1, 3.3), (-6., 3.2)):
        low = rectangle(-2.2, y, 5.4, d)
        m.prism(low, 94.2, 95.9, steel, cap=False)
        m.prism(low, 95.9, 97.5, "999c94", roof=rectangle(-2.2, y, 2.2, .7))
    if m.detail:
        for wall in m.walls(rectangle(-2.2, -.25, 5.6, 6.5)):
            n = round(wall.length/.7)
            for j in range(n):
                wall.panel((j+.5)*wall.length/n, 96, .24, 6.9, "5b6160", .04)
        for a in (0, 1.5708):
            m.box(-2.2, -.25, 103.66, 3.1, .3, .05, steel, a, bottom=False)
        for x, y in ((-7.2, 3.5), (-7.2, -5.5), (2.05, 0)):
            m.box(x, y, 88, 1.1, 2.2, 1, steel, bottom=False)
