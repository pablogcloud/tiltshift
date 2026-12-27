"""Torre 411 · Monterrey, Nuevo León."""
from art import metal, silvered, warm


PLACE = dict(
    name='Torre 411',
    at=[-100.32310593, 25.66641812],
    angle=-11.15,
    group='building',
    view=[1.14, 2.95, 51.21, 18.32, 59, 40],
    detail=116,
    replace=[[[-34.12, -16.32], [-17.48, -16.32], [-17.48, -17.15], [17.48, -17.15], [17.48, -16.32],
      [34.12, -16.32], [34.12, 17.12], [-34.12, 17.12]]],
    lot={'ground': [[-35.32, -17.2], [-18.5, -17.2], [-18.5, -18.58], [18.5, -18.58],
                [18.5, -17.2], [35.32, -17.2], [35.32, 18.52], [-35.32, 18.52]],
     'surface': 'plaza'},
    anchor=[0.0, 0.0, 107.3],
)


# A common square frame rises through the six parking decks, hotel and offices.
PIER, STONE, EDGE = "c2b9aa", "d8d0c2", "99948b"
DECK, SOLID, DARK = "aaa39a", "776f68", "3d3d3c"
LOUVER, RAIL = metal("54585a"), metal("adaea8")
BLUE, NIGHT = silvered("315469"), silvered("233e52")
BELT, SPANDREL = silvered("4e6270"), silvered("586b78")
WARM, LOBBY = warm("4a5e67"), warm("846f55")
BAY = 4.14
SHAFT = 16.57
HOTEL, OFFICE, ROOF = 25.4, 61.4, 100.55


def turn(side, s, r):
    # Look outwards from the centre. Side 0 faces Constitución.
    return ((s, -r), (r, s), (-s, r), (-r, -s))[side]


def panel(m, side, s, r, z, w, h, color):
    x, y = turn(side, s-w/2, r)
    u, v = turn(side, s+w/2, r)
    m.quad((x, y, z), (u, v, z), (u, v, z+h), (x, y, z+h), color)


def beam(m, side, s, r, z, w, d, h, color):
    x, y = turn(side, s, r)
    if side % 2:
        w, d = d, w
    m.box(x, y, z, w, d, h, color)


def blades(m, side):
    # Narrowing profiles extend above the open lintels at the four corners.
    for j in range(8):
        s = (j-3.5)*BAY

        def profile(w, inner, outer):
            return [turn(side, s+dx*w/2, r) for dx, r in
                    ((-1, outer), (1, outer), (1, inner), (-1, inner))]

        base = profile(.86, 14.75, 17.98)
        head = profile(.43, 14.4, 17.86)
        if m.detail:
            shoulder = profile(.69, 15.61, 17.93)
            upper = profile(.48, 15.92, 17.81)
            m.sides(base, 0, shoulder, HOTEL, PIER)
            m.sides(shoulder, HOTEL, upper, ROOF-.4, PIER)
            m.prism(upper, ROOF-.4, 107.3, STONE, roof=head)
            for i in range(1, 19):
                z = HOTEL + (ROOF-HOTEL)*i/19
                panel(m, side, s, 17.965, z, .69-.2*i/19, .064, EDGE)
        else:
            m.prism(base, 0, 107.3, PIER, roof=head)


def glazing(m, side):
    # The darker bank plinth gives way to two systems of spandrels.
    for i in range(6):
        z = 5.8+i*3.15
        panel(m, side, 0, 16.25, z, 32.44, .58, BELT)
        if m.detail:
            panel(m, side, 0, 16.29, z+.52, 32.44, .1, LOUVER)
            for j in range(17):
                panel(m, side, (j-8)*1.88, 16.32, z+.59, .097, 2.56, BELT)
    for i in range(18):
        upper = i >= 9
        h = (ROOF-OFFICE)/9 if upper else (OFFICE-HOTEL)/9
        z = OFFICE+(i-9)*h if upper else HOTEL+i*h
        band = 1.22 if upper else 1.15
        hue = SPANDREL if upper else BELT
        panel(m, side, 0, SHAFT+.033, z+h-band, 2*SHAFT, band, hue)
        if m.detail:
            if (i+side) % 3 == 1:
                panel(m, side, 0, SHAFT+.032, z, 2*SHAFT, h-band, BLUE)
            panel(m, side, 0, SHAFT+.074, z+h-.105, 2*SHAFT, .103, LOUVER)
            panel(m, side, 0, SHAFT+.063, z+h-band, 2*SHAFT, .09, EDGE)
        for j in range(-3, 4):
            # Explicit small groups of rooms, identical in the distant view.
            if side == 2 and upper and j == 0:
                panel(m, side, 0, SHAFT+.103, z, BAY-.45, h, BELT)
                for x in (-1.28, 1.28):
                    panel(m, side, x, SHAFT+.166, z+1.23, .91, 1.37, NIGHT)
                continue
            occupied = ((i*7+side*5+j*3) % 19 == 3 or
                        (i == 16 and j in (-2, 0, 2) and side in (0, 3)))
            if occupied:
                panel(m, side, BAY*j, SHAFT+.115, z+.21, 2.94, h-band-.44, WARM)
            if m.detail:
                for k in (-1, 1):
                    panel(m, side, BAY*j+k*.72, SHAFT+.168,
                          z+.07, .087, h-band-.07, LOUVER)
    # A small terrace breaks the front ribbon at the hotel/office transition.
    if side in (0, 1):
        s = 11.42 if side == 0 else -11.42
        panel(m, side, s, SHAFT+.12, OFFICE-.86, 10.24, .86, DARK)
        beam(m, side, s, SHAFT+.26, OFFICE, 10.32, .95, .36, STONE)
    beam(m, side, 0, 16.61, HOTEL-.51, 33.31, .69, .51, EDGE)
    if m.detail:
        for dz in (-.37, -.14):
            beam(m, side, 0, 16.94, HOTEL+dz, 33.7, .27, .088, RAIL)


def crown(m, side):
    # Open beam ring. The screen is largely transparent to the sky.
    beam(m, side, 0, 16.19, 104.09, 33.12, .72, 1.63, PIER)
    beam(m, side, 0, 16.14, 103.98, 32.04, .74, .124, warm("ac9166"))
    for j in (-1, 1):
        beam(m, side, j*16.16, 16.19, ROOF, .82, .72, 3.55, PIER)
    for j in (-2, 0, 2):
        m.light(*turn(side, j*4.68, 17.04), 103.82, 9.7, "ff9c2a")
    # Short amber grazers at each exposed bay pick out the inner beam faces.
    for j in range(-3, 4):
        beam(m, side, j*BAY, 16.61, 104.15, 3.64, .135, .98, warm("b5a48d"))
        panel(m, (side+2) % 4, j*BAY, -15.73, 104.1, 3.62, .89, warm("ae9470"))
    if m.detail:
        beam(m, side, 0, 16.07, ROOF, 32.48, .24, .51, STONE)


def roof(m):
    m.box(0, 0, ROOF, 10.4, 11.8, 2.64, EDGE, top=STONE)
    m.box(0, -.18, ROOF+2.64, 10.78, 11.81, .35, STONE)
    for sign in (-1, 1):
        m.box(sign*8.36, 0, ROOF, 3.52, 22.92, .75, PIER, top=STONE)
        if m.detail:
            m.box(sign*12.6, -.15, ROOF, 1.07, 21.72, .23, STONE)
            m.box(0, sign*6.08, ROOF+.46, 9.49, .53, 1.9, LOUVER)
            for j in range(-3, 4):
                m.box(sign*8.36, j*3.11, ROOF+.75, 2.86, 2.46, .15, EDGE)
                for n in (-1, 0, 1):
                    m.box(sign*8.36, j*3.11+n*.58, ROOF+.9, 2.49, .27, .12, LOUVER)


def wing(m, sign):
    # Separate the open ends of the parking decks from each solid ramp screen.
    cx = sign*25.6
    side = 1 if sign > 0 else 3
    m.box(sign*34.11, .46, 0, .74, 15.5, 24.94, EDGE, bottom=False)
    m.box(sign*22.51, .28, 0, 8.83, 29.36, 5.61, SOLID, bottom=False)
    for end in (0, 2):
        axis = sign*(1 if end == 0 else -1)
        panel(m, end, axis*22.51, 14.53 if end == 0 else 15.04, .17,
              8.59, 5.14, BLUE)
        beam(m, end, axis*33.39, 14.64, 0, .88, 1.29, 24.38, PIER)
        beam(m, end, axis*30.21, 11.43, 0, 5.88, 10.33, .115, SOLID)
        if m.detail:
            for edge in (27.37, 33.04):
                beam(m, end, axis*edge, 11.45, .11, .19, 10.52, .15, STONE)
        if m.detail:
            for n in range(6):
                beam(m, end, axis*(18.32+1.71*n), 14.73 if end == 0 else 15.22,
                     .14, .155, .33, 5.27, RAIL)
            beam(m, end, axis*30.31, 12.71, 4.87, 6.28, .43, .17, WARM)
    for i in range(7):
        z = 5.45+i*3.15
        top = i == 6
        thick = 1.01 if top else .44
        m.box(cx, .46, z, 17.36, 33.91, thick, DECK, top=EDGE if top else SOLID)
        m.box(sign*16.72, .32, z+.032, 1.25, 32.15, thick-.026, DECK, top=EDGE)
        for end in (0, 2):
            r = 16.54 if end == 0 else 17.49
            s = cx if end == 0 else -cx
            beam(m, end, s, r, z-.09, 17.52, .37, thick+.1 if top else .92, PIER)
            if not top and m.detail:
                beam(m, end, s, r-.06, z+.86, 17.5, .14, .13, EDGE)
                beam(m, end, s, r-.34, z+1.35, 16.9, .097, .1, RAIL)
                for j in (-2, -1, 0, 1, 2):
                    beam(m, end, s+j*3.32, r-.34, z+.93, .11, .12, .48, RAIL)
            if not top and (i+end+sign) % 5 == 1:
                beam(m, end, s, r-1.06, z+2.77, 6.35, .47, .16, WARM)
                m.light(*turn(end, s, r-.93), z+2.46, 5.1, "ffc57c")
        if top:
            break
        if m.detail:
            # Scissoring car ramps between decks, behind the side screens.
            a = z+.36
            b = a+3.15
            if i % 2:
                a, b = b, a
            u, v = cx-4.86, cx+4.86
            m.quad((u, -9, a), (v, -9, a), (v, 9, b), (u, 9, b), DECK)
            for j in (-1, 1):
                beam(m, side, j*11.8, 34.12, z+.35, 8.32, .51, .66, DECK)
        else:
            m.box(cx, .41, z+.4, 14.9, 29.43, 2.76, DARK)
    if m.detail:
        for j in (-1, 1):
            m.box(cx, .46+j*16.66, 25.36, 17.21, .29, .51, PIER, top=STONE)
        m.box(sign*34.08, .46, 25.36, .37, 33.1, .51, PIER, top=STONE)
        for j in (-1, 1):
            beam(m, side, 9.98*j, 33.46, 0, .73, .88, 24.44, DECK)
            for n in range(7):
                panel(m, side, .3*(n-3)+j*3.22, 34.57, 17.2, .166, 1.05, RAIL)
        for j in range(1, 6):
            beam(m, side, -.82, 34.51, j*4.08, 12.96, .11, .065, DECK)


def arcade(m):
    # The open strip just beside the elevator core links the two streets.
    m.box(-4.06, 0, 0, 16.12, 30.44, 5.91, NIGHT, bottom=False)
    m.box(12.86, 0, 0, 6.62, 30.44, 5.91, BLUE, bottom=False)
    m.box(0, 0, 5.43, 34.55, 32.91, .48, PIER)
    for end in (0, 2):
        sign = 1 if end == 0 else -1
        for mid, w in ((-4.06, 15.95), (12.86, 6.46)):
            x = sign*mid
            panel(m, end, x, 15.28, .18, w, 5.06, LOBBY)
            beam(m, end, x, 15.92, 4.72, w+.41, 1.51, .32, EDGE)
            if m.detail:
                beam(m, end, x, 15.41, 3.87, w+.14, .22, .19, RAIL)
                for j in range(9):
                    beam(m, end, x+w*(j-4)/8, 15.39, .03, .12, .20, 4.73, LOUVER)
        m.light(*turn(end, -3*sign, 15.56), 3.74, 9.52, "ffc06b")
        m.light(*turn(end, 11*sign, 15.61), 3.57, 8.16, "ffe49b")


def build(m):
    arcade(m)
    for sign in (-1, 1):
        wing(m, sign)
    m.box(0, 0, 5.79, 32.42, 32.42, HOTEL-5.79, NIGHT, top=EDGE)
    m.box(0, 0, HOTEL, 2*SHAFT, 2*SHAFT, ROOF-HOTEL, NIGHT, top=DECK)
    for side in range(4):
        blades(m, side)
        glazing(m, side)
        crown(m, side)
    roof(m)
