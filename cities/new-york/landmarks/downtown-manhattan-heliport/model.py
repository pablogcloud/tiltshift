"""Downtown Manhattan Heliport on Pier 6. A block terminal with a clock gable,
a concrete pier with its landing pad, and a parking barge set square to it.

Local x runs out along the pier from the shore, y toward the barge and the
Brooklyn Bridge. Heights are above the river.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import ashlar, glass, lit, metal, room_window, standing_seam, warm
from streetscape import car

G = 1.53                # surveyed deck elevation, 5.03 ft
EAVE, TOP = 7.6, 11.28  # terminal, above the deck

DARK, MID, PALE = ashlar("666d78"), ashlar("878d95"), ashlar("a9adb1")
COPING = "d5d7d5"
ROOF = standing_seam("bcc5c9")
PANE = "3f5866"
STEEL = metal("a9b0b2")
BLACK = "363c42"
CONCRETE = "c9c0ae"
ASPHALT = "87807a"
NEWER = "6f727b"
FASCIA = "a39b8e"
UNDER = "4c4b4a"
HULL = "6a6763"
WHITE, YELLOW, RED = "f2efe6", "e9ba4c", "c9493f"

PIER = [(-90.4,11), (-91.8,-2.7), (-93.4,-14.9), (74,-14.9), (74.2,11.05)]
APRON = -26.2           # paving changes from concrete to asphalt here
BARGE = [(14.6,11.25), (41.9,11.25), (41.8,102.9), (14.5,103)]
PAD = (60, -1.9)

PLACE = dict(name="Downtown Manhattan Heliport", at=[-74.0089,40.7012], angle=-60.4,
             group="attraction", order=60, detail=90, anchor=[-41,0,14],
             view=[-6,18,3,18.05,57,-28], area=[(-93,-15),(74,-15),(74,11),(42,11),(42,103),(14.5,103),(14.5,11),(-90,11)],
             replace=[[(-57.4,-13.4),(-26.2,-13.4),(-26.2,8.4),(-57.4,8.4)]],
             clear=[[(-90,-15.5),(74.6,-15.5),(74.6,11.1),(-90,11.1)],
                    [(14,11.1),(42.6,11.1),(42.6,103.6),(14,103.6)]],
             pierCut=[[(-94.2,-15.6),(74.8,-15.6),(74.8,11.12),(-91,11.12)],
                      [(13.8,11.12),(42.8,11.12),(42.8,103.8),(13.8,103.8)]])


def strip(m, a, b, w, tint, z=G+.07):
    """Painted line on the deck."""
    n = hypot(b[0]-a[0], b[1]-a[1])
    u, v = -(b[1]-a[1])/n*w/2, (b[0]-a[0])/n*w/2
    m.quad((a[0]-u,a[1]-v,z), (b[0]-u,b[1]-v,z), (b[0]+u,b[1]+v,z), (a[0]+u,a[1]+v,z), tint)


def loop(m, x, y, r, tint, w=.42):
    n = 32 if m.detail else 16
    ring = [[(x+q*cos(tau*i/n), y+q*sin(tau*i/n), G+.07) for i in range(n+1)] for q in (r-w, r)]
    for i in range(n):
        m.quad(ring[0][i], ring[1][i], ring[1][i+1], ring[0][i+1], tint)


def lane(m, a, b, w, step=2.4):
    """Hatched walking lane between two yellow lines."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = hypot(dx, dy)
    dx, dy = dx/n, dy/n
    for s in (-w/2, w/2):
        strip(m, (a[0]-dy*s,a[1]+dx*s), (b[0]-dy*s,b[1]+dx*s), .16 if m.detail else .24, YELLOW)
    if m.detail:
        for i in range(int((n-w)/step)):
            t = (i+.4)*step
            strip(m, (a[0]+dx*t+dy*w/2, a[1]+dy*t-dx*w/2),
                  (a[0]+dx*(t+w*.7)-dy*w/2, a[1]+dy*(t+w*.7)+dx*w/2), .14, YELLOW)


def curb(m, a, b):
    """Low timber edge in alternating red and white lengths."""
    n = hypot(b[0]-a[0], b[1]-a[1])
    k = max(1, round(n/(2.4 if m.detail else 7)))
    turn = atan2(b[1]-a[1], b[0]-a[0])
    for i in range(k):
        t = (i+.5)/k
        m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, G, n/k, .38, .34,
              RED if i%2 else WHITE, turn, bottom=False)


def railing(m, a, b, h=1.1):
    n = hypot(b[0]-a[0], b[1]-a[1])
    m.beam((*a,G+h), (*b,G+h), .05, BLACK, 4 if m.detail else 3)
    if m.detail:
        m.beam((*a,G+h*.5), (*b,G+h*.5), .03, BLACK, 3)
        for i in range(int(n/2.5)+1):
            t = min(1, i*2.5/n)
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, G, .09, .09, h, BLACK, bottom=False)


def deck(m):
    land = [(-90.4,11), (-91.8,-2.7), (-93.4,-14.9), (APRON,-14.9), (APRON,11.02)]
    m.cap(land, G, CONCRETE)
    m.cap([(APRON,-14.9), (74,-14.9), (74.2,11.05), (APRON,11.02)], G, ASPHALT)
    m.sides(PIER, G-.95, PIER, G, FASCIA)
    # Ease the shore end down onto the street.
    for a, b in zip(PIER[:2], PIER[1:3]):
        m.quad((*a,G), (a[0]-5,a[1],.7), (b[0]-5,b[1],.7), (*b,G), CONCRETE)
    # The piles stand in shadow behind the edge beam.
    core = [(-90,10), (-92,-13.9), (73,-13.9), (73.2,10)]
    m.cap([(-90.4,11), (74.2,11.05), (74,-14.9), (-93.4,-14.9)], G-.95, UNDER)
    m.sides(core, -1.5, core, G-.95, UNDER)
    step = 6.6 if m.detail else 13.2
    for i in range(int(162/step)+1):
        for y in (-14.4, 10.5):
            x = -88+i*step
            if y > 0 and 13 < x < 43:
                continue
            m.column(x, y, -1.5, .36, G+.6, "7d766b", 7 if m.detail else 4, cap=False)
    # Flush steel barge.
    m.prism(BARGE, -1.5, G, HULL, ASPHALT)
    m.box(28.2, 11.7, G, 26.9, .85, .06, YELLOW, bottom=False)
    for a, b in (((APRON,-14.65),(73.8,-14.65)), ((73.8,-14.6),(73.95,10.8)), ((73.8,10.8),(42.3,10.8)),
                 ((14.2,10.8),(APRON,10.8)), ((14.8,12.6),(14.75,102.8)),
                 ((14.8,102.75),(41.6,102.65)), ((41.6,102.5),(41.65,12.6))):
        curb(m, a, b)
    if m.detail:
        # Pale fender plates along the river faces.
        for i in range(21):
            y = 15+i*4.3
            m.quad((14.42,y+2,G-.5), (14.42,y,G-.5), (14.42,y,G-.25), (14.42,y+2,G-.25), WHITE)
            m.quad((42,y,G-.5), (42,y+2,G-.5), (42,y+2,G-.25), (42,y,G-.25), WHITE)
        for y in (38, 57):
            m.box(13.9, y, .3, 1.1, 3, .9, "b4b3ad")
    # Mooring clusters off the outer corners.
    for x, y in ((77.2,-15.5), (77.6,7.5)):
        for i in range(3):
            m.column(x+.42*cos(i*tau/3), y+.42*sin(i*tau/3), -1.5, .36, 4.6, "5a4f45", 6)


def markings(m):
    # Newer paving down the taxi route.
    for x0, x1 in ((-20,3), (7,24), (28,48)):
        m.quad((x0,-.4,G+.03), (x1,-.4,G+.03), (x1,6.4,G+.03), (x0,6.4,G+.03), NEWER)
    lane(m, (APRON+.5,8.6), (49,8.6), 2.6)
    lane(m, (APRON+1.6,-12.8), (APRON+1.6,7.2), 2)
    for x in (5, 26):
        lane(m, (x,-5), (x,7), 1.6)
    lane(m, (28.3,14), (28.3,101), 2.2)
    for x in (-8, 15.5, 38):
        loop(m, x, -7.4, 6.85, WHITE)
        strip(m, (x-6.4,-7.4), (x+6.4,-7.4), .2, WHITE)
        strip(m, (x,-7.4), (x,-1), .2, WHITE)
    for i in range(5):
        for x, y, r in ((20.9,20.5+18*i,6), (35.4,(22.5,38,56,74.5,93.5)[i],6 if i else 4.9)):
            loop(m, x, y, r, WHITE if x < 30 or i else YELLOW)
            strip(m, (x,y-r+.4), (x,y+r-.4), .2, WHITE)
            if m.detail:
                strip(m, (x-r+.4,y), (x,y), .2, WHITE)
    # Landing pad, 62 feet square, with the standard landing mark.
    x, y = PAD
    s = 9.45
    for a, b in (((-s,-s),(s,-s)), ((s,-s),(s,s)), ((s,s),(-s,s)), ((-s,s),(-s,-s))):
        strip(m, (x+a[0],y+a[1]), (x+b[0],y+b[1]), .4, YELLOW)
    for v in (-1.45, 1.45):
        strip(m, (x+v,y-2.7), (x+v,y+2.7), .75, WHITE)
    strip(m, (x-1.08,y), (x+1.08,y), .75, WHITE)
    for v in (-7.4, 7.4):
        m.box(x-7.4, y+v, G, 2.5, 2.5, .08, "e7d9a0", bottom=False)
    # Edge lights.
    marks = [(x+u*9.9, y+v*9.9) for u in (-1,-.33,.33,1) for v in (-1,1)]
    marks += [(x+u*9.9, y+v*9.9) for u in (-1,1) for v in (-.33,.33)]
    for p in marks:
        m.box(*p, G, .3, .3, .22, lit("a5e8a0"), bottom=False)
    for i in range(6):
        for u, v in ((15.7,17+16.6*i), (40.8,17+16.6*i), (-18+16*i,-14.1)):
            m.box(u, v, G, .28, .28, .5, lit("78a8ee"), bottom=False)


def bands(m, ring, top, skip=()):
    """Walls in coursed bands of dark, middle and pale concrete block."""
    levels = [(0,.8,DARK), (.8,1.2,MID), (1.2,2.6,PALE), (2.6,3.1,DARK), (3.1,4.1,MID), (4.1,4.5,DARK),
              (4.5,5.6,PALE), (5.6,6,DARK), (6,6.8,MID), (6.8,7.6,DARK)]
    edges = [(a,b) for i, (a,b) in enumerate(zip(ring, ring[1:]+ring[:1])) if i not in skip]
    for low, high, tint in levels:
        high = min(high, top)
        if low >= high:
            break
        for a, b in edges:
            m.quad((*a,G+low), (*b,G+low), (*b,G+high), (*a,G+high), tint)


def opening(m, w, s, z, wide, high, tint=None):
    if m.detail:
        w.panel(s, z-.09, wide+.2, high+.18, COPING, .05)
    w.panel(s, z, wide, high, tint or room_window(PANE, *w.pt(s, z)), .1)
    if m.detail and wide > 1.8:
        for i in range(1, round(wide/1.1)):
            w.panel(s-wide/2+i*wide/round(wide/1.1), z, .07, high, COPING, .13)


def gable(m, x, y0, y1, low, peak, face, thick=.4):
    """Wall end standing a little above the roof behind it. face is -1 or 1."""
    mid = (y0+y1)/2
    x1 = x-face*thick
    lift = .32
    tri = [(y0,G+low), (y1,G+low), (y1,G+low+lift), (mid,G+peak+lift), (y0,G+low+lift)]
    for u, side in ((x,face), (x1,-face)):
        pts = [(u,*p) for p in (tri if side > 0 else tri[::-1])]
        for i in range(1, 4):
            m.tri(pts[0], pts[i], pts[i+1], MID)
    a, b = min(x,x1)-.08, max(x,x1)+.08
    for (p,z), (q,w) in (((y0-.1,G+low+lift),(mid,G+peak+lift)), ((mid,G+peak+lift),(y1+.1,G+low+lift))):
        m.quad((a,p,z+.12), (b,p,z+.12), (b,q,w+.12), (a,q,w+.12), COPING)
        m.quad((b,p,z-.1), (b,q,w-.1), (b,q,w+.12), (b,p,z+.12), COPING)
        m.quad((a,q,w-.1), (a,p,z-.1), (a,p,z+.12), (a,q,w+.12), COPING)


def coping(m, a, b, z):
    n = hypot(b[0]-a[0], b[1]-a[1])
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, G+z-.16, n+.3, .42, .3, COPING, atan2(b[1]-a[1],b[0]-a[0]))


def terminal(m):
    x0, x1, y0, y1 = -51, -30.6, -6.3, 7.6      # two-storey block
    f0, f1, g1 = -53.3, -28, -.5                # gabled cross wing, ends and side
    main = [(x0,y0), (f0,y0), (f0,g1), (x0,g1), (x0,y1), (x1,y1), (x1,g1), (f1,g1), (f1,y0), (x1,y0)][::-1]
    bands(m, main, EAVE)
    half, mid, side = (y1-y0)/2, (y0+y1)/2, (y0+g1)/2
    rise = (TOP-EAVE)/half
    e, t = G+EAVE, G+TOP
    p, q = (x0+half,mid,t), (x1-half,mid,t)
    k = side-y0
    h = e+k*rise
    # The cross wing's ridge runs into the hips, so its outer slope is the hip roof's own plane.
    m.quad((x1,y1,e), (x0,y1,e), p, q, ROOF)
    m.quad((x0,y0,e), (x1,y0,e), q, p, ROOF)
    m.tri((x0,y1,e), (x0,g1,e), p, ROOF)
    m.tri((x0,g1,e), (x0+k,side,h), p, ROOF)
    m.tri((x1,g1,e), (x1,y1,e), q, ROOF)
    m.tri((x1-k,side,h), (x1,g1,e), q, ROOF)
    m.quad((f0,y0,e), (x0,y0,e), (x0+k,side,h), (f0,side,h), ROOF)
    m.quad((x0,g1,e), (f0,g1,e), (f0,side,h), (x0+k,side,h), ROOF)
    m.quad((x1,y0,e), (f1,y0,e), (f1,side,h), (x1-k,side,h), ROOF)
    m.quad((f1,g1,e), (x1,g1,e), (x1-k,side,h), (f1,side,h), ROOF)
    gable(m, f0, y0, g1, EAVE, EAVE+k*rise, -1)
    gable(m, f1, y0, g1, EAVE, EAVE+k*rise, 1)
    for a, b in (((x0,g1),(x0,y1)), ((x0,y1),(x1,y1)), ((x1,y1),(x1,g1)), ((f0,y0),(f1,y0)),
                 ((f0,g1),(x0,g1)), ((x1,g1),(f1,g1))):
        coping(m, a, b, EAVE)
    # Corbelled blocks at the shoulders of the parapet.
    for x, y in ((f0,y0), (f0,g1), (f1,y0), (f1,g1), (x0,y1), (x1,y1)):
        m.box(x, y, G+6.1, .95, .95, 1.75, DARK, top=COPING)
    # Skylights low on both long slopes.
    for i in range(5):
        x = -45.2+2.05*i
        for s, y in ((1,y1), (-1,y0)):
            a, b = [(y-s*v, e+v*rise+.09) for v in (1, 2.5)]
            ring = [(x-.72,*a), (x+.72,*a), (x+.72,*b), (x-.72,*b)]
            m.quad(*(ring if s < 0 else ring[::-1]), glass("4c6474"))
    m.column(x0+half+.4, mid, t-.4, .3, 1.5, STEEL, 10 if m.detail else 5)
    m.column(x0+half+.4, mid, t+1.1, .42, .16, STEEL, 10 if m.detail else 5)
    # Wind cone and red beacon on a roof mast.
    m.column(f1-1.2, side, h-.1, .07, 3.3, STEEL, 5)
    m.box(f1-1.2, side, h+3.2, .32, .32, .32, lit("ff4f45"))
    m.light(f1-1.2, side, h+3.4, 5, "ff4f45", True)
    m.beam((f1-1.2,side,h+2.8), (f1-3.4,side+.7,h+2.5), .3, "ee8a3d", 6 if m.detail else 4, .15)

    # Shore side: three rooms above the awning, and the clock gable.
    w = m.wall((x0,y1), (x0,g1))
    for s in (1.9, 4, 6.1):
        opening(m, w, s, 4.4+G, 1.35, 1.25)
        opening(m, w, s, .5+G, 1.6, 2, warm("8c8272") if s == 4 else glass(PANE))
    ends = m.wall((f0,g1), (f0,y0))
    r = 1.12
    x, y, z = f0-.12, side, G+6.75
    n = 24 if m.detail else 12
    dial = [(y-r*cos(tau*i/n), z+r*sin(tau*i/n)) for i in range(n)]
    for i in range(n):
        a, b = dial[i], dial[(i+1)%n]
        m.tri((x,y,z), (x,*a), (x,*b), warm("ece7d6"))
        m.beam((x,*a), (x,*b), .09, BLACK, 4 if m.detail else 3)
    for a, length in ((.62*tau/2, .55), (.27*tau, .85)):
        m.beam((x-.07,y,z), (x-.07,y-length*r*sin(a),z+length*r*cos(a)), .05, BLACK, 4)
    if m.detail:
        for i in range(12):
            a = i*tau/12
            m.beam(*[(x-.05,y-c*r*sin(a),z+c*r*cos(a)) for c in (.76,.9)], .035, BLACK, 3)
    ends.panel(ends.length/2, G+.8, 3.6, 4, DARK, .06)
    # Blank awning.
    a0, a1, b0, b1 = -55.6, x0-.05, -.3, 7.2
    c = (b0+b1)/2
    for p0, p1, z0, z1 in ((b0,c,3.4,4), (c,b1,4,3.4)):
        m.quad((a0,p0,G+z0), (a1,p0,G+z0), (a1,p1,G+z1), (a0,p1,G+z1), "4c535d")
        m.quad((a0,p1,G+z1-.06), (a1,p1,G+z1-.06), (a1,p0,G+z0-.06), (a0,p0,G+z0-.06), "3f454d")
        m.quad((a0,p1,G+2.8), (a0,p0,G+2.8), (a0,p0,G+z0), (a0,p1,G+z1), "4c535d")
    m.quad((a0,b0,G+2.8), (f0,b0,G+2.8), (f0,b0,G+3.4), (a0,b0,G+3.4), "4c535d")
    m.quad((a1,b1,G+2.8), (a0,b1,G+2.8), (a0,b1,G+3.4), (a1,b1,G+3.4), "4c535d")
    for y in (b0+.1, c, b1-.1):
        m.box(a0+.1, y, G, .1, .1, 2.85, STEEL, bottom=False)
    m.light(-53.4, c, G+2.6, 7, "ffcf91")

    # Two rows of small square windows toward the barge.
    w = m.wall((x1,y1), (x0,y1))
    for i in range(8):
        s = 1.6+(w.length-3.2)*i/7
        opening(m, w, s, G+4.5, 1.05, 1.05)
        opening(m, w, s, G+1.4, 1.05, 1.05)
    # Doors and windows onto the apron.
    w = m.wall((x1,g1), (x1,y1))
    for s in (1.6, 4, 6.4):
        opening(m, w, s, G+4.5, 1.35, 1.1)
    opening(m, w, 2, G+.1, 2, 2.3, glass(PANE))
    opening(m, w, 5.8, G+.9, 2, 1.5)
    w = m.wall((f1,y0), (f1,g1))
    opening(m, w, w.length/2+.5, G+5, 2.6, 1.5)
    opening(m, w, 4, G+.1, 2, 2.3, warm("8c8272"))
    m.light(-26.6, 2.5, G+2.8, 7, "ffd8a2")

    # Single-storey wing on the harbor side under a half hip.
    a0, a1, b = -50.35, -30.65, -12.8
    wing = [(a0,y0), (a0,b), (a1,b), (a1,y0)]
    bands(m, wing, 4.2, (3,))
    lift = G+6.65
    d = y0-b
    m.quad((a0,b,G+4.2), (a1,b,G+4.2), (a1-d,y0-.02,lift), (a0+d,y0-.02,lift), ROOF)
    m.tri((a0,y0-.02,G+4.2), (a0,b,G+4.2), (a0+d,y0-.02,lift), ROOF)
    m.tri((a1,b,G+4.2), (a1,y0-.02,G+4.2), (a1-d,y0-.02,lift), ROOF)
    for p, q in (((a0,y0),(a0,b)), ((a0,b),(a1,b)), ((a1,b),(a1,y0))):
        coping(m, p, q, 4.2)
    w = m.wall((a0,b), (a1,b))
    for s in (4, 9.85, 15.7):
        opening(m, w, s, G+1.1, 3.4, 1.6)

    # Gabled entrance porch, with the lunette left blank.
    p0, p1, e1 = -56.8, -9.7, -5.7
    porch = [(p0,p1), (a0,p1), (a0,y0), (f0,y0), (f0,-4.9), (p0+1.3,-4.9), (p0+1.3,e1), (p0,e1)]
    bands(m, porch, 3.8)
    m.cap(porch, G+3.8, "9fa5a8")
    ridge = (p1+e1)/2
    top = G+3.8+1.25
    m.quad((p0,p1,G+3.82), (a0,p1,G+3.82), (a0,ridge,top), (p0,ridge,top), ROOF)
    m.quad((a0,e1,G+3.82), (p0,e1,G+3.82), (p0,ridge,top), (a0,ridge,top), ROOF)
    m.tri((a0,p1,G+3.82), (a0,e1,G+3.82), (a0,ridge,top), MID)
    gable(m, p0, p1, e1, 3.8, 5.05, -1)
    w = m.wall((p0,e1), (p0,p1))
    opening(m, w, w.length/2, G+.08, 2.7, 2.35, warm("b3a27f"))
    n = 12 if m.detail else 6
    arc = [w.pt(w.length/2+1.25*cos(pi*i/n), G+2.85+1.25*sin(pi*i/n), .12) for i in range(n+1)]
    for i in range(n):
        m.tri(w.pt(w.length/2, G+2.85, .12), arc[i], arc[i+1], "dcdad0")
    m.light(p0-1, ridge, G+2.6, 6, "ffd296")
    # Matching low corner by the apron.
    low = [(a1,-9.6), (-26.9,-9.6), (-26.9,-4.7), (f1,-4.7), (f1,y0), (a1,y0)]
    bands(m, low, 3.8)
    m.cap(low, G+3.8, "9fa5a8")
    coping(m, (a1,-9.6), (-26.9,-9.6), 3.8)
    coping(m, (-26.9,-9.6), (-26.9,-4.7), 3.8)


def forecourt(m):
    """Car park between the esplanade and the terminal."""
    lane(m, (-86,8.2), (-58,8.2), 2.4)
    for i in range(8):
        strip(m, (-82+2.75*i,-4), (-82+2.75*i,1.4), .13, YELLOW)
    m.box(-61.2, -1.3, G, .7, 6.4, .2, YELLOW, bottom=False)
    tints = ("e8e7e2", "42474e", "8f3b3c", "4c5d72")
    for i, x in enumerate((-77.9, -72.4, -69.6, -64.1)):
        if m.detail:
            car(m, x, -1.4, G, 0, tints[i])
        else:
            m.box(x, -1.4, G+.3, 1.8, 4.4, .6, tints[i], bottom=False)
            m.box(x, -1.6, G+.9, 1.6, 2.3, .5, "3c4852", bottom=False)
    railing(m, (-93,-14.6), (-58,-14.6))
    railing(m, (-57,10.7), (APRON,10.7))
    railing(m, (-89.8,10.75), (-57,10.75))
    for i in range(10 if m.detail else 5):
        n = 10 if m.detail else 5
        m.box(-88+(i+.5)*30/n, 10.1, G, 29/n, .5, .8, "dfddd6", bottom=False)
    # Security fence either side of the terminal.
    for a, b in (((-52,7.8),(-52,10.7)), ((-50.6,-12.8),(-50.6,-14.6))):
        m.beam((*a,G+2.2), (*b,G+2.2), .05, BLACK, 4)
        for i in range(8 if m.detail else 0):
            t = i/7
            m.box(a[0], a[1]+(b[1]-a[1])*t, G, .06, .06, 2.4, BLACK, bottom=False)
    m.box(-52, 10.6, G, .7, .7, 2.3, MID, bottom=False)
    m.column(-52, 10.6, G+2.3, .28, .5, lit("fff0cf"), 8)
    # Low screened enclosure by the street gate.
    for a, b in (((-87,-7),(-83.5,-7)), ((-83.5,-7),(-83.5,.5)), ((-83.5,.5),(-87,.5)), ((-87,.5),(-87,-7))):
        n = hypot(b[0]-a[0], b[1]-a[1])
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, G, n, .12, 2.1, "8a9396", atan2(b[1]-a[1],b[0]-a[0]), bottom=False)
    for x, y, arms in ((-60,-1.3,((-.8,-.6),(-.8,.6))), (-60,9.4,((-.6,-.8),)), (-80,9.4,((0,-1),)), (-80,-13.8,((0,1),))):
        z = G+7.6
        m.column(x, y, G, .13, 7.6, STEEL, 7 if m.detail else 4, .08)
        for u, v in arms:
            m.beam((x,y,z-.4), (x+2.3*u,y+2.3*v,z+.5), .06, STEEL, 4)
            m.box(x+2.6*u, y+2.6*v, z+.35, .8, .4, .22, lit("ffe9c0"), atan2(v,u), top=STEEL)
            m.light(x+2.6*u, y+2.6*v, z+.3, 11, "ffcf8f", True)
    m.tree(-53.5, -12.4, G, 3.4, "pine")


def helicopter(m, x, y, turn, tint, trim=WHITE):
    """Plain light helicopter with three still blades and no markings."""
    c, s = cos(turn), sin(turn)
    def at(u, v, z):
        return x+u*c-v*s, y+u*s+v*c, G+z
    n, rows = (12, 6) if m.detail else (6, 4)
    m.ellipsoid(*at(.5,0,1.55), 2.3, .98, .98, tint, n, rows, turn)
    m.ellipsoid(*at(1.25,0,1.68), 1.68, .9, .85, glass("2f4350"), n, rows, turn)
    m.ellipsoid(*at(-.5,0,2.5), 1.2, .5, .42, tint, n if m.detail else 5, 4 if m.detail else 3, turn)
    m.beam(at(-1.2,0,1.95), at(-7,0,2.2), .33, tint, 6 if m.detail else 4, .13)
    fin = [at(-6.4,0,2.2), at(-7.1,0,2.1), at(-7.9,0,3.5), at(-7.3,0,3.5)]
    m.quad(*fin, trim)
    m.quad(*fin[::-1], trim)
    for v in (-1.05, 1.05):
        m.beam(at(-1.3,v,.16), at(2.3,v,.16), .07, BLACK, 4 if m.detail else 3)
        if m.detail:
            for u in (-.6, 1.3):
                m.beam(at(u,v,.16), at(u,v*.55,.9), .05, BLACK, 4)
    m.beam(at(-.1,0,2.7), at(-.1,0,3.25), .1, BLACK, 5)
    for i in range(3):
        a = turn+.5+i*tau/3
        px, py, pz = at(-.1,0,3.25)
        m.box(px+2.65*cos(a), py+2.65*sin(a), pz, 5.2, .27, .06, "4a4f55", a)


def build(m):
    deck(m)
    markings(m)
    terminal(m)
    forecourt(m)
    helicopter(m, 15.5, -7.4, .15, "b64540")
    helicopter(m, 20.9, 92.5, pi+.1, "e3e3de", RED)
    helicopter(m, 35.4, 56, .1, "33455f", YELLOW)
    helicopter(m, 20.9, 38.5, pi-.1, "e3e3de", "33455f")
