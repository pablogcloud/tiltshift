"""Bowling Green Offices, 11 Broadway. A U of offices around a south light court."""
from art import ashlar, brass, brick, glass, metal, rectangle, room_window

PLACE = dict(name="Bowling Green Offices", at=[-74.0142594, 40.7053089], angle=0,
             group="building", detail=100, replace=[[0, 0, 6, 6]],
             anchor=[4, 8, 104], view=[6, -4, 44, 18.3, 61, -31])

GRANITE = ashlar("d3d0c7")
CARVED = "c6c1b4"
WATER = "9b9a96"
WHITE = brick("ded8cb")
PLAIN = brick("cdc5b5")
TRIM = "d6cfbf"
LEDGE = "e5dfd1"
WELL = "b3aa99"
BUFF = brick("c4ae8c")
COPPER = metal("7fae9a")
SEAM = metal("93c0ab")
IRON = metal("45423d")
DUCT = metal("a9a9a4")
PANE = "46545c"
LOW = -1.6

# Footprint corners in metres, counterclockwise from the southwest.
MAIN = [(-35.92, -17.01), (-18.9, -22.19), (-13.8, -6.46), (-9.37, 8.14),
        (-4.89, 6.78), (-7.58, -2.08), (3.07, -5.32), (5.7, 3.35), (10.76, 1.81),
        (9.22, -3.28), (6.2, -8), (-5.21, -25.25), (14.55, -32.38), (21.59, -19.76),
        (20.05, -19.29), (30.34, -.62), (31.84, -1.07), (38.56, 10.85), (-20.56, 28.85)]
STREET = {0, 11, 12, 13, 14, 15, 16, 18}


def inset(ring, amounts):
    """Move every edge inward by its own distance and join the results."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = (dx*dx+dy*dy)**.5
        d = amounts(i) if callable(amounts) else amounts
        lines.append((a[0]-dy/n*d, a[1]+dx/n*d, dx, dy))
    out = []
    for (x, y, dx, dy), (u, v, ex, ey) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*ey-(v-y)*ex)/(dx*ey-dy*ex)
        out.append((x+t*dx, y+t*dy))
    return out


def sash(m, w, s, z, width, h, out=.22):
    """One room, one choice of light. The overview keeps only the lit rooms."""
    tint = room_window(PANE, *w.pt(s, z))
    if m.detail or tint[1] == 67:
        w.panel(s, z, width, h, tint, out)
    if m.detail:
        w.panel(s, z, .13, h, IRON, out+.07)


def band(m, w, z, h, tint, out, depth=None):
    """A course across a facade. The overview drops the returns."""
    if m.detail or depth:
        w.box(w.length/2, z, w.length, out, h, tint, out/2)
    else:
        w.panel(w.length/2, z, w.length, h, tint, out)


FLOORS = [17.55+3.93*i for i in range(10)]


def street(m, w, count, end, west=False, pavilion=False):
    """Projecting piers over recessed spandrels, between granite and carved floors."""
    pitch = (w.length-2*end)/count
    mid = [end+(i+.5)*pitch for i in range(count)]
    rail = [end+i*pitch for i in range(1, count)]
    wide = pitch*.55
    for s in mid:
        w.panel(s, 3, pitch*(.72 if m.detail else .56), 68.8, glass(PANE) if not m.detail else WELL, .1)
    # Shaft, floor 14 and the double-height top order.
    for z in FLOORS[1:]:
        band(m, w, z-.78 if m.detail else z-1.05, 1.12 if m.detail else 1.46, TRIM, .3)
        if m.detail:
            w.panel(w.length/2, z-.4, w.length, .13, WELL, .36)
    band(m, w, 65.0, .75, CARVED, .3)
    for z in FLOORS+[58.05, 62.0, 65.95]:
        for s in mid:
            sash(m, w, s, z+.42, wide, 2.42 if z < 60 else 2.5)
    for z, h, paint in ((17.3, 39.6, WHITE), (57.5, 3.6, WHITE), (61.7, 7.7, WHITE)):
        for s in rail:
            w.box(s, z, pitch*.36, .7, h, paint, .35, top=False)
        for s in (end/2, w.length-end/2):
            w.box(s, z, end+pitch*.14, .72, h, paint, .36, top=False)
    if m.detail:
        for s in rail+[end/2, w.length-end/2]:
            size = pitch*.4 if s in rail else end+pitch*.18
            for z, h in ((68.1, 1.3), (62.2, .7)):
                w.box(s, z, size, .84, h, CARVED, .42)
    # Third floor.
    for s in mid:
        sash(m, w, s, 13.25, wide, 2.65)
    for s in rail:
        if m.detail and not west and not pavilion:
            m.column(*w.xy(s, .42), 12.8, .6, 2.9, GRANITE, 10, upper=.5, cap=False)
            w.box(s, 15.7, 1.3, 1, .5, CARVED, .45)
        elif m.detail:
            w.box(s, 12.8, pitch*.36, .78, 3.4, GRANITE, .39, top=False)
    for s in (end/2, w.length-end/2):
        w.box(s, 12.8, end+pitch*.14, .8, 3.4, GRANITE, .4, top=False)
    # Two-storey granite order.
    foot = 2.6 if west else 1.5
    for s in rail+[end/2, w.length-end/2]:
        size = pitch*.38 if s in rail else end+pitch*.14
        w.box(s, foot, size, .84, (10 if m.detail else 16.3)-foot, WHITE if west else GRANITE, .42, top=False)
        if m.detail:
            w.box(s, 8.15, size+.12, .96, 1.6, CARVED, .48)
    band(m, w, 5.95, .75, GRANITE, .34)
    for s in mid:
        sash(m, w, s, 6.95, wide, 2.7)
        sash(m, w, s, foot+.35, wide, 5.75-foot)
    w.box(w.length/2, LOW, w.length, .9, foot-LOW, WHITE if west else WATER, .45)
    # Entablatures and cornices keep the same reach at both levels.
    for z, h, out, paint in ((9.8, 2, .92, GRANITE), (11.8, .55, 1.25, LEDGE),
                             (12.35, .45, .95, GRANITE), (16.2, .6, .9, GRANITE),
                             (16.8, .5, 1.15, LEDGE), (56.9, .6, 1.05, LEDGE),
                             (61.1, .6, 1.05, LEDGE), (69.4, 1.7, .9, WHITE),
                             (71.1, .75, 1.3, LEDGE), (71.85, .75, 1.6, LEDGE)):
        w.box(w.length/2, z, w.length+2*(out-.8)*(z > 69 or z in (11.8, 16.8)), out, h, paint, out/2)
    if m.detail:
        w.panel(w.length/2, 10.55, w.length-.2, .7, CARVED, .98)
        w.panel(w.length/2, 70, w.length-.2, .7, CARVED, .97)


def court(m, w, low, high, floors, pitch=3.3, paint=TRIM):
    """Plain light-court wall. Small paired sashes in a white brick field."""
    n = max(1, round((w.length-.8)/pitch))
    for i in range(n):
        s = .4+(w.length-.8)*(i+.5)/n
        if not m.detail:
            w.panel(s, low+.8, 1.15, high-low-1.5, glass("68727a"), .06)
        for z in floors:
            if low <= z < high-2:
                sash(m, w, s, z+.55, 1.5, 2.15, .12)
                if m.detail:
                    w.panel(s, z+.36, 1.8, .17, paint, .15)


def portal(m, w):
    """Battered surround with two half-columns and three bronze entries."""
    c = w.length/2
    for side in (-1, 1):
        a, b, d = c+side*5.05, c+side*4.65, c+side*3.85
        lo, hi = sorted((a, d)), sorted((b, d))
        front = [w.pt(lo[0], .2, 1.55), w.pt(lo[1], .2, 1.55),
                 w.pt(hi[1], 6.5, 1.4), w.pt(hi[0], 6.5, 1.4)]
        m.quad(*front, GRANITE)
        back = [w.pt(lo[0], .2, .8), w.pt(lo[1], .2, .8),
                w.pt(hi[1], 6.5, .8), w.pt(hi[0], 6.5, .8)]
        m.quad(back[0], front[0], front[3], back[3], GRANITE)
        m.quad(front[1], back[1], back[2], front[2], GRANITE)
        if m.detail:
            for i in range(6):
                w.panel(c+side*4.35, 1.3+i*.85, .3, .3, CARVED, 1.62)
    w.box(c, 5.75, 9.3, .75, .8, GRANITE, 1.08)
    w.box(c, 6.55, 10.1, 1, .85, CARVED, 1.2)
    w.box(c, LOW, 10.4, 1.3, 2.5, WATER, 1.35)
    w.panel(c, 1, 7.7, 4.75, IRON, .98)
    for i in (-1, 0, 1):
        s = c+i*2.55
        w.panel(s, 1.05, 1.75, 2.35, brass("a98549"), 1.04)
        if m.detail:
            for side in (-.42, .42):
                w.panel(s+side, 1.3, .58, 1.85, glass("3b4346"), 1.1)
            w.panel(s, 3.55, 1.75, 1.1, room_window(PANE, *w.pt(s, 3)), 1.04)
    if m.detail:
        for side in (-1, 1):
            m.column(*w.xy(c+side*1.28, 1.25), .9, .36, 4.4, GRANITE, 10, upper=.3, cap=False)
            w.box(c+side*1.28, 5.3, .85, .7, .45, CARVED, 1.25)
        for i, h in ((-1, .75), (0, 1), (1, .75)):
            s = c+i*4.5
            m.tri(w.pt(s-.75, 7.4, 1.5), w.pt(s+.75, 7.4, 1.5), w.pt(s, 7.4+h, 1.5), CARVED)
        for side in (-1, 1):
            m.beam(w.pt(c+side*4, 7.4, 1.5), w.pt(c+side*4, 9.9, 5), .07, "d8d8d2", 5)


def greenwich_door(m, w, s, width):
    """Granite porch with a paired opening on the lower street."""
    w.box(s, 2.7, width+.5, 1.35, .75, GRANITE, .72)
    w.box(s, 3.45, width+.9, 1.6, .3, LEDGE, .85)
    w.panel(s, -.6, width-.3, 3.3, IRON, 1)
    for x in (-width/2, 0, width/2):
        w.box(s+x, LOW, .75, 1.3, 2.7-LOW, GRANITE, .7, top=False)
    if m.detail:
        for x in (-width/4, width/4):
            w.panel(s+x, -.4, width/2-1.2, 2.7, glass("38454b"), 1.06)
        for i in range(3):
            w.box(s, LOW, width+.4, 1.9-.3*i, 1+.17*i, WATER, 1)


def dormers(m, a, b, count, low, rise, back, wide=1.35):
    """Copper dormers standing in a steep mansard."""
    w = m.wall(a, b)
    for i in range(count):
        s = w.length*(i+.5)/count
        w.box(s, low+.25, wide+.4, back, rise*.72, TRIM, -back/2+.12, top=COPPER)
        w.panel(s, low+.55, wide, rise*.5, room_window(PANE, *w.pt(s, low)), .19)
        if m.detail:
            w.panel(s, low+.55, .12, rise*.5, IRON, .25)
            z = low+.25+rise*.72
            p, q, r = w.pt(s-wide/2-.2, z, .13), w.pt(s+wide/2+.2, z, .13), w.pt(s, z+.45, .13)
            t = w.pt(s, z+.45, -back)
            m.tri(p, q, r, TRIM)
            m.quad(q, w.pt(s+wide/2+.2, z, -back), t, r, COPPER)
            m.quad(w.pt(s-wide/2-.2, z, -back), p, r, t, COPPER)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .45, IRON, 12, cap="33363a")
    m.column(x, y, z+.45, r*.3, .12, DUCT, 8)
    if m.detail:
        for a in (0, 1.05, 2.1):
            m.box(x, y, z+.47, r*1.8, .16, .04, DUCT, a, bottom=False)


def tower(m):
    # Four added storeys on the north spine. The stem looks down the court.
    ring = [(-13.9, 10.9), (-4.25, 7.8), (-4.89, 6.78), (-7.1, -2.0), (3.0, -5.05), (5.95, 4.3),
            (11.1, 2.8), (15.1, 16.9), (1.44, 21.1), (.88, 19.4), (-4.7, 21.1),
            (-5.6, 18.2), (-10.6, 19.7), (-12.6, 16.2)]
    m.prism(ring, 71, 92.9, BUFF, cap=False)
    lip = inset(ring, -.45)
    m.prism(lip, 92.6, 93.3, LEDGE, bottom=True)
    top = inset(ring, 1.05)
    m.prism(inset(ring, .1), 93.3, 98, COPPER, cap="a3a6a4", roof=top)
    walls = m.walls(ring)
    plan = {0: 3, 2: 3, 3: 3, 4: 3, 5: 2, 6: 4, 7: 4, 11: 1, 13: 2}
    for i, n in plan.items():
        w = walls[i]
        for z in (76.7, 81.9, 87.6):
            for j in range(n):
                sash(m, w, w.length*(j+.5)/n, z, 1.55, 2.5, .1)
                if m.detail:
                    w.panel(w.length*(j+.5)/n, z-.25, 1.9, .22, LEDGE, .14)
        w.box(w.length/2, 86.1, w.length+.3, .4, .5, LEDGE, .1)
        if m.detail:
            for s in (.35, w.length-.35):
                w.box(s, 76.2, .7, .3, 16.4, TRIM, .1)
    slope = m.walls(inset(ring, .1))
    for i, n in ((2, 2), (3, 2), (4, 2), (6, 3), (0, 2), (13, 1)):
        w = slope[i]
        dormers(m, w.a, w.b, n, 93.3, 4, 1.1)
    # Octagonal tank house and flat rooftop plant.
    x, y = 9.85, 15.25
    m.column(x, y, 93.6, 2.55, 8.7, metal("a1a6a3"), 8, cap=False, phase=.39)
    m.column(x, y, 102.3, 2.8, 1.2, "7f8785", 8, upper=0, cap=False, phase=.39)
    m.box(3.6, 17.2, 98, 4.6, 3.3, 1.5, DUCT, -.29, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(1.9+i*.86, 17.7-i*.25, 99.5, .3, 2.9, .12, IRON, -.29, bottom=False)
        m.edge(top, 98.05, .1, SEAM, 4)


def build(m):
    skin = inset(MAIN, lambda i: 1.55 if i in (12, 14, 16) else 1.4 if i == 18 else 1.2 if i == 0 else
                 1.0 if i in (13, 15) else .12)
    m.prism(skin, LOW, 72.55, PLAIN, cap="b9b4a8")
    walls = m.walls(skin)
    street(m, walls[12], 3, 2.1, pavilion=True)
    street(m, walls[14], 7, .55)
    street(m, walls[16], 3, 1.95, pavilion=True)
    street(m, walls[18], 14, 1.15, west=True)
    portal(m, walls[12])
    portal(m, walls[16])

    # Central stoop, set within the granite order.
    w = walls[14]
    c = w.length/2
    for side in (-1, 1):
        w.box(c+side*1.45, LOW, .45, 2.6, 3.2, WATER, 1.4)
    if m.detail:
        for i in range(5):
            w.box(c, LOW, 2.5, 2.4-i*.35, 2.05+i*.2, WATER, 1.2-i*.17)
    w.panel(c, 1.45, 1.75, 2.8, brass("a98549"), .5)

    w = walls[18]
    greenwich_door(m, w, 5.4, 6)
    greenwich_door(m, w, w.length-4.7, 6)
    w.panel(11.8, -.8, 2.1, 3.2, IRON, 1)
    for i in range(4, 11):
        s = 1.15+(i+.5)*(w.length-2.3)/14
        w.panel(s, .1, 1.6, 1.6, PLAIN, .97)

    # South returns stand clear above 1 Broadway.
    for i in (0, 11):
        w = walls[i]
        for z, h, out in ((56.9, .6, .55), (61.1, .6, .55), (71.1, 1.5, .8)):
            w.box(w.length/2, z, w.length, out, h, LEDGE, out/2)
        court(m, w, 54.5, 72, [58.05, 62, 65.95], 3.2, LEDGE)
        s = 1.2 if i == 0 else w.length-1.2
        w.box(s, 57.5, 2.1, .5, 13.6, WHITE, .2, top=False)
    for w, s in ((walls[18], walls[18].length-2.75), (walls[0], 4)):
        w.box(s, 61.95, 2.2, 1.1, 7.2, IRON, .5)
        for z in (62.5, 66.1):
            w.panel(s, z, 1.9, 2.5, room_window(PANE, *w.pt(s, z)), 1.12)
            if m.detail:
                w.panel(s, z, .1, 2.5, IRON, 1.18)

    # Light court. Ledges follow the same storey lines as the streets.
    levels = [5.4, 9.4, 13.3]+FLOORS+[58.05, 62, 65.95]
    for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
        court(m, walls[i], 4.8, 71.5, levels)
        if i in (1, 2, 5, 9, 10):
            walls[i].panel(walls[i].length/2, 71.6, walls[i].length, .75, LEDGE, .12)
    # The plain north wall shows above the low part of the Cunard Building.
    north = walls[17]
    court(m, m.wall(north.xy(north.length-26), north.xy(north.length-1.5)), 32.5, 71.5, levels, 4.1)
    # Fire stairs bridge out from the two inner walls.
    for ring, top in (([(-16.2, -14.2), (-13.71, -14.15), (-11.58, -7.14), (-13.95, -6.9)], 69.5),
                      ([(-2.7, -18.6), (-1, -19.4), (3.25, -12.3), (.8, -11.6)], 70.5)):
        m.prism(ring, LOW, top, WELL, cap="8a7666")
        if m.detail:
            face = max(m.walls(ring), key=lambda q: q.length*(q.cs < 0 if ring[0][0] > -5 else q.cs > 0))
            for z in levels:
                face.panel(face.length/2, z, face.length-.8, 2.7, "80796d", .08)

    # Greenwich wing. Copper mansard on the street faces, white roof inside.
    west = [(-34.75, -16.45), (-18.75, -21.4), (-13.9, -6.6), (-9.5, 7.95), (-4.95, 6.6), (-4.4, 7.75),
            (-14.05, 10.8), (-12.7, 16.3), (-10.7, 19.8), (-9.6, 25.35), (-19.45, 28.4)]
    roof = inset(west, lambda i: 1.35 if i in (0, 10) else .05)
    m.prism(west, 72.5, 76, COPPER, cap="ddd9ce", roof=roof)
    dormers(m, west[10], west[0], 14, 72.55, 3.2, 1.25)
    dormers(m, west[0], west[1], 5, 72.55, 3.2, 1.25)
    for i in (1, 2):
        court(m, m.walls(west)[i], 72.4, 76, [72.6])
    if m.detail:
        m.edge(roof, 76.02, .13, SEAM, 4)

    # Broadway wing. Buff brick recessed behind the main cornice.
    east = [(-4.95, -25.2), (13.2, -31.75), (19.55, -20.3), (18.1, -19.85), (28.95, -.15), (30.4, -.55),
            (36.1, 9.5), (35.6, 11.6), (23.3, 15.35), (22.5, 11.6), (14.6, 13.7), (11, 1.75), (9.3, -3.3), (6.1, -8)]
    m.prism(east, 72.5, 76.2, BUFF, cap="bdbab2")
    for i, w in enumerate(m.walls(east)):
        n = {0: 6, 1: 3, 3: 7, 5: 3, 12: 2, 13: 5}.get(i, 0)
        for j in range(n):
            s = w.length*(j+.5)/n
            sash(m, w, s, 73.15, 1.75, 2.05, .1)
        if i < 7:
            w.box(w.length/2, 75.75, w.length+.3, .5, .5, LEDGE, .05)
    m.prism([(-3.9, -24.7), (12.8, -30.7), (18.4, -20.8), (17.2, -19.9), (20.9, -13.2), (5.1, -10.6)], 76.2, 76.32, "6c6d6d")
    for x, y, a, b, h in ((23.6, 5, 2.2, 3, 1.5), (9.5, -19.3, 2.6, 1.8, .9), (12.8, -5.3, 1.3, 4.6, .8)):
        m.box(x, y, 76.2, a, b, h, TRIM, -.52 if y < 0 else -.29, top="8e9190", bottom=False)

    # Exposed air plant on the Greenwich wing, up to the surveyed crest.
    m.box(-20.9, -.6, 76, 4.6, 5.4, 4.2, DUCT, -.29, top=IRON, bottom=False)
    for d in (-1.2, 1.2):
        fan(m, -20.9+d*.29, -.6+d, 80.2, 1.05)
    m.box(-18.4, 6.8, 76, 3.6, 7.2, 2.7, DUCT, -.29, bottom=False)
    if m.detail:
        for d in (-2.4, 0, 2.4):
            m.box(-18.4+d*.29, 6.8+d, 78.7, 2.6, 1.3, .8, metal("85898a"), -.29, bottom=False)
        for q in rectangle(-20.5, .9, 6, 9.6, -.29):
            m.box(*q, 76, .22, .22, 4.7, IRON, bottom=False)
        m.edge(rectangle(-20.5, .9, 6, 9.6, -.29), 80.65, .11, IRON, 4)
    tower(m)
