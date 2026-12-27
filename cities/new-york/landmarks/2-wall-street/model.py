"""First National Bank Building, 2 Wall Street. Local south is the Wall Street front."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="First National Bank Building", at=[-74.0113085, 40.7077473],
             angle=-36.86, group="building", detail=70, replace=[[0, 0, 9, 9]],
             anchor=[0, 0, 104], view=[-2, 0, 62, 18.4, 40, 78])
GRANITE = ashlar("dccdbf")
PALE = "e6d9cc"
SHADE = "aa9c90"
DARK = "77716f"
SIGN = "46464a"
BRICK = brick("b8aca0")
ROOF = "77726c"
FRAME = metal("4c4b49")
BRONZE = metal("3f463f")
PANE = "46596a"
STEEL = metal("b4bdbf")

SW, SE, NE, NM, NW = (-17.58, -11.22), (17.82, -11.22), (17.46, 12.15), (9.44, 11.69), (-18.82, 10.06)
SITE = [SW, SE, NE, NM, NW]
# Survey setbacks share the east notch and the small light well on the north line.
EAST = [(17.74, -5.95), NE, NM]
WELL = [(-.96, 11.1), (-.94, 9.4), (-5.41, 9.33), (-5.46, 10.83)]
TIERS = [
    (78.7, 83.2, [(-16.35, -10), (14.6, -10), (14.55, -5.95), *EAST, (-17.66, 10.12)]),
    (83.2, 86.2, [(-14.95, -8.55), (13.5, -8.55), (13.47, -5.95), *EAST, *WELL,
                  (-13.25, 10.38), (-13.25, 8.5), (-15.85, 8.46)]),
    (86.2, 90.1, [(-13.73, -7.15), (12.15, -7.15), (12.12, -5.95), *EAST, *WELL,
                  (-13.25, 10.38), (-13.24, 7.06), (-14.8, 7.06)])]
ROWS, FLOOR, FIRST = 15, 3.66, 22.2


def sash(w, s, z, width, h, tint):
    """One double-hung opening, a dark reveal and a projecting sill."""
    if w.model.detail:
        w.panel(s, z-.08, width+.18, h+.16, FRAME, .045)
        w.panel(s, z, width, h, tint, .085)
        w.panel(s, z+h*.5, width, .09, FRAME, .125)
        w.panel(s, z-.24, width+.32, .16, PALE, .12)
    else:
        w.panel(s, z, width+.08, h, tint, .085)


def pair(w, s, z, h=2.05):
    tint = room_window(PANE, *w.pt(s, z))
    for side in (-.88, .88):
        sash(w, s+side, z, 1.17, h, tint)


def bank(w, bays, door=None):
    """Tall banking-hall openings, blank sign band, carved course and mezzanine."""
    m = w.model
    for i, s in enumerate(bays):
        portal = i == door
        low, high = (5.3 if portal else 4.75), 11.5
        w.panel(s, low-.1 if portal else .4, 3.0, 11.6-(low-.1 if portal else .4), BRONZE, .05)
        w.panel(s, low, 2.76, high-low, warm("6e7565") if i % 3 == 0 else glass("4d645d"), .13)
        if portal:
            w.box(s, -1, 3.5, .5, 5.7, PALE, .2)
            w.box(s, 4.55, 4, .8, .45, PALE, .3)
            w.panel(s, .1, 2.2, 3.6, BRONZE, .47)
        else:
            w.panel(s, .6, 2.6, 3.3, glass("425149"), .13)
        # Shallow gabled lintel in darker granite.
        a, b, o = s-1.95, s+1.95, .2
        w.panel(s, 11.6, 3.9, .9, DARK, o)
        m.tri(w.pt(a, 12.5, o), w.pt(b, 12.5, o), w.pt(s, 13.15, o), DARK)
        if m.detail:
            for x in (-.69, 0, .69):
                w.panel(s+x, low, .11, high-low, BRONZE, .24)
            for z in (6.4, 8.1, 9.8):
                w.panel(s, z, 2.76, .11, BRONZE, .31)
        sash(w, s, 17.75, 2.3, 2.45, room_window(PANE, *w.pt(s, 17.9)))
        if m.detail:
            w.panel(s, 17.75, .12, 2.45, FRAME, .2)
    mid = (bays[0]+bays[-1])/2
    w.panel(mid, 13.75, bays[-1]-bays[0]+3.4, 1.05, SIGN, .16)
    w.box(mid, 13.5, 6.2, .22, 1.5, SIGN, .2)


def carving(w):
    if w.model.detail:
        n = round(w.length/.62)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 16.0, .34, .5, SHADE, .37)


def ledge(w, z, h, out, tint=PALE):
    w.box(w.length/2, z, w.length+2*out, out, h, tint, out/2)


def flagpole(w, s, cloth):
    m = w.model
    m.beam(w.pt(s, 16.9, .15), w.pt(s, 20.9, 4), .07, STEEL, 4)
    if not cloth:
        return
    # Plain stripes with a blue canton hang from the outer half of the pole.
    def strip(o1, o2, drop1, drop2, tint):
        z1, z2 = [16.9+4*(o-.15)/3.85 for o in (o1, o2)]
        q = [w.pt(s, z1-drop2, o1), w.pt(s, z2-drop2, o2), w.pt(s, z2-drop1, o2), w.pt(s, z1-drop1, o1)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)
    for i in range(5):
        a = 2.1+i*.36
        strip(a, a+.36, 1.1 if i > 2 else 0, 2.3, "ece7df" if i % 2 else "b84848")
    strip(3.18, 3.9, 0, 1.1, "3f506f")


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .35, STEEL, 12 if m.detail else 6, cap="3f484d")
    if m.detail:
        m.column(x, y, z+.35, r*.25, .12, STEEL, 6)
        m.box(x, y, z+.37, 1.8*r, .16, .06, STEEL, bottom=False)
        m.box(x, y, z+.45, .16, 1.8*r, .06, STEEL, bottom=False)


def penthouses(m):
    blocks = [
        (90.1, 94.7, [(-12.2, -.37), (-5.63, -.28), (-5.71, 5.04), (-4.19, 5.09), (-4.25, 9.34),
                      (-5.41, 9.33), (-5.46, 10.83), (-12.35, 10.43)]),
        (90.1, 93.3, [(-4.08, -2.56), (7.72, -2.4), (7.65, 2.33), (-4.08, 2.13)]),
        (90.1, 96.8, [(-4.08, 2.13), (4.42, 2.25), (4.35, 8.92), (2.29, 8.85), (2.24, 11.28),
                      (-.96, 11.1), (-.94, 9.4), (-4.25, 9.34)]),
        (90.1, 99.4, [(7.72, -2.77), (12.65, -2.7), (12.67, -3.1), (17.68, -3.05), NE, NM,
                      (2.24, 11.28), (2.29, 8.85), (4.35, 8.92), (4.42, 2.25), (7.65, 2.33)]),
        (99.4, 102.5, [(12.62, -3.1), (17.68, -3.04), (17.62, 1.84), (12.57, 1.8)])]
    for z, top, ring in blocks:
        m.prism(ring, z, top, BRICK, ROOF)
        if m.detail:
            for w in m.walls(ring):
                w.box(w.length/2, top, w.length, .22, .3, PALE, -.11)
    # Three-cell cooling plant fills the surveyed 103.3 m volume.
    m.prism([(7.6, 5.6), (17.3, 5.6), (17.2, 11.7), (9.5, 11.4), (7.5, 11.3)], 99.4, 102.95,
            metal("a9b3b5"), "8f999b")
    for x in (9.3, 12.5, 15.7):
        fan(m, x, 8.6, 102.95, 1.35)
    m.column(-8.5, 7.6, 94.7, .5, .7, STEEL, 8)
    m.box(4.9, .2, 93.3, 1.6, 2.4, 1.7, "8c6f62", bottom=False)
    for x, y, a, b in ((-1.2, 5, 3, 1.5), (.6, 8.2, 2.2, 1.8), (2.4, 5.2, 1.5, 2.6)):
        m.box(x, y, 96.8, a, b, 1.2, metal("7d9181"), bottom=False)
    if m.detail:
        # Pipe hoops and low units on the southern terrace, simplified by eye.
        for x in (4.6, 6.8, 9):
            m.rail([(x, -2.6, 92.6), (x, -5, 92.6), (x, -5.5, 92), (x, -5.5, 90.1)], .11, STEEL, 5)
        for x, y in ((-10.2, -1.4), (-8.7, -1.4), (-2.5, -3.6), (.5, -3.6)):
            m.box(x, y, 90.1, 1.1, .8, 1, metal("c3c5c0"), bottom=False)


def build(m):
    m.prism(SITE, -3, 78.7, GRANITE, ROOF)
    walls = m.walls(SITE)
    wall, broadway = walls[0], walls[4]
    fronts = [(wall, [3.1+5.1*i for i in range(6)], 32.7),
              (broadway, [2.95+5.13*i for i in range(4)], None)]
    for w, bays, single in fronts:
        bank(w, bays, 2 if single else None)
        carving(w)
        for z, h, out in ((15.75, 1, .3), (16.75, .28, .55), (21.35, .32, .35),
                          (77.75, .25, .16), (78.45, .55, .3)):
            ledge(w, z, h, out)
        for j in range(ROWS):
            z, h = FIRST+j*FLOOR+.65, 2.55 if j == 0 else 2.05
            for s in bays:
                pair(w, s, z, h)
            if single:
                sash(w, single, z, 1.17, h, room_window(PANE, *w.pt(single, z)))
        if single:
            sash(w, single, 17.75, 1.17, 2.45, glass(PANE))
            w.panel(single, .5, 1.6, 8.8, BRONZE, .05)
            w.panel(single, 4.8, 1.35, 4.3, glass("4d645d"), .13)
    for i, s in enumerate((5.65, 15.85, 26.05)):
        flagpole(wall, s, i == 1)
    for i, s in enumerate((5.5, 10.65, 15.8)):
        flagpole(broadway, s, i == 1)
    # Low central pediment on the Broadway parapet, and a carved corner finial.
    c = broadway.length/2
    front = [(c-6.6, 79), (c+6.6, 79), (c+3.6, 80.5), (c-3.6, 80.5)]
    f, b = [[broadway.pt(s, z, o) for s, z in front] for o in (.2, -.5)]
    m.quad(*f, GRANITE)
    m.quad(*b[::-1], GRANITE)
    for i in (1, 2, 3):
        k = (i+1) % 4
        m.quad(f[i], b[i], b[k], f[k], PALE)
    m.box(SW[0]+.5, SW[1]+.5, 78.7, 1.3, 1.3, .8, PALE, bottom=False)
    m.column(SW[0]+.5, SW[1]+.5, 79.5, .75, 1.6, PALE, 6, upper=.1)

    m.prism(WELL[::-1], 83.2, 84.1, BRICK, ROOF)
    for k, (z, top, ring) in enumerate(TIERS):
        m.prism(ring, z, top, GRANITE, ROOF)
        ws = m.walls(ring)
        for w, n in ((ws[0], 6), (ws[-1], 4 if k == 0 else 3)):
            w.box(w.length/2, top-.3, w.length+.2, .3, .45, PALE, .08)
            for i in range(n):
                pair(w, w.length*(i+.5)/n, z+.85, min(1.75, top-z-1.4))
    penthouses(m)
