"""65 Broadway, the 1917 American Express tower: an H of slender wings,
two open light courts, and an arched bridge high above each street.
Local +x faces Broadway, +y runs north toward Rector Street."""
from math import cos, sin, pi
from art import ashlar, brick, circle, glass, metal, room_window, window

PLACE = dict(name="65 Broadway", at=[-74.0126562, 40.7073325], angle=-31.35,
             group="tower", detail=85, replace=[[-.5, .7, 6, 6]],
             anchor=[24, 0, 91], view=[-30, 0, 66, 18.5, 46, 121])

# Surveyed footprint and light courts. The Trinity Place front is slightly skewed.
SITE = [(32.42, -12.37), (32.51, 12.54), (-33.56, 11.77), (-32.28, -12.11)]
EAST = [(32.45, -3.13), (14.45, -3.13), (14.45, 4), (32.48, 4)]
WEST = [(-33.15, 4.16), (-16.2, 4.16), (-16.2, -2.96), (-32.77, -2.96)]
PLAN = SITE[:1] + EAST + SITE[1:3] + WEST + SITE[3:]

COURT, ROOF = 19.9, 89.0        # Broadway court floor and wing roofs, surveyed
DOCK = 16.2                     # Trinity Place court floor, estimated
RISE, ROWS = 3.78, 15           # floors 4 to 18
ATTIC = COURT + RISE*ROWS       # 76.6, underside of floor 19
LOGGIA = 80.45                  # two-story colonnade
BEAM = 87.35

BRICK = brick("dad3c6")
TERRA = ashlar("ded4c1")
GRANITE = ashlar("d2cdc2")
TRIM = "e3dbca"
REVEAL = "c6bca9"
SHADE = "5b5852"
PANE = "4b5b67"
SASH = metal("4d4a46")
BRONZE = metal("38342f")
DECK = "8f8d87"
STEEL = metal("a9adac")


def sash(w, s, z, width, h, pair=False, ledge=True):
    """A flat aluminum window under a dark transom, with a projecting sill."""
    if w.model.detail:
        w.panel(s, z-.05, width+.18, h+.12, SASH, .04)
    w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), .075)
    if w.model.detail:
        w.panel(s, z+h-.36, width, .3, SHADE, .1)
        if pair:
            w.panel(s, z, .2, h, SASH, .12)
        if ledge:
            w.box(s, z-.23, width+.3, .3, .16, TRIM, .06)


def trio(w, a, b, z, h, k=1, ledge=True):
    """One wing: single, paired and single windows, centred between piers."""
    mid, q = (a+b)/2, (b-a)/9*k
    for d, width in ((-2.42, 1.35), (0, 2.05), (2.42, 1.35)):
        sash(w, mid+d*q, z, width*q, h, d == 0, ledge)


def band(w, a, b, z, h, out, tint=TERRA):
    w.box((a+b)/2, z, b-a, out*2, h, tint)


def fluted(m, x, y, z, r, h, n=12):
    """A plain Corinthian column. The capital is a simple flared bell."""
    big = m.detail
    m.column(x, y, z, r, h-2.1*r, TRIM, n if big else 6, upper=r*.87, cap=False)
    m.column(x, y, z+h-2.1*r, r*.87, 1.65*r, REVEAL if big else TRIM, 8 if big else 6,
             upper=r*1.35, cap=False)
    m.box(x, y, z+h-.45*r, r*2.7, r*2.7, .45*r, TRIM, bottom=False)


def wing(w, a, b, low):
    """Brick shaft between edge pilasters, then a terra-cotta crown."""
    m = w.model
    z0 = DOCK if low else COURT
    if low:
        trio(w, a, b, DOCK+1, 2.2)
    for i in range(ROWS):
        trio(w, a, b, COURT+RISE*i+.95, 2.2, ledge=True)
    w.panel((a+b)/2, ATTIC, b-a, ROOF-ATTIC, TERRA, .02)
    for s in (a+.6, b-.6):
        w.box(s, z0, 1.15, .36, ATTIC-z0, BRICK)
        w.box(s, ATTIC+.4, 1.25, .56, LOGGIA-ATTIC-.4, TERRA)
        w.box(s, LOGGIA+.4, 1.35, .7, BEAM-LOGGIA-.4, TERRA)
        if m.detail:
            w.panel(s, ATTIC+.95, .7, 2.3, REVEAL, .3)
            w.panel(s, LOGGIA+1.1, .75, 5.2, REVEAL, .37)
    trio(w, a, b, ATTIC+1, 2.1, .92, False)
    trio(w, a, b, LOGGIA+1.3, 1.85, .92, False)
    trio(w, a, b, LOGGIA+4.35, 1.85, .92, False)
    q = (b-a)/9*.92
    for d in (-1.38, 1.38):
        fluted(m, *w.xy((a+b)/2+d*q, .18), LOGGIA+.5, .3, BEAM-LOGGIA-.5, 8)
    band(w, a, b, ATTIC, .42, .42)


def bridge(m, w, a, b, depth):
    """A coffered barrel arch carries an open two-story screen over the court."""
    mid, r = (a+b)/2, (b-a)/2
    spring, n = LOGGIA-.52-r, 16 if m.detail else 10
    arc = [(mid-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (s, z), (t, v) in zip(arc, arc[1:]):
        m.quad(w.pt(s, z), w.pt(t, v), w.pt(t, LOGGIA+.4), w.pt(s, LOGGIA+.4), TERRA)
        m.quad(w.pt(t, v, -depth), w.pt(s, z, -depth),
               w.pt(s, LOGGIA+.4, -depth), w.pt(t, LOGGIA+.4, -depth), BRICK)
        m.quad(w.pt(s, z, -depth), w.pt(t, v, -depth), w.pt(t, v), w.pt(s, z), TERRA)
    if m.detail:
        # Raised rim and one row of plain sunk panels on the soffit.
        for (s, z), (t, v) in zip(arc, arc[1:]):
            def rim(p, q, k):
                return w.pt(mid+(p-mid)*k, spring+(q-spring)*k, .13)
            m.quad(rim(s, z, 1), rim(t, v, 1), rim(t, v, 1.11), rim(s, z, 1.11), TRIM)
        for i in range(5):
            t = pi*(i+1)/6
            def soffit(u, out):
                return w.pt(mid-(r-.05)*cos(u), spring+(r-.05)*sin(u), out)
            c = -depth/2
            m.quad(soffit(t-.17, c-.62), soffit(t+.17, c-.62),
                   soffit(t+.17, c+.62), soffit(t-.17, c+.62), REVEAL)
    w.box(mid, LOGGIA-.85, .85, .7, 1.1, TRIM)
    floor = [w.xy(a), w.xy(b), w.xy(b, -depth), w.xy(a, -depth)]
    m.cap(floor, LOGGIA+.4, DECK)
    m.prism(floor, BEAM, ROOF, TERRA, DECK, bottom=True)
    for d in (-1.18, 1.18):
        fluted(m, *w.xy(mid+d, -.3), LOGGIA+.4, .36, BEAM-LOGGIA-.4)
        m.box(*w.xy(mid+d, -depth+.35), LOGGIA+.4, .55, .55, BEAM-LOGGIA-.4,
              TERRA, w.angle, False, False)


def crown(w, cuts):
    """Continuous cornices and a parapet broken forward over the piers."""
    n = w.length
    band(w, 0, n, LOGGIA-.05, .45, .55)
    band(w, 0, n, BEAM, .38, .45)
    band(w, 0, n, ROOF-.45, .45, .78, TRIM)
    w.box(n/2, ROOF, n, .5, .95, TERRA, -.2)
    for s in cuts:
        w.box(s, ROOF, 1.55, .66, 1.12, TRIM, -.1)


def broadway(m):
    """Granite bank front: three deep arches behind giant columns."""
    front = m.wall((31.2, -12.36), (31.2, 12.52))
    street = m.wall(SITE[0], SITE[1])
    n = front.length
    bay = (n-2)/3
    foot, spring, r = 1.75, 9.35, 2.6
    for i in range(3):
        s = 1+bay*(i+.5)
        entry = i < 2
        pane = window("836e53") if i == 1 else glass("3d4649")
        front.arch(s, 1.1 if entry else foot, 2*r, spring+r-(1.1 if entry else foot),
                   BRONZE, .05, 14 if m.detail else 8)
        front.arch(s, 4.75 if entry else 2, 2*r-.3, spring+r-.15-(4.75 if entry else 2),
                   pane, .09, 14 if m.detail else 8)
        if entry:
            front.panel(s, 1.1, 3.3, 2.75, window("7a6447"), .1)
            front.box(s, 4, 3.8, .5, .5, BRONZE, .15)
        if m.detail:
            for d in (-1.25, 1.25):
                front.box(s+d, 1.1, .2, .24, spring-1.1, BRONZE, .12)
            for d in (-1.9, -.63, 0, .63, 1.9):
                front.panel(s+d, 4.6, .07, spring-4.6, BRONZE, .13)
            for z in (5.85, 7.1, 8.3):
                front.panel(s, z, 2*r-.2, .07, BRONZE, .13)
            front.box(s, spring-.12, 2*r, .26, .26, BRONZE, .13)
            for k in range(12):
                a, b = pi*k/12, pi*(k+1)/12
                for q, wide, tint, out in ((1.25, .16, BRONZE, .14), (r, .5, TRIM, .26)):
                    m.quad(front.pt(s+q*cos(a), spring+q*sin(a), out),
                           front.pt(s+(q+wide)*cos(a), spring+(q+wide)*sin(a), out),
                           front.pt(s+(q+wide)*cos(b), spring+(q+wide)*sin(b), out),
                           front.pt(s+q*cos(b), spring+q*sin(b), out), tint)
            for k in range(1, 6):
                a = pi*k/6
                m.beam(front.pt(s+1.3*cos(a), spring+1.3*sin(a), .14),
                       front.pt(s+2.5*cos(a), spring+2.5*sin(a), .14), .045, BRONZE, 4)
            for d in (-r-.35, r+.35):
                front.box(s+d, spring-.35, .75, .36, .35, TRIM, .1)
            if entry:
                for d in (-.83, 0, .83):
                    front.panel(s+d, 1.1, .1, 2.75, BRONZE, .15)
            front.box(s, spring+r-.05, .7, .6, 1.05, TRIM, .15)
        # Low steps at the two doors, a solid plinth under the north window.
        front.box(s, -1.5, 5.5, 1.3, 2.6 if entry else 3.2, GRANITE, .6)
    for s in (.95, n-.95):
        front.box(s, 1.9, 1.75, 1.25, 11.2, GRANITE, .62)
        front.box(s, -1.5, 1.95, 1.5, 3.4, "bcb5a7", .68)
        front.box(s, 11.75, 1.95, 1.4, 1.1, REVEAL if m.detail else TRIM, .66)
    for i in (1, 2):
        s = 1+bay*i
        x, y = front.xy(s, .62)
        m.box(x, y, -1.5, 1.7, 1.7, 3.4, "bcb5a7", bottom=False)
        if m.detail:
            m.column(x, y, 1.9, .84, .3, TRIM, 14)
        fluted(m, x, y, 1.9, .69, 11.2, 14)

    # Blank frieze, deep cornice and the smaller third floor.
    w = street
    n = w.length
    band(w, 0, n, 13.1, .3, .14, TRIM)
    band(w, 0, n, 14.95, .35, .5, TRIM)
    band(w, 0, n, 15.3, .32, .9, TRIM)
    if m.detail:
        for i in range(32):
            w.box(.45+(n-.9)*i/31, 14.72, .3, .8, .23, TRIM)
    for i in range(3):
        s = n*(i+.5)/3
        trio(w, s-3.9, s+3.9, 16.45, 1.85, 1, False)
    for s in (.7, n/3, 2*n/3, n-.7):
        w.box(s, 15.6, 1.25, .34, 3.85, GRANITE)
        if m.detail:
            w.panel(s, 16.3, .75, 2.2, REVEAL, .2)
    band(w, 0, n, 19.45, .45, .38, TRIM)
    # Three bare angled poles spring from the ledge above the third floor.
    for s in (5, n/2, n-5):
        m.beam(w.pt(s, 19.8, .1), w.pt(s, 25, 5), .09, STEEL, 5 if m.detail else 3)


def trinity(m):
    """Loading docks below three tall steel-gridded bays."""
    w = m.wall(SITE[2], SITE[3])
    n = w.length
    bays = [(1.5, 7.35, 4), (8.55, 15.3, 5), (16.5, n-1.55, 4)]
    rows = (5.1, 6.45, 7.75, 9.7, 11, 12.95, 14.35)
    w.panel(n/2, -2.2, n, 6, GRANITE, .06)
    band(w, 0, n, 3.8, .7, .22, TRIM)
    for a, b in ((1.2, 3.75), (4.45, 7.6), (8.4, 15.5), (16.3, n-1.1)):
        w.panel((a+b)/2, -1.4, b-a, 4.65, SHADE, .12)
        w.panel((a+b)/2, -1.4, b-a-.3, 4.4 if a > 2 else 3.3, metal("46433f"), .16)
        if m.detail and a > 2:
            for z in range(7):
                w.panel((a+b)/2, -.8+z*.55, b-a-.3, .07, SASH, .19)
    for k, (a, b, count) in enumerate(bays):
        w.panel((a+b)/2, rows[0]-.15, b-a, rows[-1]-rows[0]+.3, "8d877b", .05)
        step = (b-a-.2)/count
        for j, (z, top) in enumerate(zip(rows, rows[1:])):
            if not m.detail:
                w.panel((a+b)/2, z+.09, b-a-.3, top-z-.18, glass(PANE), .08)
            for i in range(count):
                s = a+.1+(i+.5)*step
                pane = room_window(PANE, *w.pt(s, z))
                if m.detail or pane.kind == window(PANE).kind:
                    w.panel(s, z+.09, step-.2, top-z-.18, pane, .1)
    for s in (.75, 7.95, 15.9, n-.77):
        w.box(s, 4.5, 1.15, .4, 9.35, BRICK)
        w.box(s, 13.85, 1.35, .62, .75, TRIM)
    band(w, 0, n, 14.6, .85, .3)
    band(w, 0, n, 15.45, .4, .7, TRIM)
    w.box(n/2, 15.85, n, .5, .5, TERRA, -.1)


def courts(m, walls):
    """Paired office windows on the deep inner faces, down to each court floor."""
    levels = [COURT+RISE*i+.95 for i in range(ROWS)] + [ATTIC+1, LOGGIA+1.2, LOGGIA+4.3]
    for k in (1, 2, 3, 7, 8, 9):
        w = walls[k]
        zs = levels if k < 4 else [DOCK+1]+levels
        if k in (2, 8):
            places = [w.length*.27, w.length*.73]
        else:
            # Keep the bridge and the blank corner pier next to the street clear.
            free = w.length-5.4
            places = [(5 if k in (1, 7) else .4)+free*(i+.5)/4 for i in range(4)]
        if k in (3, 9):
            places = [w.length-5-(w.length-5.4)*(i+.5)/4 for i in range(4)]
        for z in zs:
            for s in places:
                sash(w, s, z, 2.05, 2.15, True, False)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .55, STEEL, 16 if m.detail else 8, cap="35393b")
    if m.detail:
        for i in range(3):
            a = pi*i/3
            m.beam((x-r*.9*cos(a), y-r*.9*sin(a), z+.62),
                   (x+r*.9*cos(a), y+r*.9*sin(a), z+.62), .09, STEEL, 4)


def cooler(m, x, y, z, w, d, h, fans, r):
    m.box(x, y, z, w, d, h, metal("bdbcb4"), bottom=False)
    for i in range(fans):
        fan(m, x-w/2+w*(i+.5)/fans, y, z+h, r)
    if m.detail:
        for sign in (-1, 1):
            for j in range(3):
                m.box(x, y+sign*(d/2+.03), z+.4+j*.75, w-.5, .06, .4, SASH, bottom=False)


def rooftop(m):
    """Surveyed service floors, with machinery arranged by eye on top."""
    north = [(-16.2, -4.42), (-10.47, -4.42), (-10.47, 4.2), (8.24, 4.2), (10.43, 2.9),
             (10.6, -4.4), (14.45, -4.4), (14.45, 4), (28.5, 4), (28.47, 12.4), (-16.14, 11.88)]
    south = [(-10.47, -12.05), (8.8, -12.05), (8.8, -4.4), (10.6, -4.4),
             (10.43, 2.9), (8.24, 4.2), (-10.47, 4.2)]
    m.prism(north, ROOF, 94, BRICK, "aca28f")
    m.prism(south, ROOF, 92.2, BRICK, DECK)
    blocks = ([(-21.6, -12), (-10.47, -12), (-10.47, -4.45), (-21.6, -4.45)], 101.0), \
             ([(8.8, -12.05), (20.35, -12.1), (20.38, -4.43), (8.8, -4.4)], 100.8)
    for ring, top in blocks:
        m.prism(ring, ROOF, top, BRICK, "74767a")
        x, y = (ring[0][0]+ring[1][0])/2, -8.2
        if m.detail:
            for w in m.walls(ring)[1:]:
                w.box(w.length/2, top-.35, w.length, .28, .35, TRIM)
                for d in (-.24, .24):
                    w.panel(w.length*(.5+d), top-4.6, 1.8, 2.3, SASH, .06)
                    for j in range(4):
                        w.panel(w.length*(.5+d), top-4.4+j*.55, 1.6, .16, STEEL, .1)
            m.box(x, y, top, .12, 7, .06, STEEL, bottom=False)
    cooler(m, -1.5, -.6, 92.6, 14, 5, 3.6, 2, 2.1)
    cooler(m, 25, 7.8, 94.3, 6, 5.2, 2.7, 2, 1.25)
    m.column(5.9, -7.3, 92.2, 1.9, 4.6, "8a7565", 16 if m.detail else 8)
    m.column(5.9, -7.3, 96.8, 2, .9, "6f655c", 16 if m.detail else 8, upper=.1, cap=False)
    m.box(-23.8, 8, ROOF, 4, 4, 2.6, metal("8b7a69"), bottom=False)
    m.box(-13.3, -.5, 94, 2.4, 3.6, 2.2, STEEL, bottom=False)
    m.box(12.5, 0, 94, 2.2, 4, 1.5, STEEL, bottom=False)
    if m.detail:
        for x in (-8.5, 15.5):
            m.box(x, 8.6, 94, 2.3, 1.5, .8, SASH, bottom=False)
        for y in (-1.4, -.4, .6, 1.6):
            m.beam((10.9, y, 95.7), (14.1, y, 95.7), .16, STEEL, 5)
        for x in (-6, 0, 6, 12):
            m.box(x, 11.4, 94, .5, .5, .7, STEEL, bottom=False)


def build(m):
    inner = [(31.2, -12.36), (31.2, 12.52), SITE[2], SITE[3]]
    m.prism(inner, -2.2, 13.1, GRANITE, cap=False)
    m.prism(SITE, 13.1, DOCK, BRICK, DECK, bottom=True)
    m.prism(SITE[:3]+WEST+SITE[3:], DOCK, COURT, BRICK, DECK)
    m.prism(PLAN, COURT, ROOF, BRICK, DECK)
    # The third floor belongs to the granite base only on Broadway.
    east, west = m.wall(SITE[0], SITE[1]), m.wall(SITE[2], SITE[3])
    east.panel(east.length/2, 13.1, east.length, COURT-13.1, GRANITE, .025)

    e, f = 9.24, 16.37
    a, b = 7.62, 14.75
    wing(east, 0, e, False)
    wing(east, f, east.length, False)
    wing(west, 0, a, True)
    wing(west, b, west.length, True)
    bridge(m, east, e, f, 3.9)
    bridge(m, west, a, b, 3.2)
    crown(east, (.8, e-.6, f+.6, east.length-.8))
    crown(west, (.8, a-.6, b+.6, west.length-.8))
    courts(m, m.walls(PLAN))
    broadway(m)
    trinity(m)
    rooftop(m)
