"""55 Broad Street, Manhattan. Local origin at the footprint centroid."""
from math import cos, sin

from art import brick, glass, metal, leaf, room_window, water, window

PLACE = dict(name="55 Broad Street", at=[-74.0110584, 40.7052783], angle=0,
             group="building", view=[0, 2, 74, 18.35, 54, 56],
             anchor=[2, 5, 135], detail=70, replace=[[0, 0, 8, 8]])

# Street outline, then the two stacked setbacks. The rear corner is shared.
BASE = [(-30.12, -18.28), (34.58, -13.59), (33.21, -6.28), (30.2, 9.88),
        (21.36, 9.24), (20.97, 14.54), (4.29, 13.33), (3.81, 19.95),
        (-23.71, 20.56)]
MID = [(-23.2, -11.6), (33.45, -7.5), (30.2, 9.88), (21.36, 9.24),
       (20.97, 14.54), (4.29, 13.33), (3.81, 19.95), (-17.6, 20.42)]
TOWER = [(-16.9, -5.8), (24, -3.05), (23.15, 9.37), (21.36, 9.24),
         (20.97, 14.54), (4.29, 13.33), (3.81, 19.95), (-12.8, 20.31)]

BRONZE = metal("4b4543")
SHADOW = metal("2f2c2d")
FIN = "d2cfc3"
PANE = "566b7b"
CONCRETE = "aaa49a"
BELT = "8d867e"
TAN = brick("b9a88d")
BROWN = brick("6c5c52")
DECK = "bdb4a7"
GRAVEL = "a39c91"
BAY = 1.52            # five-foot window module
ARCADE = 5.5
FASCIA = 6.7
LOW, HIGH = 24.8, 42.5
LEDGE = 112.3
ROOF = 119.5


def curtain_wall(m, wall, z, top, floors, sill=.3, head=.88, blind=0):
    """Pale fins over dark spandrels. One strip of glass serves each floor."""
    n = max(1, round(wall.length/BAY))
    step = wall.length/n
    rise = (top-z)/floors
    mid = wall.length/2
    for row in range(blind, floors):
        s, h = z+rise*(row+sill), rise*(head-sill)
        wall.panel(mid, s, wall.length, h, glass(PANE), .04)
        for bay in range(n):
            x = (bay+.5)*step
            paint = room_window("8296a1" if (bay*7+row*5) % 3 else PANE, *wall.pt(x, s))
            if paint.kind == 67:
                wall.panel(x, s, step-.62, h, paint, .08)
        if m.detail:
            wall.panel(mid, s+h*.44, wall.length, .1, SHADOW, .12)
    for i in range(n+1):
        x = min(max(i*step, .24), wall.length-.24)
        if m.detail:
            wall.panel(x, z, .62, top-z, SHADOW, .15)
            a, b = x-.19, x+.19
            for p, q in ((wall.xy(a, .15), wall.xy(a, .4)), (wall.xy(b, .4), wall.xy(b, .15))):
                m.quad((*p, z), (*q, z), (*q, top), (*p, top), FIN)
            wall.panel(x, z, .38, top-z, FIN, .4)
        else:
            wall.panel(x, z, .42, top-z, FIN, .4)


def punched(m, wall, z, top, floors):
    """Plain rear brick around the light court."""
    n = max(1, round(wall.length/3.3))
    rise = (top-z)/floors
    for row in range(floors):
        for bay in range(n):
            x = (bay+.5)*wall.length/n
            paint = room_window(PANE, *wall.pt(x, z+rise*row))
            if m.detail or paint.kind == 67:
                wall.panel(x, z+rise*row+1, 1.45, 1.9, paint, .06)


def coping(m, walls, z, height, tint, depth=.45):
    for wall in walls:
        wall.box(wall.length/2, z, wall.length+.3, depth, height, tint, .12)


def street(m):
    # Shopfronts sit behind a square-column arcade on Broad and Beaver Streets.
    inner = [(-26.35, -14.8), (33.9, -10.4), *BASE[2:8], (-20.45, 20.48)]
    m.prism(inner, -.3, ARCADE, BRONZE, cap=False)
    m.prism(BASE, ARCADE, FASCIA, CONCRETE, cap=False, bottom=True)
    south, broad = m.wall(inner[0], inner[1]), m.wall(inner[-1], inner[0])
    for face, wall in enumerate((south, broad)):
        n = round(wall.length/3.05)
        step = wall.length/n
        for i in range(n):
            lobby = face == 1 and i in (5, 6)
            bright = lobby or (i*5+face*3) % 7 == 0
            wall.panel((i+.5)*step, .35, step-.3, 4.4,
                       window("9b9080") if bright else glass("465763"), .07)
            if m.detail:
                wall.panel((i+.5)*step, 3.3, step-.3, .13, SHADOW, .12)
                if lobby:
                    wall.panel((i+.5)*step, .1, .12, 3.2, SHADOW, .13)
    for a, b, n in ((BASE[0], BASE[1], 11), (BASE[8], BASE[0], 7)):
        wall = m.wall(a, b)
        for i in range(n):
            s = .8 + i*(wall.length-1.6)/(n-1)
            if a == BASE[8] and i == n-1:
                continue
            wall.box(s, -.3, 1.4, 1.4, ARCADE+.3, CONCRETE, -.8, False)
            if m.detail:
                wall.box(s, -.3, 1.5, 1.5, .85, SHADOW, -.8)


def rooftop(m):
    c, s = cos(.0671), sin(.0671)

    def at(u, v):
        return (-16.9+u*c-v*s, -5.8+u*s+v*c)

    def block(u, v, z, w, d, h, tint, top=None):
        m.box(*at(u, v), z, w, d, h, tint, .0671, top)

    deck = ROOF-1
    m.cap(TOWER, deck, DECK)
    for wall in m.walls(TOWER):
        a, b = wall.xy(0, -.35), wall.xy(wall.length, -.35)
        m.quad((*b, deck), (*a, deck), (*a, ROOF), (*b, ROOF), BELT)
        m.quad((*wall.a, ROOF), (*wall.b, ROOF), (*b, ROOF), (*a, ROOF), BELT)
        wall.panel(wall.length/2, ROOF+1, wall.length, .1, metal("d4d3cc"), -.18)
        if m.detail:
            wall.panel(wall.length/2, ROOF+.12, wall.length, .07, metal("d4d3cc"), -.18)
            n = max(1, round(wall.length/1.7))
            for i in range(n+1):
                wall.box(i*wall.length/n, ROOF, .07, .07, 1.05, metal("d4d3cc"), -.18)

    # Glazed lounge, with the lift overrun and two tanks on its roof.
    lounge = [at(11, 8), at(32, 8), at(32, 16.7), at(20.2, 16.7), at(20.2, 23.6), at(11, 23.6)]
    m.prism(lounge, deck, 123.3, glass("718a8c"), cap=False)
    m.prism(lounge, 123.3, 125, BELT, GRAVEL, bottom=False)
    for wall in m.walls(lounge):
        n = max(1, round(wall.length/1.9))
        step = wall.length/n
        for i in range(n):
            if (i*3+round(wall.length)) % 5 == 0:
                wall.panel((i+.5)*step, deck+.2, step-.2, 4.4, window("a99f87"), .05)
        if m.detail:
            for i in range(n+1):
                wall.panel(i*step, deck, .13, 4.8, metal("c4beb2"), .1)
    block(25.5, 12.9, 125, 11.5, 6.4, 5.4, BELT, GRAVEL)
    block(16.5, 11.2, 125, 6.5, 4, 1.5, metal("85898a"))
    for u, v in ((13.8, 18.2), (18, 20.8)):
        x, y = at(u, v)
        sides = 18 if m.detail else 10
        m.column(x, y, 125, 1.95, 7.2, "a58960", sides, cap=False)
        m.column(x, y, 132.2, 2.08, 1.9, metal("93877b"), sides, upper=0)
        if m.detail:
            for z in (126, 127.4, 128.8, 130.2, 131.5):
                m.column(x, y, z, 2, .1, SHADOW, sides, cap=False)

    # Pool terrace along Beaver Street.
    block(13, 4, deck, 14.9, 4.9, .16, "e0d8c9")
    block(13, 4, deck+.17, 13.7, 3.7, .06, water("62bdd2"))
    for u, v, w, d in ((25, 6.7, 6, 1), (37.7, 7, 1.1, 8), (9, 20, 1.2, 5), (35, 1.7, 7, 1)):
        block(u, v, deck, w, d, .6, "817469")
        block(u, v, deck+.6, w-.15, d-.15, .8, leaf("718558"))
    if m.detail:
        for i in range(8):
            block(7.2+i % 2*2.3, 9.4+i//2*1.7, deck, .7, 1.4, .4, "e6e0d3")
        for u, v in ((25, 13), (28, 12)):
            block(u, v, 130.4, 1.5, 1.5, .5, metal("7c8182"))


def build(m):
    street(m)
    m.prism(BASE, FASCIA, LOW, BRONZE, GRAVEL)
    m.prism(MID, LOW, HIGH, BRONZE, GRAVEL)
    m.prism(TOWER, HIGH, LEDGE, BRONZE, cap=False)
    m.prism(TOWER, LEDGE, ROOF, BELT, cap=False)

    base, mid, tower = m.walls(BASE), m.walls(MID), m.walls(TOWER)
    for wall in (base[0], base[8]):
        curtain_wall(m, wall, FASCIA, LOW, 5)
    # The lower building next door closes the two bottom east floors.
    east = m.wall(BASE[1], BASE[3])
    curtain_wall(m, east, 10.34, LOW, 4)
    for i in (0, 1, 7):
        curtain_wall(m, mid[i], LOW, HIGH, 5)
    for i in (0, 1, 7):
        curtain_wall(m, tower[i], HIGH, LEDGE, 19, blind=1)
    north = tower[6]
    curtain_wall(m, north, HIGH, LEDGE, 19, blind=1)

    # Blank brick lot-line wall below the north curtain wall.
    base[7].panel(base[7].length/2, 0, base[7].length, LOW-.8, TAN, .06)
    mid[6].panel(mid[6].length/2, LOW-.8, mid[6].length, 14, TAN, .09)
    mid[6].panel(mid[6].length/2, LOW+13.2, mid[6].length, HIGH-LOW-13.2, BROWN, .09)
    # Brown brick faces the rear court for the full height.
    base[3].panel(base[3].length/2, 0, base[3].length, HIGH, BROWN, .06)
    for i, z in ((2, HIGH), (3, 0), (4, 0), (5, 0)):
        tower[i].panel(tower[i].length/2, z, tower[i].length, LEDGE-z, BROWN, .06)
    court = tower[4]
    punched(m, m.wall(court.xy(0, .06), court.xy(court.length, .06)), 10, LEDGE, 28)

    # Recast top floor with a deep window between two plain bands.
    for wall in tower:
        n = max(1, round(wall.length/BAY))
        for i in range(n):
            x = (i+.5)*wall.length/n
            paint = room_window("6f8088", *wall.pt(x, 114.1))
            wall.panel(x, 114.1, .95, 3.2, paint, .05)
        if m.detail:
            wall.panel(wall.length/2, LEDGE, wall.length, .18, SHADOW, .07)
    # Copings follow only the open shoulders, not the walls that keep rising.
    coping(m, base[:3] + [base[8], m.wall((-17.6, 20.42), BASE[8])], LOW, .7, BRONZE)
    coping(m, mid[:3] + [mid[7], m.wall(TOWER[7], MID[7])], HIGH, .7, BRONZE)
    if m.detail:
        # Small service units on the east shoulder.
        for x, y in ((27.6, -2), (27, 2.2)):
            m.box(x, y, HIGH, 2.3, 1.7, 1.4, metal("8e9391"), .07)
    rooftop(m)
