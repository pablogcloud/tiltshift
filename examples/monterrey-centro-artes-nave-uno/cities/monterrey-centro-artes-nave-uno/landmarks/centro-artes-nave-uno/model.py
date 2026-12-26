"""Centro de las Artes · Nave Uno · Monterrey, Nuevo León."""
from math import cos, pi, sin
from art import ashlar, brick, glass, glow, metal, silvered, standing_seam, warm, washed


PLACE = dict(
    name='Centro de las Artes · Nave Uno',
    at=[-100.28438791, 25.67777313],
    angle=-17.6,
    group='building',
    view=[3.96, -1.12, 2.8, 19.24, 66, -116],
    detail=91,
    replace=[[[-35, -18.5], [35, -18.5], [35, -2.96], [36.38, -2.96], [36.38, 2.96], [35, 2.96],
      [35, 18.5], [-35, 18.5]]],
    lot={'ground': [[-35.9, -19.4], [35.9, -19.4], [35.9, -3.86], [37.28, -3.86], [37.28, 3.86],
                [35.9, 3.86], [35.9, 19.4], [-35.9, 19.4]],
     'surface': 'plaza'},
)


# X follows the original machinery line. The glass bay faces east.
END = 35
RIDGE = 19.51
BRICK = brick("b26448")
PIER = brick("a15239")
REVEAL = brick("974e3a")
ARCH = brick("c37451")
STONE = ashlar("778085")
SILL = "c09678"
IRON = metal("493f38")
SLATE = metal("30363a")
SHADOW = "4e342c"
COPPER = metal("ac6134")
TILE = standing_seam("db8650")
GLASS = glass("31434b")
TRANSOM = silvered("5b747d")
ENTRANCE = glass("25404b")
WARM = warm("475a62")
GLOW = "ffac44"


def sheet(m, a, b, c, d):
    # Folded edge and darker steelwork visible from the footpath.
    top = [a, b, c, d]
    under = [(x, y, z-.125) for x, y, z in top]
    m.quad(*top, TILE)
    m.quad(*reversed(under), SHADOW)
    for i in range(4):
        j = (i+1)%4
        m.quad(under[i], under[j], top[j], top[i], COPPER)


def roof(m):
    span = END+.81
    m.box(0, 0, 0, 2*END+.14, 37.15, .24, STONE, bottom=False)
    m.box(0, 0, .23, 2*END-.62, 18.3, 15.48, REVEAL, top=False, bottom=False)
    m.box(0, 0, RIDGE-.16, 2*span+.1, .28, .23, COPPER)
    for side in (-1, 1):
        x = side*span
        m.box(0, side*13.815, .23, 2*END, 9.37, 9.71, BRICK, top=False, bottom=False)
        sheet(m, (-x, 0, RIDGE), (x, 0, RIDGE),
              (x, 9.75*side, 15.61), (-x, 9.75*side, 15.61))
        sheet(m, (-x, 9.07*side, 13.42), (x, 9.07*side, 13.42),
              (x, 19.36*side, 9.82), (-x, 19.36*side, 9.82))
        m.box(0, side*19.31, 9.59, 2*span, .18, .27, IRON, top=COPPER)
        # The clerestory is continuous along both sides of the high aisle.
        m.box(0, side*9.15, 13.34, 2*END, .16, 2.51, TRANSOM)
        m.box(0, side*9.28, 15.39, 2*END+.28, .24, .29, COPPER)
        n = 32 if m.detail else 16
        for i in range(n+1):
            x = END*(2*i/n-1)
            m.box(x, side*9.264, 13.31, .14, .13, 2.39, IRON)
        if m.detail:
            m.box(0, side*9.27, 14.32, 2*END, .13, .1, IRON)
            for i in range(1, 20):
                x = END*(i/10-1)
                m.wire((x, .12*side, RIDGE), (x, 9.7*side, 15.65), .027, "e7a169")
                m.wire((x, 9.25*side, 13.4), (x, 19.32*side, 9.85), .027, "e7a169")


def segment(w, s, z, width, h, rise, tint, out, n):
    # Flattened masonry opening. Only the oak doors have half-round heads.
    r = width*.5
    w.panel(s, z, width, h-rise, tint, out)
    if n:
        center = w.pt(s, z+h-rise, out)
        def point(i):
            a = pi*i/n
            return w.pt(s+r*cos(a), z+h-rise+rise*sin(a), out)
        for i in range(n):
            w.model.tri(center, point(i), point(i+1), tint)


def sash(w, s, z, width, h, out, pair=True, color=GLASS):
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h, color, out+.1)
        if pair:
            w.panel(s, z, .18, h, IRON, out+.15)
        return
    rise = .18 if pair else .1
    segment(w, s, z-.04, width+.3, h+.31, rise, ARCH, out+.045, 6)
    segment(w, s, z, width+.1, h+.05, rise, SHADOW, out+.09, 6)
    segment(w, s, z+.065, width-.06, h-.12, rise, color, out+.14, 6)
    w.box(s, z-.115, width+.38, .29, .12, SILL, out+.12)
    w.panel(s, z+h*.53, width, .107, IRON, out+.19)
    if pair:
        w.panel(s, z+.025, .147, h-.05, IRON, out+.19)
    count = 6 if pair else 4
    for i in range(1, count):
        if pair and i==3:
            continue
        u = s+width*(i/count-.5)
        m.wire(w.pt(u, z+.05, out+.186), w.pt(u, z+h-rise, out+.186), .021, "847569")
    for i in (1, 2, 4, 5):
        a = z+h*i/6
        m.wire(w.pt(s-width*.48, a, out+.18), w.pt(s+width*.48, a, out+.18),
               .019, "867a6d")


def oak(w, s):
    m = w.model
    n = 12 if m.detail else 6
    w.arch(s, .12, 2.9, 4.1, ARCH, .06, n)
    w.arch(s, .13, 2.58, 3.86, SHADOW, .118, n)
    w.arch(s, .145, 2.32, 3.67, "92592e", .17, n)
    w.panel(s, .16, .069, 3.62, IRON, .22)
    if not m.detail:
        return
    for side in (-1, 1):
        # Timber boards mirrored at the meeting rail.
        for i in range(12):
            z = .21+i*.21
            a = max(.046, 1.11-(3.67-z)*1.53)
            m.wire(w.pt(s+side*1.1, z, .213),
                   w.pt(s+side*a, z+(1.1-a)*.77, .213), .024, "c38b56")
        w.box(s+side*.59, .65, 1.075, .089, .119, "c08648", .228)
        w.box(s+side*.13, 1, .072, .1, .31, SLATE, .24)
    w.box(s, .01, 2.8, .45, .145, STONE, .26)


def blind_arcade(w, lobby):
    # Three real brick recesses. The windows sit on the rear of the reveal.
    m = w.model
    n = 12 if m.detail else 6
    r = 2.48
    spring = 12.38
    for s in (-5.72, 0, 5.72):
        for i in range(n):
            def point(j, depth, z=None):
                a = pi*j/n
                return w.pt(s+r*cos(a), spring+r*sin(a) if z is None else z, depth)
            m.quad(point(i+1, .04), point(i, .04),
                   point(i, .04, 15.71), point(i+1, .04, 15.71), BRICK)
            m.quad(point(i, .04), point(i+1, .04),
                   point(i+1, -.31), point(i, -.31),
                   washed("cd7632") if lobby else SHADOW)
        for j in range(3):
            if s == 0 and (j == 0 or (j == 1 and lobby)):
                continue
            sash(w, s, (1.28, 5.91, 10.71)[j], 2.84, 2.05, -.31)
    for a,b in ((-9.15,-8.2),(-3.24,-2.48),(2.48,3.24),(8.2,9.15)):
        w.box((a+b)*.5, .145, b-a, .43, 15.565, BRICK, -.175, top=False)
    m.tri(w.pt(-9.15, 15.71, .04), w.pt(9.15, 15.71, .04),
          w.pt(0, RIDGE-.1, .04), BRICK)
    # Seal each rake under the projecting eave.
    for d in (-1,1):
        m.quad(w.pt(0, RIDGE-.1, .04), w.pt(9.15*d, 15.71, .04),
               w.pt(9.15*d, 15.71, -.31), w.pt(0, RIDGE-.1, -.31), BRICK)
        for j in range(3 if m.detail else 1):
            z = RIDGE-.95-j*.132
            m.beam(w.pt(0, z, .096), w.pt(8.36*d, z-3.34, .096),
                   .085-j*.009, PIER, 4)


def entry(w):
    # Tall glass vestibule inserted into the central bay.
    m = w.model
    w.box(0, .037, 5.87, 1.85, 7.04, ENTRANCE, .47)
    w.box(0, 7.02, 6.19, 2.06, .31, SLATE, .47)
    w.box(0, 4.87, 6.19, 2.04, .24, SLATE, .47)
    w.box(0, 2.94, 5.9, 1.92, .2, SLATE, .47)
    w.box(0, .01, 6.25, 2.16, .197, STONE, .6)
    for side in (-1,1):
        w.box(side*2.97, .046, .19, .24, 8.28, SLATE, 1.434)
        w.panel(side*1.1, .144, 2.1, 2.69, glow("7191a4"), 1.43)
        if m.detail:
            w.box(side*2.96, .046, .16, .17, 6.8, SLATE, .12)
            w.box(side*.075, 1.1, .045, .11, .54, "d1d4c5", 1.52)
    for x in (-2.18, -1.08, 0, 1.08, 2.18):
        w.box(x, .045, .098, .143, 4.83, SLATE, 1.455)
    if m.detail:
        for x in (-2.69, 0, 2.69):
            w.box(x, 5.09, .09, .11, 1.94, SLATE, 1.416)
    w.panel(0, 3.86, 3.92, .24, glow("6c94a6"), 1.417)
    m.light(*w.pt(0, 1.6, 2.64), 6.64, "badcf7")


def face(m, d):
    w = m.wall((d*END,0), (d*END,d))
    blind_arcade(w, d>0)
    if d>0:
        entry(w)
    else:
        oak(m.wall((d*(END-.31), 0), (d*(END-.31), d)), 0)
    for side in (-1,1):
        # The low aisles have a decorative raking return and oak doors.
        m.quad(w.pt(9.15*side, 9.92), w.pt(18.5*side, 9.92),
               w.pt(18.5*side, 10.03), w.pt(9.15*side, 13.3), BRICK)
        w.box(18.13*side, .14, .75, .26, 9.85, BRICK, .11)
        w.box(9.12*side, .14, .61, .29, 13.06, BRICK, .129)
        for k in (-1,0,1):
            u = (13.62+k*2.91)*side
            sash(w, u, 5.17, 1.51, 2.47, 0, False)
            if k:
                sash(w, u, 1.22, 1.54, 2.05, 0, False)
            else:
                oak(w, u)
        for j in range(3 if m.detail else 1):
            z = 12.16-j*.153
            m.beam(w.pt(side*9.28, z, .111), w.pt(side*18.07, z-3.077, .111),
                   .1-j*.009, PIER, 4)
        if d>0:
            # Amber uplighting follows the reveals, with a cooler glass entry.
            for u,z,r in ((5.7,1.43,9.25), (10.2,3.46,10.4), (16.3,2.1,8.68),
                          (5.57,9.77,9.12), (5.62,13.48,5.27)):
                m.light(*w.pt(side*u, z, .82), r, "ffb523")
    if d>0:
        m.light(*w.pt(0, 10.19, .63), 8.06, "ffb210")
        m.light(*w.pt(0, 14.56, .49), 6.26, "ffc422")


def side_entry(w):
    for i in (-1, 1):
        x = i*1.07
        w.arch(x, .04, 2.07, 3.88, ARCH, .056, 10)
        w.arch(x, .04, 1.88, 3.67, SLATE, .124, 10)
        for j in (-1, 1):
            w.panel(x+j*.425, .14, .756, 2.38, WARM, .17)
            if w.model.detail:
                w.box(x+j*.094, .92, .051, .1, .41, "f3daba", .218)
    w.model.light(*w.pt(0, 1.39, .67), 5.06, GLOW)


def aisles(m):
    for sign in (-1, 1):
        w = m.wall((0, 18.5*sign), (-sign, 18.5*sign))
        pitch = 2*END/15
        for i in range(16):
            s = pitch*(i-7.5)
            w.box(s, .07, .49, .42, 9.87, PIER, .09)
            if not m.detail:
                continue
            w.box(s, .04, .63, .48, .56, REVEAL, .11)
            m.beam(w.pt(s, 8.91, .25), w.pt(s, 9.68, .77), .122, IRON, 4)
            if i%3==1:
                w.box(s+.34, .14, .117, .152, 9.69, COPPER, .17)
        for i in range(-7,8):
            s = pitch*i
            if sign>0 and not i:
                side_entry(w)
            else:
                sash(w, s, 1.29, 2.94, 2.28, 0)
            sash(w, s, 6.96, 2.94, 2.29, 0,
                 color=WARM if (i-sign)%7==2 else GLASS)


def build(m):
    roof(m)
    aisles(m)
    face(m, 1)
    face(m, -1)
