"""40 Broad Street, a through-block tower between Broad and New streets."""
from math import atan2
from art import glass, metal, room_window, window

PLACE = dict(name="40 Broad Street", at=[-74.0117575, 40.7060340], angle=0,
             group="tower", detail=60, replace=[[0, 0, 7, 7]],
             anchor=[0, 0, 119], view=[4, -2, 79, 18.55, 51, -74])

# Street lines run south to north on Broad and north to south on New.
BROAD = (17.8, -19.7), (22.3, 5.4)
SHAFT = (11.65, -18.35), (16.25, 8.8)
CROWN = (9.75, -17.95), (14.25, 9.95)
NEW = (-10.95, 24.35), (-23.85, -10.65)
REAR = (-4.75, 20.8), (-17.15, -12.15)
CLUB = [(8.85, 3.8), (-2.25, 7.3), (-4.55, .8), (6.05, -3.45)]
SCREEN = [(6.05, -3.45), (-4.55, .8), (-4.95, -.55), (-6.65, .1),
          (-9.95, -9.55), (2.55, -14.05), (4.05, -13.85), (6.65, -6.85)]
STAIR = [(-5.25, -11.2), (-9.95, -9.55), (-11.25, -13.35), (-6.65, -14.35)]

GRANITE = "cbad94"
PRECAST = "c4aa91"
JOINT = "806b5e"
COPING = "d8cdbf"
BRONZE = metal("8d6a3c")
DARK = metal("3a3835")
GREEN = "41685f"
BLUE = "6489a0"
SKY = "7d9fae"
ROOF = "85817b"
PAVER = "b3a89b"
STEEL = metal("a9afb0")

BASE, SIXTH, LEDGE, GLAZED, TOP = 23, 26.5, 74.1, 84.33, 108.2


def inset(m, line, d):
    w = m.wall(*line)
    return w.xy(0, -d), w.xy(w.length, -d)


def body(m, east, west, z, top, cap):
    """Street planes sit back so the masonry grid forms real reveals."""
    m.prism([*inset(m, east, .3), *inset(m, west, .3)], z, top, PRECAST, cap=cap)


def punched(m, line, z, top, rows, bays, tint, stone, pier=.32, joints=0):
    """A flush stone grid over recessed glazing, shared by both scales."""
    w = m.wall(*line)
    step, rise = w.length/bays, (top-z)/rows
    sill, head = rise*.27, rise*.18
    if not m.detail:
        w.panel(w.length/2, z, w.length, top-z, glass(tint), -.27)
    for j in range(rows):
        for i in range(bays):
            s, level = (i+.5)*step, z+j*rise+sill
            paint = room_window(tint, *w.pt(s, level))
            if m.detail or paint == window(tint):
                w.panel(s, level, step*(1-pier), rise-sill-head, paint, -.24)
            if m.detail:
                w.panel(s, level, .09, rise-sill-head, DARK, -.2)
    # Spandrels and piers.
    for j in range(rows+1):
        low = z if j == 0 else z+j*rise-head
        high = top if j == rows else z+j*rise+sill
        w.box(w.length/2, low, w.length, .29, high-low, stone, -.155)
    for i in range(bays+1):
        width = step*pier*(.5 if i in (0, bays) else 1)
        s = min(max(i*step, width/2), w.length-width/2)
        w.box(s, z, width, .3, top-z, stone, -.15)
        if joints and i % joints == 0 and 0 < i < bays:
            w.panel(s, z, .16, top-z, JOINT, .025)
    return w


def glazed(m, line, groups, step_out):
    """Seven glass storeys, broken into shallow stepped bays."""
    w = m.wall(*line)
    size, rise = w.length/groups, (TOP-GLAZED)/7
    for g in range(groups):
        out = -.3+step_out*g
        mid = (g+.5)*size
        w.box(mid, GLAZED, size, .5, TOP-GLAZED, glass(SKY), out-.22, top=STEEL)
        cells = 4
        for j in range(7):
            z = GLAZED+j*rise
            for i in range(cells):
                s = g*size+(i+.5)*size/cells
                paint = room_window(SKY, *w.pt(s, z))
                if paint == window(SKY):
                    w.panel(s, z+.62, size/cells-.14, rise-.8, paint, out+.06)
            w.panel(mid, z, size, .5, metal("93aab3"), out+.09)
            if m.detail:
                w.box(mid, z+.48, size, .14, .1, STEEL, out+.1)
        if m.detail:
            for i in range(1, cells):
                w.panel(g*size+i*size/cells, GLAZED, .09, TOP-GLAZED, STEEL, out+.12)
        w.box((g+1)*size-.06, GLAZED, .14, .4, TOP-GLAZED, DARK, out)


def parapet(m, ring, z, h, tint, closed=True):
    walls = m.walls(ring)
    for w in walls if closed else walls[:-1]:
        w.box(w.length/2, z, w.length, .28, h, tint, -.15)


def podium(m):
    w = m.wall(*BROAD)
    step = w.length/8
    left, right, back, head = 2*step, 6*step, -5.2, 13.6
    # Three-storey entrance court is cut out of the block.
    m.prism([w.xy(0, -.3), w.xy(left, -.3), w.xy(left, back), w.xy(right, back),
             w.xy(right, -.3), w.xy(w.length, -.3), *inset(m, NEW, .3)],
            -.5, head, GRANITE, cap=False)
    m.prism([*inset(m, BROAD, .3), *inset(m, NEW, .3)], head, BASE-.35, GRANITE,
            cap=PAVER, bottom=True)
    # Upper two storeys run across the entrance.
    punched(m, BROAD, head, BASE, 2, 8, GREEN, GRANITE)
    for a, b in ((0, left), (right, w.length)):
        side = w.xy(a), w.xy(b)
        punched(m, side, 5.2, head, 2, 2, GREEN, GRANITE)
        shop = m.wall(*side)
        shop.panel(shop.length/2, .3, shop.length-.9, 4.7, glass("344a48"), -.24)
        for s in (.25, shop.length-.25):
            shop.box(s, -.5, .5, .3, 5.7, GRANITE, -.15)
        shop.box(shop.length/2, -.5, shop.length, .29, .8, GRANITE, -.155)
        shop.panel(shop.length/2, 3.5, shop.length/5-.12, 1.45, window("dcb27c"), -.2)
        if m.detail:
            for i in range(1, 5):
                shop.box(i*shop.length/5, .3, .1, .12, 4.8, BRONZE, -.17)
            shop.box(shop.length/2, 3.35, shop.length-.9, .14, .13, BRONZE, -.17)
    # Court lining, lobby and flanking bronze columns.
    mid = w.length/2
    for s in (left, right):
        w.box(s, head-8.4, .32, .3, 8.4, GRANITE, -.15)
        inner = s+(.55 if s == left else -.55)
        w.box(inner, 0, .95, .95, 5.3, BRONZE, -.65)
        if m.detail:
            w.box(inner, 5.3, 1.15, 1.15, .3, DARK, -.65)
            for d in (-.24, 0, .24):
                w.panel(inner+d, .5, .07, 4.4, DARK, -.16)
    w.box(mid, .2, 4*step-.8, .1, 4.4, glass("35403f"), back+.1)
    w.panel(mid, .3, 3.1, 3.2, window("e0b57e"), back+.2)
    w.box(mid, 4.7, 4*step-.5, 1.1, .35, BRONZE, back+.6)
    for i in range(4):
        w.panel(left+(i+.5)*step, 7.2, 2.1, 4.2, glass("38514d"), back+.05)
    if m.detail:
        for i in range(9):
            w.box(left+.45+i*(4*step-.9)/8, .2, .1, .16, 4.4, BRONZE, back+.18)
    # Two staffs over the court. Both cloths are plain of lettering or badges.
    for s, american in ((left+2.5, True), (right+1.1*step, False)):
        foot, tip = w.pt(s, 13.9, .05), w.pt(s, 17.3, 2.7)
        m.beam(foot, tip, .055, STEEL, 5)
        if american:
            stripes = 7 if m.detail else 1
            for i in range(stripes):
                p = w.xy(s, 1.15+(i+.5)*1.3/stripes)
                m.box(*p, 13.7+i*.1, .05, 1.3/stripes, 2.1, "b34a48" if i % 2 == 0 else "eee9df",
                      atan2(w.sn, w.cs))
            m.box(*w.xy(s, 2.13), 15.2, .09, .62, 1.05, "34486d", w.angle)
        else:
            m.box(*w.xy(s, 1.65), 13.8, .05, 1.1, 2.4, "34353a", w.angle)

    # New Street elevation, with service openings at the pavement.
    punched(m, NEW, 5.2, SIXTH, 5, 12, GREEN, GRANITE)
    n = m.wall(*NEW)
    n.box(n.length/2, -.5, n.length, .3, 5.7, GRANITE, -.15)
    for i in range(6):
        door = i in (1, 4)
        n.panel((i+.5)*n.length/6, .1, 4.1, 3.9, DARK if door else glass("344a48"), .04)
        if m.detail:
            for k in range(1, 5):
                if door:
                    n.panel((i+.5)*n.length/6, .1+k*.78, 4, .06, STEEL, .07)
                else:
                    n.panel((i+.5)*n.length/6-2.05+k*.82, .1, .08, 3.9, BRONZE, .07)


def shaft(m):
    # The New Street wing stops at the residential floors.
    m.prism([*inset(m, SHAFT, .3), *inset(m, NEW, .3)], BASE-.35, SIXTH-.3, GRANITE, cap=ROOF)
    body(m, SHAFT, REAR, SIXTH-.3, LEDGE-.3, PAVER)
    body(m, CROWN, REAR, LEDGE-.3, TOP-.05, ROOF)

    punched(m, SHAFT, BASE-.35, SIXTH, 1, 9, GREEN, GRANITE)
    w = punched(m, SHAFT, SIXTH, LEDGE, 14, 9, BLUE, PRECAST, joints=3)
    punched(m, REAR, SIXTH, GLAZED, 17, 12, BLUE, PRECAST, joints=3)
    punched(m, CROWN, LEDGE, GLAZED, 3, 9, BLUE, PRECAST, joints=3)
    # Stone shelf and rounded bronze rail over the sixth floor.
    w.box(w.length/2, SIXTH-.35, w.length, 1.1, .45, COPING, .5)
    m.beam(w.pt(.2, SIXTH+.32, .72), w.pt(w.length-.2, SIXTH+.32, .72), .27, BRONZE,
           8 if m.detail else 5)
    # Pale edge at the high Broad Street setback.
    w.box(w.length/2, LEDGE, w.length, .34, .55, COPING, -.17)

    glazed(m, CROWN, 3, .3)
    glazed(m, REAR, 3, 0)

    south = m.wall(REAR[1], CROWN[0])
    if m.detail:
        for z in (81, 87.8, 94.6, 101.4):
            south.panel(south.length/2, z, south.length-.4, .09, JOINT, .03)
        for i in range(1, 5):
            south.panel(i*south.length/5, 78, .09, TOP-78, JOINT, .035)

    # Low upstands leave the roof terraces visible.
    b = m.wall(*BROAD)
    b.box(b.length/2, BASE, b.length, .55, .28, COPING, -.28)
    n = m.wall(*NEW)
    n.box(n.length/2, SIXTH, n.length, .4, .5, COPING, -.2)


def roof(m):
    ring = [*CROWN, *REAR]
    m.cap([(6.3, -16.95), (9.5, -17.6), (13.65, 9.8), (9.1, 12.4)], TOP+.03, PAVER)
    parapet(m, ring, TOP, 1, COPING)

    # Glass club room with a pale framed roof.
    m.prism(CLUB, TOP, 114.55, glass(SKY), cap=False)
    m.prism(CLUB, 114.55, 115, STEEL, cap="a8bec4")
    for i, w in enumerate(m.walls(CLUB)[:3]):
        w.box(w.length/2, TOP+3.1, w.length, .16, .3, STEEL, .05)
        if i != 1:
            w.panel(w.length*.63, TOP+.3, 2.2, 2.6, window("d9b98f"), .06)
        if m.detail:
            count = round(w.length/1.6)
            for k in range(count+1):
                w.box(k*w.length/count, TOP, .11, .14, 6.6, STEEL, .06)

    m.prism(STAIR, TOP, 112.5, PRECAST, cap="8fa39c")
    # Open-topped plant screen, with the equipment visible inside it.
    m.sides(SCREEN, TOP, SCREEN, 118.2, PRECAST)
    m.cap(SCREEN, 112.4, "706c67")
    for w in m.walls(SCREEN):
        m.quad(w.pt(w.length, 112.4, -.25), w.pt(0, 112.4, -.25),
               w.pt(0, 118.2, -.25), w.pt(w.length, 118.2, -.25), "8f7d6f")
        m.quad(w.pt(0, 118.2), w.pt(w.length, 118.2), w.pt(w.length, 118.2, -.25),
               w.pt(0, 118.2, -.25), COPING)
    # Broad conical water tank.
    n = 20 if m.detail else 10
    m.column(-1.6, -8.9, 112.4, 2.7, 5.1, "8d6d50", n, cap=False)
    m.column(-1.6, -8.9, 117.5, 2.95, 1.1, "c49a6c", n, upper=0)
    # Two packaged cooling units, four fans apiece.
    for x, y in ((-3.6, -3.1), (2.2, -5.4)):
        m.box(x, y, 112.4, 4.1, 3.5, 4.1, STEEL, -.38, bottom=False)
        for a in (-1, 1):
            for b in (-.83, .83):
                px, py = x+a*.928+b*.371, y-a*.371+b*.928
                m.column(px, py, 116.5, .68, .22, DARK, 12 if m.detail else 6)
        if m.detail:
            m.box(x, y, 113.1, 4.2, 3.6, .15, DARK, -.38)
            m.box(x, y, 114.9, 4.2, 3.6, .15, DARK, -.38)
    if m.detail:
        # Loungers and planters on the Broad Street terrace.
        for i in range(5):
            m.box(8.05+i*.68, -12+i*4.2, TOP+.05, .75, 2, .38, "ece5d8", -.16)
        for i in range(4):
            m.box(9.75+i*.61, -13.6+i*3.8, TOP+.05, .6, 1.5, .75, "617451", -.16)
        for x, y in ((-12, -7), (-9.6, -.5), (-7.4, 5.5)):
            m.box(x, y, TOP, 1.4, 2, .9, STEEL, -.36, bottom=False)


def build(m):
    podium(m)
    shaft(m)
    roof(m)
