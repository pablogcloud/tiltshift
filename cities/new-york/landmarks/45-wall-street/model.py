"""45 Wall Street. Local +X faces William Street and -Y faces Exchange Place.

The plan follows the city footprint. Setbacks and roof levels follow the
city roof survey, moved 0.9 m to sit squarely on that footprint.
"""
from math import cos, pi, sin
from art import clear_glass, glass, metal, pavers, room_window, warm, window

PLACE = dict(name="45 Wall Street", at=[-74.00993, 40.7062], angle=-24.66,
             group="tower", view=[0, 0, 70, 18.35, 45, 285],
             anchor=[0, 0, 113], detail=80, replace=[[-.3, .6, 8, 8]])

stone = "e3d5be"
pale = "eee3cf"
shade = "9d9283"
granite = "57565a"
rough = "b9a48f"
bronze = metal("4c453d")
frame = metal("6d6a64")
steel = metal("a5aaa9")
gravel = "a99d8b"
deck = pavers("c3ad8c")
pit = "6e6d6b"
dark = glass("2f3c46")
DAY = ["41535f", "4b5e69", "384853", "566973"]

# Footprint corners, then each setback going up.
base = [(-11.22,-30.94), (15.85,-30.94), (15.85,24.28), (-15.26,33.38),
        (-21.62,-1.64), (-11.22,-1.64)]
fourteenth = [(-11.22,-26.87), (12.05,-26.87), (12.05,-8.82), (15.85,-8.82),
              (15.85,24.28), (-15.26,33.38), (-21.62,-1.64), (-11.22,-1.64)]
sixteenth = [(-11.22,-26.87), (12.05,-26.87), (12.05,23.76), (-15.7,31.11),
             (-21.62,-1.64), (-11.22,-1.64)]
twentieth = [(-11.22,-23.38), (8.35,-23.38), (8.35,21.03), (-16.38,27.36),
             (-21.62,-1.64), (-11.22,-1.64)]
crown = [(-11.22,-17.4), (2.55,-17.4), (2.55,-1.63), (4.55,-1.63),
         (4.55,15.98), (-17.45,21.44), (-21.62,-1.64), (-11.22,-1.64)]

# Bay centre and opening width in metres along each street wall.
WILLIAM = [(2.6,1.7), (6.4,1.7), (12.2,4.6), (18.6,4.6), (25.2,4.4), (31.05,4.4),
           (36.9,4.4), (42.75,4.4), (48.6,4.4), (52.75,1.7)]
WALL = [(2.7,1.7), (6.2,1.4), (11.6,4.3), (17.4,4.3), (23.2,4.3), (29.1,2.9)]
EXCHANGE = [(2.2,1.7), (6.5,3.7), (11.5,3.7), (16.5,3.7), (21.1,1.7), (24.5,1.7)]


def bays_on(w, street, bays):
    """Carry the street bays up to a setback wall and drop clipped ones."""
    offset = (w.a[0]-street.a[0])*street.cs + (w.a[1]-street.a[1])*street.sn
    for centre, width in bays:
        s = centre-offset
        if s-width/2 < .75 or s+width/2 > w.length-.75:
            width = 1.7
            if s-width/2 < .7 or s+width/2 > w.length-.7:
                continue
        yield s, width


def windows(w, bays, z, top, floors):
    m = w.model
    rise = (top-z)/floors
    for j, (s, width) in enumerate(bays):
        for k in range(floors):
            y = z+k*rise+.86
            h = 1.92
            n = (j*7+k*5) % 4
            color = room_window(DAY[n], *w.pt(s, y))
            w.panel(s, y, width, h, color, .07)
            if m.detail:
                w.panel(s, y+h-.17, width, .17, "3c3a38", .1)
                w.panel(s, y-.17, width+.2, .17, shade, .1)
                lights = 4 if width > 4 else 3 if width > 2.5 else 2
                for i in range(1, lights):
                    w.panel(s-width/2+i*width/lights, y, .085, h-.17, frame, .11)


def coping(w, z, height=.9):
    """A parapet standing on the wall line."""
    w.box(w.length/2, z, w.length, .36, height, stone, -.18, pale)
    if w.model.detail:
        w.panel(w.length/2, z-.34, w.length, .16, shade, .1)


def facade(m, ring, z, top, floors, faces, streets):
    walls = m.walls(ring)
    for i, side in faces.items():
        street, bays = streets[side]
        windows(walls[i], list(bays_on(walls[i], street, bays)), z, top, floors)
    return walls


def tower(m):
    m.prism(base, -2.5, 42.8, stone, gravel)
    m.prism(fourteenth, 42.8, 53.2, stone, gravel)
    m.prism(sixteenth, 53.2, 60.3, stone, gravel)
    m.prism(twentieth, 60.3, 74, stone, deck)
    m.prism(crown, 74, 98.5, stone, deck)
    ground = m.walls(base)
    streets = dict(e=(ground[0],EXCHANGE), w=(ground[1],WILLIAM), n=(ground[2],WALL))
    windows(ground[0], EXCHANGE, 5.2, 42.8, 11)
    windows(ground[1], WILLIAM, 5.2, 42.8, 11)
    windows(ground[2], WALL, 5.2+37.6/11, 42.8, 10)
    # The south end stops here while the main block climbs three more floors.
    coping(ground[0], 42.8)
    coping(m.wall((15.85,-30.94), (15.85,-8.82)), 42.8)
    walls = facade(m, fourteenth, 42.8, 53.2, 3, {0:"e",1:"w",3:"w",4:"n"}, streets)
    for i in (3,4):
        coping(walls[i], 53.2)
        w = walls[i]
        w.box(w.length/2, 51.95, w.length+.2, .3, .28, pale)
    w = m.wall((12.05,-8.82), (15.85,-8.82))
    coping(w, 53.2)
    walls = facade(m, sixteenth, 53.2, 60.3, 2, {0:"e",1:"w",2:"n"}, streets)
    for w in walls[:3]:
        coping(w, 60.3)
    walls = facade(m, twentieth, 60.3, 74, 4, {0:"e",1:"w",2:"n"}, streets)
    for w in walls[:3]:
        coping(w, 74)
    walls = facade(m, crown, 74, 98.5, 7, {0:"e",1:"w",3:"w",4:"n"}, streets)
    for i in (0,1,3,4):
        coping(walls[i], 98.5)
    return ground


def street_level(m, ground):
    # Tall battered openings along William Street and the Exchange corner.
    def slot(w, s, z=.9, top=4.95):
        w.model.quad(w.pt(s-.8,z,.08), w.pt(s+.8,z,.08),
                     w.pt(s+1.02,top,.08), w.pt(s-1.02,top,.08), dark)
        if m.detail:
            m.quad(w.pt(s+.8,z,.1), w.pt(s+.96,z,.1), w.pt(s+1.18,top,.1),
                   w.pt(s+1.02,top,.1), shade)
            for y in (2.2,3.55):
                w.panel(s, y, 1.45, .08, bronze, .11)
    south, east, north = ground[:3]
    for w in (south, east):
        w.box(w.length/2, -2.5, w.length+.12, .16, 3.4, granite, top=granite)
    for s, _ in WILLIAM:
        slot(east, s)
    for s in (16.9,21.1,24.5):
        slot(south, s)
    # Vehicle entry and service doors on Exchange Place.
    south.panel(8.7, 0, 6.2, 4.1, bronze, .17)
    south.panel(8.7, .05, 5.6, 3.6, "34363a", .2)
    south.panel(2.7, 0, 2.6, 3.2, bronze, .17)
    if m.detail:
        for y in range(1,6):
            south.panel(8.7, y*.62, 5.6, .05, frame, .23)
        south.box(8.7, 4.15, 6.8, .7, .25, pale)

    portal(m, north)


def portal(m, w):
    # A corner shop and a narrow side door flank the three-bay entrance.
    w.box(w.length/2, -2.5, w.length+.12, .16, 3.1, granite, top=granite)
    w.panel(4.4, .5, 3.9, 3.7, bronze, .12)
    w.panel(4.4, .7, 3.5, 3.2, window("5e6d74"), .16)
    if m.detail:
        for d in (-.85,0,.85):
            w.panel(4.4+d, .7, .09, 3.2, bronze, .2)
    w.panel(29.1, 0, 2.7, 3.4, bronze, .12)
    w.panel(29.1, .2, 2.2, 2.9, dark, .16)
    w.panel(29.1, 5.4, 2.9, 1.9, dark, .1)
    left, right = 8.65, 26.15
    w.panel((left+right)/2, 0, right-left, 8.1, bronze, .1)
    for s in (9.15,14.5,20.3,25.65):
        w.box(s, 0, 1.15, .72, 8.1, rough)
        if m.detail:
            for y in range(1,8):
                w.panel(s, y*1.02, 1.15, .07, shade, .38)
            for k in (-1,1):
                w.panel(s+k*.7, 0, .16, 8.1, "7d4a3b", .13)
    for i, s in enumerate((11.8,17.4,23)):
        entry = i == 1
        w.panel(s, .1, 3.6, 3.7, warm("ffc98b") if entry else window("64727a"), .16)
        w.panel(s, 5.35, 3.6, 2.1, dark, .16)
        if m.detail:
            w.panel(s, 3.95, 3.9, 1.1, metal("776f5f"), .18)
            for d in (-.9,0,.9):
                w.panel(s+d, 5.35, .1, 2.1, frame, .2)
                w.panel(s+d, .1, .1, 3.7, bronze, .2)
            if entry:
                w.panel(s, 2.75, 3.6, .14, bronze, .22)
    # Projecting metal cornice with a scalloped edge.
    mid = (left+right)/2
    w.box(mid, 8.1, right-left+.7, 1.5, .24, bronze, .55)
    w.box(mid, 8.34, right-left+1, 1.95, .2, metal("6b6252"), .75)
    if m.detail:
        for i in range(24):
            w.box(left+(i+.5)*(right-left)/24, 7.75, .22, 1.2, .35, bronze, .5)
    canopy(m, w, 17.4)
    for s in (14.5,20.3):
        x, y = w.xy(s, .58)
        m.column(x, y, 3, .17, 1.15, warm("ffe4bd"), 8)
        if m.detail:
            m.column(x, y, 2.85, .23, .15, steel, 8)
            m.column(x, y, 4.15, .23, .15, steel, 8)
    m.light(*w.pt(17.4, 3.4, 1.8), 6, "ffc98b")
    # Two bare staffs lean out beside the corner windows.
    for d in (-.35,.35):
        m.beam(w.pt(4.45+d, 7.7, .1), w.pt(4.45+d*3, 13.6, 3.9), .085, "e8e3d6", 5)
        if m.detail:
            m.column(*w.xy(4.45+d*3, 3.9), 13.55, .16, .3, metal("c9a14b"), 6)
    if m.detail:
        w.box(4.45, 7.35, 1.3, .3, .6, bronze)


def canopy(m, w, s):
    """A rounded glass awning on a curved steel spine."""
    n = 10 if m.detail else 6
    edge = []
    for i in range(n+1):
        a = pi*i/n
        edge.append((s-2.35*cos(a), 4.55+.75*sin(a), .2+3.5*sin(a)))
    sheet = clear_glass("b4d3cd")
    hub = w.pt(s, 4.25, .2)
    for p, q in zip(edge, edge[1:]):
        m.tri(hub, w.pt(*q), w.pt(*p), sheet)
        m.beam(w.pt(*p), w.pt(*q), .09, steel, 4)
    if m.detail:
        for p in edge[1:-1]:
            m.beam(hub, w.pt(*p), .055, steel, 4)


def roof(m):
    """Mechanical court: a tall screen around open cooling bays."""
    wall = "d9ccb6"
    # Court floor covers the terrace paving inside the screen.
    m.cap([(-10.95,-13.7), (-1.65,-13.8), (-1.42,12.3), (-10.95,14.95)], 101.6, pit)
    # Outer faces stand straight on the terrace, with clear floor inside.
    screen = [((-10.95,-14), (-1.38,-14.17)), ((-1.38,-14.17), (-1.13,12.56)),
              ((-1.13,12.56), (-10.94,15.21))]
    for a, b in screen:
        w = m.wall(a, b)
        w.box(w.length/2, 98.5, w.length, .32, 13.5, wall, -.16, pale)
    w = m.wall((-10.94,-1.69), (-10.94,-14))
    w.box(w.length/2, 98.5, w.length, .32, 13.5, wall, -.16, pale)
    # Lift, stair and tank enclosures on the party-wall side.
    for ring, top, cap in [
        ([(-10.94,-7.55), (-8.1,-7.55), (-8.1,-3.37), (-10.94,-3.37)], 105.3, gravel),
        ([(-16.65,-1.64), (-8.18,-1.64), (-8.18,.8), (-16.65,.6)], 106.1, gravel),
        ([(-19.3,-1.64), (-16.65,-1.64), (-16.65,.6), (-19.3,.5)], 109.8, gravel),
        ([(-21.62,-1.64), (-19.3,-1.64), (-19.3,.5), (-8.15,.85),
          (-8.15,4.66), (-20.52,4.62)], 112.6, "8b8d8c"),
        ([(-17.22,4.62), (-8.15,4.66), (-8.15,6.44), (-17.22,6.41)], 110.1, "80817e"),
        ([(-20.52,4.62), (-17.22,4.62), (-17.22,6.41), (-8.15,6.44),
          (-8.11,12.04), (-11.03,10.01), (-19.5,10.18)], 106.1, pit),
        ([(-19.5,10.18), (-11.03,10.01), (-10.94,15.21), (-18.23,17.16)], 111.2, "878c90"),
    ]:
        m.prism(ring, 98.5, top, wall, cap)
    # Five cooling units share the long eastern bay.
    for y in (8.7,4.4,-.2,-5.2,-10.4):
        m.box(-4.6, y, 101.6, 4.5, 3.1, 4.1, steel, top="8c9191", bottom=False)
        m.column(-4.6, y, 105.7, 1.25, .5, frame, 12 if m.detail else 6, cap="3e4244")
        if m.detail:
            for k in range(3):
                a = k*pi/3
                dx, dy = 1.15*cos(a), 1.15*sin(a)
                m.beam((-4.6-dx,y-dy,106.25), (-4.6+dx,y+dy,106.25), .06, steel, 4)
    for y in (6.55,2.1,-7.8):
        m.box(-4.75, y, 101.6, 6.4, .25, 7.4, wall, bottom=False)
    terraces(m)


def terraces(m):
    hedge = "5c7a48"
    # Lounge terrace around the crown, then planted terraces eight floors below.
    beds = [(1.7,-15.2,.9,3,98.5), (3.7,3.2,.8,4.4,98.5), (3.7,11,.8,4.4,98.5),
            (-6.5,-22.4,5,1,74), (.8,-22.4,5,1,74), (7.4,-14.5,.9,5,74),
            (7.4,-4,.9,5,74), (7.4,6.5,.9,5,74), (7.4,14.6,.9,4,74)]
    for x, y, a, b, z in beds:
        m.box(x, y, z, a, b, .55, "927a5f", bottom=False)
        m.box(x, y, z+.55, a*.8, b*.94, .6, hedge, bottom=False)
    if not m.detail:
        return
    for y in (-9,1.5,11.5):
        m.box(6.5, y, 74, 3.2, .14, 1.8, "a98f6d", bottom=False)
    for x, y, z in [(1,-10.5,98.5), (1,-5.5,98.5), (1.6,2.2,98.5), (1.6,8,98.5),
                    (-7.5,-15.8,98.5), (-3.5,-15.8,98.5), (6,-12,74), (6,-1.5,74),
                    (6,4.5,74), (-4,-20,74), (3,-20,74)]:
        m.column(x, y, z+.68, .52, .07, "8a6d4c", 8)
        m.box(x, y, z, .12, .12, .68, bronze, bottom=False)
        for k in (-1,1):
            m.box(x, y+k*.95, z, .55, .5, .45, "a98b63", bottom=False)
    # A light rail tops the lounge parapet.
    for a, b in ((crown[0],crown[1]), (crown[1],crown[2]), (crown[3],crown[4])):
        m.beam((*a,99.75), (*b,99.75), .05, steel, 4)


def build(m):
    ground = tower(m)
    street_level(m, ground)
    roof(m)
