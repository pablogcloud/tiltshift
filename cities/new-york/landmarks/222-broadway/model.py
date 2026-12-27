"""222 Broadway, the former Western Electric Building, during its housing conversion.

Local +X runs southeast along Fulton Street and +Y toward Ann Street.
"""
from art import glass, metal, rectangle, room_window, water, window

PLACE = dict(name="222 Broadway", at=[-74.0083998, 40.7108708], angle=-33.72,
             group="tower", view=[-4, 0, 62, 17.95, 50, 116], detail=85,
             anchor=[-6, 0, 131], replace=[[0, 0, 8, 8]])

PIER = "d8cabd"
SPANDREL = "ab9d92"
COPING = "c3b7ab"
DECK = "b3aca3"
PARTY = "b9aca0"
SILVER = "a3a2a8"
SEAM = "86858d"
FRAME = "cbc7c0"
BRONZE = metal("4a4540")
PANE = "414c58"
# Spandrels and dark panes seen together from a distance.
BLEND = glass("827b76")

BASE = 9.6
STOREY = 3.66
UPPER = 61.9
FLOORS = [BASE+STOREY*i for i in range(13)] + [UPPER+STOREY*i for i in range(16)]

FOOT = [(-36.1, 13.3), (-36.1, -20.1), (35.6, -20.1), (37.8, 18), (29.7, 18.4),
        (-3, 19.9), (-3, 22.1), (-25.5, 22.1), (-25.5, 20.3), (-32.6, 20.3), (-32.6, 13.3)]


def grid(m, a, b, z0, z1, module=2.04):
    """Closely spaced brick piers with one window per bay on every storey."""
    wall = m.wall(a, b)
    n = max(1, round(wall.length/module))
    step = wall.length/n
    wide = step*.62
    levels = [z for z in FLOORS if z >= z0-.7 and z+3 <= z1]
    for j in range(n):
        s = (j+.5)*step
        wall.panel(s, z0, wide, z1-.75-z0, SPANDREL if m.detail else BLEND, .04)
        for z in levels:
            # Each choice depends on the room, never on the level of detail.
            tint = room_window(PANE, *wall.pt(s, z+.95))
            if m.detail or tint.kind == window(PANE).kind:
                wall.panel(s, z+.95, wide, 1.95, tint, .12)
    if m.detail:
        w = (step-wide)*.62
        for j in range(n+1):
            s = min(max(j*step, w/2), wall.length-w/2)
            left, right, out = s-w/2, s+w/2, .34
            top = z1-.1
            m.quad(wall.pt(left, z0, out), wall.pt(right, z0, out),
                   wall.pt(right, top, out), wall.pt(left, top, out), PIER)
            m.quad(wall.pt(left, z0), wall.pt(left, z0, out),
                   wall.pt(left, top, out), wall.pt(left, top), PIER)
            m.quad(wall.pt(right, z0, out), wall.pt(right, z0),
                   wall.pt(right, top), wall.pt(right, top, out), PIER)


def ribbon(m, a, b, z, h, module=2.04):
    """A glazed storey, divided into rooms."""
    wall = m.wall(a, b)
    n = max(1, round(wall.length/module))
    step = wall.length/n
    if not m.detail:
        wall.panel(wall.length/2, z, wall.length, h, glass(PANE), .05)
    for j in range(n):
        s = (j+.5)*step
        tint = room_window(PANE, *wall.pt(s, z))
        if m.detail or tint.kind == window(PANE).kind:
            wall.panel(s, z, step*.92, h, tint, .12)


def coping(m, a, b, z):
    wall = m.wall(a, b)
    wall.box(wall.length/2, z-.3, wall.length+.5, .75, 1.05, COPING, -.05)


def ribs(m, a, b, z0, z1, module=1.02):
    """Standing metal fins on the mechanical enclosure."""
    wall = m.wall(a, b)
    n = round(wall.length/(module if m.detail else 3.1))
    for j in range(n):
        wall.panel((j+.5)*wall.length/n, z0, wall.length/n*.34, z1-z0-.4, SEAM, .06)


def base(m):
    m.prism(FOOT, 0, BASE, glass("36414b"), cap=False)
    street = [(0, 6), (1, 12), (4, 6), (6, 4), (9, 1), (10, 1)]
    walls = m.walls(FOOT)
    for k, bays in street:
        wall = walls[k]
        step = wall.length/bays
        wall.box(wall.length/2, 8.75, wall.length, .55, .85, FRAME)
        wall.box(wall.length/2, 4.55, wall.length, .3, .8, BRONZE)
        for j in range(bays+1):
            s = min(max(j*step, .4), wall.length-.4)
            wall.box(s, 0, .8, .6, 8.75, FRAME, top=False)
        for j in range(bays):
            # A few occupied shop bays, with dark glass between them.
            if (j*5+k*3) % 7 < 2:
                wall.panel((j+.5)*step, .5, step*.62, 3.4, window("6a6257"), .1)
            if m.detail:
                for t in (.33, .67):
                    wall.panel((j+t)*step, .3, .12, 8.4, BRONZE, .16)
                wall.panel((j+.5)*step, .02, step-.8, .4, BRONZE, .14)
    # Party wall beside the neighbor to the southeast.
    walls[2].panel(walls[2].length/2, 0, walls[2].length, BASE, PARTY, .03)
    # Entrance canopy near the middle of Fulton Street.
    m.box(-3, -21.5, 5.1, 10, 2.7, .35, FRAME)
    m.box(-3, -20.45, .1, 6.4, .5, 4.2, window("8a7860"))


def masses(m):
    """Nested volumes from the surveyed roof levels, bottom to top."""
    m.prism(FOOT, BASE, 35.3, PIER, cap=DECK)
    north = [(-3, 19.9), (-3, 22.1), (-25.5, 22.1), (-25.5, 20.3), (-32.6, 20.3), (-32.6, 13.3)]
    west = [(-36.1, 13.3), (-36.1, -20.1), (-6.3, -20.1)]
    m.prism(west+[(-6.3, -18.3), (35.7, -18.3), (37.8, 18), (29.7, 18.4)]+north,
            35.3, 42.8, PIER, cap=DECK)
    m.prism(west+[(-6.3, -15.4), (35.9, -15.4), (37.8, 18), (29.7, 18.4)]+north,
            42.8, 53.6, PIER, cap=DECK)
    m.prism(west+[(-6.3, -15.4), (35.9, -15.4), (37.6, 15.3), (.6, 15.3), (.6, 19.7)]+north,
            53.6, 57.6, PIER, cap=DECK)
    # Broadway shoulder and the stepped wing beside Fulton Street.
    m.prism([(-32.6, -16.2), (-6.3, -16.2), (-6.3, -10.4), (.6, -10.4), (.6, 19.7)]+north[:-1],
            57.6, 70, PIER, cap=DECK)
    for front, z0, z1 in ((-12.5, 57.6, 65.6), (-11.1, 65.6, 73.1),
                          (-9.1, 73.1, 79.5), (-7, 79.5, 89.2)):
        m.prism([(-6.3, front), (36.2, front), (37.3, 6.9), (-6.3, 6.9)], z0, z1, PIER, cap=DECK)
    m.prism([(-24.6, -10.4), (-5.1, -10.4), (-5.1, 9.3), (-3, 9.3), (-3, 13), (-24.6, 13)],
            70, 118.2, PIER, cap=DECK)


def facades(m):
    for a, b, z0, z1 in (
        # Fulton Street, one retreating plane after another.
        ((-36.1, -20.1), (-6.3, -20.1), BASE, 57.6),
        ((-6.3, -20.1), (35.6, -20.1), BASE, 35.3),
        ((-6.3, -18.3), (35.7, -18.3), 35.3, 42.8),
        ((-6.3, -15.4), (35.9, -15.4), 42.8, 57.6),
        ((-6.3, -12.5), (36.2, -12.5), UPPER, 65.6),
        ((-6.3, -11.1), (36.2, -11.1), 65.6, 73.1),
        ((-6.3, -9.1), (36.2, -9.1), 73.1, 79.5),
        ((9.6, -7), (36.2, -7), 79.5, 84.4),
        ((-32.6, -16.2), (-6.3, -16.2), UPPER, 70),
        ((-24.6, -10.4), (-5.1, -10.4), 70, 118.2),
        # Broadway.
        ((-36.1, 13.3), (-36.1, -20.1), BASE, 57.6),
        ((-32.6, 20.3), (-32.6, 13.3), BASE, 57.6),
        ((-32.6, 20.3), (-32.6, -16.2), UPPER, 70),
        ((-24.6, 13), (-24.6, -10.4), 70, 118.2),
        # Ann Street.
        ((-3, 22.1), (-25.5, 22.1), BASE, 70),
        ((-25.5, 20.3), (-32.6, 20.3), BASE, 70),
        ((29.7, 18.4), (-3, 19.9), BASE, 53.6),
        ((37.6, 15.3), (.6, 15.3), 53.6, 57.6),
        ((37.3, 6.9), (19, 6.9), UPPER, 84.4),
        ((-3, 13), (-24.6, 13), 70, 118.2),
    ):
        grid(m, a, b, z0, z1)
        coping(m, a, b, z1 if z1 != 84.4 else 89.2)
    # The continuous glazed storey under a thin projecting eave.
    for a, b in (((-32.6, -16.2), (-6.3, -16.2)), ((-32.6, 13.3), (-32.6, -16.2)),
                 ((-6.3, -12.5), (36.2, -12.5))):
        ribbon(m, a, b, 58.5, 2.6)
        wall = m.wall(a, b)
        wall.box(wall.length/2, 61.25, wall.length+2.4, 2.4, .5, FRAME, .1)
    ribbon(m, (9.6, -7), (36.2, -7), 85, 3)
    ribbon(m, (37.3, 6.9), (19, 6.9), 85, 3)


def crown(m):
    # Added rooms between the shaft and the lower wing.
    infill = [(-5.1, -7), (9.6, -7), (9.6, -1.5), (-5.1, -1.5)]
    m.prism(infill, 79.5, 114.6, SILVER, cap=DECK)
    for z in FLOORS:
        if 80 < z < 112:
            ribbon(m, infill[0], infill[1], z+.95, 1.9, 1.84)
    # Tall ribbed enclosure around the mechanical plant.
    m.prism([(-5.1, -1.5), (19, -1.5), (19, 9.3), (-5.1, 9.3)], 57.6, 123.2, SILVER, cap=False)
    screen = rectangle(2.5, 3.9, 33, 10.8)
    inner = rectangle(2.5, 3.9, 32.2, 10)
    m.prism(screen, 123.2, 131, SILVER, cap=False, bottom=True)
    m.cap(screen, 131, SILVER, [inner[::-1]])
    m.cap(inner, 128.8, BRONZE)
    m.sides(inner[::-1], 128.8, inner[::-1], 131, SEAM)
    ribs(m, (9.6, -1.5), (19, -1.5), 89.2, 131)
    ribs(m, (-5.1, -1.5), (9.6, -1.5), 114.6, 123.6)
    ribs(m, (-14, -1.5), (9.6, -1.5), 123.2, 131)
    ribs(m, (19, -1.5), (19, 9.3), 89.2, 131)
    ribs(m, (19, 9.3), (-3, 9.3), 57.6, 131)
    ribs(m, (-3, 9.3), (-14, 9.3), 123.2, 131)
    ribs(m, (-14, 9.3), (-14, -1.5), 123.2, 131)
    for x in (-6, 1.5, 9):
        m.box(x, 3.9, 128.8, 5.6, 5.6, 1, SEAM, bottom=False)
        m.column(x, 3.9, 129.8, 2.3, .5, FRAME, 14 if m.detail else 8, cap=BRONZE)

    # New top storey and the west-facing pool deck.
    m.box(-9.3, 3.9, 118.2, 8.4, 9.8, 5, glass("697680"), top=False, bottom=False)
    for a, b in (((-13.5, 8.8), (-13.5, -1)), ((-13.5, -1), (-5.1, -1))):
        ribbon(m, a, b, 118.5, 4.3)
    m.box(-19.2, 1.5, 118.2, 4.2, 11.4, .28, "d8d2c8", bottom=False)
    m.box(-19.2, 1.5, 118.48, 3.4, 10.6, .05, water("5fa9b8"), bottom=False)

    # Lower rooftop rooms recorded in the survey, plus the wing's stair and tank room.
    m.box(31.7, 12.7, 57.6, 9.2, 3, 3.9, PARTY, bottom=False)
    m.box(8.4, 12.5, 57.6, 8.7, 3.3, 4.1, PARTY, bottom=False)
    m.box(29.5, .8, 89.2, 9.5, 6.4, 5.2, PIER, top=DECK, bottom=False)
    m.box(30, .8, 94.4, 5.2, 4.2, 2.8, SILVER, bottom=False)
    if m.detail:
        # Glass guards around the two principal decks.
        for a, b, z in (((-24.3, 12.7), (-24.3, -10.1), 118.95), ((-24.3, -10.1), (-5.4, -10.1), 118.95),
                        ((-32.3, 20), (-32.3, -15.9), 70.75), ((-32.3, -15.9), (-6.6, -15.9), 70.75)):
            wall = m.wall(a, b)
            wall.box(wall.length/2, z+.42, wall.length, .07, .07, FRAME)
            n = round(wall.length/2.6)
            for j in range(n+1):
                wall.box(j*wall.length/n, z, .06, .06, .42, FRAME)


def build(m):
    base(m)
    masses(m)
    facades(m)
    crown(m)
