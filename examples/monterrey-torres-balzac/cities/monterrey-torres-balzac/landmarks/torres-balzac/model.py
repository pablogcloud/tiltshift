"""Torres Balzac · folded offices and apartments around one elevated garden in Santa María."""
from art import glass, glow, metal, scale, silvered, warm


PLACE = dict(
    name='Torres Balzac',
    at=[-100.38911553, 25.6730961],
    angle=-16.3,
    group='building',
    view=[-3, 0, 59.3, 17.78, 63, -23],
    detail=88,
    replace=[[[-37.78, -53.15], [-15.4, -48.94], [-7.4, -45.625], [-7.4, -49.5], [38, -49.5],
      [38, 24.354], [41.18, 26.1], [41.18, 46.85], [10.6, 47.82], [-8.8, 46.98],
      [-42.86, 46.98], [-42.86, -32.66]]],
    lot={'ground': [[-39.08, -54.8], [-14.84, -50.46], [-9.05, -48.14], [-9.05, -53.1],
                [42.85, -53.1], [42.85, 48.52], [10.58, 49.63], [-8.9, 48.7], [-45, 48.7],
                [-45, -31.8]],
     'surface': 'plaza'},
    anchor=[-14, -35, 133],
)


DECK = 19.24
LOBBY = 24.2
FRAME = metal("b8bdb9")
WARM = warm("b5a68d")
SMOKE = glass("243b49")
PALE = silvered("638b8b")
TRIM = "b8b4a8"


def platform(m):
    # The eastern screen projects over the line of shops at street level.
    street = PLACE["replace"][0]
    screen = [(-37.78, -53.15), (-15.4, -48.94), (-7.4, -45.625),
              (-7.4, -51.5), (41.18, -51.5), (41.18, 46.85),
              (10.6, 47.82), (-8.8, 46.98), (-43.4, 46.98), (-43.4, -31.1)]
    m.prism(street, 0, 6.28, SMOKE, False)
    m.prism(screen, 6.28, DECK, "b8b4ac", "a79d8e", bottom=True)
    for j, wall in enumerate(m.walls(street)):
        n = wall.length
        if n < 4:
            continue
        wall.panel(n / 2, .18, n, 5.81, PALE if j in (0, 1, 11) else SMOKE)
        if j in (1, 3, 4, 9) or m.detail:
            bays = max(1, round(n / 4.2))
            step = n / bays
            for i in range(bays):
                s = step * (i + .5)
                wall.panel(s, .27, step - .20, 4.24, WARM if (i + j) % 5 == 1
                           else glass("476775"), .16)
                if m.detail:
                    wall.panel(i * step, .07, .14, 5.84, FRAME, .22)
            wall.panel(n / 2, 4.63, n, .16, FRAME, .21)
        if j in (0, 3, 9):
            s = n * .46
            wall.box(s, 4.12, 6.13, 1.42, .26, "475555", .66)
            wall.panel(s, .05, 4.43, 4.03, SMOKE, .31)
            wall.panel(s, .16, 2.72, 3.71, WARM, .41)
            wall.panel(s, .07, .14, 3.91, FRAME, .46)
            m.light(*wall.pt(s, 3.93, 1.1), 7.53, "ffc793")
        if j in (4, 10):
            s = n * .65
            wall.box(s, 4.75, 10.2, 1.58, .59, "676966", .54)
            wall.panel(s, .02, 9.17, 4.72, "232831", .32)
            wall.panel(s, 4.63, 7.89, .12, glow("dac9a3"), .46)
    for x in (-4.7, 8.6, 20.1, 35.8):
        m.box(x, -50.77, 0, .57, 1.24, 6.28, "555751", bottom=False)
        if m.detail:
            m.box(x + 1.07, -50.89, 0, 1.36, .82, .61, "ada79d", top="758450")
            m.light(x + 1.1, -50.5, 5.4, 5.16, "ffdfb7")
    for j, wall in enumerate(m.walls(screen)):
        n = wall.length
        if j in (0, 1, 9, 5, 6):
            wall.panel(n / 2, 6.28, n, DECK - 6.28, PALE, .05)
            for h in (8.21, 12.16, 16.15):
                wall.panel(n / 2, h, n, .21, "355968", .12)
            if m.detail:
                wall.row(max(1, round(n / 1.64)), 6.28, 12.89, .076, "476873", out=.16)
            continue
        wall.panel(n / 2, 6.28, n, .45, "4e5250")
        wall.panel(n / 2, DECK - .46, n, .46, TRIM)
        if n < 7:
            continue
        k = max(2, round(n / 7.45))
        for i in range(k):
            s = (i + .5) * n / k
            w = n / k * (.62 if i in (0, k - 1) else .39)
            wall.panel(s, 6.77, w, 11.91, "635f5e", .13)
            if m.detail:
                for a in range(4):
                    wall.panel(s - w * .5 + (a + .5) * w / 4, 6.83, .16,
                               11.74, "928b80", .17)
        for floor in range(1, 4):
            wall.panel(n / 2, 6.28 + floor * 3.24, n, .096, "65655f", .19)
    # A pale walk joins the lobbies. Low planters shelter two timber canopies.
    m.cap([(-40.6, 2.1), (-23.4, -11.8), (5.16, -11.8),
           (6.52, -8.42), (-19.4, -8.42), (-36.2, 4.1)], DECK + .06, "d8d1bd")
    m.cap([(22.7, -38.6), (28.1, -38.6), (28.1, 18.89), (-20.24, 18.89),
           (-19.83, 15.4), (22.7, 15.4)], DECK + .04, "d0caba")
    m.cap([(-39.94, 33), (-37.18, 33), (-37.18, 37.1), (-9.4, 37.1),
           (-9.4, 45), (-39.94, 45)], DECK + .08, "829665")
    m.cap([(-27, -3.2), (-9.73, -3.2), (-2.45, 6.54), (-33.54, 6.54)],
          DECK + .1, "809664")
    m.cap([(12.6, -30.63), (30.1, -30.63), (30.1, -19), (12.6, -19)],
          DECK + .09, "b18f6f")
    if m.detail:
        for wall in m.walls(screen):
            wall.box(wall.length / 2, DECK, wall.length, .22, .83, "858b85", -.13)
            wall.panel(wall.length / 2, DECK + .83, wall.length, .11, FRAME)
        for y in (22.1, 26.1):
            m.box(-20, y, DECK, 5.3, 1.16, .8, "937761", top="ceb68f")
        for x in (19, 22, 25):
            m.box(x, -25, DECK + .14, 1.87, 2.07, .74, "8b7561", top="dcc6a9")
        for x, y in ((-32, -.23), (-18, 4.5), (15.3, 11), (14.3, -38.51)):
            m.column(x, y, DECK, 1.45, .6, "b9a892", 10, cap="65744b")
            m.tree(x, y, DECK + .60, 4.62, "oak")
        for x, y in ((-10, -11), (25.4, 9.6), (-10, 17), (11, -33)):
            m.column(x, y, DECK, .13, 2.21, "505657", 5)
            m.column(x, y, DECK + 2.21, .31, .32, glow("ffdaa8"), 6)
            m.light(x, y, DECK + 2.5, 6.29, "ffe4b0")
    for x, y, w, d in ((22.3, -47.1, 33, 4.1), (36.8, -14, 5, 54),
                       (-34, 24, 5, 28), (-19, 42.2, 16, 4.8),
                       (14, -6, 23, 4.2), (-11, 11, 25, 5.3)):
        m.box(x, y, DECK, w, d, .67, TRIM, top="698256", bottom=False)
    for i, (x, y) in enumerate(((10, -47), (21, -47.2), (32, -47), (37, -37),
                                (36, -32), (37, -20), (36, -6), (37, 2), (36, 10),
                                (5, -6), (17, -6), (22, -6), (-6, 11), (-19, 11),
                                (-17, 42), (-24, 42), (-34, 32), (-34, 14))):
        if m.detail or i % 3 == 1:
            m.tree(x, y, DECK + .67, 3.4 + i * 9 % 7 * .43, "oak")
    if m.detail:
        for x, y in ((22, -25), (-20, 23)):
            for dx in (-4, 4):
                for dy in (-3, 3):
                    m.column(x + dx, y + dy, DECK, .17, 3.17, "807265", 5)
            for i in range(11):
                m.box(x - 4.32 + i * .864, y, DECK + 3.12, .53, 7.1, .16, "b78b5e")
            m.light(x, y, DECK + 2.89, 7.41, "ffe4ab")


def weave(m, wall, s, z, w, h):
    # Alternating woven panels run up one side of the residential balconies.
    wall.panel(s, z, w, h, "344e54", .32)
    for i in range(1, 5):
        wall.panel(s - w * .5 + i * w / 5, z, .09, h, "728381", .38)
    if not m.detail:
        wall.panel(s, z + .74 * h, w - .39, 1.2, TRIM, .41)
        return
    for j in range(8):
        t = z + 1.7 + j * (h - 3.4) / 7
        wall.panel(s, t, w - .13, .15, TRIM, .40)
        for i in range(4):
            a = s + w * (i - 1.5) / 4.1
            q = 1.35 if j in (2, 5, 6) else .48
            m.quad(wall.pt(a, t - q, .51), wall.pt(a + .71, t, .51),
                   wall.pt(a, t + q, .51), wall.pt(a - .71, t, .51),
                   "c4c6b9" if (i + j) % 3 else "809799")


def offices(m, ring, floors, x, y, north):
    top = LOBBY + 4.05 * floors
    vestibule = scale(ring, .927, x, y)
    m.prism(vestibule, DECK, LOBBY, glass("29444e"), False)
    for j, w in enumerate(m.walls(vestibule)):
        if w.length < 5:
            continue
        w.panel(w.length / 2, DECK + .28, w.length - .59, 3.66,
                WARM if j in (1, 4) else PALE)
        m.column(*w.xy(.62, .52), DECK, .4, LOBBY - DECK, "d6cdc0", 7)
        if m.detail:
            w.row(max(1, round(w.length / 2.83)), DECK, 4.96, .16, FRAME, out=.10)
    m.prism(ring, LOBBY, top, PALE, "b4ada2", bottom=True)
    for j, wall in enumerate(m.walls(ring)):
        n = wall.length
        cols = max(2, round(n / 1.66))
        wall.panel(n / 2, LOBBY, n, top - LOBBY,
                   silvered(("527e81", "5d8184", "33626a", "46706e")[j % 4]))
        for k in range(floors):
            altitude = LOBBY + 4.05 * k
            wall.panel(n / 2, altitude, n, .26, "324f5b", .08)
            if m.detail:
                wall.panel(n / 2, altitude + .41, n, .46, "597583", .081)
            score = (k * 29 + 307 * j + 13 * int(north)) % 103
            if score < 37:
                w = n / cols
                wall.panel((score % cols + .5) * w, altitude + 1.07, w - .18, 2.56,
                           warm("819299" if j % 3 else "978e81"), .123)
        wall.panel(n / 2, top - .43, n, .43, FRAME, .18)
        if m.detail:
            for i in range(0, cols):
                wall.panel(i * n / cols, LOBBY, .095, top - LOBBY, "42616b", .153)
        rear = 4 if north else 5
        if j == rear:
            wall.panel(n * .6, LOBBY, 7.22, top - LOBBY, "868887", .21)
            if m.detail:
                for a in range(7):
                    wall.panel(n * .6 - 3.21 + 1.07 * a, LOBBY,
                               .1, top - LOBBY, "595c60", .265)
    return top


def apartments(m, ring, x, y, ledge, levels, z, roof, north):
    # The shorter office wing carries seven additional levels of residences.
    plate = scale(ring, .901 if north else .883, x, y)
    inset = scale(plate, .94, x, y)
    m.prism(inset, ledge, z, SMOKE, False)
    m.prism(plate, z - .68, z, TRIM, False, bottom=True)
    m.prism(plate, z, roof, glass("234454"), "74818a")
    rise = (roof - z) / levels
    for j, wall in enumerate(m.walls(plate)):
        n = wall.length
        front = j == 0 or j == 1
        service = j == (4 if north else 5)
        left = 6.6 if j == 0 else 0
        middle = (left + n) * .5
        width = n - left
        partitions = max(2, round(width / 5.43))
        if front:
            wall.panel(middle, z, width, roof - z, glass("1e3744"), .04)
        else:
            wall.panel(n / 2, z, n, roof - z, silvered("4d7377"), .036)
        if m.detail:
            for i in range(partitions):
                s = left + i * width / partitions
                wall.panel(s, z, .19, roof - z, "3a5260", .11)
                wall.panel(s + .4 * width / partitions, z, .096, roof - z, "5c7680", .12)
        for i in range(levels):
            step = z + i * rise
            score = (59 * i + 73 * j + int(north) * 104) % 127
            if score < 35:
                bay = width / partitions
                center = left + (.5 + score % partitions) * bay
                wall.panel(center, step + .58, bay * .81, rise * .68,
                           warm("998671" if score % 4 else "849ca0"), .16)
            if front:
                # The bands turn from one face onto the next at the obtuse fold.
                if m.detail:
                    wall.box(middle, step, width, 1.75, .34, "c8b995", .81, "938376")
                    wall.panel(middle, step + .34, width, .81, silvered("5f898a"), 1.62)
                    wall.panel(middle, step + 1.15, width, .081, FRAME, 1.65)
                    for d in range(partitions):
                        s = left + (d + .5) * width / partitions
                        wall.panel(s, step + .26, .08, .98, FRAME, 1.71)
                else:
                    wall.panel(middle, step, width, .87, PALE, .29)
                    wall.panel(middle, step, width, .29, TRIM, .37)
            else:
                wall.panel(n / 2, step, n, .24, "36545f", .18)
                if m.detail and j in (2, 3, 4):
                    wall.panel(n / 2, step + .57, n, .22, "6b8488", .20)
        if m.detail and front:
            for a in (left + .22, n - .22):
                wall.box(a, z, .14, .63, roof - z, FRAME, .46)
        if j == 0:
            weave(m, wall, 3.29, z, 6.58, roof - z)
        if service:
            wall.panel(n * .6, z, 6.72, roof - z, "a5a59f", .38)
            for k in range(3):
                wall.panel(n * .6 - 2.3 + 2.21 * k, z, .14, roof - z, "676963", .42)
        if j == len(plate) - 1:
            wall.panel(n * .19, z, n * .38, roof - z, "45636c", .23)
            if m.detail:
                for k in range(6):
                    wall.panel(n * (k + .5) * .38 / 6, z, .1, roof - z, FRAME, .27)
    for i, wall in enumerate(m.walls(inset)):
        n = wall.length
        if n < 7:
            continue
        wall.panel(n * .5, ledge + .26, n * .93, z - ledge - 1.24,
                   WARM if i in (0, 4) else silvered("526568"), .04)
        if m.detail:
            wall.row(round(n / 3.49), ledge, z - ledge - .68, .23, TRIM, out=.22)
    cap = 133.4 if north else 133
    m.prism(plate, roof, roof + 1.16, "a6aeaa", "5b6365")
    m.prism(scale(plate, .987, x, y), roof + 1.16, roof + 2.39,
            silvered("647f81"), "636d6d")
    a = -.012 if north else .29
    m.box(x, y, roof + 2.39, 15.5, 8.15, cap - roof - 2.39, "aaa8a0", a, "9b9991", False)
    if m.detail:
        for wall in m.walls(plate):
            wall.panel(wall.length / 2, roof + .72, wall.length, .23, "7a807e", .08)
            wall.panel(wall.length / 2, roof - .37, wall.length, .37, FRAME, .08)
        for sign in (-1, 1):
            for q in range(3):
                dx, dy = sign * (9.5 + q * 2.14), sign * (0 if north else 3.08)
                m.box(x + dx, y + dy, roof + 2.39, 1.86, 3.12, .79, "aaa9a3", a)
                m.column(x + dx, y + dy, roof + 3.18, .66, .13, "495359", 7)


def build(m):
    platform(m)
    south = [(-37.78, -53.15), (-15.4, -48.94), (10.75, -38.10),
             (11.72, -30.5), (6.3, -17.65), (-1.42, -17.2), (-42.86, -32.66)]
    north = [(-8.8, 24.28), (8.86, 21.75), (33.2, 21.72), (41.18, 26.1),
             (41.18, 46.85), (10.6, 47.82), (-8.8, 46.98)]
    edge = offices(m, south, 13, -15.1, -35.13, False)
    apartments(m, south, -15.1, -35.13, edge, 14, 82.5, 129.4, False)
    edge = offices(m, north, 7, 16.17, 34.93, True)
    apartments(m, north, 16.17, 34.93, edge, 21, 57.65, 129.89, True)
