"""Templo de Nuestra Señora de los Dolores · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, glass, metal, rectangle, warm


PLACE = dict(
    name='Templo de Nuestra Señora de los Dolores',
    at=[-100.3164786, 25.67740583],
    angle=82.91,
    group='building',
    view=[2.67, -4.29, 7.98, 19.77, 62.0, -54.0],
    detail=119,
    replace=[[[-5.69, -21.62], [5.59, -21.62], [5.59, -16.33], [5.14, -16.33], [5.14, 2.64],
      [5.78, 2.64], [5.78, 13.33], [4.29, 13.33], [4.29, 16.9], [2.83, 19.58],
      [-2.83, 19.58], [-4.29, 16.9], [-4.29, 13.33], [-5.84, 13.33], [-5.84, 2.64],
      [-5.27, 2.64], [-5.27, -16.33], [-5.69, -16.33]]],
    lot={'ground': [[-6.68, -25.72], [6.41, -25.72], [6.41, -15.31], [5.99, -15.31],
                [5.99, 2.01], [6.69, 2.01], [6.69, 14.03], [5.13, 14.03], [5.13, 17.2],
                [3.21, 20.36], [-3.21, 20.36], [-5.13, 17.2], [-5.13, 14.03],
                [-6.68, 14.03]],
     'surface': 'plaza'},
)


FACE = ashlar("ceb89d")
LIGHT = "ead9b9"
ORANGE = "d99855"
DARK = "734638"
RED = "9e6146"
SILL = "b79370"
WALL = "d7b591"
SEAM = "997f6b"
GLASS = glass("453e39")
FIRE = warm("ae7740")
BRASS = metal("91643b")
IRON = metal("493e37")
DOOR = "794832"
COPPER = metal("798277")
STUCCO = "dcc4a4"
FRONT = -21.62
CENTRE = 7.97


def cross(m, x, y, z, h):
    m.box(x, y, z, .123, .123, h, IRON)
    m.box(x, y, z+h*.62, h*.65, .122, .113, IRON)


def urn(m, x, y, z, t):
    m.box(x, y, z, t*.52, t*.52, .21*t, DARK)
    m.lathe(x, y, [(.117*t,z+.18*t), (.249*t,z+.48*t), (.21*t,z+.63*t),
                   (.072*t,z+.82*t), (0,z+.95*t)], RED, 7)


def rim(w, s, z, span, h, c, rise=.12):
    m = w.model
    r, spring = span/2, z+h-span/2
    if m.detail:
        for side in (-1, 1):
            w.box(s+side*(r+.09), z, .215, .21, h-r, c, rise)
            w.box(s+side*(r+.092), spring-.21, .43, .32, .19, SILL, rise)
        for i in range(11):
            a, b = pi*i/11, pi*(i+1)/11
            def p(t, radius):
                return w.pt(s+radius*cos(t), spring+radius*sin(t), rise+.106)
            m.quad(p(a,r), p(a,r+.199), p(b,r+.199), p(b,r), c)
        w.box(s, z+h-.1, .3, .47, .38, LIGHT, rise)


def window(w, s, z, span, h, color=GLASS):
    w.arch(s, z-.09, span+.37, h+.24, RED, .055, 7)
    w.arch(s, z, span, h, color, .081, 7)
    if w.model.detail:
        w.panel(s, z, .085, h-.039, IRON, .121)
        for j in range(1, 4):
            w.panel(s, z+h*j*.215, span, .076, IRON, .123)
        w.box(s, z-.14, span+.54, .38, .145, LIGHT, .105)
        rim(w, s, z, span+.06, h+.04, SILL, .092)


def portal(w, width, height, base):
    m, s = w.model, w.length/2
    w.arch(s, base, width+.61, height+.38, DARK, .117, 8)
    w.arch(s, base, width+.31, height+.151, ORANGE, .148, 8)
    w.arch(s, base, width, height, GLASS, .18, 8)
    spring = base+height-width/2
    w.panel(s, base, width-.26, spring-base, DOOR, .206)
    w.box(s, spring-.07, width+.15, .23, .16, DARK, .19)
    if m.detail:
        rim(w, s, base, width+.35, height+.21, RED, .167)
        for j in range(7):
            angle = pi*(j+1)/8
            m.beam(w.pt(s, spring, .238), w.pt(s+cos(angle)*width/2,
                   spring+sin(angle)*width/2, .238), .038, IRON, 4)
        for dx in (-1, 1):
            for j in range(3):
                w.panel(s+dx*(width*.22), base+.27+j*(spring-base)/3,
                        width*.33, (spring-base)*.239, DARK, .241)
                w.panel(s+dx*(width*.22), base+.33+j*(spring-base)/3,
                        width*.277, (spring-base)*.192, "925436", .273)
            m.light(*w.pt(s+dx*.57*width, base+2.42, .64), 3.82, "ffcf8f")
        w.panel(s, base, .079, spring-base, BRASS, .287)


def choir(m):
    # Raised curvilinear center between the two free-standing bell stages.
    face = m.wall((-3.18, FRONT-.16), (3.18, FRONT-.16))
    m.box(0, FRONT+1.89, 0, 6.36, 4.1, 14.83, ORANGE, bottom=False)
    m.box(0, FRONT+2.01, 6.58, 6.52, 4.48, .31, DARK)
    m.box(0, FRONT+1.97, 6.85, 6.67, 4.73, .19, RED, top=LIGHT)
    portal(face, 3.34, 5.33, .57)
    window(face, 3.18, 7.59, 1.71, 3.7, FIRE)
    for side in (-1, 1):
        for u in (2.26, 2.91):
            x = side*u
            for z, top in ((.61, 6.54), (7.06, 13.52)):
                m.column(x, FRONT-.41, z, .176, top-z, RED, 9, upper=.15)
                if m.detail:
                    m.box(x, FRONT-.41, z, .49, .56, .42, DARK)
                    m.column(x, FRONT-.41, z+.38, .259, .2, LIGHT, 8, upper=.173)
                    m.column(x, FRONT-.41, top-.49, .18, .26, SILL, 8, upper=.28)
                    m.box(x, FRONT-.46, top-.24, .61, .62, .21, RED)
        for i in range(2 if m.detail else 1):
            m.beam((1.56*side, FRONT-.56, 11.23+i*.22),
                   (0, FRONT-.56, 12.12+i*.22), .133, DARK if i==0 else RED, 5)
    m.box(0, FRONT-.27, 13.48, 6.44, .82, .29, DARK)
    m.box(0, FRONT-.29, 13.77, 6.82, .91, .18, RED, top=LIGHT)
    m.box(0, FRONT-.22, 14.69, 6.62, .49, .25, RED)
    if m.detail:
        for i in range(16):
            m.box((i-7.5)*.37, FRONT-.51, 13.94, .188, .34, .165, LIGHT)
        urn(m, 0, FRONT-.29, 12.23, .91)
    n = 14 if m.detail else 6
    for j in range(n):
        def crest(i, y):
            a = pi*i/n
            return 3.08*cos(a), y, 14.89+1.66*(sin(a)**4)
        a, b = crest(j, FRONT-.38), crest(j+1, FRONT-.38)
        m.quad((b[0],b[1],14.35), (a[0],a[1],14.35), a, b, ORANGE)
        m.quad(a, crest(j, FRONT+.23), crest(j+1, FRONT+.23), b, RED)
        m.beam(a,b,.144,DARK,5)
    m.column(0, FRONT+2.34, 14.81, 2.91, .91, SILL, 12)
    m.dome(0, FRONT+2.34, 15.68, 2.96, 1.78, COPPER, 16 if m.detail else 8, 4)
    m.column(0, FRONT+2.34, 17.4, .479, .77, RED, 8)
    m.column(0, FRONT+2.34, 18.06, .561, .45, COPPER, 8, upper=.1)
    cross(m, 0, FRONT+2.34, 18.48, .91)


def belfry(m, x):
    y = FRONT+1.56
    m.box(x, y, 0, 3.08, 3.13, 14.31, FACE, bottom=False)
    for z, w, h, col in [(0,3.24,1.42,SILL), (13.17,3.22,.18,RED),
                          (14.09,3.48,.26,DARK), (14.35,3.28,.27,LIGHT)]:
        m.box(x, y, z, w, w, h, col, bottom=z>0)
    for u, v in rectangle(x,y,2,2):
        m.box(u, v, 14.62, .63, .63, 3.52, ORANGE)
        if m.detail:
            m.column(u, v, 14.65, .41, .26, RED, 8)
            m.column(u, v, 17.46, .42, .21, DARK, 8)
            urn(m, u, v, 18.37, .72)
    for w in m.walls(rectangle(x, y, 2.63, 2.63)):
        s = w.length/2
        if not m.detail:
            w.box(s, 17.23, w.length, .44, .97, RED)
            continue
        for j in range(7):
            a, b = pi*j/7, pi*(j+1)/7
            def p(t, d, z=None):
                return w.pt(s+.69*cos(t), z or 16.93+.69*sin(t), d)
            m.quad(p(b,0), p(a,0), p(a,0,18.09), p(b,0,18.09), ORANGE)
            m.quad(p(a,-.41), p(b,-.41), p(b,-.41,18.09), p(a,-.41,18.09), RED)
            m.quad(p(a,0),p(b,0),p(b,-.41),p(a,-.41), SILL)
        rim(w, s, 14.62, 1.39, 3.0, RED)
    if m.detail:
        m.lathe(x, y, [(.51,15.35), (.46,15.47), (.31,15.73),
                       (.26,16.46), (.09,16.85)], BRASS, 8)
        m.box(x,y,16.8,.21,2.42,.17,DARK)
    m.box(x, y, 18.08, 2.87, 2.87, .24, RED)
    m.dome(x, y, 18.29, 1.29, 1.19, DARK, 12 if m.detail else 7, 4)
    m.column(x, y, 19.44, .32, .32, RED, 7)
    cross(m, x, y, 19.71, .95)


def crossing(m):
    y = CENTRE
    m.box(0, y, 0, 12.61, 11.52, 14.54, FACE, bottom=False)
    m.box(0, y, 14.21, 13.12, 11.85, .36, RED, top=LIGHT)
    for w in (m.wall((-6.305,y+5.76),(-6.305,y-5.76)),
              m.wall((6.305,y-5.76),(6.305,y+5.76))):
        window(w, w.length/2, 5.18, 3.86, 7.21, GLASS)
    corners = [(5.64*cos((i+.5)*pi/4), y+5.64*sin((i+.5)*pi/4)) for i in range(8)]
    m.prism(corners, 14.55, 19.35, RED)
    for w in m.walls(corners):
        width = w.length
        window(w, width/2, 15.11, 1.59, 3.13, FIRE)
        if m.detail:
            w.box(.11, 14.61, .29, .31, 4.91, SILL, .09)
            w.box(width/2, 18.88, width+.1, .38, .31, LIGHT, .09)
    m.column(0, y, 19.21, 5.84, .37, SILL, 8, phase=pi/8)
    steps = 7 if m.detail else 4
    for j in range(8):
        def p(i, t, dr=0):
            phi = 1.431*t/steps
            a = (i+.5)*pi/4
            r = 5.63*cos(phi)+dr
            return r*cos(a), y+r*sin(a), 19.58+5.19*sin(phi)
        for i in range(steps):
            m.quad(p(j,i), p(j+1,i), p(j+1,i+1), p(j,i+1), COPPER)
            if m.detail:
                m.beam(p(j,i,.055), p(j,i+1,.055), .121, RED, 5)
    m.column(0,y,24.63,.94,.22,RED,8)
    m.column(0,y,24.85,.77,1.21,ORANGE,8)
    m.column(0,y,25.96,.91,.2,RED,8)
    m.dome(0,y,26.14,.67,.72,COPPER,10,4)
    cross(m,0,y,26.81,.96)


def sanctuary(m):
    ring = [(-4.68, 12.1), (4.68, 12.1), (4.68, 16.69),
            (2.84, 19.89), (-2.84, 19.89), (-4.68, 16.69)]
    m.prism(ring, 0, 13.84, FACE, cap=SEAM)
    for i,w in enumerate(m.walls(ring)):
        if i>0:
            w.box(w.length/2, 13.37, w.length+.07, .38, .35, LIGHT, .066)
            if i in (2,4):
                window(w, w.length/2, 7.21, 1.48, 4.03)
    # Three barrel vaults behind the choir.
    front = FRONT+2.96
    rear = CENTRE-5.61
    length = rear-front
    m.box(0, (front+rear)/2, 0, 10.16, length, 13.36, FACE, bottom=False)
    for side in (-1, 1):
        x = side*5.08
        w = m.wall((x, front), (x, rear)) if side>0 else m.wall((x, rear),(x, front))
        w.box(length/2, 0, length, .27, .89, SILL)
        w.box(length/2, 13.14, length, .39, .41, SILL, .05, top=LIGHT)
        for j in range(3):
            s = length*(j+.5)/3
            window(w, s, 7.02, 1.95, 4.17, FIRE if j==1 else GLASS)
            if j>0:
                w.box(length*j/3, .02, .51, .48, 13.39, STUCCO, .149)
        if side<0:
            portal(w, 2.42, 4.67, .13)
            w.box(length/2, 5.06, 3.47, .58, .21, RED, .18)
    n = 8 if m.detail else 4
    for j in range(n):
        def pt(i, v):
            t = pi*i/n
            return -4.99*cos(t), v, 13.35+1.18*sin(t)
        m.quad(pt(j,front), pt(j+1,front), pt(j+1,rear), pt(j,rear), STUCCO)
        if m.detail:
            for i in (1, 2):
                v=front+i*length/3
                m.beam(pt(j,v), pt(j+1,v), .087, SEAM, 4)


def forecourt(m):
    n = 4 if m.detail else 2
    for j in range(n):
        m.box(0, FRONT-2.41+1.34*(j+.5)/n, 0, 4.48, 1.34/n, .58*(j+1)/n,
              SILL, top=LIGHT, bottom=False)
    m.box(0, FRONT-.54, 0, 6.35, 1.25, .58, SILL, top=LIGHT, bottom=False)
    for side in (-1, 1):
        for a in (1.92,5.93):
            x = side*a
            m.box(x,-25.14,0,.54,.54,2.97,RED,bottom=False)
            m.box(x,-25.14,2.92,.72,.7,.18,LIGHT)
            if m.detail:
                urn(m, x, -25.14, 3.09, .57)
        for j in range(2):
            m.box(side*3.94, -25.14, .32+1.78*j, 3.76, .084, .10, IRON)
        if m.detail:
            for j in range(14):
                m.box(side*(2.33+.25*j), -25.14, 0, .066, .071, 2.39, IRON)


def build(m):
    sanctuary(m)
    choir(m)
    crossing(m)
    for x in (-4.49, 4.49):
        belfry(m, x)
    forecourt(m)
