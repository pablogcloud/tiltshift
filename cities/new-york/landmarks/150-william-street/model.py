"""150 William Street, the 1927 Royal Insurance building.

A limestone wedding cake with a loggia and two gabled roof pavilions. Every
ring runs Fulton (south), Gold (east), Ann (north), William (west).
"""
from math import hypot

from art import (ashlar, along, circle, edges, glass, metal, room_window,
                 standing_seam, warm)

PLACE = dict(name="150 William Street", group="tower",
             at=[-74.0057918, 40.7095276], angle=0, replace=[[0, 0, 6, 6]],
             anchor=[21, -15, 92], view=[-2, 0, 42, 18, 56, 330], detail=90)

STONE = ashlar("d2c2a4")
BASE = ashlar("c3b192")
TRIM = "dfd2b8"
SHADE = "a08e73"
DECK = "8b857a"
COPPER = standing_seam("86a38c")
FRAME = metal("4c4a45")
BRONZE = metal("8d6a40")
STEEL = metal("cfccc2")
PANE = "46545c"
DARK = glass(PANE)

GROUND = [(-43.08, 7.8), (21.48, -35.09), (43.63, -8.33), (-22.13, 35.43)]
SECOND = [(-40.7, 7.8), (21, -33.5), (40.5, -8.9), (-22.2, 33)]
THIRD = [(-37.2, 8.4), (20.6, -30.4), (37.2, -9.2), (-21.4, 29.4)]
FOURTH = [(-36, 8.6), (20.2, -28.9), (35.8, -9.5), (-21, 28.3)]
LOGGIA = [(-33.9, 9.2), (20, -26.5), (33.1, -9.9), (-21, 26.7)]
ATTIC = [(-30.5, 10.4), (-5.7, -5.9), (-6.9, -7.7), (19.1, -24.9),
         (21.5, -21.4), (22.8, -22.3), (29.2, -13.8), (28.8, -13.5),
         (31.4, -9.4), (5, 8.1), (3.6, 5.9), (-21.4, 22.5), (-22.6, 20.7),
         (-23.5, 21.3), (-29.9, 12.8), (-29.2, 12.3)]
# The narrow roof block, and the taller pavilion at its Gold Street end.
SPINE = [(-29.9, 12.8), (13.6, -16.2), (19.5, -7.4), (-23.5, 21.3)]
EAST = [(13.6, -16.2), (22.8, -22.3), (29.2, -13.8), (19.5, -7.4)]


def offset(ring, d):
    """Move every side of a counterclockwise ring outward by d metres."""
    out = []
    for p, a, b in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        (ux, uy), (vx, vy) = ((r[0]-q[0], r[1]-q[1]) for q, r in ((p, a), (a, b)))
        u, v = hypot(ux, uy), hypot(vx, vy)
        n, k = (uy/u, -ux/u), (vy/v, -vx/v)
        f = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((a[0]+f*(n[0]+k[0]), a[1]+f*(n[1]+k[1])))
    return out


def ledge(m, ring, z, h, out, cap=None):
    m.prism(offset(ring, out), z, z+h, TRIM, cap=cap, bottom=True)


def parapet(m, ring, z, top, thick=.45):
    inner = offset(ring, -thick)
    m.sides(ring, z, ring, top, STONE)
    m.sides(inner[::-1], z, inner[::-1], top, SHADE)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)


def bays(length, side):
    """Paired windows at a steady pitch. The leftover ends get their own group."""
    n, pitch = (12, 4.99) if side % 2 == 0 else (5, 4.9)
    pitch = min(pitch, (length-.8)/n)
    end = (length-n*pitch)/2
    pairs = [end+(i+.5)*pitch for i in range(n)]
    columns = [(s+d, 1.45) for s in pairs for d in (-1.02, 1.02)]
    if end > 6.3:
        ends = [(end-1.35, 1.3), (end-3.8, 2.5), (end-6.25, 1.3)]
    elif end > 4.4:
        ends = [(end-1.4, 1.45), (end-3.44, 1.45)]
    elif end > 2.4:
        ends = [(end-1.3, 1.45)]
    else:
        ends = []
    columns += ends+[(length-s, w) for s, w in ends]
    piers = [end+i*pitch for i in range(n+1)]
    return pairs, columns, piers, end


def windows(m, wall, columns, z, h):
    panes = [(s, w, room_window(PANE, *wall.pt(s, z))) for s, w in columns]
    if not m.detail:
        # Two dark neighbors share one pane of the same area. Lit rooms stay put.
        merged = []
        for s, w, paint in panes:
            if (merged and paint == DARK == merged[-1][2] and w == merged[-1][1] == 1.45
                    and abs(s-merged[-1][0]) < 2.1):
                paint = merged.pop()[2]
                s, w = s-1.02, 2.9
            merged.append((s, w, paint))
        panes = merged
    for s, w, paint in panes:
        wall.panel(s, z, w, h, paint, .15)
        if m.detail:
            wall.panel(s, z+h*.5, w, .11, FRAME, .2)
            if w > 2:
                wall.panel(s, z, .16, h, FRAME, .21)


def tier(m, ring, low, high, rows, deck=.8):
    """One setback, finished by a cornice, terrace and low parapet."""
    m.prism(ring, low, high-deck, STONE, cap=False)
    step = (high-.9-low)/rows
    for side, wall in enumerate(m.walls(ring)):
        _, columns, piers, _ = bays(wall.length, side)
        for row in range(rows):
            windows(m, wall, columns, low+step*(row+.24), step*.58)
        if m.detail:
            for s in piers:
                if .6 < s < wall.length-.6:
                    wall.box(s, low, .85, .5, high-low-1.1, STONE)
    ledge(m, ring, high-deck-.4, .4, .45, DECK)
    parapet(m, ring, high-deck, high)


def shopfront(m, wall, s, side, i):
    open_late = (side, i) in ((0, 3), (0, 9), (2, 5))
    pane = warm("80705a") if open_late else DARK
    if m.detail:
        wall.arch(s, .35, 3.72, 6.0, SHADE, .07, 8)
    wall.arch(s, .55, 3.2, 5.5, pane, .15, 8 if m.detail else 4)
    if m.detail:
        for z in (2.9, 4.4):
            wall.panel(s, z, 3.2, .14, BRONZE, .21)
        for d in (-.55, .55):
            wall.panel(s+d, .55, .1, 4.0, BRONZE, .22)


def awning(m, wall, s):
    """The plain red hoods over the Fulton Street shops."""
    red = "a8413a"
    rows = [(1.55, 3.0), (1.1, 3.9), (0, 4.35)]
    for (r, z), (q, y) in zip(rows, rows[1:]):
        for (a, b), (c, d) in zip(((-1.75, -.9), (-.9, .9), (.9, 1.75)),
                                  ((-1.75, -.7), (-.7, .7), (.7, 1.75))):
            def out(v, reach): return .25+(reach if abs(v) < 1.7 else 0)
            m.quad(wall.pt(s+a, z, out(a, r)), wall.pt(s+b, z, out(b, r)),
                   wall.pt(s+d, y, out(d, q)), wall.pt(s+c, y, out(c, q)), red)


def portal(m, wall, s):
    wall.box(s, -1.5, 5.3, 1.1, 10.1, BASE, 0, TRIM)
    wall.box(s, 7.3, 5.9, 1.7, .5, TRIM)
    wall.box(s, 8.6, 6.0, 2.0, .45, TRIM)
    wall.arch(s, .1, 3.2, 6.3, warm("9b7747"), .62, 10 if m.detail else 4)
    # A blank stone tablet replaces the carved emblem.
    wall.panel(s, 9.3, 4.1, 1.5, SHADE, .1)
    if m.detail:
        for d in (-.55, .55):
            wall.panel(s+d, .1, .14, 4.2, BRONZE, .69)
        for z in (2.7, 4.3):
            wall.panel(s, z, 3.2, .24, BRONZE, .7)
        for d in (-2.2, 2.2):
            wall.box(s+d, 0, .6, .4, 7.3, TRIM, .65)
    m.beam(wall.pt(s, 15.8, .3), wall.pt(s, 21.5, 5.4), .09, STEEL, 4)


def lower(m):
    m.prism(GROUND, -1.5, 11, BASE, cap=False)
    m.prism(GROUND, 11, 44.3, STONE, cap=False)
    for side, wall in enumerate(m.walls(GROUND)):
        pairs, columns, piers, end = bays(wall.length, side)
        arches = [end/2]+pairs+[wall.length-end/2]
        for i, s in enumerate(arches):
            if side == 3 and i == 3:
                portal(m, wall, s)
            elif side == 3 and i == 4:   # The open subway entrance.
                wall.arch(s, .1, 3.3, 6.0, warm("c9bfa7"), .15, 8 if m.detail else 4)
            else:
                shopfront(m, wall, s, side, i)
                if m.detail and side == 0 and 2 <= i <= 12:
                    awning(m, wall, s)
        second = [c for c in columns if side != 3 or abs(c[0]-wall.length/2) > 2]
        windows(m, wall, second, 7.55, 2.7)
        windows(m, wall, columns, 12.1, 2.8)
        for row in range(6):
            windows(m, wall, columns, 16.6+4.2*row, 2.75)
        windows(m, wall, columns, 41.35, 2.1)
        if m.detail:
            for s, w in columns:
                for row in range(5):
                    wall.panel(s, 19.75+4.2*row, w, .75, SHADE, .09)
            for s in piers:
                wall.box(s, 15.8, 1.15, .6, 25.1, STONE)
                wall.panel(s, 12, .95, 2.9, TRIM, .1)
        else:
            for s in piers:
                wall.panel(s, 15.8, 1.15, 25.1, TRIM, .12)
    ledge(m, GROUND, 11, .55, .55)
    ledge(m, GROUND, 15.2, .55, .5)
    ledge(m, GROUND, 40.8, .3, .4)
    ledge(m, GROUND, 43.7, .6, .75, DECK)
    parapet(m, GROUND, 44.3, 45.1)


def loggia(m):
    low, high = 70.8, 76.7
    m.prism(LOGGIA, low-.8, 71.5, STONE, cap=TRIM)
    core = offset(LOGGIA, -1.25)
    m.prism(core, 71.5, 75.2, SHADE, cap=False)
    m.prism(LOGGIA, 75.2, high-.8, STONE, cap=False, bottom=True)
    for side, wall in enumerate(m.walls(LOGGIA)):
        pairs, _, piers, end = bays(wall.length, side)
        inside = m.walls(core)[side]
        for s in pairs:
            for d in (-1.05, 1.05):
                at = s+d-1.25
                inside.panel(at, 71.7, 1.4, 3.1,
                             room_window(PANE, *inside.pt(at, 71.7)), .1)
            m.column(*wall.xy(s, -.5), 71.5, .4, 3.7, TRIM,
                     10 if m.detail else 5, .34, cap=False)
        for s in piers[1:-1]:
            wall.box(s, 71.5, 1.15, .95, 3.7, STONE, -.5, False)
        # Solid corners close the row of columns.
        for s in (end/2, wall.length-end/2):
            wall.box(s, 71.5, max(end, .9)+.5, 1.2, 3.7, STONE, -.62, False)
    ledge(m, LOGGIA, high-1.15, .4, .65, DECK)
    parapet(m, LOGGIA, high-.75, high)


def gable(m, ring, low, eave, ridge, arches=0, ends=(True, True)):
    """Stone walls below a green metal roof, with a pediment at each open end."""
    sw, se, ne, nw = ring
    west, east = along(sw, nw, .5), along(se, ne, .5)
    m.prism(ring, low, eave, STONE, cap=False)
    m.tri((*nw, eave), (*sw, eave), (*west, ridge-.1), SHADE)
    m.tri((*se, eave), (*ne, eave), (*east, ridge-.1), SHADE)
    big = offset(ring, .4)
    a, b, c, d = big
    p, q = along(a, d, .5), along(b, c, .5)
    lip = eave-.12
    m.quad((*a, lip), (*b, lip), (*q, ridge), (*p, ridge), COPPER)
    m.quad((*c, lip), (*d, lip), (*p, ridge), (*q, ridge), COPPER)
    for face, on, foot, peak in ((m.wall(nw, sw), ends[0], (d, a), p),
                                 (m.wall(se, ne), ends[1], (b, c), q)):
        if not on:
            continue
        face.box(face.length/2, eave-.45, face.length+.5, .8, .42, TRIM)
        for f in foot:
            m.beam((*f, lip), (*peak, ridge-.1), .2, TRIM, 4)
        for i in range(arches):
            s = face.length/2+(i-(arches-1)/2)*2.3
            face.arch(s, eave-4.3, 1.3, 3.1,
                      room_window(PANE, *face.pt(s, eave)), .12, 8 if m.detail else 4)


def section(t, u):
    """The part of the roof block between two fractions of its length."""
    a, b, c, d = SPINE
    return [along(a, b, t), along(a, b, u), along(d, c, u), along(d, c, t)]


def cooling(m):
    ring = section(.43, .85)
    m.prism(ring, 80.4, 86.2, STONE, cap=DECK)
    a, b, c, d = ring
    top = 88.7
    inner = offset(ring, -1.9)
    for r in (ring, inner):
        for u, v in edges(r):
            m.beam((*u, top), (*v, top), .17, STEEL, 4)
        for u in r:
            m.beam((*u, 86.2), (*u, top), .16, STEEL, 4)
    if m.detail:
        for (u, v), (p, q), n in zip(edges(ring), edges(inner), (14, 6, 14, 6)):
            for i in range(1, n):
                m.beam((*along(u, v, i/n), top), (*along(p, q, i/n), top), .11, STEEL, 4)
    # Survey outline of the cooling unit, with its pair of fans.
    unit = [(-6.86, .99), (5.45, -7.4), (8.21, -3.34), (-4.09, 5.05)]
    m.prism(unit, 86.2, 87.5, "9d917d")
    west, east = along(unit[0], unit[3], .5), along(unit[1], unit[2], .5)
    for t in (.27, .73):
        x, y = along(west, east, t)
        m.column(x, y, 87.5, 2.1, .7, STEEL, 16 if m.detail else 8, cap="3d4144")
        if m.detail:
            for px, py in circle(x, y, 1.9, 8):
                m.beam((x, y, 88.26), (px, py, 88.26), .1, STEEL, 3)


def build(m):
    lower(m)
    tier(m, SECOND, 44.3, 53.7, 2)
    tier(m, THIRD, 52.9, 65.4, 3)
    tier(m, FOURTH, 64.6, 70.8, 1)
    loggia(m)
    # The recessed attic, with a parapet around its long roof terraces.
    m.prism(ATTIC, 75.95, 80.4, STONE, cap=DECK)
    parapet(m, ATTIC, 80.4, 81.2, .35)
    for i, n in ((0, 6), (2, 6), (8, 6), (10, 6)):
        wall = m.walls(ATTIC)[i]
        for k in range(n):
            s = wall.length*(k+.5)/n
            wall.panel(s, 77.4, 1.5, 2.1, room_window(PANE, *wall.pt(s, 77.4)), .13)
    gable(m, section(0, .41), 80.4, 85.3, 87.6, 4, (True, False))
    cooling(m)
    gable(m, section(.86, .995), 80.4, 84.4, 86.4, ends=(False, False))
    gable(m, EAST, 80.4, 88.9, 91.4, 3)
    # Small mechanical frames on the Ann Street terrace.
    for x, y in ((14.6, -1.3), (20.1, -4.9)):
        m.box(x, y, 80.4, 3.2, 1.7, 1.9, metal("8a5a45"), -.587, bottom=False)
