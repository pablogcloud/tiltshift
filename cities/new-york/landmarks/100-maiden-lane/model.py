"""100 Maiden Lane, a white brick ziggurat beside its older brown brick wing."""
from math import cos, sin

from art import ashlar, brick, circle, glass, metal, room_window, window

PLACE = dict(name="100 Maiden Lane", at=[-74.0072273,40.7067298], angle=0,
             group="tower", view=[1,-2,42,18.25,38,-90], detail=80,
             anchor=[1,0,92], replace=[[0,0,8,8]])

white = "dedbd2"
pier = "e6e3da"
rib = "d9d5ca"
recess = "aaa69d"
coping = "efece3"
stone = ashlar("a18d78")
granite = "9a8772"
brown = brick("a8937f")
trim = "bda88f"
stucco = "cbc8bf"
deck = "8b8881"
terrace = "b3aea3"
bronze = metal("37332f")
dark = glass("2c3842")

# Terraces from the city's roof survey: height, storeys, then the south, east,
# north and west corners. The party wall behind them is common to every tier.
TIERS = [(39.8, 9, (6.64,-30.72), (28.14,-1.6), (10.26,15.65), (-14.8,-12.72)),
         (46.3, 2, (6.39,-28.91), (26.33,-1.54), (9.51,14.59), (-13.99,-11.66)),
         (56.8, 3, (5.64,-26.29), (23.7,-1.85), (8.26,12.96), (-12.8,-10.04)),
         (62.5, 2, (5.7,-24.04), (22.08,-1.85), (7.45,11.84), (-12.11,-9.1)),
         (75.4, 4, (5.39,-21.04), (19.45,-2.04), (6.39,10.4), (-10.86,-7.35))]
SPINE = [(1.51,3.78), (-.36,5.09), (-1.92,2.96), (-3.05,3.84), (-4.05,2.53),
         (-2.61,1.53), (-3.61,.21), (-5.05,1.28), (-6.92,-1.29), (-6.55,-1.54)]
CROWN = [(3.95,-16.66), (5.83,-16.35), (15.39,-3.47), (15.2,-1.22), (6.58,6.71),
         (4.01,6.15), (1.95,3.4)] + SPINE[1:] + [(-8.36,-4.04), (-8.42,-6.6)]
BASE = 8.8


def pane(m, wall, s, z, w, h, out=.06, split=True):
    wall.panel(s, z, w, h, room_window("4b5964", *wall.pt(s, z)), out)
    if m.detail and split:
        wall.panel(s, z, .13, h, bronze, out+.05)


def punched(m, wall, centres, floors, w=1.5, h=1.9):
    for s in centres:
        for z in floors:
            pane(m, wall, s, z, w, h)


def shaft(m, wall, axis, bays, z0, z1, floors):
    """Paired openings stay on the street-level grid as the walls retreat."""
    pitch = axis.length/bays
    step = (z1-z0)/floors
    opening, narrow, wide = pitch*.285, pitch*.13, pitch*.3
    for b in range(bays):
        for side in (-1, 1):
            x, y = axis.xy((b+.5)*pitch + side*(opening+narrow)/2)
            s = (x-wall.a[0])*wall.cs + (y-wall.a[1])*wall.sn
            if not opening/2+.55 < s < wall.length-opening/2-.55:
                continue
            # The dark recess reads as one vertical slot between brick piers.
            wall.panel(s, z0+.75, opening, z1-z0-1.65, recess, .035)
            for f in range(floors):
                z = z0+f*step+.95
                pane(m, wall, s, z, opening, step*.56, .09)
                if m.detail and f < floors-1:
                    for k in (-1.5, -.5, .5, 1.5):
                        wall.panel(s+k*opening*.23, z+step*.56, opening*.11, step*.44, rib, .1)
        if m.detail:
            for at, width in [((b+.5)*pitch, narrow), (b*pitch, wide)]:
                x, y = axis.xy(at)
                s = (x-wall.a[0])*wall.cs + (y-wall.a[1])*wall.sn
                if width/2+.2 < s < wall.length-width/2-.2:
                    wall.box(s, z0, width-.12, .24, z1-z0+.25, pier, .11)


def parapet(m, walls, z, h=.85, tint=coping):
    for wall in walls:
        wall.box(wall.length/2, z, wall.length, .4, h, tint, -.2)


def storefronts(m, wall, bays, first=0):
    pitch = wall.length/bays
    for b in range(bays):
        s = (b+.5)*pitch
        width = pitch*.72
        wall.panel(s, .35, width, 7.15, dark, .06)
        # A blank fascia divides the shop from its high transom.
        wall.panel(s, 3.75, width, .85, bronze, .12)
        for k in range(3):
            if (b*5+k*3+first) % 7 < 3:
                wall.panel(s+(k-1)*width/3, .75, width/3-.22, 2.75, window("4b4945"), .1)
        if m.detail:
            for k in range(4):
                wall.box(s+(k-1.5)*width/3, .35, .13, .16, 7.15, bronze, .12)
            wall.panel(s, 6, width, .13, bronze, .15)
            wall.box(s, 0, width, .3, .38, granite, .1)
    if m.detail:
        for b in range(bays+1):
            s = min(max(b*pitch, .95), wall.length-.95)
            for r, tint, out in ((.52, trim, .08), (.33, granite, .11)):
                ring = [wall.pt(s+x, 8.05+y, out) for x, y in circle(0, 0, r, 10)]
                for i in range(1, 9):
                    m.tri(ring[0], ring[i], ring[i+1], tint)
    wall.box(wall.length/2, 8.62, wall.length, .3, .22, trim, .08)


def tower(m):
    lower = 0
    axes = None
    for top, floors, south, east, north, west in TIERS:
        ring = [south, east, north]+SPINE+[west]
        if not lower:
            m.prism(ring, 0, BASE, stone, cap=False)
        m.prism(ring, lower or BASE, top, white, cap=terrace)
        walls = [m.wall(south, east), m.wall(east, north), m.wall(west, south)]
        axes = axes or walls
        for wall, axis, bays in zip(walls, axes, (5, 4, 4)):
            shaft(m, wall, axis, bays, lower or BASE, top, floors)
        parapet(m, walls, top)
        # Plain party wall above the older wing.
        rear = m.wall(north, SPINE[0])
        step = (top-(lower or 32.5))/floors
        if lower:
            punched(m, rear, [rear.length*.32, rear.length*.64],
                    [lower+step*i+1 for i in range(floors)], 1.45, 1.7)
        lower = top

    # The stone base climbs higher on the piers, making a jagged edge.
    for i, (wall, bays) in enumerate(zip(axes, (5, 4, 4))):
        pitch = wall.length/bays
        for b in range(bays+1):
            width = pitch*.3 if 0 < b < bays else pitch*.15
            s = b*pitch if 0 < b < bays else width/2 if b == 0 else wall.length-width/2
            wall.box(s, BASE, width-.02, .28, 5.6, granite, .13)
            if b < bays:
                wall.box((b+.5)*pitch, BASE, pitch*.13, .28, 4.1, granite, .13)
        storefronts(m, wall, bays, i)

    # A slim parapet band, then the last storey with its clipped corners.
    south, east, north, west = (5.26,-18.97), (17.58,-2.29), (5.26,8.9), (-10.24,-6.54)
    m.prism([south, east, north]+SPINE+[west], 75.4, 77.3, white, cap=terrace)
    m.prism(CROWN, 77.3, 80.9, white, cap=deck)
    for k, n in ((1, 6), (3, 4), (17, 6)):
        wall = m.wall(CROWN[k], CROWN[(k+1) % len(CROWN)])
        for j in range(n):
            pane(m, wall, (j+.5)*wall.length/n, 78, 1.6, 1.75)
    outer = [m.wall(CROWN[i], CROWN[(i+1) % len(CROWN)]) for i in (0,1,2,3,4,5,16,17)]
    parapet(m, outer, 80.9, .8)


def rooftop(m):
    main = [(5.08,1.09), (-.36,5.09), (-1.92,2.96), (-3.05,3.84), (-4.05,2.53),
            (-2.61,1.53), (-5.3,-2.1), (-.11,-5.91)]
    east = [(10.26,-3.66), (4.64,.46), (.95,-4.54), (6.58,-8.66)]
    m.prism(main, 80.9, 90.95, white, cap="a69a8c")
    m.prism(east, 80.9, 86.95, white, cap="a69a8c")
    for ring, z in ((main, 90.95), (east, 86.95)):
        parapet(m, m.walls(ring), z, .45)
    # Long ribbed plant enclosure facing Cedar Street.
    plant = [(6.26,-11.85), (-2.55,-5.41), (-4.36,-8.04), (4.45,-14.47)]
    m.prism(plant, 80.9, 86.5, metal("9b9c99"), cap=metal("85898a"))
    side = m.wall(plant[2], plant[3])
    if m.detail:
        for j in range(16):
            side.box((j+.5)*side.length/16, 81.1, .12, .16, 5.2, metal("747876"), .06)
            a = side.xy((j+.5)*side.length/16, -1.6)
            m.box(*a, 86.5, .12, 2.9, .14, metal("aeb1ae"), side.angle, bottom=False)
    # Fan units behind the Maiden Lane parapet.
    a = -.755
    m.box(8.9, .9, 80.9, 7.2, 2.1, 2.5, metal("b9bcba"), a, bottom=False)
    if m.detail:
        for j in range(4):
            d = (j-1.5)*1.75
            m.column(8.9+d*cos(a), .9+d*sin(a), 83.4, .72, .25, metal("565c5e"), 10)
        for (x, y), w in (((-1.7,-3.4), 1.1), ((11.8,-4.6), 1.4), ((-5.4,-4.9), 1.6)):
            m.box(x, y, 80.9, w, 1, 1.3, metal("8d918f"), a, bottom=False)


def wings(m):
    maiden = [(10.26,15.65), (-4.3,29.71), (-20.11,7.34), (-6.36,-.47), (0,0)]
    m.prism(maiden, 0, 32.5, brown, cap=deck)
    front, party = m.walls(maiden)[:2]
    pitch = front.length/4
    front.panel(front.length/2, 0, front.length, BASE, ashlar("b7a48d"), .04)
    party.panel(party.length/2, 0, party.length, 32.5, stucco, .03)
    punched(m, party, [party.length*k for k in (.2,.45,.72)], [18.2,22,25.8,29], 1.5, 1.8)

    cedar = m.wall((-30.11,.21), (-14.8,-12.72))
    west = [(-14.8,-12.72), (-10.86,-7.35), (-15.99,-3.04), (-11.49,2.53),
            (-20.11,7.34), (-26.99,-2.41)]
    strip = [(-20.11,7.34), (-21.74,8.9), (-28.86,1.53), (-30.11,.21), (-26.99,-2.41)]
    link = [(-6.36,-.47), (-11.49,2.53), (-15.99,-3.04), (-10.86,-7.35), (-6.55,-1.54)]
    for ring, top in ((west, 53), (strip, 40.3), (link, 50.9)):
        m.prism(ring, 0, 32.5, brown, cap=False)
        m.prism(ring, 32.5, top, stucco, cap=deck)
    cedar.panel(cedar.length/2, 0, cedar.length, BASE, ashlar("b7a48d"), .04)

    # Four pairs of sash windows on each street, over a two-storey stone base.
    for wall in (front, cedar):
        p = wall.length/4
        for b in range(4):
            s = (b+.5)*p
            wall.panel(s, .3, p*.72, 4.15, dark, .08)
            if b != 1:
                wall.panel(s-.55, .7, p*.42, 2.4, window("4b4945"), .12)
            wall.panel(s, 3.4, p*.72, .75, bronze, .13)
            wall.panel(s, 5.35, p*.6, 2.45, room_window("4b5964", *wall.pt(s, 5.35)), .09)
            if m.detail:
                for k in (-1, 0, 1):
                    wall.panel(s+k*p*.2, 5.35, .12, 2.45, bronze, .13)
            for f in range(6):
                z = 9.95+f*3.72
                for side in (-.82, .82):
                    pane(m, wall, s+side, z, 1.35, 2.05, .07, False)
                    if m.detail:
                        wall.panel(s+side, z+.98, 1.35, .09, bronze, .1)
                if m.detail:
                    wall.box(s, z-.19, 3.25, .2, .17, trim, .08)
        wall.box(wall.length/2, 8.62, wall.length, .42, .38, trim, .12)
        wall.box(wall.length/2, 27.5, wall.length, .3, .28, trim, .08)
        wall.box(wall.length/2, 31.45, wall.length, .95, .62, trim, .34)
        if m.detail:
            for j in range(28):
                wall.box((j+.5)*wall.length/28, 31.05, .24, .55, .4, trim, .2)
            for j in range(24):
                for s in (.45, wall.length-.45):
                    if j % 2:
                        wall.panel(s, 9.1+j*.92, .85, .8, "917f6e", .07)
    parapet(m, [front], 32.5, .7, trim)
    parapet(m, [party], 32.5, .7, stucco)

    # The later upper floors on Cedar Street are plain, pale and punched.
    upper = m.wall(west[5], west[0])
    levels = [33.45+3.3*i for i in range(6)]
    punched(m, upper, [upper.length*(k+.5)/4 for k in range(4)], levels, 2.2, 1.85)
    back = m.wall(west[4], west[5])
    punched(m, back, [back.length*(k+.5)/3 for k in range(3)], levels[3:], 2.2, 1.85)
    court = m.wall(west[3], west[4])
    punched(m, court, [court.length*(k+.5)/3 for k in range(3)], levels, 1.7, 1.85)
    for wall in m.walls(west):
        parapet(m, [wall], 53, .6, "dddad1")

    # Atrium skylight and plant on the lower roof.
    m.prism([(7.23,10.66), (1.95,14.53), (-3.05,7.78), (2.23,3.91)], 32.5, 39.1, stucco, cap=deck)
    m.prism([(-15,5.7), (-7.2,1.3), (-4.6,5.1), (-12.3,10)], 32.5, 33.3, metal("9ea4a4"),
            cap=False)
    eaves = [(-15,5.7), (-7.2,1.3), (-4.6,5.1), (-12.3,10)]
    ridge = [(-11.6,6.7), (-7.7,4.2)]
    pale = glass("6e8795")
    m.quad(*[(*p, 33.3) for p in eaves[:2]], (*ridge[1],35.2), (*ridge[0],35.2), pale)
    m.quad(*[(*p, 33.3) for p in eaves[2:]], (*ridge[0],35.2), (*ridge[1],35.2), pale)
    m.tri((*eaves[1],33.3), (*eaves[2],33.3), (*ridge[1],35.2), pale)
    m.tri((*eaves[3],33.3), (*eaves[0],33.3), (*ridge[0],35.2), pale)
    if m.detail:
        frame = metal("c3c8c6")
        for p, q in ((0,0), (1,1), (2,1), (3,0)):
            m.beam((*eaves[p],33.36), (*ridge[q],35.26), .07, frame, 4)
        m.beam((*ridge[0],35.26), (*ridge[1],35.26), .08, frame, 4)
    m.box(-12.9, 13.1, 32.5, 3.4, 2.4, 1.8, metal("aab0ae"), .95, bottom=False)
    m.box(2.6, 19.2, 32.5, 4.6, 2.2, 1.7, metal("979c9a"), -.77, bottom=False)
    if m.detail:
        for d in (-.8, .8):
            m.column(-12.9+d*cos(.95), 13.1+d*sin(.95), 34.3, .62, .2, metal("565c5e"), 10)


def entrance(m):
    """Navy residential canopy, with no sign on its blank edge."""
    wall = m.wall((28.14,-1.6), (10.26,15.65))
    s = wall.length*.875
    wall.box(s, 3.05, 3.6, 3.8, .75, "26365a", 1.95, "31446c")
    wall.panel(s, .3, 3, 2.7, window("a58a62"), .16)
    for k in (1, 3):
        root = wall.pt(wall.length*k/4, 9.3, .2)
        tip = wall.pt(wall.length*k/4, 15.1, 4.1)
        m.beam(root, tip, .07, metal("d3d2ca"), 4)


def build(m):
    tower(m)
    rooftop(m)
    wings(m)
    entrance(m)
