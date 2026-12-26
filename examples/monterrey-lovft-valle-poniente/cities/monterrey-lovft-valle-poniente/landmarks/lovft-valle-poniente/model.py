"""Torre LOVFT · red sky room and the sun screens over Valle Poniente."""
from art import glass, glow, lit, metal, silvered, warm, water


PLACE = dict(
    name='Torre LOVFT',
    at=[-100.44145024, 25.65921586],
    angle=-90,
    group='building',
    view=[-10.6, 3.5, 63.6, 18.18, 55, 41],
    detail=85,
    replace=[[[-58.2, -0.54], [-26.42, -3.7], [-20.42, -3.7], [-20.42, -10.18], [-1.23, -10.18],
      [-1.23, -10.96], [20.7, -10.96], [20.7, -2.78], [16.67, 10.78], [-7.51, 10.78],
      [-17.67, 8.67], [-42.86, 8.67], [-43.52, 16.38], [-55.02, 16.38], [-58.2, 8.37]]],
    lot={'ground': [[-59.31, -1.62], [-26.58, -4.92], [-21.57, -4.92], [-21.57, -11.35],
                [-2.52, -11.35], [-2.52, -12.39], [22.82, -12.39], [22.82, -2.36],
                [17.88, 12.07], [-7.86, 12.07], [-17.8, 9.95], [-41.65, 9.95],
                [-42.31, 17.57], [-55.92, 17.57], [-59.31, 8.81]],
     'surface': 'plaza'},
    anchor=[-1.2, -2.7, 131.6],
)


STONE, BOARD, SOFFIT = "d1c7b3", "afaa9e", "8d857a"
DARK, EDGE, RIB = "25252a", "47454a", "39383b"
SILL = metal("908b84")
GREY = glass("252e38")
RAIL = silvered("38444f")
GLAZING = (glass("2b3847"), glass("314051"), glass("212d3a"), glass("334455"))
OCCUPIED = (warm("d4b38c"), warm("baa58c"))
RUBY, FACE = "b80d28", glow("e91d33")
FIRST, STEP = 12.4, 3.88
HEART, ABOVE = FIRST + STEP * 16, FIRST + STEP * 19
ROOF = FIRST + STEP * 29
PLATE = [(-18.6, -7.64), (18.78, -7.64), (18.78, -2.87),
         (14.52, 7.42), (-10.81, 7.42), (-18.6, .28)]
DECK = [(-58.2, -.54), (-26.42, -3.7), (-17.3, -3.7), (-17.3, 8.67),
        (-42.86, 8.67), (-43.52, 16.38), (-55.02, 16.38), (-58.2, 8.37)]


def glass_tint(i, j, side):
    q = (7 * i * i + i * (8 + j) + 4 * j + 13 * side) % 43
    return OCCUPIED[q % 2] if q < 5 else GLAZING[q % 4]


def base(m):
    # A narrow parking wing runs north, with a wider head at its far end.
    m.prism(DECK, 0, 5.97, "918b81", "c5b9a6")
    for n, w in enumerate(m.walls(DECK)):
        if n == 2:
            continue
        size = w.length
        for z in (.21, 3.14):
            w.panel(size / 2, z, size - .22, 2.06, DARK, .086)
            w.panel(size / 2, z + 1.91, size - .19, .16, STONE, .14)
        if m.detail:
            count = max(1, round(size / 5.2))
            for j in range(count):
                w.box((j + .5) * size / count, .1, .4, .28, 5.79, BOARD, .13)
        w.box(size / 2, 5.93, size, .19, .81, STONE)
    # Long pool, recessed apron and plant at the far end, off the parking ramp.
    m.box(-36.1, 3.86, 5.97, 16.33, 5.42, .15, "e2dacf")
    m.box(-36.1, 3.86, 6.12, 15.5, 4.73, .08, water("439eaf"))
    m.box(-49.83, 11.37, 5.97, 8.25, 6.32, 1.66, SOFFIT, top=BOARD)
    if m.detail:
        for x in (-50.97, -48.16):
            m.column(x, 11.5, 7.63, .84, .3, EDGE, 8, cap="575b60")
        for j in range(6):
            m.box(-43.3 + j * 2.74, -.26, 5.97, 1.04, 1.87, .26, STONE)
            m.box(-43.3 + j * 2.74, -1.12, 6.15, 1.04, .38, .32, BOARD)
        for x in (-50.9, -47.2):
            m.column(x, 3.54, 5.97, .084, 2.23, EDGE, 5)
            m.column(x, 3.54, 8.2, 1.55, .42, STONE, 7, upper=.28)

    # Glazed, recessed entrance, slot lights and the two darker levels above.
    m.prism(PLATE, 0, FIRST, GREY, STONE)
    for n, w in enumerate(m.walls(PLATE)):
        size = w.length
        count = max(1, round(size / 3.49))
        bay = size / count
        for j in range(count):
            s = (j + .5) * bay
            w.panel(s, .23, bay - .21, 3.86, warm("d5a16e") if (n + j) % 4 == 1 else GLAZING[0], .09)
            if m.detail:
                w.panel(s, .19, .093, 3.94, SILL, .16)
                w.panel(s, 4.74, bay - .16, FIRST - 4.97, GLAZING[(n + j) % 3], .12)
                w.panel(s, 8.43, bay - .15, .14, RIB, .21)
        w.box(size / 2, 4.22, size, .69, .35, EDGE, .26)
    for x in (-16.46, -8.23, 0, 8.23, 16.46):
        m.box(x, -7.13, 0, .5, 1.38, FIRST, RIB)
    m.box(5.06, -8.28, .018, 6.4, 1.27, 4.04, "393434")
    m.box(5.06, -9.68, 4.07, 8.35, 4.66, .31, SILL)
    for j in (-1, 1):
        m.box(5.06 + j * 1.41, -8.96, .06, 2.7, .2, 3.46, warm("dcb283"))
        if m.detail:
            m.box(5.06 + j * 1.41, -9.1, .1, .09, .22, 3.5, RIB)
            m.box(5.06 + j * 3.96, -11.46, 0, .2, .21, 4.07, EDGE)
    m.light(5.06, -10.78, 3.51, 6.33, "ffcb90")
    m.light(-36.1, 3.86, 6.47, 6.72, "56a9d1")


def gallery(m, a, b, depth, side):
    w = m.wall(a, b)
    size = w.length
    bay = size / 4
    t = .25 if side == 0 else .36
    for j in range(5):
        # Deep concrete fins on the east. Slender divisions on the sunset face.
        s = bay * j
        if j == 3:
            w.box(s, FIRST, t, depth, HEART - FIRST, STONE, depth / 2)
            w.box(s, ABOVE, t, depth, ROOF - ABOVE, STONE, depth / 2)
        else:
            w.box(s, FIRST, t, depth, ROOF - FIRST, STONE, depth / 2)
    for i in range(29):
        z = FIRST + STEP * i
        cut = 16 <= i <= 18
        if not m.detail and i % 2 and not cut:
            continue
        n = 2 if cut else 4
        span = n * bay
        h = STEP * (1 if m.detail or i == 28 or cut else 2)
        if m.detail:
            w.box(span / 2, z, span - .11, depth + .03, .24, BOARD,
                  depth / 2 - .04, top=SOFFIT)
            w.panel(span / 2, z + .06, span - .08, .16, STONE, depth + .04)
        else:
            w.panel(span / 2, z, span - .1, .55, BOARD, depth - .04)
        for j in range(n):
            s = (j + .5) * bay
            color = glass_tint(i, j, side)
            w.panel(s, z + .27, bay - .28, h - .42, color, .08)
            if m.detail:
                w.panel(s, z + .28, bay - .35, 1, RAIL, depth - .16)
                w.panel(s, z + 1.28, bay - .29, .087, SILL, depth - .13)
                for k in (-1, 0, 1):
                    w.panel(s + k * bay * .25, z + .27, .083, h - .36, RIB, .16)


def ends(m):
    # Nearly black piers at the narrow ends sit proud of the shaded glass slots.
    for x in (-19.23, 19.43):
        m.box(x, -6.54, 4.42, 2.26, 7.58, ROOF - 4.42, DARK, top=EDGE)
        m.light(x, -10.67, 5.1, 8, "ffdcac")
    for side in (2, 4):
        w = m.walls(PLATE)[side]
        length = w.length
        out = 1.29 if side == 2 else 1.06
        w.box(length * .92, 4.32, length * .16, 1.9, ROOF - 4.32, DARK, .59)
        for j in range(0, 29, 1 if m.detail else 2):
            z = FIRST + STEP * j
            if side == 2 and j == 16:
                continue
            w.panel(length / 2, z + .22, length * .81, STEP - .4, glass_tint(j, side, 1), .19)
            if m.detail:
                w.box(length / 2, z, length, out + .12, .25, STONE, out * .45)
                w.panel(length / 2, z + .27, length * .86, 1.07, RAIL, out - .12)
                w.panel(length / 2, z + 1.33, length * .88, .1, SILL, out)
            else:
                w.panel(length / 2, z, length - .23, .52, STONE, out)


def heart(m):
    # A triple-height red frame on the west and a solid red return on the east.
    gap = ABOVE - HEART
    w = m.wall((-.22, -7.64), (17.49, -7.64))
    half = w.length / 2
    for z in (HEART - .08, ABOVE - .28):
        w.box(half, z, w.length, 4.41, .47, FACE, 2.2)
    for s in (.21, w.length - .21):
        w.box(s, HEART + .28, .52, 4.41, gap - .47, FACE, 2.2)
    w.panel(half, HEART + .38, w.length - .46, gap - .68, RUBY, .27)
    for j in range(2):
        w.box(half + 3.77, HEART + 3.56 * j + 1.35, 8.46, 1.55, 3.21,
              warm("bc8771") if not j else GREY, .89)
        w.box(half + 3.77, HEART + 3.56 * j + 4.49, 8.58, 1.65, .34, BOARD, 1)
    w.panel(half, HEART + .4, w.length - .84, 1.15, silvered("999997"), 4.15)
    w.panel(half, HEART + 1.55, w.length - .84, .14, FACE, 4.19)
    w.box(half, ABOVE - .57, w.length - .98, .11, .15, lit("ff735b"), 3.97)
    if m.detail:
        for i in range(5):
            w.panel(half + (i - 2) * 3.35, HEART + .34, .12, 1.2, RIB, 4.22)
    m.light(.92, -10.41, ABOVE - 1.3, 9.7, "ff442e")

    m.box(-4.88, 9.07, HEART, 13.36, 3.46, gap, RUBY)
    m.box(-4.88, 10.86, HEART + .06, 13.42, .31, gap - .12, FACE)
    # Glazed single-storey overlook projecting from the end of the deep window slot.
    w = m.walls(PLATE)[2]
    s = w.length / 2 - .5
    w.box(s, HEART, w.length + 2.5, 3.12, 3.89, RUBY, 1.26)
    w.panel(s, HEART + .43, w.length + 2, 3.06, GREY, 2.9)
    for z in (HEART, HEART + 3.43):
        w.box(s, z, w.length + 2.92, 3.45, .49, FACE, 1.37)
    for i in range(6):
        w.panel(s + (i - 2.5) * 2.12, HEART + 2.86, .51, .17, lit("ffce95"), 2.99)


def crown(m):
    # A thin floating roof plate on a row of blades. The terrace remains open.
    m.prism([(-18.85, -9.85), (19.72, -9.85), (16.12, 8.92),
             (-10.61, 8.92), (-18.85, .76)], ROOF - .21, ROOF + .23, SILL, BOARD)
    m.box(-.12, -6.23, 130.89, 42.34, 9.51, .71, SOFFIT, top=BOARD)
    for x in (-17.57, -8.78, 0, 8.78, 17.57):
        m.box(x, -5.38, ROOF + .23, .59, 5.98, 130.66 - ROOF, EDGE)
    m.box(.47, .69, ROOF + .23, 15.8, 5.62, 3.29, EDGE, top=SOFFIT)
    m.box(.64, .69, ROOF + 3.52, 9.41, 3.07, .79, BOARD)
    if m.detail:
        for x in (-11.72, 10.65, 12.85):
            m.column(x, .29, ROOF + .23, .84, .71, BOARD, 8, cap=EDGE)
        for x in (-20.61, 20.16):
            m.box(x, -9.9, 131.25, .27, .27, .35, lit("fd715e"))


def build(m):
    base(m)
    m.prism(PLATE, FIRST, ROOF, GREY, SOFFIT)
    gallery(m, (-17.73, -7.64), (17.73, -7.64), 2.57, 0)
    gallery(m, (14.28, 7.42), (-10.59, 7.42), 3.22, 1)
    ends(m)
    heart(m)
    crown(m)
