"""Pier 57, the 1954 liner terminal at 15th Street with its roof park.

Local x runs along the shed toward Eleventh Avenue, y toward the north side.
Heights in this file are NAVD88 metres from the 2017 survey. H converts them
to the map's local ground, where the river lies about a metre below zero.
"""
from math import cos, hypot, pi, sin
from art import (brick, ceramic, curtain, edges, glass, leaf, lit, metal,
                 room_window)

BASE = .93
PLACE = dict(
    name="Pier 57", at=[-74.0105, 40.7435], angle=-7.9, group="attraction",
    view=[-4, 4, 9, 17.42, 58, 38], detail=100, anchor=[-30, 7, 32],
    replace=[[-20, 7, 200, 28], [106, 6, 38, 108]],
    pierCut=[[(-140, -18.5), (80.3, -18.5), (80.3, 32.5), (-140, 32.5)]],
    area=[(-138, -17), (80.4, -17), (80.4, -57), (128, -57), (128, 69), (80.4, 69), (80.4, 31), (-138, 31)],
)

GREEN = "a3bf9c"
PANEL = ceramic("91b394")
FRAME = metal("8fae8b")
STEEL = metal("7f9f80")
STUCCO = "aac3a0"
BRICK = brick("c3a07c")
STONE = "d8c8ae"
RIBBED = metal("c5cdd2")
RIB = metal("98a3aa")
DARK = metal("333d44")
CORE = "38464a"
PANE = "44606f"
CONCRETE = "c9c5bb"
SLAB = "a9a59b"
PILE = "6c665d"
PAVING = "c8c3b8"
ROOF = "e2ded3"
CURB = "eeeade"
TIMBER = "a68e78"
LAWN = leaf("86aa58")
PLANT = leaf("6f9550")
RUST = leaf("93855a")
SLATE = "57626a"
CHANNEL = curtain("a9cdc5")
SAIL = "f8f6ee"
WHITE = "e9e8e2"

WEST, EAST = -124.5, 78.
SOUTH, NORTH = -11., 24.9
ROOFTOP = 19.2
BAYS, FIRST = 32, -121.5
STEP = (EAST-FIRST)/BAYS


def H(z):
    return z-BASE


def bow(drop=0):
    """West bulge from the survey, bowed 8.6 m with tight rounded corners."""
    mid, side = [], []
    for i in range(13):
        d = -14.4+28.8*i/12
        mid.append((WEST-8.6+.0124*d*d+drop, 6.95+d*(1-drop/18)))
    s = 17.3-drop
    for u, d in ((-5.2, 15.7), (-4., 16.7), (-2.4, 17.3)):
        side.append((WEST+u+drop*.6, 6.95+d-drop))
    low = [(x, 13.9-y) for x, y in side]
    # Counterclockwise from the north wall, around the river side, to the south.
    return [(WEST, 6.95+s)]+side[::-1]+mid[::-1]+low+[(WEST, 6.95-s)]


def build(m):
    def block(a, b, c, d, z, top, paint, cap=None, bottom=False):
        m.box((a+b)/2, (c+d)/2, H(z), b-a, d-c, top-z, paint, top=cap, bottom=bottom)

    def flat(a, b, c, d, z, paint):
        m.quad((a, c, H(z)), (b, c, H(z)), (b, d, H(z)), (a, d, H(z)), paint)

    def parapet(a, b, c, d, z, top, paint, t=.35):
        for q in ((a, b, c, c+t), (a, b, d-t, d), (a, a+t, c+t, d-t), (b-t, b, c+t, d-t)):
            block(*q, z, top, paint)

    def rail(path, z, tint=DARK, h=1.1, gap=2.6, r=.045):
        m.rail([(x, y, H(z+h)) for x, y in path], r*1.5, tint, 4 if m.detail else 3)
        if not m.detail:
            return
        for (a, b), (c, d) in zip(path, path[1:]):
            n = max(1, round(hypot(c-a, d-b)/gap))
            for i in range(n):
                x, y = a+(c-a)*i/n, b+(d-b)*i/n
                m.beam((x, y, H(z)), (x, y, H(z+h)), r, tint, 3)

    # ---- Deck, caissons and pile stubs -------------------------------------
    tip = [(-138.4+3.8*(1-sin(pi/2*i/4)), 27.3+3.8*cos(pi/2*i/4)) for i in range(5)]
    tail = [(x, 14.1-y) for x, y in tip[::-1]]
    deck = tip+tail+[(80.4, -17), (80.4, -57.2), (127.6, -57.2), (127.6, 69), (80.4, 69), (80.4, 31.1)]
    m.prism(deck, H(1.5), H(2.2), SLAB, cap=CONCRETE)
    block(-134, 81, -13.5, 27.5, -1.2, 1.5, PILE, cap=False)
    block(84, 126, -53, 65, -1.2, 1.5, PILE, cap=False)
    if m.detail:
        for i in range(34):
            x = -133+6.4*i
            for y in (-15.8, 29.9):
                block(x-.45, x+.45, y-.6, y+.6, -1.2, 1.5, PILE, cap=False)
        for i in range(7):
            block(-137.2, -136, -10+6*i, -9.1+6*i, -1.2, 1.5, PILE, cap=False)
            for y in (-56, 67.8):
                block(82+6*i, 82.9+6*i, y-.6, y+.6, -1.2, 1.5, PILE, cap=False)
    rail([(80.7, -56.8), (80.7, -16.7), (-134.4, -16.7), (-137.4, -15.2), (-138.1, -12.6),
          (-138.1, 26.7), (-137.4, 29.2), (-134.4, 30.7), (80.7, 30.7), (80.7, 68.7), (121, 68.7)], 2.2,
         metal("a5a298"))
    rail([(80.7, -56.8), (121, -56.8)], 2.2, metal("a5a298"))
    # Slatted seating follows the river edge.
    seats = [(-90, -72), (-62, -44), (-20, -2), (18, 36)]
    for a, b in seats:
        block(a, b, -15.7, -14.9, 2.2, 2.68, TIMBER)
        if m.detail:
            block(a, b, -15.05, -14.9, 2.68, 3.1, TIMBER)
    for a, b in ((-6, 4), (9.5, 20)):
        block(-136, -135.2, a, b, 2.2, 2.68, TIMBER)

    # ---- Shed ----------------------------------------------------------------
    # The glazing leans back between an outer frame of piers and two deep belts.
    inner_s, inner_n = SOUTH+1.75, NORTH-1.75
    block(WEST+.3, EAST+.4, inner_s, inner_n, 2.2, ROOFTOP, CORE, cap=False)
    flat(WEST, EAST, SOUTH, NORTH, ROOFTOP, PAVING)
    tiers = ((2.75, 7.95), (10.75, 16.7))
    for face, outer, inner, sign in (("s", SOUTH, inner_s, -1), ("n", NORTH, inner_n, 1)):
        lo, hi = min(outer, inner), max(outer, inner)
        block(WEST, EAST, lo, hi, 2.2, 2.75, SLAB)
        block(WEST, EAST, lo, hi, 7.95, 10.75, GREEN, bottom=True)
        block(WEST, EAST, lo, hi, 16.7, 19.15, GREEN, cap=False, bottom=True)
        block(WEST, EAST, outer-.2, outer+.2, 19.15, 20.15, "dfe0cd")
        block(WEST, FIRST-.35, lo, hi, 2.75, 7.95, GREEN, cap=False)
        block(WEST, FIRST-.35, lo, hi, 10.75, 16.7, GREEN, cap=False)
        wall = m.wall((FIRST, outer), (EAST, outer)) if sign < 0 else m.wall((EAST, outer), (FIRST, outer))
        if m.detail:
            wall.box(wall.length/2, H(8), wall.length, .16, .18, FRAME, .05)
        for i in range(BAYS+1):
            s = i*STEP
            for z, top in tiers:
                x = FIRST+s
                if m.detail:
                    block(x-.42, x+.42, lo, hi, z, top, GREEN, cap=False)
                else:
                    wall.panel(s if sign < 0 else wall.length-s, H(z), .84, top-z, GREEN, -.02)
        for i in range(BAYS):
            west = i if sign < 0 else BAYS-1-i     # bay counted from the river
            for level, (z, top) in enumerate(tiers):
                a, b = i*STEP+.42, (i+1)*STEP-.42
                blank = level and west in (5, 6, 18, 19)
                if blank:
                    wall.panel((a+b)/2, H(z), b-a, top-z, GREEN, -.35)
                    if m.detail:
                        wall.panel((a+b)/2, H(z+3.7), 1.2, 1, DARK, -.3)
                        for q in (z+1.7, z+3.2):
                            wall.panel((a+b)/2, H(q), b-a, .12, FRAME, -.3)
                    continue

                def at(s, t, out=0.):
                    return wall.pt(s, H(z+(top-z)*t), -.3-1.2*t+out)
                mid = (a+b)/2
                for u, v in ((a, mid), (mid, b)):
                    tint = room_window(PANE, *wall.pt((u+v)/2, H(z)))
                    m.quad(at(u, 0), at(v, 0), at(v, 1), at(u, 1), tint)
                louver = (not level and west % 3 == 1) or (level and west in (3, 16))
                if louver:
                    t = (0, .3) if level else (.8, 1)
                    m.quad(at(a, t[0], .05), at(b, t[0], .05), at(b, t[1], .05), at(a, t[1], .05),
                           FRAME if level else DARK)
                if m.detail:
                    for s in (a+.05, mid, b-.05):
                        m.quad(at(s-.06, 0, .07), at(s+.06, 0, .07), at(s+.06, 1, .07), at(s-.06, 1, .07), DARK)
                    for t in (.0, .4, .78):
                        m.quad(at(a, t, .08), at(b, t, .08), at(b, t+.022, .08), at(a, t+.022, .08), DARK)

        # Burton frame along the roof edge: leaning posts, back stays, twin girders.
        top_y, foot, back = outer+sign*1.6, outer+sign*.05, outer-sign*2.6
        for z, y, r in ((24.75, top_y, .24), (22.65, outer+sign*.75, .15)):
            m.box((FIRST+EAST)/2+1, y, H(z-r), EAST-FIRST-1, r*1.5, r*2, STEEL)
        if m.detail:
            m.box((FIRST+EAST)/2+1, outer-sign*.1, H(22.5), EAST-FIRST-1, .9, .07, FRAME)
            m.beam((FIRST+1.5, outer+sign*1.1, H(23.7)), (EAST, outer+sign*1.1, H(23.7)), .05, STEEL, 3)
        for i in range(BAYS+1):
            x = max(FIRST+1.5, min(EAST-.3, FIRST+i*STEP))
            m.beam((x, foot, H(20)), (x, top_y, H(25)), .16, STEEL, 4 if m.detail else 3)
            if m.detail or i % 4 == 0:
                m.beam((x, back, H(ROOFTOP)), (x, outer+sign*1.1, H(23.6)), .11, STEEL, 4 if m.detail else 3)
            if m.detail and i % 3 == 0 and i < BAYS:
                for p, q in ((20.1, 24.6), (24.6, 20.1)):
                    lean = lambda z: foot+(top_y-foot)*(z-20)/5
                    m.wire((x, lean(p), H(p)), (x+STEP, lean(q), H(q)), .035, STEEL)
            if i % 4 == 2:
                m.beam((x, top_y, H(24.8)), (x, outer-sign*.8, H(27)), .09, STEEL, 4 if m.detail else 3)
                if m.detail:
                    m.box(x, outer-sign*.8, H(26.8), 1.1, .3, .3, FRAME)

    # ---- West end ------------------------------------------------------------
    block(WEST-.05, WEST+.5, SOUTH, NORTH, 2.2, 20.15, PANEL)
    block(WEST-.14, WEST+.1, SOUTH, NORTH, 19.5, 20.1, "f3eee0")
    front = m.wall((WEST-.05, NORTH), (WEST-.05, SOUTH))
    mid = front.length/2
    for i in range(12):
        s = mid+(i-5.5)*1.88
        tint = room_window(PANE, *front.pt(s, H(12)))
        front.panel(s, H(12), 1.68, 5.3, tint, .06)
        if m.detail:
            front.panel(s, H(15.4), 1.68, .09, DARK, .1)
            front.panel(s, H(16.4), 1.68, .09, DARK, .1)
    front.box(mid, H(13.5), 23.8, .8, .22, "f0eee4", .4)      # empty lettering shelf
    ring = bow()
    m.prism(ring, H(2.2), H(11.85), PANEL, cap=False)
    m.cap(bow(.4), H(10.9), PAVING)
    inside = bow(.4)
    for (a, b), (c, d) in zip(edges(ring), edges(inside)):
        m.quad((*a, H(11.85)), (*b, H(11.85)), (*d, H(11.85)), (*c, H(11.85)), RIBBED)
        m.quad((*d, H(10.9)), (*c, H(10.9)), (*c, H(11.85)), (*d, H(11.85)), PANEL)
    sides = m.walls(ring)[:-1]
    for k, w in enumerate(sides):
        for low, high in ((6.3, 8.1), (9.55, 11.2)):
            w.panel(w.length/2, H(low), w.length, high-low, RIBBED, .16)
            if m.detail:
                for j in range(1, 5):
                    w.panel(w.length/2, H(low+(high-low)*j/5), w.length, .09, RIB, .2)
                for z in (low, high):      # lips of the raised bands
                    m.quad(w.pt(0, H(z)), w.pt(w.length, H(z)), w.pt(w.length, H(z), .16), w.pt(0, H(z), .16), RIB)
        n = 2 if 4 <= k <= 15 else 1
        for j in range(n):
            s = w.length*(j+.5)/n
            w.panel(s, H(8.25), w.length/n-.24, 1.2, room_window(PANE, *w.pt(s, H(8.25))), .05)
        if k in (6, 13):
            w.panel(w.length/2, H(2.25), w.length*.96, 3.4, glass(PANE), .06)
            if m.detail:
                for s in (.08, w.length/2, w.length-.08):
                    w.panel(s, H(2.25), .12, 3.4, DARK, .1)
                w.panel(w.length/2, H(4.6), w.length*.96, .5, DARK, .1)
        elif 4 <= k <= 15 and k not in (5, 14):
            w.panel(w.length/2, H(2.75), 1.6, 1.5, room_window(PANE, *w.pt(0, H(3))), .06)
            if m.detail:
                w.panel(w.length/2, H(3.45), 1.6, .08, GREEN, .09)
                w.panel(w.length/2, H(2.75), .08, 1.5, GREEN, .09)

    # ---- Roof park -------------------------------------------------------------
    for a, b, c, d in ((-124, -117.6, 18.6, NORTH-.5), (-124, -117.6, SOUTH+.5, -5)):
        block(a, b, c, d, ROOFTOP, 22, PANEL, WHITE)

    def bed(points, fill, z=.45, rim=.5):
        cx = sum(x for x, _ in points)/len(points)
        cy = sum(y for _, y in points)/len(points)
        inner = []
        for x, y in points:
            d = hypot(x-cx, y-cy)
            inner.append((x+(cx-x)*rim/d, y+(cy-y)*rim/d))
        if not m.detail:
            m.prism(points, H(ROOFTOP), H(ROOFTOP+z), CURB, cap=fill)
            return
        m.prism(points, H(ROOFTOP), H(ROOFTOP+z), CURB, cap=False)
        for (a, b), (c, d) in zip(edges(points), edges(inner)):
            m.quad((*a, H(ROOFTOP+z)), (*b, H(ROOFTOP+z)), (*d, H(ROOFTOP+z)), (*c, H(ROOFTOP+z)), CURB)
        m.cap(inner, H(ROOFTOP+z-.04), fill)

    bed([(-119, 15), (-112, 12.8), (-101, 13.6), (-101, 17), (-107, 21), (-115, 19.6), (-119, 18.8)], LAWN)
    bed([(-117.5, 3), (-112, .4), (-103, 2), (-88, 1.8), (-84, 3), (-88, 8.2), (-95, 11.2), (-104, 9), (-117.5, 9.2)], LAWN)
    meadow = [(9.5, 2.6), (30, 1.8), (33, .4), (48, .4), (49, 3), (41.5, 6), (41.5, 8.4), (47, 9.6), (46.5, 12.4),
              (41, 14.4), (35, 12), (12.5, 12), (9.5, 9)]
    bed(meadow, LAWN, .3)
    for x, y, w in ((-66, 20.5, 10), (-52, 20.6, 15), (-28, 20.6, 9), (-14, 20.4, 11), (38, 19.6, 14),
                    (-68, -5.6, 7), (-55, -6, 12), (-42, -6, 7), (-32, -6, 11), (-12, -6, 14), (39, -6, 9), (50, -6, 6)):
        bed([(x-w/2, y-.6), (x-w/4, y-1.1), (x+w/2, y-.8), (x+w/4, y+1), (x-w/4, y+1)], PLANT if x % 4 else RUST, .55, .3)
        if m.detail:
            for j in range(int(w//2.4)):
                m.ellipsoid(x-w*.22+j*2, y+.05, H(19.6), .85, .6, .85, PLANT if j % 2 else RUST, 6, 4)
    if m.detail:
        # Circular skylights stagger across the east lawn. They glow softly after dark.
        for i in range(13):
            for j in range(4):
                x, y = 12+2.25*i+.4*sin(i*2.3+j), 3.9+2.15*j+(i % 2)*.9+.3*cos(i+j*2)
                if y < 11.6:
                    m.column(x, y, H(19.42), .62, .1, "c9ced0", 10, cap=lit("eee3cb"))
        for j in range(12):                       # herringbone timber around the lawn
            block(5.2, 8.8, -5+j*2, -4+j*2, ROOFTOP, 19.27, TIMBER)
    else:
        for i in range(6):
            for j in range(2):
                m.quad(*[(13.5+5*i+u, 5+4.2*j+v, H(19.56)) for u, v in ((-.6, -.6), (.6, -.6), (.6, .6), (-.6, .6))],
                       lit("eee3cb"))

    def planted(a, b, c, d, top, clumps):
        block(a, b, c, d, ROOFTOP, top, SLATE, PLANT)
        if m.detail:
            for i in range(int((b-a)//3)+1):
                for y in (c-.06, d+.06):
                    m.box(min(b-.2, a+.2+3*i), y, H(ROOFTOP), .3, .14, top-ROOFTOP, "8f979a", bottom=False)
        for i in range(clumps):
            x = a+(b-a)*(i+.5)/clumps
            y = c+(d-c)*(.3+.4*((i*3) % 4)/3)
            m.ellipsoid(x, y, H(top+.1), (b-a)/clumps*.62, (d-c)*.4, .75+.15*(i % 3),
                        RUST if i % 4 == 1 else PLANT, 8 if m.detail else 4, 4 if m.detail else 2)

    k = 9 if m.detail else 3
    for a, b in ((-99, -76), (10.5, 33.5)):
        planted(a, b, 15.4, 21, 21.9, k)
        planted(a, b, -7.2, -1.6, 21.9, k)
    # East portal: two rooms under one planted roof, with a passage through it.
    block(60, 70, -5, 2.6, ROOFTOP, 22.4, SLATE, cap=False)
    block(60, 70, 11.2, 18, ROOFTOP, 22.4, SLATE, cap=False)
    block(60, 70, -5, 18, 22.4, 23.1, SLATE, PLANT, bottom=True)
    for i in range(8 if m.detail else 3):
        n = 8 if m.detail else 3
        m.ellipsoid(63+4*(i % 2), -4+21*(i+.5)/n, H(23.1), 2, 1.5, .8, RUST if i % 3 == 1 else PLANT, 8 if m.detail else 4, 4 if m.detail else 2)

    # Channel-glass pavilion and its roof terrace.
    a, b, c, d = -71, -3, -2, 14.6
    block(a+.5, b, c+.5, d-.5, ROOFTOP, 21.75, glass("53717a"), cap=False)
    block(a, b, c, d, 21.75, 22.05, DARK, bottom=True)
    block(a+.08, b, c+.08, d-.08, 22.05, 24.6, CHANNEL, cap=False)
    block(a, b, c, d, 24.6, 24.95, DARK, cap=PAVING)
    flat(a+1, -58, c+1, d-1, 24.99, TIMBER)
    if m.detail:
        for p, q in (((a, c), (b, c)), ((b, d), (a, d)), ((a, d), (a, c))):
            w = m.wall(p, q)
            n = int(w.length/1.05)
            for i in range(n+1):
                w.panel(min(w.length-.05, .05+i*w.length/n), H(22.05), .07, 2.55, "d5e6df", .02)
                if i % 2 == 0 and 0 < i < n:
                    w.panel(min(w.length-.05, .05+i*w.length/n), H(ROOFTOP), .09, 2.55, DARK, -.42)
        # Lit rooms are single panels, leaving most of the hall dark.
        for x in (-64, -47, -29, -13):
            m.wall((a, c), (b, c)).panel(x-a, H(19.3), 2, 2.3, room_window(PANE, x, c, H(19)), -.4)
    rail([(b, c+.2), (a+.2, c+.2), (a+.2, d-.2), (b, d-.2)], 24.95)
    for x0, x1 in ((-43, -32.5), (-20, -10.5)):
        block(x0, x1, 2.4, 10.4, 24.95, 29.3, WHITE)
        if m.detail:
            for q in (0, 1):
                block(x0+3+2.4*q, x0+4.7+2.4*q, 5, 7.6, 29.3, 29.75, metal("a6adb0"))
            m.column(x0+1.6, 4, H(29.3), .4, .7, metal("a6adb0"), 8)
    block(-25.5, -23, 4, 6.4, 24.95, 27.2, SLATE)
    # Bleachers step down from the terrace toward the skylight lawn.
    n = 10 if m.detail else 5
    for i in range(n):
        block(b+8*i/n, b+8*(i+1)/n, 0, 12.6, ROOFTOP, 24.95-(i+1)*5.5/(n+.5), TIMBER)

    # Three white membranes stretched between raking masts.
    def sail(x0, x1, z0, z1, wide, narrow):
        n = 8 if m.detail else 3
        cy = 6.3
        def at(i, j, dz=0):
            u, v = i/n, 2*j/n-1
            half = wide+(narrow-wide)*u-1.5*sin(pi*u)
            x = x0+(x1-x0)*u+(1.7*(1-v*v))*(1-2*u)
            z = z0+(z1-z0)*u-1.1*sin(pi*u)-(1-v*v)*(1.9*(1-u)+(-.9)*u)
            return (x, cy+half*v, H(z)+dz)
        for i in range(n):
            for j in range(n):
                p = [at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)]
                q = [at(i, j, -.05), at(i, j+1, -.05), at(i+1, j+1, -.05), at(i+1, j, -.05)]
                if x1 < x0:
                    p, q = [v[:2]+(v[2]+.05,) for v in q], [v[:2]+(v[2]-.05,) for v in p]
                m.quad(*p, SAIL)
                m.quad(*q, SAIL)
    mast = metal("b9c1c2")
    for x0, x1, z0, z1, wide, narrow in ((-65, -55.5, 30.9, 27.4, 7.8, 6.2), (-46, -54.5, 29.4, 27.4, 7.8, 6.2),
                                         (-30.5, -21.5, 29.2, 27.3, 7.6, 6)):
        sail(x0, x1, z0, z1, wide, narrow)
        lean = -1 if x1 > x0 else 1
        for s in (-1, 1):
            head = (x0+lean*.6, 6.3+s*(wide+.5), H(z0+.9))
            m.beam((x0-lean*.8, 6.3+s*(wide-.1), H(24.95)), head, .17, mast, 6 if m.detail else 3)
            if m.detail:
                m.wire(head, (x0+lean*4.5, 6.3+s*7.9, H(24.95)), .04, mast)
                m.wire((x1, 6.3+s*narrow, H(z1)), (x1, 6.3+s*8, H(24.95)), .04, mast)

    # ---- Headhouse ---------------------------------------------------------------
    ex = 127.8
    # Low south wing with a planted office terrace.
    block(85.5, 112.6, -50.8, -12.4, 2.2, 10.9, STUCCO, PAVING)
    parapet(85.5, 112.6, -50.8, -12.4, 10.9, 11.95, "4a5355")
    beds = [(89, -46, 3, 4), (95, -41, 5, 3), (103, -45, 4, 5), (108, -36, 4, 6), (92, -33, 5, 3),
            (99, -29, 4, 6), (107, -24, 5, 3), (91, -21, 4, 5), (100, -17.5, 5, 3)]
    for x, y, w, h in beds:
        m.box(x, y, H(10.9), w, h, .6, "857a6d", top=PLANT if x % 2 else RUST, bottom=False)
        if m.detail:
            m.ellipsoid(x, y, H(11.5), w*.36, h*.36, .6, PLANT, 7, 4)
    # Main block over the root of the shed, and the narrower roof toward the street.
    block(78, 116, -12.4, 25, 2.2, 20.45, STUCCO, ROOF)
    parapet(78, 116, -12.4, 25, 20.45, 21.2, "d5d7c8")
    # North wing, notched for a small terrace and cut back beside the shed.
    m.prism([(78.4, 25), (112.6, 25), (112.6, 57.3), (92, 57.3), (92, 63.4), (85.7, 63.4), (85.7, 41.5)],
            H(2.2), H(15.45), STUCCO, cap=ROOF)
    block(92, 112.6, 57.3, 63.4, 2.2, 10.95, STUCCO, PAVING)
    rail([(92, 63.2), (112.6, 63.2)], 10.95, DARK)

    def big_bays(p, q, n, z, top):
        w = m.wall(p, q)
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            for off in (-.25, .25):
                w.panel(s+off*(step-1), H(z), (step-1)/2, top-z, room_window(PANE, *w.pt(s+off*step, H(z))), .05)
            if m.detail:
                for off in (-.5, 0, .5):
                    w.panel(s+off*(step-1.1), H(z), .12, top-z, DARK, .09)
                for t in (0, .5, .8):
                    w.panel(s, H(z+(top-z)*t), step-1, .12, DARK, .1)
    big_bays((85.5, -12.6), (85.5, -50.8), 6, 2.9, 7.9)
    big_bays((85.5, -50.8), (112.6, -50.8), 4, 2.9, 7.9)
    big_bays((85.7, 63.4), (85.7, 41.5), 3, 2.9, 7.9)

    # Brick street range: stepped centre, two long wings and a shared canopy.
    for c, d, z in ((-50.8, -12.4, 15.25), (25, 63.4, 15.25), (-12.4, 25, 18.7)):
        a = 116 if z > 16 else 112.6
        block(a, ex, c, d, 6.8, z, BRICK, ROOF)
        block(a, ex-.6, c, d, 2.2, 6.8, GREEN, cap=False)
        parapet(a, ex, c, d, z, z+(1.2 if z > 16 else .95), BRICK, .4)
        flat_top = z+(1.2 if z > 16 else .95)
        block(ex-.42, ex+.08, c, d, flat_top, flat_top+.14, STONE)
    # Green render on the blank river-facing ends, as on the finished building.
    for y0, y1 in ((-50.95, -50.8), (63.4, 63.55)):
        block(112.6, ex, y0, y1, 2.2, 16.2, STUCCO)
    block(ex-.2, ex+2, -50.8, 63.4, 6.25, 6.75, "8a8276", bottom=True)
    street = m.wall((ex, -50.8), (ex, 63.4))
    shop = m.wall((ex-.6, -50.8), (ex-.6, 63.4))
    n = 26
    for i in range(n):
        s = (i+.5)*shop.length/n
        shop.panel(s, H(2.5), shop.length/n-.9, 3.6, room_window(PANE, *shop.pt(s, H(2.5))), .04)
        if m.detail:
            shop.panel(s, H(5), shop.length/n-.9, .14, DARK, .08)
            shop.panel(s, H(2.5), .1, 3.6, DARK, .08)
    for lo, hi in ((-49, -14.5), (27, 61.5)):
        for z in (8.2, 11.9):
            n = 12
            step = (hi-lo)/n
            street.panel((lo+hi)/2+50.8, H(z-.25), hi-lo+.4, .22, STONE, .08)
            for i in range(n):
                s = lo+(i+.5)*step+50.8
                street.panel(s, H(z), step-.42, 1.65, room_window(PANE, *street.pt(s, H(z))), .06)
                if m.detail:
                    street.panel(s, H(z+.8), step-.42, .07, "c9cfc4", .09)
                    street.panel(s, H(z), .07, 1.65, "c9cfc4", .09)
    centre = 6.3+50.8
    street.box(centre, H(9), 21.6, .3, 7.2, STONE, .1)
    for i in range(6):
        s = centre+(i-2.5)*3.35
        street.panel(s, H(9.6), 2.15, 6, room_window(PANE, *street.pt(s, H(9.6))), .29)
        if m.detail:
            for z in (11, 12.4, 13.8):
                street.panel(s, H(z), 2.15, .1, "a9b5a8", .33)
            for q in (-.36, .36):
                street.panel(s+q, H(9.6), .08, 6, "a9b5a8", .33)
    for i in range(7):
        street.box(centre+(i-3)*3.35, H(9.5), .72, .55, 6.3, STONE, .45)
    for s in (centre-14.5, centre+14.5):       # raking flagpoles
        p, q = street.pt(s, H(12.2)), street.pt(s, H(15.2), 3.6)
        m.beam(p, q, .08, "eee8d8", 5 if m.detail else 3)
    # A small flag hangs from the southern pole, striped along its length.
    s = centre-14.5
    n = 7 if m.detail else 3

    def cloth(t, drop):
        return street.pt(s, H(12.2+3*t-drop), 3.6*t)
    for i in range(n):
        lo, hi = 2*(i+1)/n, 2*i/n
        for start, end, tint in ((.38, .72, "f4efe4" if i % 2 else "c9534c"),
                                 (.72, .97, "3f5682" if i < n*.55 else "f4efe4" if i % 2 else "c9534c")):
            v = [cloth(start, lo), cloth(end, lo), cloth(end, hi), cloth(start, hi)]
            m.quad(*v, tint)
            m.quad(*v[::-1], tint)

    # Rooftop plant: lift room, screened north equipment and the cooling court.
    block(103.6, 115, 25, 37.6, 15.45, 22.4, STUCCO, ROOF)
    block(116, 125.4, -8.6, -1.6, 18.7, 22.15, BRICK, ROOF)
    block(101.8, 105.6, 38.8, 53.6, 15.45, 21.3, "4d565a", "687277")
    block(96, 99.6, 43, 54, 15.45, 17.3, metal("c3c9c9"))
    if m.detail:
        for i in range(4):
            m.column(97.8, 44.6+2.5*i, H(17.3), .85, .25, DARK, 10)
        for i in range(6):
            m.box(110, 41+2.2*i, H(17), 4, .25, .3, metal("b9bfbe"))
        for x in (108, 112):
            block(x-.12, x+.12, 40.8, 52.2, 15.45, 17, metal("b9bfbe"))
        m.beam((80.5, 27, H(16.6)), (91.5, 41, H(16.6)), .75, metal("ccd1cf"), 4)
    for q in ((99, 114.8, .4, .7), (99, 114.8, 12.7, 13), (99, 99.3, .7, 12.7), (114.5, 114.8, .7, 12.7)):
        block(*q, 20.45, 23.4, "4d565a")
    for x in (103, 110.8):
        block(x-3, x+3, 1.8, 11.6, 20.45, 23.2, metal("aeb6b6"))
        for y in (4.2, 9.2):
            m.column(x, y, H(23.2), 2.1, .8, metal("cfd5d4"), 16 if m.detail else 8, cap=DARK)
            if m.detail:
                m.column(x, y, H(24), .4, .1, metal("cfd5d4"), 8)
                for j in range(3):
                    m.box(x, y, H(24.02), 3.6, .3, .05, metal("8f999b"), j*pi/3, bottom=False)
    for x in (87, 91):
        block(x-1.2, x+1.2, 11.4, 14.2, 20.45, 21.75, WHITE)
    block(96, 104, 16.8, 19.4, 20.45, 21.9, metal("c3c9c9"))

    # Low lamps along the promenade.
    if m.detail:
        for i in range(9):
            x = -118+24*i
            m.light(x, -13, H(3.6), 5, "ffc985")
            m.light(x, 27, H(3.6), 5, "ffc985")
        for y in (-6, 7, 20):
            m.light(-134.5, y, H(3.6), 5, "ffc985")
        for y in (-40, -20, 6, 32, 52):
            m.light(131, y, H(5.6), 6, "ffc985")
