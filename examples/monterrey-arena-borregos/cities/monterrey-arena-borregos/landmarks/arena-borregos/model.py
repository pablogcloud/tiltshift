"""Arena Borregos · Monterrey, Nuevo León."""
from art import clear_glass, lit, metal, pavers, silvered, warm


PLACE = dict(
    name='Arena Borregos',
    at=[-100.28737601, 25.65063962],
    angle=87.48,
    group='building',
    view=[-0.6, -3.5, 1.66, 19.055, 56, -113],
    detail=132,
    replace=[[[-22, -24], [22, -24], [25, -20], [29, -14], [32, -6], [32, 6], [29, 14], [25, 20],
      [22, 24], [20, 24], [20, 41], [-18, 41], [-18, 24], [-22, 24], [-25, 20], [-29, 14],
      [-32, 6], [-32, -6], [-29, -14], [-25, -20]]],
    lot={'ground': [[-30.6, -30.6], [-27.6, -30.6], [-24, -29], [-20, -31.5], [20, -31.5],
                [24, -29], [27.6, -30.6], [30.6, -30.6], [30, -17], [33, -11], [35, -5],
                [35, 5], [33, 11], [30, 17], [30.6, 30.6], [27.6, 30.6], [21, 29], [21, 42],
                [-19, 42], [-19, 29], [-27.6, 30.6], [-30.6, 30.6], [-30, 17], [-33, 11],
                [-35, 5], [-35, -5], [-33, -11], [-30, -17]],
     'surface': 'plaza'},
)


CONCRETE = "e6e4dc"
PORCELAIN = "efeee8"
SOFFIT = "b9b7ad"
SHADE = "9a9a91"
SEAM = "adaea8"
EDGE = "e3e0d4"
GLAZING = clear_glass("344955")
SILL = metal("a3a7a6")
MULLION = metal("394446")
SMOKE = silvered("87989c")
SHADOW = "373836"
BRICK = "905d48"
CINDER = "7d5143"
WHITE = "dfddd4"
ALUMINIUM = metal("b1b5b3")
WARM = warm("c89b69")
LIGHT = lit("ffe1b0")


def shell_z(x, y):
    # A saddle with its high arch through the centre of each of four faces.
    # Use the compact fit near the centre and the longer section at the perimeter.
    u, v = max(x*x, y*y), min(x*x, y*y)
    return 13.39 + (.0028 + .0004*min(1, u/729))*u - (.0179 + .0003*min(1, u/729))*v


def skin(m):
    # +x faces north. The east portal runs left to right along the first edge.
    radial, transverse = (8, 22) if m.detail else (5, 12)
    for face in range(4):
        radius = 34.8 if face % 2 else 30.4

        def point(row, i, dz=0):
            t = 2*i/transverse - 1
            r = row/radial
            u, a = 24*t*r, (radius - (radius-24)*t*t)*r
            x, y = ((u, -a), (a, u), (-u, a), (-a, -u))[face]
            return x, y, shell_z(x, y)+dz

        for i in range(transverse):
            m.tri(point(0, 0), point(1, i), point(1, i+1), CONCRETE)
            for j in range(1, radial):
                finish = "e2e1da" if face and j % 2 else CONCRETE
                m.quad(point(j, i), point(j+1, i), point(j+1, i+1),
                       point(j, i+1), finish)
                if m.detail and j >= radial-3:
                    m.quad(point(j, i, -.33), point(j, i+1, -.33),
                           point(j+1, i+1, -.33), point(j+1, i, -.33), SOFFIT)
                if m.detail and (j > 2 or j == 2 and face):
                    m.wire(point(j, i, .022), point(j, i+1, .022), .046, SEAM)
            m.quad(point(radial, i, -.33), point(radial, i+1, -.33),
                   point(radial, i+1), point(radial, i), PORCELAIN)
            if not m.detail:
                m.quad(point(radial-2, i, -.33), point(radial-2, i+1, -.33),
                       point(radial, i+1, -.33), point(radial, i, -.33), SOFFIT)


def ribs(m):
    # Four diagonal valleys carried out over the concourse to low anchor blocks.
    steps = 14 if m.detail else 8
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        def section(j):
            u = .58 + (29.1-.58)*j/steps
            h = shell_z(u, u)
            w = .45 + .22*u/29.1
            # Left and right perpendicular to the diagonal.
            x, y = sx*u, sy*u
            a, b = (x+w*sy, y-w*sx), (x-w*sy, y+w*sx)
            return [(*a, h+.64), (*b, h+.64), (*b, h-.44), (*a, h-.44)]

        a = section(0)
        for k in range(1, steps+1):
            b = section(k)
            for i, paint in enumerate((PORCELAIN, EDGE, SOFFIT, EDGE)):
                j = (i+1) % 4
                m.quad(a[i], b[i], b[j], a[j], paint)
            a = b
        m.quad(*a, EDGE)
        m.box(28.98*sx, 28.98*sy, 0, 2.12, 2.12, 1.12, SHADE, top=EDGE)
    m.box(0, 0, 13.22, 2.13, 2.13, .89, EDGE, top=PORCELAIN)


def header(m, wall, lower, finish, trim, lightwell=False):
    pieces = 22 if m.detail else 12
    for i in range(pieces):
        l, r = wall.length*i/pieces, wall.length*(i+1)/pieces
        a = shell_z(*wall.xy(l))-.18
        b = shell_z(*wall.xy(r))-.18
        trim_height = .83 if lightwell else .22
        m.quad(wall.pt(l, lower), wall.pt(r, lower),
               wall.pt(r, b-trim_height), wall.pt(l, a-trim_height), finish)
        m.quad(wall.pt(l, a-trim_height), wall.pt(r, b-trim_height),
               wall.pt(r, b), wall.pt(l, a), trim)
        if i and (m.detail or i % 2 == 0):
            wall.box(l, lower, .14, .18, a-lower-.08, WHITE if lightwell else MULLION, .09)


def entrance(m, front):
    # The translucent panels form a T set into the deeper, blue-grey window grid.
    header(m, front, 3.65, GLAZING, MULLION)
    front.panel(22, 3.74, 8, 5.21, "c6c8c1", .05)
    front.panel(22, 7.2, 35, 1.92, "c6c8c1", .05)
    for h, width in ((4.03, 42), (5.4, 42), (7.13, 41), (8.12, 38.6),
                     (9.1, 36.1), (10.56, 31.4), (12.03, 26), (13.38, 18.3)):
        front.panel(22, h, width, .11, MULLION, .154)
    front.panel(22, .1, 23.6, 3.56, SHADOW)
    front.panel(22, .14, 8.3, 3.26, GLAZING, .09)
    for direction in (-1, 1):
        center = 22+direction*16.5
        front.panel(center, 1.12, 3.54, 1.56, GLAZING)
        front.box(center, .99, 3.98, .47, .16, WHITE, .13)
        front.panel(22+direction*12.9, .1, 1.68, 2.67, SMOKE)
        if m.detail:
            for offset in (-1.76, 0, 1.76):
                front.box(center+offset, 1.10, .11, .15, 1.59, ALUMINIUM, .052)
            front.panel(22+direction*8.42, 1.85, 4.23, .35, WARM, .11)
    for i in range(7):
        front.box(17.86+1.38*i, .12, .13, .14, 3.22, ALUMINIUM, .16)
    front.panel(22, 2.71, 8.27, .64, WARM, .16)
    if m.detail:
        for i in range(6):
            front.panel(18.58+1.38*i, .92, 1.31, .084, ALUMINIUM, .19)
    m.box(0, -27.35, 3.36, 39.6, 6.95, .36, WHITE, top="bebfb7")
    m.box(0, -30.84, 3.34, 39.74, .11, .15, ALUMINIUM)
    m.box(0, -27.72, 0, 37.7, 7.36, .1, pavers("b9a58f"))
    for x in (-18.6, -13.5, -7.5, 7.5, 13.5, 18.6):
        m.column(x, -29.85, 0, .14, 3.36, MULLION, 6)
    for x in (-17.1, -10, -3, 3, 10, 17.1):
        if m.detail:
            m.box(x, -27.44, 3.29, 2.14, .19, .072, LIGHT)
        m.light(x, -27.44, 3.15, 6.32, "ffd4a0")
    for x in (-9, 9):
        m.light(x, -25.8, 10.5, 9, "ddedff")


def sides(m, shell):
    # The shallow concourse has a dark recessed band under the spectator levels.
    for i, wall in enumerate(shell):
        if i in (0, 8):
            continue
        length = wall.length
        mid = length/2
        segments = 4 if m.detail else 2
        for j in range(segments):
            l, r = length*j/segments, length*(j+1)/segments
            a = shell_z(*wall.xy(l))-.13
            b = shell_z(*wall.xy(r))-.13
            m.quad(wall.pt(l, 3.65), wall.pt(r, 3.65),
                   wall.pt(r, b-1.44), wall.pt(l, a-1.44), SHADE)
            m.quad(wall.pt(l, a-1.44), wall.pt(r, b-1.44),
                   wall.pt(r, b), wall.pt(l, a), SMOKE)
            if m.detail:
                wall.box(l, 3.65, .20, .16, a-3.78, EDGE, .06)
        wall.box(mid, 3.53, length+.07, .39, .29, WHITE)
        wall.panel(mid, .24, length-.42, 2.94, GLAZING)
        wall.box(.23, 0, .37, .44, 3.59, SOFFIT)
        if m.detail:
            for offset in (.33, .66):
                wall.box(length*offset, 0, .13, .17, 3.55, MULLION)
            wall.panel(mid, 2.61, length-.46, .09, SILL, .082)
        if i in (3, 5, 11, 13):
            wall.box(mid, 2.98, 3.55, 1.35, .21, EDGE, .51)
            wall.panel(mid, .13, 2.94, 2.12, SMOKE, .07)
            m.light(*wall.xy(mid, 1), 2.7, 5.9, "ffdaad")


def rear(m, wall):
    header(m, wall, 3.65, CINDER, SMOKE, True)
    for h, w in ((9, 34), (11.4, 27.5), (13.2, 17)):
        wall.panel(22, h, w, .11, WHITE, .127)
    # The return has a lower central bay behind the shell. Keep the trees separate.
    for x, width, z in ((-12.8, 10.4, 8.38), (1, 17.2, 7.68), (14.8, 10.4, 8.28)):
        m.box(x, 32.5, 0, width, 17, z, "b9ab99", top="aba9a2", bottom=False)
        back = m.wall((x+width/2, 41), (x-width/2, 41))
        back.box(width/2, z-.21, width+.12, .36, .33, WHITE)
        back.panel(width/2, 4.78, width-1.12, 1.59, GLAZING)
        back.panel(width/2, .17, 2.88, 2.61, MULLION)
        if m.detail:
            back.row(5, 4.78, 1.59, .135, WHITE, .51, .095)
            for j in (-1, 1):
                m.box(x+j*(width/2-.12), 32.5, z-.02, .22, 17, .21, WHITE)
            if x != 1:
                m.box(x, 37.8, z, 2.5, 1.63, .67, SILL, top=SHADE)
                m.column(x, 37.8, z+.67, .47, .15, MULLION, 8)
        m.light(x, 41.45, 3.28, 5.33, "ffdec1")


def build(m):
    footprint = PLACE["replace"][0]
    ring = footprint[:9] + footprint[13:]
    walls = m.walls(ring)
    m.prism(ring, 0, 3.65, BRICK, cap=False)
    skin(m)
    ribs(m)
    entrance(m, walls[0])
    sides(m, walls)
    rear(m, walls[8])
