"""Auditorio Luis Elizondo · Monterrey, Nuevo León."""
from art import clear_glass, lit, metal, pavers, silvered, warm


PLACE = dict(
    name='Auditorio Luis Elizondo',
    at=[-100.28544995, 25.65064811],
    angle=-90,
    group='building',
    view=[-3.57, 4.56, 2.47, 18.8, 60, 63],
    detail=135,
    replace=[[[-27, -32], [-19, -40], [-10, -39], [-10, -34.5], [10, -34.5], [10, -39], [19, -40],
      [27, -32], [27, -8], [33, -8], [33, 12], [28, 12], [28, 23], [32, 23], [32, 37],
      [24, 37], [24, 44], [-11, 44], [-11, 49], [-44, 49], [-44, 27], [-37, 27], [-37, 35],
      [-27, 35], [-27, 32], [-17, 32], [-17, 14], [-23, 14], [-23, 5], [-27, 5]]],
    lot={'ground': [[-31, -32], [-23, -46], [-16, -51], [17, -51], [30, -36], [30, -10],
                [35, -10], [35, 42], [27, 42], [27, 47], [-8, 47], [-8, 52], [-47, 52],
                [-47, 24], [-34, 24], [-34, 31], [-30, 31], [-30, 29], [-20, 29], [-20, 17],
                [-26, 17], [-26, 8], [-31, 8]],
     'surface': 'plaza'},
)


# Local y runs from the west portal toward the stage on the east.
WALL = "d2c5b5"
PALE = "ddd2c2"
SHADOW = "9f9388"
SIDE = "b5a899"
SERVICE = "b6a28e"
CAP = "e0dad0"
DECK = "b2afa8"
ROOF = "c4c3bc"
SEAM = "969a99"
RECESS = "343739"
GLASS = clear_glass("344750")
STEEL = metal("505657")
GRILLE = metal("7c8588")
LAMP = lit("ffd5a2")


def coping(m, ring, z, finish=CAP):
    for w in m.walls(ring):
        w.box(w.length/2, z-.12, w.length+.09, .23, .23, finish)
        if m.detail:
            w.panel(w.length/2, z-.22, w.length-.03, .076, SHADOW)


def roof_plant(m, x, y, w, d, z):
    m.box(x, y, z, w, d, .17, STEEL)
    m.box(x, y, z+.17, .91*w, .93*d, .57, GRILLE, top="bbb9b1")
    if m.detail:
        for t in (-1, 1):
            m.column(x, y+d*t*.21, z+.74, .29*w, .083, STEEL, 10, cap="596266")
            m.column(x, y+d*t*.21, z+.84, .079*w, .055, GRILLE, 8)


def upper_hall(m):
    # Broad shoulders, inset foyer and a fan narrowing toward the stage.
    fan = [(-27, -32), (-19, -40), (-10, -39), (10, -39), (19, -40),
           (27, -32), (27, -18), (17, 11.5), (-17, 11.5), (-27, -18)]
    m.prism(fan, 12.65, 20.89, WALL, cap=ROOF, bottom=True)
    coping(m, fan, 20.89)
    for i in (1, -1):
        pier = [(10*i, -34.5), (10*i, -39), (19*i, -40),
                (27*i, -32), (27*i, -18), (10*i, -18)]
        if i < 0:
            pier.reverse()
        m.prism(pier, 7.7, 12.65, WALL, cap=False)
    middle = [(-10, -34.5), (10, -34.5), (10, -18), (27, -18),
              (17, 11.5), (-17, 11.5), (-27, -18), (-10, -18)]
    m.prism(middle, 7.7, 12.65, WALL, cap=False)
    if m.detail:
        # A shallow curved strip crosses the front roof above the vestibule.
        crest = []
        for i in range(23):
            x = (i-11)*2.29
            crest.append((x, -25.9-.0049*x*x, 21.03))
        m.rail(crest, .11, SEAM, 4)
        for side in (-1, 1):
            for i in range(1, 8):
                y = -18+i*3.6
                x = side*(27-(y+18)*10/29.5)
                m.box(x, y, 8.03, .13, .14, 12.62, SIDE)
        for i in range(-5, 6):
            m.wire((2.86*i, -25.65, 20.93), (2.86*i, 11.36, 20.93), .026, SEAM)
        for x in (-8.7, -.1, 8.5):
            roof_plant(m, x, -29.1, 1.21, 1.8, 20.89)
    # Fly loft rises above both the main hall and the lower service rooms.
    tower = [(-16, 11.5), (16, 11.5), (16, 30), (-16, 30)]
    m.prism(tower, 7.7, 28.26, PALE, cap=DECK)
    coping(m, tower, 28.26)
    for j, w in enumerate(m.walls(tower)):
        if j == 0:
            w.box(16, 20.67, 32, .23, .41, SHADOW)
        if m.detail:
            for i in range(1, 7 if j%2 == 0 else 4):
                s = i*w.length/(7 if j%2 == 0 else 4)
                w.panel(s, 21.21, .063, 6.44, SIDE)
            w.panel(w.length/2, 27.61, w.length, .11, SIDE)
    if m.detail:
        for y in (12.99, 15.67, 18.24, 20.8, 23.33, 25.91, 28.55):
            m.wire((-15.8, y, 28.3), (15.8, y, 28.3), .032, SEAM)


def entry(m):
    # Model the deep architectural frame. The public artwork is omitted.
    w = m.wall((-10, -34.5), (10, -34.5))
    w.panel(10, .03, 20, 12.62, RECESS)
    w.box(10, 12.52, 20, 4.53, .21, SHADOW, 2.27)
    for i in range(10):
        s = 1+i*2
        w.panel(s, .13, 1.96, 12.26, GLASS, .057)
        if m.detail:
            w.panel(s, 4.23, 1.94, 4.08, silvered("405968"), .083)
            w.panel(s, 8.56, 1.94, 3.74, clear_glass("425761"), .089)
            w.box(2*i, 0, .087, .19, 12.45, STEEL, .164)
        if i in (1, 4, 5, 8):
            w.panel(s, 2.96, 1.76, .81, warm("987c61"), .147)
        if i in (1, 3, 4, 5, 6, 8):
            w.panel(s, .19, 1.86, 2.58, clear_glass("5f7577"), .126)
            if m.detail:
                for side in (-1, 0, 1):
                    w.box(s+side*.927, .11, .061, .122, 2.72, STEEL, .236)
                for side in (-1, 1):
                    w.box(s+side*.15, 1, .036, .091, .75, CAP, .365)
    for z in (.13, 2.81, 4.04, 8.31, 12.31):
        w.box(10, z, 20.1, .22, .131, STEEL, .194)
    for x in (-9.81, -5.84, 5.84, 9.81):
        m.box(x, -34.8, 0, .24, .52, 12.54, STEEL)
    for x in (-7, -2.4, 2.4, 7):
        m.box(x, -37.1, 12.42, 1.61, .35, .079, LAMP)
        m.light(x, -36.6, 10.6, 8, "ffc895")
    for x in (-15, 15):
        m.box(x, -40.21, .11, .86, .27, .18, GRILLE)
        m.light(x, -41, 4.4, 12.1, "b0cffc")
    for x in (-6, 6):
        m.light(x, -35.91, 2.71, 6.4, "ffd195")
    lobby = [(-17, -50), (17, -50), (20, -41.2), (19, -40),
             (10, -39), (10, -34.5), (-10, -34.5), (-10, -39),
             (-19, -40), (-20, -41.2)]
    m.prism(lobby, 0, .11, CAP, cap=pavers("c9ad8d"))
    if m.detail:
        for sign in (-1, 1):
            m.beam((sign*.46, -49.86, .123), (sign*9.65, -39.42, .123),
                   .085, "a38b76", 4)
            for i in range(4):
                x = sign*(10.7+i*1.95)
                m.column(x, -42.1, 0, .118, .89, STEEL, 8, cap="9da2a1")
            for y in (-47.8, -44.1):
                m.box(sign*14.7, y, 0, .47, 2.9, .37, SHADOW, top="ad815d")
    for x in (-15.7, 15.7):
        m.box(x, -46.3, 0, .124, .124, 4.12, STEEL)
        m.box(x, -46.3, 4.07, .59, .37, .14, STEEL)
        m.light(x, -46.3, 4.05, 7.41, "ffe5ac", bulb=True)


def wings(m):
    # Low returns around the two sides of the stage, then the east service
    # rooms and the L-shaped wing. The small open court between them stays open.
    bars = [
        ([(-27, -18), (-17, -18), (-17, 14), (-23, 14),
          (-23, 5), (-27, 5)], 14.92),
        ([(17, -14), (25, -14), (25, 16), (17, 16)], 13.98),
        ([(16, 9), (26, 9), (26, 23), (16, 23)], 12.54),
        ([(25, -7), (32, -7), (32, 11), (25, 11)], 10.83),
        ([(-17, 30), (24, 30), (24, 36.4), (-17, 36.4)], 11.77),
        ([(25.7, 25.1), (31.6, 25.1), (31.6, 36.7), (25.7, 36.7)], 10.39),
        ([(-43.7, 27.4), (-37.2, 27.4), (-37.2, 48.8), (-43.7, 48.8)], 10.63),
        ([(-27, 32), (-11, 32), (-11, 49), (-27, 49)], 9.93)]
    for ring, h in bars:
        m.prism(ring, 7.7, h, SERVICE, cap=DECK)
        coping(m, ring, h, SIDE)
    if m.detail:
        for x, y, z in ((-21, 42.6, 9.93), (-40, 37.8, 10.63),
                        (29, 30, 10.39), (28, 2, 10.83), (22, 4, 13.98)):
            roof_plant(m, x, y, 2, 3.45, z)
    faces = [m.wall((-44, 49), (-44, 27)), m.wall((-11, 49), (-44, 49)),
             m.wall((24, 44), (-11, 44)), m.wall((33, -8), (33, 12)),
             m.wall((32, 23), (32, 37))]
    for j, w in enumerate(faces):
        n = round(w.length/3.52)
        for i in range(n):
            s = w.length*(i+.5)/n
            if j == 2 and i in (3, 4, 5):
                continue
            for k in (0, 1):
                color = warm("896f55") if (i+2*k+3*j)%7 == 2 else GLASS
                w.panel(s, 1.06+3.67*k, 1.83, 1.42, color)
                if m.detail:
                    w.box(s, 1+3.67*k, 2.14, .33, .11, CAP, .18)
                    w.panel(s, 1.06+3.67*k, .074, 1.42, STEEL, .068)
        w.box(w.length/2, 7.47, w.length+.16, .38, .24, PALE, .12)
        if j in (0, 3):
            w.box(w.length/2, 3.49, w.length+.16, .25, .18, SERVICE, .13)
    back = faces[2]
    back.panel(17.5, .05, 3.26, 4.82, RECESS)
    back.panel(17.5, .08, 2.9, 4.6, GRILLE, .081)
    back.box(17.5, 4.84, 4.21, 1.68, .27, PALE, .82)
    back.panel(11.9, .09, 2.13, 2.89, STEEL)
    m.light(*back.pt(17.5, 4.69, 1.53), 6, "ffe8b8")
    if m.detail:
        for i in range(1, 18):
            back.panel(17.5, i*.253, 2.9, .052, STEEL, .109)
    for w in (m.wall((27, -32), (27, -8)), m.wall((-27, 5), (-27, -32))):
        for i in (.24, .74):
            s = w.length*i
            w.panel(s, .047, 3.5, 3.12, RECESS)
            w.panel(s, .091, 3.21, 2.85, STEEL, .082)
            w.box(s, 3.2, 4.28, 1.14, .21, PALE, .55)
            if m.detail:
                w.panel(s, .091, .079, 2.85, SIDE, .131)
                w.panel(s, 1.1, 2.89, .094, CAP, .145)
            w.panel(s, 3.01, .59, .094, LAMP, .14)
            m.light(*w.pt(s, 3, 1), 5.14, "ffc884")


def build(m):
    m.prism(PLACE["replace"][0], 0, 7.7, WALL, cap=DECK)
    upper_hall(m)
    entry(m)
    wings(m)
