"""Dark glass office shaft with pale piers, above a broad retail podium."""
from art import ashlar, glass, metal, room_window, warm, window

PLACE = dict(name="22 Cortlandt Street", at=[-74.0105055, 40.7104760], angle=-30.8,
             group="tower", detail=70, view=[0, 0, 82, 17.6, 52, 336],
             anchor=[0, 0, 143], replace=[[0, 0, 5, 5]])

# NYC footprint, turned to the block. Straight-line survey points are dropped.
PODIUM = [(-17.19, -32.87), (18.05, -32.87), (18.05, 31.92), (-19.45, 31.92),
          (-19.47, 8.41), (-17.2, 8.41)]
# Setbacks and elevations from the city roof survey.
SHAFT = [(-17.2, -19.7), (18.05, -19.7), (18.05, 19.25), (-17.2, 19.25)]
WELL = [(-13.8, -14.3), (-10.8, -17), (17.4, -17), (17.4, 7.4), (10.25, 7.4),
        (10.25, 13.7), (7.9, 16.2), (-10.2, 16.2), (-13.8, 13.1)]
DECK, RIM = 26.2, 140.4
FLOOR, FLOORS = 3.78, 28

STONE = "c1b5a3"
PANELS = ashlar("bfb3a1")
PAINTED = "77808c"
SMOKE = glass("303d49")
SPANDREL = glass("232d36")
BRONZE = metal("383532")
LOUVER = metal("24272a")
ROOF = "b9b3a7"
STEEL = metal("d5d3ca")


def rooms(m, wall, start, width, floors, z0, pitch, seen=lambda x, y, z: True):
    """Draw only occupied half bays. The smoked wall supplies the rest."""
    for floor in range(floors):
        z = z0 + floor*pitch
        for half in (.25, .75):
            s = start + half*width
            pos = wall.pt(s, z)
            if not seen(*pos):
                continue
            paint = room_window("3b444b", *pos)
            if paint == window("3b444b"):
                wall.panel(s, z+.85, width*.5-.22, pitch-1.35, paint, .09)


def glazed_bay(m, wall, start, width, z, top, pitch):
    if not m.detail:
        return
    for i in range(1, 4):
        wall.panel(start+i*width/4, z, .16, top-z, BRONZE, .22)
    for s in (start+.08, start+width-.08):
        wall.panel(s, z, .16, top-z, BRONZE, .22)


def shaft(m):
    m.prism(SHAFT, DECK-.2, RIM-.7, SMOKE, cap=False)
    for side, wall in enumerate(m.walls(SHAFT)):
        end, pier = 1.5, 1.15
        bay = (wall.length-2*end-4*pier)/5
        # North half of the east wall is behind the 2021 tower next door (BIN 1090952).
        def seen(x, y, z, side=side):
            return side != 1 or y < 4 or z > 123
        for i in range(5):
            start = end+i*(bay+pier)
            wall.panel(start+bay/2, DECK+FLOORS*FLOOR, bay, 7.5, LOUVER, .12)
            rooms(m, wall, start, bay, FLOORS, DECK, FLOOR, seen)
            glazed_bay(m, wall, start, bay, DECK, RIM-.7, FLOOR)
            if i < 4:
                wall.box(start+bay+pier/2, DECK, pier, .7, RIM-.7-DECK, STONE, .05, top=False)
        for s in (end/2, wall.length-end/2):
            wall.panel(s, DECK, end, RIM-.7-DECK, STONE, .3)
        if m.detail:
            for floor in range(1, FLOORS+1):
                wall.panel(wall.length/2, DECK+floor*FLOOR-.45, wall.length-.4, 1.15,
                           SPANDREL, .06)
    # Close the stone corners flush with the panels above.
    for x, y in SHAFT:
        m.box(x-.3*(1 if x > 0 else -1), y-.3*(1 if y > 0 else -1), DECK,
              1.2, 1.2, RIM-.7-DECK, STONE, top=False, bottom=False)
    lip = [(-17.5, -20), (18.35, -20), (18.35, 19.55), (-17.5, 19.55)]
    m.prism(lip, RIM-.7, RIM, STONE, cap=False)
    m.cap(lip, RIM, "b8ad98", holes=[WELL])
    m.sides(WELL[::-1], 130.2, WELL[::-1], RIM, "8e8779")
    m.cap(WELL, 130.2, "56544f")


def cooling(m, x, y, z, top, width, depth):
    m.box(x, y, z, width, depth, top-z, metal("bbb9ae"), bottom=False)
    for i in range(8):
        a = x+(i-3.5)*width/8
        m.column(a, y-depth*.18, top, .58, .18, metal("767c7d"), 10 if m.detail else 6,
                 cap="30383b")
        if m.detail:
            m.box(a, y+depth*.3, top, .9, .25, .16, STEEL, bottom=False)


def roof(m):
    # Main roof lies below the broad rim. Plant sits in the open south well.
    slab = [(-13.75, -3.9), (13.4, -3.9), (13.4, 7.35), (10.2, 7.35),
            (10.2, 13.65), (7.85, 16.15), (-10.15, 16.15), (-13.75, 13.05)]
    m.prism(slab, 130.2, 137, "77736a", ROOF)
    cooling(m, -6, -8, 130.2, 137.4, 14.6, 4.6)
    cooling(m, 4.2, -14, 130.2, 139.9, 14.6, 4.4)
    m.column(1.7, 1.2, 137, 2, 2.6, "a88463", 16 if m.detail else 10, cap="b39372")
    m.dome(10.7, .2, 137, .85, 1.25, "e4e2da", 12 if m.detail else 6, 4 if m.detail else 2)
    # White screen framing left open on the east side.
    a, b = (11.6, -16.6, 139.7), (15.3, 7.1, 139.7)
    r, n = .17, 4
    m.beam(a, b, r, STEEL, n)
    for p, q in (((17.2, -11), (12.5, -11)), ((17.2, -5), (13.4, -5)),
                 ((17.2, 1), (14.3, 1)), ((17.2, -11), (13.4, -5)),
                 ((17.2, -5), (14.3, 1)), ((17.2, 1), (15.3, 7.1))):
        m.beam((*p, 139.7), (*q, 139.7), r, STEEL, n)
    m.box(14.2, 10.3, RIM, 6.4, 4.8, .12, "5e605f", bottom=False)


def podium(m):
    m.prism(PODIUM, -1.5, DECK, PANELS, ROOF)
    walls = m.walls(PODIUM)
    south, north = walls[0], walls[2]
    south.panel(south.length/2, -1.5, south.length, DECK+1.5, PAINTED, .08)
    for wall, lead in ((south, 2.1), (north, 1.6)):
        # Broad piers separate the five large windows above the shop fascia.
        pier = 1.5
        bay = (wall.length-2*lead-4*pier)/5
        for i in range(5):
            start = lead+i*(bay+pier)
            wall.panel(start+bay/2, 9.4, bay, 15.3, SMOKE, .16)
            for floor in range(4):
                for half in (.25, .75):
                    s, z = start+half*bay, 9.7+floor*3.78
                    paint = room_window("3b444b", *wall.pt(s, z))
                    if paint == window("3b444b"):
                        wall.panel(s, z+.35, bay*.5-.25, 2.5, paint, .2)
            if m.detail:
                for j in range(5):
                    wall.box(start+.1+j*(bay-.2)/4, 9.4, .2, .25, 15.3, BRONZE, .28)
                for j in range(5):
                    wall.panel(start+bay/2, 9.4+j*3.78, bay, .16, BRONZE, .25)
        # Shops, fascia and shallow canopy, with every sign panel left blank.
        wall.panel(wall.length/2, -.3, wall.length-1.4, 5.5, metal("292a2c"), .14)
        for i in range(6):
            w = (wall.length-3)/6
            s = 1.5+(i+.5)*w
            wall.panel(s, .25, w-.8, 3.35, warm("806f55") if i in (1, 4) else SMOKE, .2)
            if m.detail:
                wall.panel(s, .25, .1, 3.35, BRONZE, .26)
        wall.box(wall.length/2, 4.15, wall.length-2, 1, .45, metal("303134"), .55)
    # Office entrance at the east end of Cortlandt Street.
    south.box(32.2, 0, 4.4, .5, 7.4, metal("24272b"), .3)
    south.panel(32.2, .2, 3.2, 3.6, warm("a2885e"), .6)
    south.panel(32.2, 5, 3.2, 1.9, metal("a3a190"), .6)
    m.edge(PODIUM, DECK+.25, .25, STONE, 4)
    # Low plant and antennas on the terraces.
    m.box(-.5, -22.9, DECK, 9.9, 6, 4, metal("99958a"), bottom=False)
    if m.detail:
        for j, y in enumerate((-30.9, -28.6, -25.8, -23.6)):
            m.box(-16.75, y, DECK+.2, .35, .3, 1.9+.3*(j % 2), "d9d8d1")
        for x in (-12, 10.5):
            m.box(x, -26.5, DECK, 2.6, 3.2, 1.6, metal("a7a69f"), bottom=False)
            m.box(x, 26, DECK, 3.2, 2.4, 1.5, metal("a7a69f"), bottom=False)


def build(m):
    podium(m)
    shaft(m)
    roof(m)
