"""161 Water Street, formerly 175 Water. A glass capsule between two brick wings.

Local +X runs northeast along Water Street, +Y faces Water Street. The plan
repeats after half a turn, so one set of points supplies both wings.
"""
from art import along, brick, edges, glass, metal, room_window, scale, silvered

# Exposed glass bow at the John Street end, then the edge buried in the wing.
BOW = [(13.5, -13.43), (15.03, -13.5), (16.55, -13.34), (18.02, -12.93),
       (19.41, -12.29), (20.7, -11.42), (21.8, -10.36), (22.71, -9.16),
       (23.42, -7.8), (23.9, -6.35), (24.14, -4.84)]
BURIED = [(24.1, -1.94), (23.44, .95), (22.74, 2.78), (21.83, 4.46),
          (20, 6.81), (18.57, 8.12), (16.93, 9.2), (15.21, 10.1),
          (13.37, 10.77), (10.51, 11.26), (5.02, 11.4), (-7.8, 11.44),
          (-9.18, 12.35), (-10.71, 13.08), (-12.41, 13.4)]


def turn(ring):
    return [(-x, -y) for x, y in ring]


DRUM = BOW + BURIED + turn(BOW) + turn(BURIED)
# Street faces of the Water Street wing, from the John Street reentrant round.
FACES = [(24.14, -4.84), (27.94, -4.84), (27.94, 17.68), (-13.5, 17.68), (-13.5, 13.43)]
WING = FACES + BURIED[::-1]
OUTLINE = BOW + FACES[1:4] + turn(BOW) + turn(FACES[1:4])

PLACE = dict(name="161 Water Street", at=[-74.0051527, 40.7063750], angle=42.49,
             group="tower", detail=52, view=[0, 0, 60, 17.6, 58, -76],
             anchor=[0, 0, 124], replace=[OUTLINE])

BRICK = brick("80594e")
COPING = "94705f"
PANE = "4b6b7d"
SKY = "5e93b3"
ROOM = "86bbd6"  # Daylight match for occupied panes on the reflective bow.
FRAME = metal("2c3a43")
RIM = metal("c9d0d1")
SOFFIT = "4b3a35"
STEEL = metal("dde0dc")

SILL, STOREY, GLAZED = 12.2, 3.83, 1.85
FLOORS = 27
ROOF, PARAPET = 114.0, 114.9
DECK, CORE, TOP = 118.5, 123.3, 124.05
UNDER = 8.8


def bands(m, ring, base):
    """Alternating brick and glass strips. Each visible strip has one owner."""
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        mid, n = w.length/2, max(1, round(w.length/3))
        low = base
        for f in range(FLOORS):
            z = SILL+f*STOREY
            w.panel(mid, low, w.length, z-low, BRICK, 0)
            w.panel(mid, z, w.length, GLAZED, glass(PANE), 0)
            low = z+GLAZED
            for i in range(n):
                s = w.length*(i+.5)/n
                paint = room_window(PANE, *w.pt(s, z))
                if paint != glass(PANE):
                    w.panel(s, z+.1, w.length/n-.25, GLAZED-.2, paint, .05)
            if m.detail:
                for i in range(1, 2*n):
                    w.panel(w.length*i/(2*n), z, .1, GLAZED, FRAME, .08)
        w.panel(mid, low, w.length, PARAPET-low, BRICK, 0)


def wing(m, faces, ring, base):
    bands(m, faces, base)
    m.cap(ring, ROOF, "a67c69")
    # Parapet as an open strip, stopping where it meets the glass.
    for a, b in zip(faces, faces[1:]):
        w = m.wall(a, b)
        m.quad(w.pt(0, PARAPET), w.pt(w.length, PARAPET),
               w.pt(w.length, PARAPET, -.45), w.pt(0, PARAPET, -.45), COPING)
        m.quad(w.pt(w.length, ROOF, -.45), w.pt(0, ROOF, -.45),
               w.pt(0, PARAPET, -.45), w.pt(w.length, PARAPET, -.45), COPING)


def bow(m, ring):
    """Rounded end of the capsule, glazed from the street to the wing roof."""
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        mid = w.length/2
        for f in range(FLOORS):
            z = SILL+f*STOREY
            paint = room_window(ROOM, *w.pt(mid, z))
            if paint != glass(ROOM):
                w.panel(mid, z, w.length-.12, GLAZED, paint, .04)
        if m.detail:
            for f in range(2*FLOORS):
                w.panel(mid, SILL-.1+f*STOREY/2, w.length, .1, FRAME, .07)
            w.panel(0, 9, .1, TOP-9, FRAME, .07)


def base(m):
    # Dark spandrel between the two glazed lobby storeys, right round the bows
    # and along the back of the Water Street arcade.
    lobby = turn(BURIED[-1:]) + BOW + BURIED + turn(BOW)
    for a, b in zip(lobby, lobby[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, 4, w.length, 1.1, FRAME, .06)
        if m.detail:
            n = max(1, round(w.length/1.6))
            for i in range(n):
                w.panel(w.length*i/n, 0, .1, 9, FRAME, .1)
    m.cap(WING[::-1], UNDER, SOFFIT)
    for x, y in [(-11.6, 15.6), (-3.9, 15.6), (3.8, 15.6), (11.5, 15.6),
                 (19.2, 15.6), (26, 15.6), (26, 6.4), (26, -2.8)]:
        m.column(x, y, 0, .68, UNDER, "866b60", 14 if m.detail else 7, cap=False)
    # Punched openings on Front and Fletcher Streets.
    faces = turn(FACES)
    for a, b in zip(faces[1:3], faces[2:4]):
        w = m.wall(a, b)
        n = round(w.length/3.3)
        w.row(n, 1.7, 3, 2.2, glass("2b3b43"), 1, .05)
        if m.detail:
            w.row(n, .4, 1.15, 2.2, metal("605d59"), 1, .08)
            w.panel(w.length/2, 5.5, w.length, .16, "6d3f33", .06)


def crown(m):
    inner = scale(DRUM, .972)
    m.sides(inner[::-1], DECK, inner[::-1], TOP, "7d8f98")
    for (a, b), (c, d) in zip(edges(DRUM), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), RIM)
    m.cap(inner, DECK, "4a5054")
    if m.detail:
        for a, b in edges(DRUM):
            w = m.wall(a, b)
            for z in (115.7, 117.6, 119.5, 121.4, 123.3):
                w.panel(w.length/2, z, w.length, .1, FRAME, .07)
            n = max(1, round(w.length/1.6))
            for i in range(n):
                w.panel(w.length*i/n, ROOF, .1, TOP-ROOF, FRAME, .07)
    # Plant room, cooling cells and the two tanks behind the glass screen.
    m.box(-7.5, -.6, DECK, 24, 9.4, CORE-DECK, "777570", top="6e6d69", bottom=False)
    m.box(9, -1.2, DECK, 6, 7, 4, "a5a59d", bottom=False)
    m.box(9, 6.4, DECK, 5.6, 4.6, 3.8, "a5a59d", bottom=False)
    m.box(-2.5, 7, DECK, 11, 2.7, 2.8, "8b8a82", bottom=False)
    sides = 16 if m.detail else 8
    for x, y in [(16.8, 3.1), (16.8, -3.3)]:
        m.column(x, y, DECK, 2.65, 3.2, "93694d", sides, cap=False)
        m.column(x, y, DECK+3.2, 2.8, 1.2, "bd8c69", sides, 0)
    for x, y, z in [(9, -2.9, 122.5), (9, .5, 122.5), (9, 6.4, 122.3)]:
        m.column(x, y, z, 1.45, .3, "3d4346", 12 if m.detail else 6)
    # Pale bracing ties the freestanding glass back to the plant room.
    z = 123.6
    ties = [((4, 4), (12, 10.4)), ((12.5, -4.5), (22.5, -7.4)),
            ((13, 9.8), (13, -12.8)), ((13, 0), (23.3, 0)),
            ((-19.4, 4), (-23, 6.2)), ((-19.4, -5.2), (-20, -6.4)),
            ((-6, -5.2), (-6, -10.9)), ((2, -5.2), (2, -10.9)),
            ((-14, -5.2), (-14, -10.3)), ((-13, 4), (-13, 12.8))]
    if m.detail:
        ties += [((13, 9.8), (23, 1.5)), ((13, -4.5), (18.6, -12.1)),
                 ((13, -12.8), (22.5, -7.4)), ((13, 0), (17.8, 8.1)),
                 ((-13, 12.8), (-19.4, 4)), ((-19.4, 4), (-18.5, 11.9)),
                 ((-19.4, -1), (-23.6, 2.5)), ((-14, -10.3), (-19.4, -5.2)),
                 ((-6, 4), (-6, 11)), ((1, 4), (1, 11))]
    for a, b in ties:
        m.beam((*a, z), (*b, z), .16, STEEL, 4)


def build(m):
    # The capsule wall is hidden below the wing roofs, except at the two bows
    # and behind the arcade. Leave those buried faces out.
    half = len(DRUM)//2
    for i, (a, b) in enumerate(edges(DRUM)):
        w = m.wall(a, b)
        low = 0 if i % half < len(BOW)-1 else ROOF
        w.panel(w.length/2, low, w.length, TOP-low, silvered(SKY), 0)
        if len(BOW)-1 <= i < half:
            w.panel(w.length/2, 0, w.length, UNDER, glass("3b5661"), 0)
    wing(m, FACES, WING, UNDER)
    wing(m, turn(FACES), turn(WING), 0)
    bow(m, BOW)
    bow(m, turn(BOW))
    base(m)
    crown(m)
