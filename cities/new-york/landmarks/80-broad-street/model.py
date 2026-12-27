"""Maritime Exchange Building, 80 Broad Street. Local metres from the survey anchor."""
from math import pi
from art import ashlar, brick, glass, metal, room_window, window

PLACE = dict(name="Maritime Exchange Building", at=[-74.0118674, 40.7043212], angle=0,
             group="building", view=[3, 0, 86, 18.3, 47, -98], detail=60,
             replace=[[0, 0, 6, 6]])

STONE = ashlar("dccfbf")
BRICK = brick("cfc6bc")
PIER = "d9d5cf"
SPANDREL = "656266"
TRIM = "ddd3c7"
ROOF = "b9b1a4"
GRANITE = metal("292a2f")
FRAME = metal("393a3e")
BRONZE = metal("8c8f92")
STEEL = metal("9aa3a7")
PANE = "566873"

# City footprint. The Broad Street wall leans 3.4 degrees from north.
SW, W, NW = (-14.9, -19.2), (-15.6, .3), (-15.8, 15.8)
NOTCH, N = (-7.8, 15.4), (-7.5, 21.1)
COURT_X, COURT_S, COURT_N = 3.3, -7.3, 5.5

# Base and top height, distance behind Broad Street, floors. Lidar roof decks.
TIERS = [(27.8, 53.9, 0, 8), (53.9, 57.2, 2.6, 1), (57.2, 70.6, 2.6, 4),
         (70.6, 84.1, 5.25, 4), (84.1, 97.5, 7.95, 4), (97.5, 111, 10.7, 4)]
BUMPS = [(-18.1, -11), (8.6, 15.9)]
WINGS = [(-19.4, 0), (-15.9, 1), (-13.1, 1), (-9, 0),
         (7.3, 0), (10.8, 1), (13.7, 1), (17.6, 0)]
COURT = [COURT_S+(COURT_N-COURT_S)*(i+.5)/6 for i in range(6)]
SOUTH_COLUMNS = [(1.41+2.82*i, {2: 1, 3: 1, 4: 1, 7: 2, 8: 2}.get(i, 0)) for i in range(10)]
NORTH_COLUMNS = [(1.4+2.88*i, {2: 1, 3: 1, 5: 2, 6: 2}.get(i, 0)) for i in range(8)]


def east(y, d=0):
    return 13.3+(y+21)*2.4/40.9-d


def south(x):
    return -19.2-1.8*(x+14.9)/28.2


def north(x):
    return 21.1-1.2*(x+7.5)/23.2


def corners(d):
    x = 13.35-d
    z = 15.65-d
    return (east(south(x), d), south(x)), (east(north(z), d), north(z))


def windows(m, wall, columns, z, rise, floors, low=0, width=1.4, strips=True, hidden=False):
    """Same panes and occupied rooms at both scales. Fine joinery is near only."""
    for s, kind in columns:
        if not .9 < s < wall.length-.75:
            continue
        first = next((i for i in range(floors) if z+i*rise >= low), floors)
        if first == floors:
            continue
        if kind == 1 and strips:
            wall.panel(s, z+first*rise+.45, width+.18, (floors-first)*rise-.5, SPANDREL, .07)
        for i in range(first, floors):
            sill = z+i*rise+.85
            pane = room_window(PANE, *wall.pt(s, sill))
            # Far away, skip dark panes in the narrow gap behind the building.
            if hidden and not m.detail and pane == glass(PANE):
                continue
            wall.panel(s, sill, width, 2.02, pane, .16)
            if m.detail:
                wall.panel(s, sill+.97, width, .1, FRAME, .23)
                if kind != 1:
                    wall.panel(s, sill-.17, width+.24, .17, TRIM, .2)
        if kind == 2 and m.detail:
            for side in (-1, 1):
                wall.panel(s+side*(width/2+.16), z+first*rise+.3, .17,
                           (floors-first)*rise-.4, TRIM, .12)


def parapet(m, a, b, z, height=1.25, tint=STONE):
    wall = m.wall(a, b)
    m.box(*wall.xy(wall.length/2, -.19), z, wall.length, .38, height, tint,
          wall.angle, TRIM, bottom=False)
    return wall


def masonry(m, a, b, z, top, returned=0, first=False):
    """A side wall with the limestone front wrapped around its street end."""
    wall = m.wall(a, b)
    if not returned:
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), BRICK)
        return wall
    c = wall.xy(returned if first else wall.length-returned)
    m.quad((*a, z), (*c, z), (*c, top), (*a, top), STONE if first else BRICK)
    m.quad((*c, z), (*b, z), (*b, top), (*c, top), BRICK if first else STONE)
    return wall


def flip(wall, columns):
    return [(wall.length-s, kind) for s, kind in columns]


def west_side(m, z, top, floors):
    rise = (top-z)/floors
    a = masonry(m, NW, W, z, top)
    windows(m, a, [(1.8+3.0*i, 0) for i in range(5)], z, rise, floors, 5, hidden=top < 72)
    b = masonry(m, W, SW, z, top)
    windows(m, b, [(1.7+3.2*i, 0) for i in range(6)], z, rise, floors, 17.5, hidden=top < 72)
    notch = masonry(m, NOTCH, NW, z, top)
    windows(m, notch, [(2.1, 0), (5.7, 0)], z, rise, floors, 9)
    masonry(m, N, NOTCH, z, top)


def broad_columns(wall, a, columns):
    return [((y-a[1])/wall.cs if abs(wall.cs) > .9 else (y-a[1])/wall.sn, kind)
            for y, kind in columns]


def base(m):
    se, ne = (13.3, -21), (15.7, 19.9)
    rise = 3.32
    m.cap([SW, se, ne, N, NOTCH, NW, W], 27.8, ROOF)
    front = m.wall(se, ne)
    m.quad((*se, 0), (*ne, 0), (*ne, 27.8), (*se, 27.8), STONE)
    s_wall = masonry(m, SW, se, 0, 27.8, 3.3)
    windows(m, s_wall, SOUTH_COLUMNS, 4.55, rise, 7, 11, strips=False)
    n_wall = masonry(m, ne, N, 0, 27.8, 3.3, True)
    windows(m, n_wall, flip(n_wall, NORTH_COLUMNS), 4.55, rise, 7, 7, strips=False)
    west_side(m, 4.55, 27.8, 7)
    for a, b in ((NW, W), (W, SW), (NOTCH, NW), (N, NOTCH)):
        m.quad((*a, 0), (*b, 0), (*b, 4.55), (*a, 4.55), BRICK)

    # Fourteen front bays. Two-storey openings flank the entrance.
    wings = broad_columns(front, se, WINGS)
    court = broad_columns(front, se, [(y, 0) for y in COURT])
    everyone = wings[:4]+court+wings[4:]
    windows(m, front, everyone, 4.55+2*rise, rise, 3, strips=False)
    windows(m, front, wings, 4.55+5*rise, rise, 2)
    windows(m, front, [(s, 1) for s, _ in court], 4.55+5*rise, rise, 2)
    windows(m, front, [court[1], court[4]], 4.55, rise, 2)
    for s, _ in wings+[court[0], court[5]]:
        front.panel(s, 5.15, 1.62, 5.95, SPANDREL, .07)
        for z in (5.3, 8.85):
            front.panel(s, z, 1.44, 2.15, room_window(PANE, *front.pt(s, z)), .16)
            if m.detail:
                front.panel(s, z+1.02, 1.44, .1, FRAME, .23)

    # Plain shop fronts with an empty fascia.
    centre = (court[2][0]+court[3][0])/2
    for lo, hi in ((.35, centre-2.75), (centre+2.75, front.length-.35)):
        mid, width = (lo+hi)/2, hi-lo
        front.panel(mid, 0, width, 4.35, "4a5558", .07)
        front.box(mid, 3.35, width, .22, .92, metal("7d9491"), .14)
        front.box(mid, 4.36, width+.3, .42, .22, "554f4b", .2)
        for i in range(6):
            pane = window("8da3a4") if i in (1, 4) else glass("647a80")
            front.panel(lo+width*(i+.5)/6, .45, width/6-.38, 2.75, pane, .16)

    # Stepped black granite portal. Its four relief panels stay blank.
    for side in (-1, 1):
        front.box(centre+side*2.18, 0, .82, .75, 11.1, GRANITE, .37)
        front.box(centre+side*1.6, 0, .36, .5, 10.6, GRANITE, .25)
    front.box(centre, 10.6, 3.56, .75, .5, GRANITE, .37)
    front.box(centre, 11.1, 4.45, .6, .55, GRANITE, .3)
    front.panel(centre, 0, 2.86, 10.6, FRAME, .08)
    front.panel(centre, .15, 2.6, 3.9, window("d8c096"), .17)
    front.panel(centre, 4.35, 2.6, 1.6, glass("8fa5ad"), .17)
    for i in range(4):
        s = centre+(i-1.5)*.68
        front.panel(s, 8.1, .48, 2.2, glass("a9b9bf"), .17)
        front.panel(s, 6.25, .5, 1.6, metal("4c4f55"), .17)
        if m.detail:
            front.box(s-.34, 6.1, .1, .16, 4.4, BRONZE, .2)
    if m.detail:
        front.box(centre+1.36, 6.1, .1, .16, 4.4, BRONZE, .2)
        front.box(centre, 5.95, 2.8, .3, .16, BRONZE, .2)
        for s in (-.43, .43):
            front.box(centre+s, .1, .09, .12, 3.95, BRONZE, .22)
    for side in (-1, 1):
        m.beam(front.pt(centre+side*3.0, 8.2, .1), front.pt(centre+side*3.3, 12.2, 4.1),
               .09, FRAME, 5 if m.detail else 3)
    m.light(*front.pt(centre, 3.3, 1.6), 7, "ffc98c")

    parapet(m, (east(COURT_S), COURT_S), (east(COURT_N), COURT_N), 27.8, .6)


def front_piers(m, wall, columns, z, top):
    """Pale fluted piers divide the dark window strips."""
    pairs = [s for s, kind in columns if kind == 1]
    if len(pairs) != 2:
        return
    a, b = pairs
    for s, width in (((a+b)/2, b-a-1.62), (a-1.12, .52), (b+1.12, .52)):
        if not m.detail:
            if width > .6:
                wall.panel(s, z, width, top-z, PIER, .1)
            continue
        wall.box(s, z, width, .24, top-z+1.65, PIER, .12)
        if width > .6:
            for groove in (-.22, .22):
                wall.panel(s+groove, z+.1, .08, top-z+1.2, "b4afa9", .28)


def tier(m, index):
    z, top, d, floors = TIERS[index]
    rise = (top-z)/floors
    se, ne = corners(d)
    cs, cn = (east(COURT_S, d), COURT_S), (east(COURT_N, d), COURT_N)
    back_s, back_n = (COURT_X, COURT_S), (COURT_X, COURT_N)
    ring = [SW, se, cs, back_s, back_n, cn, ne, N, NOTCH, NW, W]
    m.cap(ring, top, ROOF)
    corner = 3.3 if d == 0 else 1.25

    wall = masonry(m, SW, se, z, top, corner)
    windows(m, wall, SOUTH_COLUMNS, z, rise, floors)
    parapet(m, wall.xy(wall.length-3) if index < 5 else SW, se, top)
    wall = masonry(m, ne, N, z, top, corner, True)
    windows(m, wall, flip(wall, NORTH_COLUMNS), z, rise, floors)
    parapet(m, ne, wall.xy(3) if index < 5 else N, top)
    west_side(m, z, top, floors)

    for a, b, columns in ((se, cs, WINGS[:4]), (cn, ne, WINGS[4:])):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), STONE)
        wall = m.wall(a, b)
        placed = broad_columns(wall, a, columns)
        if index == 1:
            placed = [(s, kind) for s, kind in placed if kind == 0]
        windows(m, wall, placed, z, rise, floors)
        front_piers(m, wall, placed, z, top)
        if index != 0:
            parapet(m, a, b, top)

    # The open light court exposes the inner faces of the two wings.
    inner = [(1.35+2.7*i, 2 if i == 1 else 0) for i in range(4)]
    wall = masonry(m, cs, back_s, z, top, min(corner, 1.25), True)
    windows(m, wall, flip(wall, inner), z, rise, floors)
    wall = masonry(m, back_n, cn, z, top, min(corner, 1.25))
    windows(m, wall, inner, z, rise, floors)
    m.quad((*back_s, z), (*back_n, z), (*back_n, top), (*back_s, top), STONE)
    wall = m.wall(back_s, back_n)
    windows(m, wall, [(y-COURT_S, 1) for y in COURT], z, rise, floors, width=1.18)


def shoulders(m):
    """The middle of each wing runs one floor past its corners."""
    z, top = 53.9, 57.2
    for (lo, hi), columns in zip(BUMPS, (WINGS[1:3], WINGS[5:7])):
        a, b = (east(lo), lo), (east(hi), hi)
        c, d = (east(hi, 2.6), hi), (east(lo, 2.6), lo)
        m.prism([a, b, c, d], z, top, STONE, ROOF)
        wall = parapet(m, a, b, top)
        placed = broad_columns(wall, a, columns)
        windows(m, wall, placed, z, top-z, 1)
        front_piers(m, wall, placed, z, top)
    # Low corner terraces beside those shoulders.
    se, ne = corners(0)
    for a, b in ((se, BUMPS[0][0]), (BUMPS[0][1], COURT_S), (COURT_N, BUMPS[1][0]), (BUMPS[1][1], ne)):
        a = a if isinstance(a, tuple) else (east(a), a)
        b = b if isinstance(b, tuple) else (east(b), b)
        parapet(m, a, b, z)


def crown(m):
    z, top, d = 111, 117.9, 12.3
    rise = (top-z)/2
    a = (-15.02, -16.3)
    b = (east(-17.35, d), -17.35)
    c = (east(17.45, d), 17.45)
    e = (-7.62, 18.05)
    ring = [a, b, c, e, NOTCH, NW, W]
    m.cap(ring, top, ROOF)
    wall = masonry(m, a, b, z, top, 1.25)
    windows(m, wall, SOUTH_COLUMNS, z, rise, 2)
    parapet(m, a, b, top)
    wall = masonry(m, c, e, z, top, 1.25, True)
    windows(m, wall, flip(wall, NORTH_COLUMNS), z, rise, 2)
    parapet(m, c, e, top)
    masonry(m, e, NOTCH, z, top)
    wall = masonry(m, NOTCH, NW, z, top)
    windows(m, wall, [(2.1, 0), (5.7, 0)], z, rise, 2)
    wall = masonry(m, NW, W, z, top)
    windows(m, wall, [(1.8+3*i, 0) for i in range(5)], z, rise, 2)
    wall = masonry(m, W, a, z, top)
    windows(m, wall, [(1.7+3.2*i, 0) for i in range(5)], z, rise, 2)

    # Centre bays end on a small ledge, just in front of the top parapet.
    lo, hi = COURT_S, COURT_N
    m.prism([(COURT_X, lo), (COURT_X, hi), (east(hi, d), hi), (east(lo, d), lo)],
            z, 114.4, STONE, ROOF)
    wall = m.wall((COURT_X, lo), (COURT_X, hi))
    windows(m, wall, [(y-lo, 1) for y in COURT], z, rise, 1, width=1.18)
    m.quad((*b, z), (*c, z), (*c, top), (*b, top), STONE)
    wall = parapet(m, b, c, top)
    columns = broad_columns(wall, b, [(y, 0) for y, _ in WINGS])
    windows(m, wall, columns, z, rise, 2)
    windows(m, wall, broad_columns(wall, b, [(y, 0) for y in COURT]), z+rise, rise, 1, width=1.18)
    if m.detail:
        # Raised pier heads give the crown and terraces their toothed edge.
        for i in range(13):
            wall.box(1.1+i*(wall.length-2.2)/12, top+1.25, .55, .42, .42, TRIM, -.19)
        for index, (_, roof, depth, _) in enumerate(TIERS):
            if index in (0, 1):
                continue
            for y, _ in WINGS:
                m.box(east(y+1.35, depth)-.19, y+1.35, roof+1.25, .42, .5, .4, TRIM)


def rooftop(m):
    z = 117.9
    penthouse = [(-15.25, -8.6), (-3.9, -8.6), (-3.9, 9.6), (-15.72, 9.6)]
    m.prism(penthouse, z, 126.9, BRICK, ROOF)
    for a, b in zip(penthouse, penthouse[1:]+penthouse[:1]):
        parapet(m, a, b, 126.9, .55, BRICK)
    wall = m.wall(penthouse[1], penthouse[2])
    for s in (3, 6.4, 11.8, 15.2):
        wall.panel(s, 120, 1.9, 3.8, metal("777d7e"), .1)
        if m.detail:
            for k in range(6):
                wall.panel(s, 120.25+k*.6, 1.75, .13, FRAME, .18)
    block = [(-15.68, 9.6), (-5.3, 9.6), (-5.3, 15.28), NOTCH, NW]
    m.prism(block, z, 122.5, BRICK, ROOF)
    m.prism([(-15.05, -13.6), (-6.6, -13.6), (-6.6, -8.6), (-15.25, -8.6)], z, 123.6, BRICK, ROOF)
    m.box(-2.6, 9.9, z, 4.8, 2.1, 2.7, BRICK, top=ROOF)

    # Two wooden water tanks at the southwest corner.
    for x in (-13.05, -9.1):
        n = 14 if m.detail else 9
        m.column(x, -11.1, 123.6, 1.82, 4.5, "927052", n, cap=False)
        m.column(x, -11.1, 128.1, 1.95, 1.3, "bd9874", n, upper=0, cap=False)
        if m.detail:
            for hoop in (124.3, 125.2, 126.1, 127.1):
                m.column(x, -11.1, hoop, 1.87, .09, FRAME, n)

    # Two cooling towers and the smaller pipework units beside them.
    for y in (3.3, -3.25):
        m.box(-11, y, 127.4, 3.9, 3.8, 5.15, STEEL)
        m.column(-11, y, 132.55, 1.6, .65, metal("747d81"), 16 if m.detail else 8, cap="3d4346")
        if m.detail:
            for side in (-1, 1):
                m.box(-11+side*1.97, y, 128, .08, 3.4, 2.9, FRAME)
                m.box(-11+side*1.6, y, 126.9, .2, 3.5, .5, FRAME)
            for k in range(3):
                m.box(-11, y, 133.12, 3, .22, .08, STEEL, k*pi/3)
    for x, y, h in ((-7, 2.1, 3.6), (-7, -.6, 3.6), (-6.6, -3, 3.7)):
        m.column(x, y, 126.9, .85, h, metal("858f92"), 10 if m.detail else 6)
    if m.detail:
        m.beam((-9, 1.2, 127.8), (-6, 1.2, 127.8), .18, STEEL)
        m.beam((-9, -1.7, 127.8), (-6, -1.7, 127.8), .18, STEEL)
        for y in (-12, -4, 6, 12):
            m.box(-.3, y, z, 1.1, 1.3, .8, STEEL)


def build(m):
    base(m)
    for index in range(len(TIERS)):
        tier(m, index)
    shoulders(m)
    crown(m)
    rooftop(m)
