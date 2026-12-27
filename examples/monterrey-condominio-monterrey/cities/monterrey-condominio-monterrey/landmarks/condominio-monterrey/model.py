"""Condominio Monterrey · Monterrey, Nuevo León."""
from art import metal, silvered, warm


PLACE = dict(
    name='Condominio Monterrey',
    at=[-100.31514139, 25.66807033],
    angle=-8.35,
    group='building',
    view=[-1.88, 1.74, 26.47, 18.54, 55, 62],
    detail=100,
    replace=[[[-25.3, -38.5], [24.85, -38.5], [24.85, -20.35], [23.95, -19], [23.95, 20],
      [26.35, 20], [26.35, 43.7], [-26.5, 43.7], [-26.5, 19.6], [-25.3, 18.25]]],
    lot={'ground': [[-27, -39.32], [25.95, -39.32], [26.25, -19], [25.2, -17.7], [25.2, 18.8],
                [27.75, 20.8], [27.75, 45.4], [-28.27, 45.4], [-28.27, 18.25], [-27.3, 15]],
     'surface': 'plaza'},
    anchor=[2.05, 30.4, 66.85],
)


# Deep, closely spaced blades shade the broad sides of both office wings.
STONE, SHELL, BAND = "dbd2bb", "ece5d4", "eee8da"
LIME, SAND, SMOKE = "d4c5a9", "bda88a", "60574d"
EDGE, TRACK, CAP = "8e8373", metal("686763"), "b3aea1"
COLD, BLUE = silvered("364953"), silvered("4e646c")
LOW, LOBBY = silvered("426a73"), warm("817968")


def pane(m, x, y, z, w, h, tint, side):
    u = -side * w / 2
    m.quad((x-u, y, z), (x+u, y, z), (x+u, y, z+h), (x-u, y, z+h), tint)


def flank(m, x, y, z, d, h, tint, side):
    u = side * d / 2
    m.quad((x, y-u, z), (x, y+u, z), (x, y+u, z+h), (x, y-u, z+h), tint)


def wing(m, y, w, d, bottom, top, floors, north):
    # The lower strip of glazing recedes beneath each projecting stone box.
    hx = w / 2
    walls = top - bottom
    m.box(0, y, bottom, w, d, walls, STONE, top=CAP)
    pane_height = (walls - .44) / floors
    cut = 3.04 if north else 2.62
    for face in (-1, 1):
        front = y + face * d / 2
        m.box(0, front + face * .21, bottom, cut*2, .5, walls, SHELL)
        for left, right in ((-hx+.49, -cut), (cut, hx-.49)):
            span = right - left
            axis = (left + right) / 2
            bays = 20 if north else 19
            step = span / bays
            for i in range(floors):
                elev = bottom + .16 + i*pane_height
                h = pane_height * .69
                shade = COLD if (i + int(left > 0)) % 4 else BLUE
                pane(m, axis, front + face*.035, elev, span, h, shade, face)
                # A few offices stay lit after dark. The stone is unlit.
                if (i + face + int(left > 0)) % 4 != 1:
                    j = (7*i + 2*face + (1 if north else 5)) % (bays-3)
                    pane(m, left+step*(j+1.5), front+face*.14,
                         elev+.07, step*2.96, h-.14, LOBBY, face)
                if m.detail:
                    pane(m, axis, front+face*.175, elev+h*.72, span, .082, TRACK, face)
                    m.box(axis, front+face*.27, elev+h, span, .62,
                          pane_height-h, BAND, top=LIME, bottom=True)
                else:
                    pane(m, axis, front+face*.23, elev+h, span, pane_height-h, BAND, face)
            for j in range(bays+1) if m.detail else range(0, bays+1, 3):
                x = left + step * j
                if m.detail:
                    m.box(x, front+face*.245, bottom, .134, .57, walls-.12,
                          LIME, top=STONE, bottom=False)
                else:
                    pane(m, x, front+face*.152, bottom, .3, walls-.25, SAND, face)
        m.box(0, front+face*.22, top-.43, w+.08, .74, .46, SHELL, top=STONE)
        m.box(0, front+face*.16, bottom-.36, w+.08, .61, .42, BAND)
    for side in (-1, 1):
        for i in range(1, floors):
            flank(m, side*(hx+.034), y, bottom+i*pane_height+.15, d, .096, EDGE, side)
        if m.detail:
            m.box(side*(hx-.09), y, top, .23, d, .25, BAND, bottom=False)


def penthouse(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, LIME, top=CAP, bottom=False)
    m.box(x, y, z+h-.14, w+.42, d+.42, .16, SHELL, top="aaa397")
    for side in (-1, 1):
        face = y + side*(d/2+.04)
        pane(m, x, face, z+.44, w-.9, h-1.0, SMOKE, side)
        if m.detail:
            n = int(w/.97)
            for j in range(n+1):
                u = x + (j/n-.5)*(w-.86)
                m.box(u, face, z+.41, .135, .29, h-.9, STONE, bottom=False)
            for i in (1, 2):
                pane(m, x, face+side*.09, z+.44+i*(h-1)/3, w-.9, .08, EDGE, side)


def equipment(m):
    # Offset central overrun at Padre Mier. Morelos has two smaller screens.
    penthouse(m, 2.05, 30.4, 60.05, 15.1, 9.7, 6.78)
    penthouse(m, -8.45, -30.35, 51.06, 11.4, 9.2, 5.09)
    penthouse(m, 12.7, -31.45, 51.06, 14.8, 10.45, 5.26)
    if m.detail:
        for x, y, z in [(-16, 32, 60.05), (17.1, 32, 60.05), (-19.1, -31, 51.06)]:
            m.box(x, y, z, 4.4, 3.15, 1.19, EDGE, top=STONE, bottom=False)
            for a in (-1, 1):
                m.column(x+a, y, z+1.19, .74, .18, TRACK, n=8, cap=SMOKE)


def shopfront(m, face, y, width, entrance):
    # Glazing and big piers stay behind the shaded pavement edge.
    m.box(0, y, 0, width, 1.38, 5.75, LOW, bottom=False)
    Y = y + face * .74
    for x in (-.40*width, -.12*width, .29*width):
        pane(m, x, Y, .48, 4.65, 3.79, LOBBY, face)
    if m.detail:
        for j in range(17):
            m.box((j/16-.5)*width, Y, 0, .13, .19, 5.73, TRACK, bottom=False)
        pane(m, 0, Y+face*.11, 4.2, width, .16, EDGE, face)
    for j in range(7):
        x = (j-3)*(width-.4)/6
        m.box(x, Y+face*.73, 0, .48, .53, 5.7, STONE, bottom=False)
    pane(m, entrance, Y+face*.18, .13, 4.52, 3.63, LOW, face)
    m.box(entrance, Y+face*.74, 3.76, 6.21, 2.02, .38, BAND, top=EDGE)
    for sign in (-1, 1):
        m.box(entrance+2.16*sign, Y+face*.32, 0, .22, .34, 3.79, SHELL, bottom=False)
    m.light(entrance, Y+face*1.36, 3.26, 6, "ffd8a0")


def street(m, face, y, w, d):
    # An arcade, glazed mezzanine, recessed transition, then the office block.
    outer = y + face * d / 2
    deck = 15.73 if face > 0 else 13.98
    m.box(0, y-face*1.38, 0, w-1.54, d-2.33, 6.3, SAND, bottom=False)
    shopfront(m, face, outer-face*2.34, w-1.86, -13.1 if face < 0 else 5.5)
    m.box(0, y, 5.63, w, d, 1.05, SHELL)
    m.box(0, y, 6.68, w-.25, d-.48, 3.33, LOW, bottom=False)
    if m.detail:
        for j in range(14):
            m.box((j/13-.5)*(w-.73), outer-face*.15, 6.68,
                  .16, .22, 3.36, STONE, bottom=False)
    m.box(0, y, 9.97, w, d, 1.58, SHELL)
    m.box(0, y, 11.55, w-1.12, d-1.27, deck-11.55, COLD, bottom=False)
    if m.detail:
        for j in range(20):
            m.box((j/19-.5)*(w-1), outer-face*.31, 11.5,
                  .24, .71, deck-11.43, LIME, bottom=False)
    m.box(0, y, deck-.38, w, d, .43, LIME)
    # Glazed pharmacy and retail returns at the Juárez corners.
    wall = -w/2 + .77
    span = d - 3.15
    flank(m, wall-.056, y-.87*face, .28, span, 4.8, LOW, -1)
    flank(m, wall-.119, y+face*3.42, .53, 5.92, 4.37, LOBBY, -1)
    m.box(wall-.12, y-.6*face, 4.99, 1.15, span+.84, .49, SHELL, top=EDGE)
    m.box(wall-.6, y+face*(d/2-2.95), 0, .32, .52, 5.69, SHELL, bottom=False)
    if m.detail:
        for j in range(10):
            u = y-.87*face+(j/9-.5)*span
            m.box(wall-.17, u, 0, .24, .15, 5.01, TRACK, bottom=False)
            m.box(-w/2+.044, u, 6.72, .21, .104, 3.31, EDGE, bottom=False)
        for j in range(13):
            m.box(-w/2+.19, y+(j/12-.5)*(d-.99), 11.57,
                  .76, .18, deck-11.79, SHELL, bottom=False)
        m.light(wall-.46, y+face*3.31, 4.37, 5.35, "ffc884")


def passage(m):
    # Enclosed former patio. The west cinema roof stands above the east strip.
    m.box(-.65, .42, 0, 47.85, 42.4, 14.94, SAND, top=CAP, bottom=False)
    m.box(-9.11, .29, 14.94, 33.95, 40.42, 6.94, STONE, top=CAP, bottom=False)
    m.box(-24.84, .41, 0, 1.25, 42.3, 6.66, LOW, bottom=False)
    m.box(-25.28, .45, 6.61, 1.43, 42.43, 8.35, SHELL, top=LIME)
    for y in (-13.18, 12.48):
        flank(m, -25.53, y, .65, 9.26, 4.56, LOBBY, -1)
        if m.detail:
            for j in range(-2, 3):
                m.box(-25.59, y+2*j, 0, .24, .16, 6.68, TRACK, bottom=False)
    for s in (-1, 1):
        m.box(-25.95, s*5.18, 0, 1.34, .89, 7.2, LIME, bottom=False)
    # A shallow arched hood at the entrance facing Juárez.
    n = 12 if m.detail else 6
    for j in range(n):
        v = -5.61 + 11.22*j/n
        u = -5.61 + 11.22*(j+1)/n
        a, b = 8.65-.066*v*v, 8.65-.066*u*u
        m.quad((-26.87, v, a), (-26.87, v, a+.61),
               (-26.87, u, b+.61), (-26.87, u, b), BAND)
        m.quad((-26.87, v, a+.61), (-25.85, v, a+.61),
               (-25.85, u, b+.61), (-26.87, u, b+.61), CAP)
    flank(m, -25.56, 0, .22, 9.33, 5.37, COLD, -1)
    flank(m, -25.64, 0, 4.21, 8.99, 1.13, LOBBY, -1)
    for j in range(-2, 3):
        m.box(-25.71, j*2.18, 0, .18, .14, 5.54, STONE, bottom=False)
    m.box(-25.76, 0, 3.87, .21, 9.35, .26, SHELL)
    m.light(-26.3, 0, 4.3, 7.2, "ffd195")
    if m.detail:
        for i in range(11):
            m.box(-26.02, -18.4+3.68*i, 9.9, .24, .26, 11.97, LIME, bottom=False)
        for y in (-12, -4, 4, 12):
            m.box(15.6, y, 14.94, 9.9, 2.8, .76, EDGE, top=BLUE, bottom=False)
            m.box(15.6, y, 15.69, .13, 2.84, .09, LIME)
        for y in (-12.45, 11.25):
            m.box(-9, y, 21.88, 14.1, 3.3, .7, STONE, top=TRACK, bottom=False)
    for i in range(13 if m.detail else 7):
        y = -17.7 + 35.4*i/(12 if m.detail else 6)
        m.box(23.55, y, 4.46, 1.26, .32, 10.57, STONE, bottom=False)
    m.box(23.65, .32, 14.58, 1.71, 39.38, .65, BAND, top=LIME)
    for y in (-11.2, 12.1):
        flank(m, 23.32, y, .12, 5.45, 3.81, COLD, 1)
        m.box(23.77, y, 3.88, 2.05, 6.1, .55, STONE, top=EDGE)


def build(m):
    street(m, -1, -29.04, 50.79, 18.92)
    street(m, 1, 32.43, 53.44, 23.18)
    passage(m)
    wing(m, -29.04, 50.21, 18.61, 13.98, 51.06, 9, False)
    wing(m, 32.43, 53.28, 22.78, 15.73, 60.05, 10, True)
    equipment(m)
