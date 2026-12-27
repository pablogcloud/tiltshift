"""45 Broadway Atrium. Tan brick and ribbon glass, notched into sawtooth corners."""
from math import cos, pi
from art import brick, glass, metal, room_window, warm

# Local x runs along the south lot line toward Broadway, y toward Exchange Alley.
PLACE = dict(name="45 Broadway", at=[-74.0132662, 40.7065493], angle=-29.835,
             group="tower", detail=70, view=[0, 0, 68, 17.85, 50, 112],
             anchor=[0, 0, 123.6], replace=[[0, 0, 12, 10]])

BRICK = brick("d3c1a6")
SHADE = brick("b7a48a")
PANE = glass("4b6473")
DARK = glass("2f424e")
BAR = metal("39464d")
STEEL = metal("b9c0c2")
COPING = "d9ccb5"
DECK = "bfc1bd"
GRAVEL = "a8977f"
MARBLE = "303a38"

FLOOR = 3.71          # 26 equal storeys from the podium terrace to the roof
PODIUM = 26.1
ROOF = PODIUM+26*FLOOR
SILL, HEAD = 1.0, .85  # brick above and below each floor line
REVEAL = .24


def at(points):
    """Lot measurements from the southwest corner to the model origin."""
    return [(u-29, v-12) for u, v in points]


LOT = at([(0, 0), (57.3, 0), (58.52, 24.49), (0, 24.49)])
FRONT = [(8.3, 0), (57.3, 0), (57.82, 10.4), (53.9, 10.4)]
# Each stage: first floor, last floor and plan. Terraces fill the notches.
STAGES = [
    (0, 2, at(FRONT+[(53.9, 24.3), (8.3, 24.3)])),
    (2, 4, at(FRONT+[(53.9, 15.1), (49.2, 15.1), (49.2, 24.3), (8.3, 24.3)])),
    (4, 8, at(FRONT+[(53.9, 15.1), (49.2, 15.1), (49.2, 19.5), (44.6, 19.5),
                     (44.6, 24.3), (12.8, 24.3), (12.8, 14.5), (8.3, 14.5)])),
    (8, 26, at(FRONT+[(53.9, 15.1), (49.2, 15.1), (49.2, 19.5), (44.6, 19.5),
                      (44.6, 24.3), (17.3, 24.3), (17.3, 19.3), (12.8, 19.3),
                      (12.8, 14.5), (8.3, 14.5)])),
]
TERRACES = [
    (0, at([(57.82, 10.4), (58.52, 24.49), (53.9, 24.49)])),
    (0, at([(8.3, 24.49), (0, 24.49), (0, 0), (8.3, 0)])),
    (2, at([(53.9, 15.1), (53.9, 24.3), (49.2, 24.3)])),
    (4, at([(49.2, 19.5), (49.2, 24.3), (44.6, 24.3)])),
    (4, at([(12.8, 24.3), (8.3, 24.3), (8.3, 14.5)])),
    (8, at([(17.3, 24.3), (12.8, 24.3), (12.8, 19.3)])),
]


def inset(ring, amounts):
    """Move every edge inward by its own distance and mitre the corners."""
    lines = []
    for (a, b), d in zip(zip(ring, ring[1:]+ring[:1]), amounts):
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = (dx*dx+dy*dy)**.5
        lines.append((a[0]-dy/k*d, a[1]+dx/k*d, dx/k, dy/k))
    out = []
    for i, (x2, y2, u2, v2) in enumerate(lines):
        x1, y1, u1, v1 = lines[i-1]
        t = ((x2-x1)*v2-(y2-y1)*u2)/(u1*v2-v1*u2)
        out.append((x1+u1*t, y1+v1*t))
    return out


def ribbons(m, ring, z, top, floors, blank, first):
    """Recessed glass behind continuous brick spandrels."""
    core = inset(ring, [0 if i in blank else REVEAL for i in range(len(ring))])
    for i, w in enumerate(m.walls(core)):
        if i in blank:
            w.panel(w.length/2, z, w.length, top-z, BRICK, 0)
            continue
        w.panel(w.length/2, z, w.length, top-z, PANE, 0)
        n = max(1, round(w.length/1.55))
        bay = w.length/n
        if m.detail:
            for j in range(1, n):
                w.panel(j*bay, z, .09, top-z, BAR, .05)
        rooms = max(1, round(w.length/3.1))
        step = w.length/rooms
        for f in floors:
            for j in range(rooms):
                tint = room_window("7f959d", *w.pt((j+.5)*step, f+SILL))
                if tint.kind == 67:
                    w.panel((j+.5)*step, f+SILL, step-.16, FLOOR-SILL-HEAD, tint, .03)
    for k, f in enumerate(list(floors)+[top]):
        low = z if k == 0 else f-HEAD
        high = top if f == top else f+SILL
        for i, w in enumerate(m.walls(ring)):
            if i not in blank:
                w.panel(w.length/2, low, w.length, high-low, BRICK, 0)
        if f != top:
            m.cap(ring, high, SHADE)
        if k or first:
            m.cap(ring[::-1], low, SHADE)


def parapet(m, path, z, h=SILL):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .32, h, BRICK, -.16, top=COPING)


def street(m):
    """Two arcades under the podium, with the upper lobby curving back."""
    soffit, west, over = 8.2, 5.4, PODIUM-3*FLOOR-HEAD
    south, north = -12, 12.49
    # Ground floor walls and the overhanging second level.
    m.prism(at([(4.6, 0), (50.3, 0), (50.3, 13), (48, 13), (48, 24.49), (4.6, 24.49)]),
            0, soffit, SHADE, False)
    n = 10 if m.detail else 5
    curve = [(50.9+6.85*(.5+.5*cos(pi*i/n)), 9+13*i/n) for i in range(n+1)]
    upper = at([(0, 0), (57.3, 0)]+curve+[(50.9, 24.49), (0, 24.49)])
    m.prism(upper, soffit, over, BRICK, False, bottom=True)
    m.box(2.3-29, .245, west, 4.6, 24.49, soffit-west, BRICK, top=False)
    for i, w in enumerate(m.walls(upper)):
        if 1 <= i <= n+2:
            w.panel(w.length/2, 9.9, w.length, over-10.25, DARK, .05)
            if m.detail:
                w.panel(w.length, 9.9, .08, over-10.25, BAR, .09)
    # Broadway: polished columns, a brick wall south and tall entry glazing north.
    for v, top in ((4.6, soffit), (12, soffit), (19.4, over)):
        m.column(55.3-29, v-12, 0, .5, top, STEEL, 14 if m.detail else 8, cap=False)
        if m.detail:
            m.column(55.3-29, v-12, top-1.1, .56, 1.1, SHADE, 14, cap=False)
    m.box(53.6-29, north-.6, 0, 9.6, 1.2, over, MARBLE, top=False)
    m.box(53.8-29, south+.3, 0, 7, .6, soffit, SHADE, top=False)
    entry = m.wall((48-29, 13.2-12), (48-29, 23.3-12))
    c = entry.length/2
    entry.panel(c, .1, entry.length, soffit-.3, DARK, .05)
    entry.panel(c, .5, 3.4, 2.7, warm("d9b98a"), .1)
    if m.detail:
        for j in range(1, 7):
            entry.panel(j*entry.length/7, .1, .1, soffit-.3, STEEL, .14)
        for z in (3.3, 5.7):
            entry.panel(c, z, entry.length, .12, STEEL, .14)
        for v in (2.2, 21.2):
            m.box(53.2-29, v-12, 0, 2.2, 1.5, .95, MARBLE, top="5f7a4c")
    m.light(53-29, 6, soffit-.6, 7, "ffc48c")
    # Trinity Place: four round brick piers and a tall glazed second level.
    for v in (2.2, 8.9, 15.6, 22.3):
        m.column(1-29, v-12, 0, .72, west, BRICK, 14 if m.detail else 8, cap=False)
    w = m.wall((-29, north), (-29, south))
    w.panel(w.length/2, 6.5, w.length-1.8, over-6.9, DARK, .05)
    for j, z in ((2, 6.6), (3, 6.6), (8, 10.1)):
        w.panel(.9+(j+.5)*(w.length-1.8)/12, z, 1.7, 3.1, warm("6d8088"), .07)
    if m.detail:
        for j in range(1, 12):
            w.panel(.9+j*(w.length-1.8)/12, 6.5, .1, over-6.9, BAR, .09)
        w.panel(w.length/2, 9.9, w.length-1.8, .16, BAR, .1)
    shop = m.wall((4.6-29, north), (4.6-29, south))
    shop.panel(4.2, .1, 5, 3.9, DARK, .05)
    shop.panel(12.2, .1, 5.4, 3.9, DARK, .05)
    shop.panel(4.2, .4, 1.7, 2.3, warm("d9b98a"), .1)
    shop.panel(20, .1, 5.2, 3.9, "4c4f4f", .05)
    if m.detail:
        for s in (2.9, 5.5, 10.4, 12.2, 14):
            shop.panel(s, .1, .1, 3.9, BAR, .1)
        for k in range(6):
            shop.panel(20, .6+k*.6, 5.2, .07, "343737", .1)
    m.light(2.6-29, 4, west-.6, 6, "ffc48c")
    # Three ribbon floors on both streets, blank against the lot-line neighbors.
    floors = [PODIUM-k*FLOOR for k in (3, 2, 1)]
    ribbons(m, LOT, over, PODIUM, floors, {0, 2}, True)
    m.cap(LOT, PODIUM, DECK)
    for a, b in (LOT[1:3], (LOT[3], LOT[0])):
        w = m.wall(a, b)
        for s in (.45, w.length-.45):
            w.box(s, over, .9, REVEAL, PODIUM-over, BRICK, -REVEAL/2, top=False)


def rooftop(m):
    z, top = ROOF, 130.4
    parapet(m, STAGES[-1][2]+STAGES[-1][2][:1], z, 1.05)
    # The brick screen is open to the sky around a tank and cooling towers.
    x0, x1, y0, y1 = -7.7, 12, -12, 2.3
    screen = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for a, b in zip(screen, screen[1:]+screen[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .35, top-z, BRICK, -.175)
    m.box(6.1, -8, z, 11.7, 7.2, top-z-.35, BRICK, top=GRAVEL, bottom=False)
    if m.detail:
        room = [(.25, -11.6), (.25, -4.4), (11.65, -4.4)]
        for a, b in zip(room[::-1], room[::-1][1:]):
            w = m.wall(a, b)
            w.box(w.length/2, top-.35, w.length, .3, .35, SHADE, -.15)
    n = 24 if m.detail else 12
    m.column(-3.4, -8.1, z, 2.85, 8, metal("9ba6aa"), n, cap=False)
    m.column(-3.4, -8.1, z+8, 2.95, 132.1-z-8, metal("c0c6c7"), n, upper=0)
    m.box(-.7, -1, z, 12.3, 4.4, 129.5-z, metal("aeb7b8"), top="c9cdcb", bottom=False)
    for x in (-4.7, -.9, 3.2):
        m.column(x, -1, 129.5, 1.55, .3, metal("66737a"), 16 if m.detail else 8, cap="3b464c")
        if m.detail:
            for k in range(3):
                m.box(x, -1, 129.82, 2.9, .32, .06, STEEL, k*pi/3, bottom=False)
            m.column(x, -1, 129.8, .38, .22, STEEL, 8)
    # Low plant by the south wall, west of the screen.
    m.box(-12.4, -10.7, z, 8, 1.8, 3.7, metal("98a3a6"), bottom=False)
    if m.detail:
        for x in (-15, -12.4, -9.8):
            m.box(x, -10.7, z+3.7, 1.7, 1.2, .14, BAR, bottom=False)
        # Ballast lies inside a pale walkway around the notched edge.
        m.prism([(12.4, -9), (22.5, -9), (25, -4.5), (20.5, -2.8), (12.4, -2.8)],
                z, z+.1, GRAVEL)
        m.prism([(-8, 2.7), (12.4, 2.7), (12.4, -1.5), (17.4, -.6), (12, 7.2), (-7, 7.2)],
                z, z+.1, GRAVEL)
        m.prism([(-17, -5), (-8.1, -5), (-8.1, 2.4), (-16, -1)], z, z+.1, GRAVEL)


def build(m):
    street(m)
    for first, last, ring in STAGES:
        z, top = PODIUM+first*FLOOR, PODIUM+last*FLOOR
        ribbons(m, ring, z, top, [z+k*FLOOR for k in range(last-first)], {0}, False)
        m.cap(ring, top, DECK)
    for f, path in TERRACES:
        parapet(m, path, PODIUM+f*FLOOR)
    rooftop(m)
