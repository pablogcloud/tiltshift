"""Empire Building, 71 Broadway. Local north faces Rector Street, east faces Broadway.

z = 0 is the Broadway sidewalk. The site falls west toward Trinity Place.
"""
from math import cos, hypot, pi, sin

from art import ashlar, glass, metal, rectangle, room_window, warm

PLACE = dict(name="Empire Building", at=[-74.0125079, 40.7074960], angle=-23.336,
             group="building", detail=80, offset=.4, order=105,
             view=[2, 2, 47, 17.75, 56, 207], anchor=[0, 0, 105],
             replace=[[(-33, -4), (28, -11.5), (30, 8), (-33, 8)]])

GRANITE = ashlar("e3dccd")
PALE = "f0e9da"
SHADE = "c3b9a7"
BASE = ashlar("8f8c88")
COURT = ashlar("c4b69f")
TERRA = ashlar("ece3d0")
BRONZE = metal("4c5650")
FRAME = metal("3e4140")
STEEL = metal("b9bdbd")
PANE = "46545e"
ROOF = "c9c5bb"

# Photogrammetric city footprint, rotated onto the Rector Street wall.
SE, SW = (29.63, -13.75), (-35.90, -5.29)
NW, NE = (-36.03, 9.72), (32.33, 9.72)
LEN = hypot(NE[0]-SE[0], NE[1]-SE[1])
EX, EY = (NE[0]-SE[0])/LEN, (NE[1]-SE[1])/LEN
CUT = 2.3

# Floor levels above Broadway. Eleven equal storeys between the two dressed zones.
F = [0, .9, 6.6, 11.6, 15.7, 19.8, 24.0] + [24.0+3.9*i for i in range(1, 16)]
EAVE = 84.5
RAISED = 90.5


def south(x):
    return SE[1]+(x-SE[0])*(SW[1]-SE[1])/(SW[0]-SE[0])


def corner(q=0, kind="round", n=6):
    """Broadway to Rector: rounded shaft, angled base and attic, or notched loggia."""
    cx, cy = NE[0]+q*EY, NE[1]+q
    cx += (cy-NE[1])*EX/EY
    t = CUT+(.88*q if kind == "round" else 0)
    a, b = (cx-t*EX, cy-t*EY), (cx-t, cy)
    if kind == "angle":
        return [a, b]
    if kind == "notch":
        return [a, (a[0]+b[0]-cx, a[1]+b[1]-cy), b]
    out = []
    for i in range(n+1):
        k = i/n
        u, v, w = (1-k)**2, 2*k*(1-k)*.73, k*k
        out.append(((u*a[0]+v*cx+w*b[0])/(u+v+w), (u*a[1]+v*cy+w*b[1])/(u+v+w)))
    return out


def street(q=0, kind="round", n=6):
    """Open line along the three street fronts, counterclockwise."""
    x = SE[0]+q
    return [(x, south(x))]+corner(q, kind, n)+[(NW[0]-q, NW[1]+q), (SW[0]-q, SW[1])]


def ring(q=0, kind="round", n=6):
    """Closed plan with the two light courts on the south lot line."""
    pts = street(q, kind, n)
    for a, b, y in ((-25.2, -20.6, -4.3), (5.7, 15.6, -9.0)):
        pts += [(a, south(a)), (a, y), (b, y), (b, south(b))]
    return pts


def band(m, z, h, q, tint, kind="round", n=6, back=0, inner=False):
    a, b = street(back, kind, n), street(q, kind, n)
    for i in range(len(b)-1):
        p, r, s, t = b[i], b[i+1], a[i+1], a[i]
        m.quad((*p, z), (*r, z), (*r, z+h), (*p, z+h), tint)
        m.quad((*p, z+h), (*r, z+h), (*s, z+h), (*t, z+h), tint)
        if inner:
            m.quad((*s, z), (*t, z), (*t, z+h), (*s, z+h), tint)
        else:
            m.quad((*t, z), (*s, z), (*r, z), (*p, z), tint)


def win(m, w, s, z, wide, high, trim=True, arch=False, tint=None):
    """One sash. The same rooms light in both versions."""
    tint = tint or room_window(PANE, *w.pt(s, z))
    if m.detail and trim:
        w.panel(s, z-.16, wide+.42, high+.42, SHADE, .035)
        w.box(s, z-.3, wide+.6, .34, .16, PALE, .1)
    if arch:
        w.arch(s, z, wide, high, tint, .075, 6 if m.detail else 3)
    else:
        w.panel(s, z, wide, high, tint, .075)
    if m.detail:
        w.panel(s, z+high*.5, wide, .1, FRAME, .1)


def balcony(m, w, s, z, wide):
    w.box(s, z-.28, wide, 1.7, .28, PALE)
    if not m.detail:
        w.box(s, z, wide, .14, .85, SHADE, .74)
        return
    w.box(s, z+.72, wide, .2, .15, PALE, .74)
    n = max(3, round(wide/.5))
    for i in range(n):
        w.panel(s-wide/2+wide*(i+.5)/n, z, .2, .72, PALE, .76)
    for k in (-1, 1):
        w.box(s+k*(wide/2-.3), z-.95, .3, .9, .67, SHADE, .3)


def hood(m, w, s, z, wide, peak=True):
    w.box(s, z, wide, .9, .2, PALE, .1)
    if peak:
        a, b, c = w.pt(s-wide/2, z+.2, .5), w.pt(s+wide/2, z+.2, .5), w.pt(s, z+.85, .5)
        x, y, o = w.pt(s-wide/2, z+.2), w.pt(s+wide/2, z+.2), w.pt(s, z+.85)
        m.tri(a, b, c, PALE)
        m.quad(b, y, o, c, PALE)
        m.quad(c, o, x, a, PALE)


def shaft(m, w, single, narrow, pair, stacks, skip=()):
    """Floors 5 to 17: one arched transition floor, then the regular shaft."""
    for f in range(5, 18):
        z, top = F[f], F[f+1]
        low, high = z+.95, top-z-1.65
        arch = f == 5
        for s in single:
            win(m, w, s, low, 1.45, high, arch=arch)
        for s in narrow:
            win(m, w, s, low, .72, high, arch=arch or f in (9, 13))
        for s in pair:
            for k in (-.8, .8):
                win(m, w, s+k, low, 1.22, high, arch=arch)
        if f in (7, 11, 15):
            for s, wide in stacks:
                balcony(m, w, s, z+.55, wide)
                if m.detail:
                    hood(m, w, s, top-.35, wide)


def loggia(m, w, s, wide=3.1):
    """Two dark metal storeys between fluted granite columns."""
    z, top = F[18]+.5, F[20]-.9
    w.panel(s, z, wide, top-z, FRAME, .05)
    for k in (-1, 1):
        for low, high in ((z+.3, 2.3), (z+3.65, 2.3)):
            w.panel(s+k*wide*.235, low, wide*.4, high,
                    room_window(PANE, *w.pt(s+k*wide*.235, low)), .09)
    if m.detail:
        w.panel(s, z+2.75, wide-.3, .72, BRONZE, .09)
        for k in (-1, 1):
            x, y = w.xy(s+k*(wide/2+.3), .26)
            m.column(x, y, z, .27, top-z-.35, PALE, 8, .23, cap=False)
            m.box(x, y, top-.35, .72, .6, .35, PALE, w.angle)
        w.box(s, z-.1, wide, .3, .72, PALE, .3)


def crown_windows(m, w, single, narrow, pair):
    for f in (18, 19, 20):
        z = F[f]+(.8 if f < 20 else .95)
        high = 2.1 if f < 20 else 1.75
        for s in single:
            win(m, w, s, z, 1.35, high)
        for s in narrow:
            win(m, w, s, z, .7, high)
        if f == 20:
            for s in pair:
                for k in (-.8, .8):
                    win(m, w, s+k, z, 1.05, high)


def grade(s):
    """Map sidewalk along Rector Street, relative to Broadway."""
    return -1.72*s/68


def rector(m):
    w = m.wall((NE[0]-CUT, NE[1]), NW)
    k = 1.038
    left = [3.1*k, 5.6*k, 9.6*k, 13.45*k]
    arches = [(16.7+4.7*i)*k for i in range(7)]
    right = [w.length-2.5-v for v in (13.45*k-1.2, 9.6*k-1.2, 5.6*k-1.2, 3.1*k-1.2)]
    single, narrow = [left[0], right[3]], [left[1], left[3], right[0], right[2]]
    wide = [left[2], right[1]]
    shaft(m, w, single, narrow, wide+arches,
          [(wide[0], 3.6), (arches[3], 3.6), (wide[1], 3.6)])
    crown_windows(m, w, single, narrow, wide+arches)
    for s in wide+arches:
        loggia(m, w, s)
    for s in single:
        win(m, w, s, 1.7, 1.7, 4.2)
        for z in (7.3, 12.2, 16.4):
            win(m, w, s, z, 1.5, 3.4 if z < 8 else 2.6)
        balcony(m, w, s, 12.0, 2.7)
        hood(m, w, s, 15.0, 2.6)
    for s in narrow:
        win(m, w, s, 1.7, .85, 4.2)
        for z in (7.3, 12.2, 16.4):
            win(m, w, s, z, .75, 3.4 if z < 8 else 2.4)
    for s in wide:
        for z, high in ((1.4, 4.5), (7.3, 3.4), (12.2, 2.6), (16.4, 2.5)):
            win(m, w, s, z, 1.35, high)
            for j in (-1.25, 1.25):
                win(m, w, s+j, z, .6, high, False)
            if m.detail and z in (1.4, 12.2):
                for j in (-.83, .83):
                    m.column(*w.xy(s+j, .22), z-.2, .2, high+.3, PALE, 8, cap=False)
        balcony(m, w, s, 12.0, 4.5)
        hood(m, w, s, 15.0, 4.3)
    for s in arches:
        for z, high in ((1.7, 4.2), (7.3, 3.4)):
            for j in (-.8, .8):
                win(m, w, s+j, z, 1.25, high)
        if m.detail:
            w.arch(s, 12.0, 3.9, 7.3, PALE, .04, 12)
            w.box(s, 18.6, .5, .5, .9, PALE, .1)
        w.arch(s, 12.0, 3.1, 6.7, FRAME, .07, 10 if m.detail else 5)
        for j in (-.72, .72):
            w.panel(s+j, 12.4, 1.2, 2.5, room_window(PANE, *w.pt(s+j, 12.4)), .11)
        w.arch(s, 15.75, 2.7, 2.72, room_window(PANE, *w.pt(s, 15.75)), .11,
               8 if m.detail else 4)
        if m.detail:
            w.panel(s, 15.75, .12, 2.7, FRAME, .14)
    # A continuous balcony carries the seven-bay arcade.
    mid = (arches[0]+arches[-1])/2
    balcony(m, w, mid, 12.0, arches[-1]-arches[0]+4.1)
    # Shopfronts deepen as the sidewalk drops to the west.
    for s in arches[2:]+[right[1], right[3]]:
        low = grade(s)+.12
        w.panel(s, low, 3.2, .72-low, warm("5d5f58") if round(s) % 3 == 0
                else glass("48545a"), .25)


def broadway(m):
    a = corner()[0]
    w = m.wall(SE, a)
    c = 10.9
    single, narrow = [c-7.9, c+7.9], [c-4.95, c+4.95]
    inner = [c-2.4, c, c+2.4]
    shaft(m, w, single+inner, narrow, [], [(c, 2.5)])
    crown_windows(m, w, single, narrow, [])
    for s in inner:
        loggia(m, w, s, 1.9)
        win(m, w, s, F[20]+.95, 1.15, 1.75)
    for s in single:
        win(m, w, s, 1.5, 1.6, 4.3)
        for z, high in ((7.3, 3.4), (12.2, 2.6), (16.4, 2.6)):
            win(m, w, s, z, 1.45, high)
        hood(m, w, s, 15.0, 2.5)
        balcony(m, w, s, 12.0, 2.6)
    for s in narrow+inner:
        wide = .72 if s in narrow else 1.35
        for z, high in ((12.2, 2.6), (16.4, 2.4)):
            win(m, w, s, z, wide, high)
    for s in narrow:
        win(m, w, s, 7.4, .7, 3)
    hood(m, w, c, 15.0, 2.6)
    balcony(m, w, c, 12.0, 2.6)
    # Two-storey triumphal arch. The transom panel stays blank.
    w.arch(c, .9, 6.6, 10.35, PALE, .08, 16 if m.detail else 8)
    w.arch(c, .9, 5.0, 9.4, FRAME, .13, 14 if m.detail else 7)
    w.panel(c, 1.0, 4.6, 4.3, warm("8d7a58"), .17)
    w.box(c, 5.4, 4.8, 1.0, 1.45, STEEL)
    w.arch(c, 6.9, 4.6, 3.2, glass("3f4c57"), .17, 12 if m.detail else 6)
    for i, out in enumerate((1.7, 1.3, .9)):
        w.box(c, -.6, 13.6, out*2, .9+.3*i, "c8c2b6")
    for j in (-6.0, -3.55, 3.55, 6.0):
        x, y = w.xy(c+j, .62)
        m.box(x, y, 0, 1.0, 1.0, 1.55, BASE, w.angle)
        m.column(x, y, 1.55, .4, 4.0, PALE, 12 if m.detail else 6, .35, cap=False)
        w.box(c+j, 5.55, 1.15, 1.25, 1.35, PALE, .55)
        # Simplified globe finials, without the carved birds.
        m.column(x, y, 6.9, .28, .4, SHADE, 6, cap=False)
        m.dome(x, y, 7.3, .5, .85, PALE, 8 if m.detail else 5, 3 if m.detail else 2)
    for j in (-4.78, 4.78):
        w.arch(c+j, .95, 1.35, 3.6, glass("38434c"), .13, 6 if m.detail else 3)
    for j in (-4.95, 4.95):
        m.beam(w.pt(c+j, 12.1, .1), w.pt(c+j, 17.4, 4.1), .08, STEEL, 5, .05)
    if m.detail:
        w.box(c, 10.1, .8, .8, 1.4, PALE, .2)
        for j in (-.78, .78):
            w.panel(c+j, 1.0, .16, 4.3, STEEL, .21)
            w.panel(c+j, 6.9, .1, 2.7, FRAME, .21)
        w.panel(c, 3.3, 4.6, .14, STEEL, .21)
        m.light(*w.pt(c, 3.2, 2.2), 8, "ffcf8f")


def trinity(m):
    w = m.wall(NW, SW)
    group, lone = [4.2, 6.75, 9.3], [12.75]
    shaft(m, w, group+lone, [], [], [(6.75, 2.5)] if m.detail else [])
    crown_windows(m, w, [1.7]+lone, [], [])
    for s in group:
        loggia(m, w, s, 1.9)
        win(m, w, s, F[20]+.95, 1.15, 1.75)
    for s in group+lone:
        for z, high in ((7.3, 3.4), (12.2, 2.8), (16.4, 2.5)):
            win(m, w, s, z, 1.5, high)
    for s in group[:2]:
        win(m, w, s, 2.3, 1.55, 3.7)
    # Louvre and recessed lower lobby on the southern side.
    w.panel(11.2, 2.7, 4.0, 3.5, STEEL, .06)
    w.panel(11.2, 2.95, 3.4, 3.0, metal("4b4e4d"), .1)
    w.box(11.2, 1.75, 4.3, .7, .9, STEEL)
    w.panel(11.2, -1.9, 3.7, 3.65, warm("756a55"), .25)
    for s in group[:2]:
        w.panel(s, -1.45, 2.1, 2.15, glass("48545a"), .25)
    if m.detail:
        for i in range(6):
            w.panel(11.2, 3.2+.45*i, 3.4, .12, SHADE, .13)
        w.panel(11.2, -1.9, .14, 3.65, STEEL, .29)


def curved_bay(m):
    """The narrow window that turns the Broadway corner on every floor."""
    flat = corner(.06, "angle")
    w = m.wall(*flat)
    mid = w.length/2
    for z, high in ((1.5, 4.3), (7.3, 3.4)):
        win(m, w, mid, z, 1.6, high)
    if m.detail:
        for k in (-1.2, 1.2):
            m.column(*w.xy(mid+k, .3), 1.1, .32, 4.7, PALE, 10, cap=False)
    balcony(m, w, mid, 12.0, 2.9)
    pts = corner(.09, n=8)[2:7]
    for f in range(3, 18):
        low = F[f]+(.95 if f > 4 else .6)
        top = F[f+1]-(.7 if f > 4 else .9)
        tint = room_window(PANE, *pts[2], low)
        for p, q in zip(pts, pts[1:]):
            m.quad((*p, low), (*q, low), (*q, top), (*p, top), tint)
        if m.detail:
            sill = corner(.22, n=8)[1:8]
            for p, q in zip(sill, sill[1:]):
                m.quad((*p, low-.24), (*q, low-.24), (*q, low), (*p, low), PALE)
    # Balustrade closes the notch at the foot of the loggia storeys.
    rim = corner(.25, n=4)
    for p, q in zip(rim, rim[1:]):
        m.quad((*p, F[18]), (*q, F[18]), (*q, F[18]+1.1), (*p, F[18]+1.1), PALE)
        m.quad((*q, F[18]), (*p, F[18]), (*p, F[18]+1.1), (*q, F[18]+1.1), SHADE)


def cornice(m, n):
    for z, h, q, color in ((6.3, .5, .42, PALE), (11.25, .45, .22, PALE),
                           (19.35, .7, .62, PALE), (23.65, .5, .38, PALE)):
        band(m, z, h, q, color, "angle" if z < 12 else "round", n)
    for z in (F[9]-.2, F[10]-.2, F[13]-.2, F[14]-.2, F[17]-.2):
        band(m, z, .4, .28, PALE, n=n)
    band(m, F[18]-.3, .5, .48, PALE, n=n)
    band(m, F[20]-.65, .6, .4, PALE, "notch")
    # The projecting metal cornice is the building's strongest line.
    band(m, 82.2, .75, .45, BRONZE, "notch")
    band(m, 83.45, 1.05, 1.2, BRONZE, "notch")
    if not m.detail:
        return
    line = street(0, "notch")
    for i in (0, 3, 4):
        w = m.wall(line[i], line[i+1])
        count = round(w.length/1.3)
        for j in range(count):
            s = w.length*(j+.5)/count
            w.box(s, 82.95, .42, 1.5, .5, BRONZE, .3, False)
        count = round(w.length/.95)
        for j in range(count):
            w.panel(w.length*(j+.5)/count, 19.0, .5, .3, SHADE, .06)


def rooftop(m):
    """Lidar heights, with equipment positions checked against the overhead photo."""
    attic = ring(-1.2, "angle")
    m.prism(attic, EAVE, RAISED, TERRA, ROOF)
    band(m, RAISED-.35, .85, -1.1, PALE, "angle", back=-1.5, inner=True)
    for a, b, margin in ((attic[0], attic[1], 1.5), (attic[2], attic[3], 1.8),
                         (attic[3], attic[4], 1.5)):
        w = m.wall(a, b)
        count = round((w.length-2*margin)/2.75)
        for j in range(count):
            s = margin+(w.length-2*margin)*(j+.5)/count
            w.panel(s, 86.3, 1.25, 2.3, room_window(PANE, *w.pt(s, 86.3)), .06)
            if m.detail and j:
                w.panel(s-(w.length-2*margin)/count/2, EAVE, .4, 5.6, PALE, .06)
    # Elevator and stair tower, then its lower eastern and western shoulders.
    m.prism(rectangle(-1.8, -3.3, 25, 10.6), RAISED, 97.5, TERRA, "e4dfd3")
    m.box(12.75, -1.9, RAISED, 4.1, 5.8, 3.5, TERRA, top="aaa79f", bottom=False)
    m.box(-15.9, -6.9, RAISED, 3.2, 2.9, 6.0, COURT, top=ROOF, bottom=False)
    # Cooling bank on a raised steel frame.
    if m.detail:
        for x in (1.5, 5.3, 9.1):
            for y in (-8.0, -4.9):
                m.box(x, y, 97.5, .25, .25, 2.2, FRAME, top=False, bottom=False)
    m.box(5.3, -6.45, 99.7, 8.6, 3.9, 3.8, metal("a9afb0"), top="777d7f")
    for i in range(4):
        x = 2.25+2.03*i
        m.cap([(x+.85*cos(2*pi*j/10), -6.45+.85*sin(2*pi*j/10)) for j in range(10)],
              103.54, "3f484c")
    m.column(-4, -4.5, 97.5, 1.55, 4.1, "7d6350", 12 if m.detail else 8, cap=False)
    m.column(-4, -4.5, 101.6, 1.7, .9, "5f5148", 12 if m.detail else 8, .1)
    for x, y in ((18.6, 3.5), (22.3, .6), (18.3, -3.2), (21.5, -6.6)):
        m.column(x, y, RAISED, .38, .7, STEEL, 6, cap=False)
        m.column(x, y, RAISED+.7, .7, .45, STEEL, 8, .3)
    if m.detail:
        for x in (-33, -30.6, -28.2, -25.8):
            m.box(x, 7.1, RAISED, 1.9, .8, .6, "6f5a49", top="67835a", bottom=False)
        for y in (-.4, .6):
            m.beam((-14, y, 98.0), (-7, y, 98.0), .14, STEEL, 5)
        m.box(-18.4, 4.7, RAISED, 2.6, 1.7, 1.5, metal("a9afb0"), bottom=False)


def build(m):
    n = 6 if m.detail else 3
    m.prism(ring(.18, "angle"), -4, .9, BASE, SHADE)
    m.prism(ring(0, "angle"), .9, F[3], GRANITE, SHADE)
    m.prism(ring(0, "round", n), F[3], F[18], GRANITE, SHADE)
    m.prism(ring(0, "notch"), F[18], EAVE, GRANITE, ROOF)
    cornice(m, n)
    rector(m)
    broadway(m)
    trinity(m)
    curved_bay(m)
    rooftop(m)
