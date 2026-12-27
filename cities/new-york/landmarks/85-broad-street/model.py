"""85 Broad Street. A twelve-sided brown granite aggregate tower over a public arcade."""
from art import glass, window, room_window, metal, warm

PLACE = dict(name="85 Broad Street", at=[-74.01111, 40.70399], angle=0, group="building",
             view=[0, 0, 60, 17.6, 57, -112], detail=80, replace=[[-2.2, -.4, 10, 10]])

# City footprint in local metres. Four survey points within 0.3 m of a straight
# front are left out, which gives the twelve sides of the real tower.
RING = [(-22.98, -30.42), (-13.48, -30.16), (21.82, -21.42), (30.34, -17.18),
        (32.48, -10.78), (11.67, 31.07), (5.33, 33.12), (-3.19, 28.88),
        (-15.03, 26.03), (-24.53, 25.76), (-29.30, 20.78), (-28.02, -25.79)]
EAST, WEST = 4, 10     # fronts with the two lobby entrances

STONE = "a68f82"
INFILL = "8f7a6e"
TRIM = "b29c8e"
CORE = "7d695e"
DECK = "b3aba0"
RIM = "a99b8e"
PANE = "5f86a6"
GLASS = glass(PANE)
DARK = glass("26313a")
LOUVER = metal("3a3a3b")
SHED = metal("b4c6ca")
STEEL = metal("d5d8d6")

ARCH, OFFICES, FLOORS, PITCH = 7.0, 9.6, 29, 4.06
CROWN = OFFICES+FLOORS*PITCH
TOP, ROOF, PIT = 131.4, 130.8, 127.6
BAY, PIER, DEEP = 1.53, .74, .24


def inset(ring, d):
    """Move every side inward by the same distance and meet at the mitres."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for (x, y), (u, v) in ((a, p), (p, b)):
            q = ((u-x)**2+(v-y)**2)**.5
            n.append(((y-v)/q, (u-x)/q))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((p[0]+k*(n[0][0]+n[1][0]), p[1]+k*(n[0][1]+n[1][1])))
    return out


def fin(wall, s, z, w, h, depth, tint):
    """Front and two returns of a vertical pier. Its back meets the wall."""
    m, a, b = wall.model, s-w/2, s+w/2
    for (p, i), (q, j) in (((a, -depth), (a, 0)), ((a, 0), (b, 0)), ((b, 0), (b, -depth))):
        m.quad(wall.pt(p, z, i), wall.pt(q, z, j), wall.pt(q, z+h, j), wall.pt(p, z+h, i), tint)


def band(m, z, top, tint, ledge=False):
    """A shallow stone ring, open in the middle for the equipment bay."""
    back = inset(RING, 1)
    m.prism(RING, z, top, tint, cap=False)
    if ledge:
        m.cap(RING, top, tint, [back[::-1]])
    if m.detail:
        m.cap(RING[::-1], z, tint, [back])


def corners(m, z, top, depth, margins, tint):
    """Solid folded piers where two fronts meet."""
    walls, back = m.walls(RING), inset(RING, depth)
    for i, wall in enumerate(walls):
        last = walls[i-1]
        a, b = last.xy(last.length-margins[i-1]), wall.xy(margins[i])
        a2, b2 = last.xy(last.length-margins[i-1], -depth), wall.xy(margins[i], -depth)
        for p, q in ((a2, a), (a, RING[i]), (RING[i], b), (b, b2)):
            m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def tower(m):
    shell = inset(RING, DEEP)
    m.prism(shell, OFFICES, CROWN, INFILL, cap=False)
    margins = []
    for wall in m.walls(RING):
        n = int((wall.length-.3)/BAY)
        edge = (wall.length-n*BAY)/2
        margins.append(edge+PIER/2)
        for j in range(1, n):
            fin(wall, edge+j*BAY, OFFICES, PIER, CROWN-OFFICES, DEEP, STONE)
            if m.detail:   # the joint down the middle of each precast pier
                wall.panel(edge+j*BAY, OFFICES, .1, CROWN-OFFICES, INFILL, .07)
        for f in range(FLOORS):
            sill = OFFICES+f*PITCH+.62
            wall.panel(wall.length/2, sill, wall.length-2*edge, 1.95, GLASS, .05-DEEP)
            for j in range(n):
                s = edge+(j+.5)*BAY
                paint = room_window("6d8596", *wall.pt(s, sill))
                if paint.kind == window("000000").kind:
                    wall.panel(s, sill, BAY-PIER, 1.95, paint, .11-DEEP)
        # Broad louvered slots below the parapet, one for about three bays.
        k = max(1, round(n/3))
        step = (wall.length-2*edge)/k
        for j in range(1, k):
            fin(wall, edge+j*step, CROWN+.4, .85, 1.9, .9, STONE)
    corners(m, OFFICES, CROWN, DEEP, margins, STONE)
    corners(m, CROWN+.4, CROWN+2.3, .9, [v+.25 for v in margins], STONE)
    band(m, CROWN, CROWN+.4, STONE, True)
    m.prism(inset(RING, .9), CROWN+.4, CROWN+2.3, LOUVER, cap=False)
    band(m, CROWN+2.3, TOP, STONE)


def arcade(m):
    core = inset(RING, 5.2)
    m.prism(core, 0, ARCH, CORE, cap=False)
    m.cap(RING[::-1], ARCH, "ded3c2")
    m.prism(RING, ARCH, OFFICES, STONE, cap=False)
    m.prism(inset(RING, -.14), OFFICES-.5, OFFICES, TRIM, bottom=True)
    for i, wall in enumerate(m.walls(RING)):
        portal = 7.9 if i in (EAST, WEST) else 0
        half = (wall.length-portal)/2
        cuts = []
        if portal:
            n = 3
            for start in (0, half+portal):
                cuts += [(start+half*(j+.5)/n, half/n) for j in range(n)]
            cuts.append((wall.length/2, 7.9))
        else:
            n = max(1, round(wall.length/6))
            cuts = [(wall.length*(j+.5)/n, wall.length/n) for j in range(n)]
        cuts.sort()
        edge = 0
        for s, pitch in cuts+[(wall.length, 0)]:
            gap = min(4.15, pitch*.66)
            width = s-gap/2-edge
            depth = 1.5
            # Pier with its front on the property line, running back into the arcade.
            mid = edge+width/2
            fin(wall, mid, 0, width, ARCH, depth, STONE)
            if m.detail:
                wall.panel(mid, 0, width, .55, TRIM, .07)
                for z in (2.45, 4.7):
                    wall.panel(mid, z, width, .07, CORE, .07)
            edge = s+gap/2
        if portal:
            mid = wall.length/2
            for side in (-1, 1):
                wall.box(mid+side*3.1, 0, 1.7, .5, 8.75, STONE, .2)
            wall.box(mid, 6.8, 4.5, .5, 1.95, STONE, .2)
            if m.detail:
                for side in (-1, 1):
                    wall.box(mid+side*2.17, 0, .16, .6, 6.8, LOUVER, .2)
                wall.box(mid, 6.64, 4.5, .6, .16, LOUVER, .2)
    for i, wall in enumerate(m.walls(core)):
        door = i in (EAST, WEST)
        n = max(1, round(wall.length/4.2))
        step = wall.length/n
        if not m.detail:
            wall.panel(wall.length/2, .3, wall.length-1.5, 5.9, DARK, .06)
        for j in range(n if m.detail else 0):
            s = (j+.5)*step
            wall.panel(s, .3, step-1.5, 5.9, DARK, .06)
        if door:
            wall.panel(wall.length/2, .1, 4.4, 5.9, warm("e8c79a"), .14)
            if m.detail:
                wall.panel(wall.length/2, 2.75, 4.4, .3, LOUVER, .2)
                for j in range(-2, 3):
                    wall.panel(wall.length/2+j*1.1, .1, .1, 5.9, LOUVER, .2)
            m.light(*wall.pt(wall.length/2, 4.2, 2.6), 9, "ffd2a0")
        elif m.detail:
            for t in (.25, .75) if wall.length > 20 else (.5,):
                m.light(*wall.pt(wall.length*t, 6.2, 2.6), 7, "ffd2a0", True)


def rooftop(m):
    rim = inset(RING, .55)
    pit = [(20.0, -18.9), (11.1, -1.4), (-10.0, -6.6), (-8.9, -11.0), (-13.2, -12.0), (-13.3, -27.2)]
    m.cap(RING, TOP, RIM, [rim[::-1]])
    m.sides(rim[::-1], ROOF, rim[::-1], TOP, RIM)
    m.cap(rim, ROOF, DECK, [pit[::-1]])
    m.sides(pit[::-1], PIT, pit[::-1], ROOF, "9d8a7c")
    m.cap(pit, PIT, "998579")

    # Local axes along Pearl Street and across the plant.
    ux, uy, a = .9709, .2394, .2417
    def at(u, v): return (-5.1+u*ux-v*uy, 8.6+u*uy+v*ux)

    # Five pale shed roofs, each low toward Pearl Street.
    for i in range(5):
        v, w = -13+i*5.2, 5.2
        p, q, r, s = at(-12, v), at(12, v), at(12, v+w), at(-12, v+w)
        lo, hi = 132.0, 133.4
        m.quad((*p, lo), (*q, lo), (*r, hi), (*s, hi), SHED)
        m.quad((*p, ROOF), (*q, ROOF), (*q, lo), (*p, lo), metal("8d9da0"))
        m.quad((*q, ROOF), (*r, ROOF), (*r, hi), (*q, lo), metal("93a3a6"))
        m.quad((*s, ROOF), (*p, ROOF), (*p, lo), (*s, hi), metal("93a3a6"))
        m.quad((*r, ROOF), (*s, ROOF), (*s, hi), (*r, hi), metal("7e8e92"))
        def slab(u0, u1, t0, t1, tint):
            m.quad(*[(*at(u, v+w*t), lo+(hi-lo)*t+.07)
                     for u, t in ((u0, t0), (u1, t0), (u1, t1), (u0, t1))], tint)
        if i < 4:
            slab(-1.9, 1.7, .2, .78, LOUVER)
        if m.detail:
            slab(-4.6, -4.4, 0, 1, "8b9c9f")
            if i < 4:
                slab(-.2, 0, .2, .78, SHED)
                for u in (-3.3, 3.2):
                    m.column(*at(u, v+2.4), lo+.5, .28, .75, STEEL, 8)

    # Four paired-fan cooling towers in the sunken bay.
    def low(s, t): return (-13.3+s*ux-t*uy, -27.2+s*uy+t*ux)
    for i in range(4):
        s = 4.9+i*6.6
        m.box(*low(s, 4.4), PIT, 5.7, 5.9, 3.5, STEEL, a, bottom=False)
        for side in (-1, 1):
            x, y = low(s+side*1.4, 4.4)
            m.column(x, y, PIT+3.5, 1.22, .45, metal("a9afb0"), 12 if m.detail else 4,
                     cap=LOUVER, phase=a+.785)
            if m.detail:
                for turn in range(2):
                    m.box(x, y, PIT+3.97, 2.2, .2, .05, STEEL, a+.6+turn*1.571, bottom=False)
        m.box(*low(s+.6, 9.4), PIT+3.0, .5, 5.2, .5, STEEL, a, bottom=m.detail)
        if m.detail:
            m.box(*low(s+.6, 11.7), PIT, .5, .5, 3.0, STEEL, a)
    # Dark drainage and access strips, hatches and small vents around the deck.
    m.quad(*[(*low(s, t), ROOF+.06) for s, t in ((1, -2.0), (35, -2.0), (35, -.5), (1, -.5))], LOUVER)
    m.box(-22.3, -18.6, ROOF, 2.9, 7, .35, LOUVER, .02, bottom=False)
    m.box(24.7, -9.6, ROOF, 3.4, 5.4, .5, LOUVER, .46, bottom=False)
    m.box(17.6, -4.6, ROOF, 1.0, 13.5, .08, LOUVER, .56, bottom=False)
    m.box(-22, 21.4, ROOF, 1.6, 2.8, 1.2, STEEL, bottom=False)
    m.box(6.6, 22.6, ROOF, 1.5, 1.7, 1.2, STEEL, .24, bottom=False)
    if m.detail:
        for j in range(1, 14):
            m.box(*low(1+j*34/14, -1.25), ROOF+.06, .16, 1.5, .08, RIM, a, bottom=False)
        for j in range(12):
            m.box(-24.2, 4.8-j*1.2, ROOF, .65, .65, .35, LOUVER, bottom=False)
        for j in range(6):
            m.box(-22.6, -3.0-j*1.0, ROOF, .5, .6, .35, LOUVER, bottom=False)
            m.box(-24.2+j*.95, 6.3, ROOF, .6, .6, .35, LOUVER, bottom=False)
        # Window washing carriage on the southwest deck.
        m.box(-17.6, -17.5, ROOF, .5, 6.2, .4, STEEL, bottom=False)
        m.box(-17.6, -15.4, ROOF, 1.7, 1.5, .5, LOUVER, bottom=False)


def build(m):
    arcade(m)
    tower(m)
    rooftop(m)
