"""Parroquia de Santiago Apóstol · Santiago, Nuevo León. Terrain study for city integration."""
from math import cos, pi, sin, sqrt

from art import ashlar, brass, circle, glass, metal, pavers, rectangle, warm


PLACE = dict(
    name='Parroquia de Santiago Apóstol',
    at=[-100.15086436, 25.42454422],
    angle=-59.5,
    group='building',
    view=[-0.79, -8.51, 8.44, 19.4, 62, 87],
    detail=52,
    replace=[[[-9.02, -20.7], [12.4, -20.7], [12.4, -14.4], [6.4, -14.4], [6.4, 8.3], [10.1, 8.3],
      [10.1, 19.56], [6.4, 19.56], [6.4, 21.28], [-6.18, 21.28], [-6.18, 19.3],
      [-16.38, 19.3], [-16.38, 8.22], [-5.06, 8.22], [-5.06, -14.38], [-9.02, -14.38]]],
)


LIME = "f0dcbc"
PALE = "f7e7d0"
SHADE = "c6a885"
RED = "943e30"
DEEP = "65302a"
BRICK = "a9523e"
UMBER = "754638"
STONE = ashlar("997b60")
BLOCK = ashlar("a19784")
TREAD = ("bdb39e", "b0a38b", "b8ab94")
PAVING = pavers("c9bea4")
GLASS = glass("3f4244")
CEDAR = "543627"
IRON = metal("423732")
BRONZE = brass("805d38")
WARM = warm("cfaa68")
ROOF = "8c6854"
F, FOOT = 1.55, -3.59
PORTAL, FRONT = 1.68, -20.7
CX, CY = .69, 12.9
TOWERS = (-5.93, 9.29)
TY = -17.57


def cross(m, x, y, z, h):
    d = .061*h
    m.box(x, y, z, d, d, h, IRON)
    m.box(x, y, z+.637*h, .588*h, d*1.22, d, IRON)
    if m.detail:
        for s in (-1, 1):
            m.box(x+s*.238*h, y, z+.575*h, d*.57, d, .18*h, IRON)
        m.box(x, y, z+h*.94, d*2, d, d*.5, IRON)


def disc(w, x, z, r, tint, d, n=12):
    m = w.model
    for i in range(n):
        def pt(j):
            a = 2*pi*j/n
            return w.pt(x+r*cos(a), z+r*sin(a), d)
        m.tri(pt(i), pt(i+1), w.pt(x, z, d), tint)


def curb(m):
    """Fan stair, radial nosings and retaining walls meet the sloping public square."""
    lip = -28.31
    mid, half = 1.64, 14.15
    m.box(mid, (lip-14.25)/2, FOOT, 2*half, -14.25-lip,
          F-FOOT, STONE, top=PAVING, bottom=False)
    m.box(-13.66, -9.96, FOOT, 4.31, 18.82, F-FOOT, STONE, top=PAVING, bottom=False)
    m.box(-10.76, -3.06, FOOT, 10.14, 22.71, F-FOOT, STONE, top=PAVING, bottom=False)
    m.box(9.65, -3.2, FOOT, 6.58, 22.3, F-FOOT, STONE, top=PAVING, bottom=False)
    # The first and last tread elevations are anchored to the 2008 terrain.
    # Keep every level clear of the vertical range the SDK seats to grade.
    n = 20 if m.detail else 10
    steps = 16 if m.detail else 8
    for j in range(n+1):
        t = j/n
        z = max(.122, F-3.702*t) if t<=.4 else min(-.122, F-3.702*t)
        r, run = 5.58+7.17*t, 1.34+6.59*t
        radius = (r*r+run*run)/(2*run)
        arc = []
        for i in range(steps+1):
            dx = r*(2*i/steps-1)
            arc.append((mid+dx, lip-run+radius-sqrt(max(0, radius*radius-dx*dx))))
        if t<=.7:
            m.prism(arc, FOOT, z, BLOCK, TREAD[j%3])
        else:
            # Ease the outer treads into the asymmetric cobblestone slope.
            rise = (.24, .09, .03, 0, 0, .03, .02, -.01, -.03,
                    -.08, -.13, -.14, -.08, .02, .09, .16, .24)
            for i in range(steps):
                def at(l):
                    up = rise[16*l//steps]*((t-.7)/.3)
                    return (*arc[l], z+up)
                m.quad((*arc[i], FOOT), (*arc[i+1], FOOT), at(i+1), at(i), BLOCK)
                m.tri((mid, lip, z), at(i), at(i+1), TREAD[j%3])
    for s in (-1, 1):
        x = mid+10.09*s
        m.box(x, lip+.1, F, 8.08, .44, .235, BLOCK, top=PALE)
        if m.detail:
            for i in range(28):
                m.box(x-3.86+.285*i, lip-.016, F+.22, .045, .045, 1.12, IRON)
        m.box(x, lip+.1, F+1.15, 8.22, .116, .1, IRON)
        for i in range(4):
            x2 = mid+s*(6.03+i*2.689)
            m.box(x2, lip+.1, F, .38, .46, 1.56, PALE)
            m.box(x2, lip+.1, F+1.53, .52, .59, .13, BRICK)
        for x2,y in ((1.9, -29.35), (4.06, -28.94)):
            m.box(mid+s*x2, y, F-.029, .36, .36, 1.61, LIME)
            m.box(mid+s*x2, y, F+1.58, .47, .47, .121, RED)
        for y in (-24.19, -20.33):
            m.box(mid+s*half, y, F, .41, 4.13, .88, LIME)
            m.box(mid+s*half, y, F+.87, .47, 4.14, .118, PALE)
        m.box(mid+s*half, -27.11, F, .41, 2.41, .89, LIME)
        m.box(mid+s*half, -27.11, F+.87, .49, 2.48, .118, PALE)
    m.box(-15.64, -5.07, F-.14, .4, 26.77, .84, LIME)
    m.box(-15.64, -5.05, F+.66, .55, 26.82, .211, PALE)
    if m.detail:
        for y in (-18.12, -14.24, -10.17, -6.15, -2.26, 1.83, 5.94):
            m.box(-15.64, y, F-.13, .55, .58, 1.24, LIME)
            m.box(-15.64, y, F+1.09, .71, .71, .133, SHADE)
        for s in (-1, 1):
            x = mid+s*8.17
            m.column(x, -27.81, F, .097, 3.97, IRON, 5)
            m.column(x, -27.81, F, .24, .48, IRON, 6, upper=.142)
            m.column(x, -27.81, F+3.96, .153, .51, WARM, 4, upper=.266)
            m.column(x, -27.81, F+4.46, .326, .29, IRON, 4, upper=.04)
            m.light(x, -27.81, F+4.27, 7.96, "f6b573", bulb=True)


def lantern(m, x, y, z, r, h):
    m.column(x, y, z, r, h, PALE, 8)
    m.column(x, y, z+h, 1.18*r, .2*h, RED, 8, upper=.12*r)
    for w in m.walls(circle(x, y, r, 8)):
        w.panel(w.length*.5, z+.13*h, w.length*.46, .73*h, IRON, .031)


def cupola(m, x, y, z, r, h):
    n = 16 if m.detail else 8
    # Eight raised ribs on the pale shell.
    profile = ((1, 0), (.94, .35), (.758, .623), (.524, .82), (.23, 1))
    for i in range(4):
        r1,t1 = profile[i]
        r2,t2 = profile[i+1]
        m.column(x, y, z+h*t1, r*r1, h*(t2-t1), PALE, n,
                 upper=r*r2, phase=pi/8)
        if m.detail:
            for j in range(8):
                a = pi/8+j*pi/4
                def point(ratio, up):
                    return x+(r*ratio+.016)*cos(a), y+(r*ratio+.016)*sin(a), z+h*up
                m.beam(point(r1, t1), point(r2, t2), min(.129, r*.043), RED, 4)


def nave(m):
    """One barrel-vaulted nave and two unequal rear arms around the crossing."""
    m.box(CX, .38, FOOT, 11.44, 41.77, F+7.89-FOOT, LIME, top=ROOF, bottom=False)
    m.box(CX, 1.17, FOOT, 11.61, 40.18, F+.68-FOOT, UMBER, top=RED, bottom=False)
    for sign in (-1, 1):
        x = CX+sign*5.72
        m.box(x, 1.36, F+7.83, .39, 39.83, .26, SHADE)
        y0, y1 = (-13.32, 8.26) if sign>0 else (8.26, -13.32)
        w = m.wall((x, y0), (x, y1))
        for j in range(3):
            s = 3.63+j*6.98
            w.box(s, F+5.68, 1.42, .24, 1.93, SHADE, .096)
            w.panel(s, F+5.78, 1.13, 1.74, GLASS, .245)
            if m.detail:
                w.box(s, F+5.51, 1.64, .47, .18, PALE, .14)
                w.panel(s, F+5.83, .053, 1.6, CEDAR, .281)
                w.panel(s, F+6.65, 1.11, .07, CEDAR, .28)
        for y in (-12.79, -6.26, .69, 7.74):
            a = rectangle(x+sign*.77, y, 2.11, 1.14)
            b = rectangle(x+sign*.26, y, 1.15, 1.14)
            m.prism(a, F-.91, F+7.99, LIME, SHADE, b)
    # Barrel with narrower plaster margins at the front and back.
    n = 10 if m.detail else 6
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        def vault(t, y):
            return CX+5.48*cos(t), y, F+7.85+2.23*sin(t)
        m.quad(vault(a, -17), vault(b, -17), vault(b, 8.59), vault(a, 8.59), ROOF)
        m.tri((CX, 8.59, F+7.85), vault(a, 8.59), vault(b, 8.59), LIME)
        if m.detail:
            for y in (-12.54, -6.34, .66, 7.63):
                m.beam(vault(a, y), vault(b, y), .103, SHADE, 4)
    m.box(-3.12, 13.83, FOOT, 26.26, 10.99, F+7.88-FOOT, LIME,
          top=SHADE, bottom=False)
    for x in (-16.11, 9.87):
        m.box(x, 13.84, FOOT, .49, 11.19, F+8.32-FOOT, LIME, top=SHADE, bottom=False)
        for y in (8.6, 19.08):
            m.column(x, y, F+8.32, .174, .53, RED, 5, upper=.051)
    m.box(CX, 21.14, F+7.72, 11.73, .42, .48, LIME, top=SHADE)
    m.box(CX, 21.14, F+8.16, 11.9, .49, .11, SHADE)
    for sign in (-1, 1):
        m.box(CX+sign*4.93, 21.25, F-.48, .829, 1.22, 8.208, STONE, top=SHADE)
    for y in (8.45, 19.15):
        m.box(-3.11, y, F+7.77, 26.32, .4, .51, LIME, top=SHADE)
    for w in (m.wall((-16.37, 19.31), (-16.37, 8.31)), m.wall((10.13, 8.31), (10.13, 19.31))):
        w.panel(5.5, F+4.79, 1.43, 1.69, GLASS, .055)
        if m.detail:
            for s in (.81, 10.19):
                w.box(s, F-1.76, .87, 1.24, 9.46, STONE, .329)
            w.box(5.5, F+4.65, 1.66, .21, .19, SHADE, .082)
    wing = m.wall((-16.31, 8.317), (-5.01, 8.317))
    wing.arch(6.31, F, 1.75, 2.56, CEDAR, .067)
    wing.panel(1.83, F+4.89, 1.33, 1.76, GLASS, .079)
    if m.detail:
        for s in (4.86, 7.69):
            wing.arch(s, F+1.11, .56, .62, SHADE, .099)
    m.column(CX, CY, F+7.86, 4.42, 3.46, LIME, 8, phase=pi/8)
    m.column(CX, CY, F+11.3, 4.51, .24, RED, 8, phase=pi/8)
    for w in m.walls(circle(CX, CY, 4.42, 8, pi/8)):
        w.panel(w.length/2, F+8.93, 1.18, 1.57, GLASS)
        if m.detail:
            w.box(w.length/2, F+10.47, 1.57, .25, .19, RED, .09)
            w.box(.049, F+7.92, .38, .34, 3.26, SHADE)
    cupola(m, CX, CY, F+11.54, 4.38, 3.83)
    lantern(m, CX, CY, F+15.37, .689, 1.19)
    cross(m, CX, CY, F+16.78, .89)


def pilaster(w, s, z, h, round_shaft):
    m = w.model
    w.box(s, z, .46, .39, .81, PALE, .142)
    w.box(s, z+.79, .62, .47, .14, RED, .13)
    if round_shaft:
        m.column(*w.xy(s, .08), z+.92, .202, h-1.46, PALE, 7)
    else:
        w.box(s, z+.91, .35, .29, h-1.42, PALE, .096)
    w.box(s, z+h-.53, .499, .39, .26, SHADE, .128)
    w.box(s, z+h-.27, .63, .434, .26, PALE, .111)


def arch_head(w, s, z, r, top, tint, d=.68):
    m = w.model
    n = 8
    for j in range(n):
        def at(k, out, extra=0):
            return w.pt(s+(r+extra)*cos(pi*k/n), z+(r+extra)*sin(pi*k/n), out)
        def up(k, out):
            return w.pt(s+r*cos(pi*k/n), top, out)
        m.quad(at(j, 0), at(j+1, 0), up(j+1, 0), up(j, 0), LIME)
        m.quad(at(j, -d), at(j+1, -d), up(j+1, -d), up(j, -d), SHADE)
        m.quad(at(j, 0), at(j+1, 0), at(j+1, -d), at(j, -d), SHADE)
        m.quad(at(j, .05), at(j+1, .05), at(j+1, .05, .127), at(j, .05, .127), tint)


def square_chamber(m, x, tall):
    z = F+12.42
    h = 5.63 if tall else 5.94
    size = 5.78
    for w in m.walls(rectangle(x, TY, size, size)):
        if m.detail:
            for s,width in ((.42, .84), (2.89, 1.36), (5.36, .84)):
                w.box(s, z, width, .68, h, LIME, -.34)
            for s in (1.525, 4.255):
                arch_head(w, s, z+h-1.505, .685, z+h, SHADE)
                w.box(s, z+.22, 1.46, .048, .05, IRON)
                w.box(s, z+.69, 1.46, .045, .053, IRON)
                if tall:
                    w.box(s, z+h-.87, .233, .281, .46, RED, .076)
                for off in (-.43, -.21, 0, .21, .43):
                    w.panel(s+off, z+.21, .037, .48, IRON)
            for s in (.34, 2.89, 5.44):
                pilaster(w, s, z, h, tall)
                if tall:
                    w.box(s, z+h-.37, .66, .45, .099, LIME, .133)
        else:
            w.panel(2.89, z, size, h, LIME)
            for s in (1.525, 4.255):
                w.arch(s, z+.18, 1.35, h-.87, IRON, .069, 5)
    if m.detail:
        for dx in (-1.35, 1.35):
            for dy in (-1.65, 1.65):
                m.column(x+dx, TY+dy, z+1.51, .67, .26, BRONZE, 8, upper=.51)
                m.column(x+dx, TY+dy, z+1.77, .525, .84, BRONZE, 8, upper=.362)
                m.column(x+dx, TY+dy, z+2.57, .109, .61, IRON, 6)
            m.box(x+dx, TY, z+3.11, .178, 4.89, .281, CEDAR)
    for top,size2,tint,h2 in ((z+h, 6.12, PALE, .19), (z+h+.176, 6.42, RED, .25)):
        m.box(x, TY, top, size2, size2, h2, tint)
    return z+h+.423


def tall_crown(m, x, z):
    d = 2.587
    h = 4.148
    if not m.detail:
        m.column(x, TY, z, d, h, LIME, 8, phase=pi/8)
    for w in m.walls(circle(x, TY, d, 8, pi/8)):
        half = w.length/2
        if m.detail:
            for s in (.21, w.length-.21):
                w.box(s, z, .42, .51, h, PALE, -.23)
            arch_head(w, half, z+h-1.23, half-.412, z+h, RED, .461)
            m.column(*w.xy(.081), z+.45, .19, h-.71, LIME, 7, upper=.172)
            m.column(*w.xy(.081), z, .246, .58, SHADE, 7)
            m.column(*w.xy(.081), z+h-.48, .236, .41, SHADE, 7)
            w.box(half, z+h-.796, .192, .19, .34, RED, .097)
        else:
            w.arch(half, z+.29, .95, h-.94, IRON, .07, 5)
    m.column(x, TY, z+1.56, 1.01, 1.37, BRONZE, 8, upper=.55)
    m.column(x, TY, z+2.87, .11, 1.28, IRON, 5)
    top = z+h
    for dz,r,height,tint in ((0, 2.69, .22, RED), (.22, 2.53, 1.2, LIME),
                              (1.42, 2.61, .17, RED)):
        m.column(x, TY, top+dz, r, height, tint, 8, phase=pi/8)
    for w in m.walls(circle(x, TY, 2.53, 8, pi/8)):
        disc(w, w.length/2, top+.83, .33, RED, .041, 8)
        if m.detail:
            disc(w, w.length/2, top+.83, .216, GLASS, .066, 8)
    m.column(x, TY, top+1.59, 2.471, .97, PALE, 12, upper=1.94)
    m.column(x, TY, top+2.56, 1.94, .91, PALE, 12, upper=.977)
    b = top+3.47
    m.box(x, TY, b, 2.03, 2.03, 1.78, LIME)
    for level in (b, b+1.76, b+3.91):
        m.box(x, TY, level, 2.27, 2.27, .18, RED)
    for i, w in enumerate(m.walls(rectangle(x, TY, 2.03, 2.03))):
        if not i and m.detail:
            w.clock(1.015, b+.95, .661, .097, face="efddc0", ink="493931")
        else:
            disc(w, 1.015, b+.95, .651, PALE, .087, 10)
            w.panel(1.015, b+.89, .079, .53, IRON, .111)
            w.panel(1.156, b+.906, .32, .077, IRON, .111)
        if m.detail:
            for s in (.173, 1.857):
                w.box(s, b+1.88, .34, .37, 2.04, LIME, -.17)
            arch_head(w, 1.015, b+3.123, .672, b+3.94, RED, .347)
        else:
            w.panel(1.015, b+1.86, 2.03, 2.11, LIME)
            w.arch(1.015, b+1.88, 1.28, 1.88, IRON, .083, 5)
    m.prism(rectangle(x, TY, 2.09, 2.09), b+4.068, F+32.11, SHADE,
            PALE, rectangle(x, TY, .26, .26), bottom=True)
    cross(m, x, TY, F+32.11, 1.49)


def short_crown(m, x, z):
    m.column(x, TY, z, 2.76, .87, BRICK, 8, phase=pi/8)
    m.column(x, TY, z+.12, 2.79, .63, PALE, 8, phase=pi/8)
    cupola(m, x, TY, z+.849, 2.73, 2.62)
    lantern(m, x, TY, z+3.44, .797, 1.97)
    cross(m, x, TY, z+5.775, 1.38)
    for dx in (-2.69, 2.69):
        for dy in (-2.69, 2.69):
            m.column(x+dx, TY+dy, z, .24, 1.18, RED, 6, upper=.118)
            if m.detail:
                m.column(x+dx, TY+dy, z+1.04, .169, .39, BRICK, 5, upper=.067)


def pediment(m):
    """The central panel curls upward toward the relief cross, between the belfries."""
    x, y = PORTAL, FRONT
    w = m.wall((x-5, y), (x+5, y))
    m.box(x, y+1.72, FOOT, 9.36, 3.44, F+9.46-FOOT, LIME, bottom=False)
    m.box(x, y+1.72, F-.08, 9.47, 3.69, 1.26, DEEP)
    outline = ((0, 13.38), (1.21, 13.38), (1.51, 12.48), (1.94, 12.01),
               (2.77, 11.77), (3.1, 11.82), (3.25, 11.08), (3.81, 10.41),
               (4.67, 10.07))
    for sign in (-1, 1):
        for (s0, h0), (s1, h1) in zip(outline, outline[1:]):
            x0, x1, top, end = 5+sign*s0, 5+sign*s1, F+h0, F+h1
            for depth in (0, -1.26):
                m.quad(w.pt(x0, F+9.42, depth), w.pt(x1, F+9.42, depth),
                       w.pt(x1, end, depth), w.pt(x0, top, depth), LIME)
            m.quad(w.pt(x0, top), w.pt(x1, end), w.pt(x1, end, -1.26),
                   w.pt(x0, top, -1.26), BRICK)
            m.beam(w.pt(x0, top, .07), w.pt(x1, end, .07), .248, RED, 5)
        for s in (1.22, 2.99):
            base = F+(13.33 if s<2 else 11.83)
            m.column(x+sign*s, y+.21, base, .233, .66, RED, 6, upper=.12)
            m.column(x+sign*s, y+.21, base+.62, .188, .33, BRICK, 6, upper=.054)
        for z in (4.32, 8.23):
            disc(w, 5+sign*3.478, F+z, .715, RED, .077)
            disc(w, 5+sign*3.478, F+z, .513, BRICK, .137)
        a = 5+sign*2.28
        w.box(a, F+.06, .43, .47, 4.18, RED, .18)
        w.box(a, F+4.14, .68, .62, .331, BRICK, .216)
        m.column(*w.xy(a, .13), F+4.47, .26, .901, RED, 7, upper=.101)
        if m.detail:
            m.column(*w.xy(a, .13), F+5.26, .161, .266, SHADE, 6, upper=.031)
            curve = ((2.31, 4.02), (1.79, 4.09), (1.37, 4.39), (1.13, 4.84),
                     (.699, 4.94), (.397, 5.24), (0, 5.26))
            high = ((1.41, 7.25), (1.68, 7.71), (1.48, 8.61), (1.63, 9.18),
                    (1.31, 9.86), (.96, 10.05), (.48, 10.07), (0, 10.19))
            for cur in (curve, high):
                for (a,b),(c,d) in zip(cur, cur[1:]):
                    m.beam(w.pt(5+sign*a, F+b, .21), w.pt(5+sign*c, F+d, .21),
                           .182, RED, 5)
    w.arch(5, F, 3.82, 4.56, BRICK, .153)
    w.arch(5, F, 3.13, 4.25, SHADE, .186)
    w.arch(5, F, 2.81, 4.06, CEDAR, .233)
    if m.detail:
        w.panel(5, F, 2.21, 2.81, "2b2924", .295)
        w.panel(5, F+.28, .086, 3.57, DEEP, .349)
        for j in (-1, 1):
            w.box(5+j*1.44, F, .28, .421, 2.72, UMBER, .316)
    w.box(5, F+5.05, 1.6, .341, 2.39, SHADE, .106)
    w.panel(5, F+5.31, 1.31, 1.951, GLASS, .32)
    if m.detail:
        w.panel(5, F+5.32, .071, 1.913, CEDAR, .39)
        w.box(5, F+5.04, 2.17, .58, .15, BRICK, .201)
    disc(w, 5, F+8.4, .64, RED, .146)
    disc(w, 5, F+8.4, .49, BRICK, .203)
    w.box(5, F+10.45, .32, .39, 1.87, RED, .145)
    w.box(5, F+11.41, 1.81, .39, .33, RED, .155)
    cross(m, x, y+.159, F+13.54, 1.15)


def build(m):
    curb(m)
    nave(m)
    pediment(m)
    for i,x in enumerate(TOWERS):
        m.box(x, TY, FOOT, 6.21, 6.26, F+12.18-FOOT, LIME, bottom=False)
        m.box(x, TY, F-.2, 6.31, 6.43, 1.31, DEEP)
        m.box(x, TY, F+12.08, 6.59, 6.61, .37, RED)
        for j,w in enumerate(m.walls(rectangle(x, TY, 6.21, 6.26))):
            if j not in (0, 1 if i else 3):
                continue
            z = F+7.83
            s = w.length/2
            disc(w, s, z, .688, RED, .057, 8)
            if m.detail:
                for a in (-.43, .43):
                    disc(w, s+a, z, .342, RED, .061, 8)
                    disc(w, s, z+a, .342, RED, .065, 8)
            disc(w, s, z, .476, "3b2621", .076, 8)
            if not j:
                w.arch(s, F, 1.54, 3.23, DEEP, .117)
                w.arch(s, F, 1.23, 2.94, CEDAR, .169)
                if m.detail:
                    w.panel(s, F+.096, .083, 2.31, IRON, .187)
                    w.box(s, F+3.09, .237, .18, .35, RED, .067)
        top = square_chamber(m, x, bool(i))
        if i:
            tall_crown(m, x, top)
        else:
            short_crown(m, x, top)
        m.light(x, TY-5.67, F+3.14, 12.6, "f3af63")
    m.light(PORTAL, FRONT-1.78, F+3.31, 10.81, "f5ad6c")
    if m.detail:
        m.light(CX-5.17, CY, F+12.21, 8.81, "f1b66e")
