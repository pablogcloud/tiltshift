"""Casa del Campesino at Abasolo and Mina in Barrio Antiguo, Monterrey."""
from math import pi, cos, sin

from art import ashlar, glass, leaf, warm


PLACE = dict(
    name='Casa del Campesino',
    at=[-100.3065913, 25.66518759],
    angle=-7.7,
    group='building',
    view=[-1.7, 0.25, 2.65, 19.045, 55, 144],
    detail=93,
    replace=[[[-19.25, -43.0], [17.5, -43.0], [17.5, -33.9], [15.8, -33.9], [15.8, -31.5],
      [16.9, -31.5], [16.9, -14.3], [20, -14.3], [20, 43.7], [-19.25, 43.7]]],
    lot={'ground': [[-19.52, -43.27], [-19.52, 43.97], [20.27, 43.97], [20.27, -14.57],
                [17.17, -14.57], [17.17, -31.77], [16.07, -31.77], [16.07, -33.63],
                [17.77, -33.63], [17.77, -43.27]],
     'surface': 'plaza'},
    anchor=[-6, 39, 5.9],
)


# Each court is a true opening. The plan has a narrow stepped return
# at the Jardón end and two through-passages between cross wings.
WEST, EAST = -19.12, 19.86
NORTH, SOUTH = 43.57, -42.85
LIME = "f3ebdf"
CHALK = "e3dac9"
ROSE = "d88b79"
RUBY = "bc3e34"
CINNAMON = "953a2c"
HONEY = "dba04a"
RED = "a14b40"
TILE = "bba696"
FELT = "d2c8b6"
SLAB = "c6b8a3"
SHADE = "5d4942"
IRON = "302d30"
CEDAR = "533b31"
PLINTH = ashlar("a99a85")
PASSAGE = "d6af85"
GLAZE = glass("373033")
BOTTLE = glass("3a4242")


def room(m, x0, y0, x1, y1, cap, color, z=0, deck=FELT):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, cap-z,
          color, top=deck, bottom=z > .2)


def lip(m, a, b, z, color=LIME, h=.34, width=.25):
    side = m.wall(a, b)
    side.box(side.length/2, z-.05, side.length, width, h+.05, color,
             out=-width/2+.02, top=LIME)


def frame(w, s, base, width, h, stain=CHALK, lit=False, gate=False):
    """Heavy lime reveal and a much finer iron screen."""
    w.panel(s, base-.06, width+.22, h+.22, stain, .035)
    w.panel(s, base, width, h, CEDAR, .072)
    if not w.model.detail:
        w.panel(s, base+.10, width-.18, h-.20, GLAZE, .11)
        return
    w.panel(s, base+.10, width-.18, h-.20, warm("b28556") if lit else BOTTLE, .105)
    for dx in [-1, 1]:
        w.box(s+dx*(width/2+.062), base-.045, .11, .12, h+.14, stain, .051)
    w.box(s, base+h+.09, width+.32, .145, .16, stain, .07)
    w.box(s, base-.069, width+.26, .19, .13, CHALK, .082)
    if gate:
        w.panel(s, base+.065, width-.24, h*.68, CEDAR, .137)
        for dx in [-.28, .28]:
            w.panel(s+dx, base+.22, .38, h*.5, SHADE, .158)
        w.panel(s, base, .083, h, IRON, .181)
    else:
        for f in [-.32, -.16, 0, .16, .32]:
            w.panel(s+f*width, base+.042, .053, h-.089, IRON, .146)
        for f in [.23, .51, .78]:
            w.panel(s, base+f*h, width-.052, .075, IRON, .157)


def relief(w, s, tone, high):
    # Shallow plaster rectangles form paired pilasters between bays.
    w.panel(s, 1.66, .77, high-2.01, tone, .04)
    for dx in (-.39, .39):
        w.panel(s+dx, 1.68, .062, high-2.04, tone, .062)
    for zz in (2.1, high-.93, high-.73):
        w.panel(s, zz, .74, .072, SHADE, .068)


def corner_bays(w, start, end, n, z, main, accent, sill=1.27):
    m = w.model
    d = (end-start)/n
    for i in range(n):
        s = start+(i+.5)*d
        frame(w, s, sill, 1.38, 2.78, LIME, i%7 == 4)
        if m.detail:
            relief(w, s-d*.317, accent, z)
            relief(w, s+d*.317, accent, z)
    w.box((start+end)/2, z-.15, end-start, .23, .18, main, .072, top=LIME)


def north(m):
    # A passage with a flat lintel leads from Abasolo into the front patio.
    # The adjacent taller eastern mass steps back from the street fascia.
    portal = -2.27
    a, b = portal-1.34, portal+1.34
    for x0, x1 in [(WEST, a), (b, EAST)]:
        room(m, x0, 33.85, x1, NORTH, 5.62, LIME)
        w = m.wall((x1, NORTH), (x0, NORTH))
        w.box(w.length/2, .015, w.length, .105, 1.27, CHALK, .026)
    room(m, a, 33.85, b, NORTH, 5.62, LIME, 3.91)
    room(m, a, 33.82, b, NORTH, .11, TILE)
    side = m.wall((EAST, NORTH), (WEST, NORTH))
    s = EAST-portal
    corner_bays(side, s+1.6, side.length, 3, 5.64, LIME, CHALK)
    corner_bays(side, 0, s-1.6, 4, 5.64, LIME, CHALK)
    lip(m, (EAST, NORTH), (WEST, NORTH), 5.62, LIME, .35)
    for dx in (-1.54, 1.54):
        side.box(s+dx, .05, .38, .24, 4.18, "b7a389", .092, top=CHALK)
        if m.detail:
            side.box(s+dx, 0, .48, .27, .61, PLINTH, .102)
            side.box(s+dx, 3.79, .49, .28, .22, LIME, .078)
    side.box(s, 4.02, 3.61, .22, .42, CHALK, .105)
    side.box(s, 4.42, 3.92, .30, .15, LIME, .092)
    if m.detail:
        side.box(s, 4.58, 2.55, .18, .36, LIME, .07)
        for k in (-1, 1):
            side.box(s+k*.95, .12, .12, 1.78, 3.49, CEDAR, -2.24)
        for y in (36.98, 40.07):
            room(m, a, y, b, y+.21, 3.93, CEDAR, 3.72)
    m.light(portal, 41.04, 3.10, 5.24, "ffd09a")
    m.light(portal, 43.82, 3.93, 6.15, "ffb567")
    # The vestibule meets the patio through a rounded opening.
    entry = m.wall((a, 33.85), (b, 33.85))
    for i in range(10):
        x0 = 1.34-1.332*cos(i*pi/10)
        x1 = 1.34-1.332*cos((i+1)*pi/10)
        z0 = 2.52+1.16*sin(i*pi/10)
        z1 = 2.52+1.16*sin((i+1)*pi/10)
        m.quad(entry.pt(x0,z0),entry.pt(x1,z1),entry.pt(x1,3.94),entry.pt(x0,3.94),LIME)
        m.quad(entry.pt(x1,z1,-.31),entry.pt(x0,z0,-.31),
               entry.pt(x0,3.94,-.31),entry.pt(x1,3.94,-.31),CHALK)
        m.quad(entry.pt(x0,z0),entry.pt(x0,z0,-.31),
               entry.pt(x1,z1,-.31),entry.pt(x1,z1),PASSAGE)
    for x in (-15.96, -10.91, 4.2, 8.1):
        frame(m.wall((WEST, 33.85), (EAST, 33.85)), x-WEST, .81, 1.42, 2.91, HONEY)
    room(m, 10.25, 33.95, 19.70, 41.44, 9.12, "ccc2a9", 5.605, SLAB)
    for a, b in [((19.7, 41.44), (10.25, 41.44)), ((10.25, 41.44), (10.25, 33.95)),
                 ((10.25, 33.95), (19.7, 33.95)), ((19.7, 33.95), (19.7, 41.44))]:
        lip(m, a, b, 9.12, CHALK, .42)
    if m.detail:
        g = m.wall((19.70, 41.44), (10.25, 41.44))
        g.row(3, 6.5, 1.81, 1.45, GLAZE, margin=.48)
        room(m, 11.24, 35.6, 13.35, 37.2, 9.73, "b0a598", 9.09, SLAB)


def road(m):
    # The exposed rubble base and slender grilles turn down Mina. Keep
    # the rough stone in shade at night and omit lettering and painted art.
    w = m.wall((WEST, NORTH), (WEST, SOUTH))
    w.box(w.length/2, .015, w.length, .133, 1.25, PLINTH, .043)
    w.box(w.length/2, 1.252, w.length, .211, .106, LIME, .076)
    corner_bays(w, 0, 25.32, 5, 5.61, RUBY, CINNAMON, 1.39)
    for y1, y2, count in [(25.32, 47.5, 4), (47.5, 64.7, 3), (64.7, 86.42, 4)]:
        for i in range(count):
            s = y1+(i+.5)*(y2-y1)/count
            frame(w, s, 1.42, 1.38 if i else 1.56, 2.69, CHALK, i == 2)
        w.box((y1+y2)/2, 5.38, y2-y1, .18, .21, CHALK, .053, top=LIME)
    if m.detail:
        for i in range(47):
            a = (i*.471) % 1
            w.panel(.82+i*1.8, .21+.67*a, .33+.4*a, .185,
                    ["927e67", "b7aa98", "897c6a", "c3ae91"][i%4], .137)
        for s in [10.05, 19.97, 41.47, 62.5, 77.2]:
            w.box(s, 1.35, .13, .123, 4.16, "a88b72", .105)
    lip(m, (WEST, NORTH), (WEST, 18.24), 5.6, LIME, .37)
    lip(m, (WEST, 18.24), (WEST, SOUTH), 5.49, CHALK, .26)
    for s in (5.18, 20.37, 46.95):
        m.light(*w.pt(s, 1.25, .55), 5.1, "ffad69")


def wings(m):
    room(m, WEST, 18.24, -8.85, 33.85, 5.60, ROSE)
    room(m, WEST, -5.5, -11.0, 18.24, 5.49, "ddb364")
    room(m, WEST, -34.82, -12.01, -5.50, 5.49, "c08a62")
    room(m, WEST, SOUTH, 17.31, -34.82, 5.49, CHALK)
    # Exterior lime wash changes at the first court.
    front = m.wall((WEST, NORTH), (WEST, 18.24))
    front.panel(front.length/2, 1.30, front.length, 4.25, RUBY, .016)
    room(m, 9.69, 18.24, EAST, 33.85, 5.37, ROSE)
    room(m, 10.80, -13.95, EAST, 18.24, 5.52, "d0c1a3")
    room(m, 7.44, -26.8, 16.64, -16.95, 5.23, "d7b69e")
    room(m, 10.8, -16.95, 16.64, -13.95, 5.23, "d7b69e")
    # This break on the eastern side of the rear yard stays open above a low wall.
    room(m, 14.6, -34.82, 15.1, -26.8, 2.47, "b79670")
    for x, start, end, z in [(EAST, -13.95, 33.85, 5.47),
                            (16.64, -26.8, -13.95, 5.23),
                            (17.31, SOUTH, -34.82, 5.49)]:
        lip(m, (x, start), (x, end), z, CHALK, .30)
        w = m.wall((x, start), (x, end))
        for i in range(round(w.length/6)):
            frame(w, (i+.5)*w.length/round(w.length/6), 1.54, 1.03, 2.01, CHALK)
    s = m.wall((WEST, SOUTH), (17.31, SOUTH))
    s.box(s.length/2, 0, s.length, .14, 1.1, PLINTH, .053)
    for i in range(7):
        frame(s, 2.48+5.22*i, 1.18, 1.39, 2.57, HONEY, i == 2)
    lip(m, (WEST, SOUTH), (17.31, SOUTH), 5.49, LIME, .31)
    rear = m.wall((15.1,-34.82), (-12.01,-34.82))
    lip(m, rear.a, rear.b, 5.49, CHALK, .28)
    for i in range(6):
        frame(rear, rear.length*(i+.5)/6, .71, 1.4, 2.74, ROSE, i == 1, i == 4)
    rear.box(rear.length/2, .13, rear.length, .14, .51, PLINTH, .029)
    for x, y0, y1, z, side in [(-8.85,18.24,33.85,5.6,1), (9.69,18.24,33.85,5.37,-1),
                               (-11.,-5.5,5.7,5.49,1), (10.8,-5.5,5.7,5.52,-1),
                               (-12.01,-34.82,-16.95,5.49,1), (7.44,-26.8,-16.95,5.23,-1)]:
        a, b = ((x, y0), (x, y1)) if side == 1 else ((x, y1), (x, y0))
        w = m.wall(a, b)
        lip(m, a, b, z, RED if y0 > 0 else CHALK, .22)
        for i in range(3):
            frame(w, (i+.5)*w.length/3, 1.08, 1.32, 2.57,
                  ROSE if y0 > 0 else CHALK, i == 2, i == 0 and y0 < 0)


def cross(m, x0, x1, y0, y1, gate, h, wall):
    a, b = gate-1.19, gate+1.19
    for xa, xb in [(x0, a), (b, x1)]:
        room(m, xa, y0, xb, y1, h, wall, deck=SLAB)
        for edge in [m.wall((xb, y1), (xa, y1)), m.wall((xa, y0), (xb, y0))]:
            count = max(1, round((xb-xa)/4.25))
            for i in range(count):
                frame(edge, (i+.5)*(xb-xa)/count, 1.01, 1.23, 2.7, CHALK)
    room(m, a, y0, b, y1, h, wall, 3.64, SLAB)
    room(m, a, y0, b, y1, .13, TILE)
    lip(m, (x1, y1), (x0, y1), h, wall)
    lip(m, (x0, y0), (x1, y0), h, wall)
    m.light(gate, (y0+y1)/2, 2.95, 4.4, "ffca98")


def arcade(m):
    # Broad, low springing arches over turned columns. Cut both faces and
    # the soffit instead of painting a dark arch over a flat wall.
    n = 5
    xmin, xmax = -8.85, 9.69
    span = (xmax-xmin)/n
    front, back = 18.24, 17.59
    for i in range(n+1):
        x = xmin+i*span
        if m.detail:
            m.lathe(x, 17.92, [(.38,.17), (.38,.41), (.29,.49), (.236,.57),
                               (.203,2.76), (.275,2.84), (.282,3.02)], LIME, n=10)
            m.box(x, 17.92, 3.01, .77, .79, .20, CHALK)
        else:
            m.column(x, 17.92, .17, .269, 3.05, LIME, n=6)
    segments = 12 if m.detail else 6
    top = 4.67
    for i in range(n):
        x0 = xmin+(i+.5)*span
        def at(j):
            a = pi*j/segments
            return x0-span*.5*cos(a), 3.12+1.13*sin(a)
        for j in range(segments):
            a, low = at(j)
            b, high = at(j+1)
            m.quad((b,front,high), (a,front,low), (a,front,top), (b,front,top), LIME)
            m.quad((a,back,low), (b,back,high), (b,back,top), (a,back,top), CHALK)
            m.quad((a,front,low), (b,front,high), (b,back,high), (a,back,low), PASSAGE)
    room(m, xmin, 14.81, xmax, 18.32, 5.31, LIME, 4.65, SLAB)
    room(m, xmin, 14.78, xmax, 18.38, .18, TILE)
    lip(m, (xmax,18.32), (xmin,18.32), 5.31, LIME, .24)
    if m.detail:
        for i in range(16):
            x = xmin+.58+(xmax-xmin-1.16)*i/15
            room(m, x-.079, 14.85, x+.079, 17.59, 4.68, SHADE, 4.41)
    for x in [-6.48, .73, 7.87]:
        m.light(x, 17.57, 2.75, 5.29, "ffc897")


def court(m, x0, y0, x1, y1, paving, planted):
    room(m, x0, y0, x1, y1, .093, paving)
    if not m.detail:
        return
    for x in (x0+1.47, x1-1.47):
        room(m, x-.069, y0, x+.069, y1, .134, TILE, .089)
    for y in (y0+1.5, y1-1.5):
        room(m, x0, y-.062, x1, y+.062, .124, TILE, .089)
    for j, (x, y) in enumerate(planted):
        m.column(x, y, .09, 1.11, .126, PLINTH, n=10, cap="776447")
        m.column(x, y, .2, .14, 2.4, "715a44", n=7, upper=.09)
        for dx, dy, dz, r, tone in [(-.61,0,3.0,1.35,"68825a"), (.67,.29,3.32,1.25,"7d9254"),
                                     (.18,-.29,4.25,1.06,"96a25f")]:
            m.ellipsoid(x+dx, y+dy, dz+.12*j, r, .89*r, 1.1*r, leaf(tone), n=7, rows=5)


def roof(m):
    # Modest raised strips over the old cross wings. The long ridges and
    # service seams are much less prominent than the patio silhouette.
    for x0,y0,x1,y1,z in [(WEST,33.85,10.19,43.57,5.62), (WEST,18.24,-8.85,33.85,5.6),
                          (WEST,-34.82,-12.01,-5.5,5.49), (-11,5.7,10.8,14.83,6.08),
                          (-12,-16.95,9.74,-5.5,5.42), (WEST,SOUTH,17.31,-34.82,5.49)]:
        if m.detail:
            run = round((x1-x0)/3.5)
            for i in range(1,run):
                x = x0+i*(x1-x0)/run
                room(m, x-.053, y0+.21, x+.053, y1-.21, z+.056, CHALK, z-.04)
    room(m, 8.55, 8.95, 13.25, 13.01, 6.91, CHALK, 5.508, SLAB)
    if m.detail:
        room(m, 9.26, 9.73, 11.23, 11.4, 7.37, "b1a99a", 6.88, CHALK)
        room(m, -16.26, -31.61, -14.11, -30.26, 6.12, CHALK, 5.45, FELT)
        room(m, 12.6, -25.71, 14.16, -23.54, 5.98, "c1b7aa", 5.18)


def build(m):
    north(m)
    wings(m)
    cross(m, -11.0, 10.8, 5.7, 14.85, -2.27, 6.08, LIME)
    cross(m, -12.01, 10.8, -16.95, -5.5, 3.38, 5.42, ROSE)
    arcade(m)
    road(m)
    court(m, -8.85, 18.24, 9.69, 33.85, "d8c8b3", [(-5.48,23.2), (4.08,26.48)])
    court(m, -11, -5.5, 10.8, 5.7, "d6c09b", [])
    court(m, -12.01, -34.82, 7.44, -16.95, "baa982", [(-6.97,-27.2), (2.1,-23.4)])
    roof(m)
    m.light(-7.62, 29.9, 1.6, 5.17, "ffc684")
    m.light(6.69, 1.23, 1.71, 4.82, "ffd18e")
    m.light(-9.38, -18.45, 1.25, 5.63, "ffc48b")
