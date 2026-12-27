"""123 William Street, a stepped 1957 curtain-wall office block between two streets.

Plan axes: u runs north-east along William Street, v runs back toward Dutch Street.
"""
from art import (brick, circle, clear_glass, edges, glass, metal, pavers,
                 room_window, warm, window)

PLACE = dict(name="123 William Street", at=[-74.0071384, 40.7093251], angle=53.39,
             group="tower", view=[2, -8, 60, 18.25, 50, -106], detail=70,
             anchor=[0, 0, 103], replace=[[0, 0, 8, 8]])

U0, V0 = 16.65, 25.2             # survey corner to the placement point
BASE, BAND, ROOF, TOP = 10.2, 7.9, 92.1, 102.0
# Terrace position, roof height and office floors in each street-facing tier.
FRONT = [(0, 37.4, 8), (2.4, 44.2, 2), (4.3, 50.7, 2), (7.6, 65.0, 4), (9.4, 71.9, 2), (14.0, ROOF, 6)]
BACK = [(51.7, 38.6, 8), (50.6, 44.8, 2), (49.0, 51.2, 2), (45.6, 65.4, 4), (43.9, 72.1, 2), (38.8, ROOF, 6)]

spandrel = metal("4c5157")
rib = metal("77716a")
mullion = metal("aaa398")
granite = "897d74"
side = brick("b9af9e")
coping = "c9c5bb"
deck = "65676a"
bronze = metal("5d5145")
white = "e6e8e2"
panes = [glass(c) for c in ("40566a", "4d6578", "34485a", "5b7282")]


def at(u, v):
    return u-U0, v-V0


def plan(front, back):
    return [at(*p) for p in [(0, front), (39.2, front), (39.2, 24.5), (36.6, 24.5), (36.6, 28.8),
                             (30.6, 28.8), (30.6, back), (-4.8, back), (-4.8, 27.7), (0, 27.7)]]


def tier(rows, z):
    return next(v for v, top, _ in rows if z < top)


def block(m, u0, v0, u1, v1, z, h, tint, top=None):
    m.box((u0+u1)/2-U0, (v0+v1)/2-V0, z, u1-u0, v1-v0, h, tint, top=top, bottom=False)


def fin(m, wall, s, z, top, width, depth, tint):
    """An exposed three-sided mullion. Its back would never be visible."""
    a, b = s-width/2, s+width/2
    p = [wall.xy(a), wall.xy(a, depth), wall.xy(b, depth), wall.xy(b)]
    for q, r in zip(p, p[1:]):
        m.quad((*q, z), (*r, z), (*r, top), (*q, top), tint)


def curtain_wall(m, wall, z, top, floors, bays, seed):
    step, rise = wall.length/bays, (top-z)/floors
    for k in range(floors):
        sill = z+k*rise+1.2
        high = rise-1.42
        if not m.detail:
            wall.panel(wall.length/2, sill, wall.length, high, panes[0], .06)
        for j in range(bays):
            s = (j+.5)*step
            tint = room_window("5b6b78", *wall.pt(s, sill))
            occupied = tint == window("5b6b78")
            if not occupied:
                tint = panes[(j*7+k*11+j*k+seed) % 4]
            if occupied or m.detail:
                wall.panel(s, sill, step-.1, high, tint, .09)
            if m.detail:
                # Alternate operable sashes and irregular ribs in the metal spandrels.
                if (j+k) % 2:
                    wall.panel(s, sill+high*.42, step-.1, .1, mullion, .13)
                shift = ((j*5+k*3+j*k+seed) % 7-3)*.17
                wall.panel(s+shift, z+k*rise+.12, .16, .96, rib, .05)
        if m.detail:
            for h in (.02, 1.1):
                wall.panel(wall.length/2, z+k*rise+h, wall.length, .1, mullion, .11)
    for j in range(bays+1):
        s = min(max(j*step, .06), wall.length-.06)
        if m.detail:
            fin(m, wall, s, z, top, .11, .2, mullion)
        elif j % 2 == 0:
            wall.panel(s, z, .16, top-z, mullion, .13)


def body(m):
    levels = [BASE]+sorted({t for _, t, _ in FRONT+BACK})
    for z, top in zip(levels, levels[1:]):
        ring = plan(tier(FRONT, z), tier(BACK, z))
        for i, (a, b) in enumerate(edges(ring)):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), spandrel if i in (0, 6) else side)
    for rows, u0, u1, sign in ((FRONT, 0, 39.2, 1), (BACK, -4.8, 30.6, -1)):
        z = BASE
        for i, (v, top, floors) in enumerate(rows):
            a, b = at(u0, v), at(u1, v)
            wall = m.wall(a, b) if sign > 0 else m.wall(b, a)
            curtain_wall(m, wall, z, top, floors, 24 if sign > 0 else 22, i+(0 if sign > 0 else 9))
            lo, hi = sorted((v, v+sign*.34))
            block(m, u0, lo, u1, hi, top, .5, coping)
            if i < 5:
                end = rows[i+1][0]
                lo, hi = sorted((v, end))
                m.quad(*[(*at(*p), top) for p in ((u0, lo), (u1, lo), (u1, hi), (u0, hi))],
                       pavers("b7aa91") if sign > 0 and i == 4 else deck)
                for u in (u0, u1-.3):
                    block(m, u, lo+(.34 if sign > 0 else 0), u+.3, hi-(0 if sign > 0 else .34),
                          top, .5, coping)
            z = top


def side_windows(m):
    # Punched openings only where the party walls rise clear of their neighbours.
    walls = [((39.2, 0), (39.2, 24.5), 63), ((30.6, 28.8), (30.6, 51.7), 55),
             ((0, 27.7), (0, 0), 63), ((-4.8, 51.7), (-4.8, 27.7), 70)]
    floors = [50.7+3.575*k for k in range(4)]+[65.4+3.35*k for k in range(2)]+[72.1+3.33*k for k in range(6)]
    for a, b, clear in walls:
        wall = m.wall(at(*a), at(*b))
        for z in floors:
            if z < clear:
                continue
            for j in range(int(wall.length/3)):
                s = 1.8+j*3
                v = a[1]+s if b[1] > a[1] else a[1]-s
                if not tier(FRONT, z)+1.2 < v < tier(BACK, z)-1.2:
                    continue
                tint = room_window("5b6b78", *wall.pt(s, z))
                wall.panel(s, z+1.1, 1.45, 1.65, tint, .07)
                if m.detail:
                    wall.panel(s, z+.97, 1.65, .13, coping, .1)


def base(m):
    # Shop line behind granite piers, with a deeper double bay for the entrance.
    pitch, door = 39.2/7, (3, 5)
    u0, u1 = door[0]*pitch, door[1]*pitch
    outline = plan(1.0, 50.9)
    outline[1:1] = [at(u0, 1.0), at(u0, 5.0), at(u1, 5.0), at(u1, 1.0)]
    for i, (a, b) in enumerate(edges(outline)):
        tint = {0: "34363a", 1: white, 2: "4a4238", 3: white, 4: "34363a", 10: "34363a"}.get(i, granite)
        m.quad((*a, -1.5), (*b, -1.5), (*b, BAND), (*a, BAND), tint)
    band = plan(0, 51.7)
    m.sides(band, BAND, band, BASE, granite)
    # Soffits close the overhang above both sidewalks and the recessed entrance.
    for lo_u, hi_u, lo, hi in ((0, 39.2, 0, 1.0), (u0, u1, 1.0, 5.0), (-4.8, 30.6, 50.9, 51.7)):
        m.quad(*[(*at(*p), BAND) for p in ((lo_u, lo), (lo_u, hi), (hi_u, hi), (hi_u, lo))], "c4c0b5")
    m.quad(*[(*at(*p), .04) for p in ((u0, 0), (u1, 0), (u1, 5), (u0, 5))], pavers("9d958a"))
    for j in range(8):
        u = min(max(j*pitch, .6), 38.6)
        block(m, u-.6, 0, u+.6, 1.0, -1.5, BAND+1.5, white if j == 4 else granite, top=False)
        if j == 4 and m.detail:
            for z in (.35, 2.2, 4.1, 6.0):
                m.box(*at(u, .5), z, 1.24, 1.04, .06, bronze)
    shop = m.wall(at(0, 1.0), at(39.2, 1.0))
    for j in (0, 1, 2, 5, 6):
        s = (j+.5)*pitch
        shop.panel(s, .75, pitch-1.5, 3.4, warm("8f7d62") if j in (1, 5) else glass("394a55"), .06)
        shop.panel(s, 4.25, pitch-1.5, .8, bronze, .1)
        shop.panel(s, 5.15, pitch-1.5, 2.45, window("667078") if j == 6 else glass("475a68"), .06)
        if m.detail:
            for off in (-1.0, 1.0):
                shop.panel(s+off, .75, .09, 6.85, mullion, .14)
            shop.panel(s, .2, pitch-1.5, .5, metal("6f6c67"), .08)
    # Tall lobby screen, twin revolving doors and blank white-glass side panels.
    lobby = m.wall(at(u0, 5.0), at(u1, 5.0))
    lobby.panel(lobby.length*.68, .1, lobby.length*.6, 7.4, warm("b39a6b"), .06)
    lobby.panel(lobby.length*.18, .1, lobby.length*.34, 7.4, white, .06)
    if m.detail:
        for k in range(6):
            lobby.panel(lobby.length*(.38+.12*k), .1, .12, 7.4, bronze, .12)
        for z in (2.75, 5.2, 7.35):
            lobby.panel(lobby.length*.68, z, lobby.length*.6, .13, bronze, .14)
        for u in (u0+6.0, u0+8.9):
            x, y = at(u, 4.0)
            m.column(x, y, .05, .95, 2.45, clear_glass("9aa7a4"), 10, cap=False)
            m.column(x, y, 2.5, 1.05, .28, bronze, 12)
            m.box(x, y, .05, 1.8, .07, 2.4, bronze, .7)
            m.box(x, y, .05, .07, 1.8, 2.4, bronze, .7)
        for wall in (m.wall(at(u0, 1.0), at(u0, 5.0)), m.wall(at(u1, 5.0), at(u1, 1.0))):
            for z in (1.1, 2.1, 3.1, 4.3, 5.5, 6.7):
                wall.panel(2, z, 4, .06, bronze, .04)
        for u in range(5):
            for v in (1.7, 3.6):
                x, y = at(u0+1.2+u*2.2, v)
                m.quad(*[(px, py, BAND-.05) for px, py in circle(x, y, .15, 4)[::-1]], warm("ffe3b0"))
        street = m.wall(at(0, 0), at(39.2, 0))
        m.beam(street.pt(5*pitch, 7.1), street.pt(5*pitch, 10.6, 3.0), .06, metal("c5c6c4"))
        for j in range(8):
            street.panel(j*pitch if 0 < j < 7 else (.05 if j == 0 else 39.15), BAND, .06, BASE-BAND, "685f58", .04)
    m.light(*at((u0+u1)/2, 2.2), 3.2, 6, "ffd79b")
    # Dutch Street service side: granite piers, plain glazing and two loading doors.
    rear = m.wall(at(30.6, 50.9), at(-4.8, 50.9))
    pitch = rear.length/6
    for j in range(7):
        s = min(max(j*pitch, .55), rear.length-.55)
        rear.box(s, -1.5, 1.1, .8, BAND+1.5, granite, .4, top=None)
        if j < 6:
            s = (j+.5)*pitch
            load = j in (3, 4)
            rear.panel(s, .1 if load else .9, pitch-1.5, 4.2 if load else 3.4,
                       metal("747874") if load else glass("394a55"), .06)
            rear.panel(s, 5.0, pitch-1.5, 2.5, glass("475a68"), .06)
            if m.detail and load:
                for k in range(1, 9):
                    rear.panel(s, .1+k*.46, pitch-1.5, .05, "4f5351", .09)


def roof(m):
    m.cap(plan(14.0, 38.8), ROOF, deck)
    for u0, v0, u1, v1 in ((38.9, 14.34, 39.2, 20.1), (30.3, 32.0, 30.6, 38.46), (-4.8, 27.7, -4.5, 38.46),
                           (0, 14.34, .3, 27.7), (-4.5, 27.7, 0, 28.0)):
        block(m, u0, v0, u1, v1, ROOF, .5, coping)
    # Solid elevator penthouse, meeting the open cooling enclosure along one wall.
    house = [at(*p) for p in [(22.75, 20.1), (39.2, 20.1), (39.2, 24.5), (36.6, 24.5), (36.6, 28.8),
                              (30.6, 28.8), (30.6, 32.0), (22.75, 32.0)]]
    m.prism(house, ROOF, 101.9, side, cap=deck)
    block(m, 30.2, 25.6, 32.2, 27.4, 101.9, .7, "c1b397")
    # Well: outer faces, inner faces, rim and a floor below the rooftop fans.
    outer = [at(*p) for p in [(2.65, 20.2), (22.75, 20.2), (22.75, 32.8), (2.65, 32.8)]]
    inner = [at(*p) for p in [(3.05, 20.6), (22.35, 20.6), (22.35, 32.4), (3.05, 32.4)]]
    m.sides(outer, ROOF, outer, TOP, side)
    m.sides(inner[::-1], 96.0, inner[::-1], TOP, "807a70")
    m.cap(outer, TOP, coping, holes=[inner])
    m.cap(inner, 96.0, "45484b")
    block(m, 8.6, 23.3, 21.6, 29.7, 96.0, 4.3, metal("bfc3c3"))
    sides = 18 if m.detail else 8
    fans = [(10.8, 26.5, 1.85, 100.3), (15.1, 26.5, 1.85, 100.3), (19.4, 26.5, 1.85, 100.3),
            (5.9, 25.4, 1.75, 99.2)]
    block(m, 4.1, 23.6, 7.7, 27.2, 96.0, 3.2, metal("969c9d"))
    for u, v, r, z in fans:
        x, y = at(u, v)
        m.column(x, y, z, r, .6, metal("d5d7d3"), sides, cap="3b4145")
        if m.detail:
            for k in range(3):
                m.box(x, y, z+.62+.02*k, 2*r-.3, .2, .05, metal("b8bcba"), k*1.047, bottom=False)
            m.column(x, y, z+.72, .36, .16, metal("d5d7d3"), 8)
    if m.detail:
        for j in range(16):
            for v in (17.0, 36.0):
                u = 2+j*1.75
                block(m, u, v, u+.8, v+.6, ROOF, .4, "9ba0a1")
        for u, v, w, d in ((25, 22, 1.2, 1.2), (34, 22, 1.6, 1.0), (25.5, 29, 1.0, 1.0)):
            block(m, u, v, u+w, v+d, 101.9, .5, "a3a5a2")
        for u in (6, 8):
            block(m, u, 11.2, u+1.2, 12.0, 71.9, .5, "6e705c")


def build(m):
    base(m)
    body(m)
    side_windows(m)
    roof(m)
