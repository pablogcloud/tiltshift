"""Stepped green glass office block facing Bowling Green, with an open rooftop well."""
from art import glass, metal, rectangle, room_window, washed, window

PLACE = dict(name="2 Broadway", at=[-74.0127238, 40.7044979], angle=6.76,
             group="tower", order=128, detail=96, view=[2, 4, 60, 17.05, 57, 112],
             anchor=[-15, 7, 130], replace=[[0, 0, 9, 9]])

# City footprint at street level. Each later outline removes the terraces below it.
LOT = [(-34.6, -36.8), (-17.4, -36.8), (-17.4, -39.9), (27.9, -46.7), (27.9, -20.2),
       (49.4, -20.2), (49.4, 14.5), (9.2, 14.5), (9.2, 47.3), (-9.5, 47.3), (-9.5, 51.6),
       (-34.7, 51.6)]
SECOND = [LOT[0], (27.9, -36.8), *LOT[4:]]
THIRD = [LOT[0], (27.9, -36.8), (27.9, -20.2), (49.4, -20.2), (49.4, 9.9), (9.2, 9.9),
         (9.2, 17.7), (3, 17.7), (3, 42.1), (-9.5, 42.1), (-9.5, 51.6), (-34.7, 51.6)]
FOURTH = [(-25.2, -30), (27.9, -30), (27.9, -20.2), (49.4, -20.2), (49.4, 3.1), (9.2, 3.1),
          (9.2, 17.7), (-2.2, 17.7), (-2.2, 24.8), (-2.8, 24.8), (-2.8, 38.3), (-9.4, 38.3),
          (-9.4, 45.1), (-25.3, 45.1), (-25.3, 38.3), (-28.4, 38.3), (-28.4, -23.1),
          (-25.2, -23.1)]
TOWER = [(-28.4, -23.1), (-2.9, -23.1), (-2.9, -9.5), (-2.2, -9.5), (-2.2, 24.8),
         (-2.8, 24.8), (-2.8, 38.3), (-28.4, 38.3)]
WELL = [(-25.8, -20.6), (-16.1, -20.6), (-16.1, 35.8), (-25.8, 35.8)]

BASE, TOP = 10.9, 128.4
SPANDREL, PLUM = "c3d5ce", "4c4d59"
GREEN, LIT = glass("4a7d6c"), "ffdca0"
STEEL, LOUVER = metal("c9cfcd"), metal("5a5145")
GRANITE, DECK, PAVER = "2b2e31", "8d8c87", "c0bcae"


def inset(ring, d):
    """Offset an outline whose corners are square, or nearly so."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = ((x-px)**2+(y-py)**2)**.5, ((qx-x)**2+(qy-y)**2)**.5
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (qx-x)/b, (qy-y)/b
        k = d/(1+ux*vx+uy*vy)
        out.append((x-k*(uy+vy), y+k*(ux+vx)))
    return out


def terrace(m, ring, z, holes=()):
    field = inset(ring, 1.7)
    m.cap(ring, z, PAVER, [field[::-1]])
    m.cap(field, z, DECK, [h[::-1] for h in holes])


def continues(w, above):
    """Whether this wall rises unbroken into the next tier."""
    x, y = w.xy(w.length/2)
    return any(abs(v.cs*(y-v.a[1])-v.sn*(x-v.a[0])) < .2 and
               0 < v.cs*(x-v.a[0])+v.sn*(y-v.a[1]) < v.length for v in w.model.walls(above))


def offices(m, ring, z, top, floors, above=()):
    """Window ribbons, individually occupied rooms and close silver mullions."""
    rise = (top-z)/floors if above else 3.55
    m.sides(ring, z, ring, top, SPANDREL)
    for w in m.walls(ring):
        size = w.length
        west = w.sn < -.99 and size > 30
        if west:
            # The Broadway front darkens its spandrels over the entrance.
            a, b = w.a[1]-17.7, w.a[1]+3.6
            w.panel((a+b)/2, z, b-a, top-z, PLUM, .07)
        if size < 1:
            continue
        for j in range(floors):
            sill = z+j*rise+1.02
            w.panel(size/2, sill, size, 1.78, GREEN, .14)
            rooms = max(1, round(size/3))
            for i in range(rooms):
                s = size*(i+.5)/rooms
                paint = room_window(LIT, *w.pt(s, sill))
                if paint.kind == window(LIT).kind:
                    # Pale green by day, so occupied rooms stay part of the ribbon.
                    w.panel(s, sill+.08, size/rooms-.24, 1.6, window("5f927d"), .21)
            if m.detail:
                w.panel(size/2, sill-.09, size, .11, STEEL, .24)
        if m.detail:
            n = max(1, round(size/1.5))
            for i in range(n+1):
                w.panel(.07+(size-.14)*i/n, z, .13, top-z, STEEL, .29)
        if not above or not continues(w, above):
            w.panel(size/2, top-.24, size, .24, STEEL, .33)


def street(m):
    m.sides(LOT, -3, LOT, BASE, GRANITE)
    for k, w in enumerate(m.walls(LOT)):
        if w.length < 4:
            continue
        n = max(1, round(w.length/5.7))
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            y = w.pt(s, 0)[1]
            entry = (k == 11 and -6 < y < 20) or (k == 5 and -7 < y < 4)
            shop = window("8a9a92") if entry or (i*3+k) % 5 < 2 else glass("40524e")
            w.panel(s, .35, step-1.1, 4.7, shop, .09)
            if not entry:
                w.panel(s, 6.1, step-1.1, 3.7, glass("50695f"), .09)
            if m.detail:
                for q in (-.25, 0, .25):
                    w.panel(s+q*(step-1.1), .35, .1, 4.7, STEEL, .17)
                    if not entry:
                        w.panel(s+q*(step-1.1), 6.1, .1, 3.7, STEEL, .17)
                w.panel(s, 3.5, step-1.1, .12, STEEL, .2)
        w.panel(w.length/2, BASE-.34, w.length, .34, STEEL, .33)
        # Plain panels stand in the two mosaic frames. The artwork is left out.
        if k == 11:
            w.box(w.a[1]-7, 5.75, 26.2, .3, 3.7, "777b76", .15)
        if k == 5:
            w.box(w.length/2, 5.6, 4.6, .3, 4.6, "777b76", .15)


def rooftop(m):
    # The city survey records an open plant well about 10 m below the main roof.
    floor = 118.8
    m.sides(WELL[::-1], floor, WELL[::-1], TOP, "a3a49d")
    m.cap(WELL, floor, "6d7071")
    m.box(-22.65, 7.05, floor, 4.9, 29.3, 6.4, "a9adab", bottom=False)
    for i in range(8):
        y = -5.7+i*3.64
        m.column(-22.65, y, floor+6.4, 1.6, .5, "3b4043", 14 if m.detail else 6)
        if m.detail:
            m.column(-22.65, y, floor+6.9, .42, .12, "b9bdb9", 6)
    for y in (-10.4, 7, 24.4):
        m.box(-20.95, y, TOP-.75, 9.7, .4, .5, STEEL)
    m.box(-21.2, 30, floor, 6.4, 3.3, 6.8, "dad8ce", bottom=False)
    m.box(-21.5, -15.8, floor, 5.2, 5, 6, "85898a", bottom=False)
    for x, y, w, d in ((-12.5, -17, 4.2, 3), (-6, -11, 1.4, 2.8), (-5.8, -15.5, 1.6, 2.8)):
        m.box(x, y, TOP, w, d, .8, "d8d6cc", bottom=False)
    # Penthouse, three packaged units and the open steel frame on the east wing.
    m.box(15.9, -9.2, 90.4, 14, 14.4, 4, "a2a29b", bottom=False, top="8b8b87")
    for i in range(3):
        m.box(28.5, -14.4+i*4.7, 90.4, 9.2, 3.4, 3.2, "d8d6cc", bottom=False)
        if m.detail:
            m.column(28.5, -14.4+i*4.7, 93.6, .8, .2, "596063", 8)
    for x in (36, 41):
        m.box(x, -9.6, 92.6, .4, 13, .4, "747a7c")
    if m.detail:
        for y in (-15.6, -12.6, -9.6, -6.6, -3.6):
            m.box(38.5, y, 92.6, 4.6, .25, .3, "747a7c")
        for x in (36, 41):
            for y in (-15.6, -3.6):
                m.box(x, y, 90.4, .3, .3, 2.2, "747a7c", bottom=False)
    # The north shoulder ends in a slightly higher screen.
    ledge = [(-25.3, 38.3), (-9.4, 38.3), (-9.4, 45.1), (-25.3, 45.1)]
    m.sides(ledge, 90.4, ledge, 91.5, SPANDREL)
    m.cap(ledge, 91.5, DECK)


def build(m):
    street(m)
    # Storeys keep one spacing up the unbroken Broadway wall.
    offices(m, LOT, BASE, 32.7, 6, SECOND)
    terrace(m, LOT, 32.7)
    offices(m, SECOND, 32.7, 36.4, 1, THIRD)
    terrace(m, SECOND, 36.4)
    offices(m, THIRD, 36.4, 65.5, 8, FOURTH)
    terrace(m, THIRD, 65.5)
    offices(m, FOURTH, 65.5, 90.4, 7, TOWER)
    terrace(m, FOURTH, 90.4)
    offices(m, TOWER, 90.4, TOP, 8)
    terrace(m, TOWER, TOP, [WELL])
    for w in m.walls(TOWER):
        if w.length > 5:
            for z in (119.7, 122.0, 125.9):
                w.panel(w.length/2, z, w.length, 1.45, LOUVER, .17)
    # Air intakes at the inner end of the Beaver Street wing.
    side = m.wall((49.4, 14.5), (9.2, 14.5))
    side.panel(31, 33.2, 15, 2.5, LOUVER, .24)
    rooftop(m)
