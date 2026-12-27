"""A slim brick hotel with a pale canted upper volume above a folded glass podium."""
from math import hypot
from art import (along, brick, edges, glass, metal, pavers, rectangle,
                 room_window, warm, window)

PLACE = dict(name="215 Pearl Street", at=[-74.0063250, 40.7072303], angle=0,
             group="tower", detail=52, view=[2, -5, 70, 18.0, 50, 26],
             anchor=[0, 0, 129], replace=[[.5, -.9, 7, 7]])

# Municipal footprint, counterclockwise. B is the Pearl and Platt corner.
A, B, C = (6.45, 16.16), (21.36, 1.32), (4.0, -8.0)
D, E, F = (-9.47, -16.33), (-20.0, -2.15), (-12.8, 2.8)
FOOT = [E, D, C, B, A, F]

GROUND, FLOOR = -2.5, 2.95
LOW, SPLIT, LAST = 24.0, 24.0+17*2.95, 118.6     # brick rooms, pale rooms, last slab
NE_TOP, SW_TOP, TOP = 120.7, 122.7, 128.6
DECK, PODIUM = 21.7, 22.9

BRICK, BASE = brick("84695a"), brick("7f5a49")
PALE, PALE_TRIM = "b7b9b5", "979b98"
STONE, LOUVER = "b9ad9c", metal("5d5a57")
FRAME = metal("4d5c60")
GLAZING = glass("57868a")
ROOM = "46606c"


def inset(ring, d):
    """Offset a convex counterclockwise ring inward."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        dx, dy = (u-x)/n, (v-y)/n
        lines.append((x-dy*d, y+dx*d, dx, dy))
    out = []
    for (x, y, a, b), (u, v, c, e) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t, y+b*t))
    return out


def hollow(m, ring, z, floor, top, thick, paints, rim, deck):
    """Parapet or plant screen, open to the sky, with one deck inside it."""
    if not isinstance(paints, list):
        paints = [paints]*len(ring)
    for (a, b), paint in zip(edges(ring), paints):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
    inner = inset(ring, thick)
    m.sides(inner[::-1], floor, inner[::-1], top, rim)
    m.cap(ring, top, rim, [inner[::-1]])
    m.cap(inner, floor, deck)


def room(m, w, s, z, trim, width=1.3, height=1.55):
    if m.detail:
        w.panel(s, z-.1, width+.26, height+.2, trim, .05)
        w.box(s, z-.16, width+.3, .16, .1, trim, .09)
    w.panel(s, z, width, height, room_window(ROOM, *w.pt(s, z)), .1)


def glazed(m, w, z, top, lines, seed=0, bay=1.75, lit=0):
    """Podium glass. A few separate interior bays stay lit at both scales."""
    n = max(1, round(w.length/bay))
    step = w.length/n
    w.panel(w.length/2, z, w.length, top-z, GLAZING, 0)
    levels = [z]+lines+[top]
    for j, (a, b) in enumerate(zip(levels, levels[1:])):
        if b-a > 2:
            for i in range(n):
                if (i*5+j*3+seed) % 10 < lit:
                    w.panel(step*(i+.5), a+.08, step-.16, b-a-.16, window("8c9b91"), .03)
    if m.detail:
        for i in range(n+1):
            w.panel(min(w.length-.045, max(.045, i*step)), z, .09, top-z, FRAME, .07)
        for a in lines:
            w.panel(w.length/2, a-.045, w.length, .09, FRAME, .09)


def louver(m, w, z, h, s=None, width=None):
    s, width = w.length/2 if s is None else s, width or w.length
    w.panel(s, z, width, h, LOUVER, .1)
    if m.detail:
        for i in range(1, 5):
            w.panel(s, z+h*i/5, width, .07, "85807a", .13)


def podium(m, west, east):
    left, right, side = m.wall(D, C), m.wall(C, B), m.wall(B, east)
    blank = m.wall(west, D)
    blank.panel(blank.length/2, GROUND, blank.length, PODIUM-GROUND, "aaa8a4", 0)
    door, end = 5.2, left.length            # stepped entrance on Pearl Street
    left.panel(door/2, GROUND, door, 7.2-GROUND, STONE, 0)
    for w, seed in ((left, 2), (right, 5), (side, 1)):
        glazed(m, w, 8.9, 19.5, [10.1, 13.6, 14.8, 18.3], seed, lit=4)
        for z, h in ((7.2, 1.7), (19.5, 1.25)):      # solid backing for louvers
            w.panel(w.length/2, z, w.length, h, "55534f", 0)
        louver(m, w, 19.5, 1.25)
        glazed(m, w, 20.75, PODIUM, [], seed)
        if w is not left:
            louver(m, w, 7.2, 1.7)
            w.panel(w.length/2, GROUND, w.length, .35-GROUND, "4c4f50", 0)
            glazed(m, w, .35, 7.2, [3.35], seed+3, bay=2.2, lit=3)
    louver(m, left, 7.2, 1.7, door/2, door)
    # Blank fascia, coffered recess and two broad piers.
    left.panel((door+end)/2, 7.2, end-door, 1.7, STONE, .1)
    mid, wide, deep = (door+end)/2, end-door, 3.2
    near = [left.xy(door), left.xy(end), left.xy(end, -deep), left.xy(door, -deep)]
    m.quad(*[(*p, 7.2) for p in near[::-1]], "d2b58a")
    m.quad((*near[1], GROUND), (*near[2], GROUND), (*near[2], 7.2), (*near[1], 7.2), GLAZING)
    m.quad((*near[3], GROUND), (*near[0], GROUND), (*near[0], 7.2), (*near[3], 7.2), STONE)
    left.panel(mid, GROUND, wide, 7.2-GROUND, STONE, -deep)
    left.panel(mid, 1.1, 4.7, 5.6, warm("c9a877"), .06-deep)
    for s in (mid-3.3, mid+3.3):
        left.box(s, GROUND, 1.25, 1.2, 7.2-GROUND, STONE, -.62, False)
    for i in range(6 if m.detail else 1):
        h = .18*(i+1) if m.detail else 1.0
        d = deep-.45-.36*i if m.detail else 2.0
        left.box(mid, GROUND, 5.2, d, h-GROUND, "8f918d", d/2-deep)
    if m.detail:
        for s in (.05, 1.95, 3.6, 5.1):
            left.panel(s, 0, .05, 7.2, "82796d", .03)
        for z in (1.8, 3.6, 5.4):
            left.panel(door/2, z, door, .05, "82796d", .03)
        left.panel(2.8, .1, 1.35, 2.45, metal("8d9293"), .06)
        for s in (mid-1.2, mid, mid+1.2):
            left.panel(s, 1.1, .1, 5.6, FRAME, .12-deep)
        left.panel(mid, 3.7, 4.7, .22, STONE, .13-deep)
        for s in (mid-2.4, mid+2.4):
            m.beam(left.pt(s, 1.0, -.5), left.pt(s, 2.05, -2.5), .045, metal("b9bebd"), 4)
        for s in (mid-3.3, mid+3.3):
            left.panel(s, 3.0, .2, .4, warm("e3b06a"), .02)
        right.box(right.length*.63, .15, 2.1, .12, 3.1, metal("a4acab"), .1)
    left.model.light(*left.pt(mid, 5.8, -1.2), 6, "ffc98a")
    # Terrace over the glazed wing, behind its glass guard.
    deck = [west, D, C, B, east]
    inner = inset(deck, .28)
    m.cap(deck, PODIUM, metal("8f9998"), [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], PODIUM, "9b9c97")
    m.cap(inner, DECK, pavers("c4bcab"))


def build(m):
    west, east = along(E, D, .65), along(A, B, .62)
    pearl = m.wall(west, east)
    length = pearl.length

    def p(s, d):
        return pearl.xy(s, -d)

    # The upper Platt Street face overhangs the lower brick wall slightly.
    east2 = pearl.xy(length+.7)
    north2 = (A[0]+.7*pearl.cs, A[1]+.7*pearl.sn)
    base = [west, east, A, F, E]
    tower = [west, east2, north2, F, E]
    ledge = 17.0
    podium(m, west, east)
    m.prism(base, GROUND, ledge, BASE, cap=False)
    m.prism(tower, ledge, LAST, BRICK, cap=False, bottom=True)

    # Pale wedge: flush at the west and projecting toward Platt Street.
    u0, u1 = pearl.xy(0, .12), pearl.xy(length+.7, 1.75)
    t = 23.2/length
    um = along(u0, u1, t)
    m.prism([u0, u1, east2, west], SPLIT, LAST, PALE, cap=False, bottom=True)
    back = along(F, north2, .66)
    for w in (m.wall(E, west), m.wall(F, E)):
        w.panel(w.length/2, SPLIT, w.length, LAST-SPLIT, PALE, .1)

    # Higher western parapet and the lower planted terrace beside Platt Street.
    hollow(m, [um, u1, east2, north2, back], LAST, 119.1, NE_TOP, .32,
           [PALE, PALE, BRICK, BRICK, PALE], "b9bab4", pavers("d5d1c5"))
    hollow(m, [u0, um, back, F, E], LAST, 121.3, SW_TOP, .32,
           [PALE, PALE, BRICK, PALE, PALE], "b9bab4", "b8b6ae")

    # Staggered plant screens leave the tanks and cooling cells open above.
    screen = "a09f98"
    hollow(m, [p(.9, 2.7), p(7.4, 2.7), p(7.4, 10.8), p(.9, 10.6)],
           121.3, 122.2, TOP, .28, screen, "aaa9a1", "50514e")
    hollow(m, [p(7.4, 3.2), p(22.5, 3.2), p(22.5, 8.7), p(7.4, 8.7)],
           121.3, 122.2, 127.4, .28, screen, "aaa9a1", "50514e")
    n = 14 if m.detail else 8
    for d in (4.75, 8.65):
        x, y = p(4.15, d)
        m.column(x, y, 122.2, 1.78, 4.5, "927055", n, cap=False)
        m.column(x, y, 126.7, 1.88, 1.3, "a58a6c", n, upper=0)
        if m.detail:
            for z in (123.1, 124.1, 125.1, 126.1):
                m.column(x, y, z, 1.82, .09, "5f5148", n, cap=False)
    for s in (10.2, 15.3, 20.1):
        x, y = p(s, 5.95)
        m.box(x, y, 122.2, 3.3, 3.5, 3.3, metal("8c9da5"), pearl.angle, bottom=False)
        if s < 20:
            m.column(x, y, 125.5, 1.4, .5, metal("a9b5b9"), n, cap="394247")
            if m.detail:
                for a in (0, 1.5708):
                    m.box(x, y, 126.03, 2.7, .22, .1, "c0c8c9", pearl.angle+a)
        elif m.detail:
            for i in (-1, 0, 1):
                m.box(*p(s+i, 5.95), 125.5, .5, 2.8, .4, "abb1b0", pearl.angle)
    for s in (12.75, 17.8):
        m.box(*p(s, 5.95), 122.2, .22, 4.9, 5, screen, pearl.angle, bottom=False)

    # Hotel windows. Broad solid brickwork separates the last bay at the corner.
    columns = [1.9+3.55*i for i in range(7)]
    for j in range(17):
        z = LOW+.75+j*FLOOR
        for s in columns:
            room(m, pearl, s, z, "655047")
        room(m, pearl, length-.9, z, "655047", .85)
    pale = m.wall(u0, u1)
    for j in range(15):
        z = SPLIT+.75+j*FLOOR
        for s in columns+[28.4, 32.1]:
            room(m, pale, s, z, "777d7d")
        if m.detail:
            pale.panel(pale.length/2, z-.75, pale.length, .055, PALE_TRIM, .03)
    platt, lower = m.wall(east2, north2), m.wall(east, A)
    for j in range(32):
        z = LOW+.75+j*FLOOR
        for k in range(3):
            room(m, platt, platt.length*(k+.5)/3, z, "655047")
    for j, z in enumerate((5.8, 9.6, 13.2)):
        for k in range(3):
            if (j+k) % 4 != 3:
                room(m, lower, lower.length*(k+.5)/3, z, "5e3b31", 1.25, 1.9)
    for k in range(3):
        room(m, platt, platt.length*(k+.5)/3, 18.6, "655047", 1.25, 2.6)
    if m.detail:
        lower.panel(lower.length*.72, .1, 2.6, 3.0, metal("777d7c"), .06)
    # The rear only opens above the adjoining hotel.
    rear = m.wall(north2, F)
    for j in range(26, 32):
        for k in range(5):
            room(m, rear, rear.length*(k+.5)/5, LOW+.75+j*FLOOR, "655047")

    # Private-looking terrace bays and low furnishings on both open roofs.
    for s in (6.3, 13.1, 20.0, 27.0):
        pearl.box(s, DECK, .16, 4.6, 1.75, "a9977c", 2.4)
    if m.detail:
        for s in (3.4, 9.8, 16.6, 23.5, 30.5):
            pearl.box(s, DECK, 2.0, .7, .55, "8a735b", 3.9)
            pearl.box(s+1.8, DECK, .7, .7, .75, "69775b", 1.2)
        for s in (25.7, 28.4, 31.1):
            m.box(*p(s, 1.3), 119.1, 1.7, .65, .65, "71805f", pearl.angle)
        for s in (26.3, 29.4):
            m.box(*p(s, 5.7), 119.1, 1.8, .8, .5, "77736a", pearl.angle)
