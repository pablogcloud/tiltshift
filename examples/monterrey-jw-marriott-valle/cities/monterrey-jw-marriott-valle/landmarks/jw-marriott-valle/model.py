"""JW Marriott Hotel Monterrey Valle · pool court and bronze ribbons on Avenida del Roble."""
from art import glass, lit, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='JW Marriott Hotel Monterrey Valle',
    at=[-100.35543235, 25.64969345],
    angle=0.6,
    group='building',
    view=[-3.17, -11.52, 15.08, 18.69, 56, 146],
    detail=84,
    replace=[[[-28.6, -63.8], [20.85, -63.8], [20.85, -12.5], [26.8, -12.5], [26.8, 20.8],
      [-30.4, 20.8], [-30.4, -11.94]]],
    lot={'ground': [[-33.35, -65.4], [24.21, -65.4], [24.21, -14.03], [30.95, -14.03],
                [30.95, 22.5], [-33.5, 22.5], [-33.5, -12]],
     'surface': 'plaza'},
    anchor=[0, 0, 51.7],
)


COURT = 20.24
SHORT = 38.64
TALL = 49.68
STEEL = metal("737675")
BRONZE = metal("958370")
INSET = glass("1a2830")
SLATE = "373b3e"


def loggia(m):
    foot = PLACE["replace"][0]
    # The ballroom and its sunshade overhang the upper arrivals on Roble.
    m.prism(foot, 0, 5.42, "897969", "999689")
    for k, wall in enumerate(m.walls(foot)):
        n = wall.length
        if n < 7:
            continue
        if k == 4:
            wall.panel(n * .22, .13, n * .38, 5.1, "aa9c85")
            wall.panel(n * .23, .1, n * .36, 1.26, "a99983", .14)
            if m.detail:
                for i in range(3):
                    wall.panel(n * .23, .35 + i * .36, n * .36, .07, "776e60", .22)
                wall.box(n * .23, 1.32, n * .36, .41, .14, "544c41", .18)
                m.light(*wall.pt(n * .23, 1.51, .4), 8.23, "ffd395")
            wall.panel(n * .48, .08, n * .16, 5.32, INSET)
            wall.panel(n * .48, .14, 5.94, 4.25, warm("ba9a70"), .13)
            wall.box(n * .48, 4.23, 10.2, 1.52, .32, "393c39", .72)
            for dx in (-3.41, -1.39, 1.39, 3.41):
                wall.panel(n * .48 + dx, .08, .16, 4.22, BRONZE, .24)
            m.light(*wall.pt(n * .48, 4.14, .97), 9.15, "ffc576")
            start, stop = .575 * n, n
        elif k in (0, 1, 3):
            wall.panel(n * .5, .42, n - 1.09, 4.44, SLATE)
            if k == 1:
                wall.panel(n * .77, .08, 9.74, 4.72, "1f2227", .2)
                wall.box(n * .77, 4.91, 11.07, 1.42, .32, STEEL, .62)
            if m.detail:
                wall.row(round(n / 1.35), .5, 4.37, .14, "676565", out=.16)
            continue
        else:
            start, stop = .2, n - .2
        bays = max(1, round((stop - start) / 3.27))
        pitch = (stop - start) / bays
        for b in range(bays):
            s = start + pitch * (b + .5)
            wall.panel(s, .19, pitch - .13, 4.8,
                       warm("b2a387") if (b + k) % 4 else glass("547179"), .12)
            if m.detail:
                wall.panel(s, .22, .11, 4.74, STEEL, .18)
                wall.panel(s, 3.83, pitch, .13, STEEL, .2)
        if k == 4:
            m.light(*wall.pt(n * .78, 3.79, .91), 8, "ffbf7d")
    m.prism(foot, 5.19, 5.59, "635c54")
    back = [(-29.4, -62.2), (20.85, -62.2), (20.85, -13.2),
            (24.2, -13.2), (24.2, 11.8), (-25.8, 11.8), (-29.4, -11.6)]
    m.prism(back, 5.59, 9.78, INSET, "464546")
    m.box(-19.2, 14.22, 5.65, 17.7, 5.76, 3.91, glass("5d5856"))
    m.box(-19.24, 15.94, 9.38, 19.8, 8.43, .24, "6b6054")
    for x in (-28.3, -24, -17, -10):
        m.column(x, 19.71, 5.59, .095, 3.89, STEEL, 5)
        m.light(x, 19.54, 8.72, 5.28, "ffc17a")
    if m.detail:
        for i in range(15):
            m.box(-28.86 + i * 1.373, 16.18, 9.62, .17, 8.68, .12, BRONZE)
        for i in range(7):
            m.box(-27.72 + i * 2.63, 20, 5.52, 2.49, .62, .75, "897660", top="506c47")
        for z, width in ((5.7, 18.6), (7.8, 17.5)):
            m.box(-19.12, 17.11, z, width, .11, .14, BRONZE)
        for x in (-8.52, 1.27, 9.3, 18.6):
            m.box(x, 15.27, 5.52, .74, 1.16, 4.35, "74706b")
    support = [(-31.5, -61.8), (22.2, -61.8), (22.2, -10.5),
               (29, -10.5), (29, 18.6), (-31.5, 18.6)]
    m.prism(support, 9.69, COURT, glass("4e6771"), "c2b5a1", bottom=True)
    for k, wall in enumerate(m.walls(support)):
        n = wall.length
        wall.panel(n / 2, 9.69, n, .55, STEEL, .08)
        wall.panel(n / 2, 16.2, n, .45, SLATE, .1)
        wall.panel(n / 2, COURT - .38, n, .38, STEEL, .1)
        if k in (2, 3, 4):
            wall.box(n * .5, 15.96, n, 1.22, .29, STEEL, .52)
            for i in range(max(1, round(n / 4.98))):
                s = (i + .5) * n / round(n / 4.98)
                if (i + k) % 4 != 1:
                    wall.panel(s, 10.32, n / round(n / 4.98) - .17, 5.6,
                               warm("9e9181") if k == 4 else silvered("6c8081"), .12)
        else:
            wall.panel(.5 * n, 10.33, n, 5.51, "3e4142", .05)
        if m.detail:
            count = max(1, round(n / 1.42))
            for i in range(count):
                s = (i + .5) * n / count
                wall.panel(s, 9.9, .16 if k == 4 else .37, 10.08, SLATE, .27)
                if k in (2, 3, 4):
                    wall.box(s, 16.37, .13, .39, 3.69, STEEL, .27)
                    wall.box(s, 15.81, .09, 1.56, .15, "9c988e", .52)
        else:
            wall.row(max(1, round(n / 2.15)), 10.06, 9.79, .35, SLATE, out=.25)
    m.box(-.91, 14.6, COURT, 57.57, 7.17, .18, "777770", top="726f6a")
    for x in (-31.17, 21.94):
        m.box(x, -35.34, COURT, .27, 51.21, 1.05, STEEL, bottom=False)
    m.box(-4.6, -61.42, COURT, 53.12, .28, 1.05, STEEL, bottom=False)
    m.box(-1.24, 18.39, COURT, 60.2, .21, .56, STEEL, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(20.84, -57.52 + i * 3.72, .03, .5, .48, 9.76, SLATE, bottom=False)
        for x in (-10, 3.64, 12.18):
            m.box(x, -63.88, .08, 5.38, .16, 3.62, "303335", bottom=False)
            m.box(x, -63.88, 3.7, 6.27, 1.38, .27, STEEL)
            m.light(x, -64.19, 3.57, 5.23, "ffe2b1")


def gallery(m, wall, z, levels, bays, edge=0):
    n = wall.length
    pitch = n / bays
    # Bronze rails run the full length of the street side and return on the ends.
    for j in range(levels):
        h = z + j * 3.68
        if edge:
            wall.panel(n * .5, h - .02, n, .29, STEEL, .53)
            if edge == 1:
                center, width = n * .5, n
            elif edge == 2:
                width = 4.6 if j < 5 else 11.62
                center = n - width * .5
            else:
                width = 2.31
                center = .5 * width
            wall.panel(center, h + .09, width, .158, lit("e7a35a"), .61)
        else:
            wall.panel(n / 2, h, n, .19, "87857b", .52)
        for i in range(bays):
            s = (i + .5) * pitch
            seed = (i * 51 + j * 17 + i * j * 13 + edge * 55) % 103
            if seed < 12:
                color = warm("a39789" if seed < 5 else "8d7e6c")
            elif seed < 46:
                color = silvered("52646a")
            else:
                color = glass("283944")
            if m.detail or seed < 46:
                wall.panel(s, h + .36, pitch * .624, 3.16, color, .04)
            if m.detail and 16 <= seed < 63:
                wall.panel(s + pitch * .232, h + .43, pitch * .137,
                           2.99, "778486", .12)
            if m.detail and i % 3 == 1:
                wall.panel(s - pitch * .04, h + .23, .085, 3.42, SLATE, .16)
    for b in range(bays):
        if m.detail:
            for frac in (.09, .19, .81, .91):
                s = (b + frac) * pitch
                wall.box(s, z, .088, .43, levels * 3.68, "434548", .246)
        else:
            wall.panel(pitch * b, z, .32, levels * 3.68, STEEL, .2)
    if edge:
        wall.panel(n * .5, z + levels * 3.68 - .25, n, .15, lit("dfa35b"), .58)


def rooms(m):
    # A five-storey return and an uninterrupted eight-storey north wing.
    pair = [(-29, -10.5), (.25, -10.5), (.25, -59.8), (21.1, -59.8),
            (21.1, -10.5), (29, -10.5), (29, 10.5), (-29, 10.5)]
    top = rectangle(0, 0, 58, 21)
    m.prism(pair, COURT, SHORT, INSET, False)
    m.prism(top, SHORT, TALL, INSET, False)
    faces = list(m.walls(pair))
    for i, count, side in ((0, 6, 0), (1, 10, 0), (3, 11, 0), (4, 2, 0)):
        gallery(m, faces[i], COURT, 5, count, side)
    for i, count, side in ((5, 5, 2), (6, 13, 1), (7, 5, 3)):
        gallery(m, faces[i], COURT, 8, count, side)
    blank = faces[2]
    blank.panel(10.43, COURT, 20.85, 18.4, "3e4144", .06)
    if m.detail:
        blank.row(26, COURT, 18.4, .12, "2f3033", out=.14)
    for j in range(5):
        blank.panel(3.9, COURT + j * 3.68 + .53, 1.54, 2.97, INSET, .18)
    gallery(m, m.wall((-29, -10.5), (29, -10.5)), SHORT, 3, 13)
    m.prism(top, TALL, 50.64, "3d4144", "676965")
    m.prism(rectangle(10.675, -35.15, 20.85, 49.3), SHORT, 39.9,
            "4b4c4c", "696864")
    m.box(0, -.82, 50.64, 25, 9.5, 1.06, "797b77", top="959594", bottom=False)
    m.box(10.66, -39.3, 39.9, 8.38, 21.29, .67, "828588", bottom=False)
    if m.detail:
        for a in (-1, 1):
            for j in range(4):
                x = 19 * a
                y = -5.51 + 3.67 * j
                m.box(x, y, 50.64, 5.1, 2.8, .69, "9b9b93", bottom=False)
                for q in (-1, 1):
                    m.column(x + q * 1.26, y, 51.33, .94, .16, "3c454a", 8)
        for j in range(8):
            m.box(10.66, -48.65 + j * 2.62, 40.57, 7.2, .67, .07, "474b4d")
        for i in range(10):
            m.box(-11.57 + 2.57 * i, -.82, 51.55, .54, 9.08, .15, "676a66")


def terrace(m):
    # Open to the west. The pool's short side faces the lower gallery.
    m.box(-15.58, -35, COURT, 29.32, 47.71, .081, "cfc6b3", bottom=False)
    m.box(-15.3, -34.86, COURT + .081, 12.93, 26.68, .18, "786a5b", bottom=False)
    m.box(-15.3, -34.86, COURT + .261, 12.15, 25.84, .063, "729995",
          top=water("38939c"), bottom=False)
    for x, y, w, d in ((-3.1, -34.4, 1.22, 41.8), (-30.5, -36.24, 1.14, 43.44),
                       (-14.8, -57, 25.61, 1.42), (-21, -15.42, 8.2, 1.7),
                       (-8.25, -15.42, 8.2, 1.7)):
        m.box(x, y, COURT + .08, w, d, .72, "e2dbc7", top="748c55", bottom=False)
    if not m.detail:
        return
    for x in (-27.43, -6.06):
        for i in range(6):
            y = -46.98 + 4.76 * i
            m.box(x, y, COURT + .08, 3.44, 1.49, .37, "42403e", top="b8ad97")
            if i % 2 == 0:
                m.column(x + .76, y + 1.62, COURT + .08, .078, 2.64, "675f50", 5)
                m.column(x + .76, y + 1.62, COURT + 2.64, 1.57, .53, "4a4944", 8, upper=.16)
    for x, y in ((-22, -15.4), (-7.2, -15.4), (-9, -57), (-23.3, -57)):
        m.tree(x, y, COURT + .8, 4.24, "oak")
        m.light(x, y, COURT + 1.26, 4.96, "ffe7ab")
    for y in (-51.65, -20.2):
        for x in (-29.51, -25.2):
            m.box(x, y, COURT + .08, .12, .12, 2.58, SLATE)
            m.box(x, y + 2.53, COURT + .08, .12, .12, 2.58, SLATE)
        m.box(-27.34, y + 1.25, COURT + 2.63, 4.54, 2.84, .13, SLATE)
        m.box(-27.34, y + 1.25, COURT + .11, 3.76, 2.17, .37, SLATE, top="cdbea6")
    for y in (-45, -25):
        m.light(-15.3, y, COURT + 1.05, 8.21, "7bd6dd")


def build(m):
    loggia(m)
    rooms(m)
    terrace(m)
