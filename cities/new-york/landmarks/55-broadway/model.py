"""One Exchange Plaza. Brown brick and ribbon windows between Broadway and Trinity Place."""
from math import cos, sin, pi
from art import brick, glass, metal, pavers, room_window, warm

# +X runs from Trinity Place to Broadway, +Y toward Exchange Alley.
PLACE = dict(name="55 Broadway", at=[-74.01304, 40.70687], angle=-29.84,
             group="tower", detail=85, view=[0, 0, 74, 18.05, 57, 74],
             anchor=[4, 0, 128.6], replace=[[.25, -1.2, 8, 8]])

BRICK = brick("a98f78")
DEEP = brick("7a6152")
TILE = brick("b99e84")
SOLDIER = "c0a58c"
SOFFIT = "d8cfc0"
PANE = glass("4b6675")
FRAME = metal("2c3338")
BRONZE = metal("3b3431")
STEEL = metal("a9b0b1")
GRAVEL = "b3a28d"

BASE = -1.6          # below the falling street on Trinity Place
FLOOR, STEP = 10.9, 3.7
ROOF, PARAPET = 121.9, 122.9
WING, WING_TOP = 25.6, 26.6
CORE_TOP = 128.6
WEST, SOUTH, NORTH, PARTY = -11.15, -9.11, 7.4, -11.75
# The service core steps out where the three lift banks end.
CORE = [(-2.4, PARTY), (23.75, PARTY), (23.75, 1.4), (15.2, 1.4), (15.2, -3), (-2.4, -3)]


def turn(x, y, r, start, n):
    """Quarter turn, counterclockwise. x and y are the arc's centre."""
    return [(x+r*cos(start+pi/2*i/n), y+r*sin(start+pi/2*i/n)) for i in range(n+1)]


def tower_path(n, low=False, d=0):
    r = 1.9
    path = [(23.75, SOUTH+d)]
    path += turn(31.72-r, SOUTH+r, r-d, -pi/2, n)
    path += turn(32.4-r, NORTH-r, r-d, 0, n)
    path += turn(WEST+r, NORTH-r, r-d, pi/2, n)
    if not low:
        path += turn(WEST+r, SOUTH+r, r-d, pi, n) + [(-2.4, SOUTH+d)]
    return path


def wing_path(n, d=0):
    r = 1.8
    return ([(WEST-d, 5.5)] + turn(WEST-r, 12.05-r, r-d, 0, n) +
            turn(-27.9+r, 12.05-r, r-d, pi/2, n) + [(-27.9+d, PARTY)])


def ribbon(m, outer, inner, z, top, tint, shelves=True):
    """An open band of wall, with returns only where they can be seen."""
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        if shelves:
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), SOLDIER)
            m.quad((*c, z), (*d, z), (*b, z), (*a, z), FRAME)


def openings(m, path):
    """Pane centres. Long walls divide at the same 1.46 m module as the ends."""
    result = []
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        if w.length < .1:
            continue
        n = max(1, round(w.length/1.46))
        result += [(w, (i+.5)*w.length/n, w.length/n) for i in range(n)]
    return result


def panes(m, path, floors):
    for w, s, bay in openings(m, path):
        for f in floors:
            z = FLOOR+f*STEP+1
            paint = room_window("8b9fa4", *w.pt(s, z))
            occupied = paint.kind == 67
            shade = (round(s*17)+f*29+round(w.a[1]*7))%9
            if occupied:
                w.panel(s, z, bay-.1, 1.72, paint, .025)
            elif m.detail and shade < 2:
                # Drawn blinds and pale sky reflections.
                w.panel(s, z+.35*shade, bay-.1, 1.72-.35*shade,
                        glass("82969d" if shade else "6b8591"), .025)


def mullions(m, path, z, top, width=.09):
    for w, s, bay in openings(m, path):
        w.panel(s-bay/2, z, width, top-z, FRAME, .05)


def well(m, outer, inner, floor, top, tint, deck):
    """A flat roof behind a parapet."""
    m.cap(outer, top, SOLDIER, holes=[inner])
    m.sides(inner[::-1], floor, inner[::-1], top, tint)
    m.cap(inner, floor, deck)


def tower(m):
    n = 4 if m.detail else 3
    low, high = tower_path(n, True), tower_path(n)
    low_in, high_in = tower_path(n, True, .16), tower_path(n, False, .16)
    split = FLOOR+4*STEP-1
    ribbon(m, low_in, low_in, 9.8, split, PANE, False)
    ribbon(m, high_in, high_in, split, ROOF, PANE, False)
    for f in range(30):
        z = FLOOR+f*STEP
        out, inside = (low, low_in) if f < 4 else (high, high_in)
        bottom = 9.7 if not f else z-1
        ribbon(m, out, inside, bottom, z+1, DEEP if f in (28, 29) else BRICK, m.detail)
        if m.detail:
            for a, b in zip(out, out[1:]):
                w = m.wall(a, b)
                w.panel(w.length/2, bottom, w.length, .2, SOLDIER, .018)
    panes(m, low_in, range(4))
    panes(m, high_in, range(4, 30))
    ribbon(m, high, high_in, ROOF-.98, PARAPET, BRICK, m.detail)
    if m.detail:
        mullions(m, low_in, 11.8, split)
        mullions(m, high_in, split, ROOF-.9)
    rim, inner = high, tower_path(n, False, .38)
    well(m, rim, inner, ROOF, PARAPET, BRICK, GRAVEL)
    soffit = (low_in if m.detail else low) + [(WEST, SOUTH)]
    m.cap(soffit[::-1], 9.7, SOFFIT)


def core(m):
    m.sides(CORE, BASE, CORE, CORE_TOP, BRICK)
    inner = [(-2.05, -11.4), (23.4, -11.4), (23.4, 1.05), (15.55, 1.05), (15.55, -3.35), (-2.05, -3.35)]
    well(m, CORE, inner, 124.6, CORE_TOP, BRICK, "8d867d")
    # A reduced version of the darker brick courses on the blank wall.
    south = m.wall(CORE[0], CORE[1])
    marks = [(3.4, 111.6, 6.8, 1.7), (8.5, 102.5, 3.4, 8.2), (9.4, 92, 1.3, 10.5)]
    if m.detail:
        marks += [(12.2, 105, 4, 1.7), (9.4, 88.2, 1.3, 1.6), (9.4, 84.1, 1.3, 1.6), (9.4, 80, 1.3, 1.6)]
    for mark in marks:
        south.panel(*mark, DEEP, .04)
    m.wall((-2.4, SOUTH), CORE[0]).panel(1.32, 111.6, 2.64, 1.7, DEEP, .04)

    # Tank and twin-cell cooling tower inside the high brick screen.
    sides = 16 if m.detail else 8
    m.column(.8, -9, 124.6, 2.15, 5.2, STEEL, sides, cap=False)
    m.column(.8, -9, 129.8, 2.3, .9, "b9bbb7", sides, upper=0)
    m.box(9.9, -8.4, 124.6, 9.8, 4.1, 9.6, "b8bbb7", top="a4a9a6", bottom=False)
    for x in (7.5, 12.3):
        m.column(x, -8.4, 134.2, 1.75, .6, STEEL, sides, cap="3e4649")
        if m.detail:
            for i in range(3):
                m.box(x, -8.4, 134.82, 3.2, .3, .06, STEEL, i*pi/3, bottom=False)
            m.column(x, -8.4, 134.82, .34, .1, STEEL, 8)
    if m.detail:
        for z in (126, 128, 130, 132):
            for y, side in ((-10.5, 1), (-6.3, -1)):
                m.box(9.9, y, z, 9.4, .1, .9, "6d7674", bottom=False)
        m.box(18.6, -1.2, 124.6, 2.6, 2, 1.7, STEEL, bottom=False)
        m.box(19.6, -8.6, 124.6, 2, 1.4, 1.2, "7f9a8c", bottom=False)
    for x in (-.7, 4, 10.6):
        m.box(x, .6, ROOF, 3.6, 2.1, 2.6, STEEL, top="c0c5c4", bottom=False)
        if m.detail:
            m.box(x, .6, ROOF+2.6, 2.7, 1.3, .16, "59646a", bottom=False)
    if m.detail:
        # Window-washing carriage at the Exchange Alley parapet.
        m.box(24, 5.6, ROOF, 4.4, .9, .7, STEEL, bottom=False)
        for x in (22.3, 25.7):
            m.beam((x, 5.6, ROOF+.7), (x, 7.8, ROOF+2.1), .09, STEEL, 4)


def wing(m):
    n = 4 if m.detail else 3
    path, inside = wing_path(n), wing_path(n, .16)
    ribbon(m, inside, inside, 5.1, WING, PANE, False)
    bands = [(5, 6.9)] + [(FLOOR+f*STEP-1, FLOOR+f*STEP+1) for f in (1, 2, 3)]
    bands.append((FLOOR+4*STEP-1, WING_TOP))
    for z, top in bands:
        ribbon(m, path, inside, z, top, BRICK, m.detail)
        if m.detail:
            for a, b in zip(path, path[1:]):
                w = m.wall(a, b)
                w.panel(w.length/2, z, w.length, .2, SOLDIER, .018)
    panes(m, inside, (1, 2, 3))
    if m.detail:
        mullions(m, inside, 6.8, 24.7)
        for z in (9.1, 11.3):
            for a, b in zip(inside, inside[1:]):
                w = m.wall(a, b)
                w.panel(w.length/2, z, w.length, .1, FRAME, .055)
    # Occupied rooms behind the double-height glazing, not a continuous strip.
    for i, (w, s, bay) in enumerate(openings(m, inside)):
        if i % 7 == 3:
            w.panel(s, 7 if i % 2 else 9.25, bay-.1, 1.95, warm("a7a28f"), .03)
    # Blank party wall beside the low houses.
    m.wall((-27.9, PARTY), (-2.4, PARTY)).panel(12.75, BASE, 25.5, WING_TOP-BASE, BRICK, 0)
    m.wall((-23.3, PARTY+.12), (-27.9, PARTY+.12)).panel(2.3, BASE, 4.6, 5-BASE, BRICK, 0)
    m.cap(path + [(-2.4, PARTY), (-2.4, SOUTH), (WEST, SOUTH)], WING, "918a80")
    # The parapet follows the outside walls and stops at the tower.
    outer = path + [(-2.4, PARTY)]
    inner = wing_path(n, .38)
    inner = inner[:-1] + [(-27.52, PARTY+.35), (-2.4, PARTY+.35)]
    for a, b, c, d in zip(outer, outer[1:], inner, inner[1:]):
        m.quad((*a, WING_TOP), (*b, WING_TOP), (*d, WING_TOP), (*c, WING_TOP), SOLDIER)
        m.quad((*d, WING), (*c, WING), (*c, WING_TOP), (*d, WING_TOP), BRICK)
    soffit = (inside if m.detail else path) + [(WEST, PARTY)]
    m.cap(soffit[::-1], 5, SOFFIT)


def column(m, x, y, top, r=.78):
    sides = 14 if m.detail else 7
    m.column(x, y, BASE, r, top-BASE, TILE, sides, cap=False)
    if m.detail:
        m.column(x, y, BASE, r+.13, 2.5, TILE, sides)


def screen(m, path, z, top, tiers, step, frame):
    """Recessed ground-floor glass, with an even frame and curved corners."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, glass("71868a"), 0)
        if m.detail:
            count = max(1, round(w.length/step))
            for i in range(count):
                w.panel(i*w.length/count, z, .12, top-z, frame, .06)
            for level in tiers:
                w.panel(w.length/2, level, w.length, .14, frame, .07)


def base(m):
    n = 4 if m.detail else 2
    # Broadway lobby, set behind the tower's round brick columns.
    lobby = ([(23.75, -7.3)] + turn(26, -5.8, 1.5, -pi/2, n) +
             turn(26, 2.6, 1.5, 0, n) + [(WEST, 4.1)])
    screen(m, lobby, BASE, 9.7, (.72, 3.7, 6.7), 2.1, FRAME)
    front = m.wall((27.5, -5.8), (27.5, 2.6))
    for i in range(4):
        front.panel((i+.5)*2.1, 3.85, 1.9, 2.75, warm("d9c08f"), .04)
    if m.detail:
        for y in (-4.3, -1.7):
            m.column(27.6, y, BASE, 1.12, 5, glass("52636a"), 14, cap=FRAME)
            m.column(27.6, y, 3.4, 1.18, .42, STEEL, 14)
    for x, y in ((30.6, -7.6), (30.9, -.9), (31, 5.8), (23.2, 6), (15.4, 6),
                 (7.6, 6), (-.2, 6), (-8, 6)):
        column(m, x, y, 9.7)

    # Trinity Place shops and garage, one level lower on the slope.
    shops = [(WEST, 7.7)] + turn(-21.8, 6.2, 1.5, pi/2, n) + [(-23.3, PARTY)]
    screen(m, shops, BASE, 5, (), 2.1, BRONZE)
    for a, b in zip(shops, shops[1:]):
        w = m.wall(a, b)
        for z, h in ((BASE, 1.3), (2, .75), (4.25, .75)):
            w.panel(w.length/2, z, w.length, h, BRONZE, .08)
    side = m.wall(shops[-2], shops[-1])
    side.panel(14.2, BASE, 5, 5.8, "524d49", .11)
    side.panel(3.2, 2.85, 1.9, 1.3, warm("cdb78c"), .1)
    side.panel(7.4, -.2, 1.9, 2.1, warm("cdb78c"), .1)
    for y in (-10.2, -3.8, 2.6, 9):
        column(m, -26.7, y, 5)
    for x in (-20.2, -13):
        column(m, x, 10.9, 5)
    for x, y, z in ((29.5, -4, 9.2), (29.5, 3, 9.2), (-25, 5, 4.6), (-25, -5, 4.6)):
        m.light(x, y, z, 6, "ffd09a")


def flags(m):
    red, white, blue = "ab3440", "eeece5", "2f4168"
    for y in (-5.4, 4.6):
        x = 31.85 if y < 0 else 32.35
        foot, tip = (x, y, 10.3), (x+2.8, y, 13.6)
        m.beam(foot, tip, .065, STEEL, 5 if m.detail else 3)
        # The field hangs from the outer half of the staff.
        def at(u, v):
            wave = .16*sin(u*5+v*2)
            return (x+2.65-v*1.12, y+u*2.2+wave, 13.42-v*1.33-u*.75)
        stripes, folds = (7, 4) if m.detail else (3, 1)
        for i in range(stripes):
            for j in range(folds):
                u, v = j/folds, i/stripes
                U, V = (j+1)/folds, (i+1)/stripes
                field = u < .4 and v < .5 if m.detail else False
                tint = blue if field else white if i % 2 else red
                a, b, c, d = at(u, v), at(U, v), at(U, V), at(u, V)
                m.quad(a, b, c, d, tint)
                m.quad(d, c, b, a, tint)
        if not m.detail:
            a, b, c, d = at(0, 0), at(.4, 0), at(.4, .5), at(0, .5)
            e = .04
            m.quad(*[(p[0]+e, p[1], p[2]+e) for p in (a, b, c, d)], blue)
            m.quad(*[(p[0]-e, p[1], p[2]-e) for p in (d, c, b, a)], blue)


def build(m):
    base(m)
    core(m)
    wing(m)
    tower(m)
    flags(m)
    if m.detail:
        with m.drape():
            m.cap([(23.75, -9), (31.6, -9), (32.2, 7.3), (WEST, 7.3), (WEST, 11.9),
                   (-27.8, 11.9), (-27.8, -11.6), (WEST, -11.6), (WEST, 0), (23.75, 0)],
                  .05, pavers("a89c8f"))
