"""Westinghouse Building: tan brick over a limestone base, stepping back twice."""
from math import hypot
from art import ashlar, brick, brass, glass, metal, room_window, window

PLACE = dict(name="Westinghouse Building", at=[-74.01006, 40.70919], angle=-30.8525,
             group="tower", detail=70, view=[-2, -2, 41, 18.35, 60, 91],
             anchor=[-3, 1, 93], replace=[[-2, 0, 14, 12]])

# Local +X runs east along Liberty Street and +Y north along Broadway.
NW, SW, SE = (-20.86, 15.21), (-22.72, -15.74), (19.31, -15.76)
COURT = [(20.5, 4.3), (1.2, 4.3), (1.2, 13.88)]
TIERS = [([NW, SW, SE], 18.2, 57.4),
         ([(-18.95, 15.09), (-19.7, -13.1), (19.47, -13.1)], 57.4, 71.9),
         ([(-17.2, 14.98), (-17.8, -11.0), (19.59, -11.0)], 71.9, 82.3)]
REAR = [(1.2, 4.3), (20.5, 4.3), (20.66, 6.87), (20.93, 11.3), (11.22, 11.3),
        (11.34, 13.27), (1.2, 13.88)]
STUB = [(11.22, 11.3), (20.93, 11.3), (21.01, 12.68), (21.18, 18.97), (18.89, 19.1),
        (13.01, 19.46), (13.1, 20.95), (11.81, 21.03), (11.34, 13.27)]

BRICK = brick("d3bd9d")
PLAIN = brick("c4b093")
STONE = ashlar("d9d1c0")
TRIM = "e6decd"
CARVED = "b9ae9a"
ROOF = "bdb5a6"
GRANITE = "8d8881"
FRAME = metal("35383a")
BRONZE = metal("6d5a3c")
SIGN = "45484a"
GLASS = "4b5a65"


def offset(path, d):
    """Mitre an open street line outward. Positive d is toward the street."""
    normal = []
    for (a, b), (c, e) in zip(path, path[1:]):
        k = hypot(c-a, e-b)
        normal.append(((e-b)/k, (a-c)/k))
    out = []
    for i, (x, y) in enumerate(path):
        u = normal[max(i-1, 0)]
        v = normal[min(i, len(normal)-1)]
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+k*(u[0]+v[0]), y+k*(u[1]+v[1])))
    return out


def band(m, path, z, top, out, back=0, tint=TRIM):
    """A continuous course or parapet, closed at both party walls."""
    a, b = offset(path, out), offset(path, -back)
    m.prism(a+b[::-1], z, top, tint, bottom=out > .2)


def sash(m, w, s, z, width, height, floor_tint=GLASS):
    pane = room_window(floor_tint, *w.pt(s, z))
    if m.detail:
        w.panel(s, z-.08, width+.16, height+.16, FRAME, .04)
        w.panel(s, z, width, height, pane, .08)
        w.panel(s, z+height*.5, width, .1, FRAME, .11)
        w.panel(s, z-.3, width+.4, .22, TRIM, .09)
    else:
        w.panel(s, z, width+.1, height+.1, pane, .1)


def base(m, w, count, broadway):
    step = w.length/count
    for i in range(count):
        s = step*(i+.5)
        if broadway and i == 1:
            # Bronze lobby doors inside a blank carved surround.
            w.panel(s, .05, 5, 5.1, CARVED, .07)
            w.panel(s, .05, 3.7, 3.9, BRONZE, .12)
            w.panel(s, 2.75, 3.3, 1.05, window("a88b5c"), .17)
            for j in (-1, 0, 1):
                w.panel(s+j*1.12, .25, .95, 2.35, window("8d774f"), .17)
            if m.detail:
                w.panel(s, 4.35, 4.3, .55, TRIM, .11)
        else:
            w.panel(s, .55, 4.7, 4.45, FRAME, .07)
            lamp = window("6f6a5e") if (i*2+broadway) % 5 in (0, 1) else glass(GLASS)
            for j in (-1, 0, 1):
                w.panel(s+j*1.5, .7, 1.38, 2.95, lamp, .13)
            w.panel(s, 3.85, 4.6, .85, SIGN, .15)
            if m.detail:
                w.box(s, 5.0, 4.9, .3, .16, TRIM, .12)
        # Second and third floors share a bay, with a carved spandrel.
        for z, h in ((6.7, 2.75), (10.55, 2.55)):
            w.panel(s, z-.1, 4.4, h+.2, FRAME, .05)
            pane = room_window(GLASS, *w.pt(s, z))
            if m.detail:
                for x, width in ((-1.62, .9), (0, 2.1), (1.62, .9)):
                    w.panel(s+x, z, width, h, pane, .09)
            else:
                w.panel(s, z, 4.1, h, pane, .12)
        if m.detail:
            w.panel(s, 9.6, 4.3, .75, CARVED, .06)
            for x in (-1.35, 0, 1.35):
                w.panel(s+x, 9.72, 1, .5, TRIM, .1)
            w.box(s, 13.2, .5, .42, .8, TRIM, .12)
            w.panel(s, 14.55, .62, 2.3, CARVED, .07)
            w.panel(s-step/2+.75 if i else .85, 14.6, .8, 2.2, TRIM, .05)
        for x in (-1.28, 1.28):
            sash(m, w, s+x, 14.5, 1.7, 2.3)


def offices(m):
    for level, (path, z, top) in enumerate(TIERS):
        ring = path+COURT
        m.prism(ring, z, top, BRICK, ROOF)
        floors = (11, 4, 3)[level]
        rise = (top-z)/floors
        for street in range(2):
            w = m.wall(path[street], path[street+1])
            count = 5 if street == 0 else 7 if level == 0 else 6
            step = w.length/count
            for i in range(count):
                for j in range(floors):
                    for x in (-1.28, 1.28):
                        sash(m, w, step*(i+.5)+x, z+j*rise+.8, 1.68, 2.08)
        # Plainer openings face the rear light court and the lower eastern roofs.
        plain = [m.wall(COURT[0], COURT[1]), m.wall(COURT[1], COURT[2])]
        if z > 43:
            plain.append(m.wall(path[2], COURT[0]))
        for w in plain:
            count = round(w.length/3.3)
            for i in range(count):
                for j in range(floors):
                    s = w.length*(i+.5)/count
                    h = z+j*rise+.85
                    pane = room_window("4c565c", *w.pt(s, h))
                    w.panel(s, h, 1.4, 1.95, pane, .07)
        if level == 0:
            for j in (3, 6, 9):
                band(m, path, z+j*rise-.02, z+j*rise+.32, .22)
        # Coping, then a solid parapet with a shadowed course below it.
        band(m, path, top-.62, top-.2, .5 if level == 0 else .32)
        if level == 1:
            band(m, path, top, top+.55, .06, .4)
            for street in range(2):
                w = m.wall(path[street], path[street+1])
                count = 14 if street else 10
                for i in range(count):
                    w.box(w.length*(i+.5)/count, top+.55, 1.75, .46, .75, TRIM, -.17)
        else:
            band(m, path, top, top+1.1, .06, .36, BRICK)
            band(m, path, top+1.1, top+1.28, .16, .46)


def roof(m):
    # Low parapet beside the court on the highest roof.
    band(m, [TIERS[2][0][2]]+COURT, 82.3, 83.3, 0, .32, PLAIN)
    # Machine penthouse and the lower stair block beside it.
    m.box(-3.05, 1.45, 82.3, 13.7, 5.5, 9.75, PLAIN, top="b9b9b4", bottom=False)
    m.box(-3.05, 1.45, 92.05, 14, 5.8, .3, TRIM)
    m.box(-6.5, 7.3, 82.3, 5.8, 6, 3.1, PLAIN, top=ROOF, bottom=False)
    m.box(-7.35, 5.55, 85.4, 4.6, 2.6, 2.8, PLAIN, top=ROOF, bottom=False)
    if m.detail:
        m.box(1.9, .2, 92.35, 1.5, 1.5, .55, metal("c5c8c6"), bottom=False)
        w = m.wall((-9.9, -1.3), (3.8, -1.3))
        for s in (2.5, 6.8, 11.1):
            w.panel(s, 84.2, 1.7, 2, glass("4c565c"), .05)
            w.panel(s, 88.3, 1.7, 1.5, FRAME, .05)
        m.box(-16, 13, 82.3, .9, .9, 1.5, metal("8d9290"), bottom=False)


def build(m):
    path = TIERS[0][0]
    m.prism(path+COURT, -2, 18.2, STONE, cap=False)
    streets = [m.wall(path[0], path[1]), m.wall(path[1], path[2])]
    band(m, path, -2, .5, .1, tint=GRANITE)
    band(m, path, 5.45, 5.95, .32)
    band(m, path, 17.35, 17.8, .3)
    band(m, path, 17.8, 18.2, .62)
    base(m, streets[0], 5, True)
    base(m, streets[1], 7, False)
    offices(m)
    m.prism(REAR, -2, 8.9, PLAIN, ROOF)
    m.prism(STUB, -2, 11.4, PLAIN, ROOF)
    roof(m)
    # Two angled poles flank the entrance bay. No banners.
    for i in (1, 2):
        s = streets[0].length*i/5
        m.beam(streets[0].pt(s, 9.6, 0), streets[0].pt(s, 14.2, 3.4), .07, brass("b79a5e"), 5)
