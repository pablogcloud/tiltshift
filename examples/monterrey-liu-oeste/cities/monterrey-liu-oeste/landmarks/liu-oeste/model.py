"""LIU West · San Pedro Garza García, Nuevo León."""
from art import curtain, glass, metal, rectangle, silvered, water


PLACE = dict(
    name='LIU West',
    at=[-100.3226165, 25.6426447],
    angle=-6.5,
    group='building',
    view=[-1.47, 4.71, 49.16, 18.25, 59, 154],
    detail=87,
    replace=[[[-16.55, -18.1], [15.72, -18.1], [16.32, 11.2], [16.32, 47.45], [1.9, 47.45],
      [-10.98, 19.02], [-16.55, 16.42]]],
    lot={'ground': [[-42.65, -7.1], [-17.92, -19.65], [16.65, -26.65], [16.65, 48.5],
                [1.15, 48.5], [-17.45, 17.65], [-22.65, 3.52], [-38.69, 2.85]],
     'surface': 'plaza'},
)


STONE = "d3ba93"
OCHRE = "b1744d"
PALE = "ded6bd"
SILVER = metal("b9c5c7")
SMOKE = glass("334959")
RAIL = silvered("6b8b9f")


def arrival(m):
    # The garden drops a level to the southwest. The east edge abuts the
    # corresponding part of the upper deck under the stepped office tower.
    shelf = [(-41.61,-6.83), (-17.57,-19.03), (16.19,-25.89), (16.19,47.69),
             (1.93,47.69), (-16.78,16.94), (-22.19,2.99), (-38.2,2.2)]
    upper = [(-16.49,-18.29), (16.02,-18.11), (16.02,47.46), (2.18,47.46),
             (-10.79,18.43), (-16.38,16.41)]
    m.prism(shelf, 0, 11.82, "c9c7be", "dbd5c5")
    m.prism(upper, 11.81, 14.5, "e2dfd3", "dedacd")
    for i, wall in enumerate(m.walls(shelf)):
        mid = wall.length/2
        if i in (3, 4):
            wall.panel(mid, 2.12, wall.length-.71, 7.84, "606f74", .096)
            for k in range(21 if m.detail else 6):
                wall.panel(mid, 2.35+k*(7.42/(20 if m.detail else 5)), wall.length-.8,
                           .12 if m.detail else .4, SILVER, .17)
        elif i in (0, 5, 6):
            for k in range(3):
                wall.panel(mid, 1.3+3.38*k, wall.length-1, 1.47, SMOKE, .1)
            if m.detail:
                wall.row(round(wall.length/2.8), .71, 10.44, .36, "dcd6c6", out=.22)
        wall.panel(mid, 11.18, wall.length, .28, PALE, .08)
    # Split planted beds and a tapered approach to the residential doors.
    gardens = [[(-38,-6.31), (-25.81,-12.54), (-24.72,-8.13), (-23.32,-3), (-35,-2.2)],
               [(-21.23,-9.98), (-17.56,-10.24), (-17.36,10.84), (-20.51,3.96)],
               [(1.82,-21.23), (14.88,-23.83), (15.25,-19.23), (1.58,-19.44)]]
    for ring in gardens:
        m.prism(ring, 11.78, 12.25, "aca690", "799755")
    m.box(-19.88,-12.92,11.78, 4.71,6.84,.35, "b8bdb2", top=water("43869b"))
    m.prism([(-7.29,19.72),(-4.23,20.74),(5.81,42.78),(2.33,44.16)],14.48,14.89,"b7ad96","719451")
    m.box(11.89, 32.4, 14.48, 6.19, 26.84, .48, "bfb4a4", top="7b9a5e")
    for x, y, z in ((-31,-6,12.22), (-26,-6.2,12.22), (-19,-2,12.22), (5,-20.3,12.22),
                    (-4.47,23.64,14.87), (11.89,24.1,14.96), (12.63,37.7,14.96), (3.65,40,14.87)):
        m.tree(x, y, z, 4.35)
    m.box(-.3,-.22,14.5, 24.91,26.38,5.28, glass("435c6a"))
    m.box(.83,14.24,18.42, 17.16,9.52,.57, SILVER, top="c6c8c2")
    for x in (-6.1,7.94):
        m.column(x, 17.86, 14.5, .38, 4, "cfc8b9", 7)
        m.light(x, 16.67, 17.21, 6, "ffcb90")
    if m.detail:
        for x in (-9.03,-6.68,-4.33,-1.98,.37,2.72,5.07,7.42,9.77):
            m.box(x, 13, 14.55, .17,.23,4.82, SILVER)
        m.box(1, 13.05, 17.24, 10.43,.95,.21, SILVER)


def apartments(m, side, sense):
    mid = side.length/2
    # The vertical strip stays on the same side of the plan on opposing faces.
    # Terracotta panels sit only in the narrow central bays of the end walls.
    side.box(mid+sense*3.88, 19.77, 2.1, .56, 84.17, STONE, out=.18)
    for i in range(23):
        z = 19.77+3.51*i
        side.panel(mid, z, side.length, .26, SILVER, .078)
        side.panel(mid-sense*2.29, z, 10.29, 1.06, STONE, .17)
        if i < 21:
            side.panel(mid-sense*.64, z+1.06, 2.36, 2.46, OCHRE, .14)
            if m.detail:
                side.panel(mid-sense*1.56, z+1.1, .14, 2.27, "a96541", .23)
        elif i == 21:
            side.panel(mid-sense*4.79, z+1.03, 4.75, 2.48, SMOKE, .16)
    side.box(mid-sense*1.31, 102.51, 11.95, .78, 1.46, STONE, out=.15)
    side.panel(mid-sense*1.27, 100.48, 10.21, 1.95, SMOKE, .19)
    if m.detail:
        side.row(14, 19.84, 80.55, .1, "b0b9b9", out=.069)


def long_side(m, side):
    mid = side.length/2
    for sign in (-1, 1):
        side.box(mid+6.3*sign, 19.73, 1.34,.43,80.94, STONE, out=.117)
    for i in range(23):
        z = 19.77+i*3.51
        side.panel(mid, z, side.length, .62, "334f62", .081)
        side.panel(mid, z+.59, side.length, .12, SILVER, .085)
        for sign in (-1, 1):
            s = mid+sign*(mid-2.49)
            if m.detail:
                side.box(s, z, 4.98, 2.08, .26, PALE, out=.98)
                side.panel(s, z+.25, 4.93, .99, RAIL, 1.97)
                side.panel(s, z+1.23, 4.96, .112, SILVER, 2)
                for dx in (-2.41, 2.41):
                    side.box(s+dx, z+.22, .108, 1.95, 1.1, RAIL, out=.98)
            else:
                side.box(s, z, 4.98, 2.01, .38, PALE, out=.97)
    if m.detail:
        side.row(17, 19.87, 80.21, .108, "a2adb1", out=.073)


def build(m):
    arrival(m)
    body = rectangle(-.18,-.59,24.11,30.22)
    m.prism(body, 19.67, 100.46, curtain("597997"), "b2bfbd", bottom=True)
    for i, wall in enumerate(m.walls(body)):
        if i % 2:
            long_side(m, wall)
        else:
            apartments(m, wall, -1 if i == 0 else 1)
    m.box(-.23,-.59,100.38, 28.42,32.44,.66, "d3cdbb", top="bfc7c3")
    m.box(-.28,.86,101.03, 12.18,19.92,2.62, "b9b09b", top="d4cdbd")
    for sign in (-1, 1):
        m.box(0,-.59+sign*14.79,100.99, 14.93,1.46,2.81, SMOKE)
        m.box(0,-.59+sign*14.79,103.39, 15.34,1.86,.61, STONE)
    if m.detail:
        for x in (-9.48,9.08):
            for y in (-6.69,-2,2.69,7.38):
                m.column(x,y,101.04,1.53,.49,"c0c7bb", 10, cap="5f6969")
