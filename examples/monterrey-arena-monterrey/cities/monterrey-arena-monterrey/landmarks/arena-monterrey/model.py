"""Arena Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import glass, metal, silvered, standing_seam, window


PLACE = dict(
    name='Arena Monterrey',
    at=[-100.288275, 25.680913],
    angle=-96.9,
    group='stadium',
    view=[-3.75, -8.66, 1.2, 18.11, 69, 89],
    detail=135,
    replace=[[[-65, -66], [-38, -66], [-37, -78], [-34, -83], [-28, -85], [-22, -84], [-19, -80],
      [-19, -66], [27, -66], [28, -80], [31, -84], [35, -85], [39, -84], [42, -80],
      [43, -66], [64, -66], [64, 71], [43, 71], [40, 82], [30, 81], [29, 71], [-17, 71],
      [-21, 84], [-30, 82], [-35, 71], [-65, 71]]],
    lot={'ground': [[-66.3, -67.3], [-39.2, -67.3], [-38.27, -78.41], [-34.87, -84.08],
                [-28.1, -86.34], [-21.27, -85.2], [-17.7, -80.43], [-17.7, -67.3],
                [25.79, -67.3], [26.73, -80.47], [30.24, -85.15], [35.0, -86.34],
                [39.76, -85.15], [43.27, -80.47], [44.21, -67.3], [65.3, -67.3],
                [65.3, 72.3], [43.99, 72.3], [40.96, 83.4], [28.81, 82.19], [27.82, 72.3],
                [-16.04, 72.3], [-20.11, 85.53], [-30.92, 83.13], [-35.84, 72.3],
                [-66.3, 72.3]],
     'surface': 'plaza'},
)


# Negative Y faces the ticket court on the west end. The roof is wider and
# flatter towards the opposite end. Both end walls sit inside the white arch.
FRONT = -65.24
BACK = 70.3
EAVE = 5.4
GLASS = glass("56737b")
GLAZING = silvered("648595")
DARK = glass("283f49")
FIN = "35484e"
EDGE = "e7dfcc"
ALLOY = metal("c6c7be")
ROOF = standing_seam("aeafa8")
ZINC = metal("889696")


def profile(y):
    # Quadratic fit to a succession of sections across the vault. The edge
    # sits on a low side hall at both ends of the lengthening span.
    u = (y-FRONT)/(BACK-FRONT)
    return -2.37+.91*u, 25.78-.57*u, .00658-.00269*u


def skin(q, y, offset=0):
    x, h, k = profile(y)
    r = min(62.61, ((h-EAVE)/k)**.5)
    return x+q*r, y, h-k*q*q*r*r+offset


def vault(m):
    sections = 40 if m.detail else 20
    bays = 12 if m.detail else 5
    for i in range(sections):
        a, b = 2*i/sections-1, 2*(i+1)/sections-1
        for j in range(bays):
            y = FRONT+j*(BACK-FRONT)/bays
            v = FRONT+(j+1)*(BACK-FRONT)/bays
            tint = ROOF if (j+i)%9 else standing_seam("b3b5ae")
            m.quad(skin(a, y), skin(b, y), skin(b, v), skin(a, v), tint)
        for y, sign in ((FRONT, -1), (BACK, 1)):
            # Broad light face of the arch, with a shadow return to the glazing.
            p, s = skin(a, y), skin(b, y)
            r, t = skin(a, y, -1.24), skin(b, y, -1.24)
            m.quad(r, t, s, p, EDGE)
            m.quad(r, t, (t[0], y-sign*2.16, t[2]), (r[0], y-sign*2.16, r[2]), ZINC)
            if m.detail:
                m.beam(p, s, .118, EDGE, 4)
    if m.detail:
        # Raised transverse panel joints across the silver barrel.
        for j in range(1, bays):
            y = FRONT+j*(BACK-FRONT)/bays
            for i in range(sections):
                a, b = 2*i/sections-1, 2*(i+1)/sections-1
                p, s = skin(a, y, .052), skin(b, y, .052)
                m.quad(p, s, (s[0], y+.13, s[2]), (p[0], y+.13, p[2]), "939e9c")
        for q in (-.91, -.49, -.19, .19, .49, .91):
            for j in range(bays):
                y = FRONT+j*(BACK-FRONT)/bays
                v = FRONT+(j+1)*(BACK-FRONT)/bays
                m.beam(skin(q, y, .071), skin(q, v, .071), .087, ZINC, 4)


def glass_end(m, front):
    y, sign = (FRONT, -1) if front else (BACK, 1)
    wall = y-sign*2.09
    count = 44 if m.detail else 22
    palette = (GLAZING, silvered("658795"), silvered("607f8c"), GLAZING)
    for i in range(count):
        a, b = 2*i/count-1, 2*(i+1)/count-1
        x, _, h = skin(a, y, -1.2)
        u, _, k = skin(b, y, -1.2)
        tint = palette[i%4] if front else glass("526e79")
        if front and m.detail:
            # The lower panels are in deep shade under the edge of the arch.
            for lo, hi, color in ((0, .19, glass("23414d")),
                                  (.19, .43, silvered("476876")),
                                  (.43, .77, tint),
                                  (.77, 1, silvered("7796a3"))):
                m.quad((x, wall, lo*h), (u, wall, lo*k),
                       (u, wall, hi*k), (x, wall, hi*h), color)
        else:
            m.quad((x, wall, 0), (u, wall, 0), (u, wall, k), (x, wall, h), tint)
        if m.detail:
            m.box(x, wall+sign*.074, 0, .067, .114, h-.03, FIN, top=False, bottom=False)
        if i%2 == 0:
            m.quad((x, wall+sign*.097, .2), (u, wall+sign*.097, .2),
                   (u, wall+sign*.097, 3.63), (x, wall+sign*.097, 3.63), DARK)
    cx, top, curvature = profile(y)
    for i in range(1, 12 if m.detail else 4):
        z = 2.11*i if m.detail else 5.16*i
        if z > top-1.34:
            break
        radius = min(abs(skin(1, y)[0]-cx), ((top-1.3-z)/curvature)**.5)
        m.box(cx, wall+sign*.102, z, 2*radius, .126, .049, FIN, bottom=False)
    if m.detail and front:
        # Dark rectangular vents at the spring of the arch.
        for side in (-1, 1):
            for dx in (35.21, 37.35, 39.5):
                u = cx+side*dx
                m.box(u, wall-.21, 10.65, 1.91, .18, 2.08, "3a4444")
                for j in range(4):
                    m.box(u, wall-.31, 10.82+j*.49, 1.89, .11, .084, "89908b")


def entrance(m, x, r, h):
    # Twin rectangular projections with semicircular glass ends.
    n = 12 if m.detail else 6
    start = -77.05
    arc = [(x-r*cos(i*pi/n), start-r*sin(i*pi/n)) for i in range(n+1)]
    ring = [(x-r, -62.92)]+arc+[(x+r, -62.92)]
    m.prism(ring, 0, h, silvered("455e70"), cap="878e8f")
    m.prism(ring, h, h+.3, FIN, cap="b4b7ae")
    for i, w in enumerate(m.walls(ring)[:-1]):
        if i in (0, len(ring)-2):
            for j in range(5):
                t = (j+.5)*w.length/5
                w.panel(t, .21, w.length/5-.16, 3.4, DARK, .097)
                if j == 2:
                    w.panel(t, .29, 1.83, 2.8, window("6d6c57"), .131)
                if m.detail:
                    w.box(t-w.length/10, 0, .11, .14, h, FIN)
                    w.panel(t, .28, .114, 3.3, ALLOY, .19)
        if i > 0:
            w.box(0, .07, .128, .17, h-.12, FIN)
            if m.detail and i%3 == 1:
                w.panel(w.length/2, 4, w.length-.08, h-4.14, silvered("506a7d"), .062)
        if m.detail:
            for z in (3.86, 6.12, 8.74, 11.29, 13.82, 16.18):
                if h > z+.2:
                    w.panel(w.length/2, z, w.length, .094, FIN, .141)
    if m.detail:
        for i in range(n):
            w = m.wall(arc[i], arc[i+1])
            w.panel(w.length/2, 0, w.length, 3.78, glass("283f47"), .079)
            if i%3 == 1:
                w.panel(w.length/2, 3.98, w.length-.064, 11.8, silvered("6b8c98"), .109)
        m.box(x, -69.4, h+.27, 6.5, 5.65, .61, ZINC)
        for j in range(4):
            m.box(x-2.29+j*1.52, -69.4, h+.83, 1.21, 5.37, .16, FIN)
    m.light(x-r-.75, -70.85, 2.72, 12.2, "ffbb71")
    m.light(x+r+.75, -70.85, 2.72, 12.2, "ffbb71")
    m.light(x, start-r-.21, 4.38, 11.89, "8fd8ff")


def ticket_office(m):
    m.box(2.32, -63.53, 0, 21.31, 1.08, 3.41, DARK)
    m.box(2.32, -64.5, 3.4, 22.53, 4.39, .36, "505b5a", top="a9aeaa")
    m.box(2.32, -66.69, 3.55, 22.65, .21, .32, EDGE)
    for x in (-8.19, -2.97, 2.27, 7.53, 12.71):
        m.column(x, -66.29, 0, .14, 3.53, ALLOY, 8)
        if m.detail:
            m.beam((x, -66.29, 2.27), (x, -64.8, 3.48), .111, ALLOY, 5)
    for i in range(9):
        x = -7.15+i*2.37
        m.box(x, -64.11, 1.1, 1.71, .14, 1.65,
              window("806548") if i%4 == 1 else glass("537377"))
        m.box(x, -64.37, .94, 1.98, .61, .18, "aeb2aa")
    # Slender gate rails flanking the shaded ticket canopy.
    if m.detail:
        for x in (-15.3, -12.7, 18.4, 21.1, 23.8):
            m.box(x, -63.39, 0, 2.47, .13, 3.1, glass("354d56"))
            for dx in (-1.19, 0, 1.19):
                m.box(x+dx, -63.47, 0, .098, .076, 3.14, ALLOY)
            for z in (.95, 2.38, 3.12):
                m.box(x, -63.47, z, 2.47, .08, .096, ALLOY)
        for x in (-14.1, 20.64):
            for dx in (-3.04, -1.52, 0, 1.52, 3.04):
                m.beam((x+dx, -64.15, 1.16), (x+dx, -66.73, 1.16), .062, ALLOY, 4)
                for v in (-64.15, -66.73):
                    m.column(x+dx, v, 0, .072, 1.19, ALLOY, 5)
        for x in (-45.66, -41.34, 46.7, 51.7):
            m.box(x, -63.35, .19, 2.66, .13, 2.78, DARK)
            m.box(x, -63.44, 2.64, 2.68, .12, .128, ALLOY)
    m.light(2.4, -65.28, 2.64, 13, "ffcc86")
    for x in (-15.4, 20.1):
        m.light(x, -64.8, 3.24, 11.7, "ffc987")
    for x in (-34, -10, 11, 36):
        m.light(x, FRONT-.26, profile(FRONT)[1]-.00658*(x+2.37)**2-1.46, 9.41, "b2cde9")


def side_hall(m, side):
    # Lower aisles and the junction with the sloping metal panels.
    bound = -64.6 if side < 0 else 63.59
    n = 12 if m.detail else 5
    for j in range(n):
        a = FRONT+j*(BACK-FRONT)/n
        b = FRONT+(j+1)*(BACK-FRONT)/n
        p, q = skin(side, a), skin(side, b)
        m.quad(p, q, (bound, b, EAVE), (bound, a, EAVE), "9faaa8")
        m.quad((bound, a, EAVE), (bound, b, EAVE), (bound, b, 0), (bound, a, 0), DARK)
        m.box(bound, (a+b)/2, EAVE-.39, .43, b-a, .52, EDGE)
        m.box(bound, a, 0, .47, .46, EAVE, "9c9c93")
        if m.detail:
            m.beam((bound, a, EAVE+.1), (p[0], a, p[2]+.1), .097, ALLOY, 4)
            for k in (1, 2, 3):
                m.box(bound, a+k*(b-a)/4, 0, .28, .18, 5.1, FIN)
            if j%2:
                u = bound+side*.19
                m.box(u, (a+b)/2, .09, .38, 6.4, 3.88, "536a73")
                for offset in (-2.97, -1.5, 0, 1.5, 2.97):
                    m.box(u+side*.19, (a+b)/2+offset, 0, .126, .15, 3.96, ALLOY)
                m.box(u+side*.19, (a+b)/2, 3.89, .23, 7, .14, ALLOY)
        if j%4 == 1:
            m.light(bound+side*.75, (a+b)/2, 4.2, 10.7, "d1ecf0")
    for y, wall in ((FRONT, FRONT+2.11), (BACK, BACK-2.11)):
        x, _, z = skin(side, y)
        m.quad((x, wall, 0), (x, wall, z), (bound, wall, EAVE), (bound, wall, 0), GLASS)


def service_end(m):
    # Rear loading portals are shorter, with truncated corners.
    for x, r, h in ((-25.18, 6.72, 10.42), (35.18, 5.35, 6.96)):
        ring = [(x-r, 68.08), (x+r, 68.08), (x+r-.72, 79.45),
                (x+r-2.6, 81.64), (x-r+2.75, 81.64), (x-r+1.24, 80.2)]
        m.prism(ring, 0, h, "818986", cap="b9b9aa")
        for w in m.walls(ring)[1:]:
            w.panel(w.length/2, .35, w.length-.41, min(h-1, 4.6), FIN)
            if h > 9:
                w.panel(w.length/2, 6.45, w.length-.31, 2.14, GLASS)
        m.light(x, 82.4, 5.31, 12.7, "ffd896")
    m.box(3.32, 69.2, 0, 30.3, 2.1, 5.33, "868982")
    for i in range(4):
        x = -7.49+i*7.18
        m.box(x, 70.32, .18, 5.85, .25, 4.64, "4b5555")
        if m.detail:
            for j in range(7):
                m.box(x, 70.47, .48+j*.62, 5.83, .08, .066, "848a87")


def build(m):
    vault(m)
    glass_end(m, True)
    glass_end(m, False)
    entrance(m, -27.7, 8.05, 16.87)
    entrance(m, 34.94, 7.67, 16.72)
    ticket_office(m)
    side_hall(m, -1)
    side_hall(m, 1)
    service_end(m)
