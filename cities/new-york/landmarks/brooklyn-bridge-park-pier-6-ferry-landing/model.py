"""Atlantic Avenue ferry landing beside Pier 6 in Brooklyn Bridge Park.
A floating steel barge held by four piles, its fabric canopy, two bow-loading
berths and the aluminum gangway to the bulkhead.

Local +y runs along the barge toward Pier 6, +x toward the shore. Zero is the
map's river surface. The map's shore is flatter than the real one, so the deck
floats a little low to keep the gangway close to level.
"""
from math import hypot
from art import clear_glass, glass, lit, metal

D = 1.1                    # barge deck
HALF_X, HALF_Y = 5.22, 13.7
WAY = ((4.7, .43, D+.12), (19.9, .08, .6))   # gangway centerline
SHORE = .42                # promenade at the bulkhead
BERTHS = (-8.4, 8.4)
SPAN, BAYS = 10.9, 9       # canopy half length and fabric bays

HULL = "84908e"
EDGE = "9aa4a1"
DECK = "aeb1ad"
PLATE = "c3c6c1"
STEEL = metal("8c9797")
FRAME = metal("59646a")
ALUMINUM = metal("d3d8d8")
RUBBER = "2b2e30"
PILE = "303233"
FABRIC = "f3f3ee"
LINING = "dfe0da"
BANNER = "4b9fce"

# Canopy section from the low shore eave over the crown to the river eave.
ARCH = [(4.45,2.85),(4.1,3.24),(3.65,3.62),(3.1,3.97),(2.45,4.3),(1.8,4.56),(1.05,4.76),(.25,4.9),
        (-.55,4.95),(-1.35,4.92),(-2.1,4.83),(-2.8,4.67),(-3.45,4.46),(-4.0,4.22),(-4.5,3.95)]


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def railing(m, path, step=1.75):
    for a, b in zip(path, path[1:]):
        top = [(x, y, z+1.07) for x, y, z in (a, b)]
        m.beam(*top, .04 if m.detail else .06, STEEL, 4 if m.detail else 3)
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/step))
        if not m.detail:
            n = max(1, n//3)
        for i in range(n+1):
            x, y, z = mix(a, b, i/n)
            m.box(x, y, z, .07, .07, 1.05, STEEL, top=False, bottom=False)
        if m.detail:
            for h in (.25, .52, .79):
                m.wire((*a[:2], a[2]+h), (*b[:2], b[2]+h), .014, STEEL)


def hull(m):
    # The river side is notched where a ferry noses in at each berth.
    w, l = HALF_X, HALF_Y
    ring = [(w,-l), (w,l), (-w,l)]
    for y in reversed(BERTHS):
        ring += [(-w,y+1.6), (-w+1.5,y+1.6), (-w+1.5,y-1.6), (-w,y-1.6)]
    ring.append((-w,-l))
    m.prism(ring, -.9, D-.16, HULL, cap=False)
    m.prism(ring, D-.16, D, EDGE, cap=DECK)
    for y in BERTHS:
        for s in (-1, 1):
            # Tall fender frame with upright rubber cylinders.
            c = y+s*2.85
            m.box(-w-.16, c, -.75, .3, 2.3, D+1.75, HULL)
            for i in range(4 if m.detail else 2):
                v = c+((i-1.5)*.55 if m.detail else (i-.5)*1.1)
                m.column(-w-.38, v, -.65, .19 if m.detail else .3, D+1.55, RUBBER, 7 if m.detail else 4)


def berth(m, y):
    """Inclined ramp to a small platform, then the hinged boarding flap."""
    path = [(.7,D+.04), (-3.0,D+.62), (-4.1,D+.62), (-6.3,D+.5)]
    for (x0,z0), (x1,z1) in zip(path, path[1:]):
        m.quad((x1,y-.95,z1), (x0,y-.95,z0), (x0,y+.95,z0), (x1,y+.95,z1), PLATE)
        m.quad((x1,y+.95,z1-.12), (x0,y+.95,z0-.12), (x0,y-.95,z0-.12), (x1,y-.95,z1-.12), HULL)
        for s in (-1, 1):
            v = y+s*.98
            face = ((x1,v,z1-.14), (x0,v,z0-.14), (x0,v,z0+.1), (x1,v,z1+.1))
            m.quad(*(face if s < 0 else face[::-1]), ALUMINUM)
            m.beam((x0,v,z0+1.02), (x1,v,z1+1.02), .05, ALUMINUM, 4 if m.detail else 3)
            if m.detail:
                n = 3 if x0 > 0 else 1 if x0 > -3.5 else 2
                for i in range(n):
                    a, b = mix((x0,v,z0),(x1,v,z1),i/n), mix((x0,v,z0),(x1,v,z1),(i+1)/n)
                    m.beam(a, (*a[:2],a[2]+1.02), .035, ALUMINUM, 4)
                    m.beam(a, (*b[:2],b[2]+1.02), .025, ALUMINUM, 3)
    for s in (-1, 1):
        m.box(-3.6, y+s*.85, D, .14, .14, .5, FRAME, top=False, bottom=False)
        # Hoist posts for the flap.
        m.box(-4.35, y+s*1.25, D, .18, .18, 2.0, HULL, bottom=False)


def canopy(m):
    arch = ARCH if m.detail else ARCH[::2]
    # Each bay of fabric swells between its ribs.
    rows = []
    n = BAYS*(4 if m.detail else 2)
    for i in range(n+1):
        t = i/n*BAYS % 1
        rise = 4*t*(1-t)*.32
        y = -SPAN+2*SPAN*i/n
        rows.append([(x,y,D+h+rise*(.35 if j in (0,len(arch)-1) else 1)) for j,(x,h) in enumerate(arch)])
    for a, b in zip(rows, rows[1:]):
        for j in range(len(arch)-1):
            p, q, r, s = a[j], b[j], b[j+1], a[j+1]
            m.quad(p, q, r, s, FABRIC)
            m.quad(*[(x,y,z-.07) for x,y,z in (s,r,q,p)], LINING)
    under = [(x,h-.16) for x,h in arch]
    ribs = range(BAYS+1) if m.detail else (0,3,6,BAYS)
    for k in ribs:
        y = -SPAN+2*SPAN*k/BAYS
        for a, b in zip(under, under[1:]):
            m.beam((a[0],y,D+a[1]), (b[0],y,D+b[1]), .07 if k in (0,BAYS) else .05, FRAME, 4 if m.detail else 3)
    for x, h in (under[0], under[-1]):
        m.beam((x,-SPAN,D+h), (x,SPAN,D+h), .075, FRAME, 4)
    # Posts with branching struts, clear of the gangway and ramps.
    for y in (-SPAN,-3.633,3.633,SPAN):
        for x, top, arms in ((3.55,3.35,((2.45,4.12),(4.35,2.75))), (-2.35,4.55,((-.55,4.75),(-4.3,3.85)))):
            m.column(x, y, D, .1, top, FRAME, 6 if m.detail else 4, cap=False)
            if m.detail:
                for u, h in arms:
                    m.beam((x,y,D+top-1.15), (u,y,D+h), .055, FRAME, 4)
        if m.detail:
            m.beam((3.55,y,D+2.75), (-2.35,y,D+3.75), .05, FRAME, 4)
    # Small floodlights near the tops of the posts.
    for y in (-SPAN,-3.633,3.633,SPAN):
        for x, z, side in ((3.55,2.7,-1), (-2.35,3.3,1)):
            m.box(x+side*.22, y, D+z, .26, .3, .2, lit("ffe6bd"))
            m.light(x+side*.4, y, D+z-.1, 6.5, "ffd8a2", True)


def furniture(m):
    # Blank ticket cabinets by the gangway, benches, screens and bins.
    for y in (3.05, 4.2):
        m.box(3.0, y, D, .65, .8, 1.85, "59686f", top="7c898d", bottom=False)
        if m.detail:
            m.quad((2.665,y+.28,D+1.05), (2.665,y-.28,D+1.05), (2.665,y-.28,D+1.55), (2.665,y+.28,D+1.55), glass("28414f"))
    for y in (-5.6, -8.0, 7.0):
        m.box(3.2, y, D+.42, .5, 1.9, .08, "a88762")
        if m.detail:
            for s in (-1, 1):
                m.box(3.2, y+s*.7, D, .42, .08, .42, STEEL, top=False, bottom=False)
    # Windscreens at the south end and shore side.
    for a, b in (((3.9,-10.6),(.9,-10.6)), ((4.15,-9.6),(4.15,-4.4))):
        n = 2 if a[1] == b[1] else 3
        m.quad((*a,D+.25), (*b,D+.25), (*b,D+2.15), (*a,D+2.15), clear_glass("b7d3d6"))
        for i in range(n+1):
            m.box(*mix(a,b,i/n), D, .08, .08, 2.2, FRAME, bottom=False)
    if m.detail:
        for y in (5.5, 6.05):
            m.column(3.2, y, D, .26, .95, "66716f", 8)
        m.box(-4.0, 0, D, .8, 2.0, .95, "d8dbd7", bottom=False)
        # Life ring on the river rail.
        from math import cos, sin, tau
        ring = [(-4.93, 2.6+.33*cos(tau*i/10), D+.6+.33*sin(tau*i/10)) for i in range(10)]
        m.rail(ring, .065, "e2673a", 4, True)
        for x in (-4.6, 4.6):
            for y in (-12.75, 12.75):
                m.column(x, y, D, .16, .38, EDGE, 8)
                m.column(x, y, D+.38, .25, .1, EDGE, 8)


def piles(m):
    for s in (-1, 1):
        for x in (-3.4, 3.4):
            y = s*14.75
            m.column(x, y, -1.2, .46, 7.9, PILE, 14 if m.detail else 7, cap="4a4d4e")
            # Collar cantilevered from the barge end.
            for t in (-1, 1):
                m.box(x+t*.72, s*14.5, D-.32, .24, 1.62, .3, EDGE)
                if m.detail:
                    m.beam((x+t*.72,s*13.72,-.35), (x+t*.72,s*15.1,D-.3), .09, EDGE, 4)
            m.box(x, s*15.42, D-.32, 1.68, .24, .3, EDGE)


def gangway(m):
    a, b = WAY
    wide = 1.62
    def at(t, s, h=0):
        x, y, z = mix(a, b, t)
        return x, y+s*wide, z+h
    m.quad(at(0,-1), at(1,-1), at(1,1), at(0,1), PLATE)
    m.quad(at(0,1,-.2), at(1,1,-.2), at(1,-1,-.2), at(0,-1,-.2), HULL)
    def chord(t):
        return 1.08+.72*4*t*(1-t)
    n = 12 if m.detail else 6
    for s in (-1, 1):
        face = (at(0,s,-.22), at(1,s,-.22), at(1,s,.1), at(0,s,.1))
        m.quad(*(face if s < 0 else face[::-1]), ALUMINUM)
        for i in range(n):
            t, u = i/n, (i+1)/n
            m.beam(at(t,s,chord(t)), at(u,s,chord(u)), .075, ALUMINUM, 4)
            m.beam(at(t,s), at(t,s,chord(t)), .045, ALUMINUM, 4 if m.detail else 3)
            lo, hi = (t, u) if i < n/2 else (u, t)
            m.beam(at(lo,s), at(hi,s,chord(hi)), .04, ALUMINUM, 4 if m.detail else 3)
        m.beam(at(1,s), at(1,s,chord(1)), .06, ALUMINUM, 4)
        if m.detail:
            for h in (.35, .65, .95):
                m.wire(at(0,s*.95,h), at(1,s*.95,h), .02, ALUMINUM)
    # Freestanding pile bent just off the bulkhead.
    x, y, z = mix(a, b, .955)
    m.box(x, y, z-.62, .9, 4.1, .38, "b9b6ad")
    for s in (-1, 1):
        m.column(x, y+s*1.35, -1.2, .3, z+.6, PILE, 8 if m.detail else 5, cap=False)
    # Hinged plate, gate frame and a blank banner on the promenade.
    m.quad((19.9,-1.45,.62), (21.5,-1.45,SHORE+.03), (21.5,1.61,SHORE+.03), (19.9,1.61,.62), "a9aeab")
    for s in (-1, 1):
        m.box(20.55, .08+s*1.85, .1, .16, .16, 2.95, STEEL, bottom=False)
        if m.detail:
            m.box(20.55, .08+s*2.35, .1, .1, .1, 2.45, STEEL, bottom=False)
            for h in (.6, 1.2, 1.8, 2.4):
                m.beam((20.55,.08+s*1.85,.1+h), (20.55,.08+s*2.35,.1+h), .03, STEEL, 3)
    m.box(20.55, .08, 3.0, .16, 3.86, .16, STEEL)
    m.column(20.75, 3.4, .1, .055, 4.75, STEEL, 6 if m.detail else 4)
    m.box(20.75, 3.86, 2.85, .05, .8, 1.85, BANNER)
    m.light(20.2, .1, 2.9, 5, "ffdca8", True)


def deck_rails(m):
    x, y = HALF_X-.18, HALF_Y-.18
    railing(m, [(x,-1.5,D), (x,-y,D), (-x,-y,D), (-x,-12.5,D)])
    railing(m, [(x,2.35,D), (x,y,D), (-x,y,D), (-x,12.5,D)])
    railing(m, [(-x,-4.25,D), (-x,4.25,D)])


PLACE = dict(name="Brooklyn Bridge Park Pier 6 Ferry Landing", at=[-74.00205841, 40.69231675],
             angle=-19.8, group="attraction", anchor=[0,0,7], view=[5,0,2,19.75,57,58], detail=60,
             area=[(-6.6,-15.6),(5.6,-15.6),(5.6,-2),(21.4,-2.4),(21.4,2.6),(5.6,2.6),(5.6,15.6),(-6.6,15.6)],
             # Only the surveyed barge and gangway, stopping short of the bulkhead.
             pierCut=[[0,0,11.2,28.2], [12.6,.2,14.9,4.4]])


def build(m):
    hull(m)
    for y in BERTHS:
        berth(m, y)
    deck_rails(m)
    furniture(m)
    canopy(m)
    piles(m)
    gangway(m)
