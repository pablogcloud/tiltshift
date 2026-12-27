"""Pier 81, the event pier at West 41st Street.

Local x runs along the pier toward Manhattan and y toward Pier 83. Outlines are
city survey records. Heights are 2013 survey returns above the real deck, which
the map draws at DECK so that it meets its lower shoreline.
"""
from math import cos, pi, sin
from art import glass, lit, metal, room_window

DECK = 1.4
ROOF = DECK+3.35         # gallery and entrance house
FLOOR = DECK+5.5         # platform of the corner pavilion
LOW, HIGH = DECK+8, DECK+8.9

CONCRETE = "beb5a5"
LINE = "ded8ca"
BLUE = "52758c"
TIMBER = "75685a"
PILE = "5c5148"
UNDER = "39444a"
CHARCOAL = "4c5054"
FASCIA = "355367"
WALL = "dde0dc"
BACK = "8b9698"
NAVY = metal("29465f")
STEEL = metal("d9dddb")
POST = metal("8e989b")
WOOD = "a97b54"
PALE = "e3e1d8"
DOOR = glass("355464")

OUTLINE = [(-106.4,-9.6), (-105.4,-11.4), (-103.1,-12), (-7.6,-12), (84.2,-11.5),
           (112.1,-11.1), (112.1,.4), (113.6,.4), (113.6,9.3), (110.1,9.5),
           (110.1,10.9), (-50.6,11.1), (-104.6,11.3), (-106.1,10.1)]
SOUTH_POLES = (-93.8, -70.4, -47, -26.4, -5.8, 15, 35.8, 56.6, 77.6)

PLACE = dict(name="Pier 81", at=[-74.0034067,40.7621254], angle=-29.45,
             group="attraction", view=[42,2,3,18.2,56,-22], anchor=[60,0,9], detail=95,
             area=OUTLINE,
             clear=[[3.5,-.3,221,24], [73,21,28,20], [27.5,14.8,31,8]],
             pierCut=[[3.8,-.3,221.6,25], [72.9,21.6,28.4,20], [27.5,15,31,7.8]])


def span(m, x0, x1, y0, y1, z, h, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, paint, top=top, bottom=bottom)


def flat(m, x0, x1, y0, y1, z, paint):
    m.quad((x0,y0,z), (x1,y0,z), (x1,y1,z), (x0,y1,z), paint)


def deck(m):
    m.prism(OUTLINE, DECK-.55, DECK, TIMBER, CONCRETE)
    # Recessed darkness below the slab, with fender piles standing in front.
    span(m, -105, 111, -10.8, 10, -.8, 1.7, UNDER, top=False)
    # Short apron down to the riverside walk.
    m.quad((112.1,-11.1,DECK), (114.6,-11.1,1.26), (114.6,.4,1.26), (112.1,.4,DECK), CONCRETE)
    m.quad((113.6,.4,DECK), (115.6,.4,1.28), (115.6,9.3,1.28), (113.6,9.3,DECK), BLUE)
    step = 5.2 if m.detail else 15.6
    for i in range(int(214/step)+1):
        x = -103+step*i
        for y in (-12, 11.15):
            if x < 110 and not (y > 0 and (59 < x < 87)):
                m.column(x, y, -.9, .24 if m.detail else .34, DECK+1.2, PILE, 6 if m.detail else 4)
    # Heavy pile clusters guard the two outer corners.
    for y in (-10.4, 9.8):
        for i, (a, b) in enumerate(((0,0), (.9,.2), (.1,1), (-.7,.5), (.3,-.9))):
            if m.detail or i < 2:
                m.column(-105.9+a, y+b, -.9, .4, DECK+3.2+.2*(i%3), PILE, 7 if m.detail else 5)
    span(m, -106.2, -105.6, -8, 8, DECK, 1.7, TIMBER)
    # Raised timber stringpieces at the water's edge.
    span(m, -103, 77, -11.75, -11.4, DECK, .32, TIMBER)
    span(m, -103, -41.2, 10.6, 10.95, DECK, .32, TIMBER)
    # Painted walkway from the entrance house to the outer berths.
    flat(m, -6, 83.8, -1.1, 1.2, DECK+.03, BLUE)
    if m.detail:
        # Parking bays below the gallery, on the outer north side and the south edge.
        for i in range(40):
            x = -27+2.8*i
            if x < 83:
                flat(m, x, x+.16, 1.7, 6.3, DECK+.04, LINE)
        for i in range(18):
            flat(m, -94+2.8*i, -93.84+2.8*i, 5.7, 10.2, DECK+.04, LINE)
        for i in range(21):
            flat(m, -66+2.8*i, -65.84+2.8*i, -10.9, -6.6, DECK+.04, LINE)
        for i in range(15):
            for y in (-11.58, 10.78):
                x = -99+12.2*i
                if y < 0 and x < 76 or x < -42:
                    m.column(x, y, DECK+.32, .2, .42, "30383b", 7, .28)


def pole(m, x, y, inward):
    """Tall mast with a floodlight arm over the deck."""
    m.column(x, y, DECK, .13 if m.detail else .17, 11.3, POST, 6 if m.detail else 4, .07)
    m.beam((x,y,DECK+8.8), (x,y+inward*2.5,DECK+9), .07 if m.detail else .1, POST, 4)
    m.box(x, y+inward*2.6, DECK+8.8, .42, .9, .2, lit("fff0cd"), top="7e8789")
    m.light(x, y+inward*2.6, DECK+8.7, 13, "ffd49a", True)


def gallery(m):
    # Low roof along the north edge. The end room is the full width of its record.
    span(m, -30.2, 83.8, 6.5, 10.9, ROOF-.42, .42, FASCIA, CHARCOAL, True)
    span(m, -40.8, -30.2, .2, 10.9, ROOF-.42, .42, FASCIA, CHARCOAL)
    span(m, -40.5, -30.5, .5, 10.6, DECK, ROOF-.42-DECK, WALL, top=False)
    span(m, -30.5, 83.8, 10.45, 10.65, DECK, ROOF-.42-DECK, BACK, top=False)
    bays = 19
    for i in range(bays+1):
        x = -29.9+113.4*i/bays
        if m.detail or i%2 == 0:
            m.box(x, 6.85, DECK, .22, .22, ROOF-.42-DECK, STEEL, top=False, bottom=False)
        if i < bays:
            mid = x+113.4/bays/2
            if m.detail:
                m.box(mid, 8.5, ROOF-.52, 1.5, .24, .1, lit("ffe3ae") if i%3 == 0 else PALE, top=False)
                m.box(x+.02, 10.4, DECK, .14, .1, ROOF-.42-DECK, "6d7a7d", top=False, bottom=False)
                # Shallow roof seams, broad enough to stay steady when the camera moves.
                flat(m, x, x+.3, 6.7, 10.7, ROOF+.03, "5d6163")
            if i%4 == 1:
                m.light(mid, 8.2, ROOF-.7, 8, "ffc987")
    for x, y in ((-14.5,9.7), (-11.5,8), (-22,9.8)):
        m.box(x, y, ROOF, 2.4, 1.2, .5, PALE, bottom=False)
    south = m.wall((-40.5,.5), (-30.5,.5))
    for s in (2, 5, 8):
        south.panel(s, DECK+.9, 1.7, 1.3, room_window("4b6a77", -40.5+s, .5, DECK+.9))
    west = m.wall((-40.5,10.6), (-40.5,.5))
    west.panel(3.3, DECK+.05, 2.7, 2.45, DOOR)
    west.panel(7.4, DECK+.9, 2, 1.3, room_window("4b6a77", -40.5, 3.2, DECK+.9))


def house(m):
    """Entrance house at the foot of the pier."""
    span(m, 84, 113.3, .7, 9.2, DECK, ROOF-.4-DECK, WALL, top=False)
    span(m, 83.8, 113.6, .4, 9.5, ROOF-.4, .4, FASCIA, CHARCOAL)
    for x, y, w, d, h in ((88.4,3,3,1.6,.55), (88.8,7.2,3.4,1.8,.6), (97,6,1.8,1.4,.5)):
        m.box(x, y, ROOF, w, d, h, STEEL, bottom=False)
        if m.detail:
            m.box(x, y, ROOF+h, w*.6, d*.6, .06, "68757a", bottom=False)
    for a, b, n in (((84,.7),(104.2,.7),6), ((113.3,9.2),(84,9.2),9)):
        w = m.wall(a, b)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s, DECK+.85, w.length/n*.62, 1.45,
                    room_window("4b6a77", *w.pt(s, DECK+.85)))
            if m.detail:
                w.box(s, DECK+.72, w.length/n*.68, .16, .12, STEEL, .06)
                w.box(s, DECK+.85, .1, .1, 1.45, STEEL, .05)
    # Glazed doors on the walk beneath a half-round awning.
    east = m.wall((113.3,.7), (113.3,9.2))
    east.panel(4.2, DECK+.05, 4.4, 2.4, DOOR)
    for s in (1.2, 7.4):
        east.panel(s, DECK+.85, 1.2, 1.45, room_window("4b6a77", 113.3, .7+s, DECK+.85))
    n = 10 if m.detail else 5
    arc = [(113.6+2*cos(-pi/2+pi*i/n), 4.9+2.7*sin(-pi/2+pi*i/n)) for i in range(n+1)]
    m.prism(arc, DECK+2.6, DECK+2.95, PALE, bottom=True)
    if m.detail:
        for s in (2, 3.1, 4.2, 5.3, 6.4):
            east.box(s, DECK+.05, .1, .12, 2.4, STEEL, .06)
    m.light(114.5, 4.9, DECK+2.4, 7, "ffcf91")


def shed(m):
    """Small service building on the south edge, with its shallow sloping roof."""
    x0, x1, x2, y0, y1 = 78.2, 86.5, 97.6, -11.3, -5.3
    a, b = DECK+2.95, DECK+3.4
    ring = [(x0,y0), (x2,y0), (x2,y1), (x0,y1)]
    span(m, x0+.2, x2-.2, y0+.2, y1-.2, DECK, 2.8, "c9cbc4", top=False)
    m.sides(ring, DECK+2.7, ring, a, STEEL)
    for x, z, y in ((x0,a,y0), (x0,a,y1)):
        pts = [(x,y,z), (x2,y,a), (x2,y,b), (x1,y,b)]
        m.quad(*(pts if y < -8 else pts[::-1]), STEEL)
    m.quad((x2,y0,a), (x2,y1,a), (x2,y1,b), (x2,y0,b), STEEL)
    m.quad((x0,y0,a), (x1,y0,b), (x1,y1,b), (x0,y1,a), PALE)
    m.quad((x1,y0,b), (x2,y0,b), (x2,y1,b), (x1,y1,b), "a5aaa7")
    front = m.wall((x2-.2,y1-.2), (x0+.2,y1-.2))
    for i in range(6):
        s = front.length*(i+.5)/6
        if i in (1, 4):
            front.panel(s, DECK+.05, 1.25, 2.2, DOOR)
        else:
            front.panel(s, DECK+.9, 1.9, 1.2, room_window("4b6a77", *front.pt(s, DECK+.9)))
    if m.detail:
        for i in range(1, 6):
            x = x1+(x2-x1)*i/6
            flat(m, x-.12, x+.12, y0, y1, b+.03, "8d9491")


def pavilion(m):
    """Open steel gateway. Its upper screen keeps blank panels in a frame."""
    x0, x1, y0, y1 = 104.6, 112, -10.7, 3.2
    span(m, x0, x1, y0, y1, FLOOR-.45, .45, NAVY, "777d7b", True)
    for x in (x0+.25, x1-.25):
        for y in (y0+.25, -3.7, y1-.25):
            base = ROOF if y > 1 else DECK
            m.box(x, y, base, .36, .36, HIGH-.2-base if x > 110 or y != -3.7 else LOW-.2-base,
                  NAVY, bottom=False)
    sides = (((x0,y0),(x1,y0),HIGH), ((x1,y0),(x1,y1),HIGH),
             ((x1,y1),(x0,y1),HIGH), ((x0,y1),(x0,y0),LOW))
    for a, b, top in sides:
        w = m.wall(a, b)
        # Solid blank band, light border and an open lattice below it.
        w.box(w.length/2, FLOOR+1.15, w.length-.3, .14, top-FLOOR-1.35, "2c4a64", .02)
        for z in (FLOOR+1, top-.2):
            w.box(w.length/2, z, w.length+.12, .26, .2, STEEL, .04)
        w.box(w.length/2, FLOOR, w.length, .16, .16, NAVY)
        if m.detail:
            n = max(3, round(w.length/2.3))
            for i in range(n+1):
                w.box(.15+(w.length-.3)*i/n, FLOOR+.1, .13, .13, .95, NAVY)
            for i in range(n):
                p, q = w.length*i/n, w.length*(i+1)/n
                m.beam(w.pt(p,FLOOR+.12), w.pt(q,FLOOR+1.02), .045, NAVY, 4)
    if m.detail:
        # Braces tie the back of the screen to the platform.
        for y in (-7.2, -3.7, -.2):
            m.beam((x1-.3,y,HIGH-.4), (x1-2.8,y,FLOOR), .08, NAVY, 4)
            m.beam((x0+.3,y,LOW-.4), (x0+2.2,y,FLOOR), .08, NAVY, 4)
    for x, y, top in ((110.3,-8.9,14), (111.2,-4.4,16.9), (110.3,1.1,14)):
        m.column(x, y, FLOOR, .14 if m.detail else .18, DECK+top-FLOOR, STEEL,
                 7 if m.detail else 4, .06)
        if m.detail:
            m.dome(x, y, DECK+top, .15, .15, STEEL, 6, 2)
    m.light(108.3, -4, FLOOR-.7, 9, "ffcf91")


def terrace(m):
    """Timber tables and evergreen planters beside the south berth."""
    for i in range(8):
        x, y = 5+4*i, -7.5
        m.box(x, y, DECK+.7, 1.9, .85, .1, WOOD)
        for s in (-1, 1):
            m.box(x, y+s*.8, DECK+.42, 1.9, .3, .08, WOOD, bottom=False)
        if m.detail:
            for s in (-1, 1):
                m.box(x+s*.65, y, DECK, .12, 1.7, .42, "74563d", bottom=False)
                m.box(x+s*.65, y, DECK+.42, .12, .5, .28, "74563d", bottom=False)
        if i < 7:
            m.box(x+2, y+1.1, DECK, .95, .95, .7, "6d5a49", bottom=False)
            m.column(x+2, y+1.1, DECK+.7, .72, 1.75, "4f7d46", 7 if m.detail else 5, .1)
    if m.detail:
        top = DECK+1.08
        for i in range(17):
            m.box(-3+3.25*i, -11.1, DECK, .09, .09, 1.05, STEEL, bottom=False)
        for z in (top, top-.45):
            m.beam((-3,-11.1,z), (49,-11.1,z), .04, STEEL, 4)


def floats(m):
    # Covered landing north of the entrance. The map's water rises toward shore.
    f = 1.24
    span(m, 60, 86.3, 24, 30.4, .1, f-.1, "31536c", BLUE)
    span(m, 62.2, 83.2, 24.7, 29.7, f+2.7, .3, FASCIA, CHARCOAL, True)
    for i in range(6 if m.detail else 3):
        x = 62.8+19.8*i/(5 if m.detail else 2)
        for y in (25.1, 29.3):
            m.box(x, y, f, .18, .18, 2.7, STEEL, top=False, bottom=False)
        if m.detail:
            flat(m, x-.15, x+.15, 24.9, 29.5, f+3.03, "5d6163")
    m.light(72.7, 27.2, f+2.4, 9, "ffc987")
    for x, y in ((60.8,30), (85.5,30), (60.8,24.4), (85.5,24.4)):
        m.column(x, y, f, .3, .75, "b9533c", 7 if m.detail else 5)
    for x in (60.7, 83.95):
        gangway(m, (x,10.9,DECK+.06), (x,24.1,f+.05))
    # Low timber landing reached by its own narrow bridge.
    span(m, 20.8, 42, 13.1, 17.6, -.3, 1.15, TIMBER, "a39482")
    gangway(m, (13.5,10.9,DECK+.05), (13.5,14.2,1.2))
    m.quad((12.75,13.2,1.19), (14.3,13.2,1.19), (14.3,14.8,1.19), (12.75,14.8,1.19), "a7aaa5")
    m.quad((14.3,13.2,1.18), (21.2,13.2,.92), (21.2,14.8,.92), (14.3,14.8,1.18), "a7aaa5")
    m.quad((14.3,13.2,.98), (21.2,13.2,.72), (21.2,13.2,.92), (14.3,13.2,1.18), STEEL)
    m.quad((21.2,14.8,.72), (14.3,14.8,.98), (14.3,14.8,1.18), (21.2,14.8,.92), STEEL)
    for x, y in ((12.8,14.8), (21.3,17.9), (31.5,17.9), (41.6,17.9)):
        m.column(x, y, -.9, .24, 3, PILE, 6 if m.detail else 4)
    if m.detail:
        for i in range(1, 10):
            flat(m, 20.8+2.12*i-.07, 20.8+2.12*i+.07, 13.1, 17.6, .88, "8b7d6d")


def gangway(m, a, b):
    """Bridge running straight out from the pier."""
    x, r = a[0], .78
    m.quad((x-r,*a[1:]), (x+r,*a[1:]), (x+r,*b[1:]), (x-r,*b[1:]), "a7aaa5")
    for s in (-r, r):
        p, q = (x+s,*a[1:]), (x+s,*b[1:])
        face = ((*p[:2],p[2]-.22), (*q[:2],q[2]-.22), q, p)
        m.quad(*(face if s > 0 else face[::-1]), STEEL)
        if m.detail:
            m.beam((*p[:2],p[2]+1), (*q[:2],q[2]+1), .05, STEEL, 4)
            n = max(2, round((b[1]-a[1])/1.9))
            for i in range(n+1):
                t = i/n
                m.box(x+s, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t, .07, .07, 1, STEEL,
                      top=False, bottom=False)


def build(m):
    deck(m)
    gallery(m)
    house(m)
    shed(m)
    pavilion(m)
    terrace(m)
    floats(m)
    for x in SOUTH_POLES:
        pole(m, x, -11, 1)
    for x in (-70.2, -46.8):
        pole(m, x, 10.4, -1)
