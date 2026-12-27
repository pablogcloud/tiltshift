"""Casino Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, glass, metal, warm, washed


PLACE = dict(
    name='Casino Monterrey',
    at=[-100.3095623, 25.66615905],
    angle=-97.6,
    group='building',
    view=[1.84, -1.04, 2.08, 19.38, 66.0, 73.0],
    detail=126,
    replace=[[[-23.85, -17.16], [-8.55, -17.16], [-8.55, -32.15], [23.6, -32.15], [23.6, 14],
      [22.75, 32], [6.57, 32], [6.57, 29.1], [-5.93, 29.1], [-5.93, 34.24],
      [-23.85, 34.24]]],
    lot={'ground': [[-24.8, -19.3], [-9.95, -19.3], [-9.95, -32.6], [-11.63, -32.6],
                [-11.63, -35.82], [-9.95, -35.82], [-9.95, -37.23], [24.6, -37.23],
                [24.6, 13], [23.8, 33.2], [5.5, 33.2], [5.5, 30.3], [-4.94, 30.3],
                [-4.94, 35.1], [-24.8, 35.1]],
     'surface': 'plaza'},
)


STONE = "dedad0"
BAND = "c5beb1"
IVORY = "f3ede0"
SHADE = "afa493"
DADO = ashlar("b8aea1")
PORCH = washed("f1e4cb")
TRIM = metal("3d4140")
IRON = metal("242427")
GLASS = glass("425059")
AMBER = warm("aa9975")
GLAZE = glass("697879")
BRONZE = metal("605243")
PATINA = "817b71"
CAP = "b6b3ac"
TILE = "b5a99a"
CENTER = 7.525
WEST = -32.28
L, R = -8.55, 23.60


def band(m, x1, x2, y1, y2, z, h, tint, top=None):
    m.box((x1+x2)/2, (y1+y2)/2, z, x2-x1, y2-y1, h, tint, top=top,
          bottom=z > 0)


def rail(w, z, margin=0, height=.84, out=.03):
    n = max(1, round((w.length-2*margin)/.32))
    width = w.length-2*margin
    w.box(w.length/2, z+height-.13, width, .24, .13, IVORY, out)
    if w.model.detail:
        w.box(w.length/2, z, width, .19, .08, BAND, out)
        for i in range(n):
            u = margin+(i+.5)*width/n
            w.box(u, z+.07, .115, .135, height-.17, STONE, out)
    else:
        w.panel(w.length/2, z, width, height-.12, BAND, out)


def fan(w, s, z, span, height, tint):
    m = w.model
    if m.detail:
        w.arch(s, z-.1, span+.42, height+.35, SHADE, .072, 10)
        w.arch(s, z-.05, span+.31, height+.23, IVORY, .095, 10)
    w.arch(s, z, span, height, tint, .13, 9 if m.detail else 5)
    h = height-span/2
    w.box(s, z+h-.095, span+.05, .18, .19, STONE, .12)
    if m.detail:
        w.box(s, z+h-1.04, span+.03, .13, .155, IVORY, .155)
        for sign in (-1, 1):
            w.panel(s+sign*span*.237, z, .14, h-.96, IVORY, .19)
            w.box(s+sign*(span/2+.1), z, .18, .16, h, IVORY, .115)
        for j in range(1, 6):
            a = pi*j/6
            m.beam(w.pt(s, z+h, .191),
                   w.pt(s+cos(a)*span/2, z+h+sin(a)*span/2, .191), .053, IVORY, 4)
        w.box(s, z+height-.14, .41, .235, .53, IVORY, .153)
        w.box(s, z-.14, span+.53, .39, .17, IVORY, .12)


def loggia(m):
    a, b = CENTER-8.46, CENTER+8.46
    back = WEST+3.85
    band(m, L, R, WEST, -6.19, 0, 7.02, STONE)
    band(m, L, R, back, -6.19, 7.02, 10.15, STONE, TILE)
    for x1, x2 in [(L, a), (b, R)]:
        band(m, x1, x2, WEST, back, 7.02, 10.1, STONE)
    band(m, a, b, WEST, back, 15.85, 1.18, PORCH)
    front = m.wall((L, WEST), (R, WEST))
    center = front.length/2
    front.arch(center, 1.78, 4.6, 4.48, BRONZE, .102, 11)
    front.arch(center, 1.78, 4.17, 4.25, GLASS, .122, 11)
    if m.detail:
        front.arch(center, 1.78, 2.87, 3.76, BRONZE, .15, 9)
        front.arch(center, 1.78, 2.56, 3.63, AMBER, .18, 9)
        front.panel(center, 1.78, .125, 2.41, IRON, .21)
        for x in [-1.82, -1.56, 1.56, 1.82]:
            front.panel(center+x, 1.79, .082, 2.55, IRON, .205)
    for x in (1.54, 3.55, 5.56, 9.57, front.length-9.57,
              front.length-5.56, front.length-3.55, front.length-1.54):
        front.panel(x, 1.92, 1.19, 3.73, SHADE, .092)
        front.panel(x, 2, .96, 3.52, AMBER if x<9 or x>23 else GLASS, .14)
        if m.detail:
            front.panel(x, 3.52, 1.04, .11, IVORY, .185)
    inner = m.wall((a, back), (b, back))
    for u in (0, -5.5, 5.5):
        fan(inner, 8.46+u, 7.34, 3.91, 6.6, AMBER)
    if m.detail:
        for u in [-8.32, -2.77, 2.77, 8.32]:
            inner.box(8.46+u, 7.2, .48, .33, 8.53, PORCH)
        for w in (m.wall((a, WEST), (a, back)), m.wall((b, back), (b, WEST))):
            fan(w, w.length/2, 7.37, 2.32, 6.35, AMBER)
        m.beam((CENTER, WEST+1.95, 13.19), (CENTER, WEST+1.95, 15.86),
               .064, BRONZE, 5)
        m.column(CENTER, WEST+1.95, 12.2, .43, .99, AMBER, 8, upper=.31)
        m.light(CENTER, WEST+1.96, 12.81, 4.6, "ffe6b5", bulb=True)
    for sign in (-1, 1):
        x1, x2 = (L, a) if sign<0 else (b, R)
        fan(front, (x1+x2)/2-L, 7.63, 3.34, 6.53, AMBER)
        rail(m.wall((x1+1.92, WEST-.23), (x2-1.92, WEST-.23)), 7.47)
        if m.detail:
            for i in range(8):
                z = 7.82+i*.983
                r = 1.95
                for s in (x1+r/2, x2-r/2):
                    front.panel(s-L, z, r, .065, BAND, .053)
            front.box(x1-L+.16 if sign>0 else x2-L-.16, 7.24, .44, .54, 8.72, IVORY)
        for u in [2.11, 3.43]:
            x = CENTER+sign*u
            y = WEST+.53
            sides = 13 if m.detail else 7
            m.box(x, y, 7.04, 1.18, 1.18, .47, BAND)
            m.column(x, y, 7.47, .52, 7.83, STONE, sides, upper=.45)
            if m.detail:
                m.column(x, y, 7.43, .63, .24, IVORY, 12)
                m.column(x, y, 15.08, .52, .44, IVORY, 12, upper=.69)
                for j in range(0, 12, 2):
                    t = pi*j/12
                    m.beam((x+.51*cos(t), y-.51*sin(t), 7.75),
                           (x+.44*cos(t), y-.44*sin(t), 15.1), .043, BAND, 4)
            m.box(x, y, 15.43, 1.22, 1.27, .44, IVORY)
        m.light(CENTER+sign*5.5, WEST+.73, 10.15, 4.5, "ffe7b1")
    rail(m.wall((a, WEST-.125), (b, WEST-.125)), 7.24)
    # Projecting stepped courses continue around the more solid Abasolo flank.
    for z, h, offset, color in ((.0, 1.77, .08, DADO), (6.84, .46, .35, IVORY),
                                (15.76, .28, .27, BAND), (16.29, .42, .55, IVORY),
                                (16.97, .29, .26, STONE)):
        band(m, L-offset, R+offset, WEST-offset, -6.19, z, h, color)
    if m.detail:
        for z in (2.07, 2.84, 3.62, 4.42, 5.21, 6.05):
            front.panel(center, z, front.length, .063, BAND, .052)
        for x in (L, R):
            dx = -.07 if x==L else .07
            m.box(x+dx, -19.15, 17.23, .31, 26.34, .69, IVORY)
        m.box(CENTER, WEST, 17.19, R-L+.28, .37, .64, STONE)
        m.column(CENTER, WEST+.67, 17.15, .077, 4.25, TRIM, 6)
        for x in (-6.9, -.57, 2.34, 12.84, 16.5, 21.6):
            m.column(x, WEST, 17.65, .092, .47, BRONZE, 6)
    for w in (m.wall((R,WEST), (R,-6.2)), m.wall((L,-6.2), (L,WEST))):
        for u in (5.2, 11.74):
            fan(w, u, 7.82, 3.14, 6.13, GLASS)
        for u in [15.64, 18.19, 20.74, 23.29, 25.11]:
            for z in [9.04, 12.47]:
                w.panel(u, z, 1.27, 1.94, BAND, .092)
                w.panel(u, z+.08, 1.04, 1.74, GLASS, .14)
        if m.detail:
            for j in range(13):
                z = 1.98+.99*j
                if 6.34<z<7.4:
                    continue
                w.panel(w.length/2, z, w.length, .065, BAND, .047)
            for j in (1.43, 4.18, 6.1, 8.02, 11.87, 15.73, 17.65, 19.57):
                w.box(j, 1.84, 1.25, .13, 4.26, BAND, .076)
                w.panel(j, 1.91, 1.06, 4.13, STONE, .153)
            w.box(22.87, 2.03, 2.75, .16, 4.45, SHADE, .055)
            w.panel(22.87, 2.06, 2.38, 4.23, TRIM, .16)


def marquee(m):
    # Thin dark metal skirt interrupted by a shallow barrel of glazing.
    edge = -36.76
    band(m, L, R, edge, WEST, 0, 1.8, DADO, TILE)
    band(m, L, R, edge-.09, edge+.19, .0, 1.88, STONE)
    aw = m.wall((L, edge), (R, edge))
    rail(aw, 1.86, .1, .67)
    segments = 7
    for j in range(segments+1):
        x = L+.19+(R-L-.38)*j/segments
        m.box(x, edge, 0, .33, .42, 2.53, IVORY)
        if m.detail and j<segments:
            aw.panel(x-L+2.27, .22, 3.86, 1.31, BAND, .116)
            aw.panel(x-L+2.27, .31, 3.68, 1.14, STONE, .136)
    for sign in (-1, 1):
        x = CENTER+sign*9.61
        m.box(x, edge+.27, 1.81, .24, .24, 4.2, IRON)
        m.beam((x,edge+.27,4.7), (x+sign*.93,edge+.27,5.85), .087, TRIM, 5)
        x1, x2 = (L-.25, CENTER-3.33) if sign<0 else (CENTER+3.33, R+.25)
        band(m, x1, x2, edge, WEST, 5.84, .14, GLAZE)
        for y in [edge, WEST-.04]:
            band(m, x1, x2, y-.13, y+.13, 5.74, .33, IRON)
        if m.detail:
            for j in range(10):
                u = x1+(x2-x1)*j/10
                m.box(u, (edge+WEST)/2, 5.8, .12, WEST-edge, .26, IRON)
                m.beam((u,edge,6.04), (u+.52,edge,6.48), .053, TRIM, 4)
                m.beam((u+.52,edge,6.48), (u+1.09,edge,6.04), .053, TRIM, 4)
            for j in range(2):
                u = x1+(x2-x1)*(j+.42)/2
                m.beam((u,edge,6), (u,WEST,6.87), .054, IRON, 4)
        m.light(CENTER+sign*2.91, WEST-.49, 4.3, 4, "ffdc91", bulb=True)
    n = 10 if m.detail else 5
    for j in range(n):
        def point(i, y, dz=0):
            u = 2*i/n-1
            return CENTER+u*3.33, y, 5.94+1.09*(1-u*u)+dz
        m.quad(point(j, edge), point(j+1, edge), point(j+1, WEST),
               point(j, WEST), GLAZE)
        for y in ([edge, (WEST+edge)/2, WEST] if m.detail else [edge]):
            m.beam(point(j,y), point(j+1,y), .145, IRON, 5)
        if m.detail:
            m.beam(point(j,edge), point(j,WEST), .065, TRIM, 4)
    for j in range(10 if m.detail else 4):
        t = 10 if m.detail else 4
        x = L-2.92+2.92*(j+.5)/t
        m.box(x, -34.19, 0, 2.92/t, 2.83, (j+1)*1.8/t, STONE,
              top=TILE, bottom=False)


def service(m):
    # Lower northern elbow, the ballroom slab, then the two Coss returns.
    for x1, x2, y1, y2, z, top in [
        (-24.36, L, -18.73, -5.82, 8.41, CAP),
        (-24.36, R, -6.19, 16.15, 17.63, TILE),
        (-23.81, -5.23, 16.06, 34.71, 12.32, CAP),
        (-5.25, 5.81, 16.03, 30.01, 8.85, TILE),
        (5.75, 23.43, 16.12, 32.89, 17.94, CAP)]:
        band(m, x1, x2, y1, y2, 0, z, "d8d3c8", top)
        band(m, x1-.16, x2+.16, y1-.12, y2+.14, z-.41, .32, IVORY)
        walls = [m.wall((x2, y2), (x1, y2)), m.wall((x1, y2), (x1, y1)),
                 m.wall((x2, y1), (x2, y2)), m.wall((x1, y1), (x2, y1))]
        for side, w in enumerate(walls):
            w.box(w.length/2, z-.05, w.length, .19, .36, STONE)
            if side==3 and y1>-6.2 or side==0 and y2<0:
                continue
            if side==2 and y1<0:
                continue
            n = max(2, round(w.length/5.46))
            for j in range(2 if z>10 else 1):
                level = z-3.51-j*3.48
                for k in range(n):
                    u = (k+.5)*w.length/n
                    if side<2 or y1<0:
                        w.panel(u, level, 1.82, 1.72, SHADE, .046)
                        w.panel(u, level+.125, 1.54, 1.49, GLASS, .071)
                        if m.detail:
                            w.panel(u, level+.125, .105, 1.49, STONE, .112)
                            w.box(u, level-.08, 2.01, .24, .18, IVORY, .091)
                if m.detail:
                    w.box(w.length/2, level-.18, w.length, .154, .12, BAND, .066)
            if m.detail and side==0 and y1>0:
                w.panel(w.length/2, .0, 3.37, 3.52, PATINA, .043)
                w.panel(w.length/2, .02, 3.15, 3.32, BRONZE, .065)
                w.box(w.length/2, 3.49, 3.73, .67, .15, BAND, .218)
    loading = m.wall((R,-6.19), (R,16.12))
    for x in (3.3, 10.4, 17.51):
        loading.panel(x, .0, 4.03, 4.06, PATINA, .044)
        loading.panel(x, .05, 3.65, 3.64, TRIM, .078)
        if m.detail:
            loading.box(x, 3.98, 4.37, .91, .19, BAND, .32)
            for i in range(3):
                loading.panel(x, 6.1+i*3.36, 1.81, 1.91, GLASS, .053)
    band(m, -18.2, 2.35, .31, 15.98, 17.55, 2.41, STONE, CAP)
    band(m, 5.94, 21.39, 15.43, 28.5, 17.67, 3.55, STONE, CAP)
    for x, y, w, d, z, h in [(-8.72, -1.9, 17.6, 6.1, 17.25, 9.3),
                              (19.94, 20.71, 7.29, 10.11, 20.86, 5.36),
                              (18.5, -10.29, 7.2, 7.7, 17.19, 6.53)]:
        m.box(x, y, z, w, d, h, STONE, top=CAP)
        m.box(x, y, z+h-.21, w+.32, d+.32, .37, IVORY, top=CAP)
        if m.detail:
            for side in [-1, 1]:
                m.box(x+side*(w/2+.022), y, z+h-2.89, .13, d*.32, 1.59, TRIM)
                for j in range(4):
                    m.box(x+side*(w/2+.11), y, z+h-2.79+.33*j, .16, d*.33, .085, PATINA)
    # Open western roof terrace, backed by a rounded low room.
    m.column(7.4, -8.52, 17.13, 6.18, 1.51, STONE, 24 if m.detail else 12)
    m.column(7.4, -8.52, 18.62, 6.31, .27, IVORY, 24 if m.detail else 12, cap=CAP)
    if m.detail:
        for r, z, h, color in [(6.41, 17.21, .17, PORCH),
                                (6.22, 18.04, .15, BAND),
                                (5.8, 18.87, .15, STONE)]:
            m.column(7.4, -8.52, z, r, h, color, 24)
        # Warm bollards and the open restaurant terrace overlooking the tower.
        for x in (L+.71, R-.71):
            for y in [-27.41, -19.72, -12.03]:
                m.column(x, y, 17.23, .068, 1.81, TRIM, 6)
                m.column(x, y, 19.03, .17, .31, AMBER, 8)
                m.light(x, y, 19.19, 2.11, "ffd8ae", bulb=True)
        for y in (-22.52, -16.77):
            for x in (-3.2, 1.64, 6.49, 11.34, 16.19):
                m.column(x, y, 17.18, .135, .71, PATINA, 6)
                m.column(x, y, 17.86, .79, .095, STONE, 9)
                for j in range(4):
                    a = j*pi/2
                    m.box(x+cos(a)*1.12, y+sin(a)*1.12, 17.16, .45, .49, .52, BAND)
        for j in range(5):
            x = -15.81+2.62*j
            m.box(x, 8.6, 19.92, 1.92, 2.46, 1.25, PATINA, top=BAND)
            m.column(x, 8.6, 21.17, .67, .12, TRIM, 8)
        for x in (-4.2, 3.62, 11.42, 19.23):
            m.box(x, -30.31, 17.18, 2.57, .74, .57, BAND)
            m.box(x, -30.31, 17.74, 2.64, .76, .39, "718156")


def build(m):
    loggia(m)
    marquee(m)
    service(m)
