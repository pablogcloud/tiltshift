"""Antiguo Palacio Federal de Monterrey · Monterrey, Nuevo León."""
from math import pi

from art import ashlar, circle, glass, lit_stone, metal, rectangle, warm, washed


PLACE = dict(
    name='Antiguo Palacio Federal de Monterrey',
    at=[-100.30909686, 25.67368495],
    angle=-8.8,
    group='building',
    view=[1.61, 0.45, 17.11, 19.33, 57.0, -20.0],
    detail=123,
    replace=[[[-29.35, -12.5], [-8, -12.5], [-8, -15.5], [8, -15.5], [8, -12.5], [29.35, -12.5],
      [29.35, 12.5], [8, 12.5], [8, 15.5], [-8, 15.5], [-8, 12.5], [-29.35, 12.5]]],
    lot={'ground': [[-30.4, -13.65], [-9.1, -13.65], [-9.1, -22.8], [9.1, -22.8], [9.1, -13.65],
                [30.4, -13.65], [30.4, -5], [36.12, -5], [36.12, 5], [30.4, 5],
                [30.4, 13.65], [9.1, 13.65], [9.1, 22.8], [-9.1, 22.8], [-9.1, 13.65],
                [-30.4, 13.65], [-30.4, 5], [-36.12, 5], [-36.12, -5], [-30.4, -5]],
     'surface': 'plaza'},
)


GESSO = "eee4d2"
REVEAL = "cbbfad"
DRESSED = ashlar("e3d9c8")
BAND = "fbefe0"
IVORY = "f8ecd9"
SOFFIT = "9d8063"
GRANITE = ashlar("a85947")
STEP = "c07860"
STEEL = metal("463431")
IRON = "4e4542"
SLATE = "a99d8e"
GLAZE = glass("4f5c68")
GOLD = warm("b28b62")
COVE = washed("efdfc9")


def steps(w, width, depth, full):
    """Treads fan out at the foot. The cheek walls return beneath the landing."""
    m = w.model
    s = w.length/2
    count = 17 if m.detail else 6
    slope = depth-1.02
    for k in range(count):
        z = 3.01*(1-k/count)
        d = k*slope/count+1.02
        w.box(s, 0, width+max(0, k/count-.7)*5, slope/count+.025, z,
              GRANITE, d+slope/count/2, STEP)
    w.box(s, 0, width, 1.03, 3.01, GRANITE, .51, STEP)
    for sign in (-1, 1):
        side = s+sign*(width/2+.39)
        w.box(side, 0, .87, slope+.17, .85, GRANITE, slope/2)
        w.box(side, .85, .86, 1.18, 2.93, GESSO, .59)
        w.box(side, .85, .86, .78, 1.05, GESSO, slope-.39)
        if m.detail:
            def pt(offset, height, out):
                return w.pt(side+offset, height, out)
            for edge in (-.43, .43):
                m.quad(pt(edge, .85, 1.16), pt(edge, .85, slope-.77),
                       pt(edge, 1.9, slope-.77), pt(edge, 3.78, 1.16), GESSO)
            m.quad(pt(-.43, 3.78, 1.16), pt(.43, 3.78, 1.16),
                   pt(.43, 1.9, slope-.77), pt(-.43, 1.9, slope-.77), BAND)
            m.beam(pt(0, 3.91, 1.13), pt(0, 1.97, slope-.74), .25, BAND, n=6)
        else:
            m.beam(w.pt(side, 3.61, 1.11), w.pt(side, 1.33, slope-.77),
                   .61, GESSO, n=4)
        pos = slope-.25 if full else .73
        z = 1.9 if full else 3.78
        if m.detail:
            w.box(side, z, .97, .97, .25, BAND, pos)
            m.column(*w.xy(side, pos), z+.25, .24, 2.21, BAND, 8, upper=.11)
            w.box(side, z+2.46, .45, .45, .59, warm("ffda8e"), pos)
            w.box(side, z+3.05, .56, .56, .17, STEEL, pos)
        m.light(*w.pt(side, z+2.7, pos), 7.39, "ffcd82", bulb=True)


def doorway(w, full):
    m = w.model
    s = w.length/2
    width, h = (6.45, 11.96) if full else (3.24, 4.52)
    if not full:
        w.box(s, 3.03, 5.49, .78, 5.41, GESSO, .12)
        w.box(s, 8.37, 6.01, .86, .35, BAND, .26)
    d = 0 if full else .45
    w.arch(s, 3.01, width+1.4, h+.86, REVEAL, .09+d, 12)
    w.arch(s, 3.01, width+.97, h+.62, BAND, .16+d, 12)
    w.arch(s, 3.01, width, h, STEEL, .23+d, 12)
    w.arch(s, 3.02, width-.46, h-.21, glass("4d4043"), .29+d, 12)
    w.panel(s, 3.01, 2.45, 2.84, "372b2c", .37+d)
    for sign in (-1, 1):
        w.panel(s+.56*sign, 3.17, .94, 2.36, GOLD, .41+d)
    if m.detail:
        for sign in (-1, 1):
            w.box(s+sign*(width+.71)/2, 3.01, .18, .17, h-width*.5, GESSO, .21+d)
            w.box(s+sign*1.37, 3.01, .19, .23, 5.75 if full else 2.89, STEEL, .37+d)
            if full:
                w.box(s+sign*1.37, 8.76, .18, .21, 3.11, STEEL, .37)
        for j in range(3 if full else 1):
            z = 5.91+j*2.88
            w.box(s, z, width-.14, .31, .27, STEEL, .37+d)
            if full:
                w.panel(s, z+.45, width-.45, .09, STEEL, .36)
        for k in range(-4, 5):
            w.panel(s+k*width*.093, 5.89, .082, h-3.4-.47*abs(k), STEEL, .355+d)
        if full:
            for k in range(9):
                w.panel(s, 6.55+.66*k, width-.49, .066, STEEL, .36)
    m.light(*w.pt(s, 4.42, 1.43+d), 9.3, "ffd994")


def long_front(w, rear):
    m = w.model
    s = w.length/2
    doorway(w, True)
    steps(w, 8.16, 6.21, True)
    # Blank stone frieze in place of the artwork.
    if rear:
        for i in (-1, 0, 1):
            w.arch(s+i*1.84, 16.69, 1.25, 1.97, GLAZE, .08, 6)
    else:
        w.box(s, 16.53, 7.21, .48, 2.22, DRESSED, .16)
        w.box(s, 18.75, 7.39, .52, .23, BAND, .17)
        w.box(s, 16.38, 7.39, .52, .15, REVEAL, .17)
        if m.detail:
            for u in (-3.47, 3.47):
                w.box(s+u, 16.49, .21, .68, 2.28, BAND, .14)
                w.box(s+u, 14.64, .94, .27, 1.29, GESSO, .1)
                w.panel(s+u, 14.79, .61, .94, REVEAL, .28)
    for sign in (-1, 1):
        u = s+sign*5.68
        w.box(u, 0, 3.97, .73, 19.8, GESSO, .06)
        w.box(u, 0, 3.97, .77, .69, GRANITE, .06)
        for j in range(3):
            w.panel(u, 4.42+4.23*j, 1.27, 2.44, GLAZE, .49)
            if m.detail:
                w.panel(u, 5.43+4.23*j, 1.27, .12, STEEL, .56)
        if m.detail:
            for k in range(-2, 3):
                w.panel(u+.29*k, 18.21, .13, 1.61, REVEAL, .51)
            w.panel(u, 16.41, .64, .59, "373d51", .57)
            w.box(u, 19.68, 3.92, .86, .17, BAND, .06)


def windows(w, positions, door=False, upper=False):
    """Individual sash panes keep the pale masonry solid at night."""
    m = w.model
    for j, s in enumerate(positions):
        for k in range(1 if upper else 4):
            storey = 4 if upper else k
            if door and storey < 2 and abs(s-w.length/2) < 3:
                continue
            z = (.91, 4.37, 8.57, 12.78, 17.69)[storey]
            h = (1.82, 2.61, 2.59, 2.52, 2.09)[storey]
            width = 1.53 if upper else 1.52
            tint = GOLD if (7*j+5*storey)%13 == 2 else GLAZE
            w.panel(s, z, width, h, tint, .105)
            if m.detail:
                w.panel(s, z-.11, width+.24, h+.24, "615955", .055)
                w.panel(s, z+.5*h, width, .095, STEEL, .15)
                if storey == 0:
                    for k in (-2, -1, 0, 1, 2):
                        w.panel(s+k*.32, z, .068, h, IRON, .17)
        if m.detail and not upper and j%2 == 0:
            w.box(s+1.2, 3.26, .235, .26, 12.16, BAND, .11)
            w.box(s+1.2, 15.42, .41, .36, .17, REVEAL, .13)


def podium(m):
    for z, h, tint, top in ((0, .69, GRANITE, None), (.69, 15.88, DRESSED, SLATE)):
        m.box(0, 0, z, 58.68, 25, h, tint, top=top, bottom=False)
    for i, w in enumerate(m.walls(rectangle(0, 0, 58.68, 25))):
        s = w.length/2
        if i%2:
            doorway(w, False)
            steps(w, 4.98, 6.07, False)
            positions = [s+i for i in (-9.74, -7.33, -4.29, -1.2, 1.2, 4.29, 7.33, 9.74)]
            windows(w, positions, door=True)
        else:
            for sign in (-1, 1):
                positions = sorted(s+sign*x for x in (9.49, 11.92, 15.34, 17.77, 21.15, 23.58, 26.57))
                windows(w, positions)
                if m.detail:
                    w.box(s+sign*18.16, 15.68, 21.9, .32, .16, GESSO, .08)
        w.box(s, 3.01, w.length+.11, .37, .19, GESSO, .04)
        w.box(s, 16.48, w.length+.17, .43, .37, GESSO, .04)
        if m.detail and i%2:
            for u in (.69, 1.14, 1.59, 23.41, 23.86, 24.31):
                w.box(u, 3.25, .21, .21, 12.63, GESSO, .16)
    m.box(0, 0, 0, 15.33, 30.85, 18.99, GESSO, top=SLATE, bottom=False)
    for i, w in enumerate(m.walls(rectangle(0, 0, 15.33, 30.85))):
        if i%2:
            for a in (1.26, w.length-1.26):
                for level in range(3):
                    w.panel(a, 4.54+4.17*level, 1.07, 2.47, GLAZE)
        else:
            long_front(w, i==2)
    m.box(0, 0, 16.57, 29.15, 13.61, 4.04, GESSO, top=SLATE, bottom=False)
    for i, w in enumerate(m.walls(rectangle(0, 0, 29.15, 13.61))):
        s = w.length/2
        offsets = (1.51, 4.49) if i%2 else (9.17, 12.38)
        windows(w, [s+sign*u for sign in (-1, 1) for u in offsets], upper=True)
        w.box(s, 20.44, w.length+.21, .31, .39, BAND, .06)
    for sign in (-1, 1):
        m.box(sign*25.83, 0, 16.57, 5.07, 6.33, 1.39, GESSO, top=REVEAL, bottom=False)
        if m.detail:
            m.box(sign*25.83, 0, 17.96, 5.14, 6.49, .14, GESSO, bottom=False)
            for s in (-1, 0, 1):
                m.box(sign*24.4, s*1.91, 18.1, 1.05, 1.23, .46, SLATE, bottom=False)


def tower_face(w):
    """The three upper window bays share an octagonal outline."""
    m = w.model
    c = w.length/2
    for k in (-1, 0, 1):
        s = c+k*2.44
        for j in range(4):
            z = 21.57+3.69*j
            h = 2.27 if j==3 else 2.31
            tint = GOLD if j==0 and k!=1 else GLAZE
            if j==3 and k:
                def p(a, b):
                    return w.pt(s+a*k, z+b, .12)
                m.quad(p(-.89, 0), p(.89, 0), p(.89, .88), p(-.81, h), tint)
                m.tri(p(-.89, 0), p(-.81, h), p(-.89, h), tint)
            else:
                w.panel(s, z, 1.78, h, tint, .12)
                if m.detail:
                    w.panel(s, z-.08, 1.94, h+.16, "5c5044", .06)
                    w.panel(s, z+1.11, 1.78, .117, STEEL, .19)
                    if not k:
                        w.panel(s, z, .13, h, STEEL, .19)
            if m.detail and j in (1, 2):
                w.box(s, z+h+.28, 1.74, .18, .63, GESSO, .11)
                w.panel(s, z+h+.88, 1.77, .083, REVEAL, .23)
    for sign in (-1, 1):
        w.box(c+sign*1.22, 24.66, .35, .39, 10.43, COVE, .19)
        w.box(c+sign*3.71, 24.66, .32, .42, 8.73, COVE, .21)
        m.beam(w.pt(c+sign*3.71, 33.33, .2), w.pt(c+sign*1.71, 35.22, .2),
               .23, COVE, n=4)
        if m.detail:
            u = c+sign*4.98
            w.box(u, 20.67, .92, .35, 13.98, GESSO, .1)
            w.box(u, 34.12, 1.07, .54, .28, BAND, .18)
            w.panel(u, 33.29, .63, .6, "323f5a", .33)
            w.box(c+sign*3.98, 24.59, .19, .24, 8.93, IVORY, .12)
        m.light(*w.pt(c+sign*1.65, 26.77, 1.48), 10.32, "ffc361")
    w.box(c, 35.04, 3.61, .41, .32, COVE, .21)


def lookout(m):
    # Red roof apron, eight open bays and a stepped stone cap.
    m.box(0, 0, 36.69, 9.44, 9.44, .15, STEP, bottom=False)
    corners = circle(0, 0, 3.82, 8, pi/8)
    for x, y in corners:
        m.box(x, y, 36.84, .61, .61, 2.41, IVORY, bottom=False)
    for side in m.walls(corners):
        s = side.length/2
        side.box(s, 37.44, side.length, .11, .11, STEEL)
        if m.detail:
            for k in (-2, -1, 0, 1, 2):
                side.box(s+k*.43, 36.84, .078, .09, .6, STEEL)
    m.column(0, 0, 36.84, 1.88, 2.41, warm("bf884c"), n=8, phase=pi/8)
    m.column(0, 0, 39.25, 4.23, .34, SOFFIT, n=8, phase=pi/8)
    for j in range(5):
        z = 39.59+.39*j
        r = 4.31-.71*j
        m.column(0, 0, z, r, .115, lit_stone("f8e1bf"), n=8, phase=pi/8)
        m.column(0, 0, z+.115, r-.12, .275, REVEAL, n=8, upper=r-.73, phase=pi/8)
    m.column(0, 0, 41.54, .68, .67, COVE, n=8, upper=.35)
    m.column(0, 0, 42.21, .128, 6.19, STEEL, n=7, upper=.074)
    for a, b in rectangle(0, 0, 10.07, 10.07):
        m.column(a, b, 35.05, .39, .96, BAND, n=7, upper=.24)
        m.column(a, b, 36.01, .31, .36, GESSO, n=7, upper=.16)
    m.light(0, 0, 42.97, 13.12, "ffb855")


def build(m):
    podium(m)
    ring = rectangle(0, 0, 10.98, 10.98)
    m.prism(ring, 20.61, 35.05, DRESSED)
    # Set back the four corners while keeping the arched window faces upright.
    for w in m.walls(ring):
        tower_face(w)
        s = w.length/2
        m.quad(w.pt(.49, 35.05), w.pt(w.length-.49, 35.05),
               w.pt(s+3.34, 36.77), w.pt(s-3.34, 36.77), DRESSED)
        m.quad(w.pt(s-3.34, 36.77), w.pt(s+3.34, 36.77),
               w.pt(s+3.34, 36.77, -.82), w.pt(s-3.34, 36.77, -.82), BAND)
        for sign in (-1, 1):
            a = s+sign*3.34
            b = s+sign*5
            m.quad(w.pt(a, 36.77), w.pt(b, 35.05),
                   w.pt(b, 35.05, -.82), w.pt(a, 36.77, -.82), BAND)
    m.box(0, 0, 35.05, 9.52, 9.52, 1.64, GRANITE, bottom=False)
    lookout(m)
