"""Torre Amatis · Santa Catarina, Nuevo León. Terrain study for city integration."""
from math import radians

from art import ashlar, glass, glow, leaf, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='Torre Amatis',
    at=[-100.43790383, 25.65963753],
    angle=9.44,
    group='building',
    anchor=[5.65, 28, 28.5],
    view=[0.41, 4.02, 8.43, 18.84, 53, 110],
    detail=79,
    replace=[[[-27.05, -40.45], [15.75, -40.45], [15.75, -15.55], [-27.05, -15.55]],
     [[-6.246, 3.633], [14.72, 2.447], [17.546, 52.367], [-3.42, 53.553]],
     [[-6, -15.55], [15, -15.55], [15, -2], [12, -2], [12, 3.1], [-4, 3.1], [-4, -2],
      [-6, -2]]],
)


# One datum for the four downhill levels and the two seven-storey pavilions.
DECK, FIRST, PITCH = 4.27, 7.83, 3.18
LID = FIRST + 6 * PITCH
NORTH = (5.65, 28, 21, 50, radians(-3.24))
SOUTH = (-5.65, -28, 42.8, 24.9, 0)
FRAME, REVEAL, RIM = "928477", "695e55", "c4b8a6"
IVORY, BONE, CLAY = "dfd9ca", "cdc5b4", "bdab91"
TAUPE, BRONZE = "968269", "63564c"
ROOF, VENT, COPING = "b7b1a7", "686765", "d8cfc0"
FIELD, ROCK = ashlar("ab9173"), ashlar("c7ad8e")
IRON = metal("584f48")
LUFF = silvered("43565a")
GUARD = silvered("70878a")
SHADE = "3d3936"
PALETTE = [glass(c) for c in ("587277", "51686b", "374d55", "728886", "384f53")]
HOME = [warm(c) for c in ("ebc699", "d2ae85", "f1cb9c")]


def pane(j, k, side):
    v = (7 + j * j + j * (9 + k * 7) + k * k * 5 + 3 * side) % 53
    return HOME[v % 3] if v < 8 else PALETTE[v % 5]


def face(m, side, w):
    # A solid border wraps the bay stacks. Glazing is set back at balconies.
    span = w.length
    center = span * .5
    bays = (16 if span > 44 else 14 if span > 34 else 7 if span > 20 else 6)
    width = (span - 1.28) / bays
    balcony = (2, 7, 12) if bays == 16 else (1, 6, 11) if bays == 14 else (1, bays - 2)
    blank = (4, 10) if bays > 9 else (3,)
    w.box(center, FIRST - .34, span + .18, 1.02, .45, FRAME, .32)
    for s in (.22, span - .22):
        w.box(s, FIRST - .3, .67, 1.13, LID - FIRST + .71, FRAME, .37)
    w.box(center, LID - .04, span + .3, 1.27, .77, FRAME, .41, RIM)
    for j in range(bays):
        s = .64 + (j + .5) * width
        if j in balcony:
            w.panel(s, FIRST, width - .08, LID - FIRST, SHADE, .064)
            w.box(s - width * .48, FIRST, .19, .92, LID - FIRST, REVEAL, .4)
            for k in range(6):
                z = FIRST + k * PITCH
                if m.detail:
                    w.panel(s + .15, z + .24, width * .69, 2.54, pane(j, k, side), .11)
                    w.box(s, z, width - .06, 1.2, .2, TAUPE, .49, CLAY)
                    w.panel(s, z + .21, width - .15, .85, GUARD, 1)
                    w.panel(s, z + 1.04, width - .15, .08, IRON, 1.03)
                else:
                    w.panel(s, z + .17, width - .14, .94, GUARD, .73)
            continue
        if j in blank:
            w.box(s, FIRST, width + .04, .48, LID - FIRST, TAUPE if j == 10 else CLAY, .22)
            continue
        # The tall pale fins alternate sides in vertical pairs.
        offset = 1 if (j + side) % 3 == 0 else -1
        w.box(s + offset * width * .303, FIRST, width * .398, .4, LID - FIRST,
              BONE if (side + j) % 3 else IVORY, .26)
        if not m.detail:
            w.panel(s - offset * width * .16, FIRST + .09, width * .6,
                    LID - FIRST - .26, PALETTE[(j + side) % 5], .19)
            for k in (1, 3, 5):
                if (4 * j + k + side) % 7 < 2:
                    w.panel(s - offset * width * .16, FIRST + k * PITCH + .53,
                            width * .58, 2.24, HOME[(j + k) % 3], .23)
            continue
        for k in range(6):
            z = FIRST + k * PITCH
            q = (k // 2 + j + side) % 4
            u = s - offset * width * .17
            w.panel(u, z + .13, width * .61, PITCH - .25, pane(j, k, side), .11)
            w.panel(u - .19, z + .15, .068, PITCH - .29, IRON, .17)
            if q in (1, 3):
                w.panel(u, z + .17, width * .62, .78 if q == 1 else .46, IVORY, .22)
            w.panel(u, z + 2.39, width * .59, .073, IRON, .21)
        for k in (0, 2, 4):
            q = (j * 3 + k // 2 + side) % 5
            if q < 3:
                u = s - offset * width * .428
                w.box(u, FIRST + k * PITCH + .04, width * .15, .43, 2 * PITCH - .07,
                      IVORY if q else BONE, .27)


def roof(m, mass):
    x, y, dx, dy, a = mass
    m.box(x, y, LID, dx - .34, dy - .34, .42, RIM, a, ROOF)
    for wall in m.walls(rectangle(x, y, dx - .13, dy - .13, a)):
        wall.box(wall.length / 2, LID + .3, wall.length, .23, .44, RIM, 0, COPING)
    horiz = dx > dy
    w = 8.2 if horiz else 4.7
    d = 4.7 if horiz else 8.2
    m.box(x, y, LID + .41, w, d, 1.41, FRAME, a, COPING)
    if not m.detail:
        return
    m.box(x, y, LID + 1.82, w + .22, d + .22, .13, BONE, a, CLAY)
    for n in (-1, 1):
        px, py = (x + n * 7, y + 1.1) if horiz else (x - 1.4, y + n * 8)
        m.box(px, py, LID + .42, 3.3, 2.3, .78, VENT, a, RIM)
        for j in range(2):
            m.column(px - .67 + 1.35 * j, py, LID + 1.2, .49, .1, IRON, 8)
        m.box(px, py - 3.46, LID + .42, 3.65, .9, .29, TAUPE, a, BONE)


def lower(m, mass, number):
    x, y, dx, dy, a = mass
    bottom = -12.25 if number else -3.51
    m.box(x, y, bottom, dx - 1.16, dy - 1.16, DECK - bottom, FIELD, a)
    m.box(x, y, DECK, dx - 1.19, dy - 1.19, FIRST - DECK, BRONZE, a)
    m.box(x, y, FIRST, dx - 1.45, dy - 1.45, LID - FIRST, REVEAL, a)
    for side, w in enumerate(m.walls(rectangle(x, y, dx - 1.45, dy - 1.45, a))):
        face(m, side + 4 * number, w)
        # Recessed ground-floor windows under an overhanging horizontal band.
        count = max(4, round(w.length / 3.65))
        pitch = w.length / count
        for j in range(count):
            s = pitch * (j + .5)
            w.panel(s, DECK + .16, pitch - .32, 2.86, pane(j + 1, 3, number + side), .19)
            if m.detail:
                w.box(s + pitch * .48, DECK, .28, .61, FIRST - DECK, BONE, .29)
                w.panel(s - .68, DECK + .16, .11, 2.86, IRON, .22)
        if not number:
            if side == 3:
                w.panel(w.length / 2, 1.5, w.length - 4, 1.13, SHADE, .21)
            continue
        # North parking levels disappear one by one on the climb back to the street.
        if side == 0:
            continue
        for k, z in enumerate((-5.82, -2.27, .97)):
            for j in range(count):
                s = pitch * (j + .5)
                northing = w.xy(s)[1]
                if northing < (38, 24, 12)[k]:
                    continue
                w.panel(s, z, pitch - .73, 2.45, pane(j, k, side), .21)
                if m.detail:
                    w.panel(s, z + 1.74, pitch - .71, .11, IRON, .245)
                    w.panel(s + .32, z, .115, 2.45, BRONZE, .247)
                    w.box(s + pitch * .46, z - .33, .38, .34, 3.34, CLAY, .22)
        for k, z in enumerate((-6.2, -2.82, .57, 3.98)):
            stop = (36, 21, 10, 4)[k]
            if side == 2:
                w.box(w.length / 2, z, w.length, .55, .31, RIM, .25)
            else:
                length = 51.7 - stop
                u = w.length - length / 2 if side == 1 else length / 2
                w.box(u, z, length, .51, .34, RIM, .21)
        if side == 2 and m.detail:
            w.panel(w.length * .5, -8.11, w.length * .7, .6, REVEAL, .24)
    roof(m, mass)


def lobby(m):
    # South entry faces the upper bend of 11 de Enero. Recess the threshold
    # a little and carry ten treads down the measured crossfall.
    x = -4.7
    m.box(x, -40.28, 1.74, 5.44, 1.37, 2.55, ROCK, top=BONE)
    for j in range(10):
        # The last tread meets a 40 cm crossfall. Taper this difference
        # out over the flight to keep the upper landing nearly level.
        lo, hi = x - 1.875, x + 1.875
        outer, inner = -41.205 - j * .28, -40.915 - j * .28
        zl = 4.112 - j * .179
        zr = 4.144 - j * .137
        a, b = (lo, outer, zl), (hi, outer, zr)
        c, d = (hi, inner, zr), (lo, inner, zl)
        m.quad(a, b, c, d, IVORY)
        m.quad((lo, outer, 1.54), (hi, outer, 1.54), b, a, CLAY)
        m.quad((hi, outer, 1.54), (hi, inner, 1.54), c, b, CLAY)
        m.quad((lo, inner, 1.54), (lo, outer, 1.54), a, d, CLAY)
    for side in (-1, 1):
        m.box(x + 2.51 * side, -40.11, 1.68, .72, 1.41, 5.97, ROCK)
        m.box(x + 1.49 * side, -39.98, 4.27, .83, .25, 2.97, LUFF)
    for q in (-.53, .53):
        m.box(x + q, -40, 4.27, 1.01, .21, 2.97, HOME[1])
    m.box(x, -40.79, 7.28, 6.38, 2.58, .26, BRONZE, top=FRAME)
    m.box(x, -41.94, 7.22, 5.63, .09, .07, glow("ffc591"))
    m.light(x, -40.91, 6.76, 5.6, "ffbc81")
    if m.detail:
        for side in (-1, 1):
            for j in range(3):
                m.box(x + side * (3.94 + j * .74), -40.16, 2.01, .38, .83,
                      5.45, FRAME)
            m.box(x + side * .17, -40.13, 5.09, .07, .07, 1.01, IRON)


def link(m):
    # The bridge floor lines up with the fifth level on the north side.
    # Leave the open-air path under the roof and the stepped terrace visible.
    m.box(4.38, -6.1, -3.36, 17.18, 19.6, 7.31, FIELD)
    m.box(3.17, -6.39, 3.93, 22.48, 20, .34, CLAY, top=IVORY)
    m.box(-6.18, -8.02, -3.71, 4.18, 15.47, 7.73, ROCK)
    m.box(-6.17, -8.07, 4.02, 4.36, 15.51, .25, RIM, top=BONE)
    m.box(9.31, -6.03, 7.34, 5.53, 19.21, .48, BRONZE, top=RIM)
    for yy in (-13.45, -6.7, .83):
        for xx in (6.98, 11.57):
            m.box(xx, yy, DECK, .82, 1.42, 3.07, ROCK)
        m.box(12.97, yy, 7.14, 4.3, .33, .35, FRAME)
        m.light(9.34, yy, 6.72, 4.04, "ffcf93")
        if m.detail:
            m.box(9.32, yy, 7.29, 2.85, .14, .08, glow("ffd3a9"))
    # Dark garage opening on the descending eastern side.
    m.quad((13.07, -9.43, 1.56), (13.07, -2.07, .23),
           (13.07, -2.07, 3.79), (13.07, -9.43, 3.79), SHADE)
    for y in (-10.1, -1.5):
        m.box(13.64, y, -.87, 2.03, 1.32, 4.76, FIELD)
    m.box(14, -5.77, 3.79, 2.63, 10.5, .4, FRAME, top=RIM)
    m.light(13.82, -5.77, 3.46, 4.9, "f8ba7e")
    if m.detail:
        for j in range(11):
            m.box(14.03, -9.12 + .68 * j, 3.64, 2.28, .14, .17, BRONZE)
    for x in (5.93, 13.51):
        m.box(x, -6.2, DECK, .11, 17.34, .98, GUARD)
        if m.detail:
            m.box(x, -6.2, DECK + .98, .14, 17.36, .08, IRON)
    # Water returns around the projecting edge at the garden face.
    m.box(-7.2, -8, 3.42, 4.36, 13.47, .93, "3889a5", top="4d9bba")
    m.box(-7.16, -8, 4.35, 4.24, 13.27, .076, water("329fc0"))
    m.box(-4.82, -8, 4.27, .54, 13.42, .15, IVORY)
    m.light(-7.55, -7.95, 4.65, 7.3, "72bef0")
    for y in (-13.7, -10.22, -3.55):
        m.box(-1.87, y, DECK, 1.99, 1.34, .33, TAUPE, top=BONE)
        if m.detail:
            m.box(-2.71, y, 4.6, .36, 1.33, .24, BONE)
    for py in (-11.5, -6.64):
        m.box(3.17, py, DECK, 1.06, 3.61, .54, BONE)
        m.box(3.17, py, DECK + .54, .97, 3.48, .64, leaf("668664"))
    m.box(2.97, .92, DECK, 4.69, 1.7, .56, CLAY)
    m.box(2.97, .92, DECK + .56, 4.39, 1.43, .59, leaf("769063"))
    if m.detail:
        for j in range(9):
            m.box(13.52, -11.51 + j * 1.61, DECK, .125, .1, 1, IRON)
        for j in range(5):
            m.box(3.15, -13.36 + j * .46, 7.03, 7.41, .17, .35, FRAME)
        for x in (.25, 5.84):
            m.box(x, -12.73, DECK, .35, .4, 2.76, BRONZE)
        m.light(2.91, -12.82, 6.61, 4.33, "ffbb80")


def build(m):
    lower(m, SOUTH, 0)
    lower(m, NORTH, 1)
    link(m)
    lobby(m)

