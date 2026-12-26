"""Basílica de Nuestra Señora de Guadalupe de Monterrey · Monterrey, Nuevo León. Terrain study for city integration."""
from art import ashlar, glass, metal, warm


PLACE = dict(
    name='Basílica de Nuestra Señora de Guadalupe de Monterrey',
    at=[-100.31461903, 25.6576726],
    angle=-148,
    group='building',
    view=[-0.39, -3.51, 8.31, 19.42, 58, 175],
    detail=58,
    replace=[[[-22.71, -20.69], [-19.11, -23.7], [16.19, -23.7], [21.5, -19.8], [21.5, 22.57],
      [-21.8, 22.57], [-22.71, 19.47]]],
)


# The center grade is about 550.4 m. The lower front approach is nearly
# four metres below the highest part of the rising ground at the back.
FOUNDATION = -2.88
ENTRY = (-23.81, -21.43, 5.88)
WEST = (22.26, -21.43, 4.19)
SOUTH = (22.26, 25.27, 7.24)
EAST = (-23.81, 25.27, 8.81)
# The main diagonal projects over the two lower roof faces. A long wedge
# of glass, braced by white diagonal bars, separates the two roof systems.
APEX = (12.49, -9.71, 31.65)
LOWER = (13.64, -7.97, 25.75)
RIB = metal("bdc0bb")
SHEET = metal("969a9f")
LIGHTER = metal("acafb1")
SHADOW = metal("717577")
POST = "e2ddce"
EAVE = "f5efe2"
SILL = ashlar("d6d1c6")
GROUND = ashlar("aea394")
SEAM = "746e66"
INK = "3b4147"
FRAME = metal("898580")
DOOR = "4d403b"
GLASS = glass("3a4852")
LIT = warm("ba8851")
TINT = warm("84724f")


def mix(a, b, t):
    return tuple(u+(v-u)*t for u, v in zip(a, b))


def lift(pt, dz):
    return pt[0], pt[1], pt[2]+dz


def roof(m, a, b, c, tint):
    """Corrugations run perpendicular to each eave, cut short at the hips."""
    m.tri(a, b, c, tint)
    dx, dy = b[0]-a[0], b[1]-a[1]
    t = ((c[0]-a[0])*dx+(c[1]-a[1])*dy)/(dx*dx+dy*dy)
    count = 41 if m.detail else 10
    for j in range(1, count):
        u = j/count
        if u<t:
            end = mix(a, c, u/t)
        else:
            end = mix(b, c, (1-u)/(1-t))
        start = mix(a, b, u)
        # Broad, constant-width seams hold their rhythm at middle zooms.
        # The front and back halves have unequal roof pitches.
        r = .0027 if m.detail else .0047
        high = mix(start, end, .968)
        d = (dx*r, dy*r, (b[2]-a[2])*r)

        def offset(p, sign, z):
            return p[0]+sign*d[0], p[1]+sign*d[1], p[2]+z+sign*d[2]

        m.quad(offset(start, -1, .052), offset(start, 1, .052),
               offset(high, 1, .052), offset(high, -1, .052), RIB)
        if m.detail and j%4==1:
            m.quad(offset(start, 1, .018), offset(start, 1, .059),
                   offset(high, 1, .059), offset(high, 1, .018), SHADOW)
    m.quad(lift(a, -.58), lift(b, -.58), b, a, EAVE)
    m.beam(a, b, .129, POST, 4)


def skylight(m, start):
    """Run a triangular clerestory along the break in the roof."""
    m.tri(start, LOWER, APEX, GLASS)
    count = 13 if m.detail else 8
    for i in range(count):
        a, b = i/count, (i+1)/count
        low = mix(start, LOWER, a)
        high = mix(start, APEX, b)
        if i:
            m.beam(low, mix(start, APEX, a), .113, POST, 4)
        m.beam(low, high, .14, EAVE, 4)
        if m.detail:
            # The opaque beams terminate at the metal roof, leaving a dark
            # safety-glass strip and narrow, intermittently lit panes.
            dx = .058 if start==SOUTH else 0
            dy = -.058 if start==ENTRY else 0

            def pane(u, v):
                x, y, z = mix(mix(start, LOWER, u), mix(start, APEX, u), v)
                return x+dx, y+dy, z+.012

            for t in (.34, .67):
                m.beam(pane(a, t), pane(b, t), .034, SHADOW, 4)
            if i in (3, 7, 10, 11):
                m.quad(pane(a+.009, .1), pane(b-.009, .1),
                       pane(b-.009, .6), pane(a+.009, .6), TINT)
    m.beam(start, LOWER, .195, POST, 5)
    m.beam(start, APEX, .44, EAVE, 4)
    if m.detail:
        m.beam(lift(start, -.42), lift(APEX, -.42), .17, SILL, 4)


def opening(w, s, z, width, high, index):
    """Recessed glazing and paired bronze grilles under a deep fascia."""
    m = w.model
    h = min(3.12, high-z-1.02)
    if h<1.7:
        return
    w.panel(s, z, width, h, INK, .056)
    is_entry = index%3==1
    w.panel(s, z+.11, width-.35, h-.24, GLASS if is_entry else DOOR, .105)
    w.box(s, z+h, width+.29, .44, .19, POST, .14)
    if m.detail:
        for i in range(1, 4):
            w.panel(s+width*(i-2)*.243, z, .062, h, FRAME, .148)
        for side in (-1, 1):
            u = s+side*(width/2+.23)
            w.box(u, z-.09, .44, .53, h+.34, POST, .11)
        if not is_entry:
            for j in range(4):
                u = s+(j-1.5)*.232*width
                for sign in (-1, 1):
                    m.beam(w.pt(u+sign*.094*width, z+.19, .18),
                           w.pt(u-sign*.094*width, z+h-.25, .18), .037, SEAM, 4)
    if is_entry:
        w.panel(s, z+h-.71, width-.59, .44, LIT, .121)
        m.light(*w.pt(s, z+2.2, 1.14), 7.71, "ffd897")


def perimeter(m):
    # A chamfer set back from the projecting roof creates the glazed entry.
    corner1 = mix(ENTRY, WEST, .226)
    corner2 = mix(ENTRY, EAST, .223)
    walls = [(corner1, WEST, -.79, -.38, 6),
             (WEST, SOUTH, -.38, 2.11, 7),
             (SOUTH, EAST, 2.11, 2.23, 7),
             (EAST, corner2, 2.23, -.79, 6)]
    for i, (a, b, za, zb, bays) in enumerate(walls):
        w = m.wall(a[:2], b[:2])
        v = w.length
        # Broad concrete bands frame the four differently inclined planes.
        for l, r, color in (((FOUNDATION, FOUNDATION), (za, zb), GROUND),
                            ((za, zb), (a[2]-.91, b[2]-.91), SILL),
                            ((a[2]-.91, b[2]-.91), (a[2]-.57, b[2]-.57), SEAM)):
            m.quad(w.pt(0, l[0]), w.pt(v, l[1]), w.pt(v, r[1]), w.pt(0, r[0]), color)
        m.beam(lift(a, -.75), lift(b, -.75), .151, POST, 4)
        for j in range(bays):
            t = (j+.5)/bays
            z = za+(zb-za)*t
            # Two landings cross the center grade. Carry their lowest step
            # above the automatic terrain-seating band of the renderer.
            if (i, j) in ((1, 1), (3, 4)):
                z = .415
            h = a[2]+(b[2]-a[2])*t
            if i in (0, 3) or (i==1 and 1<=j<=5) or (i==2 and 2<=j<=5):
                opening(w, t*v, z, .733*v/bays, h, j+i)
            if m.detail and i in (1, 3):
                # Short individual steps link the rising ground to each sill.
                for q in range(3):
                    w.box(t*v, FOUNDATION, .927*v/bays-.069*q, .44,
                          z-FOUNDATION-.142*q, GROUND, .23+.41*q, POST)
        if i in (1, 3):
            for j in (1, bays-1):
                t = j/bays
                z = za+(zb-za)*t
                h = a[2]+(b[2]-a[2])*t
                m.beam(w.pt(v*t, z-.41, 1.42), w.pt(v*t, h-.4, .13),
                       .61, POST, 4, r2=.31)
    entrance(m, corner2, corner1)


def entrance(m, a, b):
    w = m.wall(a[:2], b[:2])
    mid = w.length/2
    floor = -.79
    center = w.pt(mid, 4.58)
    w.box(mid, FOUNDATION, w.length, .43, floor-FOUNDATION, GROUND, -.21, POST)
    w.panel(mid, floor, w.length, 2.68-floor, GLASS)
    m.tri(w.pt(0, 2.68, .08), w.pt(w.length, 2.68, .08), center, GLASS)
    m.tri(a, b, ENTRY, POST)
    for i, pt in enumerate((a, b)):
        x = i*w.length
        m.quad(w.pt(x, 2.68), pt, ENTRY, center, POST)
        m.beam(w.pt(x, 2.68, .13), center, .22, EAVE, 4)
    m.beam(center, lift(ENTRY, -.64), .17, FRAME, 4)
    for j in range(-4, 5):
        s = mid+j*1.54
        high = 4.51-abs(j)*.38
        if m.detail:
            w.panel(s, floor, .093, high-floor, FRAME, .106)
        if abs(j)<3:
            w.panel(s, floor+.04, 1.38, 2.53, DOOR, .099)
            w.panel(s, floor+.26, 1.28, 2.18, GLASS if j else INK, .127)
            if m.detail:
                w.panel(s, floor+.33, .074, 2.09, FRAME, .158)
        w.panel(s, 1.92, 1.34, high-2.24, LIT if j%3!=1 else TINT, .119)
    # The lower treads stop as the terrain rises toward the eastern end.
    for k, start in enumerate((-6.31, -4.58, -2.84, -1.07, 3.18)):
        end = 7.35
        w.box(mid+(start+end)/2, FOUNDATION, end-start, .48, floor-FOUNDATION-.149*k,
              GROUND, .23+.45*k, POST)
    for u in (-4.84, 0, 4.84):
        m.light(*w.pt(mid+u, 1.62, 1.96), 8.47, "ffc77d")


def build(m):
    perimeter(m)
    roof(m, ENTRY, WEST, LOWER, SHEET)
    roof(m, WEST, SOUTH, LOWER, SHEET)
    roof(m, SOUTH, EAST, APEX, LIGHTER)
    roof(m, EAST, ENTRY, APEX, LIGHTER)
    for corner in (ENTRY, SOUTH):
        skylight(m, corner)
    m.beam(APEX, LOWER, .28, POST, 5)
    m.beam(WEST, LOWER, .27, EAVE, 4)
    m.beam(EAST, APEX, .35, POST, 4)
    m.beam(lift(APEX, -.42), APEX, .319, EAVE, 4)
    if m.detail:
        for corner in (ENTRY, WEST, SOUTH, EAST):
            m.beam(lift(corner, -.62), corner, .16, EAVE, 5)
