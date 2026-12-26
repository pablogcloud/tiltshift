"""Museo de Arte Contemporáneo de Monterrey · Monterrey, Nuevo León."""
from art import glass, metal, rectangle, warm


PLACE = dict(
    name='Museo de Arte Contemporáneo de Monterrey',
    at=[-100.30980957, 25.66473214],
    angle=-11.3,
    group='building',
    view=[-3.7, -2.5, 4.65, 18.62, 65, 126],
    detail=118,
    replace=[[[-40.2, -43.2], [-21, -43.2], [-21, -45.8], [8.6, -45.8], [8.6, -32], [25.6, -32],
      [26.8, -6.2], [44.5, -6.2], [40, 42.6], [-22.4, 42.6], [-22.4, 25.65],
      [-40.2, 25.65]]],
    lot={'ground': [[-23.26, 41.96], [-27.81, 41.96], [-27.81, 26.51], [-41.06, 26.51],
                [-41.06, -44.06], [-21.86, -44.06], [-21.86, -46.66], [9.46, -46.66],
                [9.46, -32.86], [26.42, -32.86], [27.62, -7.06], [45.44, -7.06],
                [40.78, 43.46], [-23.26, 43.46]],
     'surface': 'plaza'},
    anchor=[7.8, 5.2, 18.3],
)


# Lime-washed planes meet directly. Reserve the deep ochres for the returns
# and the saturated violet for the three porch columns.
RED = "cf533b"
RUSSET = "bb452f"
PAPRIKA = "db6143"
SILL = "dfc5a1"
BAND = "f0dfc8"
DECK = "cfc6b7"
SHADE = "66312c"
FRAME = metal("77736e")
DARK = glass("453638")
SKY = glass("708589")


def panel(m, x0, y0, x1, y1, base, top, color, roof=None):
    m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-base, color, top=roof)


def lip(m, ring, z, depth=.22, height=.49, color=RED):
    for side in m.walls(ring):
        side.box(side.length/2, z-.015, side.length, depth, height, color,
                 out=-depth/2+.025, top=BAND)


def entrance(m):
    # The masonry above the entry is carried across a deep portico.
    # Windows are slots between piers. The three columns stand clear of the
    # entrance doors and are retained even in the distant model.
    left, right = -22.4, -17.2
    floor = .98
    panel(m, -24.46, 25.62, right, 40.86, 0, floor, SILL, BAND)
    n = 7 if m.detail else 3
    for i in range(n):
        x = -27.0+2.54*i/n
        panel(m, x, 25.7, x+2.54/n, 40.78, 0, floor*(i+1)/(n+1), SILL, BAND)
    panel(m, left, 39.0, right, 42.6, 0, 1.98, SILL, BAND)
    panel(m, left, 39.0, right, 42.6, 1.98, 4.79, RED)
    panel(m, left, 25.65, right, 42.6, 4.79, 10.09, RED)
    panel(m, left, 25.65, right, 42.6, 12.69, 16.67, RED, DECK)
    panel(m, -20.91, 25.65, right, 42.6, 10.09, 12.69, RUSSET)
    panel(m, left, 39.38, -20.91, 42.6, 10.09, 12.69, RED)
    pitch = 13.73/8
    for i in range(8):
        y = 25.65+pitch*i
        panel(m, left, y, -20.91, y+.39, 10.09, 12.69, RED)
        panel(m, -20.95, y+.39, -20.91, y+pitch, 10.12, 12.64, DARK)
        panel(m, left, y+.39, -22.2, y+pitch, 10.79, 10.9, PAPRIKA, BAND)
        if m.detail:
            for j in range(5):
                cy = y+.39+(j+.5)*(pitch-.39)/5
                m.box(-22.3, cy, 10.09, .19, .093, .71, RED)
        else:
            panel(m, -22.3, y+.39, -22.2, y+pitch, 10.09, 10.79, SHADE)
    for y in (28.49, 32.4, 36.31):
        m.column(-21.13, y, floor, .58, 4.79-floor, "7750a4", 18 if m.detail else 8)
        if m.detail:
            m.column(-21.13, y, floor, .60, .11, "5b4071", 18)
        m.light(-20.18, y, 4.16, 5.8, "ffbf72")
    wall = m.wall((right, 39), (right, 25.65))
    wall.panel(6.68, floor, 13.32, 3.81, SHADE)
    for s in (2.05, 11.31):
        wall.panel(s, floor, 3.35, 3.32, warm("81573c"), .07)
        for j in (-1, 0, 1):
            wall.panel(s+j*1.39, floor, .11, 3.32, FRAME, .13)
    if m.detail:
        panel(m, -20.41, 26.0, -20.12, 38.7, 4.70, 4.8, warm("facb84"))
        for x in (-22.82, -23.48, -24.14):
            panel(m, x, 25.91, x+.04, 40.56, .98, 1.005, "cbb7a0")
    m.light(-25.4, 32.3, 4.68, 8.65, "ffb56b")
    m.light(-23.25, 39.53, 3.45, 4.75, "ffa95d")


def pierced_corner(m):
    # A square opening on each face of the corner. Leave both voids open
    # through the returns so the sky remains visible as the camera turns.
    panel(m, -40.2, 19.42, -22.4, 25.65, 0, 2.13, SILL)
    panel(m, -40.2, 19.42, -22.4, 25.65, 2.13, 9.51, RUSSET, "ad5842")
    for a, b in [(-40.2, -38.91), (-35.71, -22.4)]:
        panel(m, a, 24.92, b, 25.65, 9.51, 13.04, RUSSET)
    for a, b in [(19.42, 20.39), (23.57, 24.92)]:
        panel(m, -40.2, a, -39.5, b, 9.51, 13.04, RED)
    panel(m, -40.2, 24.92, -22.4, 25.65, 13.04, 14.49, RUSSET, PAPRIKA)
    panel(m, -40.2, 19.42, -39.5, 24.92, 13.04, 14.49, RED, PAPRIKA)
    panel(m, -22.98, 19.42, -22.4, 24.92, 9.51, 14.49, RUSSET)
    m.light(-34.0, 26.44, 3.74, 8.54, "ffb663")
    m.light(-36.12, 22.94, 10.11, 4.2, "ffc477")
    if m.detail:
        m.box(-31.3, 25.72, 2.10, 17.8, .17, .18, BAND)
        apron = m.wall((-22.4, 25.66), (-40.2, 25.66))
        for k in range(20):
            apron.panel(.88+k*.455, 1.4, .3, .25, "8f7561", .04)


def street_wing(m):
    panel(m, -40.2, -43.2, -21, 19.42, 0, 2.13, SILL)
    panel(m, -40.2, -43.2, -21, 19.42, 2.13, 14.1, RED, DECK)
    panel(m, -22.4, 19.42, -17.2, 25.65, 0, 16.67, RED, DECK)
    west = m.wall((-40.2, 25.65), (-40.2, -43.2))
    west.box(west.length/2, 2.10, west.length, .19, .18, BAND, .05)
    # Stepped projections along Zuazua, behind the court wall.
    for i in range(5):
        s = 7.8+i*2.45
        height = 14.07-i*.46
        west.box(s, 2.3, .72, 1.22, height-2.3, RUSSET, out=.12, top=PAPRIKA)
        if m.detail:
            west.panel(s+.65, 2.55, .27, height-2.83, SHADE)
    for s in (23.7, 31.2, 39.1, 49.3, 57.3, 64.6):
        west.panel(s, 3.5, 4.2, 8.55, RUSSET)
        west.panel(s, 4.1, 3.19, 6.55, DARK, .09)
        west.box(s, 10.72, 4.44, 1.15, .39, RUSSET, .19, top=RED)
        for dx in (-1, 1):
            west.box(s+dx*1.79, 3.51, .39, .75, 7.59, RED, .18)
        if m.detail:
            west.panel(s, 4.14, .13, 6.47, FRAME, .13)
            west.panel(s, 7.2, 3.21, .11, FRAME, .13)
    for s in (14.4, 39.3, 58):
        m.light(*west.pt(s, 3.82, .95), 7.47, "ffa765")
    lip(m, rectangle(-30.6, -11.89, 19.2, 62.62), 14.1, color=RUSSET)
    if m.detail:
        # Small linking shield and the silhouette of the gallery clerestories.
        for y in (-24.28, -14.98, -5.60, 3.68, 12.91):
            panel(m, -25.45, y, -22.1, y+5.77, 14.1, 14.27, "cebfaa", "eee4d3")
            for i in range(3):
                panel(m, -25.02+i, y+.4, -24.44+i, y+5.47, 14.27,
                      14.63, "958371", glass("899795"))
        for i in range(4):
            panel(m, -36.8, -38+i*2.8, -26.3, -36+i*2.8, 14.1, 14.52, FRAME, SKY)
        for y in (-13, -2, 9):
            panel(m, -35.54, y, -32.15, y+5, 14.1, 14.65, "c6baa8", BAND)



def gardens(m):
    # The east elevation follows the side street, which is oblique to
    # the gallery grid. The terraces below the tall corner remain open.
    north = [(-17.2, -6.2), (44.5, -6.2), (40.0, 42.6), (-17.2, 42.6)]
    m.prism(north, 0, 2.08, SILL)
    m.prism(north, 2.08, 16.68, PAPRIKA, DECK)
    panel(m, -21, -6.2, -17.2, 19.42, 0, 16.67, RED, DECK)
    front = m.wall((40.0, 42.6), (-22.4, 42.6))
    front.box(31.2, 2.04, 62.4, .21, .16, BAND, .04)
    for s in (4.4, 12.14, 21.6, 30.05, 39.32, 48.7, 55.76):
        h = 10.37 if s not in (21.6, 48.7, 55.76) else 6.19
        top = 14.45
        width = 1.77 if h > 10 else 2.41
        front.panel(s, top-h, width, h, "a67961")
        front.panel(s, top-h+.19, width*.75, h-.39, DARK, .09)
        if h < 10:
            front.panel(s, 2.29, width, 3.89, "a67961")
            front.panel(s, 2.49, width*.75, 3.53, glass("503e36"), .09)
        if m.detail:
            front.box(s+.45*width, top-h, .19, .47, h, SILL, .1)
            front.box(s, top-h, width, .46, .16, BAND, .1)
            front.panel(s, top-h+.32, .05, h-.58, FRAME, .16)
    for s in (10.48, 29.14, 44.0):
        m.light(*front.pt(s, 3.55, .91), 7.4, "ffb06c")
    east = m.wall(north[1], north[2])
    for s in (5.5, 12.1, 26.71, 33.08, 39.65):
        east.panel(s, 3.61, 3.04, 8.94, RUSSET)
        east.panel(s+.27, 3.84, 1.83, 8.46, glass("626263"), .13)
        if m.detail:
            for z in (6.7, 9.49):
                east.panel(s+.27, z, 1.86, .17, FRAME, .16)
    lip(m, north, 16.68)
    # High east head and the chamfered garden walls around it.
    panel(m, 26.41, 21.82, 38.73, 38.76, 16.68, 25.93, RED, "a56046")
    lip(m, rectangle(32.57, 30.29, 12.32, 16.94), 25.93, height=.47, color=PAPRIKA)
    panel(m, 27.63, 22.72, 37.45, 37.34, 25.93, 26.02, "c1ac93", DECK)
    if m.detail:
        service = m.wall((26.41, 21.82), (38.73, 21.82))
        for i in range(4):
            service.panel(2.46+2.44*i, 17.01, 1.93, 1.82, "863b2c")
            for j in range(5):
                service.panel(2.46+2.44*i, 17.1+j*.32, 1.94, .08, FRAME, .08)
        for y in (23.8, 34.4):
            panel(m, 29.1, y, 35.9, y+1.65, 26.02, 26.36, "a28c75", BAND)
    # A shallow planted court beside the well is walled in, not occupied.
    panel(m, 15.5, 24, 26.36, 38.8, 16.68, 16.84, "b1a08b", "d8c5a5")
    panel(m, 15.5, 24, 26.36, 24.41, 16.84, 19.62, "bc4d42")
    panel(m, 15.5, 24, 15.87, 38.8, 16.84, 19.62, "b9544b")
    if m.detail:
        for j in range(4):
            panel(m, 18, 25.4+3.33*j, 24.85, 27.87+3.33*j,
                  16.84, 16.94, "bbad96", "cdc2af")
    for i in range(5):
        x = -2+i*3.5
        panel(m, x, 14.9, x+2.65, 35.3, 16.68, 17.67, "dfd7c5", SKY)
        if m.detail:
            for y in range(16, 35, 3):
                panel(m, x, y, x+2.65, y+.138, 17.67, 17.78, FRAME, BAND)


def south(m):
    shapes = [
        ([(-21, -45.8), (8.6, -45.8), (8.6, -32), (-21, -32)], 16.44),
        ([(-21, -32), (25.6, -32), (26.8, -6.2), (-21, -6.2)], 15.45),
    ]
    for ring, height in shapes:
        m.prism(ring, 0, 2.07, SILL)
        m.prism(ring, 2.07, height, RUSSET, DECK)
        lip(m, ring, height, color="b34932")
    panel(m, -14.25, -44.25, 5.9, -33.32, 16.44, 17.98, RED, BAND)
    panel(m, 10.13, -30.2, 24, -9.05, 15.45, 18.09, "c54b32", BAND)
    panel(m, -8.43, -26.4, 8.75, -14.72, 15.45, 16.55, "cabda7", BAND)
    service = m.wall((-21, -45.8), (8.6, -45.8))
    for s in (5.5, 10.5, 17.26, 22.26):
        service.panel(s, .09, 3.92, 4, glass("665352"))
        if m.detail:
            for j in range(9):
                service.panel(s, .26+j*.414, 3.92, .09, "887269", .099)
        service.box(s, 4.07, 4.38, .81, .36, "ce5938", .38)
    if m.detail:
        for s in (3.8, 14.11, 25.41):
            service.panel(s, 11.49, 3.8, 1.5, SHADE)
            for i in range(7):
                service.panel(s-1.76+.58*i, 11.49, .15, 1.5, RED, .12)
        for y in (-24.6, -19.35):
            for x in (-5.7, -1.74, 2.22, 6.18):
                m.box(x, y, 16.55, 3.5, 3.66, 1.25, "bab1a8", top="938979")
                m.column(x, y, 17.8, 1.24, .07, FRAME, 12)
                m.column(x, y, 17.87, .81, .09, "554f4c", 12)
                m.column(x, y, 17.96, .24, .08, "958d87", 8)
    for y in (-27.25, -23.35, -19.45, -15.55, -11.65):
        panel(m, 11.6, y, 22.5, y+1.72, 18.09, 18.54, FRAME, SKY)
    for x in (-6.34, -3.05, .24, 3.53, 6.82, 10.11):
        panel(m, x, -3.93, x+2.05, 11.86, 16.68, 17.34, "d2cbbf", SKY)
        if m.detail:
            for y in (-3.27, .19, 3.65, 7.11, 10.57):
                panel(m, x, y, x+2.05, y+.14, 17.34, 17.49, FRAME, BAND)


def build(m):
    gardens(m)
    street_wing(m)
    pierced_corner(m)
    entrance(m)
    south(m)
