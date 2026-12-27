"""Standard Oil Building, 26 Broadway: a curved limestone street wall, a tower
square to the harbour grid and a stepped cap under a brazier.

Local axes are east and north. Heights are lidar elevations less 4.9 m, the
pack's terrain level at the origin.
"""
from math import atan2
from art import (ashlar, brick, circle, edges, glass, masonry, metal,
                 rectangle, room_window, scale, window)

PLACE = dict(name="Standard Oil Building", at=[-74.01287, 40.70548], angle=0, group="building",
             detail=100, view=[-4, -4, 74, 17.62, 55, 66], anchor=[-5.6, -13.9, 156],
             replace=[[-1.6, -3.6, 8, 8]])

STONE = ashlar("e2d5bd")
RUSTIC = ashlar("d8cab0")
SHAFT = ashlar("e6dac3")
SPANDREL = "c8bba3"
TRIM = "f1e7d3"
SHADE = "9d8f79"
JOINT = "bfb29a"
RED = brick("a4644e")
GRANITE = "b9a897"
# This material draws its own small, sparsely lit windows.
COURT = masonry("d3c8b4")
PARTY = "b0a591"
ROOF = "8b8883"
GRAVEL = "a09c95"
BRONZE = metal("4b4b45")
IRON = metal("5b5c5a")
PANE = "667985"
DARK = glass("506370")
LIT = window(PANE).kind

# Street corners, from the northwest round to the northeast.
NW, N1, MID, BEND, SW = (-17.75, 42.7), (-22.04, 34.22), (-31.75, .7), (-32.86, -14.5), (-31.59, -39.01)
SE1, SE2, JOIN, NE = (14.2, -42.12), (17.46, -40.03), (28.51, -13.28), (38.44, 14.9)
SITE = [NW, N1, MID, BEND, SW, SE1, SE2, JOIN, NE]
# The south court stops against the tower. The north court meets the lot line.
A, B, C, D = (-14.7, -40.16), (-17.9, -22.4), (-1.7, -28.7), (-1.6, -41.05)
NORTH = [(23.7, 22.19), (21.6, 17.1), (13.9, 19.9), (-4.9, 29.2), (-2.4, 35.1)]
LOWER = [NW, N1, MID, BEND, SW, A, B, C, D, SE1, SE2, JOIN, NE] + NORTH
WELL = [(-10.2, 1.3), (7.4, -5.2), (10.4, -5.5), (13.7, 5.9), (11.7, 7.1), (-5.4, 14.9)]
SW2, A2, D2 = (-31.75, -36.2), (-15.3, -37.4), (-1.65, -38.3)
S1, S2, J2 = (12.6, -39.6), (15.2, -37.9), (24.2, -12.2)
UPPER = [NW, N1, MID, BEND, SW2, A2, B, C, D2, S1, S2, J2, JOIN, NE] + NORTH

# Surveyed octagons, shrinking upward.
T1 = [(7.4, -5.2), (-10.2, 1.3), (-13.7, -.7), (-20.6, -18.6), (-18.7, -22.1),
      (-1.3, -28.9), (2.1, -27), (9, -9.2)]
T2 = [(6.7, -6.1), (-9.8, 0), (-13.1, -1.9), (-19.1, -18.3), (-17.7, -21.2),
      (-1.9, -27.6), (1.5, -25.9), (7.5, -9.5)]
T3 = [(3.9, -7.7), (-8.7, -3.1), (-11.2, -4.1), (-16.1, -17.1), (-15, -19.3),
      (-2.7, -23.8), (-.1, -22.9), (4.6, -9.9)]
T4 = [(.4, -9.5), (-7.9, -6.4), (-9.3, -7.1), (-12.7, -16.2), (-12.1, -17.6),
      (-3.7, -20.7), (-2, -20.1), (1.4, -11)]
CX, CY = -5.62, -13.98
TILT = atan2(-6.5, 17.6)

EAVE, ROOFLINE, TOP = 47.6, 72.6, 73.8
ARCHES = 14.6


def offset(path, d, closed=False):
    """Mitred copy of a counterclockwise path. Positive distance is outward."""
    out, n = [], len(path)
    for i, p in enumerate(path):
        sides = []
        for a, b in ((path[i-1], p), (p, path[(i+1) % n])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            q = (dx*dx+dy*dy)**.5
            sides.append((dy/q, -dx/q))
        if not closed and i in (0, n-1):
            sides = [sides[1 if i == 0 else 0]]*2
        (a, b), (u, v) = sides
        k = d/max(.35, 1+a*u+b*v)
        out.append((p[0]+k*(a+u), p[1]+k*(b+v)))
    return out


def course(m, path, z, depth, height, tint=TRIM, closed=False, under=True):
    """A continuous projecting ledge with a shaded soffit."""
    far = offset(path, depth, closed)
    top = z+height
    pairs = list(zip(edges(path), edges(far)))
    for (a, b), (c, d) in pairs if closed else pairs[:-1]:
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), tint)
        m.quad((*c, top), (*d, top), (*b, top), (*a, top), tint)
        if under and m.detail:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), SHADE)
    if not closed:
        for a, c in ((path[0], far[0]), (far[-1], path[-1])):
            m.quad((*a, z), (*c, z), (*c, top), (*a, top), tint)


def parapet(m, ring, z, top, thick, outer, inner=SHADE):
    back = offset(ring, -thick, True)
    m.sides(ring, z, ring, top, outer)
    for (a, b), (c, d) in zip(edges(ring), edges(back)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
        m.quad((*d, z), (*c, z), (*c, top), (*d, top), inner)


def shell(m, ring, z, top, paints):
    for i, (a, b) in enumerate(edges(ring)):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paints.get(i, STONE))


def spread(a, b, n):
    return [a+(b-a)*(i+.5)/n for i in range(n)]


def rooms(m, w, bays, z, rise, rows, width, height, sill=True, sash=True, minor=False):
    """The same rooms are lit in the near and distant models.

    Dark panes of minor rows are left out at a distance.
    """
    for j in range(rows):
        q = z+j*rise
        for s in bays:
            tint = room_window(PANE, *w.pt(s, q))
            if m.detail or not minor or tint.kind == LIT:
                w.panel(s, q, width, height, tint, .06)
            if m.detail:
                if sash:
                    w.panel(s, q+height*.5, width, .11, BRONZE, .11)
                if sill:
                    w.panel(s, q-.24, width+.34, .22, TRIM, .13)


def great_arch(m, w, s, width=4.3, z=3.5, high=ARCHES):
    n = 9 if m.detail else 4
    if m.detail:
        w.arch(s, z-.3, width+1.1, high-z+.85, TRIM, .07, n)
    w.arch(s, z, width, high-z, DARK, .13, n)
    # Alternate halls glow, as single panes between the mullions.
    w.panel(s-width/4, z+.3, width*.4, 3.2, room_window(PANE, *w.pt(s, z)), .18)
    if m.detail:
        w.panel(s, 9.2, width, .75, BRONZE, .2)
        for x in (-.17, .17):
            w.panel(s+x*width, z, .16, high-z-.5, BRONZE, .22)
        w.panel(s, 6.4, width, .13, BRONZE, .22)
        w.box(s, high-.35, .75, .8, 1.7, TRIM, .2)


def narrow(m, w, s):
    w.panel(s, 4.7, 1.9, 3.8, room_window(PANE, *w.pt(s, 4.7)), .1)
    w.panel(s, 11, 1.7, 2.3, room_window(PANE, *w.pt(s, 11)), .1)
    if m.detail:
        w.panel(s, 4.7, .13, 3.8, BRONZE, .15)
        w.panel(s, 6.9, 1.9, .13, BRONZE, .15)
        w.box(s, 4.25, 2.6, .5, .35, TRIM, .12)
        w.box(s, 8.9, 2.9, .7, .3, TRIM, .15)
        m.tri(w.pt(s-1.45, 9.2, .45), w.pt(s+1.45, 9.2, .45), w.pt(s, 10.05, .45), TRIM)


def shopfront(m, w, a, b, n):
    """Bronze shop bays with a blank panel above."""
    for i, s in enumerate(spread(a, b, n)):
        width = (b-a)/n*.78
        w.panel(s, -.45, width, 3.7, BRONZE, .09)
        w.panel(s, .1, width-.4, 2.15, room_window("6a6a5e", *w.pt(s, 1)), .15)
        if m.detail:
            w.panel(s, .1, .12, 2.15, BRONZE, .2)


def quoins(m, w, s, z, top):
    if m.detail:
        for i in range(int((top-z)/1.36)):
            w.panel(s, z+1.36*i, 1.35 if i % 2 else .95, .66, TRIM, .05)


def street(m, w, bays, setback=None, width=1.55):
    """Floors four through thirteen. The upper wall may stand further back."""
    rooms(m, w, bays, 18.05, 1, 1, width, 2.3)
    rooms(m, w, bays, 22.85, 4.05, 6, width, 2.25)
    v = setback or w
    rooms(m, v, bays, 48.9, 3.75, 2, width, 2.2)
    rooms(m, v, bays, 57, 1, 1, width*.95, 1.5, False, False, True)


def order(m, w, bays, posts, columns, width=1.7):
    """Three office floors behind the giant upper order."""
    rooms(m, w, bays, 61.3, 3.3, 3, width, 2.2, False)
    for s in posts:
        if columns and m.detail:
            x, y = w.xy(s, .35)
            m.column(x, y, 60.7, .58, 9.2, TRIM, 8, .5, cap=False)
            w.box(s, 60, 1.5, 1.5, .7, TRIM, .35)
            w.box(s, 69.9, 1.45, 1.3, .7, TRIM, .35)
        else:
            w.panel(s, 60, 1.05, 10.6, TRIM, .38 if columns else .22)


def broadway(m):
    end, north, bow, south = m.walls([NW, N1, MID, BEND, SW])[:4]
    n = north.length

    e = spread(1.9, end.length-1.9, 2)
    great_arch(m, end, end.length/2)
    street(m, end, e)
    order(m, end, [end.length/2], [1.2, 2.6, end.length-2.6, end.length-1.2], False, 2.1)

    a = spread(.4, 26.2, 8)
    p = [28.7, 32.1]
    for s in (4.4, 13.3, 22.2):
        great_arch(m, north, s)
    street(m, north, a+p)
    order(m, north, a+[30.4], [26.8, 28.4, 32.4, 34], False)
    for i in range(1, 8):
        north.panel(.4+3.225*i, 60, .95, 10.6, TRIM, .22)

    # The main portal rises through three storeys in the central pavilion.
    k = 12 if m.detail else 6
    north.arch(30.4, 0, 7.4, 15.6, TRIM, .1, k)
    north.arch(30.4, 0, 6, 14.7, SHADE, .17, k)
    north.arch(30.4, 0, 4.2, 10.4, BRONZE, .24, k)
    north.arch(30.4, .1, 3.5, 9.8, glass("4a4b43"), .3, k)
    for s in (29.5, 31.3):
        north.panel(s, .2, 1.5, 2.9, room_window("8a7b5e", *north.pt(s, .2)), .36)
    north.panel(30.4, 11, 1.5, 2.2, room_window(PANE, *north.pt(30.4, 11)), .24)
    if m.detail:
        for s in (27.2, 33.6):
            north.box(s, 0, .9, .5, 11, TRIM, .2)
        north.box(30.4, 15.1, 1.1, .9, 1.5, TRIM, .25)
        # A smaller street door stands inside the middle north arch.
        north.box(13.3, 0, 2.9, .9, 4.2, TRIM, .25)
        north.panel(13.3, .1, 1.7, 3.1, DARK, .75)
        bow.box(4.56, 0, 2.7, .9, 4.2, TRIM, .25)
        bow.panel(4.56, .1, 1.6, 3.1, DARK, .75)

    b = spread(0, bow.length, 5)
    c = spread(0, 18.25, 6)
    for i, s in enumerate(b):
        (great_arch if i % 2 else narrow)(m, bow, s)
    for i, s in enumerate(c):
        (narrow if i % 2 else great_arch)(m, south, s)
    great_arch(m, south, 21.4)
    street(m, bow, b)
    street(m, south, c)
    order(m, bow, b, [bow.length*i/5 for i in range(6)], True)
    order(m, south, c, [18.25*i/6 for i in range(1, 7)], True)
    rooms(m, south, [21.4], 18.05, 1, 1, 1.55, 2.3)
    rooms(m, south, [21.4], 22.85, 4.05, 6, 1.55, 2.25)
    rooms(m, south, [20], 48.9, 3.75, 2, 1.5, 2.2)
    rooms(m, south, [20], 61.3, 3.3, 3, 1.4, 2.2, False)
    for w, marks in ((end, (.7, end.length-.7)), (north, (26.9, 34.2)),
                     (south, (18.9, south.length-.7))):
        for s in marks:
            quoins(m, w, s, 22, 46)


def beaver(m):
    west, east = m.wall(SW, A), m.wall(D, SE1)
    w2, e2 = m.wall(SW2, A2), m.wall(D2, S1)
    for w, v, big, thin in ((west, w2, 6, 13.2), (east, e2, 9.6, 2.7)):
        bays = spread(1.4, w.length-1.4, 4)
        great_arch(m, w, big)
        narrow(m, w, thin)
        rooms(m, w, bays, 18.05, 1, 1, 1.55, 2.3)
        rooms(m, w, bays, 22.85, 4.05, 6, 1.55, 2.25)
        up = spread(1.4, v.length-1.4, 4)
        rooms(m, v, up, 48.9, 3.75, 2, 1.55, 2.2)
        rooms(m, v, up, 57, 1, 1, 1.45, 1.5, False, False, True)
        trio = spread(3, v.length-3, 3)
        gap = (v.length-6)/3
        order(m, v, trio, [3+gap, 3+2*gap], True, 1.9)
        for s in (.8, 2.4, v.length-2.4, v.length-.8):
            v.panel(s, 60, 1.05, 10.6, TRIM, .22)
        for s in (.7, w.length-.7):
            quoins(m, w, s, 22, 46)
    # Low link in front of the court.
    link = m.wall(A, D)
    for s in spread(.9, link.length-.9, 4):
        rooms(m, link, [s], 17.8, 1, 1, 1.4, 2)
    for i, s in enumerate((2.7, link.length/2, link.length-2.7)):
        width = 2 if i == 1 else 1.35
        rooms(m, link, [s], 5, 6, 2, width, 3)
    for s in (1, 4.4, link.length-4.4, link.length-1):
        link.box(s, 3.9, 1.05, .8, 11.6, TRIM, .1)
    link.box(link.length/2, 15.4, link.length+.6, 1.7, 1, TRIM, .3)
    shopfront(m, west, 1, west.length-.6, 4)
    shopfront(m, link, .4, link.length-.4, 3)
    shopfront(m, east, .6, east.length-.8, 4)
    if m.detail:
        link.box(link.length/2, 21.2, 4.4, .6, 1, TRIM, -.2)
        link.box(link.length/2, 22.2, 1.7, .6, 1.1, TRIM, -.2)


def new_street(m):
    corner = m.wall(SE1, SE2)
    rooms(m, corner, [corner.length/2], 22.85, 4.05, 6, 1.5, 2.25)
    narrow(m, corner, corner.length/2)
    high = m.wall(S1, S2)
    rooms(m, high, [high.length/2], 48.9, 3.75, 2, 1.4, 2.2)
    rooms(m, high, [high.length/2], 61.3, 3.3, 3, 1.4, 2.2, False)
    w, v = m.wall(SE2, JOIN), m.wall(S2, J2)
    bays = spread(.7, w.length-.7, 9)
    for i, s in enumerate(bays):
        (great_arch if i % 2 else narrow)(m, w, s)
    shopfront(m, w, .6, w.length-3.8, 7)
    w.box(bays[-1], -1, 2.9, .6, 4.9, TRIM, .1)
    w.panel(bays[-1], -.4, 1.9, 3.5, DARK, .45)
    street(m, w, bays, v)
    gap = (v.length-5)/7
    order(m, v, spread(2.5, v.length-2.5, 7), [2.5+gap*i for i in range(1, 7)], True)
    for s in (.8, v.length-.8):
        v.panel(s, 60, 1.05, 10.6, TRIM, .22)

    # The earlier headquarters keeps its brick rear, in close window groups.
    r = m.wall(JOIN, NE)
    bays = []
    for start in (.8, 8.2, 15.6):
        bays += [start+1.05+1.6*i for i in range(4)]
    bays += [24.7+1.75*i for i in range(3)]
    for z, rise, rows, high in ((5.2, 4.12, 10, 2.5), (49.1, 3.85, 6, 2.2)):
        rooms(m, r, bays, z, rise, rows, 1.05, high, False, True, True)
        if not m.detail:
            for j in range(rows):
                for s, width in ((4.25, 5.7), (11.65, 5.7), (19.05, 5.7), (26.45, 4.4)):
                    r.panel(s, z+j*rise, width, high, DARK, .03)
    for j in range(17):
        z = 4.55+4.12*j if j < 11 else 48.45+3.85*(j-11)
        if m.detail or j in (0, 10):
            r.box(r.length/2, z, r.length, .4, .42, GRANITE, .08)
    if m.detail:
        r.panel(23.05, 5, .5, 67, "704a3e", .06)
    r.panel(r.length/2, -1, r.length-.3, 5.4, GRANITE, .07)
    shopfront(m, r, .6, r.length-.6, 6)


def courts(m):
    """Sash along the returns of the open Beaver Street court."""
    for a, b in ((A, B), (C, D)):
        w = m.wall(a, b)
        rooms(m, w, spread(1.2, w.length-1.2, 3 if a == C else 5), 22.85, 4.05, 6, 1.4, 2.2, False, True, True)
    for a, b in ((A2, B), (C, D2)):
        w = m.wall(a, b)
        n = 3 if a == C else 4
        rooms(m, w, spread(1.2, w.length-1.2, n), 48.9, 3.75, 6, 1.4, 2.2, False, True, True)


def base(m):
    m.sides(SITE, -2.5, SITE, 10, RUSTIC)
    m.cap(NORTH, 10, GRAVEL)
    m.cap(WELL, 13, GRAVEL)
    link = [A, D, (-1.65, -31), (-16.4, -31)]
    m.sides(link, 10, link, 20.1, RUSTIC)
    m.cap(link, 20.1, GRAVEL)
    m.cap([(-16.4, -31), (-1.65, -31), C, B], 12.2, GRAVEL)
    parapet(m, link, 20.1, 21.2, .4, TRIM)

    paint = {5: STONE, 6: SHAFT, 7: STONE, 11: RED, 12: PARTY, 17: PARTY}
    paint.update({i: COURT for i in (13, 14, 15, 16)})
    shell(m, LOWER, 10, 17, paint | {i: RUSTIC for i in (0, 1, 2, 3, 4, 8, 9, 10)})
    shell(m, LOWER, 17, EAVE, paint)
    # Terrace left by the tenth-floor setback.
    m.cap([SW, A, A2, SW2], EAVE, ROOF)
    m.cap([D, SE1, SE2, JOIN, J2, S2, S1, D2], EAVE, ROOF)
    paint = {5: STONE, 6: SHAFT, 7: STONE, 12: RED, 13: PARTY, 18: PARTY}
    paint.update({i: COURT for i in (14, 15, 16, 17)})
    shell(m, UPPER, EAVE, ROOFLINE, paint)
    m.sides(WELL[::-1], 13, WELL[::-1], ROOFLINE, COURT)
    m.cap(UPPER, ROOFLINE, ROOF, [WELL])
    parapet(m, UPPER, ROOFLINE, TOP, .45, TRIM)

    west, east = [NW, N1, MID, BEND, SW, A], [D, SE1, SE2, JOIN]
    west_up, east_up = [NW, N1, MID, BEND, SW2, A2], [D2, S1, S2, J2, JOIN]
    if m.detail:
        for path in (west, east):
            course(m, path, 3.05, .16, .4, TRIM, under=False)
            course(m, path, 16.5, .22, .7, TRIM, under=False)
            for i in range(8):
                z = 4.6+1.45*i
                for a, b in zip(path, path[1:]):
                    w = m.wall(a, b)
                    w.panel(w.length/2, z, w.length, .1, JOINT, .025)
        for path in (west_up, east_up):
            course(m, path, 56.1, .15, .3, TRIM, under=False)
    for path in (west+[B], [C]+east):
        course(m, path, 21.05, .35, .75)
        course(m, path, 46.3, 1.2, 1.3)
    for path in (west_up, east_up):
        course(m, path, 59.1, .7, .9)
        if m.detail:
            course(m, path, 70.7, .45, .55, under=False)
        course(m, path, 72, .95, .6)
    r = [JOIN, NE]
    course(m, r, 46.6, .5, .8)
    course(m, r, 72, .8, .6)


def tower(m):
    # Broad shoulders on the east and west step twice before the shaft.
    west1 = [T1[1], (-21.7, 5.5), (-30.5, -17.5), T1[4]]
    east1 = [T1[0], T1[5], (10.3, -33.5), (19.1, -9.5)]
    west2 = [T1[2], (-21.4, 2.2), (-28.1, -14.9), (-20.3, -17.7)]
    east2 = [T1[7], T1[6], (9.8, -30), (16.7, -12.2)]
    for low, high, top in ((west1, west2, 97.1), (east1, east2, 96.4)):
        m.prism(low, ROOFLINE, 81, STONE, ROOF)
        m.prism(high, 81, top, SHAFT, ROOF)
        course(m, low, 80.3, .45, .7, closed=True)
        course(m, high, top-4, .45, .55, closed=True)
        parapet(m, high, top, top+1.1, .35, TRIM)
        for ring, z, rows in ((low, 73.9, 1), (high, 81.9, 3)):
            for i, w in enumerate(m.walls(ring)):
                # The remaining edge of each ring is buried in the shaft.
                if i == (3 if low is west1 else 0):
                    continue
                bays = spread(.8, w.length-.8, 5 if w.length > 15 else 2)
                rooms(m, w, bays, z, 3.7, rows, 1.45, 2.2)
                if ring is high:
                    rooms(m, w, bays, top-2.9, 1, 1, 1.4, 1.7, False, False)
        # Slim obelisks mark the two outer corners.
        for x, y in ((-26.9, -14.5), (-21, 1.1)) if low is west1 else ((9.7, -28.9), (15.9, -13.1)):
            m.box(x, y, top, 1.7, 1.7, 1.7, TRIM, TILT, bottom=False)
            m.prism(rectangle(x, y, 1.05, 1.05, TILT), top+1.7, 102.6, TRIM, False,
                    rectangle(x, y, .6, .6, TILT))
            m.prism(rectangle(x, y, .6, .6, TILT), 102.6, 103.4, TRIM, False,
                    rectangle(x, y, .04, .04, TILT))

    # The shaft reaches the court floor on its north and south faces.
    m.sides(T1, 12.2, T1, 125.5, SHAFT)
    m.cap(T1, 125.5, ROOF)
    for i, w in enumerate(m.walls(T1)):
        if i % 2:
            rooms(m, w, [w.length/2], 73.9, 4, 9, 1.35, 2.1)
            rooms(m, w, [w.length/2], 114, 3.35, 3, 1.35, 2.1)
            rooms(m, w, spread(.7, w.length-.7, 2), 109.5, 1, 1, .9, 1.6, False, False, True)
            continue
        side = i in (2, 6)
        bays = spread(2.3, w.length-2.3, 5)
        gap = (w.length-4.6)/5
        first = 6 if side else 0
        if m.detail:
            for s in bays:
                w.panel(s, 73.4+4*first, 1.95, 35-4*first, SPANDREL, .03)
            w.box(w.length/2, 101.1, w.length-3, .5, .35, TRIM, .05)
        rooms(m, w, bays, 73.9+4*first, 4, 9-first, 1.6, 2.4, False)
        if not side:
            low = 7 if i else 5
            rooms(m, w, bays, 25+4.05*(11-low), 4.05, low, 1.5, 2.2, False, False)
        rooms(m, w, spread(1.6, w.length-1.6, 10), 109.5, 1, 1, .95, 1.6, False, False, True)
        # A recessed colonnade crowns every broad face.
        w.panel(w.length/2, 113, w.length-4.4, 10.3, BRONZE, .04)
        rooms(m, w, bays, 113.8, 3.35, 3, 1.75, 2.2, False, True, True)
        for k in range(1, 5):
            s = 2.3+gap*k
            if m.detail:
                x, y = w.xy(s, .3)
                m.column(x, y, 113, .5, 9.6, TRIM, 8, .43, cap=False)
                w.box(s, 122.4, 1.2, 1.1, .9, TRIM, .3)
            else:
                w.panel(s, 113, .95, 10.3, TRIM, .35)
        for s in (1.15, w.length-1.15):
            w.panel(s, 113, 1.7, 10.3, TRIM, .18)
    if m.detail:
        course(m, T1, 108.4, .22, .35, closed=True, under=False)
    course(m, T1, 112.1, .5, .8, closed=True)
    course(m, T1, 123.6, .95, 1.2, closed=True)


def crown(m):
    for ring, z, top in ((T2, 125.5, 129.5), (T3, 129.5, 134)):
        m.prism(ring, z, top, SHAFT, GRAVEL)
        if m.detail:
            course(m, ring, top-.55, .22, .55, closed=True, under=False)
    z = 134
    for k, top in ((1, 137.6), (.9, 138.8), (.8, 140), (.7, 141.2), (.6, 142.4), (.51, 143.6), (.42, 145.9)):
        m.prism(scale(T4, k, CX, CY), z, top, SHAFT, "cfc3ab")
        z = top
    # Bronze brazier on a tall stem, with four corner torches.
    dark = metal("55564f")
    n = 14 if m.detail else 8
    m.column(CX, CY, 145.9, 1.55, .9, TRIM, n)
    m.lathe(CX, CY, [(1.1, 146.8), (.7, 148), (.95, 149.6), (.7, 151), (1.2, 152),
                     (2.05, 152.9), (2.1, 154.3)], dark, n)
    m.cap(circle(CX, CY, 2.1, n), 154.3, metal("3e403c"))
    for x, y in rectangle(CX, CY, 4.3, 4.3, TILT):
        m.column(x, y, 145.6, .42, 1.5, dark, 6, .25, cap=False)
        m.column(x, y, 147.1, .25, .9, dark, 6, .5)
    if m.detail:
        for x, y in rectangle(CX, CY, 2.3, 2.3, TILT):
            m.beam((x, y, 146.8), (x, y, 153.2), .16, dark, 4)


def equipment(m):
    # Penthouses around the inner court.
    m.prism([(-12.4, 2.4), (-5.4, 14.9), (-4.9, 18.6), (-16.3, 19.4), (-21.7, 5.8)],
            ROOFLINE, 77.4, COURT, ROOF)
    m.prism([(-17.9, 22.5), (-16.3, 19.4), (-4.9, 18.6), (-4.9, 29.2), (-9.4, 28.9),
             (-6.2, 35.9), (-11.3, 38.4)], ROOFLINE, 79.2, COURT, ROOF)
    m.prism([(-9.4, 28.9), (-5.2, 27), (-2.8, 34.2), (-6.2, 35.9)], ROOFLINE, 86.2, STONE, ROOF)
    # Long sloping roof above the elevator lobby.
    a, b, c, d = (-5.2, 14.9), (11.6, 7.2), (14.8, 13.3), (-2.1, 21.6)
    for (p, h), (q, k) in edges([(a, 77.9), (b, 78.2), (c, 80.1), (d, 80.1)]):
        m.quad((*p, ROOFLINE), (*q, ROOFLINE), (*q, k), (*p, h), COURT)
    m.quad((*a, 77.9), (*b, 78.2), (*c, 80.1), (*d, 80.1), GRAVEL)
    m.prism([(-2.1, 21.6), (14.8, 13.3), (16.1, 16.1), (13.6, 19.8), (-4.7, 28.9)],
            ROOFLINE, 78, COURT, ROOF)
    m.box(11.9, 18.4, 78, 6, 2.6, 5.4, STONE, -.46, ROOF, False)
    m.prism([(16.1, 16.1), (22.8, 12.8), (24.1, 15.5), (15.6, 19.5)], ROOFLINE, 77, COURT, ROOF)

    # Two surveyed cooling towers, four fans in line.
    pale = metal("a7aaa6")
    one = [(15.4, .5), (21.3, -2.1), (23.5, 3), (17.6, 5.6)]
    two = [(21.9, -3.3), (28.6, -6.1), (31.1, .4), (24.3, 3)]
    for ring, z, top, r in ((one, 73.8, 79.2, 1.35), (two, 74, 81.6, 1.75)):
        m.prism(ring, z, top, pale, metal("8f928e"), bottom=True)
        for t in (.26, .74):
            x = sum(p[0] for p in ring)/4+(ring[1][0]-ring[0][0])*(t-.5)
            y = sum(p[1] for p in ring)/4+(ring[1][1]-ring[0][1])*(t-.5)
            m.column(x, y, top, r, .6, pale, 12 if m.detail else 6, cap=IRON)
            if m.detail:
                for q in (0, 1.57):
                    m.box(x, y, top+.62, 2*r-.2, .3, .06, pale, q+.4, bottom=False)
    # Open steel platform and a small green unit.
    x, y, turn = 30.7, 11.8, -.41
    w = m.walls(rectangle(x, y, 8.4, 11.4, turn))
    for i in range(6 if m.detail else 3):
        t = i/(5 if m.detail else 2)
        p, q = w[1].xy(t*w[1].length), w[3].xy((1-t)*w[3].length)
        m.beam((*p, 76.6), (*q, 76.6), .16, pale, 4 if m.detail else 3)
    for i in range(4 if m.detail else 2):
        t = i/(3 if m.detail else 1)
        p, q = w[0].xy(t*w[0].length), w[2].xy((1-t)*w[2].length)
        m.beam((*p, 76.6), (*q, 76.6), .16, pale, 4 if m.detail else 3)
        if m.detail:
            for a in (p, q):
                m.beam((*a, ROOFLINE), (*a, 76.6), .15, pale, 4)
    m.box(29.4, 15.4, ROOFLINE, 2.3, 4, 5.2, metal("5fa39a"), turn, bottom=False)
    m.box(26.4, -8.6, ROOFLINE, 4.4, 2.6, 3, pale, -.45, bottom=False)
    # Vents on the east shoulder.
    if m.detail:
        for x, y in ((9, -24), (11, -19), (12.6, -15.5)):
            m.box(x, y, 96.4, 1.3, 1.3, 1, pale, TILT, bottom=False)


def build(m):
    base(m)
    broadway(m)
    beaver(m)
    new_street(m)
    courts(m)
    tower(m)
    crown(m)
    equipment(m)
