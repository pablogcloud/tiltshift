"""Auditorio San Pedro · San Pedro Garza García, Nuevo León."""
from art import clear_glass, lit, metal, pavers, rectangle, warm


PLACE = dict(
    name='Auditorio San Pedro',
    at=[-100.38229474, 25.66668158],
    angle=-26.565,
    group='building',
    view=[2.26, -4.64, 6.84, 19.45, 61, 18],
    detail=113,
    replace=[[[-21.5, -21.5], [-14.5, -21.5], [-14.5, -19.05], [19.05, -19.05], [19.05, 6.5],
      [21.5, 6.5], [21.5, 21.5], [-21.5, 21.5]]],
    lot={'ground': [[-23, -35], [18, -35], [28, -30], [33, -24], [33, 11], [29, 17], [23, 18],
                [23, 23], [-23, 23]],
     'surface': 'plaza'},
)


# The diagonal fall is in the inclined roof.
PLAIN = "ada192"
PANELS = ("b2a595", "b5a99a", "afa393", "b8ab9d", "b1a698")
DARK = "887d73"
CREAM = "e7e1d3"
LINER = "d3cbbb"
BASE = "655c53"
FRAME = metal("3e4446")
STEEL = metal("9aa6aa")
SHADE = "30373a"
GLASS = clear_glass("375157")
PATIO = pavers("d4bba4")
GRASS = "809a54"
LAMP = lit("ffc982")


def level(x, y):
    return 19.35 - .144*x + .145*y


def casing(m):
    # Large rendered panels hang below the inclined slab. Keep the panel
    # divisions horizontal and let the final course meet the angled coping.
    plan = rectangle(0, 0, 43, 43)
    corner = [(*p, level(*p)) for p in plan]
    m.quad(*corner, "d7d6cd")
    m.cap(plan, 4.2, BASE)
    for j, w in enumerate(m.walls(plan)):
        def panel(a, b, low, hi, tint, off=0):
            m.quad(w.pt(a, low(a), off), w.pt(b, low(b), off),
                   w.pt(b, hi(b), off), w.pt(a, hi(a), off), tint)

        def top(s):
            return level(*w.xy(s))

        panel(0, 43, lambda s: 4.2, top, PLAIN)
        panel(0, 43, lambda s: 4.2, lambda s: 4.4, DARK, .03)
        panel(0, 43, lambda s: top(s)-.15, top, LINER, .036)
        if m.detail:
            for i in range(14):
                a, b = 43*i/14+.022, 43*(i+1)/14-.022
                for k in range(5):
                    z = 4.43 + k*3.73
                    if z+1.59 > min(top(a), top(b)):
                        break
                    last = k == 4 or z+5.32 > min(top(a), top(b))
                    paint = PANELS[(i*7+k*13+j*3+(i*k)%7) % len(PANELS)]
                    panel(a, b, lambda s: z,
                          (lambda s: top(s)-.19) if last else (lambda s: z+3.69),
                          paint, .029)
                    if last:
                        break
    if m.detail:
        # Two transverse joints cross the long roof seams.
        for i in range(-13, 14):
            x = 1.55*i
            m.wire((x, -21.36, level(x, -21.36)+.03),
                   (x, 21.36, level(x, 21.36)+.03), .025, "b9b8af")
        for y in (-10.8, 7.4):
            m.beam((-21.4, y, level(-21.4, y)+.04),
                   (21.4, y, level(21.4, y)+.04), .054, "c5c3b7", 4)
    # Plain backing panel only, without the arms or lettering.
    m.box(-11.7, -21.62, 9.21, 3.44, .22, 3.83, DARK)
    m.box(-11.7, -21.76, 9.32, 3.23, .079, 3.61, metal("a4a89b"))
    for x in (-16, -4, 9, 19):
        z = level(x, -21)
        m.box(x, -21, z-.14, .24, .3, .41, FRAME)
        m.box(x, -21.1, z+.19, .47, .34, .26, FRAME)
        if m.detail:
            m.box(x, -21.28, z+.23, .39, .025, .17, LAMP)
        m.light(x, -22.15, z-1.75, 10.05, "ffcf96")


def lobby(m):
    m.prism(PLACE["replace"][0], 0, 4.2, PLAIN, cap=False)
    # The projecting side and front faces share a dark, recessed foyer.
    for w, bays in ((m.wall((-14.5, -19.05), (19.05, -19.05)), 8),
                    (m.wall((19.05, -19.05), (19.05, 6.5)), 6)):
        span = w.length/bays
        w.panel(w.length/2, .12, w.length, 4.05, SHADE)
        w.box(w.length/2, 3.82, w.length, .23, .35, FRAME, .13)
        for i in range(bays):
            s = (i+.5)*span
            w.panel(s, .18, span-.16, 3.43, GLASS, .061)
            if i % 3 == 1:
                w.panel(s, 2.68, span-.24, .84, warm("b09f82"), .104)
            if m.detail:
                w.box(s, 2.54, span, .13, .1, FRAME, .133)
                w.box(s, .13, .088, .12, 3.6, FRAME, .124)
                if i in (1, 3, 4):
                    for sign in (-1, 1):
                        w.box(s+sign*1.21, .14, .092, .09, 2.43, STEEL, .129)
                        w.box(s+sign*.15, .91, .038, .08, .67, LINER, .213)
            w.box(i*span, 0, .4, .49, 4.2, LINER, 1.91)
            if i % 2:
                w.box(s, 4.07, 1.13, .18, .1, LAMP, 1.1)
                m.light(*w.pt(s, 3.57, 1.25), 6.8, "ffbc79")
    m.box(20.96, -20.96, 0, .51, .51, 4.2, LINER)
    m.box(20.96, 6.43, 0, .47, .55, 4.2, LINER)
    # The large loading opening serves the high, backstage end.
    back = m.wall((21.5, 21.5), (-21.5, 21.5))
    back.panel(29, 0, 7.36, 3.77, BASE)
    back.panel(29, .08, 7, 3.5, STEEL, .071)
    back.box(29, 3.65, 7.57, .82, .21, LINER, .34)
    if m.detail:
        for i in range(1, 16):
            back.panel(29, .08+i*.216, 7, .024, FRAME, .106)
        m.light(*back.pt(29, 3.49, 1), 5.2, "ffc27a")
    for w in (back, m.wall((-21.5, 21.5), (-21.5, -21.5))):
        for s in (7, 19):
            w.panel(s, .029, 2.4, 3.05, BASE)
            w.panel(s, .05, 2.2, 2.87, DARK, .073)
            w.box(s, 3.1, 2.64, .64, .15, LINER, .31)
            if m.detail:
                w.panel(s, .05, .049, 2.87, FRAME, .11)
                w.panel(s, 1.11, 1.65, .063, STEEL, .11)
                w.panel(s, 2.96, .46, .074, LAMP, .082)
                m.light(*w.pt(s, 2.89, .85), 4.43, "ffce93")


def court(m):
    # Street level is compressed into the banks and the stair head. Leave
    # the sides of the court open to the flat ground at the entrance datum.
    walk = [(-17, -29), (17, -29), (27, -23), (27, 8), (21.5, 8),
            (21.5, 6.5), (19.05, 6.5), (19.05, -19.05),
            (-14.5, -19.05), (-14.5, -21.5), (-17, -21.5)]
    m.prism(walk, 0, .105, LINER, cap=PATIO)
    m.box(-4, -31.2, 0, 20, 1.66, 1.27, CREAM, top="d8c2a6", bottom=False)
    for sign in (-1, 1):
        for i in range(7):
            m.box(-4, -31.2+sign*(.99+i*.336), 0, 20, .336, 1.15-i*.154,
                  LINER, top="d3c1a9", bottom=False)
        x = -4+sign*10.24
        m.box(x, -31.2, 0, .48, 5.9, 1.74, CREAM, bottom=False)
        w = m.wall((x+.24, -28.25), (x-.24, -28.25))
        for side in (-1, 1):
            a = side*.24+.24
            m.quad(w.pt(a, 0), w.pt(a, 1.74),
                   w.pt(a, .64, 4.32), w.pt(a, 0, 4.32), CREAM)
        m.quad(w.pt(0, 1.74), w.pt(.48, 1.74), w.pt(.48, .64, 4.32),
               w.pt(0, .64, 4.32), "f2eee4")
        m.quad(w.pt(0, 0, 4.32), w.pt(.48, 0, 4.32),
               w.pt(.48, .64, 4.32), w.pt(0, .64, 4.32), CREAM)
        if m.detail:
            for u in (-1, 1):
                for k in (0, 4, 7):
                    m.box(-4+sign*3.8, -31.2+u*(.88+k*.32), 1.17-k*.146,
                          .057, .057, .91, STEEL)
                m.beam((-4+sign*3.8, -31.2+u*.88, 2.08),
                       (-4+sign*3.8, -31.2+u*3.18, 1.03), .059, STEEL)
    if m.detail:
        for x in (-7.8, -.2):
            m.beam((x, -32.1, 2.08), (x, -30.3, 2.08), .059, STEEL)
    beds = [[(-20.7, -29.1), (-14.62, -29.1), (-14.62, -23.8), (-20.7, -22.1)],
            [(6.63, -31), (17.5, -31), (21, -28.1), (12, -25), (6.63, -25)],
            [(27.4, -22), (31.5, -22), (31.5, -12.1), (27.4, -12.1)],
            [(27.4, 1), (31.5, 1), (31.5, 10.5), (27.4, 12.2)]]
    for ring in beds:
        m.prism(ring, 0, 1.09, CREAM, cap=GRASS)
        for w in m.walls(ring):
            w.box(w.length/2, 1.05, w.length+.1, .26, .18, LINER)
    for x, y in ((-16.8, -27.1), (12, -28), (29, -16.3), (29.2, 6)):
        m.box(x, y, 1.09, .106, .106, 3.09, FRAME)
        m.box(x, y, 4.16, .48, .35, .14, FRAME)
        m.light(x, y, 4.14, 7, "ffcc8b", bulb=True)


def service(m):
    # Low staff bridge beside the recessed corner.
    y = -3.8
    wall = m.wall((21.5, -21.5), (21.5, 21.5))
    wall.panel(y+21.5, 4.23, 1.93, 2.64, SHADE)
    wall.panel(y+21.5, 4.28, 1.73, 2.46, STEEL, .072)
    m.box(26, y, 4.05, 9.14, 1.92, .22, STEEL)
    for v in (y-.9, y+.9):
        for z in (4.24, 5.42):
            m.box(26, v, z, 9.21, .121, .093, STEEL)
        for i in range(8):
            x = 21.5+i*1.125
            lo, hi = (4.23, 5.47) if i%2 else (5.47, 4.23)
            m.beam((x, v, lo), (x+1.125, v, hi), .089, STEEL, 4)
    for x in (29, 30.3):
        m.box(x, y, 0, .24, 1.86, 4.05, LINER, bottom=False)
    m.box(30, y, 4.03, 1.64, 1.92, .2, LINER)
    for i in range(23):
        m.box(30, y-1.08-i*.26, 3.96-i*.176, 1.54, .277, .19, STEEL)
    for x in (29.25, 30.75):
        m.beam((x, y-1.01, 4.1), (x, y-6.92, .16), .151, FRAME, 4)
        m.beam((x, y-1, 5.35), (x, y-7.03, 1.2), .067, STEEL, 4)
        if m.detail:
            for i in range(6):
                m.box(x, y-1-i*1.14, 4.01-i*.78, .065, .065, 1.29, STEEL)


def build(m):
    casing(m)
    lobby(m)
    court(m)
    service(m)
