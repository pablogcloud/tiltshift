"""Crowne Plaza Monterrey. The high roof is centred just southwest of origin."""
from art import ashlar, glass, lit, metal, room_window, warm, washed

PLACE = dict(
    name="Crowne Plaza Monterrey", at=[-100.3141719, 25.6648675], angle=-12,
    group="building", view=[0, 3, 28, 18.22, 63, 332], detail=145,
    replace=[[(-26, -34), (27, -34), (27, 45), (-26, 45)]],
    clear=[[(-27, -34.8), (28, -34.8), (28, 46), (-27, 46)]],
    anchor=[-1, -1, 63],
)
SAND = ashlar("d7baa0")
RIB = ashlar("e4c9ae")
SHADOW = "805d49"
CAP = "b8aba0"
TRIM = metal("80634f")
BLUE = glass("334856")
BEACON = lit("fb6051")


def podium(m):
    m.box(.5, 5.5, 0, 53, 79, 14, SAND, top=CAP, bottom=False)
    south = m.wall((-26, -34), (27, -34))
    east = m.wall((27, -34), (27, 45))
    west = m.wall((-26, 45), (-26, -34))
    north = m.wall((27, 45), (-26, 45))
    for wall in (south, west, north):
        if not m.detail:
            wall.panel(wall.length / 2, 6.5, 26.7, 6.2, "91776d", .08)
        for row in range(2 if m.detail else 0):
            for j in range(22):
                s = wall.length / 2 + (j - 10.5) * 1.23
                wall.panel(s, 6.5 + row * 3.52, .54, 2.78, BLUE, .08)
        wall.box(wall.length / 2, 13.7, wall.length, .45, .55, RIB, .02)
        if m.detail:
            for j in range(1, int(wall.length / 3)):
                wall.panel(j * 3, .3, .06, 5.9, "b5967e", .05)
    # Tall hall on Carranza and shaded drop-off.
    east.panel(33, .2, 47, 12.25, BLUE, .08)
    for j in range(15):
        s = 11.3 + j * 3.1
        east.panel(s, 7, 2.92, 5.3, warm("866454") if j % 4 == 0 else glass("5c5a50"), .14)
        if m.detail:
            east.box(s - 1.52, 0, .13, .28, 12.5, TRIM, .14)
    for z in (3.9, 6.8, 12.4):
        east.box(33, z, 47, .37, .22, TRIM, .18)
    east.box(33, 4.6, 19, 3.85, .47, RIB, 1.84)
    for j in (25, 33, 41):
        east.box(j, 0, .43, .43, 4.6, TRIM, 3.45)
        east.panel(j, .2, 3.6, 3.6, warm("926d4f"), .18)
    # Narrow north roof behind the room tower, with screened service plant.
    north.box(26.5, 14, 52.7, .34, .72, RIB)
    for j in range(3):
        m.box(-18 + 4 * j, 35, 14, 3.4, 6, .65, TRIM, top="9c9083")
        if m.detail:
            for y in (33.8, 36.2):
                m.column(-18 + 4 * j, y, 14.65, .98, .14, "625f59", 10)


def rooms(m):
    # Four projecting room wings, each separated by a recessed corner.
    ring = [(-16, -24), (14, -24), (14, -16), (22, -16),
            (22, 14), (14, 14), (14, 22), (-16, 22),
            (-16, 14), (-24, 14), (-24, -16), (-16, -16)]
    m.prism(ring, 14, 61.6, SAND, cap=CAP)
    for i, wall in enumerate(m.walls(ring)):
        if i % 3 != 0:
            if i % 3 == 1:
                wall.panel(6.9, 14, 1.03, 42.7, BLUE, .08)
                wall.panel(3.15, 14.2, 5.6, 43, washed("d3b79b"), .08)
            continue
        wall.panel(15, 14, 28, 43.35, SHADOW, .08)
        for j in range(8):
            s = 2.75 + 3.5 * j
            wall.panel(s, 14, 1.62, 43.3, BLUE, .15)
            for floor in range(13):
                sill = 14.42 + floor * 3.32
                pane = room_window("3c505d", *wall.pt(s, sill))
                # At distance the continuous slot already supplies the unlit glass.
                if m.detail or pane != glass("3c505d"):
                    wall.panel(s, sill, 1.51, 2.58, pane, .22)
                if m.detail:
                    wall.panel(s, sill - .31, 1.58, .22, TRIM, .24)
        for j in range(9):
            s = 1 + 3.5 * j
            if not m.detail and i != 3:
                wall.panel(s, 14, 1.92, 43.4, RIB, .31)
                continue
            wall.box(s, 18.95, 1.92, .9, 38.42, RIB, .38)
            extent = 4.55 if i == 3 else 1.55
            wall.box(s, 14, 1.92, extent + .15, .35, RIB, extent * .5)
            # The fins kick outwards below the windows, furthest over the east hall.
            base = [wall.xy(s - .96), wall.xy(s - .96, extent),
                    wall.xy(s + .96, extent), wall.xy(s + .96)]
            upper = [wall.xy(s - .96), wall.xy(s - .96, .83),
                     wall.xy(s + .96, .83), wall.xy(s + .96)]
            m.prism(base, 14.3, 18.96, RIB, roof=upper)
            if j < 8:
                m.quad(wall.pt(s + .95, 14.3, extent), wall.pt(s + 2.55, 14.3, extent),
                       wall.pt(s + 2.55, 18.96, .83), wall.pt(s + .95, 18.96, .83), BLUE)
        wall.box(15, 57.36, 30, .92, 4.24, RIB, .38, top=CAP)
        for s in ((.5, 29.5) if m.detail else ()):
            m.column(*wall.xy(s), 61.6, .17, .52, BEACON, 6)
        if i == 0:
            # A compact luminous sign without lettering or a trademark.
            for k in range(10):
                wall.panel(7 + k * 1.82, 58.88, 1.12, 1.3, lit("efc9dc"), .95)


def build(m):
    podium(m)
    rooms(m)
    m.box(-1, -13.4, 61.6, 15.7, 7.5, 3.4, SAND, top="ada79b")
    m.box(-1, -2, 61.6, 16.5, 12, .45, TRIM, top=glass("779099"))
    if m.detail:
        for j in range(7):
            m.box(-8.8 + j * 2.6, -2, 62.05, .13, 12, .12, TRIM)
        for j in (-6, -2, 2):
            m.box(-1, j, 62.05, 16.5, .12, .1, TRIM)
        for x in (-6, 4):
            m.box(x, -13.4, 65, 2.5, 4.2, .22, TRIM)
