"""Torre Sofía · San Pedro Garza García, Nuevo León."""
from math import pi, sin
from art import curtain, glass, metal, scale, silvered, warm


PLACE = dict(
    name='Torre Sofía',
    at=[-100.353398, 25.6479888],
    angle=88.4,
    group='building',
    view=[3.26, 9.99, 80.84, 17.94, 59, -65],
    detail=87,
    replace=[[[-28, -13], [-25, -16], [25, -17], [28, -13], [28, 15], [22, 18], [24, 42], [-28, 42],
      [-32, 35], [-31, 30], [-28, 17]]],
    lot={'ground': [[-25.46, -17.09], [25.54, -18.11], [29.1, -13.37], [29.1, 15.68],
                [23.16, 18.65], [25.2, 43.1], [-28.64, 43.1], [-33.16, 35.19],
                [-32.08, 29.77], [-29.1, 16.87], [-29.1, -13.46]],
     'surface': 'plaza'},
)


IVORY = "f0ece1"
RAIL = silvered("94afbf")
LINER = "c5bca9"
FRAME = metal("d9d6c8")


def outline(detail, ledge=0):
    # Paired waves turn the corners independently, with a deep joint between suites.
    half = []
    stations = (0, .115, .23, .34, .47, .53, .66, .77, .885) if detail else (0, .23, .47, .53, .77)
    for t in stations:
        x = (2*t-1) * (24.7+1.7*ledge)
        y = -12.22 - 1.45*sin(2*pi*t) - ledge*(1.56 + .58*sin(2*pi*t))
        half.append((x, y))
        if t == .47:
            half += [(x, y+2.55+1.1*ledge), (-x, y+2.55+1.1*ledge)]
    for t in ((0, .14, .26, .39, .5, .61, .74, .86) if detail else (0, .25, .75)):
        half.append((24.7 + 1.1*sin(2*pi*t) + ledge*(1.7-.63*sin(2*pi*t)), (2*t-1)*(12.22+1.56*ledge)))
    return half + [(-x, -y) for x, y in half]


def balcony(m, shell, edge, z):
    # A tapered soffit ends in a thin, pale fascia below each glass guard.
    m.sides(shell, z-.44, edge, z-.19, LINER)
    m.sides(edge, z-.19, edge, z+.12, IVORY)
    if m.detail:
        m.sides(edge, z+.12, shell, z+.15, "d8d8cc")
        m.sides(edge, z+.12, edge, z+.88, RAIL)


def crown(m):
    # Glass screens follow the wave in plan, above a smaller inset service enclosure.
    rim = outline(m.detail, .23)
    m.prism(rim, 151.8, 158, silvered("779bb3"), "b8c3c4")
    for wall in m.walls(rim):
        if m.detail:
            n = max(1, round(wall.length/1.72))
            wall.row(n, 151.85, 6.11, .105, FRAME, out=.08)
            for z in (153.4, 155, 156.6):
                wall.panel(wall.length/2, z, wall.length, .085, "a9b8c2", .085)
        wall.panel(wall.length/2, 157.76, wall.length, .23, FRAME, .064)
    if m.detail:
        # Recessed top service well, one bank of screened fans and the lift return.
        m.box(0, 0, 157.97, 30, 14, .07, "82919a")
        m.box(6.8, 0, 158.04, 13, 10, .29, "8d9596", top="c1c7c5")
        for x in (-12, -7.6, -3.2):
            for y in (-3.04, 3.04):
                m.column(x, y, 158.04, 1.77, .22, "c4cdc9", 10, cap="5e6b71")


def terrace(m):
    deck = [(-27.5, 8), (21.9, 8), (23.42, 41.7), (-27.7, 41.7), (-31.28, 34.5)]
    m.prism(deck, 0, 9.25, "d9cdb8", "b4b4a3")
    for wall in m.walls(deck)[1:]:
        n = max(1, round(wall.length/6.15))
        for z in (.5, 4.2):
            wall.row(n, z, 3.05, wall.length/n*.77, "515454", margin=.48, out=.11)
        if m.detail:
            wall.panel(wall.length/2, 7.7, wall.length, .17, "a99883", .09)
    m.box(-4.2, 41.86, 0, 8.6, .42, 10.25, "ddd2bd")
    m.box(-3.4, 27, 9.25, 37, 22, .16, "d4cebd")
    beds = [[(-26.7, 15.8), (-14.9, 14.7), (-4.2, 23), (-3.1, 34), (-9.7, 39.4), (-26.9, 39.4), (-29.1, 32.6)],
            [(2.5, 37), (8.1, 34.2), (17.3, 30), (21.9, 27.5), (22.3, 40), (2.9, 40)]]
    for plot in beds:
        m.prism(plot, 9.31, 9.62, "c4b696", "789660")
    for x, y, h in ((-24, 32, 4.1), (-16, 34, 4.6), (-11, 28, 3.8), (3.8, 36.6, 5.1), (20, 36, 4.5), (-23, 19, 4.3)):
        m.tree(x, y, 9.62, h)
    m.box(13, 17, 9.25, 6.4, 7.3, 3.66, "bab092")
    m.box(10.5, 24, 12.65, 17, 12, .55, IVORY)
    for x in (3.2, 17.8):
        m.column(x, 28.6, 9.25, .28, 3.55, "bcad93", 6)
    if m.detail:
        for x in (1.9, 5.1, 15.4, 18.9):
            m.light(x, 27.1, 11.2, 5.8, "ffd59c")
        for i in range(10):
            m.box(2.66+1.73*i, 25.2, 13.19, .135, 9.2, .15, "d8cdb7")


def build(m):
    terrace(m)
    shell, edge = outline(m.detail), outline(m.detail, 1)
    lobby = scale(shell, .86)
    m.prism(lobby, 0, 9.6, glass("50727c"), False)
    m.prism(shell, 9.5, 151.85, curtain("577c9d"), False, bottom=True)
    for wall in m.walls(lobby):
        if m.detail:
            wall.row(max(1, round(wall.length/1.74)), 0, 9.4, .14, FRAME, out=.11)
        wall.panel(wall.length/2, 4, wall.length, .24, FRAME)
    # Separate street lobby and garden entry. The canopies leave an open approach below.
    m.box(8.3, -10.9, 0, 15.2, 2.8, 7.85, warm("889997"))
    m.box(-8.8, 12.5, 9.3, 16.5, 5.6, 4.6, glass("729091"))
    m.box(-9.43, 15.2, 13.82, 19.9, 7.5, .44, IVORY)
    hood = [(-4.72, -15.82), (1, -14.72), (6.72, -14.26), (11.22, -14.6),
            (16.34, -15.5), (21, -16.32), (22.2, -9.5), (-4.6, -9.25)]
    m.prism(hood, 7.7, 8.27, IVORY, bottom=True)
    for x in (-15.9, -6.72, 3.1, 15.12):
        m.column(x, -12.34, 0, .45, 9.52, FRAME, 8)
    for x in (2.4, 8.3, 14.2):
        m.light(x, -13.4, 4.84, 7.6, "ffc98f")
    if m.detail:
        for i in range(9):
            m.box(1.2+1.77*i, -12.37, 0, .13, .16, 7.7, "89765b")
        m.box(8.1, -12.45, 3.05, 14.95, .58, .23, FRAME)
    for wall in m.walls(shell):
        if m.detail:
            wall.row(max(1, round(wall.length/2.25)), 9.6, 142.1, .1, "a1b0b5", out=.07)
        wall.panel(wall.length/2, 49.57, wall.length, 4.7, glass("648599"), .13)
    for i in range(12):
        balcony(m, shell, edge, 9.5+i*3.62)
    for i in range(28):
        balcony(m, shell, edge, 54.6+i*3.6)
    crown(m)
