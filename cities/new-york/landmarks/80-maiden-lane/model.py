"""Fire Companies Building: a pale H-plan office block with a porthole attic.

Outline and roof levels are surveyed. Floor lines, bays and ornament are
estimated by eye. See source.json.
"""
from math import cos, sin, tau, atan2
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="80 Maiden Lane", at=[-74.00788, 40.70709], angle=0,
             group="tower", view=[4, 2, 52, 18.15, 52, 212], detail=70,
             anchor=[5, 0, 103], replace=[[7, .2, 6, 6]])

# Counterclockwise from the west corner. Cedar Street is first.
RING = [(-26.41, 3.23), (14.18, -30.31), (22.28, -18.6), (13.5, -10.5),
        (19.8, -3.3), (27.74, -10.7), (36.62, 2.13), (4.17, 30.5),
        (-5.32, 17.86), (.34, 13.19), (-5.28, 6.37), (-17.63, 16.42)]
CEDAR, SOUTH_END, EAST_END, MAIDEN, NORTH_END, WEST_END = 0, 1, 5, 6, 7, 11
COURT = (2, 3, 4, 8, 9, 10)

stone = ashlar("e6e0d2")
trim = "eee9dc"
shade = "c3bcad"
body = brick("ddd7c8")
plain = brick("d6cdb8")
crown = "e7e2d6"
seam = "c4c1b6"
spandrel = metal("8497a2")
dark = glass("28323a")
panes = ("33414b", "3d4c56", "2b3740")
roof = "a5a6a3"
pale = "c9c9c4"

BASE, SHAFT, LOWER, UPPER, EAVE, TOP = 14.6, 18.7, 71.2, 83.6, 92.4, 96.4
PITCH = (LOWER-SHAFT)/15
# Sill and height for each regular office floor.
SHAFTS = [(SHAFT+.85+i*PITCH, 2.1) for i in range(15)]
CROWN = [(72.9, 2.1), (76.35, 2.55), (80.35, 2.7)]
ATTIC = (84.95, 2.2)


def shifted(ring, depth):
    """Move selected edges inward and join them again at the corners."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = (dx*dx+dy*dy)**.5
        d = depth.get(i, 0)
        lines.append((a[0]-dy/n*d, a[1]+dx/n*d, dx/n, dy/n))
    out = []
    for i in range(len(ring)):
        x, y, u, v = lines[i-1]
        p, q, s, t = lines[i]
        k = ((p-x)*t-(q-y)*s)/(u*t-v*s)
        out.append((x+u*k, y+v*k))
    return out


def pair(m, w, s, z, h, width=1.22, gap=.36, out=.05, rail=True, backing=True):
    """Two sashes. The distant form joins dark panes but keeps lit rooms."""
    offset = (width+gap)/2
    if not m.detail and backing:
        w.panel(s, z, 2*width+gap*.35, h, glass("48545b"), out)
    for k in (-1, 1):
        at = s+k*offset
        key = int(s*7+z*13+k)
        paint = room_window(panes[key % 3], *w.pt(at, z))
        if m.detail or paint.kind == 67:
            w.panel(at, z, width, h, paint, out+(0 if m.detail else .05))
        if m.detail and rail:
            w.panel(at, z+h*.5, width, .09, metal("4a4c4b"), out+.03)


def porthole(m, w, s, z, r=.92):
    n = 16 if m.detail else 8
    if not m.detail:
        ring = [(q*cos(tau*i/n), q*sin(tau*i/n)) for q in (r*1.45, r) for i in range(n)]
        for start, out, tint in ((0, .16, trim),
                                 (n, .24, room_window(panes[int(s) % 3], *w.pt(s, z)))):
            face = [w.pt(s+x, z+y, out) for x, y in ring[start:start+n]]
            for i in range(1, n-1):
                m.tri(face[0], face[i], face[i+1], tint)
        return
    def at(i, q, out):
        a = tau*i/n
        return w.pt(s+q*cos(a), z+q*sin(a), out)
    paint = room_window(panes[int(s) % 3], *w.pt(s, z))
    for i in range(n):
        m.tri(w.pt(s, z, .12), at(i, r, .12), at(i+1, r, .12), paint)
        m.quad(at(i, r, .22), at(i, r*1.45, .22), at(i+1, r*1.45, .22),
               at(i+1, r, .22), trim)
        if m.detail:
            m.quad(at(i, r*1.45, .22), at(i, r*1.45, 0), at(i+1, r*1.45, 0),
                   at(i+1, r*1.45, .22), shade)
            m.quad(at(i, r*1.12, .24), at(i, r*1.26, .24),
                   at(i+1, r*1.26, .24), at(i+1, r*1.12, .24), shade)
    if m.detail:
        w.panel(s, z-.05, r*1.7, .1, metal("4a4c4b"), .15)


def band(m, w, z, h, out, tint=trim):
    w.box(w.length/2, z, w.length+out, out, h, tint, out/2)


def frieze(m, w, z, h=.85):
    """A garland suggested by repeated raised lozenges."""
    band(m, w, z, h, .22, crown)
    if m.detail:
        band(m, w, z+h, .2, .42)
        n = round(w.length/1.2)
        for i in range(n):
            s = (i+.5)*w.length/n
            q, y = .36, z+h/2
            m.quad(w.pt(s-q, y, .25), w.pt(s, y-.26, .25),
                   w.pt(s+q, y, .25), w.pt(s, y+.26, .25), shade)


def crown_bays(m, w, bays, step):
    """Top five storeys: tall framed bays, a paired floor, then portholes."""
    frieze(m, w, LOWER)
    frieze(m, w, UPPER)
    band(m, w, EAVE-.4, .45, .5)
    for s in bays:
        for j, (z, h) in enumerate(CROWN):
            pair(m, w, s, z, h, 1.3, .22)
        w.panel(s, 78.9, 2.82, 1.45, spandrel, .06)
        if m.detail:
            w.box(s, 75.25, 3.1, .38, .38, trim, .15)
            w.box(s, 75.6, .28, .3, 1.35, trim, .2)
            w.box(s, 76.9, .16, .2, .35, trim, .2)
            w.panel(s, 79.25, 2.3, .72, metal("9babb3"), .1)
        pair(m, w, s, *ATTIC, 1.12, .55)
        porthole(m, w, s, 89.75)
    edges = [bays[0]-step/2]+[s+step/2 for s in bays]
    for s in edges:
        width = 1.5
        if s < .8 or s > w.length-.8:
            s = min(max(s, .5), w.length-.5)
            width = 1.
        w.box(s, 72.25, width, .36, UPPER-72.25, crown, .16)
        if m.detail:
            w.box(s, UPPER-.75, width+.14, .1, .6, trim, .39)
            for k in range(5):
                w.panel(s+(k-2)*width*.18, UPPER-.65, .07, .4, shade, .46)
            w.box(s, 74.95, width+.12, .1, .3, trim, .39)
            # Panelled pier on the paired floor and a leaf spray above.
            w.panel(s, 85.05, width*.5, 1.9, shade, .06)
            w.box(s, 88.35, .55, .22, .9, trim, .11)
            w.box(s, 89.25, .34, .18, .5, trim, .09)
            w.box(s, 91.1, .75, .22, .3, trim, .11)


def shaft_bays(m, w, bays, step, sills=True):
    for s in bays:
        for z, h in SHAFTS:
            pair(m, w, s, z, h)
            if m.detail and sills:
                w.panel(s, z-.2, 3.05, .2, trim, .2)
                m.quad(w.pt(s-1.52, z, .2), w.pt(s+1.52, z, .2),
                       w.pt(s+1.52, z, 0), w.pt(s-1.52, z, 0), trim)
    if sills:
        for a, b in zip(bays, bays[1:]):
            w.box((a+b)/2, SHAFT, step-3.15, .2, LOWER-SHAFT, body, .08)


def portal(m, w, s, central):
    """Deep moulded doorway below a carved crest. The name panel is blank."""
    for k in (-1, 1):
        w.box(s+k*1.65, 0, .42, .5, 5, trim, .22)
    w.box(s, 4.6, 3.72, .5, .4, trim, .22)
    w.box(s, 5, 3.8, .5, .8, stone, .22)
    w.box(s, 5.8, 4.2, .95, .3, trim, .4)
    w.panel(s, 0, 2.9, 4.6, dark, .1)
    if central:
        w.panel(s, 3.05, 2.1, .55, metal("b99a62"), .14)
    if m.detail:
        for k in (-1, 1):
            for j in range(9):
                w.panel(s+k*1.65, .35+j*.5, .2, .2, shade, .49)
            w.box(s+k*.95, 6.1, .75, .22, .45, trim, .5)
        for j in range(7):
            w.panel(s+(j-3)*.45, 4.7, .2, .2, shade, .49)
        w.box(s, 6.1, .8, .28, .85, trim, .5)
        for x in (-.8, .8):
            w.panel(s+x, 0, .07, 3, metal("71695a"), .15)
        w.panel(s, 2.95, 2.9, .08, metal("71695a"), .15)
        if not central:
            for x in (-.85, .85):
                w.box(s+x, 5.25, 1.2, .1, .26, shade, .49)


def base_bays(m, w, bays, step, doors=()):
    """Three storeys joined by fluted pilasters, with a panelled fourth."""
    band(m, w, BASE, .85 if not m.detail else .55, .6, stone)
    if m.detail:
        band(m, w, BASE+.55, .3, .75)
        band(m, w, SHAFT-.35, .35, .5)
    for i, s in enumerate(bays):
        pair(m, w, s, 11.95, 1.95, 1.35, .35)
        w.panel(s, 7.15 if i in doors else 6.2, 3.2, 3.35 if i in doors else 4.3, dark, .06)
        pair(m, w, s, 16, 1.95, 1.3, .4)
        if i in doors:
            portal(m, w, s, i == doors[1])
        else:
            w.panel(s, .8, 3.2, 4.4, dark, .06)
            w.panel(s, 5.35, 3.3, .55, trim, .12)
        if m.detail:
            w.panel(s, 10.75, 2.9, .8, trim, .07)
            for x in (-.55, .55):
                w.panel(s+x, 6.3, .06, 4.1, metal("594f45"), .1)
                if i not in doors:
                    w.panel(s+x, .8, .06, 4.4, metal("594f45"), .1)
            w.box(s, 11.75, 3.2, .2, .15, trim, .1)
    edges = [bays[0]-step/2]+[s+step/2 for s in bays]
    for s in edges:
        width = 1.35
        if s < .75 or s > w.length-.75:
            s = min(max(s, .5), w.length-.5)
            width = 1.
        w.box(s, .7 if m.detail else -1.5, width, .5, 12.2 if m.detail else 14.4, stone, .18)
        w.box(s, 12.9, width+.22, .62, 1.7, trim, .24)
        if m.detail:
            w.box(s, -1.5, width+.2, .62, 2.2, stone, .22)
            w.box(s, BASE+.9, width*.9, .22, SHAFT-BASE-1.3, stone, .1)
            for k in range(5):
                w.panel(s+(k-2)*width*.18, .95, .085, 11.7, shade, .45)
            for k in (-1, 1):       # simplified volutes
                w.box(s+k*width*.4, 13.8, .42, .2, .5, trim, .62)
                w.panel(s+k*width*.4, 13.95, .2, .2, shade, .735)
            w.panel(s, 13.05, width*.7, .5, shade, .57)
            w.panel(s, 16.1, width*.5, 1.6, shade, .23)


def ledge(m, a, b, c, d, bays, wall):
    """Folded attic slope with one small room in each bay."""
    m.quad((*a, EAVE), (*b, EAVE), (*d, TOP), (*c, TOP), seam)
    if not m.detail:
        return
    def at(s, z, out=.07):
        # Interpolate at a fixed distance along the lower wall.
        t = (z-EAVE)/(TOP-EAVE)
        depth = -(((c[0]-a[0])*wall.sn-(c[1]-a[1])*wall.cs))
        return wall.pt(s, z, out-depth*t)
    for s in bays:
        m.quad(at(s-.55, 93.45), at(s+.55, 93.45), at(s+.55, 94.9), at(s-.55, 94.9), dark)
        for k in (-1.55, 1.55):
            m.quad(at(s+k-.08, 92.8), at(s+k+.08, 92.8),
                   at(s+k+.08, 96), at(s+k-.08, 96), "999890")


def fan_bank(m):
    """Four cooling fans beside the western light court."""
    a = atan2(6.82, 5.62)
    u, v = cos(a), sin(a)
    x, y = .9, 6.9
    m.box(x, y, TOP+.7, 13.6, 3.7, 2.5, metal("a9adab"), a, top=metal("b9bcb9"))
    for k in (-5, 5):
        m.box(x+u*k, y+v*k, TOP, .5, 3.2, .7, "68655f", a)
    for k in range(4):
        d = (k-1.5)*3.35
        m.column(x+u*d, y+v*d, TOP+3.2, 1.45, .35, metal("d5d7d3"), 16 if m.detail else 6,
                 cap=metal("3f4447"))
        if m.detail:
            for j in range(4):
                m.box(x+u*d, y+v*d, TOP+3.56, 2.5, .24, .05, metal("aeb3b1"),
                      a+j*tau/8, bottom=False)
            m.column(x+u*d, y+v*d, TOP+3.6, .3, .12, metal("d5d7d3"), 8)


def rooftop(m, upper):
    m.cap(upper, TOP, roof)
    # Surveyed raised roofs. Equipment positions are approximate.
    m.prism([(-20.9, 1.2), (4.4, -20.8), (8.1, -16.5), (-4.5, -5.5), (-17.1, 5.5)],
            TOP, 100.4, plain, cap="b3b4b0")
    m.prism([(-4.5, -5.5), (8.15, -16.55), (13.5, -10.5), (19.8, -3.3), (24.5, 2.1),
             (11.8, 13.2)], TOP, 102, plain, cap="b7b8b4")
    m.prism([(11.8, 13.2), (24.5, 2.1), (28.5, 6.7), (6.6, 25.7), (2.6, 21.2)],
            TOP, 100, plain, cap=pale)
    fan_bank(m)
    a = -.69
    if m.detail:
        m.box(5.8, 1.6, 102, 2.1, 1.7, .55, metal("90938f"), a, top=pale, bottom=False)
    m.box(16.6, 3.2, 102, 2.8, 2.2, .7, metal("90938f"), a, top=pale, bottom=False)
    # Steel support frame on the western wing.
    for x in (-15.4, -11.4):
        for y in (7.6, 11.4):
            m.box(x, y, TOP, .22, .22, 2.4, metal("7a5f4b"), a, bottom=False)
    for d in ((-1.9, 0), (1.9, 0)) if not m.detail else ((-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0)):
        m.box(-13.4+d[0], 9.5, TOP+2.35, .2, 4.3, .2, metal("7a5f4b"))
    for y in (7.6, 11.4):
        m.box(-13.4, y, TOP+2.15, 4.4, .2, .2, metal("7a5f4b"))
    if m.detail:
        for x, y, s in ((8, -8, 1.3), (12, 3, 1.1), (3, -2, .9), (13.4, -5.8, 1.6)):
            m.box(x, y, 102, s, s*.8, .8, metal("999c99"), a, bottom=False)
        for x, y in ((14, 14), (19, 9.6), (-9, -4), (-2, -10.5)):
            m.box(x, y, 100 if x > 0 else 100.4, 1.5, 1.2, .6, metal("999c99"), a, bottom=False)
        m.beam((-14, 2, 100.6), (-1, -9, 100.6), .16, metal("84847d"), 4)


def flag(m, w):
    s = w.length/2
    foot, tip = w.pt(s, 10.9, .25), w.pt(s, 14.1, 4.7)
    m.beam(foot, tip, .055, metal("d8d5cb"), 6 if m.detail else 3)
    def at(t, drop):
        x, y, z = (a+(b-a)*t for a, b in zip(foot, tip))
        return x, y, z-drop
    rows = 7 if m.detail else 1
    for side in (0, 1):
        for i in range(rows):
            tint = ("ac3d42" if i % 2 == 0 else "eee9df") if m.detail else "c66f70"
            q = [at(.4, 3*i/rows), at(.97, 3*i/rows),
                 at(.97, 3*(i+1)/rows), at(.4, 3*(i+1)/rows)]
            m.quad(*(q[::-1] if side else q), tint)
        q = [at(.72, 0), at(.97, 0), at(.97, 1.3), at(.72, 1.3)]
        n = .02 if side else -.02
        q = [(x+w.cs*n, y+w.sn*n, z) for x, y, z in q]
        m.quad(*(q[::-1] if side else q), "394c70")
        q = [(x-2*w.cs*n, y-2*w.sn*n, z) for x, y, z in q]
        m.quad(*(q[::-1] if side else q), "394c70")


def build(m):
    walls = m.walls(RING)
    upper = shifted(RING, {CEDAR: 1.5, MAIDEN: 1.5, NORTH_END: .8, WEST_END: .8})
    fronts = (CEDAR, MAIDEN, NORTH_END, WEST_END)
    for i, w in enumerate(walls):
        a, b = w.a, w.b
        front = i in fronts
        m.quad((*a, -1.5), (*b, -1.5), (*b, SHAFT), (*a, SHAFT), stone if front else plain)
        m.quad((*a, SHAFT), (*b, SHAFT), (*b, LOWER), (*a, LOWER), body if front else plain)
        m.quad((*a, LOWER), (*b, LOWER), (*b, EAVE), (*a, EAVE),
               crown if i not in COURT else plain)
        c, d = upper[i], upper[(i+1) % len(upper)]
        if not front:
            m.quad((*a, EAVE), (*b, EAVE), (*d, TOP), (*c, TOP), plain)

    for i, n, doors in ((MAIDEN, 9, (3, 4, 5)), (CEDAR, 11, ())):
        w = walls[i]
        step = w.length/n
        bays = [(k+.5)*step for k in range(n)]
        base_bays(m, w, bays, step, doors)
        shaft_bays(m, w, bays, step)
        crown_bays(m, w, bays, step)
        ledge(m, w.a, w.b, upper[i], upper[(i+1) % 12], bays, w)
    flag(m, walls[MAIDEN])

    # The wing ends facing northwest repeat the street ornament on two bays.
    for i in (NORTH_END, WEST_END):
        w = walls[i]
        bays = [w.length*.28, w.length*.72]
        shaft_bays(m, w, bays, w.length*.44, sills=False)
        crown_bays(m, w, bays, w.length*.44)
        ledge(m, w.a, w.b, upper[i], upper[(i+1) % 12], bays, w)
        if m.detail:
            band(m, w, SHAFT-.35, .35, .4)
        for s in bays:
            for z in (5, 9, 12, 16):
                pair(m, w, s, z, 1.95)

    # Party walls. Openings gather near the eastern light court.
    for i in (SOUTH_END, EAST_END):
        w = walls[i]
        court = w.length-2.4 if i == SOUTH_END else 2.4
        far = w.length*.36 if i == SOUTH_END else w.length*.64
        frieze(m, w, LOWER)
        frieze(m, w, UPPER)
        if m.detail:
            band(m, w, SHAFT-.35, .3, .25)
        for j, (z, h) in enumerate(SHAFTS+CROWN+[ATTIC]):
            if j > 5:
                pair(m, w, court, z, h)
            if j in (6, 7, 8) or j > 14:
                pair(m, w, far, z, h)

    # Quiet windows inside both courts, above the low eastern roof.
    for i in COURT:
        w = walls[i]
        n = max(1, round(w.length/4.2))
        for k in range(n):
            if not m.detail:        # one muted bay behind the occupied rooms
                w.panel((k+.5)*w.length/n, SHAFT+.85, 2.3, 90.9-SHAFT-.85, "8f908a", .03)
            for z, h in SHAFTS+CROWN+[ATTIC, (89, 1.9)]:
                pair(m, w, (k+.5)*w.length/n, z, h, 1.1, rail=False, backing=False)

    low = [RING[2], RING[5], RING[4], RING[3]]
    m.prism(low, -1.5, 16.9, plain, cap="8f908c")

    rooftop(m, upper)
    if m.detail:
        for a, b in zip(upper, upper[1:]+upper[:1]):
            w = m.wall(a, b)
            w.box(w.length/2, TOP, w.length, .3, .4, trim, -.16)
