"""Pier 17 at the South Street Seaport.

Local +x runs from the city toward the river along the building, +y toward
the Brooklyn Bridge. Two floors behind channel glass float on steel columns
above smaller zinc and wood volumes. An open steel frame rings the roof.
"""
from math import hypot
from art import clear_glass, curtain, glass, lit, metal, pavers, room_window, warm, washed

# Surveyed outline, including the slot at the river end.
W, E, S, N = -51.14, 51.51, -29.53, 29.97
SLOT, SLOT_S, SLOT_N = 46.92, -6.33, 5.46
PORCH, PORCH_HALF = -45.2, 5.3          # city entrance recess, estimated depth
ROOF = 20.73                            # surveyed, 68 ft above local ground
FRAME = 23.58                           # upper survey elevation less local ground
SOFFIT, MID = 8.6, 14.75
INSET = .85                             # channel glass boxes stand in front of the wall

DECK = [(-50.2, 30.4), (-47.9, 43.2), (-46.8, 56.3), (60, 56), (61.4, 54), (61.6, 5.1),
        (47.4, 5.1), (47.4, -5.8), (61.6, -5.8), (61.6, -38.1), (60, -39.7), (-18.2, -39.1),
        (-50.2, -39.1)]

CHANNEL = washed("cfe3dd")
BACK = "a9c2bd"
SEAM = "8fb0aa"
LINTEL = "69777a"
STEEL = metal("7d868a")
RAIL = metal("4c565b")
SILVER = metal("bcc5c8")
ZINC = "596265"
RIB = "495255"
JATOBA = "96502f"
SOFFIT_WOOD = "8b5d3f"
BOARDS = "a88d7c"
BOARD_LINE = "8d7566"
BENCH = "b58a66"
PAVER = pavers("bdbab4")
ROOFTOP = pavers("b5b3ae")
CONCOURSE = "77736e"
CONCRETE = "cfccc4"
WHITE = "f0efea"
YELLOW = "e3b323"
PLANT = "6f9a55"
PANE = "42626b"

PLACE = dict(name="Pier 17", at=[-74.0015706, 40.7055231], angle=-49.86, group="attraction",
             order=30, anchor=[0, 0, 27], view=[4, 4, 7, 18.25, 59, -78], detail=80,
             area=DECK, clear=[DECK],
             replace=[[(W, S), (E, S), (E, N), (W, N)]])


def outline(d=0):
    """Counterclockwise building edge, moved inward by d."""
    return [(W+d, S+d), (E-d, S+d), (E-d, SLOT_S-d), (SLOT-d, SLOT_S-d), (SLOT-d, SLOT_N+d),
            (E-d, SLOT_N+d), (E-d, N-d), (W+d, N-d), (W+d, PORCH_HALF+d), (PORCH+d, PORCH_HALF+d),
            (PORCH+d, -PORCH_HALF-d), (W+d, -PORCH_HALF-d)]


def face(wall, a, b, z, top, out, tint):
    wall.panel((a+b)/2, z, b-a, top-z, tint, out)


def bump(m, wall, a, b, z, top, out, start=True, end=True):
    """A channel glass box standing proud of the wall, open at the back."""
    face(wall, a, b, z, top, out, CHANNEL)
    if start:
        m.quad(wall.pt(a, z, 0), wall.pt(a, z, out), wall.pt(a, top, out), wall.pt(a, top, 0), CHANNEL)
    if end:
        m.quad(wall.pt(b, z, out), wall.pt(b, z, 0), wall.pt(b, top, 0), wall.pt(b, top, out), CHANNEL)
    m.quad(wall.pt(a, top, out), wall.pt(b, top, out), wall.pt(b, top, 0), wall.pt(a, top, 0), BACK)


def post(m, x, y, z=0, top=FRAME, size=.42):
    m.box(x, y, z, size, size, top-z, STEEL, bottom=False)


def lightbox_wall(m, wall, bays):
    """Two storeys of paired windows between deep channel glass boxes."""
    w = wall.length/bays
    half = .115*w
    floors = [(SOFFIT, MID, .78), (MID, ROOF+.55, .56)]
    for i in range(bays+1):
        spans = [] if i == bays else [((i+.5)*w-half, (i+.5)*w+half, True, True)]
        if i == 0:
            spans.append((-.78, half, False, True))
        elif i == bays:
            spans.append((wall.length-half, wall.length+.78, True, False))
        else:
            spans.append((i*w-half, i*w+half, True, True))
        for a, b, start, end in spans:
            if m.detail:
                for z, top, out in floors:
                    bump(m, wall, a, b, z, top, out, start, end)
                    for k in (1, 2, 3):
                        wall.panel(a+(b-a)*k/4, z, .05, top-z, SEAM, out+.03)
            else:
                bump(m, wall, a, b, SOFFIT, ROOF+.55, .66, start, end)
        if i == bays:
            continue
        for side in (.25, .75):
            s = (i+side)*w
            wide = w*.5-2*half
            for z in (SOFFIT+1.15, MID+.55):
                tint = room_window(PANE, *wall.pt(s, z))
                wall.panel(s, z, wide, 4.05, tint, .05)
                if m.detail:
                    wall.panel(s, z+4.05, wide, .36, LINTEL, .06)


def glass_door(m, wall, s, w, z, lifted):
    """One of the tall sliding doors. Lifted doors hang in front of the lightboxes."""
    top, wide, out = z+9.7, w-.42, 1.02
    # Lifted doors show the lightboxes through their panes.
    if not lifted:
        wall.panel(s, z, wide, 9.7, glass("3c5057"), out)
    elif m.detail:
        wall.panel(s, z, wide, 9.7, clear_glass("9fc0c2"), out)
    for h in ([0, 2.4, 4.8, 7.2, 9.52] if m.detail else [0, 4.8, 9.42]):
        wall.panel(s, z+h, wide, .18 if m.detail else .28, SILVER, out+.05)
    count = 6 if m.detail else 2
    for k in range(count+1):
        wall.panel(s-wide/2+.07+(wide-.14)*k/count, z, .13 if m.detail else .24, top-z, SILVER, out+.07)


def shop(m, x0, x1, y0, y1):
    """A zinc volume over a jatoba base, with wood-lined picture windows."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, .3, 3.9, JATOBA, cap=False)
    m.prism(ring, 3.9, SOFFIT, ZINC, cap=False)
    for wall in m.walls(ring):
        n = max(1, round(wall.length/5.6))
        w = wall.length/n
        for i in range(n):
            s = (i+.5)*w
            for z, h, wide in ((.75, 2.45, 3), (4.85, 2.35, 2.4 if i % 2 else 3.2)):
                if m.detail:
                    wall.panel(s, z-.16, wide+.32, h+.32, JATOBA, .06)
                wall.panel(s, z, wide, h, room_window("34464e", *wall.pt(s, z)), .1)
        if m.detail:
            for k in range(int(wall.length/1.1)):
                wall.panel(.55+k*1.1, 3.9, .09, .85, RIB, .04)
                wall.panel(.55+k*1.1, 7.35, .09, SOFFIT-7.35, RIB, .04)


def building(m):
    core = outline(INSET)
    m.prism(core, SOFFIT, ROOF, BACK, cap=ROOFTOP)
    m.cap(outline(.6), .37, CONCOURSE)
    # The soffit carries on across the overhang in warm wood slats.
    edge = outline(.1)
    m.cap(edge[::-1], SOFFIT, SOFFIT_WOOD)
    if m.detail:
        m.sides(edge, SOFFIT, edge, SOFFIT+.42, SILVER)

    walls = m.walls(core)
    bays = {0: 17, 1: 4, 5: 4, 6: 17, 7: 4, 11: 4}
    for i, n in bays.items():
        lightbox_wall(m, walls[i], n)
    # Clear glazing at the back of the river slot and the city entrance.
    for i in (3, 9):
        wall = walls[i]
        face(wall, 0, wall.length, SOFFIT, ROOF+.3, .05, curtain("5f9696"))
        for k in range(7):
            if m.detail or k % 3 == 0:
                wall.panel(.06+(wall.length-.12)*k/6, SOFFIT, .12, ROOF-SOFFIT+.3, SILVER, .12)
        for z in ((10.6, 12.7, 14.7, 16.8, 18.8) if m.detail else (14.7,)):
            wall.panel(wall.length/2, z, wall.length, .1, SILVER, .1)
    # One tall window in each short return.
    for i in (2, 4, 8, 10):
        wall = walls[i]
        for z in (SOFFIT+1.15, MID+.55):
            wall.panel(wall.length*.55, z, 1.5, 4.05, room_window(PANE, *wall.pt(1, z)), .05)

    # South and north sides open through full-height glass doors.
    doors = {0: ({5, 6, 7, 8, 9}, {3, 4, 10}), 6: ({2, 3, 4, 5, 6, 7, 9}, {8, 10})}
    for i, (closed, lifted) in doors.items():
        wall, w = walls[i], walls[i].length/17
        for bay in closed | lifted:
            # The north wall runs from the river to the city.
            s = (bay+.5 if i == 0 else 16.5-bay)*w
            glass_door(m, wall, s, w, 9 if bay in lifted else .32, bay in lifted)

    # Columns rise through the façade to carry the roof frame.
    ring = outline(.2)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        post(m, *a)
        n = bays.get(i, 1)
        dx, dy = (b[0]-a[0])/n, (b[1]-a[1])/n
        for k in range(1, n):
            post(m, a[0]+dx*k, a[1]+dy*k, size=.34)
        m.beam((*a, FRAME-.13), (*b, FRAME-.13), .13 if m.detail else .17, RAIL, 4)
        if m.detail and n > 1:
            length = hypot(dx, dy)
            nx, ny = -dy/length, dx/length
            for k in range(n):
                x, y = a[0]+dx*(k+.5), a[1]+dy*(k+.5)
                for t in (-.2, .2):
                    m.wire((x, y, FRAME-.2), (x+dx*t+nx*.9, y+dy*t+ny*.9, ROOF+.5), .02, RAIL)
                if k:
                    x, y = a[0]+dx*k, a[1]+dy*k
                    m.beam((x, y, FRAME-.2), (x+nx*1.2, y+ny*1.2, ROOF+.1), .08, RAIL, 3)

    # Two-storey pavilions under the big box leave a concourse between them.
    shop(m, -48.6, -33.6, -27.4, -9)
    shop(m, 16.6, 48.2, -27.4, -9.5)
    shop(m, -48.6, -40, 9, 27.8)
    shop(m, 14.8, 36, 10, 27.8)
    m.box(-7, 0, .3, 26, 13, SOFFIT-.3, "4e4b47", top=False, bottom=False)
    for y in (-6.6, 6.6):
        for k in range(5):
            m.box(-17+k*5, y, .8, 2.6, .12, 2.6, warm("efbd7c") if k % 2 else glass("4c5d62"), bottom=False)
    for x in (-40, -20, 8, 30, 48):
        for y in (-18, 0, 18):
            m.light(x, y, 4.6, 11, "ffc78a")
    if m.detail:
        for x in (-30, -20, -8, 6, 42):
            for y in (-19, 19):
                m.box(x, y, .3, .5, .5, SOFFIT-.3, STEEL, top=False, bottom=False)


def canopy(m, x, y, w, d, h, slats, tint=WHITE):
    """Rooftop bar shade on slim posts."""
    z = ROOF
    if slats:
        for side in (-1, 1):
            m.box(x, y+side*(d/2-.12), z+h, w, .24, .28, tint)
        n = round(w/.95) if m.detail else round(w/2.6)
        for k in range(n):
            m.box(x-w/2+w*(k+.5)/n, y, z+h+.04, w/n*.62, d-.5, .16, tint)
    else:
        m.box(x, y, z+h, w, d, .3, tint)
    if m.detail:
        for a in (-1, 0, 1):
            for b in (-1, 1):
                m.box(x+a*(w/2-.2), y+b*(d/2-.2), z, .16, .16, h, SILVER, top=False, bottom=False)


def rooftop(m):
    z = ROOF
    # Mechanical enclosure, open to the sky.
    x0, x1, y = -42.5, -28.6, 8.6
    outer = [(x0, -y), (x1, -y), (x1, y), (x0, y)]
    inner = [(x0+.35, -y+.35), (x1-.35, -y+.35), (x1-.35, y-.35), (x0+.35, y-.35)]
    screen, top = "c3c1ba", z+6
    m.sides(outer, z, outer, top, screen)
    m.cap(outer, top, screen, holes=[inner[::-1]])
    m.sides(inner[::-1], z+3.4, inner[::-1], top, "a9a8a2")
    m.cap(inner, z+3.4, "c9b695")
    if m.detail:
        for wall in m.walls(outer):
            for k in range(1, 9):
                wall.panel(wall.length/2, z+k*.66, wall.length, .1, "a5a49e", .04)
    m.box(-36.2, 0, z+3.4, 5.4, 6.6, 2.1, "9ba3a5", bottom=False)
    for v in (-1.6, 1.6):
        m.column(-36.2, v, z+5.5, 1.35, .3, "dadcda", 14 if m.detail else 8, cap="566166")
    for cx, cy, w, d, h in ((-40, 5.4, 3.2, 3.6, 1.7), (-40, -5.2, 3, 4, 1.5), (-31.4, 5.6, 3, 3.2, 1.9),
                            (-31.2, -5.4, 3.2, 3.6, 1.4), (-31.6, 0, 1.5, 3.4, 1.8)):
        m.box(cx, cy, z+3.4, w, d, h, "d5d2c9", bottom=False)

    # Escalator hall. A glazed strip crosses the roof between two tan halves.
    for a, b in ((-28.6, -20.9), (-17.3, -10)):
        m.box((a+b)/2, 0, z, b-a, 17.2, 4.1, glass("536a70"), top=False, bottom=False)
        m.box((a+b)/2, 0, z+4.1, b-a, 17.8, .45, "d0bb9d")
    m.box(-19.1, 0, z, 3.6, 16.6, 4.25, glass("6fa3a6"), bottom=False)
    for k in range(9 if m.detail else 3):
        m.box(-19.1, -7.6+k*15.2/(8 if m.detail else 2), z+4.25, 3.6, .14, .16, SILVER, bottom=False)
    for k in range(5):
        m.box(-9.93, -6.8+k*3.4, z+.3, .1, 2.6, 2.9, warm("eab878") if k in (1, 4) else glass("425a61"))

    # Twin restaurant shades flank the hall, the southern slats set open.
    for side in (-1, 1):
        for x, yy in ((-37, 18.2), (-25.8, 17)):
            canopy(m, x, side*yy, 11, 7.6, 3.5, side < 0)
            m.box(x, side*yy, z, 6.4, 1.5, 1.1, "8f6547", bottom=False)
            m.light(x, side*yy, z+2.7, 7, "ffc584")
    # Low white shades along the south rail, bars and the dark event stage.
    canopy(m, -7, -26.2, 13, 3.6, 2.9, False)
    canopy(m, 34, -26.2, 24, 3.6, 2.9, False)
    m.box(19.5, 17.4, z, 23, 11, 1.35, "474d52", bottom=False, top="50575d")
    bars = [(19.5, 24.4, 20, 1.5), (34, 21.5, 3.4, 7), (41.5, 9, 7, 2.6), (41, -11, 9, 1.4)]
    for x, yy, w, d in bars if m.detail else bars[1:3]:
        m.box(x, yy, z, w, d, 1.1, "8a6249", bottom=False)
    # Glass stair head at the river corner.
    m.box(46.8, 25.2, z, 4.6, 6.4, 3, glass("4e8580"), bottom=False)
    m.edge([(44.5, 22), (49.1, 22), (49.1, 28.4), (44.5, 28.4)], z+3, .09, SILVER, 4)
    # Planted edge along the city end.
    for x, yy, w, d in ((-48.9, 17.2, 1.6, 20), (-48.9, -17.2, 1.6, 20), (-34, -26.8, 24, 1.3), (-32, 26.8, 26, 1.3)):
        m.box(x, yy, z, w, d, .75, "7a5b48", top=PLANT, bottom=False)
    if m.detail:
        # Lounge furniture stays low and sparse on the open floor.
        for x, yy, w, d in ((-1, -8, 5, 1), (4, -8, 2, 1), (-3, 5, 1.4, 4), (12, -14, 1, 5), (20, -14, 1, 5),
                            (28, -5, 6, 1), (30, 3, 1, 4), (10, 2, 4, 1), (20, -3, 3, 1)):
            m.box(x, yy, z, w, d, .65, BENCH, bottom=False)
        path = outline(1.7)
        for a, b in zip(path, path[1:]+path[:1]):
            m.beam((*a, z+1.12), (*b, z+1.12), .045, SILVER, 3)


def bar_rail(m, a, b, spacing=2.5):
    """Broad timber leaning rail on steel posts."""
    (x0, y0), (x1, y1) = a, b
    length = hypot(x1-x0, y1-y0)
    wall = m.wall(a, b)
    wall.box(length/2, 1.3, length, .5, .14, BENCH)
    n = max(1, round(length/(spacing if m.detail else 10)))
    for k in range(n+1):
        wall.box(min(max(length*k/n, .1), length-.1), .3, .1, .16, 1, SILVER)
    if m.detail:
        for z in (.6, .9):
            m.wire(wall.pt(0, z), wall.pt(length, z), .02, SILVER)


def swing(m, x, y):
    """Glider seat between steel trestles with a mast."""
    for s in (-1.15, 1.15):
        m.beam((x+s, y-1.5, .35), (x+s, y, 1.35), .09, SILVER, 4)
        m.beam((x+s, y+1.5, .35), (x+s, y, 1.35), .09, SILVER, 4)
    m.box(x, y, .6, 2, .9, .2, BENCH)
    m.box(x, y+.4, .75, 2, .16, .85, YELLOW)
    m.column(x+1.15, y, 1.3, .13, 3.6, SILVER, 6)
    m.beam((x+1.15, y-1.7, 5.1), (x+1.15, y+1.7, 3.9), .05, SILVER, 3)


def deck(m):
    # A thin finished surface rides above the surveyed pier at one level.
    m.prism(DECK[::-1], -.5, .3, CONCRETE, cap=PAVER)
    timber = [[(-46.6, 43.4), (61.2, 43.4), (61.1, 53.9), (59.9, 55.6), (-46, 55.8)],
              [(52.2, 5.5), (61.2, 5.5), (61.2, 43.4), (52.2, 43.4)],
              [(-49.8, -38.8), (52.2, -39.3), (52.2, -30.3), (-49.8, -30.3)],
              [(52.2, -39.3), (59.8, -39.3), (61.2, -37.9), (61.2, -6.2), (52.2, -6.2)]]
    for ring in timber:
        m.cap(ring, .37, BOARDS)
    if m.detail:
        for y in (45.4, 47.4, 49.4, 55):
            m.box(6.6, y, .37, 105, .07, .035, BOARD_LINE, bottom=False)
        for y in (-32, -33.8, -35.6):
            m.box(1, y, .37, 101, .07, .035, BOARD_LINE, bottom=False)
        for x in (54.4, 56.6, 58.8):
            m.box(x, 24.5, .37, .07, 37, .035, BOARD_LINE, bottom=False)
            m.box(x, -21.8, .37, .07, 30, .035, BOARD_LINE, bottom=False)

    # Three stepped timber stands face the bridge.
    for a, b in ((-43, -22), (-14, 10), (15, 49)):
        for k in range(3 if m.detail else 0):
            m.box((a+b)/2, 52.6-k*1.05, .37, b-a, 1.05, .42*(k+1), BENCH if k % 2 else "c09a78", bottom=False)
        if not m.detail:
            m.box((a+b)/2, 51.5, .37, b-a, 3.1, .84, BENCH, bottom=False)
    m.box(-18, 52, .37, 4, 1.6, 1.1, YELLOW, bottom=False)

    for a, b in (((-46.3, 55.6), (59.7, 55.5)), ((61.1, 53.8), (61.2, 5.7)), ((61.2, -6.4), (61.2, -37.9)),
                 ((59.8, -39.2), (-17.8, -38.8))):
        bar_rail(m, a, b)
    # Rails close the open slot, with a narrow crossing at its outer edge.
    m.box(59.8, -.35, .12, 2.6, 11.3, .25, BOARDS)
    for x in (58.6, 61):
        m.beam((x, -5.9, 1.35), (x, 5.2, 1.35), .06, SILVER, 4)
    for y in (-6.1, 5.4):
        m.beam((47.6, y, 1.35), (58.5, y, 1.35), .06, SILVER, 4)
    m.beam((47.6, -6.1, 1.35), (47.6, 5.4, 1.35), .06, SILVER, 4)

    for a in (-44, -28, -12, 4, 20, 36):
        m.box(a+5, -36.4, .37, 9, .7, .5, BENCH, bottom=False)
    if m.detail:
        for x in (-11, -6, -1, 4, 17, 22, 27, 32):
            swing(m, x, 41.4)
        for y in [-35+k*2.6 for k in range(11)]+[8+k*2.6 for k in range(13)]:
            m.box(59.6, y, .37, .6, .9, .5, "6f665f", top=BENCH, bottom=False)
            m.box(59.25, y, .87, .14, .9, .65, BENCH, bottom=False)
        # Fender piles stand just beyond the deck edge.
        for k in range(31):
            m.column(-44+k*3.4, 56.75, -1.2, .19, 1.9, "857457", 6)
            if k < 23:
                m.column(-15+k*3.3, -40, -1.2, .19, 1.9, "857457", 6)
        for k in range(11):
            m.column(62, -36.5+k*3, -1.2, .19, 1.9, "857457", 6)
            m.column(62.1, 7+k*4.5, -1.2, .19, 1.9, "857457", 6)
    for x, y in ((-40, 42.3), (-22, 42.3), (12, 42.3), (42, 42.3), (53.5, 18), (53.5, -18), (30, -31.4), (0, -31.4), (-30, -31.4)):
        m.column(x, y, .3, .09, 4.7, SILVER, 6 if m.detail else 3, .06)
        m.box(x, y, 4.9, .7, .22, .12, lit("ffe0b2"))
        m.light(x, y, 4.8, 11, "ffc78a", True)


def build(m):
    deck(m)
    building(m)
    rooftop(m)
