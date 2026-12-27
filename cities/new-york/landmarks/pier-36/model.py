"""Pier 36. A long waterfront cargo shed on the East River, now shared by a
sanitation depot and the Basketball City courts, with four old cargo gantries.

Local x runs along the river toward the Williamsburg Bridge, y toward South
Street. The river wall is at y=-24.47 and the bulkhead edge at about y=-34.3.
"""
from art import clear_glass, glass, metal, window

W, E = -165.27, 165.27
S, N, NOTCH = -24.47, 24.46, 21.39      # river wall, street wall, northeast recess
ENTRY = (115.08, 128.75)                # pale entrance bay
SEAM = 41.03                            # depot to the west, courts to the east
EAVE, RIDGE = 10.06, 11.28
BAY = (E-W)/27
SILL, HEAD = 2.6, 6.55                  # translucent band

BLOCK = "8b7368"
PIER = "7d675d"
PANEL = "dfe3db"
MULLION = "aeb5b2"
NAVY = metal("4b5673")
COPING = metal("3f4a63")
GREY = "9fa5a7"
PALE = "c2c8ca"
SEAMS = "a4acb0"
DARK_ROOF = "5d595a"
TAN_ROOF = "9a8274"
RUST = metal("8a5647")
WALK = metal("5c4a45")
PIPE = "6f5650"
UNIT = metal("d5d8d6")
STEEL = metal("9ba4a6")
PAD = "c9b48c"
CONCRETE = "9c9a94"

GANTRIES = ((2, 6), (8, 12), (15, 19), (21, 25))


def line(i):
    return W+BAY*i


def roof(y):
    return RIDGE-(RIDGE-EAVE)*abs(y)/abs(S)


# Half bays lit at night on each wall, the same at both scales.
LIT = ((3, 4, 11, 19, 30, 31, 40, 49), (6, 15, 16, 27), (2, 9), (4,), (), (5,))


def strip(m, wall, a, b, z, h, tint, out=0):
    wall.panel((a+b)/2, z, b-a, h, tint, out)


def facade(m, wall, bays, side, top=EAVE, skip=(), clear=False):
    """Block base, translucent sheets by half bay, then the plain navy fascia."""
    n = bays*2
    step = wall.length/n
    strip(m, wall, 0, wall.length, 0, SILL, BLOCK)
    strip(m, wall, 0, wall.length, HEAD, top-HEAD, NAVY)
    start = 0
    for i in range(n):                  # merge dark runs, keep lit sheets separate
        if i in LIT[side]:
            if i > start:
                strip(m, wall, start*step, i*step, SILL, HEAD-SILL, PANEL)
            strip(m, wall, i*step, (i+1)*step, SILL, HEAD-SILL, window(PANEL))
            start = i+1
    if start < n:
        strip(m, wall, start*step, n*step, SILL, HEAD-SILL, PANEL)
    if clear:
        strip(m, wall, .4, wall.length-.4, HEAD-1.25, 1.1, glass("5f7f90"), .05)
    if m.detail:
        k = n*4
        for i in range(1, k):
            wall.panel(wall.length*i/k, SILL, .11, HEAD-SILL, MULLION, .07)
        for z in (HEAD+(top-HEAD)/3, HEAD+(top-HEAD)*2/3):
            wall.panel(wall.length/2, z, wall.length, .07, COPING, .05)
        wall.panel(wall.length/2, SILL-.09, wall.length, .18, MULLION, .09)


def post(m, wall, s, w=1.3, top=EAVE-.02):
    wall.box(s, 0, w, .5, top, PIER, .2)


def gantry(m, a, b):
    """Cargo frame standing on the river eave: A-frames, tube girder, catwalk."""
    xs = [line(i) for i in range(a, b+1)]
    top = 19.2
    for x in xs:
        m.beam((x, S-.35, EAVE-.1), (x, S-1.25, top), .21, RUST, 4)
        m.beam((x, S+7.2, roof(S+7.2)), (x, S-1.15, top), .17, RUST, 4)
        m.beam((x, S-.75, 14.1), (x, S+3.75, 14.1), .12, RUST, 3)
        if m.detail:
            m.beam((x, S+3.75, 14.1), (x, S-.35, EAVE+.2), .1, RUST, 3)
            m.beam((x, S-.75, 14.1), (x, S+1.45, 16.55), .1, RUST, 3)
    m.beam((xs[0]-.9, S-1.2, top), (xs[-1]+.9, S-1.2, top), .46, RUST, 8 if m.detail else 5)
    for x, sign in ((xs[0]-.9, -1), (xs[-1]+.9, 1)):
        ring = [(x, S-1.2+u, top+v) for u, v in ((-.33, -.33), (.33, -.33), (.33, .33), (-.33, .33))]
        m.quad(*(ring if sign > 0 else ring[::-1]), RUST)
    mid, length = (xs[0]+xs[-1])/2, xs[-1]-xs[0]+1.2
    m.box(mid, S+.15, 16.5, length, 1.15, .28, WALK)
    m.box(mid, S-.2, EAVE+.24, length, .34, .3, RUST)
    if m.detail:
        for y in (S-.4, S+.7):
            m.box(mid, y, 17.75, length, .07, .07, RUST)
            for i in range((b-a)*4+1):
                m.box(xs[0]+(xs[-1]-xs[0])*i/((b-a)*4), y, 16.78, .07, .07, .97, RUST,
                      top=False, bottom=False)


def shell(m):
    # Roof: a very low gable in two colors, with the recess at the northeast corner.
    for a, b, tint in ((W, SEAM, DARK_ROOF), (SEAM, E, TAN_ROOF)):
        m.quad((a, S, EAVE), (b, S, EAVE), (b, 0, RIDGE), (a, 0, RIDGE), tint)
    m.quad((W, 0, RIDGE), (SEAM, 0, RIDGE), (SEAM, N, EAVE), (W, N, EAVE), DARK_ROOF)
    m.quad((SEAM, 0, RIDGE), (ENTRY[1], 0, RIDGE), (ENTRY[1], N, EAVE), (SEAM, N, EAVE), TAN_ROOF)
    m.quad((ENTRY[1], 0, RIDGE), (E, 0, RIDGE), (E, NOTCH, roof(NOTCH)),
           (ENTRY[1], NOTCH, roof(NOTCH)), TAN_ROOF)

    # River wall
    river = m.wall((W, S), (E, S))
    facade(m, river, 27, 0)
    for a, b in GANTRIES:
        for i in range(a, b+1):
            post(m, river, BAY*i)
    for s in (2.6, river.length-2.6):
        post(m, river, s, 5.2)

    # Street wall. Truck doors serve the depot at the west end.
    depot = m.wall((SEAM, N), (W, N))
    facade(m, depot, 17, 1)
    for i in range(1, 17):
        post(m, depot, depot.length*i/17, 1.0)
    for i in (2, 4, 6, 9, 11, 13, 15):
        s = depot.length*(i+.5)/17
        depot.panel(s, 0, 5.4, 5.2, STEEL, .12)
        if m.detail:
            for j in range(1, 6):
                depot.panel(s, j*.86, 5.4, .07, "7d8789", .16)
            depot.box(s, 5.2, 5.9, .3, .3, COPING, .16)
    courts = m.wall((ENTRY[0], N), (SEAM, N))
    facade(m, courts, 6, 2, clear=True)
    for i in range(7):
        post(m, courts, min(max(.55, courts.length*i/6), courts.length-.55), 1.0)

    # Entrance bay, plain metal with a blank glazed door. No lettering.
    front = m.wall((ENTRY[1], N), (ENTRY[0], N))
    strip(m, front, 0, front.length, 0, EAVE, PALE)
    front.panel(7.2, 0, 6.1, 4.6, glass("7f9a9e"), .08)
    front.panel(7.2, .1, 5.5, 2.95, window("b9d0cc"), .13)
    if m.detail:
        for i in range(1, 16):
            front.panel(front.length*i/16, 4.75, .06, EAVE-4.75, SEAMS, .05)
        for s in (4.15, 7.2, 10.25):
            front.panel(s, 0, .14, 4.6, STEEL, .18)
        front.panel(7.2, 3.05, 6.1, .22, STEEL, .18)
    jog = m.wall((ENTRY[1], NOTCH), (ENTRY[1], N))
    strip(m, jog, 0, jog.length, 0, EAVE, PALE)
    m.column(ENTRY[1]+.3, NOTCH+.5, 0, 1.95, 8.7, clear_glass("b8cdd6"), 16 if m.detail else 8,
             cap=GREY)
    m.column(ENTRY[1]+.3, NOTCH+.5, 0, 1.6, 8.5, metal("9fb1bc"), 16 if m.detail else 8, cap=False)
    m.column(ENTRY[1]+.3, NOTCH+.5, 4.5, 2.02, .45, PALE, 16 if m.detail else 8)
    recess = m.wall((E, NOTCH), (ENTRY[1], NOTCH))
    facade(m, recess, 3, 3, roof(NOTCH), clear=True)
    for s in (1.6, recess.length/3, recess.length*2/3):
        post(m, recess, s, 1.0)
    recess.panel(28.5, 0, 3.2, 2.45, glass("51636a"), .09)

    # End walls follow the gable.
    for wall, body, side in ((m.wall((W, N), (W, S)), GREY, 4), (m.wall((E, S), (E, NOTCH)), None, 5)):
        ys = wall.length
        if body:
            strip(m, wall, 0, ys, 0, SILL, BLOCK)
            strip(m, wall, 0, ys, SILL, EAVE-1.0-SILL, body)
            strip(m, wall, 0, ys, EAVE-1.0, 1.0, NAVY)
            for s in (2.0, 13.5, ys-2.0):
                post(m, wall, s, 4 if s != 13.5 else 2.4, EAVE-1.0)
            if m.detail:
                for i in range(1, 32):
                    wall.panel(ys*i/32, SILL, .06, EAVE-1.0-SILL, "99a1a4", .05)
        else:
            facade(m, wall, 4, side)
            for i in range(1, 4):
                post(m, wall, ys*i/4, 1.1)
            post(m, wall, 2.0, 4)
            post(m, wall, ys-1.5, 3)
    m.tri((W, N, EAVE), (W, S, EAVE), (W, 0, RIDGE), NAVY)
    m.quad((E, S, EAVE), (E, NOTCH, EAVE), (E, NOTCH, roof(NOTCH)), (E, 0, RIDGE), NAVY)

    # Coping, a small step above the roof edge.
    m.box(0, S, EAVE-.04, E-W+.4, .4, .28, COPING)
    m.box((W+ENTRY[0])/2, N, EAVE-.04, ENTRY[0]-W+.2, .4, .28, COPING)
    m.box((ENTRY[0]+ENTRY[1])/2, N, EAVE-.04, ENTRY[1]-ENTRY[0], .44, .34, PALE)
    m.box((ENTRY[1]+E)/2, NOTCH, roof(NOTCH)-.04, E-ENTRY[1]+.2, .4, .28, COPING)
    for x, far in ((W, N), (E, NOTCH)):
        for y in (S, far):
            z = roof(y)+.08
            a, b = ((x, y), (x, 0)) if y > 0 else ((x, 0), (x, y))
            za, zb = (z, RIDGE+.08) if y > 0 else (RIDGE+.08, z)
            u = .2
            m.quad((x-u, a[1], za+.16), (x-u, b[1], zb+.16), (x+u, b[1], zb+.16), (x+u, a[1], za+.16), COPING)
            m.quad((x-u, a[1], za-.16), (x-u, b[1], zb-.16), (x-u, b[1], zb+.16), (x-u, a[1], za+.16), COPING)
            m.quad((x+u, b[1], zb-.16), (x+u, a[1], za-.16), (x+u, a[1], za+.16), (x+u, b[1], zb+.16), COPING)


def rooftop(m):
    def fan(x, y, r=.62):
        z = roof(y)
        m.box(x, y, z-.05, r*2, r*2, .5, STEEL, bottom=False)
        m.column(x, y, z+.45, r*1.15, .62, UNIT, 8 if m.detail else 5, r*.6)

    def unit(x, y, w, d, h, tint=UNIT):
        z = roof(y)-.08
        m.box(x, y, z, w, d, h, tint, bottom=False)
        if m.detail:
            m.box(x, y, z+h, w*.7, d*.7, .1, "747e80", bottom=False)

    def run(x1, y1, x2, y2):
        w = .42
        z1, z2 = roof(y1)+.5, roof(y2)+.5
        if y1 == y2:
            m.box((x1+x2)/2, y1, z1-.18, abs(x2-x1), w, .32, PIPE)
        else:
            m.beam((x1, y1, z1), (x2, y2, z2), .22, PIPE, 4)

    # Depot: two regular rows of ventilators and long utility runs.
    for i in range(15):
        fan(line(1.5+i), -3.2)
        if i not in (4, 9):
            fan(line(1.8+i), -11.6)
    for x1, y1, x2, y2 in ((-153, 15.5, -99, 15.5), (-134.5, 15.5, -134.5, -11.0),
                           (-134.5, 5.2, -80, 5.2), (-80, 5.2, -80, 21.5),
                           (-145, -4.6, 8, -4.6), (-145, -13.2, 38, -13.2),
                           (-92, 5.2, -92, -13.2), (-44, 22, -44, -4.6),
                           (-26, 20, -26, 14.5), (-26, 14.5, 10, 14.5), (10, 14.5, 10, 6.5), (10, 6.5, 37, 6.5),
                           # Courts
                           (55, 22, 55, -.8), (55, -.8, 91, -.8), (91, 8, 91, -10.5), (91, -10.5, 146, -10.5),
                           (146, -10.5, 146, -15.5), (146, -15.5, 158, -15.5), (109, 22, 109, 10.5),
                           (109, 10.5, 157, 10.5), (157, 20, 157, 4)):
        run(x1, y1, x2, y2)
    for x, y in ((58, 18.0), (94, 17.5), (130, 17.0), (159, 3.5), (57, -18.2), (94, -18.2), (130, -18.2)):
        unit(x, y, 2.2, 3.8, 1.7, STEEL)
    for x, y in ((87.5, 8.2), (88.5, -3.0), (112, 8.0), (113, -3.0)):
        unit(x, y, 3.1, 2.9, 1.5)
    for x, y in ((58, 10), (95, 10.5), (95, -6), (58, -7.5), (131, 9), (131, -6), (143, -6)):
        fan(x, y, .8)
    for x in (-50, -42):
        unit(x, 21.2, 3.0, 2.4, 1.7)
    unit(-26, 21.0, 2.0, 2.8, 1.6)
    if m.detail:
        for i in range(28):             # small curbs and hatches, evenly simplified
            x, y = line(1.1+i*.56), (19.0, 11.6, 9.0, 18.0)[i % 4]
            m.box(x, y, roof(y)-.05, 1.05, 1.05, .42, "a9b0b1", bottom=False)
        for x1, x2, y in ((44, 113, -21.0), (62, 90, 17.5), (113, 156, -21.0)):
            m.quad((x1, y-.4, roof(y-.4)+.09), (x2, y-.4, roof(y-.4)+.09),
                   (x2, y+.4, roof(y+.4)+.09), (x1, y+.4, roof(y+.4)+.09), PAD)
        for y1, y2, x in ((1, 1+NOTCH-3, 160.8), (-21, -1, 160.8)):
            m.quad((x-.4, y1, roof(y1)+.09), (x+.4, y1, roof(y1)+.09),
                   (x+.4, y2, roof(y2)+.09), (x-.4, y2, roof(y2)+.09), PAD)


def apron(m):
    """Railing and furniture on the existing river walk. The map keeps its deck."""
    y = -33.75
    spans = ((-164, -92), (-88, -20), (-16, 52), (56, 124), (128, 164))
    for a, b in spans:
        m.box((a+b)/2, y, 1.05, b-a, .1, .1, STEEL)
        if m.detail:
            m.box((a+b)/2, y, .55, b-a, .05, .05, STEEL, bottom=False)
            n = round((b-a)/3)
            for i in range(n+1):
                m.box(a+(b-a)*i/n, y, 0, .1, .1, 1.08, STEEL, top=False, bottom=False)
    if m.detail:
        for i in range(17, 27, 2):
            x = line(i+.5)
            m.box(x, -26.3, 0, 1.9, 1.5, .85, CONCRETE)
            m.column(x, -26.3, .85, .72, 1.9, "49683f", 7, 0)
            for dx in (3.2, 5.8):
                m.box(x+dx, -26.0, .42, 1.9, .5, .08, STEEL)
                m.box(x+dx, -25.75, .5, 1.9, .07, .42, STEEL, bottom=False)
                for u in (-.75, .75):
                    m.box(x+dx+u, -26.0, 0, .08, .45, .42, STEEL, top=False, bottom=False)


def build(m):
    shell(m)
    for a, b in GANTRIES:
        gantry(m, a, b)
    rooftop(m)
    apron(m)
    for i in (2, 6, 10, 15, 19, 23):
        m.light(line(i), S-1.6, 5.2, 8, "ffd9a0", False)
    m.light(121.5, N+2.2, 4.4, 9, "ffe0b0", False)


PLACE = dict(name="Pier 36", at=[-73.9862754, 40.7096522], angle=7.219, group="attraction",
             view=[0, -6, 6, 16.95, 56, -24], detail=70,
             replace=[[0, 0, 326, 44]])
