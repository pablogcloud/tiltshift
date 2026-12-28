"""Antiguo Palacio Municipal de Santiago · Santiago, Nuevo León. Terrain study for city integration."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, pavers, rectangle, warm


PLACE = dict(
    name='Antiguo Palacio Municipal de Santiago',
    at=[-100.15117251, 25.42479697],
    angle=28,
    group='building',
    view=[-7.42, -1.33, 1.11, 19.99, 62, 16],
    detail=49,
    replace=[[[-20.18, -12.28], [9.45, -10.67], [9.45, 14.09], [-18.36, 17.13], [-18.89, 6.31],
      [-20.18, 5.95]]],
)


WALL = "f0e9dc"
STONE = ashlar("d1c5a8")
WHITE = "f9f2db"
TRIM = "d9c6a1"
OCHRE = "ad9366"
MOULD = "ddceb1"
DEPTH = "755138"
CEDAR = "50352c"
RECESS = "352721"
DARK = metal("302f2d")
PANE = glass("424e4d")
WARM = warm("b39063")
ROOF = "cfc6b3"
TILES = pavers("b69d7c")
FOOT = -5.23
FLOOR = 1.08
ROOF_Z = 6.43
A = (-20.18, -12.28)
B = (9.45, -10.67)
C = (9.45, 14.09)
D = (-18.36, 17.13)
E = (-18.89, 6.31)
G = (-20.18, 5.95)
PATIO = [(-14.14, -5.02), (-3.1, -4.68), (-3.1, 7.52), (-13.89, 8.15)]


def crown(w, n, urn=True):
    """Open stone balustrade in front of the flat roof."""
    m = w.model
    side = w.length
    mid = side/2
    z = ROOF_Z
    w.box(mid, z-.52, side+.11, .36, .34, MOULD, .08)
    w.box(mid, z-.21, side+.31, .6, .21, OCHRE, .1)
    w.box(mid, z-.024, side+.51, .67, .21, WHITE, .084)
    if m.detail:
        w.box(mid, z-.59, side+.15, .42, .1, TRIM, .08)
        w.box(mid, z-.32, side+.19, .48, .07, WHITE, .074)
    w.box(mid, z+.185, side+.12, .427, .163, TRIM)
    w.box(mid, z+1.083, side+.123, .414, .135, MOULD)
    if m.detail:
        w.box(mid, z+1.18, side+.219, .478, .111, WHITE)
    width = side/n
    for j in range(n):
        s = j*width
        w.box(s, z+.279, .447, .432, 1.04, STONE)
        if urn:
            x, y = w.xy(s)
            m.column(x, y, z+1.259, .16, .242, TRIM, 6, upper=.106)
            m.column(x, y, z+1.5, .125, .218, MOULD, 7, upper=.227)
            if m.detail:
                m.column(x, y, z+1.718, .227, .177, TRIM, 7, upper=.087)
                m.column(x, y, z+1.889, .096, .142, OCHRE, 6, upper=.031)
        if m.detail:
            w.box(s, z+1.263, .552, .513, .128, WHITE)
            w.panel(s, z+.624, .235, .296, TRIM, .222)
            count = max(4, round((width-.4)/.301))
            for i in range(count):
                d = s+.207+(width-.414)*(i+.5)/count
                w.box(d, z+.317, .095, .139, .78, MOULD)
                w.box(d, z+.428, .162, .166, .275, WHITE)
        else:
            for i in range(5):
                d = s+.154+(width-.308)*(i+.5)/5
                w.panel(d, z+.327, .185, .805, MOULD, .033)


def arcade_mould(w, s, z, width, depth, tint, curve=.964):
    """Shallow segmental hood, with a shadow under its projecting edge."""
    m = w.model
    n = 8 if m.detail else 4
    log = depth-.03
    for j in range(n):
        def pt(i, extra, d):
            f = 2*i/n-1
            return w.pt(s+width/2*f, z+curve*.25*(1-f*f)+extra, d)
        m.quad(pt(j, 0, depth), pt(j+1, 0, depth), pt(j+1, .117, depth), pt(j, .117, depth), tint)
        if m.detail:
            m.quad(pt(j, .117, depth), pt(j+1, .117, depth),
                   pt(j+1, .117, .011), pt(j, .117, .011), MOULD)
            m.quad(pt(j, 0, depth), pt(j+1, 0, depth),
                   pt(j+1, 0, .037), pt(j, 0, .037), OCHRE)


def grille(w, s, width=1.79):
    m = w.model
    h = FLOOR
    w.box(s, h-.16, width+.16, .694, .188, MOULD, .335)
    w.box(s, h+.023, width, .083, .136, DARK, .579)
    w.box(s, h+.887, width, .079, .082, DARK, .585)
    n = int(width/.139) if m.detail else 6
    for i in range(n+1):
        a = s+width*(i/n-.5)
        if m.detail:
            w.box(a, h+.107, .034, .047, .823, DARK, .576)
        else:
            w.panel(a, h+.087, .081, .868, DARK, .588)
    if m.detail:
        w.box(s, h+.274, width, .053, .043, DARK, .58)
        for sign in (-1, 1):
            a = s+sign*width*.5
            w.box(a, h+.019, .073, .088, 1.069, DARK, .59)
            w.box(a, h+.878, .056, .536, .082, DARK, .301)
            w.box(a, h+.091, .047, .536, .067, DARK, .301)


def window(w, s, entry=False, rail=True, elaborate=False, glow=False):
    m = w.model
    z = FLOOR+.029
    width = 1.397 if entry else 1.243
    h = 3.19 if entry else 3.062
    w.panel(s, z, width+.14, h+.124, RECESS, .047)
    for sign in (-1, 1):
        a = s+sign*(width/2+.154)
        w.box(a, z, .229, .225, h+.086, MOULD, .062)
        if m.detail:
            w.box(a, z+.292, .077, .129, h-.24, WHITE, .155)
            w.box(a, z+h-.133, .282, .27, .192, TRIM, .11)
    w.box(s, z+h, width+.58, .198, .376, WHITE, .064)
    arcade_mould(w, s, z+h+.263, width+.957, .294, OCHRE)
    if m.detail:
        arcade_mould(w, s, z+h-.027, width+.351, .228, TRIM, .466)
    if entry:
        w.panel(s, z+.05, width-.152, h-.136, CEDAR, .096)
        w.panel(s, z+.09, width-.347, h-.385, RECESS, .118)
        if m.detail:
            for j in (-.4, 0, .4):
                w.panel(s+j, z+h-.366, .065, .274, TRIM, .136)
    else:
        w.panel(s, z+.14, width-.182, h-.218, WARM if glow else PANE, .076)
        w.panel(s, z+.119, .092, h-.195, CEDAR, .11)
        if m.detail:
            for dy in (.59, 1.63, 2.57):
                w.panel(s, z+dy, width-.162, .061, CEDAR, .117)
            w.box(s, z, width+.451, .392, .103, WHITE, .146)
    if elaborate:
        w.box(s, z+h+.337, .267, .192, .471, TRIM, .269)
        if m.detail:
            m.column(*w.xy(s, .274), z+h+.713, .133, .197, TRIM, 7, upper=.041)
            for sign in (-1, 1):
                w.box(s+.423*sign, z+h+.311, .288, .124, .118, OCHRE, .191)
    if rail:
        grille(w, s)


def street_door(w, s, z):
    h = FLOOR-.579-z
    w.panel(s, z, 1.402, h, CEDAR, .073)
    w.panel(s, z+.068, 1.211, h-.168, RECESS, .088)
    w.panel(s, z+.046, .091, h-.199, CEDAR, .109)
    w.box(s, z+h-.063, 1.73, .21, .167, MOULD, .057)
    if w.model.detail:
        for sign in (-1, 1):
            w.box(s+sign*.768, z, .169, .22, h+.103, MOULD, .063)
            w.box(s+sign*.768, z, .271, .265, .272, TRIM, .097)
        arcade_mould(w, s, z+h+.11, 1.88, .231, MOULD, .52)
    w.box(s, FOOT+.24, 1.539, .286, z-FOOT-.225, STONE, .161, top=WHITE)


def dressed_wall(w):
    m, mid = w.model, w.length/2
    w.box(mid, FLOOR-.426, w.length+.18, .336, .219, TRIM, .085)
    w.box(mid, FLOOR-.212, w.length+.293, .411, .142, WHITE, .12)
    if m.detail:
        w.box(mid, FLOOR+.86, w.length+.187, .127, .085, MOULD)
    for s in (.184, w.length-.184):
        w.box(s, FOOT+.36, .461, .346, ROOF_Z-FOOT-.84, TRIM, .049)
        w.box(s, FLOOR+.109, .476, .362, 4.427, MOULD, .119)
        w.box(s, FLOOR-.092, .644, .44, 1.043, TRIM, .142)
        w.box(s, ROOF_Z-.817, .596, .477, .214, WHITE, .14)
        if m.detail:
            for k in (-.138, 0, .138):
                w.box(s+k, FLOOR+.927, .05, .069, 3.531, WHITE, .318)
            w.box(s, ROOF_Z-.97, .529, .471, .107, OCHRE, .096)


def masonry(m):
    a, b, c, d = PATIO
    pieces = ((A, B, b, a), (B, C, c, b), (C, D, d, c),
              (D, E, G, A, a, d))
    for ring in pieces:
        m.prism(list(ring), FOOT, ROOF_Z, WALL, ROOF)
    # The lower court and retaining walls are part of the uphill building.
    m.prism(PATIO, FOOT, FLOOR-.334, STONE, TILES)
    for wall in m.walls(PATIO[::-1]):
        mid = wall.length/2
        wall.box(mid, ROOF_Z-.02, wall.length, .195, .388, MOULD)
        for i in range(3):
            s = wall.length*(i+.5)/3
            wall.panel(s, FLOOR+.089, 1.22, 2.877, CEDAR if i==1 else PANE)
            if m.detail:
                wall.box(s, FLOOR+2.931, 1.552, .211, .221, MOULD, .067)
                wall.box(s, FLOOR+.009, 1.369, .289, .141, TRIM, .12)
    for wall in (m.wall(B, C), m.wall(C, D)):
        w, span = wall, wall.length
        w.box(span/2, ROOF_Z-.281, span+.1, .283, .602, MOULD)
        if w.a==C:
            for i in range(7):
                s = span*(i+.5)/7
                w.panel(s, FLOOR+.46, 1.29, 2.32, PANE)
                w.box(s, FLOOR+2.78, 1.64, .185, .151, MOULD, .068)
                if i>3:
                    w.panel(s, -1.69, 1.239, 1.96, CEDAR)
                    w.box(s, .276, 1.52, .186, .111, TRIM, .052)
                if m.detail:
                    w.box(s, FLOOR+.279, 1.511, .282, .179, TRIM, .097)
                    w.panel(s, FLOOR+.464, .083, 2.26, CEDAR, .082)


def streetfront(m):
    for x,y,n in ((A, B, 8), (G, A, 5), (D, E, 3)):
        w = m.wall(x, y)
        dressed_wall(w)
        crown(w, n)
    uphill = m.wall(A, B)
    for i,s in enumerate((2.79, 6.54, 10.39, 14.33, 16.886, 21.24, 24.48, 27.58)):
        window(uphill, s, i in (1, 4), i not in (1, 4, 6, 7), i in (1, 4), i in (0, 3))
    front = m.wall(G, A)
    for i,s in enumerate((2.62, 5.37, 8.12, 14.47)):
        window(front, s, rail=i==3, glow=i==2)
    grille(front, 5.37, 7.46)
    for s in (2.61, 5.37, 8.12):
        front.box(s, FLOOR-.589, .39, .56, .476, TRIM, .264)
    for s,z in ((2.61, -2.527), (8.12, -2.412), (14.47, -1.835)):
        street_door(front, s, z)
    side = m.wall(D, E)
    for i,s in enumerate((2.199, 5.456, 8.59)):
        window(side, s, rail=False)
    grille(side, 5.38, 8.187)
    street_door(side, 5.456, -3.573)
    return uphill


def approaches(w):
    """The corner, museum and upper landings face three different street levels."""
    m = w.model
    width = 1.51
    # Landing at the formal doorway, with a flight running down along Abasolo.
    w.box(6.57, FOOT+.16, 2.46, 2.55, FLOOR-FOOT-.18,
          STONE, 1.25, top=WHITE)
    w.box(6.59, FLOOR, 2.61, .24, .163, MOULD, 2.43)
    w.box(6.59, FLOOR+.881, 2.65, .26, .124, WHITE, 2.43)
    for j in range(7):
        w.box(5.48+.369*j, FLOOR, .125, .163, .92, TRIM, 2.427)
    levels = (-1.607, -1.421, -1.229, -1.038, -.846, -.659, -.477,
              -.294, -.119, .119, .301, .491, .683, .872)
    for j,z in enumerate(levels):
        s = 1.16+j*.308
        w.box(s, FOOT+.166, .323, width, z-FOOT-.166, STONE,
              1.643, top=TRIM if j%2 else WHITE)
        if j%2==1 and m.detail:
            w.box(s, z, .167, .181, .897, WHITE, 2.339)
    w.box(1.134, levels[0], .313, .31, 1.024, MOULD, 2.345)
    m.beam(w.pt(1.05, levels[0]+.919, 2.345), w.pt(5.408, FLOOR+.941, 2.345),
           .126, MOULD, 4)
    for s in (5.381, 7.719):
        w.box(s, FLOOR-.021, .334, .343, 1.09, WHITE, 2.41)
        w.box(s, FLOOR+.994, .412, .404, .151, TRIM, 2.41)
    # The museum entry is closer to street level.
    levels = (-.123, .124, .312, .501, .691, .879, 1.078)
    for i,z in enumerate(levels):
        w.box(16.886, FOOT+.156, 1.68, .393, z-FOOT-.156, STONE,
              2.422-i*.374, top=WHITE if i%2 else MOULD)
    for s in (11.88, 21.161):
        w.box(s, FOOT+.179, 6.01, 1.17, FLOOR-FOOT-.33, STONE, .828, top=TRIM)
    # Arrival from the level side at the east end.
    w.box(26.747, FOOT+.24, 5.72, 1.76, FLOOR-FOOT-.26,
          STONE, .961, top=MOULD)
    w.box(27.58, FOOT+.227, 1.708, .35, .827-FOOT-.224,
          STONE, 1.998, top=WHITE)
    for k in (24.021, 26.22, 28.964):
        w.box(k, FLOOR, .249, .266, 1.04, WHITE, 1.72)
    w.box(25.121, FLOOR+.91, 2.344, .262, .141, WHITE, 1.72)
    for i in range(7):
        w.box(24.22+i*.292, FLOOR-.1, .096, .136, 1.076, MOULD, 1.72)
    if m.detail:
        for s in (6.49, 16.8862):
            m.light(*w.xy(s, 1.059), 3.88, 7.56, "fad396")


def build(m):
    masonry(m)
    uphill = streetfront(m)
    approaches(uphill)
    for x,y in ((-21.9, .3), (-21.96, -10.91), (-6, -13.29), (5.8, -12.75)):
        m.light(x, y, 4.02, 10.31, "ffb164")
