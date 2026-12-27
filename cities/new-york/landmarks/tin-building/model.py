"""Tin Building, the 1907 fish market hall rebuilt beside Pier 17 in 2022.

Local x runs along the building toward the Brooklyn Bridge, y toward South Street.
Heights are above the esplanade. The market floor sits a few steps up.
"""
from art import glass, metal, room_window, standing_seam, window

X, Y = 32.7, 13.46              # half length and half depth of the main block
FRONT, NORTH = 19.31, 31.0      # enclosed market front and its shorter north end
FLOOR, BELT, ROOF, EAVE, PEAK = 1.05, 6.0, 14.5, 15.2, 17.98
PLACE = dict(name="Tin Building", at=[-74.002208783, 40.706144678], angle=36.245,
             group="building", view=[-2, 3, 6.5, 18.7, 60, 104], detail=60,
             replace=[[(-X, -Y), (X, -Y), (X, Y), (NORTH, Y), (NORTH, FRONT), (-X, FRONT)]])

TIN = "eeebe2"
GREEN = "2a4539"
DEEP = "20352c"
RIB = standing_seam("b9bbb5")
STONE = "bfb9ad"
STEP = "cbc5b9"
PANE = "4e6a70"
MUNTIN = "71867c"
SOFFIT = "ded9cb"
DECKING = "c3c1b9"
GRAY, PALE, DUCT = metal("979d97"), "cfcec6", metal("aeb4b2")
STEEL = metal("b9bcb8")

END = 4.4                       # narrow end bay on the street front
BAY = (2*X-2*END)/5
SECOND, THIRD, TALL = 6.85, 10.6, 2.45


def sashes(m, w, s, z, wide, high, count):
    """One framed opening holding one, two or three sashes."""
    pane = room_window(PANE, *w.pt(s, z))
    if not m.detail:
        w.panel(s, z-.2, wide+.45, high+.4, GREEN, .05)
        w.panel(s, z, wide, high, pane, .12)
        return
    w.box(s, z-.2, wide+.45, .16, high+.4, GREEN, .03)
    w.box(s, z+high+.2, wide+.75, .26, .16, GREEN, .06)
    w.box(s, z-.32, wide+.65, .26, .12, GREEN, .06)
    each = wide/count
    for i in range(count):
        c = s-wide/2+each*(i+.5)
        v = each-.2
        w.panel(c, z, v, high, pane, .135)
        w.panel(c, z+high/2-.05, v, .1, GREEN, .165)
        for k in (-1, 1):
            w.panel(c+k*v/6, z, .035, high, MUNTIN, .15)
        for k in (.25, .75):
            w.panel(c, z+high*k, v, .035, MUNTIN, .15)


def street(m):
    w = m.wall((X, Y), (-X, Y))
    centers = [END/2]+[END+BAY*(i+.5) for i in range(5)]+[2*X-END/2]
    for z in (SECOND, THIRD):
        for i, c in enumerate(centers):
            if i in (0, 6):
                sashes(m, w, c, z, 1.4, TALL, 1)
            elif i == 3:
                sashes(m, w, c-4, z, 1.4, TALL, 1)
                sashes(m, w, c, z, 4.0, TALL, 3)
                sashes(m, w, c+4, z, 1.4, TALL, 1)
            else:
                for d in (-3.2, 0, 3.2):
                    sashes(m, w, c+d, z, 1.4, TALL, 1)
    for i in range(6):
        s = END+BAY*i
        w.box(s, BELT, .85, .44, 13.75-BELT, GREEN)
        w.box(s, 13.75, 1.1, .6, .45, GREEN)
        if m.detail:
            w.box(s, BELT, 1.05, .56, .35, GREEN)
            w.panel(s, BELT+.9, .4, 6.2, DEEP, .235)
    # Low clerestory between the canopy and the belt course.
    w.panel(X, 5.2, 2*X, BELT-5.2, GREEN, .05)
    if m.detail:
        for i, c in enumerate(centers):
            wide = END-1.4 if i in (0, 6) else BAY-1.5
            w.panel(c, 5.45, wide, .4, PANE, .08)
            for k in range(1, 4 if i in (0, 6) else 12):
                w.panel(c-wide/2+wide*k/(4 if i in (0, 6) else 12), 5.45, .07, .4, GREEN, .1)
        for i in range(108):
            w.box(.45+(2*X-.9)*i/107, 14.27, .26, .3, .22, GREEN, .32)
    for i in (2, 4):            # blank sign panels
        w.box(centers[i], 9.69, 3.9, .16, .56, "cfd8cd", .1)


def ends(m):
    for a, b, seaward in (((-X, Y), (-X, -Y), 1), ((X, -Y), (X, Y), 0)):
        w = m.wall(a, b)
        w.panel(Y, 0, 2*Y, 1.0, DEEP, .05)
        w.box(Y, BELT-.1, 2*Y, .2, .2, GREEN)
        for i in range(4):
            s = 3.65+6.53*i
            sashes(m, w, s, SECOND, 2.8, TALL, 2)
            sashes(m, w, s, THIRD, 2.8, TALL, 2)
            door = i == (0 if seaward else 3)
            if not door:
                sashes(m, w, s, 1.55, 2.9, 3.4, 2)
            else:
                w.box(s, FLOOR, 3.3, .2, 4.25, GREEN)
                w.panel(s, 3.75, 2.7, 1.25, room_window(PANE, *w.pt(s, 3.75)), .13)
                if m.detail:
                    for k in (-.93, -.47, 0, .47, .93):
                        w.panel(s+k, 3.75, .06, 1.25, MUNTIN, .15)
                    if seaward:
                        w.panel(s, FLOOR, .05, 2.6, DEEP, .13)
                    else:
                        for k in (-.68, .68):
                            w.panel(s+k, FLOOR+.25, 1.15, 2.2, PANE, .13)


def ramp(m):
    """Ramp and landing up to the glazed door at the north end."""
    a, b, low, top, far = X+.06, X+2.1, -6.5, 6.8, Y
    z = FLOOR-.02
    m.box((a+b)/2, (top+far)/2, 0, b-a, far-top, z, STONE, bottom=False)
    m.quad((a, low, .02), (b, low, .02), (b, top, z), (a, top, z), STONE)
    m.tri((b, low, 0), (b, top, 0), (b, top, z), STEP)
    if m.detail:
        path = [(b-.1, low+.4, 1.0), (b-.1, top, z+1), (b-.1, far-.3, z+1)]
        m.rail(path, .035, STEEL, 4)
        for i in range(8):
            y = low+.4+(far-low-.7)*i/7
            ground = min(z, max(0, z*(y-low)/(top-low)))
            m.beam((b-.1, y, ground), (b-.1, y, ground+.98), .03, STEEL, 3)


def river(m):
    w = m.wall((-X, -Y), (X, -Y))
    pitch = 3.58
    for i in range(18):
        s = X+pitch*(i-8.5)
        single = i == 9
        wide, count = (1.15, 1) if single else (2.35, 2)
        for z in (SECOND, THIRD):
            sashes(m, w, s, z, wide, TALL, count)
        if i in (15, 16):
            continue
        sashes(m, w, s, 3.5, wide, 2.1, count)
        if not single:
            if m.detail:
                w.box(s, 0, 1.9, .14, 2.65, GREEN)
            else:
                w.panel(s, 0, 1.9, 2.65, GREEN, .05)
            w.panel(s, .55 if i % 3 else .1, 1.5, 1.85 if i % 3 else 2.3,
                    room_window(PANE, *w.pt(s, .2)), .12)
    # Glazed service entrance near the north end.
    s = X+pitch*7
    w.box(s, 0, 6.5, .2, 5.7, GREEN)
    for k in range(4):
        for z, h in ((.2, 2.5), (2.95, 1.1), (4.3, 1.1)):
            if m.detail:
                w.panel(s-2.4+1.6*k, z, 1.35, h, PANE, .13)
    if not m.detail:
        w.panel(s, .2, 6.0, 5.2, PANE, .13)
    # Two flat entrance canopies.
    for s, wide in ((9.2, 8.6), (32.2, 13.4)):
        w.box(s, 2.85, wide, 2.1, .4, DEEP, 1.05, top=PALE)
        if m.detail:
            for k in (-.47, 0, .47):
                w.box(s+k*wide, 0, .14, .14, 2.85, DEEP, 1.9)
    for s in (20.5, 45.5):      # blank sign panels
        w.box(s, 5.98, 3.6, .16, .5, "cfd8cd", .1)


def corners(m):
    for x, y in ((-X, -Y), (X, -Y), (X, Y), (-X, Y)):
        m.box(x-(.4 if x > 0 else -.4), y-(.4 if y > 0 else -.4), 0, 1.1, 1.1, 13.95, GREEN, top=False, bottom=False)


def crown(m):
    def ring(d): return [(-X-d, -Y-d), (X+d, -Y-d), (X+d, Y+d), (-X-d, Y+d)]
    m.cap(ring(-.5), ROOF, DECKING)
    m.sides(ring(.16), 13.95, ring(.16), 14.5, GREEN)
    m.sides(ring(.16), 14.5, ring(.62), 14.95, GREEN)
    m.sides(ring(.62), 14.95, ring(.62), EAVE, GREEN)
    m.cap(ring(.62), EAVE, GREEN, [ring(-.5)[::-1]])
    m.sides(ring(-.5)[::-1], ROOF, ring(-.5)[::-1], EAVE, PALE)
    for c in (-2*BAY, 0, 2*BAY):
        pediment(m, c)


def pediment(m, c):
    """A gable facing the street with a short metal roof behind it."""
    half, front, face, back = 5.65, Y+.62, Y+.12, Y-2.1
    a, b, top = c+half, c-half, (c, PEAK)
    inner = [(a-1.75, EAVE+.3), (b+1.75, EAVE+.3), (c, PEAK-.62)]
    outer = [(a, EAVE), (b, EAVE), top]
    for (p, q), (r, s) in zip(zip(outer, outer[1:]+outer[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((p[0], front, p[1]), (q[0], front, q[1]), (s[0], front, s[1]), (r[0], front, r[1]), GREEN)
        m.quad((r[0], front, r[1]), (s[0], front, s[1]), (s[0], face, s[1]), (r[0], face, r[1]), DEEP)
    m.tri(*[(x, face, z) for x, z in inner], TIN)
    m.quad((a, front, EAVE), (c, front, PEAK), (c, back, PEAK), (a, back, EAVE), standing_seam(GREEN))
    m.quad((c, front, PEAK), (b, front, EAVE), (b, back, EAVE), (c, back, PEAK), standing_seam(GREEN))
    m.tri((b, back, EAVE), (a, back, EAVE), (c, back, PEAK), GREEN)
    m.quad((b, back, ROOF), (a, back, ROOF), (a, back, EAVE), (b, back, EAVE), GREEN)
    m.quad((a, back, ROOF), (a, Y-.5, ROOF), (a, Y-.5, EAVE), (a, back, EAVE), GREEN)
    m.quad((b, Y-.5, ROOF), (b, back, ROOF), (b, back, EAVE), (b, Y-.5, EAVE), GREEN)


def market(m):
    """Glazed market front under the long canopy, raised on broad steps."""
    for i in range(6):
        d, z = .36*i, FLOOR-.175*i
        x0, y0, y1 = -X-1.5-d, 3.2-d, 22.5+d
        m.box((x0+NORTH+.4)/2, (y0+y1)/2, 0, NORTH+.4-x0, y1-y0, z, STEP if i else STONE, bottom=False)
    x0, x1 = -X, NORTH
    m.box((x0+x1)/2, (Y+FRONT)/2, FLOOR, x1-x0, FRONT-Y, 3.6, GREEN, top=False, bottom=False)
    w = m.wall((x1, FRONT), (x0, FRONT))
    n = 12
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        # Roll-up doors. A quarter of the bays glow, the rest stay dark.
        pane = window("8d9184") if i in (1, 6, 10) else glass("4d6260")
        w.panel(s, FLOOR+.3, step-.75, 2.95, pane, .06)
        if m.detail:
            for k in range(1, 5):
                w.panel(s, FLOOR+.3+2.95*k/5, step-.75, .1, GREEN, .085)
            for k in (-1, 1):
                w.panel(s+k*(step-.75)/6, FLOOR+.3, .08, 2.95, GREEN, .085)
    for a, b in (((x0, FRONT), (x0, Y)), ((x1, Y), (x1, FRONT))):
        e = m.wall(a, b)
        e.panel(e.length/2, FLOOR+.7, 4.7, 2.5, glass("4d6260"), .06)
        if m.detail:
            for k in range(1, 5):
                e.panel(e.length/2, FLOOR+.7+.5*k, 4.7, .1, GREEN, .085)
            for k in (-.8, .8):
                e.panel(e.length/2+k, FLOOR+.7, .08, 2.5, GREEN, .085)
    # Canopy roof falls gently toward South Street.
    l, r, out = x0-.2, x1+.2, 21.95
    m.quad((l, Y, 5.2), (l, out, 4.98), (r, out, 4.98), (r, Y, 5.2), RIB)
    m.quad((l, Y, 4.42), (r, Y, 4.42), (r, out, 4.32), (l, out, 4.32), SOFFIT)
    m.quad((r, out, 4.32), (l, out, 4.32), (l, out, 4.98), (r, out, 4.98), DEEP)
    m.quad((l, out, 4.32), (l, Y, 4.42), (l, Y, 5.2), (l, out, 4.98), DEEP)
    m.quad((r, Y, 4.42), (r, out, 4.32), (r, out, 4.98), (r, Y, 5.2), DEEP)
    for i in range(n+1):
        x = x1-.15-(x1-x0-.3)*i/n
        if m.detail:
            m.box(x, FRONT+.12, FLOOR, .34, .34, 3.3, GREEN, top=False, bottom=False)
            m.beam((x, FRONT+.25, 3.0), (x, out-.25, 4.25), .08, GREEN, 4)
            m.beam((x, FRONT+.25, 4.2), (x, out-.15, 4.22), .08, GREEN, 4)
    for i in range(n):
        x = x1-step*(i+.5)
        if m.detail:
            m.beam((x, 20.7, 3.85), (x, 20.7, 4.36), .025, DEEP, 3)
            m.column(x, 20.7, 3.6, .36, .25, DEEP, 8, .1)
        if i % 3 == 1:          # soft spill on the steps, clear of the canopy roof
            m.light(x, 23.4, 1.2, 2.6, "ffbe7c")
    if m.detail:
        for x in (-24, -10, 4, 18):
            for z0, y in ((FLOOR, 22.35), (.1, 24.4)):
                m.beam((x, y, z0), (x, y, z0+.95), .035, STEEL, 4)
            m.beam((x, 22.35, FLOOR+.95), (x, 24.4, 1.05), .035, STEEL, 4)


def plant(m):
    """Simplified rooftop machinery, set back behind the cornice."""
    z = ROOF
    units = [  # x, y, width, depth, height, paint
        (-25, -6.2, 2.7, 5.6, 1.9, GRAY), (-23.8, 6.6, 3.0, 4.0, 1.9, GRAY),
        (-18.6, 3.2, 2.4, 4.2, 1.6, PALE), (-13.4, 1.2, 2.7, 9.6, 2.3, GRAY),
        (-10.8, -8.4, 3.6, 2.7, 1.8, GRAY), (-4.8, -2.6, 4.2, 2.9, 2.0, GRAY),
        (6.2, 9.5, 4.3, 2.5, 2.8, "2d8f74"), (12.2, 6.4, 6.6, 2.0, 2.2, "b7a07e"),
        (11.4, -.6, 7.2, 3.0, 2.3, GRAY), (11.2, -8.0, 12.6, 2.4, 2.5, PALE),
        (4.6, 1.4, 2.0, 4.6, 1.8, GRAY), (3.0, -5.2, 2.2, 3.6, 1.7, DUCT),
        (20.6, -.6, 2.8, 9.8, 2.4, GRAY), (21.8, -8.3, 3.6, 2.8, 2.1, GRAY),
        (21.0, 9.2, 2.6, 4.0, 1.8, GRAY), (26.8, 3.0, 5.0, 4.0, 2.5, PALE),
        (28.0, -9.0, 7.2, 2.5, 2.7, PALE), (27.4, 9.0, 4.2, 2.6, 2.0, PALE)]
    for x, y, a, b, h, paint in units:
        m.box(x, y, z, a, b, h, paint, bottom=False)
    fans = [(-25, -6.2, 2, 4, 1.9), (-13.4, -2.4, 2, 2, 2.3), (-4.8, -2.6, 3, 2, 2.0),
            (11.2, -8.0, 10, 1, 2.5), (20.6, 2.7, 2, 3, 2.4), (21.0, 9.2, 2, 3, 1.8),
            (-23.8, 6.6, 1, 3, 1.9)]
    if m.detail:
        for x, y, nx, ny, h in fans:
            for i in range(nx):
                for j in range(ny):
                    m.column(x+1.24*(i-(nx-1)/2), y+1.24*(j-(ny-1)/2), z+h, .5, .1, DEEP, 8, cap="59645f")
        for path in ([(-27.6, 1.8), (-22.0, 1.8), (-20.2, -1.6), (-20.2, -4)],
                     [(-2.4, 8.6), (-2.4, 3.2), (1.4, 3.2), (1.4, -3.2)],
                     [(24.4, 6.4), (24.4, -1.6), (27.6, -4.6)],
                     [(24.0, 11), (29.6, 11), (29.6, 6)]):
            m.rail([(x, y, z+.95) for x, y in path], .42, DUCT, 6)
            for x, y in path:   # elbows and end risers down to the roof
                m.box(x, y, z, .9, .9, 1.4, DUCT, bottom=False)
        # Low walkway screens and guard rails.
        m.rail([(-29.5, -12.3, z+1.4), (30.6, -12.3, z+1.4), (31.2, 10.6, z+1.4)], .035, STEEL, 3)
        for i in range(21):
            m.beam((-29.5+3*i, -12.3, z), (-29.5+3*i, -12.3, z+1.4), .03, STEEL, 3)
        for i in range(1, 8):
            m.beam((31.0, -12.3+3*i, z), (31.0, -12.3+3*i, z+1.4), .03, STEEL, 3)
        # Floodlight arms along the cornice.
        for a, b in ([(x, -1) for x in (-31, -16, 0, 16, 31)] + [(x, 1) for x in (-31, 31)]):
            m.beam((a, b*(Y+.4), EAVE), (a, b*(Y+1.7), EAVE+.45), .04, DEEP, 3)
            m.box(a, b*(Y+1.75), EAVE+.22, .45, .3, .28, DEEP)
    # Kitchen exhaust stacks.
    for x, y, h in ((-17.8, -6.8, 3.1), (-1.2, 6.2, 2.5), (15.8, 2.6, 2.6)):
        m.column(x, y, z, .34, h, DUCT, 10 if m.detail else 6)


def build(m):
    m.sides([(-X, -Y), (X, -Y), (X, Y), (-X, Y)], 0, [(-X, -Y), (X, -Y), (X, Y), (-X, Y)], 14.2, TIN)
    street(m)
    ends(m)
    ramp(m)
    river(m)
    corners(m)
    crown(m)
    market(m)
    plant(m)
