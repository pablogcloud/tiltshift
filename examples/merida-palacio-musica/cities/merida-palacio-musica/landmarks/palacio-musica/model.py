"""Palacio de la Música, Mérida. Local coordinates in metres."""
from math import cos, pi, sin
from art import ashlar, circle, glass, lit, metal, rectangle, warm, water, window

PLACE = dict(at=[-89.62179608, 20.9686839],
             name='Palacio de la Música', group='attraction', view=[-1, 7.35, 7.45, 19.48, 47, -136],
             detail=100, angle=-10,
             replace=[[[-22.4, -17.94],
                       [19.31, -17.94],
                       [19.31, 34.16],
                       [-22.4, 34.16],
                       [-22.4, 9.61],
                       [-15.81, 8.81],
                       [-15.81, -8.96],
                       [-22.4, -11.03]]],
             lot=dict(surface="plaza", ground=[[-23.36, -18.85],
                                               [20.22, -18.85],
                                               [20.22, 35.14],
                                               [-23.36, 35.14]]),
)


def room(i, j, side=0, rate=25):
    # Fixed apartment lights survive the switch to the overview mesh.
    return (i*239 + j*167 + (i+11)*(j+43)*7 + side*19 + i*i*13 + j*j*17) % 101 < rate


def rot(x, y, u, v, a):
    return x+u*cos(a)-v*sin(a), y+v*cos(a)+u*sin(a)


def band(m, ring, z, h, tint):
    m.sides(ring, z, ring, z+h, tint)


def basin(m, x, y, z, w, d, a=0, tint="49a4b0"):
    m.box(x, y, z, w+.76, d+.76, .23, "e3d9c6", a, bottom=False)
    m.cap(rectangle(x, y, w, d, a), z+.28, water(tint))
    if m.detail:
        for s in (-1, 1):
            m.box(*rot(x, y, 0, s*(d*.5+.28), a), z+.23, w+.76, .21, .12, "f1e5d2", a, bottom=False)
    for s in (-1, 1):
        m.light(*rot(x, y, s*w*.32, 0, a), z+.57, min(w*.28, d), "70e1f4")


def arcade(m, x, y, z, w, d, h, stone="d6bfa4", a=0, pitch=5, seal=True):
    shell = rectangle(x, y, w, d, a)
    m.prism(shell, z, z+h, glass("364449"), cap="998c7e" if seal else False)
    for side, f in enumerate(m.walls(shell)):
        n = max(1, round(f.length/pitch))
        dx = f.length/n
        for j in range(n):
            s = dx*(j+.5)
            if room(j, 0, side, 32):
                f.panel(s, z+.17, min(3.6, dx-.36), h*.76, warm("7a7465"), .09)
            if m.detail:
                if dx > 2:
                    f.panel(s, z+.06, .095, h-.11, metal("a58a69"), .14)
                f.box(dx*j, z, .33, .5, h, stone, .13)
        if m.detail:
            f.box(f.length/2, z+h*.78, f.length, .17, .18, metal("8a6c4b"), .2)


def rooftop(m, x, y, z, w, d, height, a=0, tint="ccbea7"):
    m.box(x, y, z, w, d, height, tint, a, top="8a8780", bottom=False)
    if m.detail:
        for f in m.walls(rectangle(x, y, w+.05, d+.05, a)):
            f.box(f.length*.5, z+height-.1, f.length+.08, .18, .24, tint)
        if w > 2.8 and d > 1.9 and height > 1.15:
            for s in (-1, 1):
                m.box(*rot(x, y, w*s*.21, 0, a), z+height, w*.24, d*.55, .26,
                      metal("a4a8a0"), a, "6c7374", False)


def path(m, points, w, z, tint):
    for a, b in zip(points, points[1:]):
        f = m.wall(a, b)
        m.cap([f.xy(0, -w/2), f.xy(0, w/2), f.xy(f.length, w/2),
               f.xy(f.length, -w/2)], z, tint)
    for p in points[1:-1]:
        m.cap(circle(*p, w/2, 10), z, tint)


def opening(m, f, s, z, span, h, crown, depth, tint, trim, segments=9):
    # Arched opening through a continuous wall. Intrados and outer surround
    # share the same curve, so the inside reads correctly on oblique views.
    n = segments if m.detail else max(4, segments//2)
    r = span/2
    spring = z+h-r
    def point(j, radius, offset):
        t = j*pi/n
        return f.pt(s+radius*cos(t), spring+radius*sin(t), offset)
    for j in range(n):
        a = point(j, r, 0)
        b = point(j+1, r, 0)
        c = point(j+1, r, -depth)
        d = point(j, r, -depth)
        m.quad(a, b, c, d, trim)
        for offset in (0, -depth):
            p, q = point(j, r, offset), point(j+1, r, offset)
            m.quad(p, q, (*q[:2], crown), (*p[:2], crown), tint)
        if m.detail:
            m.quad(point(j, r, .075), point(j+1, r, .075),
                   point(j+1, r+.206, .075), point(j, r+.206, .075), trim)


def lanterns(m, f, n, z, margin=1.3, radius=5.1, offset=.71):
    for i in range(n):
        s = margin+(f.length-2*margin)*(i+.5)/n
        if m.detail:
            f.box(s, z-.16, .22, .22, .35, lit("f5cd94"), offset)
        m.light(*f.xy(s, offset), z, radius, "ffbe7b", True)


def room_face(m, f, side, index, z, height, bays, tint, opacity=24, shift=0):
    dx = f.length/bays
    for j in range(bays):
        s = dx*(j+.5)
        if room(j, index, side, opacity):
            ink = warm("998771") if (side*5+index+2*j)%4 else window("7a8989")
            f.panel(s, z+.21, dx-.35, height-.52, ink, shift+.071)
        if m.detail:
            f.panel(s, z+.18, .086, height-.2, tint, shift+.159)
            if (j*9+index*5+side)%7 in (0, 4):
                f.panel(s+dx*.324, z+.19, dx*.301, height-.26, "8d8275", shift+.096)
            f.panel(dx*j+.05, z+.03, .159, height, tint, shift+.134)


LIME = ashlar("e7dbca")
STONE = "dcc9af"
BASE = 4.38
TOP = 15.58
TERRACE = 13.34
LOUVER = metal("433832")


def cutouts(m, f, start, n, seed):
    # Original abstract perforations, independent of any actual music or score.
    for j in range(n):
        s = start+(j+.44)*(f.length-start-.37)/n
        if (j*j+seed*3+j*13)%17 in (2,7,11):
            continue
        for i in range(3):
            q = (j*83+i*31+seed*17+3*j*i+j*j*7)%29
            if q < 16:
                continue
            h = .76+(q%6)*.385
            z = BASE+.79+3.25*i+.56*(q%2)
            if z+h > TOP-.41:
                h = TOP-.41-z
            tint = warm("99917f") if room(j, i, seed, 26) else glass("385050")
            if m.detail:
                f.panel(s, z-.082, .54, h+.17, "877460", .068)
            f.panel(s, z, .34, h, tint, .139)


ALUMINIUM = metal("dad7cf")
WEST, EAST = -22.4, 19.31
SOUTH, NORTH = -17.94, 34.16


def opening(n):
    # The west end opens to the older church. The mouth of the court is
    # considerably narrower than the round light well behind it.
    path = [((WEST, 5.66), (-8.4, 5.68), (-8.3, 10.31), (1.9, 10.31)),
            ((1.9, 10.31), (8.8, 10.31), (11.72, 6.14), (11.72, .91)),
            ((11.72, .91), (11.72, -4.33), (8.21, -7.33), (2.42, -7.33)),
            ((2.42, -7.33), (-6.92, -7.33), (-11.31, -3.84), (WEST, -3.83))]
    curve = []
    for a,b,c,d in path:
        for j in range(n):
            t = j/n
            u = 1-t
            curve.append(tuple(a[k]*u**3+3*b[k]*t*u*u+3*c[k]*t*t*u+d[k]*t**3
                               for k in (0, 1)))
    return curve + [path[-1][-1]]


def rim():
    return [(WEST, SOUTH), (-11.23, SOUTH), (-11.23, SOUTH+1.41),
            (-4.54, SOUTH+1.41), (-4.54, SOUTH), (7.31, SOUTH),
            (7.31, SOUTH+.72), (9.62, SOUTH+.72), (9.62, SOUTH),
            (EAST, SOUTH), (EAST, -12.8), (EAST-1.18, -12.8),
            (EAST-1.18, -2.84), (EAST, -2.84), (EAST, 17.32),
            (EAST-1.01, 17.32), (EAST-1.01, 19.57), (EAST, 19.57),
            (EAST, NORTH), (WEST, NORTH)]


def street_shell(m, edge):
    court = opening(13 if m.detail else 6)
    # The heel of the keyhole is an opening, not a full western wall.
    for a,b in zip(edge, edge[1:]):
        f = m.wall(a,b)
        f.panel(f.length/2, BASE, f.length, TOP-BASE, LIME, 0)
    band(m, edge+court, TOP-.03, .16, "eadcc7")
    m.cap(edge+court, BASE, "cfbb9d")
    terrace = [(-17.89, 13.5),(13.43,13.5),(13.43,29.03),(-17.89,29.03)]
    m.cap(edge+court, TOP, "eae1d2", [terrace])
    band(m, terrace, TERRACE, TOP-TERRACE, "cbbfae")
    m.cap(terrace, TERRACE, "d2cabb")
    for i,(a,b) in enumerate(zip(edge,edge[1:])):
        f = m.wall(a,b)
        if b==(WEST,NORTH):
            northern_screen(m, f)
            continue
        if f.length < 4:
            continue
        cutouts(m, f, .2, round(f.length/1.57), i+7)
        if m.detail:
            count = round(f.length/2.8)
            for j in range(count):
                f.panel((j+.25)*f.length/count, BASE, .027, TOP-BASE, "c6b6a1")
    # West wall leaves a gap between the south gallery and the main hall.
    for a,b in [((WEST,NORTH),court[0]),(court[-1],(WEST,SOUTH))]:
        f = m.wall(a,b)
        f.panel(f.length/2, BASE, f.length, TOP-BASE, LIME)
        if f.length < 18:
            cutouts(m, f, .19, 5, 2)


def northern_screen(m, f):
    length = f.length
    f.panel(length/2, BASE, length, TOP-BASE, glass("403930"), .09)
    for k in range(2):
        z = BASE+(TOP-BASE)*k/2
        room_face(m, f, 7, k, z, 5.37, 15, LOUVER, 38, .14)
        f.box(length/2, z, length, .67, .57, LOUVER, .35)
        if m.detail:
            for i in range(10):
                f.panel(length*(i+.5)/10, z+4.8, 1.18, .125, "d6c7ac", .27)
    count = 94 if m.detail else 32
    for j in range(count):
        f.box((j+.5)*length/count, BASE, .098 if m.detail else .125,
              .25, TOP-BASE+.15, LOUVER, .54)
    f.box(length/2, TOP-.25, length, .77, .44, LOUVER,.36)


def court_wall(m):
    pts = opening(13 if m.detail else 6)
    for a,b in zip(pts, pts[1:]):
        f = m.wall(a,b)
        f.panel(f.length*.5, BASE, f.length+.032, TOP-BASE, glass("3e3430"), 0)
        for offset in (0, 5.17, 10.66):
            f.box(f.length/2, BASE+offset, f.length+.06, .51, .46, LOUVER, .2)
    pts = opening(6)
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        f = m.wall(a,b)
        for level in (0,1):
            if room(j,level,3,28):
                f.panel(f.length/2, BASE+.71+5.17*level, f.length*.7, 3.61,
                        warm("807367"), .18)
        if j%3==0:
            m.light(*f.xy(f.length/2,.95),BASE+2.04,6.38,"5e82e3")
        steps = max(1,round(f.length/.56)) if m.detail else 1
        for p in range(steps):
            f.box((p+.5)*f.length/steps, BASE, .107, .22, TOP-BASE+.9, LOUVER, .41)
    basin(m, -10.84, 1.15, .021, 18.7, 3.43, 0, "4f9b8d")
    m.box(-5.06, 3.24, .05, 14.63, .41, .48, STONE, bottom=False)
    if m.detail:
        m.box(-1.02, 1.18, .04, .74, 3.64, .28, LIME, bottom=False)


def services(m):
    # A long plant bank above the hall and three openings in the south bar.
    rooftop(m,-7.2,30.94,TOP,14.06,2.83,2.63,tint="e6dfd2")
    for i in range(4):
        x = -.84+4.13*i
        m.box(x,31.43,TOP,3.2,3.17,.68,ALUMINIUM,top="c0bdb6",bottom=False)
        if m.detail:
            m.column(x,31.43,TOP+.68,1.08,.14,"837f77",14,cap="575a5c")
    for x,y,w,d in [(-18.11,-14.2,6.44,5.47),(-7.88,-14.34,5.83,3.39),
                   (15.64,-13.32,4.11,6.4),(16.31,3.25,4.36,8.28)]:
        m.box(x,y,TOP,w,d,.21,"746e68",top=glass("5b6261"),bottom=False)
        if m.detail:
            for i in range(6):
                m.box(x,y+d*((i+.5)/6-.5),TOP+.21,w,.09,.33,"e4e0d5",bottom=False)
    rooftop(m,-20.12,19.47,TOP,3.45,8.87,1.17,tint="ded6c7")
    if m.detail:
        for j in range(5):
            m.box(16.96,13.01+2.93*j,TOP,2.3,1.95,1.13,ALUMINIUM,top="a8a39b",bottom=False)
            m.column(16.96,13.01+2.93*j,TOP+1.13,.67,.09,"858281",10)


def build(m):
    street_shell(m, rim())
    court_wall(m)
    services(m)
    # Solid southern gallery. The recessed public passage continues under
    # the concert hall with a smaller core and a glazed stair to the north.
    m.box(-2.19,-12.36,0,40.1,8.04,BASE,LIME,top=False,bottom=False)
    m.box(15.45,-4.36,0,4.61,8.3,BASE,STONE,top=False,bottom=False)
    m.box(-17.42,18.45,0,8.83,20.32,BASE,LIME,top=False,bottom=False)
    arcade(m,-2.12,19.03,.07,17.32,14.52,BASE-.08,"e1cfb4")
    m.box(10.28,17.04,0,7.38,10.35,BASE,LIME,top=False,bottom=False)
    f = m.wall((13.96,28.09),(-15.46,28.09))
    f.panel(f.length/2,.04,f.length,BASE-.06,glass("59534a"))
    room_face(m,f,6,1,.1,BASE-.07,10,LOUVER,38,.15)
    f.box(f.length/2, BASE-.18, f.length,.55,.14,"d7bea3",.37)
    for j in range(6):
        m.box(16.79,2.09+j*1.87,0,4.69,.48,BASE,"e2cfaf",top=False,bottom=False)
        m.light(18.31,2.91+j*1.87,2.2,4.19,"ffbe79",True)
    cc = [(16.35,13.57),(16.35,26.71),(-11.46,30.11),(-16.05,-6.71),(-9.55,-6.83)]
    for x,y in cc:
        m.column(x,y,0,.36,BASE,"d0b995",9,cap=False)
    lanterns(m, m.wall((17.36,-3.41),(17.36,32.64)), 8, 3.97, radius=6.73)
    lanterns(m, f, 8, 4.05, radius=7.01, offset=3.39)
    for j in range(5):
        m.light(-18.35+j*6.9,-6.62,3.85,6.9,"ffca88")
    m.box(.02,29.64,.07,13.46,.38,.57,STONE,bottom=False)
    if m.detail:
        for j in range(8):
            m.box(9.76+j*.75,31.1,.04,.71,3.7,.09+j*.21,"c3b39e",bottom=False)
