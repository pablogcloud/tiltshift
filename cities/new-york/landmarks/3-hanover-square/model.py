"""The former Cotton Exchange: a limestone block crowned by its old trading hall."""
from math import hypot
from art import ashlar, brass, brick, glass, metal, pavers, room_window, standing_seam, warm

PLACE = dict(name="3 Hanover Square", at=[-74.0096093, 40.7050086], angle=0,
             group="building", view=[-1, -2, 47, 18.0, 55, 22], detail=72,
             anchor=[0, 0, 97], replace=[[0, 0, 8, 8]])

# Survey outline: Hanover Square, party wall, Beaver Street, William Street.
SITE = [(-6.61, -19.73), (18.3, -12.42), (9.82, 19.67), (-20.82, 10.27)]
# Survey roof planes: the set-back attic, the open court and its raised rim.
ATTIC = [(-18.1, 9.2), (-5.8, -16.1), (9.6, -12), (12.6, -11.3), (12.2, -9.8), (10.2, -2.3),
         (6.6, -3.2), (4.2, 5.7), (7.5, 6.5), (5.5, 14.1), (10.9, 15.6), (10.4, 17.5)]
COURT = [(-4.3, -6.9), (3.1, -4.8), (.3, 5.2), (-7, 3.1)]
RIM = [(-5.5, -9.2), (3.5, -6.4), (-.2, 6.7), (-8.9, 4.1)]
PENT = [([(12.2, -9.8), (16.4, -8.7), (17.3, -8.5), (15.1, -.1), (12, -.9), (10.2, -2.3)], 93.8),
        ([(10.1, 6.6), (13.1, 7.4), (10.9, 15.6), (5.5, 14.1), (7.5, 6.5)], 95.4),
        ([(6.6, -3.2), (10.2, -2.3), (12, -.9), (10.1, 6.6), (7.5, 6.5), (4.2, 5.7)], 96.7)]
TERRACE, ROOF, WELL = 85.1, 90.5, 79.5
RISE = TERRACE/22               # average storey from the survey height
MEZZ, BASE = 7.5, 17.0          # shops, then two tall floors
SHAFT = BASE+13*RISE            # thirteen floors of paired windows
HALL = 74.1                     # sill of the former trading hall

STONE, TRIM, SHADE = ashlar("d5cebf"), "e2dccd", "aaa292"
PIER = "d9d2c4"
FRAME, BRONZE = "4b4a49", brass("9a7a45")
PANES = ["4f6470", "465966", "5a6f7a"]
TILE, COPPER = "c4a698", standing_seam("8fb39c")
COPPER_DARK = standing_seam("7ba38d")
TAR, SOOT = pavers("8d867d"), "6b665f"


def inset(ring, d):
    """Move every edge of a convex counterclockwise ring inward by d."""
    lines = []
    for (a, b), (c, e) in zip(ring, ring[1:]+ring[:1]):
        k = hypot(c-a, e-b)
        nx, ny = -(e-b)/k, (c-a)/k
        lines.append((nx, ny, nx*a+ny*b+d))
    out = []
    for (p, q, r), (s, t, u) in zip(lines[-1:]+lines[:-1], lines):
        k = p*t-q*s
        out.append(((r*t-q*u)/k, (p*u-r*s)/k))
    return out


def pane(w, s, z, width, h, out, split=True):
    """One room: the same lit choice serves both detail levels."""
    m = w.model
    tint = PANES[int(abs(s*7+z*3)) % 3]
    if m.detail:
        w.panel(s, z-.1, width+.24, h+.2, FRAME, out)
    w.panel(s, z, width, h, room_window(tint, *w.pt(s, z)), out+.05)
    if m.detail and split:
        w.panel(s, z+h*.5, width, .09, FRAME, out+.09)


def ledge(m, ring, z, h, proud, tint):
    """A mitred course with a slim top and soffit."""
    outer = inset(ring, -proud)
    m.sides(outer, z, outer, z+h, tint)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*outer[i], z+h), (*outer[j], z+h), (*ring[j], z+h), (*ring[i], z+h), tint)
        m.quad((*ring[i], z), (*ring[j], z), (*outer[j], z), (*outer[i], z), SHADE)


def street(m, w, bays, front):
    step = w.length/bays
    mid = [(i+.5)*step for i in range(bays)]
    joints = [i*step for i in range(1, bays)]
    # Shops, an entrance and one plain window at street level.
    for i, s in enumerate(mid):
        door = front and i == 3
        if door:
            w.panel(s, 0, 4.0, 6.5, TRIM, .06)
            w.panel(s, 0, 2.7, 5.8, "3f382f", .12)
            w.panel(s, .5, 2.3, 3.5, warm("a8803f"), .18)
            w.panel(s, 4.3, 2.3, .9, BRONZE, .18)
            if m.detail:
                for k in (-1.15, 0, 1.15):
                    w.panel(s+k, .5, .1, 3.5, BRONZE, .24)
                for k in range(3):
                    w.box(s, -.2, 3.1, 1.5-.4*k, .35+.17*k, TRIM, .3)
        elif front and i == 4:
            pane(w, s, 1.6, 2.3, 4.0, .06)
        else:
            w.panel(s, 0, 3.7, 6.6, FRAME, .06)
            w.panel(s, .5, 3.3, 3.2, warm("93826a") if (i*5+bays) % 3 == 0 else glass("52646d"), .12)
            w.panel(s, 4.0, 3.5, .95, "5d5a55", .14)      # blank sign band
            if m.detail:
                w.panel(s, .5, .1, 3.2, FRAME, .18)
                for k in range(3):
                    w.panel(s, 5.35+.32*k, 3.2, .1, "77736c", .12)
        # Two tall floors between broad paired pilasters.
        for z, h in ((MEZZ+.55, 3.9), (MEZZ+5.55, 2.85)):
            pane(w, s, z, 2.35, h, .06)
            if m.detail:
                w.panel(s, z, .16, h, FRAME, .17)
                w.box(s, z-.38, 2.95, .3, .26, TRIM, .1)
    # Piers run flush with the property line; windows sit in the recess.
    for s in joints:
        w.box(s, -.6, 1.4, .3, MEZZ+.25, PIER, .15)
        w.box(s, MEZZ, 2.0, .3, BASE-MEZZ-.7, PIER, .15)
        if m.detail:
            w.panel(s, MEZZ+.4, .1, BASE-MEZZ-1.6, SHADE, .34)
    for s in (.75, w.length-.75):
        w.box(s, -.6, 1.4, .3, MEZZ+.25, PIER, .15)
        w.box(s, MEZZ, 1.4, .3, BASE-MEZZ-.7, PIER, .15)

    # The regular shaft, two sashes to a bay.
    for k in range(13):
        z = BASE+k*RISE+(.95 if k else 1.05)
        for s in mid:
            for d in (-.92, .92):
                pane(w, s+d, z, 1.3, 2.05, .06)
            if m.detail:
                w.panel(s, z-.33, 3.5, .2, TRIM, .12)
        if k == 0 and m.detail:                       # plain square panels between bays
            for s in joints:
                w.panel(s, z+.2, 1.15, 1.5, SHADE, .08)
                w.panel(s, z+.31, .93, 1.28, TRIM, .12)
    z = BASE+RISE+.35
    for s in joints:
        w.box(s, z, 1.55, .26, SHAFT-z, PIER, .13)
    for s in (.5, w.length-.5):
        w.box(s, z, 1.0, .26, SHAFT-z, PIER, .13)

    # A shadowed loggia under a strong cornice.
    h = HALL-SHAFT-.8
    for s in mid:
        w.panel(s, SHAFT+.35, 3.7, h-.35, "57534e", .05)
        for d in (-1.13, 0, 1.13):
            w.panel(s+d, SHAFT+1.3, .92, h-2.0, room_window(PANES[0], *w.pt(s+d, SHAFT)), .1)
        w.box(s, SHAFT+.35, 3.9, .7, .22, TRIM, .3)
        if m.detail:
            for d in (-.57, .57):
                m.column(*w.xy(s+d, .24), SHAFT+.57, .16, h-.57, TRIM, 7, cap=False)
            for d in range(9):
                w.panel(s-1.6+d*.4, SHAFT+.57, .16, .6, TRIM, .6)
            w.panel(s, SHAFT+1.17, 3.7, .13, TRIM, .62)
    for s in joints:
        for d in (-.4, .4):
            w.box(s+d, SHAFT+.3, .5, .42, h-.3, TRIM, .21)
    for s in (.5, w.length-.5):
        w.box(s, SHAFT+.3, .7, .42, h-.3, TRIM, .21)

    # Tall arches once lit the trading floor.
    for s in mid:
        for d in (-1.28, 1.28):
            x = s+d*step/5.2
            if m.detail:
                w.arch(x, HALL+.55, 1.95, 8.35, TRIM, .06, 10)
            w.arch(x, HALL+.7, 1.6, 8.0, glass(PANES[1]), .11, 10 if m.detail else 4)
            for j, y in enumerate((HALL+.95, HALL+3.75)):
                w.panel(x, y, 1.36, 2.05, room_window(PANES[2], *w.pt(x, y)), .16)
            for y in (HALL+3.15, HALL+5.95):
                w.panel(x, y, 1.6, .5, SHADE, .17)
            if m.detail:
                w.panel(x, HALL+.7, .09, 7.5, FRAME, .2)
    if m.detail:
        n = round(w.length/.95)
        for j in range(n):
            w.box((j+.5)*w.length/n, 83.55, .34, .5, .6, TRIM, .25)


def attic(m):
    m.sides(ATTIC, TERRACE, ATTIC, ROOF, STONE)
    m.cap(ATTIC, ROOF, TAR, [COURT])
    for (a, b), n in (((ATTIC[0], ATTIC[1]), 11), ((ATTIC[1], ATTIC[2]), 6), ((ATTIC[11], ATTIC[0]), 11)):
        w = m.wall(a, b)
        for i in range(n):
            pane(w, (i+.5)*w.length/n, TERRACE+1.1, 1.35, 2.4, .05)
        w.box(w.length/2, ROOF-.35, w.length+.3, .3, .55, TRIM)
    # Dark open court: its floor is the surveyed level of the former hall skylight.
    for a, b in zip(COURT[::-1], COURT[::-1][1:]+COURT[-1:]):
        w = m.wall(a, b)
        m.quad(w.pt(0, WELL), w.pt(w.length, WELL), w.pt(w.length, ROOF), w.pt(0, ROOF), "b9b2a5")
        n = max(3, round(w.length/2.2))
        for k in range(3):
            for i in range(n):
                pane(w, (i+.5)*w.length/n, WELL+.8+3.5*k, 1.2, 1.9, .05, False)
        w.box(w.length/2, ROOF, w.length+.3, .3, .7, "e4e1d9", -.15)
    m.cap(COURT, WELL, SOOT)

    # Copper slopes lean up to the rim around the court.
    low, high = ROOF+.12, ROOF+1.35
    eave = [(-7.6, -14.9), (11.7, -9.9), (4.6, 13.6), (-13, 8.2)]
    crest = [(-5.5, -9.2), (8.9, -5.2), (3.2, 10.6), (-8.6, 7.2)]
    def slope(a, b, c, d, tint):
        m.quad(a, b, c, d, tint)
    e = [(*p, low) for p in eave]
    c = [(*p, high) for p in crest]
    slope(e[0], e[1], c[1], c[0], COPPER)
    slope(e[3], e[0], c[0], c[3], COPPER)
    slope(e[2], e[3], c[3], c[2], COPPER_DARK)
    # The north wing falls again toward the court.
    inner = [(-8.9+.2, 4.1, ROOF+.5), (-.2, 6.7, ROOF+.5), (4.0, 7.9, ROOF+.5)]
    slope(c[3], (*inner[0][:2], ROOF+.5), inner[2], c[2], standing_seam("bccbb8"))
    m.quad((*inner[0][:2], ROOF), (*inner[2][:2], ROOF), inner[2], inner[0], SHADE)
    m.tri(c[2], inner[2], (*eave[2], low), SHADE)
    # Close the ends and the rim face of the copper roof.
    for a, b in ((crest[1], crest[0]), (crest[0], inner[0][:2])):
        m.quad((*a, ROOF), (*b, ROOF), (*b, high if b != inner[0][:2] else ROOF+.5), (*a, high), SHADE)
    m.tri((*eave[1], ROOF), (*crest[1], ROOF), (*crest[1], high), SHADE)


def penthouses(m):
    walls = [brick("c5b9a5"), brick("cbbfac"), brick("bdb09c")]
    for (ring, top), tint in zip(PENT, walls):
        m.prism(ring, TERRACE, top-.25, tint, TAR)
        for w in m.walls(ring):
            if w.length > 3:
                w.box(w.length/2, top-.3, w.length+.1, .28, .3, TRIM, -.1)
                if top < 95 or m.detail:
                    n = int(w.length//2.6)
                    for i in range(n):
                        pane(w, (i+.5)*w.length/n, ROOF+.8, 1.1, 1.6, .06, False)
    # Low southeast roof, stacks, hatches and tanks in simple blocks.
    low = [(10.1, -13.6), (17.3, -11.7), (16.4, -8.7), (12.2, -9.8), (12.6, -11.3), (9.6, -12)]
    m.prism(low, TERRACE, 87.5, STONE, pavers("b09f78"))
    m.box(14, -11, 87.5, 1.5, 1.2, .5, "e1ddd4", .28)
    for x, y in ((6.1, -10.1), (7.9, -9.6), (9.8, -9.1)):
        m.box(x, y, ROOF+.2, 1.2, 1.5, 1.6, "e1ddd4", .28)
        m.box(x, y, ROOF+1.8, .9, 1.1, .06, glass("5b6b72"), .28)
    for x, y in ((-3.9, -13), (.3, -11.4)):
        m.column(x, y, ROOF+.3, .5, 1.5, metal("a9aaa5"), 10 if m.detail else 6)
    m.box(8, 1.6, 96.4, 1.5, 2.2, .45, metal("a3a39d"), .28)
    if m.detail:
        for x, y in ((-14.6, 7.4), (-13.1, 3.7), (-10.8, -1.4)):
            m.column(x, y, ROOF, .35, .9, metal("8f908c"), 8)
        for i in range(4):
            m.box(4.9+.25*i, -3.4-1.2*i*.8, ROOF, .7, .7, .9, metal("c1c1bb"), .28)


def build(m):
    wall = inset(SITE, .3)
    m.sides(wall, -.6, wall, TERRACE, STONE)
    m.cap(wall, TERRACE, TAR, [COURT])
    street(m, m.wall(wall[0], wall[1]), 5, True)
    street(m, m.wall(wall[2], wall[3]), 6, False)
    street(m, m.wall(wall[3], wall[0]), 6, False)
    ledge(m, wall, MEZZ-.35, .45, .42, TRIM)
    ledge(m, wall, BASE-.7, .7, .75, TRIM)
    ledge(m, wall, BASE+RISE-.05, .4, .55, TRIM)
    ledge(m, wall, SHAFT-.05, .4, .5, TRIM)
    ledge(m, wall, HALL-.8, .75, .8, TRIM)
    ledge(m, wall, 84.1, .45, .8, TRIM)
    # Projecting clay tiles make the pink line at the top of the street walls.
    m.sides(inset(wall, -.95), 84.55, inset(wall, -.25), 85.5, TILE)
    m.sides(inset(wall, -.25), 85.5, inset(wall, .35), 85.6, TRIM)
    m.sides(inset(wall, .35)[::-1], TERRACE, inset(wall, .35)[::-1], 85.6, SHADE)
    attic(m)
    penthouses(m)
