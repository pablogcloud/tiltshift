"""Battery Maritime Building, 10 South Street, with ferry slips 5, 6 and 7.

Local x runs east along South Street and y runs inland. Heights are metres above
the street, which the 2017 lidar puts 2.3 m above NAVD 88. Plan lines and the
main levels come from survey records. Ornament is original and simplified.
"""
from math import cos, pi, sin
from art import (ashlar, clear_glass, curtain, glass, lit, metal, pavers, rectangle,
                 room_window, standing_seam, water)

PLACE = dict(name="Battery Maritime Building", at=[-74.0117, 40.7009], angle=16.7064,
             group="attraction", order=30, detail=95, anchor=[4, -2, 34],
             view=[4, 2, 9, 18.35, 57, 8],
             replace=[[4, 18, 78, 58], [4, -3, 95, 17]],
             pierCut=[[(-18.8, -12.5), (-17, -30), (-15, -45), (-11.4, -48), (-6.4, -45), (-6.3, -12.5)],
                      [(11, -12.5), (13.7, -41), (16, -44.4), (20.5, -44.4), (23.8, -41), (26.4, -12.5)],
                      [(42.7, -12.5), (45, -64), (47.4, -99.4), (51.5, -99), (47.4, -12.5)],
                      [(-38.8, -12.5), (-38.8, -23.2), (-34.6, -23.2), (-34.6, -12.5)],
                      [(-38.8, -23.2), (-38.8, -36.4), (-18.9, -36.4), (-18.9, -23.2)]])

BED = -1.6                    # the map draws the river close to street level
RIVER = water("28566a")       # shaded water inside the slips
SAGE, PALE = metal("8d9775"), metal("c3c09b")
GREEN, DARK = metal("57634d"), metal("343d38")
PLUM = metal("574653")
PINK = "d9877f"
BLUE = glass("3b479f")
CREAM = "e7cf9b"
STONE = ashlar("a98f76")
SEAM = standing_seam("565b5c")
WHITE, GRAY = "e9e8e2", metal("a9afb0")
VOID = "20282b"
BRIDGE = metal("5c6668")
TILE = "c98b66"
WOOD = "c98a3f"
SKY = curtain("6fa9c6")
RAIL = clear_glass("a9d3da")
TIMBER, RUST = "8f8472", metal("8a4f3c")

PYLONS = [(-44.8, -40.6), (-13.8, -9.4), (17.3, 21.7), (47.1, 52.4)]
BAYS = [((a[1]+b[0])/2, (b[0]-a[1])/2) for a, b in zip(PYLONS, PYLONS[1:])]
MASTS = [-42.9, -11.7, 19.4, 49.4]
PAIRS = [-33.6+i*14.88 for i in range(6)]      # column pairs on South Street


def block(m, x0, x1, y0, y1, z0, z1, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)


def curve(s, a, b, spring, foot, n):
    """An elliptical arch with straight legs, from left foot to right foot."""
    return [(s-a, foot)] + [(s-a*cos(pi*i/n), spring+b*sin(pi*i/n)) for i in range(n+1)] + [(s+a, foot)]


def band(m, w, outer, inner, out, paint):
    for p, q, r, t in zip(outer, outer[1:], inner[1:], inner):
        m.quad(w.pt(*t, out), w.pt(*r, out), w.pt(*q, out), w.pt(*p, out), paint)


def reveal(m, w, line, front, back, paint):
    for p, q in zip(line, line[1:]):
        m.quad(w.pt(*q, front), w.pt(*p, front), w.pt(*p, back), w.pt(*q, back), paint)


def above(m, w, line, top, paint, out=0):
    for p, q in zip(line[1:-1], line[2:-1]):
        m.quad(w.pt(*p, out), w.pt(*q, out), w.pt(q[0], top, out), w.pt(p[0], top, out), paint)


def strut(m, a, b, r, paint):
    m.beam(a, b, r, paint, 4 if m.detail else 3)


# River front --------------------------------------------------------------

def slip(m, w, s, half):
    n = 20 if m.detail else 10
    a = half-.35
    outer, trim = curve(s, a, 9.9, 3, .6, n), curve(s, a-1.15, 8.75, 3, .6, n)
    door = curve(s, 7.15, 5.6, 4.7, .6, n)
    above(m, w, outer, 13.9, SAGE)
    for e in (-1, 1):
        w.panel(s+e*(half-.17), .6, .36, 13.3, SAGE, 0)
    band(m, w, outer, trim, .3, PALE)
    reveal(m, w, trim, .3, -3.4, GREEN)
    band(m, w, trim, door, -3.4, PINK)
    reveal(m, w, door, -3.4, -13, VOID)
    # Glazed rear screen above the loading gates.
    w.panel(s, .6, 14.3, 10, VOID, -13)
    for i in range(5):
        tint = room_window("647a80", *w.pt(s-4.8+i*2.4, 5.8))
        w.panel(s-4.8+i*2.4, 5.6, 2.1, 3.2, tint, -12.9)
    x, y = w.xy(s, -5.7)
    m.box(x, y, .06, 14.3, 14.6, .06, RIVER, bottom=False)
    # Quays either side of the opening and the loading bridge.
    for e in (-1, 1):
        w.box(s+e*(half+7.15)/2, BED, half-7.1, 9.6, .6-BED, STONE, -8.2)
    if s > -20:
        w.box(s, .15, 9.6, 5.4, .4, BRIDGE, -10.2)
    if not m.detail:
        for e in (-1, 1):
            w.panel(s+e*(half-1.45), 9.8, 1.9, 3.5, BLUE, .06)
        return
    reveal(m, w, outer[::-1], .3, 0, SAGE)
    band(m, w, curve(s, 7.6, 6.05, 4.7, .6, n), door, -3.28, PALE)
    for i in range(1, n, 1):                          # studs around the arch
        t = pi*i/n
        w.box(s-(a-.57)*cos(t), 3+9.32*sin(t)-.17, .42, .1, .34, SAGE, .34)
    w.box(s, 10.75, 3.3, .25, .95, DARK, -3.2)        # blank plaque
    for e in (-1, 1):
        w.panel(s+e*(half-1.45), 9.6, 2.1, 3.9, PALE, .04)
        w.panel(s+e*(half-1.45), 9.8, 1.7, 3.5, BLUE, .08)
        w.panel(s+e*(half-3.95), 11.75, 2.2, 1.7, PALE, .04)
        w.panel(s+e*(half-3.95), 11.95, 1.8, 1.3, BLUE, .08)
        for k in range(1, 4):
            w.panel(s+e*(half-1.45), 9.8+k*.875, 1.7, .08, SAGE, .1)
        w.panel(s+e*(half-1.45), 9.8, .08, 3.5, SAGE, .1)
        x, y = w.xy(s+e*9.35, -3.3)                   # oval ports in the pink wall
        for rx, rz, d, paint in ((.78, 1.15, 0, PALE), (.52, .85, -.06, DARK)):
            ring = [(x+rx*cos(pi*i/6), y+d, 3.3+rz*sin(pi*i/6)) for i in range(12)]
            for i in range(1, 11):
                m.tri(ring[0], ring[i], ring[i+1], paint)
        w.box(s+e*(a-.6), .6, 1.5, .8, 1.9, PALE, .3)  # scroll feet
    for z in (5.4, 7.2, 8.9):
        w.box(s, z, 14.2, .25, .2, GREEN, -12.6)
    for i in range(6):
        w.box(s-6+i*2.4, .6, .2, .25, 9, GREEN, -12.6)
    if s > -20:                                       # raised passenger aprons
        for e in (-1, 1):
            w.box(s+e*3.4, 5, 3.2, 3.4, .35, BRIDGE, -8)
            strut(m, w.pt(s+e*6.3, -.4, -5), w.pt(s+e*6.3, 8, -5), .16, GRAY)


def pylon(m, x0, x1, y0, y1, faces="S"):
    """A buttress with an X-braced panel, capital and pedestal."""
    block(m, x0, x1, y0, y1, BED, .6, STONE)
    block(m, x0, x1, y0, y1, .6, 19, SAGE)
    if not m.detail:
        if "S" in faces:
            m.wall((x0, y0), (x1, y0)).panel((x1-x0)/2, 3.4, 1.9, 9.8, PLUM, .06)
        return
    block(m, x0-.18, x1+.18, y0-.2, y1, .6, 2.9, PALE)
    block(m, x0-.12, x1+.12, y0-.14, y1, 13.4, 14, PALE)
    walls = {"S": ((x0, y0), (x1, y0)), "E": ((x1, y0), (x1, y1)), "W": ((x0, y1), (x0, y0))}
    for f in faces:
        w = m.wall(*walls[f])
        c = w.length/2
        w.panel(c, 1.2, min(2.2, w.length-1.4), 1.2, PLUM, .25)
        w.panel(c, 3.4, 1.9, 9.6, PLUM, .06)
        for i in range(4):
            for e in (-1, 1):
                strut(m, w.pt(c-e*.85, 3.6+i*2.35, .1), w.pt(c+e*.85, 5.8+i*2.35, .1), .1, SAGE)
        w.panel(c, 14.7, 1.7, 2, PLUM, .06)
        for e in (-1, 1):                              # tall edge pilasters, scroll brackets
            w.box(c+e*(w.length/2-.45), 2.9, .55, .3, 14.3, PALE, .12)
            w.box(c+e*(w.length/2-.55), 17.2, .7, 1, 1.5, PALE, .3)


def cupola(m, x):
    """Small lantern and its slim mast. Both views keep the full height."""
    y = -11.8
    m.box(x, y, 19.2, 3.3, 2.9, .9, SAGE, bottom=False)
    if m.detail:
        for u in (-1, 1):
            for v in (-1, 1):
                m.box(x+u*1.2, y+v*1.05, 20.1, .55, .55, 2.1, PALE, bottom=False, top=False)
        m.box(x, y, 20.1, 1.7, 1.4, 2.1, DARK, top=False, bottom=False)
        m.box(x, y, 22.1, 3.7, 3.3, .3, PALE)
    else:
        m.box(x, y, 20.1, 2.8, 2.5, 2.3, SAGE, bottom=False)
    n = 8 if m.detail else 6
    m.lathe(x, y, [(1.8, 22.4), (1.45, 22.9), (1.12, 23.9), (1.05, 24.3), (.86, 24.8), (.45, 25.5), (0, 25.8)]
            if m.detail else [(1.8, 22.4), (1.1, 24.1), (0, 25.8)], PALE, n)
    m.column(x, y, 25.6, .09, 7, WHITE, 4, .05)


def river_front(m):
    w = m.wall((-44, -12), (51, -12))
    at = lambda x: x+44
    for s, half in BAYS:
        slip(m, w, at(s), half)
    for i, (x0, x1) in enumerate(PYLONS):
        pylon(m, x0, x1, -13.2, -8.1 if i in (0, 3) else -11.9, ("SW", "S", "S", "SE")[i])
    # Upper bedroom floor and the main cornice.
    for i, (s, half) in enumerate(BAYS):
        w.panel(at(s), 13.9, half*2, 5.1, PLUM, 0)
        w.box(at(s), 13.7, half*2, .5, .45, PALE, .15)
        for k in range(9):
            x = s+(k-4)*(half*2-1.4)/9
            pane = room_window("a4bdc6", x, -12, 15)
            if m.detail:
                w.panel(at(x), 14.75, 1.65, 2.1, PALE, .05)
                w.panel(at(x)-.36, 14.95, .6, 1.7, pane, .1)
                w.panel(at(x)+.36, 14.95, .6, 1.7, pane, .1)
                w.box(at(x)+(half*2-1.4)/18, 14.3, .42, .22, 3.2, SAGE, .1)
            else:
                w.panel(at(x), 14.95, 1.4, 1.7, pane, .06)
        w.box(at(s), 17.45, half*2, .5, .5, SAGE, .15)
    block(m, -45.6, 52.5, -14.1, -8, 18.55, 19, PALE)
    if m.detail:
        block(m, -45.2, 52.1, -13.7, -8, 18.1, 18.55, SAGE, top=False)
        for i in range(66):
            m.box(-44.3+i*1.47, -13.55, 17.75, .3, .7, .4, PALE, top=False)


def pergola(m):
    """Timber-covered walk between the four lanterns, with a lattice balustrade."""
    for z, r in ((19.95, .16), (22.0, .3)):
        block(m, -43.5, 50.2, -13.35, -13.35+r, z, z+r*.8, PALE)
    for x0, x1 in zip([v[1] for v in PYLONS], [v[0] for v in PYLONS[1:]]):
        m.wall((x0, -13.25), (x1, -13.25)).panel((x1-x0)/2, 19, x1-x0, .95, SAGE, 0)
        m.wall((x1, -13.2), (x0, -13.2)).panel((x1-x0)/2, 19, x1-x0, .95, SAGE, 0)
        n = 9 if m.detail else 5
        for i in range(n):
            x = x0+(x1-x0)*(i+.5)/n
            m.box(x, -13.2, 19, .42, .42, 3, PALE, top=False, bottom=False)
        if m.detail:
            count = 27
            for i in range(count):
                x = x0+(x1-x0)*(i+.5)/count
                m.box(x, -11.95, 22.2, .17, 3.4, .2, TIMBER)
        else:
            for i in range(5):
                m.box((x0+x1)/2, -13+i*.62, 22.2, x1-x0, .2, .15, TIMBER)


# Upper floors ---------------------------------------------------------------

def penthouse(m):
    # Recessed fourth floor, then the glass fifth floor with open terraces at each end.
    x0, x1, y0, y1 = -42.6, 49.6, -10.2, 7.2
    block(m, x0, x1, y0, y1, 19, 22.8, CREAM, top=pavers("c9c2b4"))
    front = m.wall((x0, y0), (x1, y0))
    n = 27
    for i in range(n):
        s = front.length*(i+.5)/n
        front.panel(s, 19.3, 2.5, 2.6, room_window("50666f", *front.pt(s, 19.3)), .07)
    for a, b in (((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))):
        w = m.wall(a, b)
        for k in range(4):
            s = 2.4+k*4.1
            w.panel(s, 19.5, 2.4, 2.4, room_window("6c858c", *w.pt(s, 19.5)), .07)
    gx0, gx1, gy0, gy1 = -36, 38.6, -9.1, 7
    ring = [(gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1)]
    m.sides(ring, 22.8, ring, 27.05, SKY)
    block(m, gx0-.4, gx1+.4, -10.5, gy1+.3, 27.05, 27.35, GRAY, top="cfaa9c")
    if m.detail:
        for i in range(1, 38):
            m.box(gx0+i*(gx1-gx0)/38, gy0, 22.8, .1, .18, 4.25, GRAY, top=False, bottom=False)
        for i in range(1, 8):
            for x in (gx0, gx1):
                m.box(x, gy0+i*2, 22.8, .18, .1, 4.25, GRAY, top=False, bottom=False)
        for z in (23.75, 26.1):
            block(m, gx0-.08, gx1+.08, gy0-.1, gy1, z, z+.1, GRAY)
    # Sixth-floor guard.
    for a, b in zip(ring, ring[1:3]+[ring[3], ring[0]]):
        w = m.wall(a, b)
        w.panel(w.length/2, 27.4, w.length, 1.1, RAIL, 0)
        if m.detail:
            strut(m, w.pt(0, 28.5), w.pt(w.length, 28.5), .06, GRAY)
    # Steel terrace frames.
    for x0, x1, shade in ((-43.2, -36.4, TIMBER), (39.2, 49.7, "e2d8bf")):
        for y in (-10.3, 6.6):
            block(m, x0, x1, y-.15, y+.15, 27.3, 27.6, DARK)
            for x in (x0+.15, x1-.15):
                m.box(x, y, 22.8, .28, .28, 4.5, DARK, top=False, bottom=False)
        for x in (x0+.15, x1-.15):
            block(m, x-.15, x+.15, -10.3, 6.6, 27.3, 27.6, DARK)
        if x0 < 0:
            count = 22 if m.detail else 5
            for i in range(count):
                y = -9.6+i*15.6/(count-1)
                m.box((x0+x1)/2, y, 27.12, x1-x0-.4, .22, .16, shade)
        else:
            for i in range(4):
                m.box((x0+x1)/2, -8+i*4.2, 27.08, x1-x0-.5, 3.7, .1, shade)
        edge = [(x0, 6.4), (x0, -10.2), (x1, -10.2), (x1, 6.4)]
        for i, (a, b) in enumerate(zip(edge, edge[1:])):
            if i == 1 or (i == 0) == (x0 < 0):
                w = m.wall(a, b)
                w.panel(w.length/2, 22.8, w.length, 1.5, RAIL, 0)
    roof_deck(m)


def roof_deck(m):
    z = 27.35
    block(m, -24, 33.5, .9, 6.3, z, 29.7, GRAY, top="cdd0ce")     # screened plant
    block(m, -26.5, -21.5, .2, 6.3, z, 31, WHITE)                   # lift overruns
    block(m, 4.5, 11.5, 1.8, 6.3, z, 31.3, WHITE)
    for y in (-3.6, .7):
        block(m, -13, 31, y-.12, y+.12, 30.1, 30.4, RUST)
    count = 23 if m.detail else 5
    for i in range(count):
        m.box(-12.8+i*43.6/(count-1), -1.45, 30.2, .55 if m.detail else 3, 4.2, .12, RUST)
    for i in range(6 if m.detail else 3):
        m.box(-12.8+i*43.6/(5 if m.detail else 2), -3.6, z, .22, .22, 2.8, RUST, top=False, bottom=False)
    if m.detail:
        for x in (-17, -10, -3, 15, 21, 27):
            m.box(x, 3.6, 29.7, 4, 2.8, .9, "d9dbd7", bottom=False)
            m.column(x, 3.6, 30.6, .85, .14, DARK, 8)
        for i in range(30):
            m.box(-20.8+i*1.85, .86, z+.1, .1, .1, 2.2, DARK, top=False, bottom=False)


def side_walls(m):
    """West and east ends of the head house, and its wall over the hall roof."""
    west = [(-44.5, 6.7), (-44.5, -8.1)]
    w = m.wall(*west)
    w.panel(7.4, BED, 14.8, 16.9-BED+.2, GREEN, 0)
    w.panel(7.4, 13.9, 14.8, 4.7, PLUM, 0)
    for i in range(6):
        s = (1.9, 3.5, 6.4, 8, 10.9, 12.5)[i]
        w.panel(s, 15, 1.2, 1.7, room_window("8fa9b2", *w.pt(s, 15)), .06)
    e = m.wall((50.9, -8.1), (50.9, 5.2))
    e.panel(6.65, .4, 13.3, 13.7, CREAM, 0)
    e.panel(6.65, BED, 13.3, .4-BED, STONE, 0)
    e.panel(6.65, 13.9, 13.3, 4.7, PLUM, 0)
    pylon(m, 47.5, 52.2, 0, 5.2, "E")
    for i in range(3):
        s = 1.8+i*2.25
        e.panel(s, 15, 1.3, 1.7, room_window("8fa9b2", *e.pt(s, 15)), .06)
        e.panel(s, 6.6, .6, 4.3, DARK, .06)
        if m.detail:
            e.panel(s, 6.3, 1.1, 4.9, PALE, .03)
            e.panel(s, 2.6, .5, .7, DARK, .06)
    for x0, x1, y in ((-44.5, -35, 6.7), (42.4, 50.9, 5.2)):
        n = m.wall((x1, y), (x0, y))
        n.panel(n.length/2, BED, n.length, 19-BED, GREEN if x0 < 0 else CREAM, 0)
    m.wall((42.6, 7.6), (-35, 7.6)).panel(38.8, 14.5, 77.6, 4.5, GRAY, 0)
    block(m, -45.4, 52.3, -8.1, 8, 18.5, 19, PALE)
    if m.detail:
        for z in (13.7, 17.4):
            w.box(7.4, z, 14.8, .4, .4, SAGE, .1)
            e.box(6.65, z, 13.3, .4, .4, PALE, .1)
        for z in (4.2, .4):
            e.box(6.65, z, 13.3, .4, .45, SAGE, .1)
        for i in range(1, 7):
            w.panel(i*2.1, BED, .07, 16.9, DARK, .03)


# South Street hall ------------------------------------------------------------

def big_window(m, w, s, z, h, parts, frame, bars=2):
    """Grouped timber sash. Each group is one lit or dark room pane."""
    total = sum(parts)+.35*(len(parts)-1)
    x = s-total/2
    if m.detail:
        w.panel(s, z-.2, total+.5, h+.4, DARK, .03)
    for k, width in enumerate(parts):
        c = x+width/2
        pane = room_window("8c958c", *w.pt(c, z))
        if m.detail:
            w.panel(c, z, width, h, frame, .06)
            n = 3 if width > 2.6 else 2
            cell = (width-.22)/n
            for i in range(n):
                u = c+(i-(n-1)/2)*cell
                w.panel(u, z+.15, cell-.16, h*.6, pane, .1)
                w.panel(u, z+h*.68, cell-.16, h*.28, pane, .1)
        else:
            w.panel(c, z, width, h, frame, .04)
            w.panel(c, z+.2, width-.5, h-.4, pane, .08)
        x += width+.35


def pair(m, x, y, dx, dy, corner=False):
    """Two tapering steel columns under scrolled brackets. (dx, dy) faces out."""
    for e in (-1, 1):
        u, v = x+dy*e*1.0, y+dx*e*1.0
        if not m.detail:
            m.box(u, v, 5.4, .8, .8, 8.7, SAGE, top=False, bottom=False)
            continue
        m.box(u, v, 5.4, 1.05, 1.05, .8, PALE, bottom=False)
        ring, cap = rectangle(u, v, .62, .62), rectangle(u, v, .9, .9)
        m.prism(ring, 6.2, 11.6, GREEN, roof=cap, cap=False)

        m.box(u+dx*.4, v+dy*.4, 6.6, .36 if dy else .16, .16 if dy else .36, 4.6, PALE, top=False)
        m.box(u, v, 11.6, 1.2, 1.2, .4, PALE)
        m.box(u, v, 12, .55, .55, 2.5, SAGE, top=False, bottom=False)
        for k in range(3):
            r = .7+k*.55
            m.box(u+dx*r, v+dy*r, 12.3+k*.68, .4 if dy else .75, .75 if dy else .4, .55, PALE)


def street_hall(m):
    # Podium with five broad openings.
    x0, x1, y = -35.6, 42.8, 46.3
    w = m.wall((x1, y), (x0, y))
    n = 14 if m.detail else 6
    joints = [x1-p for p in PAIRS[::-1]]
    for i, (a, b) in enumerate(zip(joints, joints[1:])):
        s = (a+b)/2
        line = curve(s, 5.5, 1.75, 2.35, 0, n)
        above(m, w, line, 5.05, SAGE)
        for p in ((a, s-5.5), (s+5.5, b)):
            w.panel(sum(p)/2, 0, p[1]-p[0], 5.05, SAGE, 0)
        deep = 1.2 if i % 2 else 3.6
        reveal(m, w, line, 0, -deep, GREEN)
        w.panel(s, 0, 11, 4.2, VOID, -deep)
        if i % 2:                                      # glazed ferry hall and club entrances
            for k in range(6):
                q = s+(k-2.5)*1.75
                w.panel(q, .25, 1.5, 2.5, room_window("8c8a70", *w.pt(q, i)), .1-deep)
            w.box(s, 2.95, 10.8, .5, .85, DARK, -.35)  # blank canopy fascia
        if m.detail:
            band(m, w, curve(s, 5.95, 2.2, 2.35, 0, n), line, .12, PALE)
            for k in range(26):
                q = s+(k-12.5)*.52
                w.box(q, 4.72, .2, .3, .24, PALE, .1)
    for a, b in ((0, joints[0]), (joints[-1], w.length)):
        w.panel((a+b)/2, 0, b-a, 5.05, SAGE, 0)
    for s in joints:
        w.box(s, 0, 3.5, 1, .9, ashlar("b99a83"), .3)
        w.box(s, .9, 3.2, .8, 4.2, PALE, .2)
        if m.detail:
            w.panel(s, 1.9, 1.7, 1.7, DARK, .64)
            for e in (-1, 1):
                strut(m, w.pt(s-e*.75, 2, .66), w.pt(s+e*.75, 3.5, .66), .1, SAGE)
                m.column(*w.xy(s+e*.75, 1.05), 4.15, .2, .4, lit("fff0c8"), 6)
        m.light(*w.pt(s, 3.4, 2.6), 4.5, "d99b58")
    block(m, x0-.2, x1+.2, 41.6, y+.35, 5.05, 5.4, PALE)
    # Glazed loggia wall and paired pilasters, below the herringbone vaults.
    back = m.wall((x1-.1, 41.6), (x0+.1, 41.6))
    back.panel(back.length/2, 5.4, back.length, 9.2, CREAM, 0)
    for s in [(a+b)/2 for a, b in zip(joints, joints[1:])]:
        big_window(m, back, s, 6.1, 5.9, (2.3, 3.3, 2.3), WOOD)
        if m.detail:
            for k in range(5):
                back.panel(s+(k-2)*2, 12.7, 1.6, .7, GREEN, .05)
    for i, x in enumerate(PAIRS):
        pair(m, x, 45.8, 0, 1)
        for e in (-1, 1):
            back.box(x1-.1-x+e*.9, 5.4, .6, .35, 8.8, SAGE, .15, top=False)
        if m.detail:
            for e in (-1, 1):                          # arched tie across the loggia
                strut(m, (x+e, 42, 11.8), (x+e, 43.6, 13.6), .16, DARK)
                strut(m, (x+e, 43.6, 13.6), (x+e, 45.5, 11.9), .16, DARK)
    # Balustrade.
    w.box(w.length/2, 6.35, w.length, .16, .12, DARK, .1)
    if m.detail:
        w.box(w.length/2, 5.55, w.length, .1, .09, DARK, .1)
        for i in range(104):
            m.box(*w.xy(.4+i*w.length/104.5, .1), 5.4, .1, .1, .95, DARK, top=False, bottom=False)
    else:
        w.panel(w.length/2, 5.5, w.length, .8, DARK, .12)
    # Short western return, steel gallery behind it and eastern water elevation.
    west = m.wall((-35.6, 46.3), (-35.6, 40))
    west.panel(3.15, 0, 6.3, 5.05, SAGE, 0)
    west.panel(3.4, .8, 1.9, 3, VOID, .05)
    pair(m, -34.8, 42.2, -1, 0)
    rear = m.wall((-31, 41.6), (-31, 7))
    rear.panel(17.3, 5.4, 34.6, 9.2, CREAM, 0)
    low = m.wall((-35, 40), (-35, 6.7))
    low.panel(16.65, 0, 33.3, 5.4, GRAY, 0)
    m.quad((-35, 6.7, 5.4), (-31, 6.7, 5.4), (-31, 41.6, 5.4), (-35, 41.6, 5.4), GRAY)
    low.box(16.65, 11.9, 33.3, .3, 2.7, GRAY, -.1)
    for i in range(7):
        m.box(-35, 38.5-i*5, 5.4, .4, .4, 6.5, DARK, top=False, bottom=False)
        if m.detail:
            low.panel(1.5+i*5, 12.2, .12, 2.1, DARK, .1)
            rear.panel(3+i*5, 6.2, 2.6, 4.8, glass("55686c"), .06)
            for z in (6.5, 7.1):
                low.box(1.5+i*4.9+1.7, z, 4.8, .1, .08, DARK, 0)
    east = m.wall((42.5, 5.2), (42.5, 46.3))
    east.panel(20.55, BED, 41.1, .4-BED, STONE, 0)
    east.panel(20.55, .4, 41.1, 14.2, CREAM, 0)
    for z in (4.2, 5.2):
        east.box(20.55, z, 41.1, .4, .35, SAGE, .1)
    for i in range(4):
        s = 7+i*9.6
        big_window(m, east, s, 6.6, 4.9, (1.9, 1.9, 1.9), GREEN)
        if i < 2:
            east.panel(s, 1.6, 3.6, 2, room_window("66777a", *east.pt(s, 1.6)), .06)
        for e in (-1, 1):
            if m.detail or e == 1:
                east.box(s+4.8+e*.6, 5.55, .55, .4, 8.6, SAGE, .15, top=False)


def roofs(m):
    # Hipped copper-like shell, measured at the eaves, ridge and inner deck.
    e, r, d = 15.25, 18.75, 14.6
    A, B, C = (-38, 48.4, e), (44.5, 48.4, e), (44.5, 7.6, e)
    R1, R2, R3 = (-34, 44.2, r), (40.2, 44.2, r), (40.2, 7.6, r)
    I1, I2, I3 = (-38, 40, e), (36, 39.6, d), (36, 7.6, d)
    I0 = (-35, 39.6, d)
    m.quad(B, A, R1, R2, SEAM)
    m.tri(A, I1, R1, SEAM)
    m.quad(C, B, R2, R3, SEAM)
    m.quad(I0, I2, R2, R1, WHITE)
    m.tri(I1, I0, R1, WHITE)
    m.quad(I2, I3, R3, R2, WHITE)
    m.cap([(-35, 7.6), (36, 7.6), (36, 39.6), (-35, 39.6)], d, WHITE)
    low = 14.55
    rim = [C[:2], B[:2], A[:2], I1[:2]]
    for i, (a, b) in enumerate(zip(rim, rim[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, low, w.length, e-low, GREEN, 0)
        if m.detail:
            w.box(w.length/2, e-.12, w.length, .3, .22, DARK, .05)
            count = round(w.length/1.45)
            for k in range(count):                     # exposed outriggers, eave lamps
                s = (k+.5)*w.length/count
                w.box(s, low-.42, .2, 2, .4, SAGE, -1.15, top=False)
                if i < 2 and k % 2:
                    w.box(s, low-.16, .16, .16, .14, lit("ffd28a"), -.25)
    # Soffits face down over the loggia, west return and east wall.
    for x0, x1, y0, y1, paint in ((-38, 44.5, 41.6, 46.4, TILE), (-38, 44.5, 46.4, 48.4, GREEN),
                                  (42.4, 44.5, 7.6, 41.6, GREEN), (-38, -31, 40, 41.6, TILE)):
        m.quad((x0, y1, low), (x1, y1, low), (x1, y0, low), (x0, y0, low), paint)
    m.wall((-31, 40), (-38, 40)).panel(3.5, low, 7, .7, GREEN, 0)
    m.wall((-35, 39.6), (-35, 7.6)).box(16, 14.3, 32, .5, .55, PALE, 0)
    # Raised glazed monitor of the great hall.
    x0, x1 = -20.6, 28
    y0, yr, y1, zr = 14, 23.6, 33, 20.5
    ym = 18.8
    zm = d+(zr-d)*(ym-y0)/(yr-y0)
    m.quad((x0, y0, d+.02), (x1, y0, d+.02), (x1, ym, zm), (x0, ym, zm), glass("6f9d98"))
    m.quad((x0, ym, zm), (x1, ym, zm), (x1, yr, zr), (x0, yr, zr), glass("4b434f"))
    m.quad((x1, y1, d+.02), (x0, y1, d+.02), (x0, yr, zr), (x1, yr, zr), "c9cbc7")
    m.tri((x1, y0, d), (x1, y1, d), (x1, yr, zr), GRAY)
    m.tri((x0, y1, d), (x0, y0, d), (x0, yr, zr), GRAY)
    if m.detail:
        up = lambda y: d+(zr-d)*(y-y0)/(yr-y0)+.06
        for i in range(31):
            x = x0+i*(x1-x0)/30
            strut(m, (x, y0, up(y0)), (x, yr, up(yr)), .07, PALE)
        for y in (16.4, ym, 21.2):
            strut(m, (x0, y, up(y)), (x1, y, up(y)), .08, PALE)
        for x in (-19, -4, 12, 25):
            m.box(x, 28, 16.5, 1.8, 1.8, 2.7, WHITE, bottom=False)
    # Condensers follow the long north row, west group and east service strip.
    units = [(-17+i*7.1, 36.3, 5.2, 2.6) for i in range(7)] + [(-26, y, 5.4, 2.6) for y in (36, 32.4, 28.8, 25.2)]
    units += [(32.2, y, 2.8, 5) for y in (32, 25.5, 19)]
    for x, y, wx, wy in units:
        m.box(x, y, 14.6, wx, wy, 3.1, "d3d6d2", bottom=False)
        if m.detail:
            m.box(x, y, 15, wx+.05, wy+.05, 1, GRAY, top=False, bottom=False)
            for e in (-1, 1):
                q = (x+e*wx/4, y) if wx > wy else (x, y+e*wy/4)
                m.column(*q, 17.7, .85, .12, DARK, 8)


# Slips --------------------------------------------------------------------------

def fender(m, path, top, paint, cap, step=1.5, thick=.7):
    """A continuous timber wall with a cap and closely spaced piles."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, BED, w.length, thick, top-BED, paint, 0, top=cap)
        if m.detail:
            for i in range(max(1, round(w.length/step))):
                s = (i+.5)*w.length/max(1, round(w.length/step))
                m.box(*w.xy(s, thick/2+.08), BED, .34, .3, top-BED-.35, DARK, w.angle, bottom=False)


def piles(m, points, top, paint=TIMBER):
    for i, (x, y) in enumerate(points):
        h = top+(i*7 % 5-2)*.17
        m.column(x, y, BED, .33 if m.detail else .5, h-BED, paint, 6 if m.detail else 4, .27 if m.detail else .5)


def slips(m):
    wall = "4b5254"
    # Between slips 5 and 6: old masonry crib, fender wall and sheet-pile end.
    m.prism([(-14.9, -38.2), (-7.2, -38.2), (-7.2, -12.6), (-18, -12.6)], BED, .2, "6e685f")
    for i in range(6):
        y = -15.4-i*3.7
        width = 6.6-i*.55
        m.box(-12.9+i*.35, y, .2, width, 3.2, .8+(i % 2)*.35, STONE, .05*(-1)**i, bottom=False)
    fender(m, [(-7.6, -36.5), (-7.4, -13.2)], 2.3, wall, WHITE)
    m.quad((-14.8, -46.5, .25), (-7.3, -46.5, .25), (-7.3, -38.1, .25), (-14.8, -38.1, .25), RIVER)
    cell = [(-15, -38), (-14.6, -46.6), (-7.2, -46.6), (-7.2, -38)]
    for a, b in zip(cell, cell[1:]+cell[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, BED, w.length, .5, 1.5-BED, RUST, 0)
        if m.detail:
            for i in range(int(w.length/1.4)):
                w.box(.9+i*1.4, BED, .6, .35, 1.3-BED, RUST, .35)
    # Between slips 6 and 7: paired walls around a planted crib, timber cluster at the nose.
    fender(m, [(11.9, -13.2), (14.5, -40.6)], 2.3, wall, WHITE)
    fender(m, [(23, -40.6), (25.4, -13.2)], 2.3, wall, WHITE)
    m.prism([(14.3, -40.4), (15.6, -42.6), (18.7, -43.7), (21.9, -42.6), (23.2, -40.4), (25, -13.3), (12.4, -13.3)], BED, .7, STONE, cap="75894f")
    nose = 11 if m.detail else 6
    piles(m, [(18.75-4.4*cos(pi*i/(nose-1)), -40.4-3.2*sin(pi*i/(nose-1))) for i in range(nose)], 3)
    if m.detail:
        for i in range(26):
            u, v = (i*37 % 17)/16, (i*23 % 26)/25
            y = -15-v*23
            x = 14.6+v*1.2+u*(9-v*2.6)
            m.column(x, y, .7, 1.15, .75+(i % 3)*.2, "8c9a56" if i % 2 else "6d8748", 5, 0)
    # Long eastern guide wall with its lower outer row of piles.
    path = [(43.6, -13.2), (45.1, -40), (46, -64), (48.2, -98)]
    fender(m, path, 2.3, wall, WHITE, 2.2)
    m.prism([(43.6, -12.6), (45.1, -40), (46, -64), (48.2, -98.6), (51.1, -98.4), (47, -12.6)], BED, .3, TIMBER)
    out = []
    count = 34 if m.detail else 5
    for i in range(count):
        t = i/(count-1)
        out.append((46.6+t*3.9, -14.5-t*83))
    piles(m, out, 1.1)
    # West landing: floating barge, long gangway and braced transfer frame at slip 5.
    block(m, -38.1, -19.3, -34.6, -23.9, BED, .55, "6d7476", top="aeb1ab")
    block(m, -37.7, -35.1, -26, -12.8, .55, .85, GRAY)
    for y in (-13.6, -22.4):
        strut(m, (-33.5, y, 1.1), (-21, y, 1.1), .28, RUST)
    for a, b in ((-33.5, -21), (-21, -33.5)):
        strut(m, (a, -13.6, 1.1), (b, -22.4, 1.1), .22, RUST)
        strut(m, (a, -13.6, 1.1), (a, -22.4, 1.1), .28, RUST)
    block(m, -26.2, -23.4, -33.8, -27, .55, 2.6, GRAY)
    piles(m, [(-39, -34), (-18.6, -34), (-18.6, -25)], 2.6, DARK)
    if m.detail:
        rails = [[(-37.6, -26), (-37.6, -13.2)], [(-35.2, -26), (-35.2, -13.2)],
                 [(-37.8, -24.2), (-37.8, -34.3), (-26.5, -34.3)], [(-23, -34.3), (-19.6, -34.3), (-19.6, -24.2)]]
        for i, line in enumerate(rails):
            z = .85 if i < 2 else .55
            for h in (.55, 1.1):
                m.rail([(*p, z+h) for p in line], .05, WHITE, 3)
            for a, b in zip(line, line[1:]):
                w = m.wall(a, b)
                for k in range(int(w.length/1.8)+1):
                    m.box(*w.xy(k*1.8), z, .08, .08, 1.1, WHITE, top=False, bottom=False)


def build(m):
    river_front(m)
    side_walls(m)
    pergola(m)
    penthouse(m)
    for x in MASTS:
        cupola(m, x)
    street_hall(m)
    roofs(m)
    slips(m)
