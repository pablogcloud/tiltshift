"""Edificio Latino · Monterrey, Nuevo León."""
from art import glass, metal, rectangle, warm


PLACE = dict(
    name='Edificio Latino',
    at=[-100.31101904, 25.67089998],
    angle=-8.25,
    group='building',
    view=[-6.75, -2.5, 53.5, 18.39, 60, -145],
    detail=108,
    replace=[[[-28.6, -9.4], [14.3, -9.4], [14.3, 14.67], [-28.6, 10.75]]],
    lot={'ground': [[-29.5, -10.15], [15.05, -10.15], [15.05, 15.7], [-29.5, 11.58]],
     'surface': 'plaza'},
    anchor=[9.61, 0.3, 109],
)


FASCIA = "e1e0d7"
BAY = "d3d3ca"
SEAM = "a5acaa"
STEEL = metal("65747c")
SILL = "69777d"
DARK = "293941"
GLASS = glass("254351")
STORE = glass("233746")
LAMP = warm("748683")
RED = "a35244"


def strip(m, wall, s, span, z, h, bays, level, face):
    # Pale slab edges and dark transoms cross both the old and new glazing.
    wall.panel(s, z, span, h, GLASS, .082)
    if m.detail:
        wall.panel(s, z-.035, span, .088, SILL, .12)
        wall.panel(s, z+h-.58, span, .55, glass("365661"), .113)
        wall.panel(s, z+h-.64, span, .084, DARK, .153)
        wall.panel(s, z+h-.04, span, .082, DARK, .157)
        wall.box(s, z-.16, span, .24, .12, FASCIA, .1)
    lo = s-span*.5
    # A few contiguous suites. Keep the ends and core opaque after dark.
    for bay in range(bays):
        a = lo+bay*span/bays
        q = (17*level+face*13+level*level*7+(bay//3)*17+(bay//3)*level+bay%3) % 41
        if q in (1, 2, 3, 4, 7, 12, 13):
            tint = warm("536975") if q < 5 else warm("496371")
            wall.panel(a+span/bays*.5, z+.05, span/bays-.102, h-.15, tint, .134)
        if m.detail:
            wall.panel(a, z, .089, h, DARK, .181)


def base(m):
    # Recessed two-height bank lobby and independent entrance to the lifts.
    # The commercial wing follows Juan Ignacio Ramón, oblique to the slab.
    podium = [(-28.39, -9.07), (13.98, -9.07), (13.98, 14.35), (-28.39, 10.48)]
    lobby = [(-27.2, -8.88), (13.61, -8.88), (13.61, 11.18), (-27.2, 7.5)]
    m.prism(lobby, 0, 5.58, STORE, cap=False)
    m.prism(podium, 5.54, 15.44, BAY, cap="a2a3a0", bottom=True)
    for f, wall in enumerate(m.walls(lobby)):
        h = wall.length*.5
        wall.panel(h, .01, wall.length, .42, "7f8381")
        wall.panel(h, 3.31, wall.length, .14, SILL)
        if m.detail and f != 0:
            n = int(wall.length/1.8)
            for j in range(n):
                wall.panel(wall.length*(j+.5)/n, .28, .104, 5.19, SEAM, .085)
            wall.panel(h, 4.91, wall.length, .44, GLASS, .067)
        if f == 2:
            for j in range(7):
                wall.box(1.2+(wall.length-2.4)*j/6, 0, 1.06, 1.27, 5.56, "82756a", 1.49)
            for s in (4.38, 30.1, 36.54):
                wall.panel(s, .22, 3.87, 3.05, LAMP, .106)
                wall.box(s, 3.33, 5.32, 2.42, .23, SILL, 1.2)
                if m.detail:
                    for j in range(4):
                        wall.box(s, 0, 4.79, 2.84-j*.48, .112*(j+1), "c3beb3", 1.43-j*.24)
                    for j in (-1, 0, 1):
                        wall.box(s+1.93*j, .44, .088, .126, 2.91, DARK, .15)
                m.light(*wall.xy(s, 1), 3.1, 4.32, "ffd7a2", True)
            wall.box(4.52, 0, 7.96, 4.05, 15.43, "555755", 1.1, top="9e9f98")
            wall.panel(4.52, .35, 6.41, 4.59, GLASS, 3.17)
            wall.panel(4.52, .42, 4.22, 2.9, LAMP, 3.24)
            wall.box(4.52, 3.42, 6.82, .84, .23, DARK, 3.53)
            m.light(*wall.xy(4.52, 3.62), 2.72, 4.39, "ffc57c", True)
            if m.detail:
                for j in range(5):
                    wall.panel(4.52+(j-2)*1.29, .36, .124, 4.59, DARK, 3.29)
                for j in range(4):
                    wall.box(4.52, 0, 5.35, .76-.16*j, .101*(j+1), SEAM, 3.52-j*.08)
        elif f in (1, 3):
            wall.box(h, 0, wall.length*.61, .45, 5.54, "8a8175", .14)
            wall.panel(h, .21, 4.29, 3.5, GLASS, .43)
            wall.panel(h, .21, 2.91, 2.29, warm("768482"), .47)
    for f, wall in enumerate(m.walls(podium)):
        h = wall.length*.5
        wall.panel(h, 5.56, wall.length, .25, SILL)
        if f == 2:
            for level in range(3):
                strip(m, wall, h+4.27, wall.length-9.18, 5.96+level*3.16, 2.59, 20, level+20, f)
                strip(m, wall, 4.54, 6.24, 5.96+level*3.16, 2.59, 4, level+29, f)
            wall.box(8.44, 4.72, .69, .58, 10.84, FASCIA)
            wall.box(h, 15.17, wall.length, .53, .31, FASCIA)
        elif f == 0:
            for level in range(3):
                strip(m, wall, h, wall.length-1.17, 5.96+level*3.16, 2.24, 22, level+38, f)
        else:
            # Plain panels on both return walls. The former signs are omitted.
            wall.panel(h, 5.85, wall.length-.65, 9.04, "ccc9bd")
            if m.detail:
                for j in range(10):
                    wall.panel((j+.5)*wall.length/10, 5.88, .071, 9.04, SEAM, .084)
            wall.box(h, 15.2, wall.length, .25, .25, FASCIA)
    # Lower equipment penthouse and the setback of the western annex.
    m.box(-20.9, -.62, 15.42, 13.14, 14.18, 2.84, "b8b7ac", top="8c8c84")
    m.box(-20.9, -.64, 18.22, 13.54, 14.63, .22, FASCIA)
    if m.detail:
        for x in (-25.3, -22.5, -19.7):
            m.box(x, -2, 18.43, 1.76, 3.22, .84, SEAM)
            for y in (-2.75, -1.25):
                m.column(x, y, 19.27, .65, .15, STEEL, n=10, cap=DARK)
        for a in (3.04, 4.83):
            m.box(-20, a, 18.41, 6.49, .41, .29, SILL)


def slab(m):
    tower = rectangle(0, 0, 27.94, 17.04)
    m.prism(tower, 15.43, 83.4, FASCIA, cap="9a9d99")
    for f, wall in enumerate(m.walls(tower)):
        h = wall.length*.5
        if f in (1, 3):
            wall.panel(h, 15.53, wall.length-.47, 67.62, BAY)
            for j in range(1, 21 if m.detail else 10):
                wall.panel(h, 15.47+j*(3.23 if m.detail else 6.46), wall.length-.47, .091, SEAM, .09)
            if m.detail:
                for j in range(1, 7):
                    wall.panel(wall.length*j/7, 15.55, .043, 67.51, "c2c3bb", .07)
            continue
        for level in range(21):
            z = 15.76+level*3.23
            strip(m, wall, h+(3.68 if f == 2 else -3.68), 19.91, z, 2.673, 12, level, f)
            strip(m, wall, h+(-10.22 if f == 2 else 10.22), 6.09, z, 2.673, 4, level, f+1)
        # Slender split pier visible the full height of the north face.
        wall.box(h+(-6.78 if f == 2 else 6.78), 15.24, .65, .53, 68.84, FASCIA, .13)
        for s in (.21, wall.length-.21):
            wall.box(s, 15.44, .38, .39, 68.17, FASCIA)
    # Staggered top floor, projecting roof frame and the curved central visor.
    m.box(-.31, 0, 83.39, 26.99, 15.89, .32, FASCIA)
    m.box(1.88, -.48, 83.69, 17.24, 11.53, 2.78, GLASS)
    m.box(9.94, -.07, 83.44, 7.87, 14.9, 5.55, BAY, top=SEAM)
    m.box(10.1, -.23, 88.98, 8.18, 15.09, .33, FASCIA)
    for sign in (-1, 1):
        y = sign*7.65
        m.box(-.42, y, 83.63, 25.9, .19, .93, SILL)
        for x in (-6.96, 5.97):
            m.box(x, y, 83.61, .44, .61, 4.31, FASCIA)
        m.box(9.94, y, 86.66, 8.33, .44, .24, SILL)
        if m.detail:
            for i in range(19):
                m.box(-12.2+i*1.27, y, 83.73, .093, .23, 1.2, SEAM)
            m.box(-.42, y, 84.82, 25.91, .25, .1, FASCIA)
            m.box(9.97, y, 85.21, 6.27, .09, .96, DARK)
            for i in range(8):
                m.box(7.14+i*.79, y+sign*.08, 85.21, .132, .13, .98, SEAM)
    # Ribbed undersides and two end supports beside the open terrace.
    if m.detail:
        for y in (-6.48, 6.48):
            for i in range(7):
                m.box(-6.36+2.09*i, y, 83.58, .18, .18, 3.67, BAY)
            for z in (84.38, 85.21):
                m.box(-.44, y, z, 13.44, .142, .093, STEEL)
    def lip(u):
        return (-.51+6.78*u, 86.93+.99*u*u)
    n = 12 if m.detail else 4
    for j in range(n):
        a, h = lip(j*2/n-1)
        b, k = lip((j+1)*2/n-1)
        for delta, color in ((0, SILL), (.31, FASCIA)):
            m.quad((a, -8.1, h+delta), (b, -8.1, k+delta),
                   (b, 8.1, k+delta), (a, 8.1, h+delta), color)
        if m.detail:
            for y in (-7.36, 7.36):
                m.beam((a, y, h-.06), (b, y, k-.06), .084, STEEL, n=4)
        for y in (-8.1, 8.1):
            m.quad((a, y, h), (b, y, k), (b, y, k+.31), (a, y, h+.31), FASCIA)
    for x in (-7.29, 6.27):
        m.box(x, 0, 87.91, .17, 16.29, .36, FASCIA)
    if m.detail:
        for i in range(4):
            m.box(14, -3.82+2.45*i, 84.56, .144, 1.07, 3.08, SILL)
        for i in range(3):
            m.box(-10.1, -4.42+3.72*i, 83.68, 2.96, 2.42, 1.16, STEEL)
            m.column(-10.1, -4.42+3.72*i, 84.84, .94, .14, STEEL, n=10, cap=DARK)


def antenna(m):
    x, y = 9.61, .3
    m.box(x, y, 89.28, 4.23, 4.23, .75, SILL)
    def corner(i, tier):
        t = 1.6-.132*tier
        return (x+(1 if i in (1, 2) else -1)*t, y+(1 if i in (2, 3) else -1)*t, 90+2.12*tier)
    for j in range(10):
        tint = RED if j//2 % 2 == 0 else "e0d9c9"
        for i in range(4):
            a = corner(i, j)
            b = corner((i+1) % 4, j)
            c = corner(i, j+1)
            m.beam(a, c, .096 if m.detail else .177, tint, n=4)
            if m.detail:
                m.beam(a, b, .069, SILL, n=4)
                m.beam(b, c, .071, tint, n=4)
            elif j % 2 == 0:
                m.beam(a, corner((i+1) % 4, j+2), .116, "937477", n=3)
    m.column(x, y, 111.14, .19, 2.06, STEEL, n=6, cap=RED)
    m.light(x, y, 113.1, 1.06, "ff5851", True)
    if m.detail:
        # Service access, a narrow ladder and brackets below the mast.
        for dx in (-.38, .38):
            m.beam((x+dx, y-1.88, 89.32), (x+dx, y-.8, 104.85), .062, SILL)
        for j in range(29):
            m.box(x, y-1.88+j*.037, 89.42+j*.53, .89, .074, .08, SEAM)
        for i in range(4):
            for z in (91.87, 96.08):
                a = corner(i, 1 if z < 95 else 3)
                m.box(a[0], a[1], z-.46, .38, .47, 1.45, "c5c3bb")
        for s in (-1, 1):
            m.beam((x+s*2.86, 5.18, 89.26), (x+s*2.86, 5.18, 94.49), .066, SILL)
        m.box(x, y, 94.28, 3.22, 3.22, .16, STEEL)


def build(m):
    base(m)
    slab(m)
    antenna(m)
