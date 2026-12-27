"""Las Fridas · Monterrey, Nuevo León."""
from art import glass, metal, silvered, warm, water


PLACE = dict(
    name='Las Fridas',
    at=[-100.376866295, 25.67127048],
    angle=14.0,
    group='building',
    view=[-0.86, 2.1, 48.23, 18.14, 59, -35],
    detail=123,
    replace=[[[-23.48, -7.67], [22.1, -7.67], [22.1, 7.46], [15.28, 9.58], [-16.83, 9.58],
      [-23.48, 4.18]],
     [[-16.89, -10.12], [19.22, -10.12], [17.61, -32.53], [15.98, -39.61], [-6.68, -36.75],
      [-12.26, -33.64], [-16.89, -27.31]],
     [[-15.19, 14.78], [22.34, 14.78], [22.34, 22.41], [18.5, 24.02], [-13.98, 26.04],
      [-15.19, 23.05]]],
    lot={'ground': [[-25.55, -8.95], [-18.04, -8.95], [-18.04, -28.64], [-13.43, -34.96],
                [-7.23, -38.23], [16.96, -41.52], [18.98, -33.17], [20.36, -21.52],
                [20.98, -9.23], [23.58, -9.23], [23.68, 9.28], [24.04, 22.97],
                [19.16, 25.63], [-14.98, 27.51], [-16.81, 23.42], [-16.81, 14.06],
                [-19.49, 14.06], [-25.55, 5.83]],
     'surface': 'plaza'},
    anchor=[-14.7, 0.3, 113.5],
)


# Two apartment stacks reach through a continuous lower wing. The only
# crossing above its roof is a single, enclosed high apartment.
SHELL, SUN, RIM = "dfdbce", "f6f3eb", "e9e7df"
SOFFIT, STONE, BELT = "928d82", "bcb4a1", "afaea7"
BLUE, DARK = glass("688994"), silvered("264354")
SHADE = glass("49616b")
RAIL, EDGE = glass("8ba4ab"), metal("a7a69d")
UNIT, ENTRY = warm("677982"), warm("8b795e")
PATIO, FLOOR, STEP = 5.64, 9.68, 3.17
LOW, ROOF, LINK = FLOOR+9*STEP, FLOOR+30*STEP, FLOOR+24*STEP
FRONT = [(-17.61, -8.23), (-17.61, -28.42), (-13.09, -34.55),
         (-7.04, -37.82), (16.59, -41.02), (18.57, -33.05),
         (19.92, -21.42), (20.56, -8.36)]
REAR = [(-16.39, 7.43), (23.12, 7.43), (23.47, 22.72),
        (19.01, 25.14), (-14.64, 27.06), (-16.39, 23.23)]


def strip(m, a, b, z, h, color):
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), color)


def point(a, b, t):
    return tuple(x+(y-x)*t for x, y in zip(a, b))


def pane(m, a, b, z, h, color, divisions):
    if color == UNIT:
        # One lit room behind the mullions, even in the far model.
        u, v = point(a, b, .25), point(a, b, .56)
        strip(m, a, u, z, h, BLUE)
        strip(m, u, v, z, h, UNIT)
        strip(m, v, b, z, h, BLUE)
    else:
        strip(m, a, b, z, h, color)
    if m.detail:
        for i in range(1, divisions):
            x, y = point(a, b, i/divisions)
            m.box(x, y, z, .145, .145, h, RIM, top=False, bottom=False)


def glazed(m, side, floor, slot):
    seed = 13*floor+37*slot+side*(11+floor*slot+floor//3)
    return UNIT if (seed*seed+31*floor+side*slot)%71 < 13 else BLUE


def stack(m, s):
    # The SOUTH balcony banks fold about a tall projecting vertical blade.
    # The outermost bays cant slightly on the last eight floors.
    a, b, c = 5.72, 15.03, 23.01
    outline = [(s*a, -6.44), (s*b, -7.03), (s*c, -6.19), (s*c, 6.64),
               (s*17.26, 8.5), (s*a, 7.13)]
    m.prism(outline if s > 0 else outline[::-1], 0, ROOF, SHELL, cap=SOFFIT)
    m.box(s*15.3, 8.75, 0, 4.73, 6.89, ROOF+.68, RIM, top=STONE)
    high = 113.5 if s < 0 else 110.5
    m.box(s*15.34, 1.69, ROOF, 3.11, 20.79, high-ROOF, SUN, top=RIM)
    m.box(s*15.17, -7.38, 0, 1.81, 3.18, high, SUN)
    m.box(s*22.71, 1.24, 0, 1.04, 14.01, ROOF+3.17, RIM)
    m.box(s*15.57, 12.13, 0, 1.12, 1.5, high, SUN)
    if s < 0:
        # The west corner rises one more level past its partner.
        m.box(-20.16, -.12, ROOF, 6.83, 13.1, 3.13, RIM, top=STONE)
        m.box(-22.97, -.12, ROOF, 1.21, 14.46, high-ROOF, RIM)
        m.box(-19.44, -7.01, ROOF, 6.57, .83, 6.75, RIM)
        m.box(-19.4, -7.47, ROOF+.25, 5.65, .16, 2.47, BLUE)
    else:
        m.box(11.45, 1.31, ROOF, 3.56, 7.9, 2.52, BELT, top=SOFFIT)
    for i in range(30):
        z = FLOOR+STEP*i
        for j, (u, v, y, end) in enumerate(((a, 14.22, -6.54, -7.16),
                                            (16.11, 22.99, -7.18, -6.32))):
            p, q = (s*u, y), (s*v, end)
            paint = glazed(m, s, i, j)
            pane(m, p, q, z+.31, 2.26, paint, 4 if not j else 3)
            if m.detail:
                strip(m, p, q, z+2.57, .22, BELT)
            lo, hi = (.08, .79) if not j else (.11, .82)
            if i >= 22:
                lo, hi = (0, .94) if j else (.09, 1)
            if i in (4, 14, 22):
                lo = .17
            pa, pb = point(p, q, lo), point(p, q, hi)
            # Offset glass rails are set back slightly from the edge of each slab.
            depth = (1.16 if j else 1.05) + (.23 if i >= 22 else 0)
            front = [(x, yy-depth) for x, yy in (pa, pb)]
            strip(m, *front, z, .43, SUN)
            if m.detail:
                m.quad((*pa, z), (*pb, z), (*front[1], z), (*front[0], z), SOFFIT)
                m.quad((*pa, z+.3), (*pb, z+.3), (*front[1], z+.3),
                       (*front[0], z+.3), RIM)
                for pq, edge in zip((pa, pb), front):
                    strip(m, pq, edge, z, .31, RIM)
                rail = [(x, yy+.08) for x, yy in front]
                strip(m, *rail, z+.43, .75, RAIL)
                strip(m, *front, z+1.18, .09, RIM)
                for k in (0, .5, 1):
                    x, y0 = point(*rail, k)
                    m.box(x, y0, z+.3, .085, .103, .93, EDGE, top=False, bottom=False)
        # Side strips and the north rows stop on either side of the service core.
        for j, (p, q) in enumerate((((s*23.13, -5.57), (s*23.13, -1.73)),
                                   ((s*23.31, 3.93), (s*23.31, 6.42)),
                                   ((s*6.29, 7.34), (s*12.21, 8.02)),
                                   ((s*17.88, 8.53), (s*21.72, 7.28)),
                                   ((s*13.21, 12.26), (s*14.86, 12.26)))):
            pane(m, p, q, z+.77, 1.57, glazed(m, s, i, j+4), 3)
        if m.detail and i >= 9:
            pane(m, (s*5.6, -4.23), (s*5.6, .75), z+.71, 1.66, SHADE, 3)
    if not m.detail:
        return
    for x, y, w in ((15.08, -9.02, .19), (22.88, -6.31, .25)):
        m.box(s*x, y, FLOOR, w, .12, ROOF-FLOOR, BELT)
    for d in (7.46, 10.23):
        m.box(s*d, 2.6, ROOF, 1.77, 3.88, 1.27, SOFFIT, top=RIM)
    m.box(s*15.34, 1.69, high-.2, 3.27, 21.06, .2, RIM)


def link(m):
    # Opposing shallow concavities in the common lower apartment block.
    front = [(-6.2, -6.51), (-2.46, -5.53), (2.46, -5.53), (6.2, -6.51)]
    back = [(6.2, 7.42), (2.62, 6.51), (-2.62, 6.51), (-6.2, 7.42)]
    ring = front+back
    m.prism(ring, FLOOR, LOW, RIM, cap=STONE, bottom=True)
    for i in range(9):
        for j, path in enumerate((front, back)):
            sign = 2*j-1
            for k in range(3):
                ends = [(x, y+sign*.14) for x, y in path[k:k+2]]
                pane(m, *ends, FLOOR+i*STEP+.46, 2.12, glazed(m, sign, i, k+8), 3)
    for s in (-1, 1):
        m.box(0, s*5.27, LINK-.24, 12.01, .36, 4.23, RIM)
        pane(m, (-5.72, s*5.54), (5.72, s*5.54), LINK+.39, 2.89, DARK, 6)
        strip(m, (.24, s*5.6), (2.49, s*5.6), LINK+.58, 2.41, UNIT)
        m.beam((-5.48, s*5.27, PATIO), (-1.07, s*5.27, FLOOR), .19, RIM, 5)
        m.beam((5.48, s*5.27, PATIO), (1.07, s*5.27, FLOOR), .19, RIM, 5)
    m.box(0, 0, LINK-.23, 11.62, 10.36, 4.21, SOFFIT, top=STONE)
    m.box(0, 1.24, PATIO, 9.8, 3.13, FLOOR-PATIO, DARK)
    m.box(0, -.45, PATIO, 4.07, .31, 3.15, ENTRY)
    if m.detail:
        for x in (-4.32, -1.83, 0, 1.83, 4.32):
            m.box(x, -.65, PATIO, .16, .26, 3.88, EDGE)
        for h in (LOW, LINK+4):
            m.box(0, -5.24, h, 11.56, .15, .77, RAIL)
            m.box(0, -5.24, h+.75, 11.66, .17, .13, RIM)
        for x in (-4.17, 4.17):
            m.light(x, -3.65, PATIO+2.1, 6.8, "ffd597")


def decks(m):
    m.prism(FRONT, 0, PATIO, STONE, cap="d8cfc0")
    m.box(0, -.04, 0, 37.2, 16.82, PATIO, STONE, top="d7cfbf")
    m.prism(REAR, PATIO-.83, PATIO, BELT, cap="b9b4ac", bottom=True)
    # Space the north terrace piers on the tower-core and lobby grid so the
    # east-of-center vehicular entry portal and west egress edge stay clear.
    for x in (-10.5, 1.0, 13.2, 19.2):
        m.box(x, 23.38, 0, .74, 1.21, PATIO-.83, SHELL)
    m.box(1.74, 9.22, 0, 21.46, 3.06, 4.86, SHADE)
    m.box(.16, 10.97, 0, 5.47, .72, 3.79, ENTRY)
    m.box(8.31, -22.94, PATIO, 11.41, 23.7, .12, RIM)
    m.box(8.31, -22.94, PATIO+.12, 10.49, 22.78, .05, water("419ca8"))
    if not m.detail:
        return
    for a, b in zip(FRONT, FRONT[1:]):
        strip(m, a, b, PATIO, .81, RAIL)
        m.beam((*a, PATIO+.84), (*b, PATIO+.84), .072, RIM, 4)
    for x in (-11.8, -4.6):
        for i in range(3):
            y = -13.2-7.97*i
            m.box(x, y, PATIO, 4.74, 3.61, .71, RIM, top="80915b")
            m.column(x, y, PATIO+.71, .17, 1.44, "6f5c4a", 6)
            m.ellipsoid(x, y, PATIO+2.81, 1.94, 1.69, 1.78, "6d9258", 8, 4)
    for i in range(7):
        m.box(16.03, -12.89-3.37*i, PATIO, 2.29, .95, .28, SHELL)
    for x in (-12.7, 10.2, 19.8):
        m.light(x, 18.81, 3.24, 9.12, "ffd29c")


def build(m):
    decks(m)
    for s in (-1, 1):
        stack(m, s)
    link(m)
