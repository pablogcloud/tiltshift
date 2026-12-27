"""110 Wall Street. Two broad setbacks lead to a metal-ribbed 1960s tower."""
from art import (glass, metal, brick, ashlar, pavers, warm, room_window,
                 along, edges)

PLACE = dict(name="110 Wall Street", at=[-74.0063334, 40.7049284], angle=0,
             group="building", detail=60, view=[-4, -4, 60, 17.98, 46, 80],
             anchor=[0, 0, 108], replace=[[0, 0, 8, 8]])

# Counterclockwise from the east corner. Front Street, then Wall Street,
# then the irregular party line shared with the taller block to the southeast.
PARTY = [(12.33, -11.43), (11.4, -10.62), (14.39, -7.2), (13.86, -6.75)]
BASE = [(29.35, 9.67), (5.63, 26.77), (4.07, 25.37), (-29.73, -5.3),
        (-2.46, -28.36)] + PARTY
MIDDLE = [(25.9, 8.1), (13.9, 17.8), (13.3, 17.2), (9.6, 20.9), (-21, -5.7),
          (.69, -24.75)] + PARTY[:3] + [(13.6, -5)]
TOWER = [(25.9, 8.1), (13.9, 17.8), (-12.3, -5.9), (4.64, -20.21)] + PARTY[:3] + [(13.6, -5)]
WELL = [(7.4, 11.4), (-11.7, -5.9), (4.35, -19.44), (7, -16.5), (-1, -6), (12.3, 6.4)]

STOREY = 3.55
FIRST, LOW, MID, OFFICES, LOUVER, TOP = 6.1, 23.9, 41.6, 98.4, 101.9, 107.9
PANE = "5f7889"
spandrel = "b7bab6"
rib = "dadcd8"
granite = metal("25282b")
party = brick("a9a59c")
roof = "85837e"


def bays(wall):
    return max(1, round(wall.length/1.8))


def rooms(m, wall, lo, count):
    """Two bays share one room and therefore one light, near and far."""
    n = bays(wall)
    pitch = wall.length/n
    for floor in range(count):
        z = lo+floor*STOREY+.95
        paints = [room_window(PANE, *wall.pt((j//2*2+1)*pitch, z)) for j in range(n)]
        if m.detail:
            for j, paint in enumerate(paints):
                wall.panel((j+.5)*pitch, z, pitch-.2, 2.1, paint)
                wall.panel((j+.5)*pitch, z+.62, pitch-.2, .1, rib, .07)
            continue
        start = 0
        for j in range(1, n+1):
            if j == n or paints[j] != paints[start]:
                wall.panel((start+j)*pitch/2, z, (j-start)*pitch-.1, 2.1, paints[start])
                start = j


def ribs(m, wall, lo, hi):
    n = bays(wall)
    for j in range(n+1):
        s = min(max(j*wall.length/n, .1), wall.length-.1)
        if m.detail:
            wall.box(s, lo, .17, .3, hi-lo, rib, out=.13)
        else:
            wall.panel(s, lo, .2, hi-lo, rib, .16)


def parapet(m, wall, z, h=1.1):
    wall.box(wall.length/2, z, wall.length, .32, h, spandrel, out=-.17, top=rib)


def arcade(m):
    # The lobby stands behind an open L-shaped walk with black stone piers.
    north = along(BASE[1], BASE[0], 4.4/29.24)
    corner = (-23.55, -5.37)
    south = along(BASE[4], BASE[5], 4.3/22.48)
    lobby = [BASE[0], north, corner, south] + PARTY
    walk = [north, BASE[1], BASE[2], BASE[3], BASE[4], south, corner]
    for i, (a, b) in enumerate(edges(lobby)):
        wall = m.wall(a, b)
        shop = i in (1, 2)
        wall.panel(wall.length/2, -.6, wall.length, 5.9, glass("37474f") if shop else party, 0)
        if not shop:
            continue
        n = round(wall.length/3.4)
        pitch = wall.length/n
        for j in range(n):
            # A few lit lobby bays, with dark retail glass between them.
            if (j*5+i*2) % 7 < 2:
                wall.panel((j+.5)*pitch, .35, pitch-.3, 3.7, warm("a98560"), .05)
            if m.detail:
                wall.box(j*pitch+.05, -.3, .13, .18, 5.3, rib, out=.08)
        if m.detail:
            wall.box(wall.length/2, 4.15, wall.length, .16, .14, rib, out=.09)
            for t in (.2, .5, .8):
                m.light(*wall.pt(wall.length*t, 4.6, 2), 5, "ffd5a0", False)
    m.cap(walk[::-1], 5.05, "a9a8a2")
    with m.drape():
        m.cap(walk[::-1] if area(walk) < 0 else walk, .2, pavers("a5a39c"))
    for edge, spans in ((2, 7), (3, 5)):
        wall = m.wall(BASE[edge], BASE[edge+1])
        for j in range(spans+1):
            s = min(max(j*wall.length/spans, .85), wall.length-.85)
            wall.box(s, -.6, 1.6, 1.25, 5.64, granite, out=-.595)
    for i in (1, 2, 3):
        wall = m.wall(BASE[i], BASE[i+1])
        wall.panel(wall.length/2, 4.93, wall.length, FIRST-4.93, granite, 0)
        if m.detail and i > 1:
            wall.box(wall.length/2, FIRST-.13, wall.length, .3, .16, rib, out=.1)


def area(ring):
    return sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))/2


def crown(m):
    m.cap(TOWER, TOP-.2, roof, [WELL])
    m.cap(WELL, 104.1, "716f6b")
    m.sides(WELL[::-1], 104.1, WELL[::-1], TOP-.2, "77797a")
    for a, b in edges(TOWER):
        wall = m.wall(a, b)
        wall.box(wall.length/2, TOP-.2, wall.length, .3, .2, rib, out=-.15)

    # Local axes run along Front Street and Wall Street from the west corner.
    front, side = m.wall(TOWER[2], TOWER[1]), m.wall(TOWER[2], TOWER[3])

    def at(a, b):
        return (TOWER[2][0]+a*front.cs+b*side.cs, TOWER[2][1]+a*front.sn+b*side.sn)

    sections = 16 if m.detail else 8
    for a in (4.4, 10):
        x, y = at(a, 3.7)
        m.column(x, y, 104.1, 2.5, 3.2, "a8a59d", sections, cap=False)
        m.column(x, y, 107.3, 2.65, .8, "bcbfbc", sections, upper=.15)
    m.box(*at(19, 3.3), 104.1, 9.4, 2.9, 3.4, "d9cfb7", front.angle, bottom=False)
    m.box(*at(2.4, 19), 104.1, 2.4, 1.8, 2.2, metal("bfc3c1"), front.angle, bottom=False)
    m.box(*at(17, 11), TOP-.2, 3.4, 2.6, .55, metal("6f7473"), front.angle, bottom=False)
    # Timber-colored cooling plant deck and its two broad fans.
    deck = [at(27, .7), at(27, 13), at(34.2, 13), at(34.2, .7)]
    m.cap(deck, TOP-.12, "8d6a50")
    for b in (3.9, 9.6):
        x, y = at(30.6, b)
        m.column(x, y, TOP-.12, 2.3, .75, metal("a9b2b3"), sections, cap="343b3e")
        if m.detail:
            for k in range(3):
                m.box(x, y, TOP+.64, 4.1, .34, .05, metal("a9b9bd"), k*1.0472, bottom=False)
            m.column(x, y, TOP+.64, .45, .14, rib, 8)
    if m.detail:
        # Pipe runs and the ladder platform in the sunken yard.
        for d in (.9, 1.3):
            m.beam((*at(1.4, 7+d), 104.6), (*at(1.4, 17), 104.6), .11, metal("9ca3a2"), 5)
        m.box(*at(13.1, 3.4), 104.1, 1.2, 2, 1.5, metal("747b7b"), front.angle, bottom=False)


def build(m):
    arcade(m)
    # Tier, bottom, roof deck, rows, first row, glazed edges and parapet edges.
    for ring, lo, hi, n, start, glazed, rails in [
            (BASE, FIRST, LOW, 5, FIRST, (2, 3), (0, 1, 2, 3)),
            (MIDDLE, LOW, MID, 5, LOW, (3, 4), (2, 3, 4)),
            (TOWER, MID, OFFICES, 16, MID, (0, 1, 2), ())]:
        for i, (a, b) in enumerate(edges(ring)):
            wall = m.wall(a, b)
            face = i in glazed
            bottom = 5.05 if ring is BASE and i > 3 else lo
            wall.panel(wall.length/2, bottom, wall.length, hi-bottom,
                       spandrel if face else party, 0)
            if face:
                rooms(m, wall, start, n)
                ribs(m, wall, lo, TOP if ring is TOWER else hi+1.1)
            if i in rails:
                parapet(m, wall, hi)
        if ring is not TOWER:
            m.cap(ring, hi, pavers("aaa496"))

    for i, (a, b) in enumerate(edges(TOWER)):
        wall = m.wall(a, b)
        face = i < 3
        wall.panel(wall.length/2, OFFICES, wall.length, LOUVER-OFFICES,
                   "54595c" if face else party, 0)
        wall.panel(wall.length/2, LOUVER, wall.length, TOP-LOUVER,
                   spandrel if face else party, 0)
        if face and m.detail:
            for k in range(1, 6):
                wall.panel(wall.length/2, OFFICES+k*.58, wall.length, .1, "767c7e", .04)
        # Small rear windows above the neighboring roofs.
        if i in (3, 7):
            for floor in range(16):
                for t in (.3, .7):
                    s, z = wall.length*t, MID+floor*STOREY+.95
                    wall.panel(s, z, 1.5, 1.7, room_window(PANE, *wall.pt(s, z)), .05)
    crown(m)

    if m.detail:
        # Planters and tables on the lower Wall Street terrace.
        wall = m.wall(BASE[3], BASE[4])
        for j in range(6):
            wall.box(5+j*4.9, LOW, 3.4, .75, .75, ashlar("8a8279"), out=-1.1, top="65794d")
        for j in range(5):
            m.column(*wall.xy(7.4+j*4.9, -3.1), LOW, .55, .72, "c9bda5", 8)
