"""New York Curb Exchange, later the American Stock Exchange.

A 1921 gray brick hall on Greenwich Street, joined in 1931 to a limestone
front on Trinity Place. +X faces Trinity Place, +Y runs north along it.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="American Stock Exchange Building", at=[-74.0128276, 40.7087685],
             angle=-26.6, group="landmark", detail=85, replace=[[0, 0, 7, 7]],
             anchor=[19, 3, 68.4], view=[20, 2, 32, 18.85, 50, -50])

FRONT, BACK = 27.38, 11.1
SOUTH, NORTH = -16.03, 21.87
HALL = [(-20.27, -27.52), (11.97, -27.53), (11.97, -16.92), (BACK, -16.97),
        (BACK, 22.76), (-28.21, 24.87)]
HALL_IN = [(-19.88, -27.12), (11.57, -27.13), (11.57, -16.6), (10.9, -16.6),
           (10.9, 22.4), (-27.75, 24.44)]
DECK, HALL_TOP = 29.2, 30.1
LEDGE, ROOF, CREST = 51.3, 59.3, 60.5
BASE = -2.5                       # Greenwich Street is the low side

STONE = ashlar("d3c6b0")
TRIM = "ddd2be"
FLUTE = "bfb19b"
GRANITE = "a99d8d"
BRICK = brick("c4b9a6")
SIDE = brick("b5aea2")
LIME = "d8d0c0"
MEMBRANE = "74777a"
PANE = glass("46565f")
DARK = metal("4b443f")
BRONZE = metal("6d5b4d")
GRILLE = metal("8a7c68")

# Trinity Place bays, measured along the front from its south corner.
WING, PIER = 5.3, 1.95
BAY = (NORTH - SOUTH - 2*WING - 4*PIER) / 5
CENTERS = [WING + BAY/2 + i*(BAY + PIER) for i in range(5)]
PIERS = [WING + BAY + PIER/2 + i*(BAY + PIER) for i in range(4)]
FLOOR6, PITCH = 24.7, 3.45


def sash(w, s, z, width, h, out=.05, color="5b6c74", bars=2):
    w.panel(s, z, width, h, room_window(color, *w.pt(s, z)), out)
    if w.model.detail:
        w.panel(s, z + h*.5, width, .1, DARK, out + .04)
        for i in range(1, bars):
            w.panel(s + width*(i/bars - .5), z, .08, h, DARK, out + .04)


def trading_floor(m, w):
    """Entrances, five tall openings, relief grilles and the blank frieze."""
    n = w.length
    w.box(n/2, BASE, n, .3, 1-BASE, GRANITE)
    w.box(n/2, 5.05, n, .5, .42, TRIM)
    # South and north lobbies either side of the framed members' entrance.
    for s, width, h in ((WING*.55, 2.9, 3.3), (n-WING*.55, 2.9, 3.3)):
        w.panel(s, .1, width, h, DARK, .2)
        w.panel(s, .1, width-.3, 2.3, PANE, .24)
    s = CENTERS[2]
    w.box(s, 0, 4.9, .7, 4.75, TRIM)
    w.panel(s, .1, 3.6, 3.9, DARK, .4)
    w.panel(s, .1, 3.3, 2.4, glass("6c6250"), .44)
    if m.detail:
        w.box(s, 4.55, 4.3, 1, .3, TRIM)
        for i in range(5):
            w.panel(s + (i-2)*.82, .1, .1, 3.9, GRILLE, .48)
    for i in (0, 1, 3, 4):
        for side in (-1, 1):
            w.panel(CENTERS[i] + side*.85, 1.35, 1.05, 2.3, PANE, .05)
            if m.detail:
                for k in (-1, 0, 1):
                    w.panel(CENTERS[i] + side*.85 + k*.3, 1.35, .07, 2.3, DARK, .1)

    for s in CENTERS:
        w.panel(s, 5.47, BAY, .75, DARK, .04)
        w.panel(s, 6.3, BAY, 10.4, DARK, .04)
        w.panel(s, 6.95, BAY-.3, 9.6, glass("536770"), .08)
        w.panel(s, 17, BAY, 2.3, FLUTE, .04)
        w.box(s, 16.8, .95, .6, 2.75, TRIM)
        if m.detail:
            for k in range(6):
                w.box(s + (k-2.5)*BAY/6, 5.47, .26, .26, .75, TRIM)
            for side in (-1, 1):
                w.box(s + side*(BAY/2-.75), 6.3, .16, .3, 10.4, DARK)
                for k in range(4):
                    w.box(s + side*(BAY/4+.2), 17.05+k*.58, BAY/2-.45, .34, .3, STONE)
            for k in range(1, 5):
                w.panel(s, 6.95+k*1.92, BAY-.3, .12, DARK, .13)
            for k in (-.3, .3):
                w.panel(s + k*1.55, 6.95, .07, 9.6, DARK, .13)
    # Plain pierced screens. The pictorial relief is left out.
    for s in (WING*.5, n-WING*.5):
        w.panel(s, 10, 1.15, 6.5, GRILLE, .05)
        if m.detail:
            for k in range(9):
                w.panel(s, 10.3+k*.7, .75, .38, DARK, .09)
    # The company name sat on this frieze. It stays blank.
    if m.detail:
        w.box(n/2, 24.05, n-2*WING+.4, .24, .28, TRIM)


def offices(m, w, core):
    """Floors six to twelve, set between fluted piers."""
    n = w.length
    for s in (WING/2, n-WING/2):
        w.box(s, 24.4, WING, .9, LEDGE-24.4, STONE)
        for f in range(7):
            sash(w, s, FLOOR6+f*PITCH+.5, 1.85, 2.15, .5)
        for side in (-1, 1):
            if m.detail:
                for k in range(6):
                    w.panel(s + side*(WING/2-.35), 45.6+k*.88, .3, .5, FLUTE, .5)
        if m.detail:
            for k in (-.65, .65):
                w.panel(s+k, 49.5, .5, 1.05, DARK, .5)
            for k in range(3):
                w.box(s, 48.75+k*.24, 2.2, 1.06, .12, TRIM)
    for i, s in enumerate(CENTERS):
        for side in (-1, 1):
            c = s + side*(BAY/4+.17)
            width = BAY/2-.4
            w.panel(c, FLOOR6-.2, width, 6*PITCH-.15, BRONZE, -.42)
            for f in range(6):
                sash(w, c, FLOOR6+f*PITCH+.45, width-.1, 2.1, -.36)
        w.box(s, 24.4, .72, .36, 6*PITCH+.35, STONE, -.28)
        # Twelfth floor triplet beneath a ribbed and notched parapet.
        z = FLOOR6 + 6*PITCH
        w.box(s, z-.25, BAY, .5, .85, FLUTE, -.24)
        for k in (-1, 0, 1):
            sash(w, s+k*BAY/3, z+.65, BAY/3-.3, 1.95, -.36)
        w.box(s, z+2.75, BAY, .8, LEDGE-.35-z-2.75, STONE, -.08)
        if m.detail:
            for k in range(3):
                w.box(s, z+2.85+k*.32, BAY, .16, .16, TRIM, .36)
            for k in range(4):
                c = s + (k-1.5)*BAY/4
                w.panel(c, 50, .5, .8, DARK, .35)
                w.box(c+BAY/8, 50, .3, .3, 1.15, TRIM, .28)
    for s in PIERS:
        w.box(s, 24.4, PIER, .9, LEDGE-24.4, STONE)
        if m.detail:
            for k in range(4):
                w.panel(s + (k-1.5)*.42, 25.6, .17, 24, FLUTE, .5)
            for k in range(3):       # chevrons under the setback
                a, b, c = w.pt(s-.7, 50.2+k*.4, .52), w.pt(s, 49.8+k*.4, .52), w.pt(s+.7, 50.2+k*.4, .52)
                m.beam(a, b, .06, TRIM, 4)
                m.beam(b, c, .06, TRIM, 4)


def crown(m, w):
    """The set-back thirteenth and fourteenth floors."""
    n = w.length
    inset = 3.7
    middle = m.wall((FRONT-1.15, SOUTH+inset), (FRONT-1.15, NORTH-inset))
    y = (SOUTH+NORTH)/2
    m.box((25.2+FRONT-1.15)/2, y, LEDGE-.2, FRONT-1.15-25.2, middle.length, ROOF-LEDGE+.2, STONE,
          bottom=False)
    for s in CENTERS:
        c = s - inset
        w2 = BAY-.25
        middle.panel(c, LEDGE, w2, 6.1, BRONZE, .04)
        for z, h in ((51.45, 1.75), (55, 2.2)):
            for k in (-1, 0, 1):
                sash(middle, c+k*w2/3, z, w2/3-.16, h, .08)
        if m.detail:
            for k in range(3):
                middle.box(c, 57.5+k*.36, w2+.2, .22, .18, TRIM)
    for s in PIERS:
        c = s - inset
        middle.box(c, LEDGE-.1, 1.45, 1.5, 5.4, STONE, .2)
        middle.box(c, LEDGE+5.3, 1.05, 1.1, 1.5, STONE, .15)
        middle.box(c, LEDGE+6.8, .6, .7, .7, TRIM, .1)
        if m.detail:
            for k in (-.3, .3):
                middle.panel(c+k, LEDGE+.4, .16, 4.6, FLUTE, .99)
    back = m.wall((25.2, SOUTH), (25.2, NORTH))
    for s in (1.85, n-1.85):
        for z, h in ((51.45, 1.6), (55, 2.1)):
            sash(back, s, z, 1.7, h)
    # Raised central parapet, stepping down over the end bays.
    middle.box(middle.length/2, ROOF, middle.length, .5, CREST-ROOF, STONE, -.25)
    for x, a, b in ((24.95, SOUTH, SOUTH+inset), (24.95, NORTH-inset, NORTH)):
        m.box(x, (a+b)/2, ROOF, .5, b-a, .55, TRIM, bottom=False)
    m.box(BACK+.2, y+.2, ROOF, .4, 21.5, .55, SIDE, bottom=False)


def penthouses(m):
    m.box(15.18, 18.05, ROOF, 8.15, 7.6, 8.5, STONE, top="aaa69e", bottom=False)
    m.box(15.05, -11.95, ROOF, 8.1, 7.5, 9.1, STONE, top="8c8a85", bottom=False)
    m.box(15.03, -6.5, ROOF, 8.05, 3.4, 4.5, STONE, top="8c8a85", bottom=False)
    m.box(20.3, 19.1, ROOF, 2.1, 4.8, 3.1, STONE, top="8c8a85", bottom=False)
    m.box(22.4, 19.9, ROOF, 2.1, 2.9, 3.1, STONE, top="8c8a85", bottom=False)
    m.column(23.4, 2.9, ROOF, .17, 15.7, metal("dadbd6"), 6, .08)
    if m.detail:
        for x, y, z, d in ((15.18, 18.05, 67.8, 7.6), (15.05, -11.95, 68.4, 7.5)):
            for side in (-1, 1):
                m.box(x+side*3.9, y, z-.45, .5, d+.2, .45, TRIM)
                m.box(x, y+side*d/2, z-.45, 8.2, .3, .45, TRIM)
        m.column(23.4, 2.9, ROOF, .5, .5, GRILLE, 8)
        m.column(23.4, 2.9, 75, .2, .22, metal("c9ad65"), 8)
        m.box(19.27, 16.3, ROOF, .12, 1.1, 2.2, DARK)
        m.box(19.13, -10, ROOF, .12, 1.1, 2.2, DARK)


def greenwich(m, w):
    """Nine brick bays, five of them round-arched, north end first."""
    n = w.length
    w.box(n/2, BASE, n, .3, .7-BASE, LIME)
    w.box(n/2, 10.7, n, .55, .45, LIME)
    w.box(n/2, 23.9, n, .5, .5, LIME)
    w.box(n/2, 24.4, n, 1.1, .5, TRIM)
    # Stair and office bay.
    for s in (3, 5.9):
        for z in (6.9, 11.7, 14.9, 18, 21.1, 25.9):
            sash(w, s, z, 1.35, 1.95)
            if m.detail:
                w.box(s, z-.2, 1.65, .3, .2, LIME)
    w.panel(4.4, -1.5, 3.1, 5, LIME, .19)
    w.panel(4.4, -1.5, 2.6, 4.6, DARK, .23)
    if m.detail:
        w.panel(8.75, .7, .28, 23.2, "a99e8d", .03)
        w.panel(4.4, 4.5, 2.7, 1, LIME, .06)

    step = 5.95
    for i in range(7):
        s = 12.2 + i*step
        w.panel(s, 7.15, .95, 1.75, PANE, .05)
        if 0 < i < 6:
            w.arch(s, 11.15, 3.55, 9.75, LIME, .05, 10 if m.detail else 5)
            w.arch(s, 11.15, 3.2, 9.5, glass("3f4c54"), .09, 12 if m.detail else 6)
            if m.detail:
                for k in (-.8, 0, .8):
                    w.panel(s+k, 11.15, .09, 7.9, DARK, .13)
                for k in range(6):
                    w.panel(s, 12.4+k*1.3, 3.2, .09, DARK, .13)
                for k in range(8):
                    a, b = (pi*j/8 for j in (k, k+1))
                    m.beam(*[w.pt(s+.85*cos(t), 19.05+.85*sin(t), .13)
                             for t in (a, b)], .05, DARK, 3)
                w.box(s, 20.6, .45, .4, .75, TRIM)
        else:
            w.panel(s, 11.15, 1.75, 4.9, PANE, .05)
            # Round vent above each flanking window.
            ring = [w.pt(s+.72*u, 19.1+.72*v, .06) for u, v in
                    ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))]
            for k in range(1, 7):
                m.tri(ring[0], ring[k], ring[k+1], DARK)
            if m.detail:
                m.rail(ring, .09, LIME, 4, True)
                w.panel(s, 13.5, 1.75, .12, DARK, .1)
                w.panel(s, 11.15, .1, 4.9, DARK, .1)
        for side in (-1, 1):
            sash(w, s+side*.95, 25.9, 1.15, 1.95)
        if i == 1:
            w.panel(s, -1.7, 2.9, 4.2, DARK, .2)
        else:
            w.panel(s, .75, 2.5, 2.3, PANE, .2)
        if m.detail:
            w.box(s, 6.95, 1.2, .26, .2, LIME)
            w.box(s, 25.62, 3.3, .3, .24, LIME)
            w.box(s, 28.35, 4.6, .12, .14, LIME)
    # Blank tablet over the middle arches.
    c = 12.2 + 3*step
    w.box(c, 21.75, 14.6, .24, 1.45, LIME)
    if m.detail:
        w.panel(c, 21.95, 14.1, 1.05, TRIM, .16)
    w.arch(n-2.2, -1.7, 2.1, 5, DARK, .2, 8 if m.detail else 5)


def build(m):
    # The hall. Its old cooling plant is gone in the latest city aerial photo.
    m.prism(HALL, BASE, HALL_TOP, BRICK, cap=False)
    m.cap(HALL, HALL_TOP, LIME, holes=(HALL_IN[::-1],))
    m.sides(HALL_IN[::-1], DECK, HALL_IN[::-1], HALL_TOP, SIDE)
    m.cap(HALL_IN, DECK, MEMBRANE)
    greenwich(m, m.wall(HALL[-1], HALL[0]))
    if m.detail:
        for x, y in ((-18, 14), (-14, -6), (-10, -20), (2, 12), (4, -8), (1, -22)):
            m.column(x, y, DECK, .16, .5, GRILLE, 6)

    # The Trinity Place block, with a shallow recess for the office bays.
    core = FRONT-.45
    m.prism([(BACK, -16.97), (FRONT, SOUTH), (FRONT, NORTH), (BACK, 22.76)], BASE, 24.4, STONE)
    m.prism([(BACK, -16.97), (core, SOUTH), (core, NORTH), (BACK, 22.76)], 24.4, LEDGE-.35,
            STONE, "aaa294")
    m.prism([(BACK, -16.97), (25.2, SOUTH), (25.2, NORTH), (BACK, 22.76)], LEDGE-.35, ROOF,
            STONE, "8b8780")
    front = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    trading_floor(m, front)
    offices(m, front, core)
    crown(m, front)
    penthouses(m)

    # Plain brick rear wall over the hall roof, with a few office windows.
    rear = m.wall((BACK, 22.76), (BACK, -16.97))
    rear.panel(rear.length/2, DECK, rear.length, ROOF-DECK, SIDE, .03)
    for s in (11.5, 14.6, 24.6, 27.7):
        for f in range(2, 9):
            sash(rear, s, FLOOR6+f*PITCH+.5, 1.3, 1.95, .07)

    # Raking flagpole above the frieze.
    c = front.length/2
    front.box(c, 23.1, .8, .8, .9, DARK, .3)
    m.beam(front.pt(c, 23.6, .5), front.pt(c, 30.8, 3.6), .09, metal("c9c7bd"), 5)
