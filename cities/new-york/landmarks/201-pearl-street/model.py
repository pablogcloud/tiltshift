"""201 Pearl Street, a glass and dark brick tower over a curving brick street wall."""
from art import (brick, ashlar, clear_glass, glass, metal, rectangle, room_window,
                 warm, window)

PLACE = dict(name="201 Pearl Street", at=[-74.0067611, 40.7070946], angle=0,
             group="tower", detail=70, replace=[[0, 0, 6, 6]],
             view=[2, -8, 45, 18.45, 31, -25], anchor=[0, 1, 98])

# Metres east and north. Street line from the NYC footprint record.
WEST, P0, CORNER = (-28.29, -1.23), (-17.9, -11.43), (-2.16, -26.87)
PEARL = [CORNER, (7.79, -17.80), (11.17, -14.39), (14.38, -11.30), (27.34, -1.35)]
# The city roof model sits 0.95 m south of that record. Bring its tiers back.
def up(*ring): return [(x, y+.95) for x, y in ring]

GROUND = -1.6
REAR, POOL, PODIUM, ROOF, FRONT, FAN, WELL, TANK = 10.6, 14.2, 20.9, 82.2, 85.9, 87.2, 91.2, 97.2
LEVELS = 21
STEP = (ROOF-PODIUM)/LEVELS

A, S, B1, B2, B3, B4, C1, C2, C3, C4, D, E, F, G, H, I, J, K, L, M = up(
    (-13.7, -8.0), (-1.9, -19.6), (3.4, -14.3), (2.3, -13.2), (5.8, -9.5), (6.9, -10.6),
    (12.5, -4.9), (11.6, -4.0), (15.2, -.5), (16.1, -1.44), (19.7, 2.0), (20.6, 1.1),
    (23.5, 2.7), (13.2, 17.1), (10.8, 14.6), (9.8, 15.5), (2.5, 8.1), (3.2, 7.4),
    (-4.9, -.8), (-5.8, 0))
SHAFT = [A, S, B1, B2, B3, B4, C1, C2, C3, C4, D, E, F, G, H, I, J, K, L, M]

PANE = glass("587585")
PALE = glass("86a7b1")
DARK = glass("2f3e48")
FRAME = metal("8f8b84")
GRILLE = "2b2c2e"
GREY = brick("6a625e")
BLANK = "938e87"
SEAM = "77726c"
CREAM = brick("cbb68f")
STONE = ashlar("d0c5ae")
JOINT = "a99f8b"
RED = brick("80503f")
OLD = brick("936653")
LINTEL = "c9bba2"
SASH = "e3dfd5"
IRON = metal("43474a")
DECK = "d6c9b2"
GRAVEL = "a3988a"
SCREEN = metal("b5b4ae")
RAIL = clear_glass("a9c9cf")
GREEN = "667f4d"


def occupied(tint, p):
    return room_window(tint, *p).kind == window(tint).kind


def pane(m, w, s, z, wide, high, tint=DARK, out=.05):
    """One room, one choice of light at both scales."""
    w.panel(s, z, wide, high, room_window("50636c", *w.pt(s, z)) if
            occupied("50636c", w.pt(s, z)) else tint, out)


def bands(m, a, b, z, floors, bay=1.55, lo=0):
    """Window wall with slab lines and staggered heater grilles under the sills."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    size = w.length/n
    for j in range(floors):
        base = z+j*STEP
        w.panel(w.length/2, base-.15, w.length+.1, .3, FRAME, .11)
        for i in range(n):
            s = (i+.5)*size
            p = w.pt(s, base)
            if occupied("5d7884", p):
                w.panel(s, base+.75, size-.12, STEP-1, window("5d7884"), .045)
            elif (i*5+(j+lo)*3+i*(j+lo)) % 7 < 2:
                w.panel(s, base+.15, size-.1, STEP-.3, PALE, .04)
            if m.detail and (i+j+lo) % 2 == 0:
                w.panel(s, base+.15, size-.16, .5, GRILLE, .06)
        if m.detail:
            w.panel(w.length/2, base+.68, w.length, .08, FRAME, .085)
    for i in range(n+1):
        if m.detail or i in (0, n):
            wide = .2 if i in (0, n) else .09
            w.panel(min(max(i*size, wide/2), w.length-wide/2), z, wide, floors*STEP, FRAME, .1)


def masonry(m, a, b, z, floors, columns, tint=GREY):
    """Punched windows as (centre, width) pairs in dark brick."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, floors*STEP, tint, .02)
    for j in range(floors):
        for s, wide in columns:
            pane(m, w, s, z+j*STEP+.75, wide, 1.75, PALE if (j+int(s*3)) % 3 else PANE, .06)
            if m.detail:
                w.panel(s, z+j*STEP+.6, wide+.15, .12, FRAME, .07)


def rim(m, ring, z, h=1.1, tint=FRAME, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length/2, z, w.length, .24, h, tint, -.13)


def shaft(m):
    m.prism(SHAFT, PODIUM, ROOF, PANE, DECK)
    # Maiden Lane: dark brick between glazed corners, all glass near the top.
    w = m.wall(A, S)
    left, right = 2.5, w.length-3.4
    solid = 16
    bands(m, A, S, PODIUM+solid*STEP, LEVELS-solid, lo=solid)
    bands(m, A, w.xy(left), PODIUM, solid)
    bands(m, w.xy(right), S, PODIUM, solid)
    masonry(m, w.xy(left), w.xy(right), PODIUM, solid,
            [(1.5, 1.7), (4.2, 1.7), (6.7, .95), (8.9, .95)])
    # Pearl Street: glass bays part around two stacks of balconies.
    for a, b in ((S, B1), (B4, C1), (C4, D), (E, F)):
        bands(m, a, b, PODIUM, LEVELS)
    for back, outer, depth in (((B2, B3), (B1, B4), 1.55), ((C2, C3), (C1, C4), 1.3)):
        w = m.wall(*back)
        o = m.wall(*outer)
        w.panel(w.length/2, PODIUM, w.length, ROOF-PODIUM, DARK, .03)
        for j in range(LEVELS):
            z = PODIUM+j*STEP
            if m.detail:
                w.panel(w.length/2, z-.12, w.length, .24, IRON, .06)
            if occupied("50636c", w.pt(1.2, z)):
                w.panel(1.3, z+.3, 2.1, 2.2, window("50636c"), .07)
            if j % 2 or j == LEVELS-1:
                continue
            # A slab reaches past the glass, with a clear guard on three sides.
            reach = depth+1.15
            c = o.length/2
            o.box(c, z-.14, o.length-.12, reach, .28, "77736d", 1.15-reach/2, "aaa69d")
            o.box(c, z+1.12, o.length-.12, .08, .08, FRAME, 1.1)
            o.panel(c, z+.14, o.length-.2, .98, RAIL, 1.1)
            if m.detail:
                for s in (.1, o.length-.1):
                    m.quad(o.pt(s, z+.14, .05), o.pt(s, z+.14, 1.1),
                           o.pt(s, z+1.12, 1.1), o.pt(s, z+1.12, .05), RAIL)
                    m.quad(o.pt(s, z+.14, 1.1), o.pt(s, z+.14, .05),
                           o.pt(s, z+1.12, .05), o.pt(s, z+1.12, 1.1), RAIL)
        # The roof frame carries on across each recess.
        o.box(o.length/2, ROOF-.45, o.length+.3, .5, .7, FRAME, -.2)
    # Party wall beside the hotel, then the plain garden elevations.
    w = m.wall(F, G)
    w.panel(w.length/2, PODIUM, w.length, ROOF-PODIUM, BLANK, .02)
    if m.detail:
        for j in range(1, LEVELS):
            w.panel(w.length/2, PODIUM+j*STEP, w.length, .09, SEAM, .04)
    for a, b, cols in ((G, H, []), (H, I, []), (I, J, [(1.8, 1.6), (5.2, 1.6), (8.6, 1.6)]),
                       (K, L, [(1.8, 1.6), (5.8, 1.6), (9.7, 1.6)]), (L, M, []),
                       (M, A, [(1.8, 1.6), (5.6, 1.6), (9.4, 1.6)])):
        masonry(m, a, b, PODIUM, LEVELS, cols)


def crown(m):
    # Taller Maiden Lane end with an open slot behind its parapet.
    f0, f1, f2 = up((-2.5, -8.5), (.1, -5.9), (-5.8, 0))
    n0, n1, n2, n3 = up((-10.0, -11.7), (-8.4, -10.1), (-4.2, -14.4), (-5.6, -15.8))
    front = [A, n0, n1, n2, n3, S, B1, f0, f1, f2]
    m.prism(front, ROOF, FRONT, PANE, GRAVEL)
    for a, b in ((A, n0), (n3, S), (S, B1)):
        bands(m, a, b, ROOF, 1)
        w = m.wall(a, b)
        w.panel(w.length/2, FRONT-.7, w.length, .7, FRAME, .11)
    for a, b in ((B1, f0), (f0, f1), (f2, A), (n1, n2)):
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF, w.length, FRONT-ROOF, GREY, .02)
    w = m.wall(n0, n3)
    w.box(w.length/2, FRONT-.6, w.length, .3, .6, FRAME, -.15)
    rim(m, front, FRONT, .75, skip=(1, 2, 3))
    # Stone colored enclosure around an octagonal equipment well.
    q = up((-4.9, -.8), (.6, -6.3), (8.8, 2.0), (3.2, 7.4))
    well = up((-2.9, .5), (-2.9, -2.3), (-.8, -4.4), (1.7, -4.2), (6.6, .5), (6.6, 3.1),
              (4.0, 5.8), (2.6, 5.7))
    m.sides(q, ROOF, q, TANK, BLANK)
    m.cap(q, TANK, SCREEN, holes=[well[::-1]])
    m.sides(well[::-1], WELL, well[::-1], TANK, "57575a")
    m.cap(well, WELL, "4a4c4f")
    turn = .79
    m.box(3.6, 3.1, WELL, 4.0, 3.1, 4.2, SCREEN, turn, bottom=False)
    m.column(3.6, 3.1, WELL+4.2, 1.25, .55, "8b9698", 14 if m.detail else 8, cap="394145")
    m.box(-.4, -.6, WELL, 2.4, 2.3, 3.6, "d2c7ab", turn, bottom=False)
    for w in m.walls(q):
        w.panel(w.length/2, TANK-.5, w.length, .5, SCREEN, .06)
        if m.detail:
            for z in range(1, 5):
                w.panel(w.length/2, ROOF+z*3, w.length, .1, SEAM, .04)
    # Lower louvered plant room.
    p = up((12.1, 6.9), (7.6, 11.3), (3.7, 7.5), (8.2, 3.1))
    m.prism(p, ROOF, FAN, "66625e", "3e4245")
    rim(m, p, FAN, .35, SCREEN)
    if m.detail:
        for w in m.walls(p):
            for k in range(1, 8):
                w.panel(w.length/2, ROOF+k*.6, w.length-.3, .16, "4a4745", .05)
    for t in (-1.3, 1.3):
        m.box(7.9+t*.7, 8.15+t*.7, FAN, 1.5, 2.2, .8, SCREEN, turn, bottom=False)
    # White air handler on the Maiden Lane end.
    m.box(-9.1, -5.6, FRONT, 3.0, 1.5, 1.4, "dfddd4", turn, bottom=False)
    # Residents' terrace with planting along Pearl Street.
    for i, (a, b) in enumerate(((B4, C1), (C4, D), (D, E), (E, F), (F, G), (G, H), (H, I), (I, J))):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .24, 1.1, FRAME, -.13)
    w = m.wall(B4, C1)
    w.box(w.length/2, ROOF, w.length-.8, .9, .8, GREEN, -.9)
    w = m.wall(C2, C3)
    w.box(w.length/2, ROOF, w.length-.5, 1.0, .8, GREEN, -.7)
    w = m.wall(E, F)
    w.box(1.6, ROOF, 2.4, 1.6, .5, GREEN, -1.4)
    if m.detail:
        w = m.wall(F, G)
        for k in range(8):
            w.box(4+k*1.55, ROOF+.3, .62, 1.8, .14, "77675a", -1.6)
            w.box(4+k*1.55, ROOF, .5, 1.5, .3, "8d8274", -1.6)
        for x, y in ((11.6, 2.2), (14.0, 4.6), (16.2, 7.2)):
            m.column(x, y, ROOF, .55, .7, "8c6c51", 8)


def tall_bay(m, w, s, wide):
    """Double-height shop glass, a large window, then two residential floors."""
    w.panel(s, .3, wide, 9.7, DARK, .06)
    w.panel(s, 6.1, wide, .95, glass("6fa09b"), .08)
    w.panel(s, 4.5, wide, 1.5, "3c3634", .08)
    w.panel(s, 11.3, wide, 3.1, PANE, .06)
    for k, z in enumerate((15.35, 18.15)):
        x = s
        size = min(wide*.62, 1.95)
        pane(m, w, x, z, size, 1.85, PANE, .06)
        if m.detail:
            w.panel(x, z, .08, 1.85, IRON, .08)
            w.panel(x+size*.2, z-.6, size*.55, .38, GRILLE, .05)
    if m.detail:
        for t in ((-.17, .17) if wide > 2.6 else (0,)):
            w.panel(s+t*wide, .3, .1, 9.7, IRON, .1)
            w.panel(s+t*wide, 11.3, .1, 3.1, IRON, .1)
        for z in (3.3, 7.05, 8.5, 12.2):
            w.panel(s, z, wide, .1, IRON, .1)
        # Blank sign band. No lettering.
        w.panel(s, 3.4, wide, .75, IRON, .11)


def beige(m, w, start, stop, bays):
    """Stone frame below, cream brick above."""
    c, width = (start+stop)/2, stop-start
    w.panel(c, GROUND, width, 14.8-GROUND, STONE, .02)
    w.panel(c, 14.8, width, PODIUM-14.8, CREAM, .02)
    w.box(c, 14.55, width, .3, .3, STONE, .05)
    w.box(c, 10.15, width, .24, .9, STONE, .06)
    for s, wide in bays:
        tall_bay(m, w, s, wide)
    if m.detail:
        edge = start
        for s, wide in list(bays)+[(stop, 0)]:
            gap = s-wide/2-edge
            if gap > .3:
                for z in (1.6, 3.6, 5.6, 7.6, 9.4, 12.1, 13.4):
                    w.panel(edge+gap/2, z, gap, .06, JOINT, .035)
                if gap > .7:
                    w.box(edge+gap/2, 3.2, .4, .22, 1.1, warm("d9c08f"), .13)
            edge = s+wide/2


def red_windows(m, w, points):
    """Tall loft windows with stone lintels, growing toward the street."""
    for s in points:
        for z, h in ((6.7, 3.2), (11.1, 2.6), (14.55, 2.05), (17.35, 1.95)):
            pane(m, w, s, z, .88, h, DARK, .06)
            w.panel(s, z+h, 1.12, .24, LINTEL, .065)
            if m.detail:
                w.panel(s, z-.17, 1.12, .17, LINTEL, .075)
                w.panel(s, z+h*.7, .88, .07, IRON, .08)
                if h < 3 and int(s*7+z) % 2:
                    w.panel(s, z-.68, .8, .42, GRILLE, .045)


def red_front(m, w, start, stop, points):
    """Brick street wall over glazed shops and a pale stone fascia."""
    c, width = (start+stop)/2, stop-start
    w.panel(c, 5.3, width, PODIUM-5.3, RED, .02)
    w.panel(c, GROUND, width, 5.3-GROUND, STONE, .02)
    w.box(c, 4.75, width, .22, .75, STONE, .07)
    w.panel(c, .3, width-1.1, 4.2, DARK, .05)
    if m.detail:
        w.panel(c, 3.6, width-1.1, .7, IRON, .08)
        for k in range(1, round(width/1.4)):
            w.panel(start+.55+k*1.4, .3, .08, 3.3, IRON, .08)
        for z in (19.95, 20.25, 20.55):
            w.panel(c, z, width-1, .13, LINTEL, .06)
    else:
        w.panel(c, 19.95, width-1, .7, LINTEL, .05)
    red_windows(m, w, points)


def podium(m):
    split = 16.34-7.55
    last = m.wall(PEARL[3], PEARL[4])
    t0 = last.xy(split)
    t1 = last.xy(split, -3.6)
    t2 = last.xy(last.length, -3.6)
    ring = [P0, CORNER, *PEARL[1:4], t0, t1, t2, F, E, D, C4, C3, C2,
            C1, B4, B3, B2, B1, S, A]
    m.prism(ring, GROUND, PODIUM, RED, "b3a591")
    # Cream brick corner on both streets, continuous at the corner windows.
    maiden = m.wall(P0, CORNER)
    n = maiden.length
    beige(m, maiden, 0, n, [(2.4, 2.9), (6.8, 3.3), (11.4, 3.3), (16.0, 3.3), (n-1.36, 2.5)])
    pearl = m.wall(CORNER, PEARL[1])
    beige(m, pearl, 0, 9.25, [(1.36, 2.5), (4.75, 2.3), (7.7, 1.5)])
    red_front(m, pearl, 9.25, pearl.length, [10.1, 11.4, 12.7])
    w = m.wall(PEARL[1], PEARL[2])
    red_front(m, w, 0, w.length, [1.5, 3.4])
    w = m.wall(PEARL[2], PEARL[3])
    red_front(m, w, 0, w.length, [1.0, 2.9])
    red_front(m, last, 0, split, [2.3, 4.4, 6.5])
    for i, w in enumerate(m.walls(ring)):
        if i in (0, 2, 3, 4, 6):
            w.box(w.length/2, PODIUM, w.length, .3, .85,
                  CREAM if i == 0 else RED, -.16, STONE)
    pearl.box(4.625, PODIUM, 9.25, .3, .85, CREAM, -.16, STONE)
    c = (9.25+pearl.length)/2
    pearl.box(c, PODIUM, pearl.length-9.25, .3, .85, RED, -.16, STONE)
    merchant(m, last, split, t1, t2, F)


def merchant(m, last, split, t1, t2, back):
    """The preserved 1830s warehouse front, three bays and four upper floors."""
    top = 17.1
    a, b = last.xy(split), last.xy(last.length)
    m.prism([a, b, t2, t1], GROUND, top, OLD, "8f877b")
    w = m.wall(a, b)
    c = w.length/2
    w.box(c, top-.05, w.length, .45, .35, "8d7f70", .1)
    w.box(c, 4.75, w.length, .2, .6, "aaa190", .05)
    for s in (.35, c, w.length-.35):
        w.box(s, GROUND, .5, .24, 4.75-GROUND, "aaa190", .06)
    # Garage opening and shop, blank above.
    w.panel(c, .1, w.length-.9, 4.0, "2a2b2d", .03)
    w.panel(c, 4.0, w.length-.9, .7, IRON, .05)
    for j, (z, h) in enumerate(((5.75, 2.15), (8.85, 1.85), (11.65, 1.75), (14.3, 1.6))):
        for i in range(3):
            s = c+(i-1)*2.3
            pane(m, w, s, z, .98, h, DARK, .06)
            w.panel(s, z+h, 1.35, .24, "786f66", .07)
            if m.detail:
                w.panel(s, z-.16, 1.25, .16, "b5ab99", .08)
                w.panel(s, z+h*.5, .98, .09, SASH, .08)
                for q in (-.47, .47):
                    w.panel(s+q, z, .1, h, SASH, .08)
    if m.detail:
        # Terrace guard behind the old cornice.
        w.box(c, top+.85, w.length-.4, .06, .06, FRAME, -.5)
        for k in range(6):
            w.box(.3+(w.length-.6)*k/5, top, .06, .06, .85, FRAME, -.5)


def pool(m):
    """Glazed swimming hall between the two towers, and the low garden wing."""
    a, m1, l1, r0, r1, r2, r3 = up((-13.7, -8.0), (-5.8, 0), (-4.9, -.8),
        (2.3, 6.4), (-7.0, 15.5), (-13.2, 10.0), (-14.7, 11.4))
    hall = [WEST, P0, a, m1, l1, r0, r1, r2, r3]
    m.prism(hall, GROUND, POOL, STONE, glass("5b8fa2"))
    w = m.wall(WEST, P0)
    w.panel(w.length/2, 7.6, w.length, POOL-7.6, glass("6e9fae"), .05)
    w.box(w.length/2, POOL-.2, w.length, .3, .4, SCREEN)
    for k in range(3):
        s = w.length*(k+.5)/3
        w.panel(s, .3, 3.7, 6.3, DARK, .06)
        if m.detail:
            w.panel(s, 3.4, 3.7, .75, IRON, .1)
            for q in (-.6, .6):
                w.panel(s+q, .3, .09, 6.3, IRON, .09)
            w.panel(s, 5.0, 3.7, .7, glass("6fa09b"), .08)
    if m.detail:
        for k in range(1, 11):
            w.panel(w.length/2, 7.6+k*.6, w.length, .07, SCREEN, .09)
    # Roof glazing bars, square to Maiden Lane.
    far = m.wall(r3, WEST)
    for k in range(0, 6):
        s = .15+(w.length-.3)*k/5
        x, y = w.xy(s, -9)
        if m.detail or k in (0, 5):
            m.box(x, y, POOL+.02, .16, 17.6, .14, "b9d3da", w.angle, bottom=False)
    if m.detail:
        for d in (4.5, 9, 13.5):
            x, y = w.xy(w.length/2, -d)
            m.box(x, y, POOL+.03, w.length-.5, .12, .1, "b9d3da", w.angle, bottom=False)
    rear = up((13.2, 17.1), (7.1, 25.6), (1.4, 21.4), (.1, 23.0), (-6.2, 18.3), (-5.2, 17.1),
              (-7.0, 15.5), (2.3, 6.4), (3.2, 7.4), (2.5, 8.1), (9.8, 15.5), (10.8, 14.6))
    m.prism(rear, GROUND, REAR, CREAM, "a9a595")
    for x, y in ((-1.5, 15.2), (3.6, 19.8)):
        m.box(x, y, REAR, 3.2, 3.2, .6, GREEN, .79, bottom=False)


def build(m):
    podium(m)
    pool(m)
    shaft(m)
    crown(m)
