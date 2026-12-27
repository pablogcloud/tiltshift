"""111 Wall Street. Paired piers, a blind plant floor and an open colonnade at the roof."""
from art import ashlar, edges, glass, metal, rectangle, room_window, warm

# Local X follows South Street and local Y points inland toward Front Street.
PLACE = dict(name="111 Wall Street", at=[-74.00699957, 40.70425853], angle=41.919,
             group="building", view=[0, 0, 50, 17.25, 58, -76], detail=62,
             anchor=[0, 0, 105.4], replace=[[0, 0, 12, 12]])

W, D = 66.6, 51.4
BASE, PLANT, UPPER, BELT = 7., 46.05, 52.4, 91.45
DECK, BEAM, ROOF = 92.9, 103.2, 104.9
PITCH = 3.55
SET = -.95                       # glass line behind the pier faces
LONG, SHORT = 9, 7               # structural bays

STONE = ashlar("d6c1a3")
SHADE = "ab967c"
CREAM = "ddd8c6"
BLUE = "3f6176"
BRONZE = metal("8c705a")
LOUVER = "77695a"
DARK = "3f3d3a"


def chamfered(x, y, k):
    return [(-x, k-y), (k-x, -y), (x-k, -y), (x, k-y),
            (x, y-k), (x-k, y), (k-x, y), (-x, y-k)]


WELL = [(12.2, -22.6), (27.6, -22.6), (30.5, -19.7),
        (30.5, 19.7), (27.6, 22.6), (12.2, 22.6)]
FIELD = [(-29.8, -19.2), (-27, -22), (11.4, -22), (11.4, 22), (-27, 22), (-29.8, 19.2)]
CORE = chamfered(30.8, 22.9, 3)


def curtain_wall(m, wall, bays):
    step, mid = wall.length/bays, wall.length/2
    span = wall.length+2*SET
    for start in (BASE, UPPER):
        for row in range(11):
            z = start+row*PITCH
            wall.panel(mid, z, span, 1.12, CREAM, SET)
            wall.panel(mid, z+1.12, span, PITCH-1.12, glass(BLUE), SET)
            for i in range(bays*2):
                s = (i+.5)*step/2
                shift = .19 if i % 2 == 0 else -.19
                paint = room_window(BLUE, *wall.pt(s, z))
                if paint != glass(BLUE):
                    wall.panel(s+shift, z+1.2, step/2-.5, PITCH-1.28, paint, SET+.09)
            if m.detail:
                for h in (0, 1.05):
                    wall.panel(mid, z+h, span, .12, BRONZE, SET+.13)
    # The thirteenth level is blind, with two louvered bays on the river side.
    for i in range(bays):
        s = (i+.5)*step
        vent = i in ((2, 6) if bays == LONG else (3,))
        wall.panel(s, PLANT, step, UPPER-PLANT, LOUVER if vent else "e3d2c0", SET)
        if m.detail:
            for h in ((.9, 1.8, 2.7, 3.6, 4.5, 5.4) if vent else (1.1, 3.7, 5.3)):
                wall.panel(s, PLANT+h, step-1.5, .1, DARK if vent else BRONZE, SET+.1)
            for j in range(1, 4):
                q = i*step+.8+(step-1.6)*j/4
                m.box(*wall.xy(q, SET+.12), BASE, .14, .24, BELT-BASE, BRONZE,
                      wall.angle, top=False, bottom=False)


def piers(m, wall, bays):
    step = wall.length/bays
    for i in range(1, bays):
        s = i*step
        # Deep fins divide the colonnade behind the face of every pier.
        m.box(*wall.xy(s, -1.65), DECK, 1.1, 1.6, BEAM-DECK, STONE, wall.angle,
              top=False, bottom=False)
        if m.detail:
            m.box(*wall.xy(s, -.6), -1, 1.5, .8, ROOF+1.2, SHADE, wall.angle, bottom=False)
            for q in (-.47, .47):
                m.box(*wall.xy(s+q, -.4), -1, .56, .8, ROOF+1.5, STONE, wall.angle, bottom=False)
        else:
            m.box(*wall.xy(s, -.5), -1, 1.5, 1, ROOF+1.5, STONE, wall.angle, bottom=False)


def ground(m, wall, bays, entrance):
    step, mid = wall.length/bays, wall.length/2
    wall.panel(mid, 5.7, wall.length-1, BASE-5.7, STONE, -.5)
    a, b = .5, wall.length-.5
    m.quad(wall.pt(a, 5.7, -2), wall.pt(b, 5.7, -2), wall.pt(b, 5.7, -.5), wall.pt(a, 5.7, -.5), SHADE)
    for i in range(bays):
        lobby = entrance and 2 <= i <= 4
        wall.panel((i+.5)*step, -1, step, 6.7, warm("9aa39c") if lobby else glass("38505c"), -1.9)
        if m.detail:
            for j in range(4):
                wall.panel(i*step+step*j/4+.9, -1, .13, 6.7, BRONZE, -1.8)
            wall.panel((i+.5)*step, 3.4, step, .16, BRONZE, -1.78)
    if entrance:
        wall.box(mid, 4.5, step*3+1, 3.4, .42, BRONZE, 1.1)


def crown(m, outer):
    rim = rectangle(0, 0, W-.5, D-.5)
    m.prism(rim, BELT, DECK, STONE, cap=False)
    m.cap(rim, DECK, SHADE, [CORE])
    m.sides(rim, BEAM, rim, ROOF, STONE)
    # Underside of the broad roof slab, with small infills at the cut corners.
    x, y = 30.8, 22.9
    inside = [(-x, -y), (x, -y), (x, y), (-x, y)]
    for (a, b), (c, d) in zip(edges(rim), edges(inside)):
        m.quad((*a, BEAM), (*c, BEAM), (*d, BEAM), (*b, BEAM), SHADE)
    for i, j, k in ((0, 1, 0), (2, 3, 1), (4, 5, 2), (6, 7, 3)):
        p, q, r = CORE[i], CORE[j], inside[k]
        m.tri((*p, BEAM), (*q, BEAM), (*r, BEAM), SHADE)
    for i, (a, b) in enumerate(edges(CORE)):
        wall = m.wall(a, b)
        tone = {1: "8d7c69", 3: DARK, 5: "796b5c", 7: "8d7c69"}.get(i, DARK)
        wall.panel(wall.length/2, DECK, wall.length, BEAM-DECK, tone, 0)
        if i in (1, 5, 7):
            bays = LONG if i != 7 else SHORT
            whole = W if i != 7 else D
            step = whole/bays
            for j in range(bays):
                s = wall.length/2+(j-(bays-1)/2)*step
                if 0 < s < wall.length and j % 6 < 4:
                    width = min(step-1.5, 2*min(s, wall.length-s))
                    wall.panel(s, DECK+1, width, 5.4, LOUVER, .1)
                    if m.detail:
                        for q in range(1, 6):
                            wall.panel(s-width/2+width*q/6, DECK+1, .12, 5.4, DARK, .17)
    return rim


def rooftop(m, rim):
    m.cap(rim, ROOF, "a59c8f", [WELL, FIELD])
    m.sides(FIELD[::-1], ROOF-.25, FIELD[::-1], ROOF, SHADE)
    m.cap(FIELD, ROOF-.25, "777879")
    m.sides(WELL[::-1], 95, WELL[::-1], ROOF, "5e5b56")
    m.cap(WELL, 95, "45484a")
    m.box(11.8, 0, ROOF, .7, 45, .45, "d2cec4", bottom=False)
    # Service deck from the survey beside the exposed cooling machinery.
    m.box(14.45, 11.1, 95, 4.5, 20, 8.9, "74797a", bottom=False)
    m.box(22.2, -11, 97, 10.8, 15.4, 6, "a89b86")
    for y in (-14.7, -7.3):
        m.column(22.2, y, 103, 3.15, .8, "8b8171", 20 if m.detail else 10, cap="30363a")
        if m.detail:
            m.column(22.2, y, 103.8, .55, .22, "a9a69c", 8)
            for i in range(3):
                m.box(22.2, y, 103.84, 5.9, .2, .12, "8f9391", i*1.0472, bottom=False)
    m.box(23.5, 12, 95, 5.2, 13, 5.2, "625d54", bottom=False)
    for x, y, w, d, h in ((-24, 15, 3, 3, .75), (-5, 18, 2.6, 2.6, .6), (-6, 12.3, 2.4, 8, .3)):
        m.box(x, y, ROOF-.25, w, d, h, "918f89", bottom=False)
    if m.detail:
        m.box(-5, 18, ROOF+.35, 1.8, 1.8, .06, "292d30", bottom=False)
        for y in (3.5, 8.5, 13.5, 18.5):
            m.beam((16.7, y, 102.8), (30.5, y, 102.8), .14, metal("6b6f6f"), 4)
        for x in (20.5, 26):
            m.beam((x, -1.5, 102.8), (x, 22.5, 102.8), .14, metal("6b6f6f"), 4)
        for y in (-3, 0, 3):
            m.beam((12.3, y, 98), (28, y, 98), .3, "8a8c88", 6)
        # Continuous track for the window washing rig.
        track = rectangle(0, 0, W-2.6, D-2.6)
        for wall in m.walls(track):
            m.box(*wall.xy(wall.length/2), ROOF, wall.length, .24, .16, "554f49",
                  wall.angle, bottom=False)
        for x, y in ((-15, -8), (-3, -13), (4, 5), (2, 14), (-18, 6)):
            m.box(x, y, ROOF-.25, .9, .9, .45, "b7b5ad", bottom=False)


def build(m):
    outer = rectangle(0, 0, W, D)
    for i, wall in enumerate(m.walls(outer)):
        bays = SHORT if i % 2 else LONG
        curtain_wall(m, wall, bays)
        piers(m, wall, bays)
        ground(m, wall, bays, i == 1)
    for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.box(x*(W/2-.85), y*(D/2-.85), -1, 1.7, 1.7, ROOF+1.5, STONE, bottom=False)
        if m.detail:
            # Recessed joints repeat the paired profile at the corners.
            m.box(x*(W/2-.85), y*(D/2+.01), -1, .26, .04, ROOF+1.4, SHADE, bottom=False)
            m.box(x*(W/2+.01), y*(D/2-.85), -1, .04, .26, ROOF+1.4, SHADE, bottom=False)
    rooftop(m, crown(m, outer))
