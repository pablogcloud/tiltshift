"""La Capital · Monterrey, Nuevo León."""
from art import glass, glow, metal, silvered, warm


PLACE = dict(
    name='La Capital',
    at=[-100.30011677, 25.67292664],
    angle=-5.0,
    group='building',
    view=[25.35, 1.64, 42.2, 18.14, 59, -39],
    detail=133,
    replace=[[[-11.28, -24.12], [10.64, -24.12], [10.64, 6.77], [13.49, 6.77], [13.49, 21.72],
      [-8.78, 21.72]],
     [[15.19, -6.7], [45.86, -6.7], [53.46, -17.27], [71.68, -17.27], [71.68, 21.88],
      [15.19, 21.88]]],
    lot={'ground': [[-12.43, -25.22], [11.42, -25.22], [11.87, -8.44], [45.35, -8.44],
                [52.25, -18.63], [72.84, -18.63], [72.84, 22.79], [67.62, 23.03],
                [-9.77, 23.03]],
     'surface': 'plaza'},
    anchor=[11.42, 15.21, 100],
)


# La Capital turns the corner from Héroes del 47 onto Washington. Two
# different grids meet at a narrow, luminous joint beside the tall core.
SAND, LIGHT, RETURN = "ddd5c7", "eee7da", "bdb4a7"
CONCRETE, SHADOW = "8b8782", "565a5e"
RIM, STONE, BELT = "e8e2d9", "aba69c", "b4b0a7"
PIER, BLADE, SOFFIT = "686461", "4f5150", "817e7b"
ROOM, SHOP = warm("71838a"), warm("7a6954")
BLUE, BRONZE = glass("597686"), glass("697981")
STEEL, LOUVER = metal("878480"), metal("6f7372")
INK, CLEAR = silvered("283b48"), glass("405661")
RAIL, DARK = glass("82979d"), glass("293d49")
LOW, PITCH, LEVEL = 5.68, 3.34, 6.22
TOP, LEDGE = LOW+26*PITCH, LEVEL+11*PITCH
TALL = (-9.06, -23.07, 8.14, 20.91)
LONG = (16.8, 2.71, 66.08, 20.89)


def interp(a, b, t):
    return tuple(u+(v-u)*t for u, v in zip(a, b))


def screen(m, a, b, z, h, color):
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), color)


def face(box, side, x, r):
    a, b, c, d = box
    # Travel anticlockwise, looking out from the building.
    return ((a+x, b-r), (c+r, b+x), (c-x, d+r), (a-r, d-x))[side]


def rectangle(m, box, side, lo, hi, r, z, h, color):
    screen(m, face(box, side, lo, r), face(box, side, hi, r), z, h, color)


def recess(tower, side, i, j):
    # Charcoal recesses pick out small groups within the much paler frame.
    if not tower:
        return side == 2 and i >= 9 and 4 <= j <= 7
    if side == 3:
        return (16 <= i <= 18 and 3 <= j <= 6) or (5 <= i < 14 and j == 7)
    if side == 1:
        return (19 <= i <= 20 and j < 5) or (5 <= i <= 15 and j == 4)
    if side == 0:
        return (20 <= i <= 21 and j >= 2) or (8 <= i <= 14 and j == 2)
    return i < 7 and j == 3


def grid(m, tower, side, bays):
    box = TALL if tower else LONG
    base, count = (LOW, 26) if tower else (LEVEL, 11)
    dim = 1 if side%2 else 0
    span = box[dim+2]-box[dim]
    w = span/bays
    for i in range(count):
        z = base+PITCH*i
        for j in range(bays):
            if tower and side == 1 and j > 8:
                continue  # the projecting stair core
            left, right = w*j, w*(j+1)
            cut = recess(tower, side, i, j)
            blind = ((side == 0 and j == 3 and tower and i < 18)
                     or (tower and side == 3 and j in (2, 8) and i < 13))
            seed = 41*j+23*i+side*37+17*tower
            occupied = (seed*seed+17*side*j+i*i*7+i*11)%91 < 8
            color = ROOM if occupied else INK if cut else BLUE if (i+j+side)%4 else BRONZE
            if blind:
                color = RETURN
            inset = .24 if j%3 == 1 else .37
            x0, x1 = left+inset, right-.24
            if cut:
                rectangle(m, box, side, left, right, .077, z, PITCH, SHADOW)
            if not m.detail:
                rectangle(m, box, side, x0, x1, .145, z+.49, 2.39, color)
                continue
            rectangle(m, box, side, x0-.11, x1+.11, .103, z+.37, 2.65,
                      SOFFIT if not cut else DARK)
            rectangle(m, box, side, x0, x1, .149, z+.48, 2.43, color)
            if not blind:
                part = x0+(x1-x0)*(.36 if j%2 else .54)
                rectangle(m, box, side, part-.051, part+.051, .206, z+.46, 2.48, SHADOW)
                rectangle(m, box, side, x0, x1, .196, z+1.22, .076, STEEL)
        if m.detail:
            end = span if not (tower and side == 1) else 9*w
            rectangle(m, box, side, 0, end, .107, z, .23, LIGHT)
    if m.detail:
        for j in range(1, bays):
            if tower and side == 1 and j > 8:
                continue
            a = face(box, side, w*j, .071)
            m.box(*a, base, .19, .19, count*PITCH, SAND)


def loggias(m):
    # Open paired end bays form vertical slots. Narrow terraces are retained
    # in the overview, including the long recessed southwest corner.
    for s, x in ((-1, -8.31), (1, 7.41)):
        for sign, y in ((-1, -22.32), (1, 20.16)):
            if s == 1 and sign == 1:
                continue
            outer = x+s*1.19
            a, b = (outer, y-1.04), (outer, y+1.04)
            screen(m, a, b, LOW, TOP-LOW, SHADOW)
            for i in range(26):
                z = LOW+PITCH*i
                stripe = s < 0 and sign < 0 and i >= 16
                if m.detail:
                    pa, pb = (outer+s*.066, y-1.03), (outer+s*.066, y+1.03)
                    screen(m, pa, pb, z+.29, PITCH-.31, INK if stripe else DARK)
                if not stripe:
                    if m.detail:
                        m.box(x, y, z, 2.65, 2.72, .24, RIM, top=SAND)
                    else:
                        screen(m, a, b, z, .34, LIGHT)
                        screen(m, (x-1.28, y+sign*1.29), (x+1.28, y+sign*1.29), z, .34, LIGHT)
                if m.detail:
                    screen(m, (x-1.05, y+sign*1.17), (x+1.05, y+sign*1.17),
                           z+.26, .98, RAIL if not stripe else DARK)


def west(m):
    m.box(-.46, -1.08, LOW, 17.2, 43.98, TOP-LOW, SAND, top=SOFFIT)
    for side, count in enumerate((5, 12, 5, 12)):
        grid(m, True, side, count)
    loggias(m)
    # A projecting concrete blade on the east face rises above the roof deck.
    m.box(11.01, 14.14, 0, 5.91, 14.56, 100, BLADE, top=SOFFIT)
    m.box(11.05, 6.81, LOW, 4.78, .21, 93.37, SHADOW)
    m.box(0, -1.07, TOP, 19.17, 44.92, .52, RETURN)
    m.box(-.26, -1.27, TOP+.52, 13.88, 39.11, 2.67, CLEAR, top=SOFFIT)
    for x in (-8.99, 8.21):
        for j in range(0, 13, 1 if m.detail else 2):
            m.box(x, -23.04+j*3.66, TOP+.52, .36, .36, 2.84, LIGHT)
    m.box(0, -1.07, TOP+3.28, 19.21, 45.08, .4, LIGHT, top="b2aca4")
    if not m.detail:
        return
    for y in (-21.99, 20.97):
        for i in range(5):
            m.box(-7.5+i*3.72, y, TOP+.44, .31, .37, 2.96, LIGHT)
    for y in (-13, -6.71, 2.2, 9.85):
        m.box(2.3, y, TOP+3.68, 4.68, 3.96, .67, LOUVER, top=RETURN)
    for i in range(6):
        m.box(-4.66, -8.34+i*3.02, TOP+3.68, 3.24, 1.84, .86, CONCRETE)
    m.light(.4, -21.76, TOP+2.32, 10.85, "ffbc67")


def east(m):
    m.box(41.44, 11.8, LEVEL, 49.28, 18.18, LEDGE-LEVEL, LIGHT, top=RETURN)
    for side, count in enumerate((13, 5, 13, 5)):
        grid(m, False, side, count)
    m.box(68.12, 11.62, 0, 4.37, 10.27, 50.3, PIER, top=SOFFIT)
    m.box(66.56, 5.69, LEVEL, 1.08, 1.74, 40.75, DARK)
    m.box(15.34, 14.99, LEVEL, 3.15, 10.42, LEDGE-LEVEL+.52, DARK)
    m.box(41.45, 11.81, LEDGE, 49.9, 18.87, .43, RIM, top=STONE)
    m.box(35.35, 12.17, LEDGE+.43, 33.26, 12.86, 3.91, CLEAR, top=LIGHT)
    m.box(35.35, 12.17, LEDGE+4.34, 33.68, 13.4, .32, SAND)
    for i in range(11):
        z = LEVEL+i*PITCH
        light = ROOM if i%3 != 1 else CLEAR
        screen(m, (14.09, 20.28), (16.83, 20.28), z+.22, 2.81, light)
        screen(m, (14.09, 9.66), (16.83, 9.66), z+.22, 2.81, light)
        screen(m, (66.08, 4.76), (67.08, 4.76), z+.36, 2.67, light)
    if m.detail:
        for j in range(9):
            m.box(19.39+3.99*j, 5.53, LEDGE+.4, .23, .58, 4.12, RIM)
        for j in range(5):
            m.box(22.53+j*5.87, 14.43, LEDGE+4.66, 3.23, 3.5, .97, LOUVER)
        for j in range(3):
            m.box(55.38, 5.63+3.69*j, LEDGE+.43, 4.63, 2.22, 1.14, CONCRETE, top=BELT)
        m.box(63.42, 4.56, LEDGE+.42, .26, .26, .31, glow("ff5a3f"))


def storefront(m, x0, x1, y, count, canopy):
    step = (x1-x0)/count
    for j in range(count):
        left = x0+j*step
        screen(m, (left+.13, y), (left+step-.13, y), .29, 3.27, SHOP if j%4 == 2 else CLEAR)
        if m.detail:
            for x in (left+.13, left+step*.51):
                m.box(x, y, .18, .12, .13, 3.57, STEEL)
            if canopy and j%4 in (1, 2):
                m.box(left+.5*step, y-.68, 3.34, step-.13, 1.51, .27, "ae3c35")


def promenade(m):
    # The public steps, canal and separate low pavilion south of the plaza
    # remain outside this L-shaped base.
    main = [(-11.47, -24.71), (10.81, -24.71), (10.81, -7.72),
            (45.61, -7.72), (52.73, -17.94), (72.33, -17.94),
            (72.33, 22.13), (-9.44, 22.13)]
    m.prism(main, 0, .23, PIER, cap="bdb8aa")
    m.box(.25, -.79, .23, 18.76, 41.38, LOW-.23, PIER)
    m.box(.31, -1.26, LOW-.61, 19.69, 46.56, .61, CONCRETE, top=STONE)
    m.box(42.46, 11.65, .23, 56.41, 19.22, LEVEL-.23, PIER)
    m.box(42.54, 11.46, LEVEL-.52, 58.28, 20.75, .52, CONCRETE, top=STONE)
    m.box(30.42, -2.21, .23, 36.63, 8.76, 3.91, PIER)
    m.box(30.31, -2.71, 4.14, 37.59, 9.76, .45, SHADOW, top=RETURN)
    m.box(61.51, -6.64, .23, 18.84, 18.75, 3.99, PIER)
    m.box(61.51, -6.77, 4.22, 19.14, 19.99, .4, SHADOW, top=STONE)
    m.box(59.35, -4.21, 4.62, 14.72, 12.18, 2.97, DARK)
    m.box(59.35, -4.21, 7.59, 15.38, 12.61, .37, CONCRETE)
    storefront(m, -8.93, 9.21, -21.57, 5, True)
    storefront(m, 12.53, 47.61, -6.69, 8, True)
    storefront(m, 52.67, 70.56, -16.11, 5, False)
    for x in (-8.77, -.82, 8.99):
        m.box(x, -23.32, .23, .59, .72, LOW-.84, PIER)
    if not m.detail:
        return
    for i in range(13):
        x = 16.12+4.34*i
        m.box(x, 21.37, .23, .54, .54, LEVEL-.75, STONE)
        screen(m, (x, 21.38), (x+3.65, 21.38), .33, 3.48, SHOP if i%5 == 2 else DARK)
    m.box(30.53, -7.25, 4.58, 37.5, .13, 1.05, RAIL)
    for j in range(7):
        x = 53.25+2.24*j
        m.box(x, -10.38, 4.62, .12, .21, 2.97, STEEL)
    for x, y in ((-3.72, -23.42), (19.67, -7.01), (36.85, -7.1), (62.98, -17.04)):
        m.light(x, y, 3.21, 8.33, "ffd499")


def build(m):
    promenade(m)
    west(m)
    east(m)
