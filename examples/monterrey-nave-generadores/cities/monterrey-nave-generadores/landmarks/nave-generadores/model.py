"""Naves Generadores y Mitsubishi · Monterrey, Nuevo León."""
from math import cos, pi, sin, tau
from art import ashlar, brick, glass, glow, metal, silvered, standing_seam, warm


PLACE = dict(
    name='Naves Generadores y Mitsubishi',
    at=[-100.28131794, 25.67656588],
    angle=5.45,
    group='building',
    view=[-5.96, 1.02, 2.1, 19.11, 57, 30],
    detail=94,
    replace=[[[-41.8, -16.3], [-41.39, -17.29], [-40.4, -17.7], [3.27, -17.7], [4.38, -16.59],
      [4.38, -9.93], [26.48, -9.93], [26.48, -8.91], [42.08, -8.91], [42.08, 13.16],
      [26.32, 13.16], [26.32, 9.65], [4.38, 9.65], [4.38, 15.61], [3.19, 16.8],
      [-40.4, 16.8], [-41.39, 16.39], [-41.8, 15.4]]],
    lot={'ground': [[-42.78, -16.49], [-42.14, -18.04], [-40.59, -18.68], [3.68, -18.68],
                [5.36, -17.0], [5.36, -10.91], [27.46, -10.91], [27.46, -9.89],
                [43.06, -9.89], [43.06, 14.14], [25.34, 14.14], [25.34, 10.63],
                [5.36, 10.63], [5.36, 16.02], [3.6, 17.78], [-40.59, 17.78], [-42.14, 17.14],
                [-42.78, 15.59]],
     'surface': 'plaza'},
)


# The long turbine room runs east. Mitsubishi crosses it at the high end.
WEST, EAST = -41.8, 4.38
SOUTH, NORTH = -17.7, 16.8
X = (EAST+WEST)*.5
Y = (SOUTH+NORTH)*.5
R = 1.4
SILL = .24
TOP = 13.42
SKIN = metal("9b887b")
LIP = metal("807065")
MULLION = metal("544940")
SLATE = metal("393735")
DARK = "332e2b"
GLASS = glass("26404a")
BLUE = silvered("45585d")
FOYER = warm("364e54")
BRICK = brick("b46043")
RIB = brick("a35339")
BASE = ashlar("8d8982")
PALE = "d6c8b0"
TILE = standing_seam("945949")
SEAM = metal("704339")
IRON = metal("4b4039")
SHADE = metal("413935")


def corner(x, y, a, count):
    return [(x+R*cos(a+.5*pi*i/count), y+R*sin(a+.5*pi*i/count))
            for i in range(count+1)]


def shell(m):
    # A real corner opening through the northwest upper gallery.
    corners = [
        (WEST+R, SOUTH+R, pi), (EAST-R, SOUTH+R, 1.5*pi),
        (EAST-R, NORTH-R, 0), (WEST+R, NORTH-R, .5*pi),
    ]
    rim = []
    for x,y,a in corners:
        arc = corner(x, y, a, 7 if m.detail else 3)
        rim.extend(arc)
        m.sides(arc+[(x,y)], SILL, arc+[(x,y)], TOP, SKIN)
        if m.detail:
            for j in range(1, 12):
                m.rail([(u,v,1.104*j) for u,v in arc], .017, LIP, 3)
    m.prism(rim, 0, SILL, BASE)
    m.prism(rim, TOP-.108, TOP, MULLION, cap=LIP)
    core = [(-40.54,-16.53), (3.08,-16.53), (3.08,15.6), (-36,15.6),
            (-36,11), (-40.54,11)]
    m.prism(core, SILL-.02, TOP-.09, DARK, cap=False)
    for z,h in ((SILL, 6.65), (11.3, TOP-11.31)):
        m.box(-38.3, 13.29, z, 4.92, 5.11, h, SHADE)
    for d in (-1, 1):
        # Lateral sheds draining into gutters behind the screen.
        m.box(X, Y+12.76*d, 13.38, 44.87, 7.67, .17, LIP,
              top=standing_seam("88817a"))
        m.box(X, Y+16.56*d, 13.46, 44.9, .105, .139, MULLION)
        for s in (-37.8, -17.5, 1.2):
            if m.detail:
                m.box(s, Y+13.25*d, 13.52, .98, .72, .36, MULLION, top=LIP)
                m.box(s, Y+13.25*d, 13.86, 1.08, .81, .09, SKIN)


def facing(w, s, width, bottom, top):
    # Fine horizontal folds remain continuous between the steel uprights.
    if not w.model.detail:
        w.panel(s, bottom, width, top-bottom, SKIN, 0)
        return
    w.box(s, bottom, width, .208, top-bottom, SKIN, -.104, top=MULLION)
    for j in range(1, 33):
        z = j*.405
        if bottom+.048 < z < top-.048:
            w.model.wire(w.pt(s-width*.5, z, .022),
                         w.pt(s+width*.5, z, .022), .015, "706357")


def gallery_window(w, s, width, door):
    m = w.model
    z = .3
    if door:
        for i in (-1, 1):
            p = s+i*width*.225
            w.panel(p, z, width*.431, 2.67, FOYER, -.257)
            w.box(p, z, .088, .11, 2.67, SLATE, -.183)
            if m.detail:
                w.box(s+i*.124, 1.24, .078, .106, .42, PALE, -.112)
                w.box(p, 1.14, width*.432, .088, .094, SLATE, -.163)
        w.box(s, 2.92, width, .61, .83, MULLION, -.33)
        w.box(s, 3.75, width, .36, .66, SLATE, -.23)
        if m.detail:
            for j in range(6):
                w.panel(s, 3.76+.106*j, width-.35, .036, "8c8477", -.016)
            for p in (s-width*.44, s, s+width*.44):
                w.box(p, .11, .088, .33, 2.87, SLATE, -.174)
        m.light(*w.pt(s, 1.84, -.086), 5.52, "ffbd6d")
    else:
        for j in (-1,1):
            p = s+j*width*.25
            w.panel(p, z, width*.48, 3.28, BLUE if j>0 else GLASS, -.968)
        w.box(s, .28, .101, .16, 3.39, IRON, -.882)
        w.box(s, 3.59, width, .24, .81, SLATE, -.84)
        if m.detail:
            w.box(s, .26, width, .139, .13, IRON, -.88)
            w.box(s, 3.49, width, .19, .111, MULLION, -.852)
            w.box(s, 3.51, .13, .67, .139, IRON, -.57)
    w.box(s, 4.34, width, 1.31, .22, SHADE, -.678)
    if m.detail and not door:
        # Two quiet spill lights at the western entrance.
        x,y = w.xy(s)
        if x<WEST+.5:
            m.light(x-.14, y, 1.87, 5.68, "ffd885")


def screen(w, span, count, kind):
    m = w.model
    pitch = span/count
    for i in range(count):
        s = (i+.5-count*.5)*pitch
        # The public entrance is west. South glazing fronts a separate gallery.
        entry = (kind=='west' and 3<=i<=5) or (kind=='south' and 3<=i<=6)
        high = ((kind=='west' and i==0) or (kind=='north' and i==count-1)
                or (kind=='south' and i==4))
        if entry:
            gallery_window(w, s, pitch, kind=='west' and i==3)
        if high:
            facing(w, s, pitch, 4.45 if entry else SILL, 6.88)
            facing(w, s, pitch, 11.27, TOP)
            for z in (6.79, 11.27):
                w.box(s, z, pitch, 1.32, .145, MULLION, -.68)
            if kind=='south':
                w.box(s, 6.81, pitch, .125, 4.48, LIP, -1.17)
            if m.detail:
                w.box(s, 11.19, pitch*.57, .127, .066,
                      glow("d7daca"), -.58)
        else:
            facing(w, s, pitch, 4.45 if entry else SILL, TOP)
    for i in range(count+1):
        s = (i-count*.5)*pitch
        w.box(s, SILL-.02, .167, .26, TOP-SILL+.035, MULLION, .013)
        if not m.detail:
            continue
        w.box(s, SILL, .082, .105, TOP-SILL, "80796d", .131)
        if i in (0,count//2,count):
            w.box(s, TOP-.095, .117, .61, .097, IRON, .235)
            w.box(s, TOP-.182, .37, .17, .226, SLATE, .505)
            w.box(s, TOP-.203, .314, .144, .054, glow("ffe8ac"), .502)
            m.light(*w.pt(s, TOP-.45, .496), 4.3, "ffdf92")


def galleries(m):
    shell(m)
    screen(m.wall((WEST,Y), (WEST,Y-1)), NORTH-SOUTH-2*R, 8, 'west')
    screen(m.wall((X,SOUTH), (X+1,SOUTH)), EAST-WEST-2*R, 10, 'south')
    screen(m.wall((X,NORTH), (X-1,NORTH)), EAST-WEST-2*R, 10, 'north')
    for a,b in ((SOUTH+R, -9.82), (9.53, NORTH-R)):
        mid = .5*(a+b)
        screen(m.wall((EAST,mid), (EAST,mid+1)), b-a, 2, 'return')


def cladding(m, a, b, c, d, color):
    upper = [a,b,c,d]
    lower = [(x,y,z-.14) for x,y,z in upper]
    m.quad(*upper, color)
    m.quad(*reversed(lower), SHADE)
    for i in range(4):
        m.quad(lower[i-1], lower[i], upper[i], upper[i-1], IRON)


def central_gable(m):
    low, high = 14.12, 16.81
    west, east, half = -40.88, 25.5, 9.54
    length = east-west
    m.box((east+west)*.5, Y, 13.32, length, 2*half, .8, LIP,
          top=False, bottom=False)
    for d in (-1, 1):
        x = east if d>0 else west
        w = m.wall((x, Y), (x, Y+d))
        m.tri(w.pt(-half, low), w.pt(half, low),
              w.pt(0, high-.098), SKIN)
        m.beam(w.pt(0, high-.17, .04), w.pt(half, low-.12, .04), .092, SLATE, 4)
        m.beam(w.pt(0, high-.17, .04), w.pt(-half, low-.12, .04), .092, SLATE, 4)
        a,b = (west-1.06,east+.45) if d>0 else (east+.45,west-1.06)
        edge = Y+d*10.04
        cladding(m, (a,Y,high), (b,Y,high), (b,edge,low), (a,edge,low), TILE)
        m.box(.5*(a+b), edge, 13.88, abs(a-b), .184, .22, SEAM)
        if m.detail:
            for i in range(17):
                p = .5*(a+b)+i*3.94-31.52
                m.wire((p,Y,high+.025), (p,edge,low+.015), .026, "b17861")
            for i in range(-4, 5):
                t = i*2.081
                m.beam(w.pt(t, high-.88-abs(t)*.25),
                       w.pt(t, high-.22-abs(t)*.265, .42), .074, IRON, 4)
    m.box(-8, Y, 16.66, 67.91, .32, .24, SEAM)


def turbine_bay(m):
    # Narrower central range under the same ridge as the western galleries.
    left, right = 4.26, 26.42
    mid = .5*(left+right)
    m.box(mid, -.14, 0, right-left, 19.6, .37, BASE, bottom=False)
    m.box(mid, -.14, .34, right-left, 18.8, 13.08, LIP, top=SHADE, bottom=False)
    for d in (-1,1):
        w = m.wall((mid, -.14+d*9.66), (mid-d, -.14+d*9.61))
        for j in range(5):
            s = (j-2)*4.39
            if d<0 and j==2:
                w.box(s, .105, 4.35, .43, 4.37, SHADE, .011)
                for i in (-1,1):
                    c = s+i*.794
                    w.panel(c, .134, 1.47, 2.8, FOYER, .268)
                    if m.detail:
                        w.box(s+i*.159, 1, .079, .089, .64, PALE, .327)
                w.box(s, 3.48, 4.64, 1.1, .18, IRON, .372)
                w.box(s, .012, 4.21, .84, .149, BASE, .412)
                m.light(*w.pt(s, 2.55, .74), 5.9, "f7c88a")
            else:
                facing(w, s, 4.39, .36, 4.51)
            facing(w, s, 4.39, 4.51, 12.26)
            w.box(s, 12.26, 4.39, .19, 1.09, IRON, -.055)
            if m.detail:
                for i in range(4):
                    w.panel(s, 12.4+.236*i, 4.26, .066, "8d7360", .059)
        for j in range(6):
            s = (j-2.5)*4.39
            w.box(s, .27, .204, .26, 13.34, MULLION, .055)
        w.box(0, 13.28, right-left, .39, .43, LIP, .04)
        w.box(0, 13.49, right-left, .61, .21, IRON, .071)
    central_gable(m)


def oculus(w):
    m = w.model
    n = 30 if m.detail else 12
    z = 12.77
    def point(i, r, d):
        a = tau*i/n
        return w.pt(r*cos(a), z+r*sin(a), d)
    for i in range(n):
        m.tri(w.pt(0,z,.039), point(i,.81,.039), point(i+1,.81,.039), GLASS)
        for r,s,out,back,tint in ((1.18,.994,.07,.13,RIB),
                                  (.994,.816,.13,.216,BASE),
                                  (.816,.803,.216,.037,IRON)):
            m.quad(point(i,r,out), point(i+1,r,out), point(i+1,s,back), point(i,s,back), tint)
    if m.detail:
        for i in range(4):
            m.wire(point(i*n/8,.77,.074), point((i+4)*n/8,.77,.074),
                   .023, "453834")


def block_window(w, s, tint):
    # Large glass-block lights behind a dark steel cage.
    m = w.model
    w.box(s, 4.22, 3.45, .17, 5.66, IRON, .054)
    w.panel(s, 4.32, 3.22, 5.43, tint, .167)
    if m.detail:
        for i in range(1, 9):
            w.panel(s+(i-4.5)*.36, 4.28, .046, 5.5, SLATE, .227)
        for j in range(1, 15):
            w.panel(s, 4.29+.365*j, 3.315, .045, IRON, .227)
    for i in (-1,1):
        w.panel(s+i*.543, 4.24, .078, 5.6, IRON, .245)
        w.panel(s, 7.03+i*.893, 3.23, .092, IRON, .246)


def gateway(w, front):
    m = w.model
    n = 16 if m.detail else 7
    w.arch(0, .041, 4.464, 6.63, RIB, .058, n)
    w.arch(0, .055, 4.18, 6.48, BRICK, .117, n)
    w.arch(0, .071, 3.83, 6.22, SHADE, .201, n)
    w.arch(0, .084, 3.48, 6.05, GLASS if front else SLATE, .241, n)
    w.box(0, .039, 4.26, .58, .185, BASE, .226)
    for s in (-1,1):
        w.panel(s*.748, .25, 1.38, 2.52, FOYER if front else IRON, .269)
        if not m.detail:
            continue
        w.box(s*.165, 1.02, .073, .107, .54, PALE, .34)
        for j in range(4):
            a = pi*j/8
            m.wire(w.pt(0,4.37,.29),
                   w.pt(s*1.72*cos(a),4.37+1.72*sin(a),.29), .036, "5d5145")
    if front:
        w.box(0, 2.78, 3.62, .12, .18, IRON, .263)
        m.light(*w.pt(0, 2.47, .78), 6.97, "ffb853")


def parapet(m, sign):
    # Cast metal caps follow the little steps on both transverse façades.
    x = 34.2
    y = 12.89 if sign>0 else -8.63
    w = m.wall((x,y), (x-sign,y))
    tiers = ((7.69,13.62,14.04), (6.88,14.04,14.49),
             (5.25,14.49,15.04), (3.06,15.04,15.66), (1.33,15.66,16.11))
    for width,z,h in tiers:
        w.box(0, z, width*2, .58, h-z, BRICK, -.169)
        w.box(0, h-.076, width*2+.052, .679, .152, RIB, -.167, top=PALE)
    for d in (-1,1):
        for u,h in ((7.54,14.02),(3.11,15.45),(1.17,16.04)):
            z = .127 if u>2 else 14.82
            w.box(u*d, z, .594 if u>2 else .406, .39, h-z, RIB, .081)
            if m.detail or u<2:
                w.box(u*d, h-.07, .777 if u>2 else .53, .51, .22, BASE, .118,
                      top=PALE)
        block_window(w, 5.314*d, FOYER if (d==1 or sign<0) else GLASS)
        if m.detail:
            w.box(d*5.31, .45, 1.275, .133, 2.138, RIB, .05)
            if sign>0:
                w.panel(d*5.31, .54, 1.09, 1.941, "6c5243", .184)
        for z in (4.027,9.815):
            w.box(5.32*d, z, 3.94, .29, .313, PALE, .057)
        m.light(*w.pt(d*4.65, 1.74, .57), 6.67, "ffac50")
    for z in (10.56, 14.19):
        w.box(0, z, 13.69 if z>13 else 15.53, .386, .403, RIB, -.042)
    w.box(0, 9.815, 5.66, .29, .313, PALE, .052)
    gateway(w, sign<0)
    oculus(w)
    if sign<0:
        m.light(*w.pt(0, 11.35, .924), 6.72, "ffbd54")


def power_house(m):
    # An intact blank east flank. Its former loading opening was infilled.
    x, y = 34.2, 2.13
    m.box(x, y, 0, 15.55, 21.76, .44, BASE, bottom=False)
    m.box(x, y, .369, 15.21, 21.52, 13.264, BRICK, top=False, bottom=False)
    for d in (-1,1):
        w = m.wall((x+d*7.61, y), (x+d*7.61, y+d))
        for i in range(7):
            s = (i-3)*3.518
            w.box(s, .13, .413, .37, 13.57, RIB, .089)
            if m.detail:
                w.box(s, 13.48, .476, .41, .262, BASE, .09)
        for z in (4.027,9.815):
            w.box(0, z, 21.28, .221, .302, PALE, .045)
        w.box(0, 12.7, 21.51, .249, .415, RIB, .049)
        if d>0:
            for s in (-5.31, 5.31):
                w.box(s, .136, 2.04, .295, .84, BASE, .128)
                w.panel(s, .26, 1.86, .627, BLUE, .305)
            if m.detail:
                for i in (-2,2):
                    w.box(i*3.51, .27, .095, .153, 13.39, IRON, .306)
        parapet(m, d)
        # The transverse gable falls toward the original machine hall.
        a,b = (-8.6,12.85) if d<0 else (12.85,-8.6)
        edge = x+7.814*d
        cladding(m, (x,a,15.61), (x,b,15.61), (edge,b,13.81),
                 (edge,a,13.81), standing_seam("a16e4e"))
    m.box(x, y, 15.524, .28, 21.61, .15, IRON)


def build(m):
    galleries(m)
    turbine_bay(m)
    power_house(m)
