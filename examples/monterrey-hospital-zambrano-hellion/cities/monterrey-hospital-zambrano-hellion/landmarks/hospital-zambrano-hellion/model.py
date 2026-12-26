"""Centro Médico Zambrano Hellion · San Pedro Garza García."""
from art import glass, glow, metal, scale, silvered, warm


PLACE = dict(
    name='Centro Médico Zambrano Hellion',
    at=[-100.33429084, 25.64733651],
    angle=5.7,
    group='building',
    view=[21.47, -30.3, 20.67, 17.82, 53, -143],
    detail=96,
    replace=[[[-42.1, 38.7], [-22.43, 17.59], [18.22, 17.59], [40.25, 42.39], [21.74, 60.5],
      [-0.85, 36.42], [-22.4, 57.23]],
     [[-23.25, -21.36], [23.15, -21.36], [23.15, 13.16], [4.51, 13.16], [4.51, 17.59],
      [-6.56, 17.59], [-6.56, 13.16], [-23.25, 13.16]],
     [[-24.55, -108.32], [0.85, -108.32], [6.09, -113.45], [15.35, -106.09],
      [21.15, -106.09], [21.15, -113.55], [88.19, -113.55], [88.19, -102.6], [84.85, -102.6],
      [84.85, -83.53], [31.37, -83.53], [31.37, -39.22], [15.46, -39.22], [15.46, -21.36],
      [-24.55, -21.36]],
     [[15.46, -39.22], [31.37, -39.22], [31.37, -50.28], [56.3, -50.28], [56.3, -65.56],
      [75.94, -65.56], [75.94, -35.37], [67.4, -35.37], [67.4, -21.36], [15.46, -21.36]],
     [[63.0, -83.53], [66.23, -83.53], [66.94, -65.56], [63.71, -65.56]]],
    lot={'ground': [[86.26, -82.12], [68.12, -82.12], [68.12, -66.97], [77.35, -66.97],
                [77.35, -33.96], [68.81, -33.96], [68.81, -19.95], [24.56, -19.95],
                [24.56, 8.27], [49.71, 8.27], [49.71, 24.11], [25.9, 24.11], [42.2, 42.46],
                [21.7, 62.51], [-0.9, 38.43], [-22.39, 59.18], [-44.09, 38.77],
                [-23.04, 16.18], [-7.97, 16.18], [-7.97, 14.57], [-24.66, 14.57],
                [-24.66, 0.41], [-38.41, 0.41], [-38.41, -27.41], [-25.96, -27.41],
                [-25.96, -109.73], [0.27, -109.73], [5.99, -115.33], [15.84, -107.5],
                [19.74, -107.5], [19.74, -114.96], [89.6, -114.96], [89.6, -101.19],
                [86.26, -101.19]],
     'surface': 'plaza'},
    anchor=[-8.7, -8.1, 85.45],
)


# The consulting offices face the two splayed entrance blocks. The public
# gallery continues behind the tower, into the lower hospital to the south.
PALE, MILK = "f2e6d2", "f6eddb"
AMBER, CARAMEL, SHADOW = "dc9d64", "bd794b", "855132"
SAND, STONE, GRANITE = "bdab8c", "b79874", "926f52"
WASH = metal("dcb17b")
ROSE, INNER = "c12456", "8b1e42"
FRAME, SILL = "3b3836", "92816a"
DARK = glass("243840")
BAND = silvered("476473")
PANE = (glass("354e5d"), glass("4d6371"), warm("e8b474"), warm("e6ca9a"))


def pane(i, j, n=3):
    pick = (i * i + 5 * j + i * j + n) % 17
    return PANE[(pick % 2) + (2 if pick < n else 0)]


def consulting(m):
    # The north wall frames a full-height slit between paired projecting fins.
    m.box(0, -4.14, 0, 43.4, 33.5, 80.61, MILK, top=SAND)
    m.box(0, 12.76, 0, 43.58, .72, 80.73, WASH)
    m.box(-.76, 15.79, 0, 9.86, 6.29, 80.86, DARK, top=GRANITE)
    for sign in (-1, 1):
        m.box(-.76 + sign * 4.87, 16.19, 0, 1.03, 7.33, 85.42, AMBER, top=PALE)
        for i in range(6):
            x = -.4 + sign * (6.69 + 1.99 * i)
            m.box(x, 13.19, 18.44, .94, .24, 54.56, SHADOW)
            if m.detail:
                for j in range(11):
                    m.box(x, 13.35, 18.95 + 4.9 * j, .77, .2, 3.21, pane(i, j, 5))
            else:
                m.box(x, 13.34, 19.3, .82, .14, 52.2, DARK)
        m.light(-.76 + sign * 5.9, 14.62, 27, 16.4, "ffad50")
    w = m.wall((3.59, 18.94), (-5.12, 18.94))
    for j in range(11):
        w.panel(4.35, 24.2 + 4.91 * j, 6.6, 3.98, pane(j, 8, 10), .2)
    w.panel(4.35, 23, .18, 57.6, FRAME, .31)

    # The short elevations have a deep vertical glass return. Small apertures
    # on the rear and sides are individually lit, including at long distance.
    for side in (-1, 1):
        wall = m.wall((21.71 * side, -4.14 - 16.7 * side),
                      (21.71 * side, -4.14 + 16.7 * side))
        s = 28.8 if side > 0 else 4.6
        wall.panel(s, .1, 6.35, 80.49, BAND, .09)
        wall.panel(s, .1, 5.67, 80.5, DARK, .16)
        wall.panel(s, .1, 5.16, 80.49, BAND, .26)
        for j in range(15):
            wall.panel(s, 5.08 + 5.07 * j, 5.62, .33, FRAME, .41)
        for j in range(0, 15, 1 if m.detail else 2):
            for i in range(7):
                if side > 0 and j in (10, 11) and i < 3:
                    continue
                center = 2.4 + i * 3.25
                z = 3.33 + j * 5.07
                pos = center if side > 0 else wall.length - center
                wall.panel(pos, z, 1.65, 3.18 if m.detail else 4.84, pane(i, j), .147)
                if m.detail:
                    wall.panel(pos - .65, z, .38, 3.2, SILL, .23)
    back = m.wall((-21.7, -20.9), (21.7, -20.9))
    for j in range(0, 10, 1 if m.detail else 2):
        for i in range(11):
            if j in (5, 6) and i > 8:
                continue
            back.panel(3.84 + i * 3.63, 28.68 + j * 5.07, 1.73, 3.18 if m.detail else 4.93,
                       pane(j, i), .15)
    # A single deep-red corner room wraps around from the east to the south.
    m.box(17.58, -17.94, 52.87, 12.25, 11.78, 10.79, ROSE)
    m.box(18.02, -18.38, 53.83, 11.87, 11.41, 8.91, BAND)
    m.box(18.02, -18.38, 58.23, 11.91, 11.53, .36, FRAME)
    m.box(23.64, -12.2, 52.88, .81, .67, 10.78, ROSE)
    m.box(12.15, -23.73, 52.88, .93, .93, 10.78, ROSE)
    # The round raised return over the west half is the hospital helipad.
    # Leave the painted landing ring unlettered.
    sides = 32 if m.detail else 12
    m.column(-8.88, -8.68, 80.59, 6.29, 4.18, STONE, sides, upper=7.69)
    m.column(-8.88, -8.68, 84.74, 8.94, .43, FRAME, sides, cap=STONE)
    m.column(-8.88, -8.68, 85.17, 8.79, .12, SAND, sides, cap="607677")
    m.column(-8.88, -8.68, 85.29, 6.71, .09, SILL, sides, cap="e1c176")
    m.column(-8.88, -8.68, 85.38, 6.22, .1, SILL, sides, cap="607677")
    if m.detail:
        for x, y in ((0, 8.58), (8.58, 0), (0, -8.58), (-8.58, 0)):
            m.column(-8.88 + x, -8.68 + y, 85.28, .19, .22, glow("e55d40"), 6)
        m.box(.42, -8.68, 81.3, 3.21, 2.53, 3.81, SILL, top=SAND)
    if m.detail:
        for i in range(3):
            m.box(9.06 + i * 3.61, -7.1, 80.58, 2.94, 9.4, 1.23, SILL, top=FRAME)
            for j in range(4):
                m.box(9.06 + i * 3.61, -10.5 + j * 2.2, 81.81, 2.98, 1.53, .17, SAND)
        m.box(11.41, 2.78, 80.58, 9.38, 4.42, 1.8, STONE, top=PALE)


def entrance_wing(m, ring, x, y, h):
    # Square reveals sit in a pale frame, just below a deep clerestory.
    parapet = h - 2.41
    m.prism(ring, 0, parapet, AMBER, False)
    m.prism(ring, parapet, h, DARK)
    m.prism(scale(ring, 1.061, x, y), h, h + .39, MILK, SAND, bottom=True)
    for k, w in enumerate(m.walls(ring)):
        if k == (1 if x < 0 else 2):
            continue
        pitch = w.length / 6
        for j in range(0, 5, 1 if m.detail else 2):
            z = parapet * j / 5
            level = parapet / 5
            width = pitch * .53
            if m.detail:
                w.box(w.length / 2, z, w.length, .81, .41, PALE, .28)
            for i in range(6):
                s = pitch * (i + .5)
                w.panel(s, z + level * .24, width, level * .62, pane(i + k, j, 11), .19)
                if m.detail:
                    w.panel(s, z + level * .21, width + .23, .2, SHADOW, .27)
        for i in range(7):
            s = pitch * i
            if m.detail:
                w.box(s, 0, .57, 1.12, parapet, PALE, .33)
            else:
                w.panel(s, 0, .67, parapet, MILK, .54)
        w.box(w.length / 2, parapet - .2, w.length, 1.45, .51, MILK, .32)
        m.light(*w.pt(w.length / 2, 1.5, 2.12), 15.7, "316cff")
        if m.detail:
            for a in (.19, .81):
                m.light(*w.pt(w.length * a, .83, 1.71), 7.1, "155ddf")


def north(m):
    west = [(-41.73, 38.71), (-22.48, 17.86), (-.85, 36.42), (-22.4, 57.04)]
    east = [(39.98, 42.39), (21.74, 60.17), (-.85, 36.42), (18.22, 17.86)]
    m.prism([(-22.48, 17.86), (18.22, 17.86), (-.85, 36.42)], 0, 21.11, DARK, SAND)
    entrance_wing(m, west, -21.41, 37.51, 21.83)
    entrance_wing(m, east, 19.97, 39.15, 23.3)
    plant = scale(east, .68, 20, 40)
    m.prism(plant, 23.68, 29.24, SAND, STONE)
    if m.detail:
        for w in m.walls(plant):
            w.panel(w.length * .5, 24.77, w.length * .8, 2.63, SILL, .15)
            for i in range(5):
                w.panel(w.length * .5, 25.1 + i * .5, w.length * .81, .13, SAND, .23)
    m.box(0, 35.84, 0, 5.18, 4.98, 21.07, DARK)
    m.box(-.5, 15.6, 0, 11.18, 6.46, 21.42, DARK, top=SAND)


# The lower wards step up with the ground, leaving a large open court east
# of the gallery. The narrow covered return crosses above the planted court.
CLINIC = [(-24.46, -108.03), (.88, -108.03), (6.08, -113.14), (15.29, -105.98),
          (21.24, -105.98), (21.24, -113.41), (88.02, -113.41), (88.02, -102.79),
          (84.54, -102.79), (84.54, -83.66), (31.31, -83.66), (31.31, -39.17),
          (15.42, -39.17), (15.42, -20.8), (-24.46, -20.8)]
EAST = [(15.42, -39.17), (31.31, -39.17), (31.31, -50.19), (56.48, -50.19),
        (56.48, -65.46), (75.78, -65.46), (75.78, -35.51), (67.17, -35.51),
        (67.17, -21.57), (15.42, -21.57)]
LINK = [(63, -83.83), (66.23, -83.83), (66.94, -65.33), (63.71, -65.33)]


def patient_rooms(m, w, n, floors, start, step, shade):
    # Each room has an individual hood. The plain return wall runs to the
    # roof, with an uninterrupted band over the private inpatient gallery.
    pitch = w.length / n
    for j in range(0, floors, 1 if m.detail else 2):
        z = start + j * step
        for i in range(n):
            s = pitch * (i + .5)
            h = 2.13 if m.detail else 3.83
            w.panel(s, z, pitch * .55, h, pane(i, j + 1, 6), .21)
            if m.detail and shade:
                w.box(s - pitch * .3, z - .06, .25, .86, h + .39, CARAMEL, .31)
                w.panel(s, z + h, pitch * .6, .33, SHADOW, .36)
    if m.detail:
        w.box(w.length / 2, start - .76, w.length, .47, .22, SAND, .18)


def hospital(m):
    m.prism(CLINIC, 0, 4.43, STONE, False)
    m.prism(CLINIC, 4.43, 20.46, AMBER, SAND)
    m.prism(EAST, 0, 4.27, GRANITE, False)
    m.prism(EAST, 4.27, 24.27, AMBER, SAND)
    # A long gallery and masonry blocks rise above the low west aisle.
    m.box(.24, -62.44, 20.36, 29.93, 84.17, 10.34, CARAMEL, top=STONE)
    m.box(22.89, -68.65, 20.38, 16.71, 59.01, 10.68, AMBER, top=STONE)
    m.box(.38, -88.2, 30.64, 27.98, 27.79, 5.4, AMBER, top=SAND)
    m.box(5.74, -62.81, 30.62, 11.19, 24.06, 3.43, STONE, top=GRANITE)
    m.box(52.84, -98.45, 20.44, 63.14, 29.77, 9.5, CARAMEL, top=STONE)
    m.box(16.26, -33.13, 24.21, 2.35, 20.35, 2.61, BAND)
    west = m.walls(CLINIC)
    for k, n in [(0, 5), (5, 13), (8, 4), (9, 11), (10, 8), (14, 18)]:
        patient_rooms(m, west[k], n, 3, 6.18, 4.7, k in (9, 10))
    for k, n in [(2, 5), (3, 3), (4, 4), (5, 6), (7, 3), (8, 10)]:
        patient_rooms(m, m.walls(EAST)[k], n, 4, 5.86, 4.91, k in (3, 8))
    for w, n, begin in [
        (m.wall((84.41, -83.55), (32.03, -83.55)), 10, 21.5),
        (m.wall((15.2, -20.27), (-14.7, -20.27)), 6, 21.8),
        (m.wall((-14.78, -20.5), (-14.78, -99.53)), 16, 21.38),
        (m.wall((31.25, -83.22), (31.25, -39.31)), 9, 21.45),
        (m.wall((21.57, -113.34), (84.41, -113.34)), 13, 21.34),
    ]:
        patient_rooms(m, w, n, 2, begin, 4.45, False)

    # The slim glazed connector remains hollow underneath.
    m.prism(LINK, 6.6, 21.67, BAND, SAND, bottom=True)
    for k in (1, 3):
        w = m.walls(LINK)[k]
        for j in range(4):
            w.panel(w.length / 2, 6.62 + j * 4.82, w.length, .59, FRAME, .21)
        if m.detail:
            for i in range(1, 6):
                w.panel(w.length / 6 * i, 6.74, .13, 14.83, FRAME, .24)
    for x, y in ((39, -58.01), (49.4, -58.01), (39, -71.5), (49.4, -71.5)):
        m.box(x, y, 0, 6.21, 6.21, .69, SAND, top=GRANITE)
        m.tree(x, y, .66, 7.41)
    if m.detail:
        for i in range(6):
            m.box(26, -42.52 - i * 7.07, 31.05, 6.07, 3.77, .79, STONE, top=SILL)
        for i in range(4):
            m.box(46 + 7.85 * i, -95.33, 29.93, 6.56, 10.64, .76, SAND, top=SILL)
            m.box(46 + 7.85 * i, -95.33, 30.68, 5.46, 9.52, .16, BAND)
        for y in (-56, -63, -70):
            m.box(5.74, y, 34.03, 8.35, 5.62, .53, STONE, top=SILL)
    m.light(42, -79, 4, 15.12, "ffca8b")


def arrival(m):
    # A freestanding stone screen and the pink beam soffit identify the
    # porte-cochère, with the drive open in the direction of the street.
    m.box(34.31, 17.28, 5.43, 27.07, 10.87, 1.03, AMBER, top=SAND)
    m.box(34.31, 17.3, 5.23, 26.81, 10.41, .29, INNER)
    for y in (13.37, 20.51):
        m.box(47.07, y, 0, 1.36, 5.15, 7.31, STONE)
    m.box(47.07, 16.91, 4.1, 1.36, 2.11, 3.21, STONE)
    m.box(23.2, 16.89, 0, 1.58, 7.81, 5.64, ROSE)
    m.box(22.18, 10.43, .13, 1.35, 5.37, 5.2, PANE[2])
    m.box(-28.28, -13.54, 5.44, 16.64, 20.16, 1.1, STONE, top=GRANITE)
    m.box(-28.28, -13.54, 5.23, 16.49, 19.98, .28, INNER)
    m.box(-22.13, -12.8, .1, 1.18, 15.08, 5.25, DARK)
    for y in (-6.19, -21.31):
        m.box(-35.57, y, 0, 1.14, 4.96, 6.8, STONE)
    for x, y in ((26.5, 15), (42.38, 17.3), (-29.24, -16.5)):
        m.light(x, y, 3.6, 11, "ffbe7e")
    if not m.detail:
        return
    for i in range(13):
        m.box(23.63 + 1.86 * i, 17.21, 4.97, .47, 10.31, .32, ROSE)
    for i in range(9):
        m.box(-28.51, -5.32 - i * 2.03, 4.96, 14.17, .54, .31, ROSE)
    for y in (-17.24, -14.48, -11.72, -8.96):
        m.box(-22.83, y, .1, .21, 2.49, 4.8, PANE[3])
    for x in (31.1, 41.27):
        m.box(x, 23.33, 0, 7.43, .92, .82, STONE, top="577453")


def build(m):
    consulting(m)
    north(m)
    hospital(m)
    arrival(m)
