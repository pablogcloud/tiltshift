"""Museo de Historia Mexicana · Monterrey, Nuevo León."""
from art import ashlar, glass, metal, rectangle, warm


PLACE = dict(
    name='Museo de Historia Mexicana',
    at=[-100.30641357, 25.67158684],
    angle=-4,
    group='building',
    view=[-5.26, -1, 6.32, 18.86, 69, 73],
    detail=112,
    replace=[[[-30.0, -39.65], [-22.0, -39.65], [-22.0, -41.1], [-17.0, -41.1], [-17.0, -39.65],
      [1.0, -39.65], [12.9, -48.0], [12.9, -39.65], [29.6, -39.65], [29.6, 12.0],
      [43.0, 26.5], [29.6, 26.5], [29.6, 39.55], [-30.0, 39.55], [-30.0, 28.5],
      [-48.0, 28.5], [-30.0, 9.2]]],
    lot={'ground': [[-36.91, -37.71], [-30.91, -37.71], [-30.91, -40.56], [-22.91, -40.56],
                [-22.91, -42.01], [-16.09, -42.01], [-16.09, -40.56], [0.71, -40.56],
                [13.81, -49.75], [13.81, -40.56], [30.51, -40.56], [30.51, 11.64],
                [45.08, 27.41], [30.51, 27.41], [30.51, 40.46], [-30.91, 40.46],
                [-30.91, 29.41], [-50.09, 29.41], [-30.91, 8.84], [-30.91, 3.01],
                [-36.91, 3.01]],
     'surface': 'plaza'},
    anchor=[0.9, 11.3, 21.3],
)


# The west front is visible from the square. The image of a plain white
# rectangle depends on the long shadow under the upper gallery.
STONE = ashlar("f3ecd9")
END = ashlar("e3d9c6")
TRIM = "f8f4e6"
BASE = "cbc5b6"
SOFFIT = "d2c8b5"
DECK = "bfc6c6"
FRAME = metal("696355")
DARK = glass("345156")
DAY = glass("69847e")
FOYER = warm("a6aca0")
VENT = metal("454d4e")


def slab(m, x0, y0, x1, y1, z, top, color, roof=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, color, top=roof)


def pavement(m):
    # Nine broad treads spanning the shaded porch. Preserve both sidings.
    steps = 9 if m.detail else 3
    for i in range(steps):
        x = -35.89 + 4.86*i/steps
        slab(m, x, -35.61, x+4.86/steps, 1.12, 0, .98*(i+1)/steps, BASE, "e5e0ce")
    slab(m, -31.03, -35.61, -21, 1.12, 0, .98, BASE, "ded9cb")
    for y in (-36.36, 1.56):
        slab(m, -35.89, y-.42, -29.9, y+.42, 0, 1.21, "afa799", TRIM)
    if m.detail:
        # Rails follow the fall of the stairs, not the upper slab level.
        for y in (-34.88, -26.18, -8.93, .41):
            m.beam((-35.67, y, 1.08), (-31.30, y, 1.92), .051, FRAME, 6)
            for x, z in [(-35.67, .1), (-33.45, .52), (-31.3, .92)]:
                m.column(x, y, z, .048, .97, FRAME, 6)
        for i in range(12):
            y = -34.64+i*3.08
            slab(m, -31, y, -22.03, y+.045, .98, 1.007, "bfb4a2")


def entrance(m):
    # The vertical reveals both turn toward a recessed row of double doors.
    # One exposed corner pier. Keep the deep return open to the channel.
    slab(m, -30, -39.65, -28.79, -38.4, 0, 5.52, STONE)
    slab(m, -28.79, -39.65, -20.55, -35.61, 0, .98, BASE, "ddd2b9")
    slab(m, -28.45, -36.15, -20.55, -33.18, .98, 5.52, DARK)
    for i in range(6):
        m.box(-27.94+i*1.31, -36.21, .98, 1.17, .11, 3.79, FOYER if i<2 else DAY)
    m.light(-24.47, -37.75, 3.89, 6.67, "ffcb8a")
    south = [(-30, -36.1), (-20.55, -36.05), (-20.55, -29.8), (-30, -35.75)]
    north = [(-30, 1.14), (-20.55, -4.6), (-20.55, 39.55), (-30, 39.55)]
    for p in [south, north]:
        m.prism(p, 0, 5.52, STONE)
    slab(m, -21.9, -32, -20.52, -2.93, .85, 5.5, DARK)
    back = m.wall((-21.9, -3.74), (-21.9, -30.79))
    n = 18 if m.detail else 9
    pitch = back.length/n
    for i in range(n):
        s = (i+.5)*pitch
        tint = FOYER if abs(s-13.52)<4.08 else DAY
        back.panel(s, 1, pitch-.09, 3.38, tint)
        if m.detail:
            back.box(s-pitch/2, 1.02, .08, .16, 4.39, FRAME, .1)
            if abs(s-13.52)<4:
                back.panel(s+.4, 2.02, .052, .68, TRIM, .15)
    back.box(13.52, 4.36, 26.94, .18, .15, FRAME, .05)
    # Octagonal stone piers bracket the glazing.
    for y in (-28.85, -26.25, -8.55, -5.89):
        m.column(-23.54, y, .95, .59, 4.61, STONE, 8)
        if m.detail:
            m.column(-23.54, y, .97, .66, .23, BASE, 8)
    for y in (-27.4, -22.37, -17.37, -12.37, -7.31):
        m.light(-27.8, y, 3.92, 8.26, "ffd290")
        m.box(-27.8, y, 5.39, .43, 1.7, .12, warm("ebd2a4"))
    # A dark service entrance sits to the right of the projecting west fin.
    face = m.wall((-30, 9), (-30, 1.2))
    face.panel(3.3, 1.15, 2.26, 2.35, FRAME)
    face.panel(3.3, 1.29, 2.04, 2.12, DARK, .064)


def fin(m, canal=False):
    # A hollow, sloping quarry-stone wedge. Slice across the projection,
    # continuing the opening through the two nonparallel faces.
    peak = 22.46 if canal else 24.3

    def pair(t, z):
        if canal:
            y = -48+8.35*t
            return (12.9, y, z), (12.9-11.9*t, y, z)
        x = -48+18*t
        return (x, 28.5-19.3*t, z), (x, 28.5, z)

    def band(t, u, low, ceiling=None):
        h1 = ceiling if ceiling is not None else peak-(peak-18.39)*t
        h2 = ceiling if ceiling is not None else peak-(peak-18.39)*u
        a, b = pair(t, low)
        c, d = pair(u, low)
        e, f = pair(t, h1)
        g, h = pair(u, h2)
        m.quad(a, c, g, e, STONE)
        m.quad(d, b, f, h, END)
        if t:
            m.quad(e, g, h, f, TRIM)
        else:
            m.tri(e, g, h, TRIM)
        if low > 0:
            m.quad(a, b, d, c, SOFFIT)
    left, right, sill, lintel = .344, .626, 13.52, 17.89
    if canal:
        left, right, sill, lintel = .282, .74, 12.34, 16.92
    band(0, left, 0)
    band(left, right, 0, sill)
    band(left, right, lintel)
    band(right, 1, 0)
    # Jambs of the high opening. No glass across the sky.
    for t, reverse in [(left, False), (right, True)]:
        a, b = pair(t, sill)
        c, d = pair(t, lintel)
        if reverse:
            m.quad(b, a, c, d, SOFFIT)
        else:
            m.quad(a, b, d, c, SOFFIT)
    if canal:
        return
    if m.detail:
        for i in range(6):
            t = left+.03+i*(right-left-.06)/5
            a, _ = pair(t, sill)
            m.column(a[0]+.4, a[1]+.69, sill, .04, .95, FRAME, 5)
        a, _ = pair(left+.03, sill+.95)
        b, _ = pair(right-.03, sill+.95)
        m.beam((a[0]+.4, a[1]+.69, a[2]), (b[0]+.4, b[1]+.69, b[2]), .05, FRAME, 5)
    m.light(-41, 18.12, 1.11, 11.77, "ffdfad")


def wings(m):
    # The short east fin is over the service area.
    ring = [(29.6, 12), (43, 26.5), (29.6, 26.5)]
    m.prism(ring, 0, 16.73, END, DECK)
    for wall in m.walls(ring):
        wall.box(wall.length/2, 16.65, wall.length, .2, .18, TRIM)
    # Independent landing. No floating span projecting across the water.
    slab(m, -22, -41.1, -17, -39.65, 0, .97, END, "a7997b")
    slab(m, -22, -41.1, -17, -39.65, .97, 4.39, DARK, FRAME)
    for i in range(4):
        m.box(-21.9+i*1.6, -41.14, .97, .11, .13, 3.42, FRAME)
    for y in (-39.81, -40.62):
        m.box(-19.5, y, 4.39, 5.22, .74, .25, metal("afa487"))
    south = m.wall((-30, -39.65), (29.6, -39.65))
    # Narrow windows toward Santa Lucía below the uninterrupted galleries.
    for pos, width in [(21.4, 14.23), (50.2, 11.2)]:
        south.panel(pos, 1.26, width, 2.68, DARK)
        south.panel(pos, 1.31, width-.6, 2.47, FOYER, .065)
        south.box(pos, 4.06, width+.52, .62, .17, BASE, .22)
        if m.detail:
            count = round(width/1.55)
            for i in range(count+1):
                south.panel(pos+(i/count-.5)*width, 1.21, .105, 2.77, FRAME, .102)
    m.light(-9, -40.15, 4.35, 8.9, "f3d098")
    # Keep the rear quiet. Only loading recesses and four louvres.
    back = m.wall((29.6, -39.65), (29.6, 12))
    for s in (9, 15.2):
        back.panel(s, .21, 4.89, 4.41, VENT)
        if m.detail:
            for i in range(12):
                back.panel(s, .46+i*.335, 4.84, .12, metal("929594"), .084)
    for s in (23.1, 27.5, 31.9, 36.3):
        back.panel(s, 2.14, 2.73, 1.19, FRAME)


def roof(m):
    # The raised square is deliberately north of center. Light grey seams
    # divide the field inside its four wide buff coping strips.
    x0, y0 = .87, 11.2
    m.box(x0, y0, 18.07, 31.7, 32.12, 2.56, "9b9587", top="b5a284")
    m.box(x0, y0, 20.62, 32.19, 32.44, .71, "cfb37c", top="debf85")
    m.box(x0, y0, 21.33, 25.94, 26.38, .13, metal("8d969b"), top=metal("a5adb2"))
    for s in [-1, 1]:
        for t in [-1, 1]:
            m.box(x0+s*15.53, y0+t*15.64, 21.31, 1.51, 1.51, .67, TRIM)
    if m.detail:
        for i in range(-7, 8):
            m.box(x0+1.67*i, y0, 21.46, .046, 26.3, .036, "848d91")
        for i in (-1, 1):
            m.box(x0, y0+i*4.41, 21.47, 25.88, .085, .06, "889195")
    for wall in m.walls(rectangle(-.2, -.05, 59.6, 79.2)):
        wall.box(wall.length/2, 18, wall.length, .4, .51, TRIM, -.19)
    # Plant at the southern edge, with two low exhaust banks and a run
    # of parallel louvers to their east.
    slab(m, -12.58, -38.92, 16.31, -25.68, 18.07, 18.36, BASE, VENT)
    for i in range(2):
        for j in range(2):
            x = -9.36+6.38*i
            y = -35.29+5.38*j
            m.box(x, y, 18.36, 5.69, 4.68, 1.13, metal("afaba1"), top=FRAME)
            if m.detail:
                for a in (-1, 1):
                    for b in (-1, 1):
                        m.column(x+a*1.32, y+b*1.09, 19.49, .86, .23, VENT, 10)
                        m.column(x+a*1.32, y+b*1.09, 19.72, .14, .09, BASE, 8)
    for i in range(7):
        m.box(8.85, -38.01+1.83*i, 18.36, 13.71, 1.32, 1.16, "c9b088", top="e0c99d")
    if m.detail:
        for x in (-5.81, -4.59):
            m.box(x, -15.3, 18.07, .28, 20.86, .37, metal("888983"))
        for x, y in [(-23, 14.2), (-20, 31.78), (21.41, 13), (21.41, -17), (-14, -15)]:
            m.box(x, y, 18.05, 1.92, 2.14, .52, BASE, top=TRIM)


def build(m):
    # First floor solid except the deep splayed entry. The upper volume
    # overhangs it as one stone mantle.
    slab(m, -20.55, -39.65, 29.6, 39.55, 0, 5.52, END)
    slab(m, -30, -39.65, 29.6, 39.55, 5.52, 18.07, STONE, DECK)
    entrance(m)
    pavement(m)
    fin(m)
    fin(m, canal=True)
    wings(m)
    roof(m)
