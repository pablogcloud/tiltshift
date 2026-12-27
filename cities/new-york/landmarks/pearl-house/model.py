"""Pearl House, 160 Water Street: a gridded 1970s tower with a dark set-back addition."""
from art import edges, glass, leaf, lit, metal, room_window, warm

# Survey outline, counterclockwise from the Water and Fletcher Street corner.
PLAN = [(9.8, -32), (30.7, -12.5), (-4.5, 25.3), (-10.6, 31.9), (-30.5, 13.3), (-23.2, 5.2)]
PLACE = dict(name="Pearl House", at=[-74.0058654, 40.706823], angle=0,
             group="tower", detail=92, view=[0, 0, 82, 17.75, 52, 28],
             anchor=[0, 0, 131], replace=[[0, 0, 8, 8]])

U = (.7312, .6822)          # along Water Street, northeast
V = (-.6822, .7312)         # along Fletcher Street, northwest
TURN = .7507
SOFFIT, FIRST, FLOOR, ROWS = 6, 6.9, 3.69, 26
DECK, PARAPET = 102.8, 104.1
AMENITY, ROOF, PLANT = 107.8, 121.4, 126.2

PANEL = "b9bec5"
FIN = "d0d4d9"
DARK = metal("444a54")
TRIM = metal("30353d")
STEEL = metal("a5adb2")
PANE = "304a50"


def at(u, v):
    return (9.8+u*U[0]+v*V[0], -32+u*U[1]+v*V[1])


def block(u0, v0, u1, v1):
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]


def box(m, u, v, z, w, d, h, tint, top=None):
    m.box(*at(u, v), z, w, d, h, tint, TURN, top, bottom=False)


def windows(m, wall, n, z, w, h, color, margin, band=True):
    """One floor. The overview joins dark panes and keeps the same lit rooms."""
    step = (wall.length-2*margin)/n
    if not m.detail and band:
        wall.panel(wall.length/2, z, wall.length-2*margin-.2, h, glass(color), .05)
    for i in range(n):
        s = margin+step*(i+.5)
        paint = room_window(color, *wall.pt(s, z))
        if m.detail or paint != glass(color):
            wall.panel(s, z, w, h, paint, .05 if m.detail else .1)


def tower(m):
    m.sides(PLAN, SOFFIT, PLAN, PARAPET, PANEL)
    walls = m.walls(PLAN)
    # The two northeast faces are the party wall and its short exposed return.
    for i, n in ((0, 19), (3, 18), (4, 7), (5, 34)):
        wall, margin = walls[i], .6
        step = (wall.length-2*margin)/n
        for row in range(ROWS):
            windows(m, wall, n, FIRST+1.25+row*FLOOR, step*.8, 2.08, PANE, margin)
        for j in range(n+1):
            s = margin+j*step
            if m.detail:
                a, b = wall.xy(s-.07), wall.xy(s+.07)
                c, d = wall.xy(s+.07, .24), wall.xy(s-.07, .24)
                for p, q in ((a, d), (d, c), (c, b)):
                    m.quad((*p, FIRST), (*q, FIRST), (*q, PARAPET-.5), (*p, PARAPET-.5), FIN)
            else:
                wall.panel(s, FIRST, .24, PARAPET-.5-FIRST, FIN, .2)
        wall.panel(wall.length/2, SOFFIT, wall.length, .5, TRIM, .06)
        if m.detail:
            for row in range(ROWS+1):
                wall.panel(wall.length/2, FIRST+.18+row*FLOOR, wall.length, .07, "838995", .03)


def base(m):
    inner = [at(.7, 5), at(28.55, 5), PLAN[2], PLAN[3], PLAN[4], PLAN[5]]
    m.sides(inner, -.5, inner, SOFFIT, metal("a99b83"))
    m.cap([*reversed([PLAN[0], PLAN[1], at(28.55, 5), at(.7, 5)])], SOFFIT, "c9b58f")
    front = m.wall(inner[0], inner[1])
    # Transparent lobby in the centre, plain bronze and stone panels beside it.
    front.panel(10.4, .1, 14.5, 5.3, glass("52625f"), .04)
    for i, s in enumerate((4.6, 7.5, 10.4, 13.3, 16.2)):
        front.panel(s, .25, 2.45, 4.95, warm("a59674") if i in (1, 2, 4) else glass("5c6e69"), .1)
    front.panel(23.7, 0, 2.3, 2.6, metal("d0c3a8"), .06)
    for i in range(5):
        u = .75+i*6.76
        box(m, u, .75, -.5, 1.15, 1.35, SOFFIT+.5, PANEL, False)
        m.wall(at(u-.5, .07), at(u+.5, .07)).panel(.5, 2.8, .16, 2.4, lit("ffe3b3"), .05)
    # Blank canopy, without the building's lettering.
    box(m, 9.3, .1, 4.85, 6, 2.2, .5, metal("e4d8bd"))
    side = m.wall(PLAN[5], PLAN[0])
    for i in range(6):
        side.panel(5+i*6.8, .4, 5.6, 4.8, glass("3c4a4e"), .06)
        if m.detail:
            for k in (-1, 1):
                side.box(5+i*6.8+k*.95, .4, .1, .16, 4.8, TRIM, .1, False)
    rear = m.wall(PLAN[3], PLAN[4])
    for i in range(4):
        rear.panel(3.4+i*6.8, .4, 5.6, 4.6, metal("69717a") if i == 3 else glass("3c4a4e"), .06)
    if m.detail:
        for u in (5, 11, 18, 24):
            m.light(*at(u, 2.6), 5.2, 6, "ffd9a0")


def terrace(m):
    m.cap(PLAN, DECK, "786a5d")
    m.sides(PLAN[::-1], DECK, PLAN[::-1], PARAPET, PANEL)
    for a, b in edges(PLAN):            # pale coping
        w = m.wall(a, b)
        m.quad(w.pt(0, PARAPET), w.pt(w.length, PARAPET),
               w.pt(w.length-.35, PARAPET, -.4), w.pt(.35, PARAPET, -.4), "d8d9d7")
    beds = [(1.7, 13, 1.2, 9), (1.7, 25, 1.2, 9), (1.8, 37, 1.2, 9), (1.9, 47, 1, 6),
            (8, 1.7, 8, 1.2), (20, 1.7, 9, 1.2), (8, 58, 7, 1.2), (20, 58, 9, 1.2)]
    for u, v, w, d in beds:
        box(m, u, v, DECK, w, d, .8, DARK, False)
        box(m, u, v, DECK+.8, w-.2, d-.2, .45, leaf("718453"))
    for u, v in ((1.7, 10), (1.7, 27), (1.8, 39), (6, 1.7), (22, 1.7), (9, 58), (22, 58)):
        m.tree(*at(u, v), DECK+.8, 4.2, "Betula nigra")


def addition(m):
    lower = block(4.4, 6.4, 28.3, 51.4)
    upper = block(5.9, 7.9, 28.3, 49.9)
    m.prism(lower, DECK, AMENITY, DARK, cap="aeb0ab")
    m.prism(upper, AMENITY, ROOF, DARK, cap="d6d2c6")
    for i, n in ((0, 4), (2, 4), (3, 7)):
        wall = m.walls(lower)[i]
        step = wall.length/n
        for j in range(n):
            s = step*(j+.5)
            wall.panel(s, DECK+.2, step-1.1, 3.1, glass("3e5653"), .05)
            if j % 3 == 1:
                wall.panel(s-step*.22, DECK+.2, step*.32, 3.1, warm("b89d70"), .1)
            if m.detail:
                wall.panel(step*j+.3, DECK+.4, .1, 2.8, lit("ffe0a8"), .06)
                for k in (-1, 0, 1):
                    wall.panel(s+k*(step-1.1)/3.1, DECK+.2, .09, 3.1, TRIM, .13)
        if m.detail:                  # glass guard above the amenity storey
            for j in range(n*2+1):
                wall.box(min(max(j*step/2, .1), wall.length-.1), AMENITY, .06, .06, 1.1, STEEL, -.15)
            wall.box(wall.length/2, AMENITY+1.05, wall.length-.3, .07, .06, STEEL, -.15)
    for i, n in ((0, 9), (2, 9), (3, 17)):
        wall = m.walls(upper)[i]
        for row in range(4):
            z = AMENITY+row*3.4
            windows(m, wall, n, z+.75, wall.length/n*.72, 2.15, "3b525a", .3, False)
            if not m.detail:
                for j in range(n):
                    s = .3+(wall.length-.6)/n*(j+.5)
                    if room_window("3b525a", *wall.pt(s, z+.75)) == glass("3b525a"):
                        wall.panel(s, z+.75, wall.length/n*.72, 2.15, glass("3b525a"), .05)
            if m.detail:
                wall.panel(wall.length/2, z+.12, wall.length, .12, metal("646c77"), .04)
    # Low roof kerb.
    for a, b in edges(upper):
        m.wall(a, b).box(m.wall(a, b).length/2, ROOF, m.wall(a, b).length, .3, .55, DARK, -.15)


def fan(m, u, v, z, r):
    x, y = at(u, v)
    m.column(x, y, z, r, .5, STEEL, 16 if m.detail else 8, cap="3b4247")
    if m.detail:
        for a in range(3):
            m.box(x, y, z+.55, r*1.8, .28, .06, "c0c5c4", a*1.0472, bottom=False)


def roof(m):
    m.prism(block(20.7, 14.5, 28.2, 32), ROOF, PLANT, metal("7e858a"), cap="8d9490")
    for v in (19, 27):                 # paired timber water tanks
        x, y = at(24.4, v)
        n = 20 if m.detail else 10
        m.column(x, y, PLANT+.5, 2.05, 2.8, "a17a57", n, cap=False)
        m.column(x, y, PLANT+3.3, 2.2, 1.2, "bd9067", n, upper=0)
        m.column(x, y, PLANT, 1.7, .5, TRIM, 8, cap=False)
        if m.detail:
            for z in (.9, 1.7, 2.5):
                m.column(x, y, PLANT+z, 2.09, .08, TRIM, n, cap=False)
    # Raised twin cooling tower beside the bulkhead.
    for u in (22.2, 27.4):
        for v in (34.8, 38.5, 42.2):
            box(m, u, v, ROOF, .22, .22, 1.9, TRIM, False)
    m.prism(block(21.8, 34.3, 27.8, 42.7), ROOF+1.9, ROOF+4.7, STEEL, bottom=True)
    fan(m, 24.8, 36.5, ROOF+4.7, 1.7)
    fan(m, 24.8, 40.5, ROOF+4.7, 1.7)
    # Folded supply duct across the open roof.
    for u, v, w, d in ((15, 40.4, 6, 1.3), (12.7, 36, 1.4, 10.1), (16.5, 31.6, 6.2, 1.3)):
        box(m, u, v, ROOF+.5, w, d, 1.3, STEEL)
    if m.detail:
        for u, v, w, d, h in ((18, 11.5, 4, 2, 1.4), (24, 10.6, 2.5, 1.6, .8), (15, 25.5, 2.2, 1.7, 1.2),
                              (10, 17, 1.2, 1.2, .8), (10, 25, 1.2, 1.2, .8)):
            box(m, u, v, ROOF, w, d, h, STEEL)


def build(m):
    base(m)
    tower(m)
    terrace(m)
    addition(m)
    roof(m)
