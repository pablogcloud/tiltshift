"""Cream terra-cotta office block of 1907 around a court open to the north."""
from art import ashlar, glass, metal, room_window, warm

PLACE = dict(name="101 Greenwich Street", at=[-74.0131659, 40.7081], angle=0,
             group="building", detail=95, view=[0, -4, 62, 18.35, 52, -72],
             anchor=[-3, -6, 111.56], replace=[[0, 0, 8, 8]])

# Survey corners on Rector Street, Trinity Place, the north lot line and Greenwich Street.
SW, SE, NE, NW = (-24.77, -12.77), (8.15, -26.4), (27.31, 11.45), (-12, 25.86)

BASE = ashlar("dccdb1")
SHAFT = "ebe1cc"
CROWN = "e3d5ba"
TRIM = "f0e6d0"
CARVED = "c5b392"
JOINT = "b9a98b"
SASH = metal("4a453f")
PANE = "42525d"
COPPER, COPPER_LIT = metal("8db397"), metal("a3c5a6")
STEEL = metal("9aa09f")

FLOOR = 4.05        # typical storey, estimated
SHAFT_Z = 26.0
SHELF = SHAFT_Z + 13*FLOOR + 4.4
PARAPET = 106.0
TOP = 111.56        # survey roof


def at(u, v):
    """Fraction east along Rector Street, then fraction north."""
    a = [p+(q-p)*u for p, q in zip(SW, SE)]
    b = [p+(q-p)*u for p, q in zip(NW, NE)]
    return tuple(p+(q-p)*v for p, q in zip(a, b))


def plan(*points):
    return [at(*p) for p in points]


HORSESHOE = plan((0, 0), (1, 0), (1, 1), (.67, 1), (.67, .43), (.34, .43), (.34, 1), (0, 1))


def bays(w, south):
    """Centre and window count of each bay on a street front."""
    if south:
        p = w.length/6
        return [((i+.5)*p, 2) for i in range(6)]
    p = (w.length-7.4)/6
    return [(1.95, 1)] + [(3.7+(i+.5)*p, 2) for i in range(6)] + [(w.length-1.95, 1)]


def opening(m, w, s, z, n, width, h, arched=False, gap=.5, out=.05):
    """One bay on one floor. Far away, a dark pair becomes a single pane."""
    xs = [s] if n == 1 else [s-(width+gap)/2, s+(width+gap)/2]
    paints = [room_window(PANE, *w.pt(x, z)) for x in xs]
    if m.detail:
        for x, paint in zip(xs, paints):
            if arched:
                w.arch(x, z-.1, width+.3, h+.25, CARVED, out, 6)
                w.arch(x, z, width, h, paint, out+.05, 6)
            else:
                w.panel(x, z-.08, width+.2, h+.18, SASH, out)
                w.panel(x, z, width, h, paint, out+.05)
            w.panel(x, z+h*.5, width, .1, SASH, out+.09)
        w.panel(s, z-.3, n*width+(n-1)*gap+.5, .22, TRIM, out+.12)
    elif n == 2 and paints[0] == paints[1]:
        w.panel(s, z, 2*width+gap*.55, h, paints[0], out)
    else:
        for x, paint in zip(xs, paints):
            w.panel(x, z, width, h, paint, out)


def street(m, w, south):
    half = w.length/2
    spots = bays(w, south)
    # Rusticated base with an arch in every bay.
    if m.detail:
        for i in range(20):
            z = .7+i*.98
            if z < 20.4:
                w.panel(half, z, w.length, .1, JOINT, .02)
    for i, (s, n) in enumerate(spots):
        width = 3.5 if n == 2 else 2.2
        w.arch(s, .1, width+.9, 6.3, CARVED, .05, 10 if m.detail else 6)
        if m.detail:
            w.arch(s, .1, width+.35, 5.98, TRIM, .09, 10)
            w.panel(s, .1, width, 3.85, SASH, .13)
        w.panel(s, .1, width-.24, 3.7,
                warm("a08a6c") if i % 3 == 1 else glass("38464e"), .18)
        if m.detail:
            w.panel(s, .1, .12, 3.7, SASH, .23)
        opening(m, w, s, 8.2, n, 1.65 if n == 2 else 1.35, 2.75)
        opening(m, w, s, 12.8, n, 1.35, 2.5)
        opening(m, w, s, 17.0, n, 1.35, 3.0, True)
        opening(m, w, s, 22.0, n, 1.35, 2.5)
        for f in range(13):
            opening(m, w, s, SHAFT_Z+f*FLOOR+.95, n, 1.35, 2.3)
        opening(m, w, s, SHELF-3.55, n, 1.45, 2.5)
        for z, arched in ((SHELF+.8, 0), (SHELF+5.05, 0), (SHELF+9.3, 1), (98.95, 0)):
            opening(m, w, s, z, n, 1.4, 3.1 if arched else 2.6, arched)
        if m.detail:
            wide = 3.7 if n == 2 else 2
            w.panel(s, 96.05, wide, 1.75, CARVED, .06)
            for k in range(3*n):
                w.panel(s+((k+.5)/(3*n)-.5)*wide, 96.2, .24, 1.45, TRIM, .12)
            w.panel(s, 102.6, wide, 1.0, CARVED, .06)
    # Belts, the bracketed shelf and the later parapet.
    for z, h, depth in ((11.65, .4, .5), (20.7, .5, .7), (25.3, .7, 1.2),
                        (SHELF-4.5, .55, .8), (SHELF-.65, .65, 2.4),
                        (98.0, .4, .6), (104.6, .5, .8)):
        w.box(half, z, w.length+depth*.5, depth, h, TRIM)
    lines = [i*w.length/6 for i in range(1, 6)] if south else \
            [3.7+i*(w.length-7.4)/6 for i in range(7)]
    for s in lines:
        w.box(s, SHELF, 1.15, 1.1, PARAPET+.8-SHELF, CROWN, .1, TRIM)
        if m.detail:
            w.panel(s, SHELF+.8, .62, 12.6, CARVED, .69)
            w.panel(s, 98.6, .62, 5.6, CARVED, .69)
            w.box(s, PARAPET+.8, .7, .7, .7, TRIM, .1)
            w.box(s, SHELF-2.7, 1.05, 1.5, 2.05, TRIM, .15)
            w.box(s, SHELF-3.6, .75, .9, .9, CARVED, .1)
            w.panel(s, 21.7, .8, 2.9, CARVED, .05)


def rear(m, w, count):
    for i in range(count):
        s = (i+.5)*w.length/count
        for f in range(22):
            opening(m, w, s, 8.2+f*4.27, 1, 1.4, 2.2)


def roof(m):
    # The green roof falls gently toward the stone parapet all round.
    m.cap(plan((.02, .015), (.98, .015), (.98, .985), (.69, .985),
               (.69, .41), (.32, .41), (.32, .985), (.02, .985)), 105.1, COPPER)
    eave = plan((.035, .03), (.965, .03), (.965, .9), (.7, .9),
                (.7, .4), (.31, .4), (.31, .97), (.035, .97))
    ridge = plan((.13, .13), (.87, .13), (.87, .8), (.79, .8),
                 (.79, .31), (.22, .31), (.22, .87), (.13, .87))
    m.prism(eave, 105.1, 107.2, COPPER, COPPER_LIT, ridge)
    # A raised hipped penthouse spans the Rector Street wing.
    house = plan((.12, .1), (.86, .1), (.86, .37), (.12, .37))
    m.prism(house, 105.2, 109.1, CROWN, False)
    lip = plan((.11, .09), (.87, .09), (.87, .38), (.11, .38))
    m.prism(lip, 109.1, 109.45, TRIM, bottom=True)
    m.prism(plan((.12, .1), (.86, .1), (.86, .37), (.12, .37)), 109.45, TOP, COPPER, COPPER_LIT,
            plan((.24, .23), (.74, .23), (.74, .245), (.24, .245)))
    # Plant on a steel deck at the head of the court, and a tank on the northeast corner.
    m.prism(plan((.36, .425), (.65, .425), (.65, .5), (.36, .5)), 102.6, 103, STEEL, bottom=True)
    x, y = at(.505, .46)
    m.box(x, y, 103, 7.2, 1.9, 1.9, "d9dad4", -.385)
    x, y = at(.74, .945)
    m.column(x, y, 105.1, 1.25, 2.1, "cfcac0", 12 if m.detail else 8)
    if m.detail:
        for u in (.41, .505, .6):
            x, y = at(u, .46)
            m.column(x, y, 104.9, .62, .22, SASH, 10)
        x, y = at(.5, .32)
        m.box(x, y, 109.7, 1.3, 1.6, 1.15, "c9cec7", -.385)
        for u, v in ((.17, .43), (.21, .44), (.8, .42), (.84, .43)):
            x, y = at(u, v)
            m.column(x, y, 106.2, .07, 3.6, STEEL, 5)
            m.box(x, y, 108.4, .35, .25, 1.3, "dcded9", -.385)


def build(m):
    m.prism(HORSESHOE, -4, SHAFT_Z, BASE, False)
    m.prism(HORSESHOE, SHAFT_Z, SHELF, SHAFT, False)
    m.prism(HORSESHOE, SHELF, PARAPET, CROWN, False)
    inner = plan((.02, .015), (.98, .015), (.98, .985), (.69, .985),
                 (.69, .41), (.32, .41), (.32, .985), (.02, .985))
    # Parapet top and its inside face.
    for (a, b), (c, d) in zip(zip(HORSESHOE, HORSESHOE[1:]+HORSESHOE[:1]),
                              zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), TRIM)
        m.quad((*d, 105.1), (*c, 105.1), (*c, PARAPET), (*d, PARAPET), CROWN)
    m.cap(plan((.34, .43), (.67, .43), (.67, 1), (.34, 1)), 7.4, "8d8c86")
    walls = m.walls(HORSESHOE)
    street(m, walls[0], True)
    street(m, walls[1], False)
    street(m, walls[7], False)
    # The north ends stay blank against the adjoining tower.
    for i, n in ((3, 6), (4, 4), (5, 6)):
        rear(m, walls[i], n)
    for p in (SW, SE, NE, NW):
        m.box(*p, SHELF, 1.5, 1.5, PARAPET+1.2-SHELF, CROWN, -.393, TRIM)
    roof(m)
