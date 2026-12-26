"""Estadio BBVA · Guadalupe, Nuevo León."""
from math import cos, sin, tau

from art import along, circle, display, edges, glass, lit, metal, rectangle, seats, turf


PLACE = dict(
    name='Estadio BBVA',
    at=[-100.244445, 25.66916],
    angle=-7.6,
    group='stadium',
    view=[2.5, -1, 11, 17.32, 64, -55],
    detail=160,
    replace=[[[109.0, 0], [108.04, 35.05], [105.15, 57.1], [100.35, 75.23], [93.64, 90.53],
      [85.02, 103.35], [74.47, 113.82], [61.88, 121.98], [46.97, 127.82], [28.83, 131.33],
      [0, 132.5], [-28.83, 131.33], [-46.97, 127.82], [-61.88, 121.98], [-74.47, 113.82],
      [-85.02, 103.35], [-93.64, 90.53], [-100.35, 75.23], [-105.15, 57.1], [-108.04, 35.05],
      [-109.0, 0], [-108.04, -35.05], [-105.15, -57.1], [-100.35, -75.23], [-93.64, -90.53],
      [-85.02, -103.35], [-74.47, -113.82], [-61.88, -121.98], [-46.97, -127.82],
      [-28.83, -131.33], [0, -132.5], [28.83, -131.33], [46.97, -127.82], [61.88, -121.98],
      [74.47, -113.82], [85.02, -103.35], [93.64, -90.53], [100.35, -75.23], [105.15, -57.1],
      [108.04, -35.05]]],
    lot={'ground': [[115.0, 0], [113.98, 35.97], [110.94, 58.61], [105.87, 77.21],
                [98.79, 92.92], [89.7, 106.08], [78.57, 116.83], [65.29, 125.2],
                [49.56, 131.19], [30.42, 134.8], [0, 136.0], [-30.42, 134.8],
                [-49.56, 131.19], [-65.29, 125.2], [-78.57, 116.83], [-89.7, 106.08],
                [-98.79, 92.92], [-105.87, 77.21], [-110.94, 58.61], [-113.98, 35.97],
                [-115.0, 0], [-113.98, -35.97], [-110.94, -58.61], [-105.87, -77.21],
                [-98.79, -92.92], [-89.7, -106.08], [-78.57, -116.83], [-65.29, -125.2],
                [-49.56, -131.19], [-30.42, -134.8], [0, -136.0], [30.42, -134.8],
                [49.56, -131.19], [65.29, -125.2], [78.57, -116.83], [89.7, -106.08],
                [98.79, -92.92], [105.87, -77.21], [110.94, -58.61], [113.98, -35.97]],
     'surface': 'plaza'},
)


def section(angle, power, x, y):
    a, b = cos(angle), sin(angle)
    r = (abs(a)**power + abs(b)**power)**(-1/power)
    return x*a*r, y*b*r


def crown(y):
    # The high half opens towards the sky above the low southern goal.
    t = min(1, max(0, (15-y)/104))
    return 49 - 15.7*t*t*(3-2*t)


def ribs(angle):
    """One radial section from the concourse over the skin to the inner lip."""
    x, y = section(angle, 2.79, 1, 1)
    u, v = section(angle, 10, 42, 66)
    v -= 4
    h = crown(128*y)
    a = (94*x, 115*y, h-.15)
    b = (u, v, crown(v)-1)
    return [
        (106*x, 127*y, 9),
        (111*x, 132*y, .25*h+5),
        (113.5*x, 134.5*y, .54*h),
        (112*x, 133*y, .76*h),
        (108*x, 129*y, .92*h),
        (102*x, 123*y, h-.9),
        a, along(a, b, .16), along(a, b, .84), b,
    ]


def skin(m):
    # Dark returns widen into air intakes as the fins fold over the shoulder.
    count = 128 if m.detail else 64
    seam = (.036, .05, .065, .20, .15, .1, .07, .062, .058)
    tints = ("737980", "89919b", "b5b8bf", "b7babc", "b0b6be",
             "b0b7bc", "a3adb5", "939da7", "d6dfe5")
    profiles = [ribs(tau*i/count) for i in range(count)]
    for i, (a, b) in enumerate(edges(profiles)):
        for j in range(9):
            p, q, r, s = a[j], b[j], b[j+1], a[j+1]
            if j == 8 or (not m.detail and j not in (2, 3, 4, 5, 7)):
                m.quad(p, q, r, s, metal(tints[j]))
                continue
            t = along(q, p, seam[j])
            u = along(r, s, seam[min(8, j+1)])
            if m.detail:
                # One sheet edge stands proud of its neighbour at the vent.
                d = (0, 0, .18, .64, .5, .19, .08, 0, 0)
                t = (t[0]*(1+d[j]/104), t[1]*(1+d[j]/126), t[2]+d[j])
                u = (u[0]*(1+d[j+1]/104), u[1]*(1+d[j+1]/126), u[2]+d[j+1])
            m.quad(p, t, u, s, metal(tints[j]))
            m.quad(t, q, r, u, "283944" if j in (2, 3, 4, 5) else "606972")

        # Closed, white polycarbonate reveal and intermittent banks of pitch lights.
        p, q = a[-1], b[-1]
        lamp = i % (8 if m.detail else 4) < (2 if m.detail else 1)
        m.quad(p, q, (*q[:2], q[2]-1.3), (*p[:2], p[2]-1.3),
               lit("edfaff") if lamp else "88979d")
        if m.detail:
            p, q = a[7], b[7]
            m.quad(p, q, (*q[:2], q[2]+.63), (*p[:2], p[2]+.63), metal("e4e8ed"))
        if i % (16 if m.detail else 8) == 0:
            x, y, z = a[-1]
            m.light(x, y, z-2, 29, "d6eaff")


def concourse(m):
    inner = [section(tau*i/64, 2.79, 101, 122) for i in range(64)]
    m.prism(inner, 0, 12, "293d4a", cap=False)
    for i, wall in enumerate(m.walls(inner)):
        if i % 16 in (0, 15):
            wall.box(wall.length/2, 0, wall.length, 2.6, 10, "d8d6cb", 2)
        elif m.detail:
            wall.panel(wall.length/2, .15, wall.length-.4, 4.7, glass("314c65"))
        if m.detail or not i % 2:
            wall.box(0, 0, 1.5, 1.5, 12, "c8c8bb", 5)
        if i % 4 == 2:
            m.light(*wall.xy(0, 4), 5.2, 13, "ffd395")


def bowl(m):
    # Two blue seating decks, the suite ring between them and concrete aisles.
    n = 48 if m.detail else 32
    rows = []
    for i in range(n):
        t = tau*i/n
        x, y = section(t, 4.5, 87, 107)
        rows.append([(*section(t, 8, 41, 62), .12),
                     (*section(t, 8, 41, 62), 1.75),
                     (*section(t, 6, 62, 83), 13.8),
                     (*section(t, 6, 63, 84), 14.4),
                     (*section(t, 6, 63, 84), 18.7),
                     (*section(t, 6, 63, 84), 19.45),
                     (x, y, crown(y)-7.5)])
    for i, (a, b) in enumerate(edges(rows)):
        blue = seats("24588d" if i % 3 else "387aa8")
        for j, tint in enumerate(("1c3d56", blue, "d2d4cd", glass("203c54"), "deddd0", blue)):
            p, q, r, s = a[j], b[j], b[j+1], a[j+1]
            if j in (1, 5) and m.detail:
                v, w = along(q, p, .10), along(r, s, .10)
                for k in range(3):
                    m.quad(along(p, s, k/3), along(v, w, k/3),
                           along(v, w, (k+1)/3), along(p, s, (k+1)/3), tint)
                m.quad(v, q, r, w, "d4d0bc")
            else:
                m.quad(p, q, r, s, tint)
    for side in (-1, 1):
        m.box(44*side, -81, 17.7, 19, 1.3, 8.4, display("427eb7"), side*.42)


def pitch(m):
    """Mark out the field and both goal areas on the upper surface of the turf."""
    grass, chalk = turf("65994f"), turf("f2f1ce")
    m.box(0, 0, .04, 81, 122, .16, grass, bottom=False)
    if m.detail:
        for i in range(-4, 5):
            m.cap(rectangle(0, i*12, 74, 6), .23, turf("70a458"))

    def stripe(x, y, w, d):
        m.cap(rectangle(x, y, w, d), .29, chalk)

    stripe(0, 0, 68, .2)
    for side in (-1, 1):
        stripe(34*side, 0, .21, 105)
        stripe(0, 52.5*side, 68, .21)
        for half, depth in [(20.16, 16.5), (9.16, 5.5)]:
            stripe(0, side * (52.5-depth), half*2, .21)
            for x in (-half, half):
                stripe(x, side * (52.5-depth/2), .21, depth)
        if m.detail:
            for x in (-3.66, 3.66):
                m.box(x, side*52.5, .22, .15, .15, 2.44, chalk)
            m.box(0, side*52.5, 2.6, 7.45, .16, .16, chalk)
            stripe(0, side*41.5, .36, .36)
    n = 32 if m.detail else 16
    m.cap(circle(0, 0, 9.26, n), .29, chalk, [circle(0, 0, 9.04, n)])


def build(m):
    skin(m)
    concourse(m)
    bowl(m)
    pitch(m)
