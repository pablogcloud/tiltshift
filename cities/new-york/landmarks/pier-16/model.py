"""Pier 16, the timber deck of the South Street Seaport.

Local x runs out along the pier into the East River, y toward Pier 17.
Outlines follow the city survey. The map's shore is flatter than the real
one, so the deck sits lower than its surveyed height and short timber aprons
meet the neighboring ground. No ships, floats without a record, or lettering.
"""
from math import atan2, cos, hypot, pi, sin
from art import glass, lit, metal, pavement, pavers, water, window

G = .9                  # deck, above the map's waterfront
SPINE = -3.6            # center joint of the plank pattern
BOARDS = [pavement(c) for c in ("ab947f", "a58f7b", "af9983")]
PLAZA = [pavement(c) for c in ("b8a08a", "b29a85", "bca58f")]
PANEL = pavement("aeb1ae")
CONCRETE = "c6c2b8"
BEAM = "6f5d4e"
UNDER = "4d4239"
PILE = "5f5044"
TIMBER = "a58d76"
STEEL = metal("aab1b2")
DARK = metal("3b3f42")
SHADE = water("2f7f9b")
CORRUGATED = "e3e4df"
BLUE = "35568a"
NAVY = "2b426b"
RED = "8d2f35"
WOOD = "645349"

# Water edge, walked with the deck on the left.
WEST = [(-69.3,-.2), (-67.1,-14.5)]
SOUTH = [(-67.1,-14.5), (11.3,-14.3), (57.2,-14.1), (81.6,-13.7)]
HEAD = [(81.6,-13.7), (80.9,6.8)]
NORTH = [(80.9,6.8), (37,6.9), (24,7), (23.8,12.5), (-18.2,12.1), (-19,26)]
SHORE = SOUTH+HEAD[1:]+NORTH[1:]
FLOAT = [(53.3,-26.1), (60.7,-26.3), (60.9,-16.4), (53.5,-16.2)]

# Survey outlines, simplified: ticket booth, pilothouse and deck kiosk.
BOOTH = (-64.45, -58.9, 1.2, 10.0)
KIOSK = (12.2, 22.9, 4.3, 12.4)

PLACE = dict(name="Pier 16", at=[-74.0026682,40.7052521], angle=-50, group="attraction",
             order=24, anchor=[10,-4,5], view=[0,3,2,18.22,56,12], detail=95,
             area=[(-80.6,12.8),(-69.3,12.7),(-69.3,-.2)]+SHORE+[(-27,34.6),(-80.6,34.6)],
             replace=[[-63.5,5.6,11.6,9.6],[-40.5,.8,6.4,4.4],[17,8.9,12,9.6]],
             clear=[[(-80.6,12.8),(-69.3,12.7),(-69.3,-.2)]+SHORE+[(-27,34.6),(-80.6,34.6)]],
             pierCut=[[(-67.1,-15.3),(82.4,-14.5),(81.7,7.5),(-67.1,7.5)],
                      [(-18.3,7.4),(24.4,7.4),(24.4,13),(-18.3,12.7)],
                      [(52.6,-26.9),(61.5,-27),(61.5,-14),(52.6,-14)]])


def clip(poly, a, b, c):
    """Keep the part of a convex polygon where a*x + b*y <= c."""
    out = []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        s, t = a*p[0]+b*p[1]-c, a*q[0]+b*q[1]-c
        if s <= 0:
            out.append(p)
        if s*t < 0:
            k = s/(s-t)
            out.append((p[0]+(q[0]-p[0])*k, p[1]+(q[1]-p[1])*k))
    return out


def fan(m, ring, z, tint):
    for i in range(1, len(ring)-1):
        a, b, c = ring[0], ring[i], ring[i+1]
        if abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])) > .002:
            m.tri((*a,z), (*b,z), (*c,z), tint)


def planks(m, ring, slope, tints, step=1.45, y0=SPINE):
    """Diagonal board courses. Neighboring courses share their edges."""
    if not m.detail:
        fan(m, ring, G, tints[0])
        return
    at = [x-slope*(y-y0) for x, y in ring]
    i = int(min(at)//step)
    while i*step < max(at):
        part = clip(clip(ring, -1, slope, -i*step+slope*y0), 1, -slope, (i+1)*step-slope*y0)
        if len(part) > 2:
            fan(m, part, G, tints[(i*7+i//3) % 3])
        i += 1


def deck(m):
    south = [(-67.1,-14.5), (81.6,-13.7), (81.25,SPINE), (-68.78,SPINE)]
    outer = [(24,SPINE), (81.25,SPINE), (80.9,6.8), (24,7)]
    middle = [(-18.2,SPINE), (24,SPINE), (24,7), (23.8,12.5), (-18.2,12.1)]
    inner = [(-68.78,SPINE), (-18.2,SPINE), (-18.2,12.1), (-69.3,12.755), (-69.3,-.2)]
    # The boards change direction along the pier and mirror at its spine.
    for ring, side in ((south,-1), (outer,1), (middle,1), (inner,1)):
        for lo, hi, way in ((-90,-18.2,1), (-18.2,24,1), (24,90,-1)):
            part = clip(clip(ring, -1, 0, -lo), 1, 0, hi)
            if len(part) > 2:
                planks(m, part, side*way*.9, BOARDS)
    # Entrance plaza with its long paved panel.
    for ring in ([(-80.6,12.9),(-73,12.80),(-73,34.6),(-80.6,34.6)],
                 [(-73,12.80),(-27,12.21),(-27,15.5),(-73,15.5)],
                 [(-73,23),(-27,23),(-27,31.2),(-73,31.2)],
                 [(-27,12.21),(-18.2,12.1),(-19,26),(-27,34.6)]):
        planks(m, ring, .9, PLAZA)
    fan(m, [(-73,15.5),(-27,15.5),(-27,23),(-73,23)], G, PANEL)
    # Two broad timber seats along the Pier 17 side.
    for y, h in ((31.2,.35), (32.9,.7)):
        m.quad((-73,y,G+h-.35), (-27,y,G+h-.35), (-27,y,G+h), (-73,y,G+h), BEAM)
        m.quad((-73,y,G+h), (-27,y,G+h), (-27,y+1.7,G+h), (-73,y+1.7,G+h), PLAZA[1])
        for x, s in ((-73,-1), (-27,1)):
            end = ((x,y,G), (x,y+1.7,G), (x,y+1.7,G+h), (x,y,G+h))
            m.quad(*(end if s > 0 else end[::-1]), BEAM)
    m.quad((-27,34.6,-.3), (-73,34.6,-.3), (-73,34.6,G+.7), (-27,34.6,G+.7), CONCRETE)
    # Aprons ease the deck down onto the esplanade and the Pier 17 forecourt.
    low = .05
    for a, b, c, d in (((-67.1,-14.5),(-69.3,-.2),(-71.9,-.2),(-69.7,-14.5)),
                       ((-69.3,-.2),(-69.3,12.755),(-71.9,10.3),(-71.9,-.2)),
                       ((-69.3,12.755),(-80.6,12.9),(-83.2,10.3),(-71.9,10.3)),
                       ((-80.6,12.9),(-80.6,34.6),(-83.2,37.2),(-83.2,10.3)),
                       ((-80.6,34.6),(-73,34.6),(-73,37.2),(-83.2,37.2)),
                       ((-27,34.6),(-19,26),(-16.7,26.9),(-25,36.6))):
        m.quad((*a,G), (*b,G), (*c,low), (*d,low), BOARDS[0])
    m.tri((-73,34.6,G), (-73,34.6,low), (-73,37.2,low), BEAM)
    m.tri((-27,34.6,low), (-27,34.6,G), (-25,36.6,low), BOARDS[0])
    m.tri((-67.1,-14.5,low), (-67.1,-14.5,G), (-69.7,-14.5,low), BEAM)
    m.tri((-19,26,G), (-19,26,low), (-16.7,26.9,low), BEAM)


def edge(m):
    """Timber face, wale, bullrail and fender piles at the water."""
    for i, (a, b) in enumerate(zip(SHORE, SHORE[1:])):
        w = m.wall(a, b)
        # Carry the shade around outside corners.
        ends = []
        for j in (i, i+1):
            turn = 0
            if 0 < j < len(SHORE)-1:
                (x0,y0), (x1,y1), (x2,y2) = SHORE[j-1:j+2]
                turn = (x1-x0)*(y2-y1)-(y1-y0)*(x2-x1)
            ends.append(1.7 if turn > 20 else 0)
        n = max(1, round(w.length/3.1))
        m.quad(w.pt(0,-.6), w.pt(w.length,-.6), w.pt(w.length,G-.32), w.pt(0,G-.32), UNDER)
        m.quad(w.pt(0,G-.32), w.pt(w.length,G-.32), w.pt(w.length,G), w.pt(0,G), BEAM)
        # Shaded water closes the seam left by the survey deck.
        m.quad(w.pt(-ends[0],.13), w.pt(-ends[0],.13,1.7), w.pt(w.length+ends[1],.13,1.7), w.pt(w.length+ends[1],.13), SHADE)
        w.box(w.length/2, G, w.length, .3, .26, TIMBER, -.16)
        if m.detail:
            w.box(w.length/2, .3, w.length, .16, .2, PILE, .08)
        for i in range(n if m.detail else max(1, n//3)):
            k = (i+.5)*w.length/(n if m.detail else max(1, n//3))
            m.column(*w.xy(k,.24), -.6, .2, G+.62+.1*(i%2), PILE, 6 if m.detail else 4)
    for x, y in ((82,-14.1), (81.3,7.2), (24.4,7.4), (24.1,12.9)):
        for dx, dy in ((0,0), (-.5,.1), (-.1,.5)) if m.detail else ((0,0),):
            m.column(x+dx, y+dy, -.6, .24, G+1.35, PILE, 7 if m.detail else 5, cap=TIMBER)


def railing(m, a, b, z=G, h=1.08, step=2.5):
    length = hypot(b[0]-a[0], b[1]-a[1])
    n = max(1, round(length/step))
    m.beam((*a,z+h), (*b,z+h), .055 if m.detail else .08, STEEL, 4 if m.detail else 3)
    if m.detail:
        for k in (.3, .56, .82):
            m.wire((*a,z+k), (*b,z+k), .018, "b9bfbf")
    for i in range(0, n+1, 1 if m.detail else 4):
        x, y = (p+(q-p)*i/n for p, q in zip(a, b))
        m.box(x, y, z, .09, .09, h, STEEL, atan2(b[1]-a[1], b[0]-a[0]), bottom=False, top=False)


def rails(m):
    for a, b in (((-68.6,-.4),(-66.5,-13.9)), ((-66.5,-13.9),(-33,-13.8)), ((-29.6,-13.8),(56.3,-13.5)),
                 ((60,-13.45),(81,-13.1)), ((81,-13.1),(80.3,6.2)), ((80.3,6.2),(24.6,6.4)),
                 ((11.6,11.8),(-17.6,11.5)), ((-17.6,11.5),(-18.4,24.9)), ((-72.9,34.4),(-27.1,34.4))):
        railing(m, a, b, G+.7 if a[1] > 30 else G)
    # Low enclosure around the kiosk's seating deck.
    for a, b in (((7.2,3.4),(7.2,-3.6)), ((7.2,-3.6),(32.4,-3.5)), ((32.4,-3.5),(32.6,2.8))):
        railing(m, a, b, h=.95)
    if m.detail:
        for i in range(6):
            x, y = 13.6+3.4*i, -1.1+(i%2)*1.7
            m.column(x, y, G, .06, .7, DARK, 5, cap=False)
            m.column(x, y, G+.7, .5, .06, TIMBER, 9)
            for s in (-1,1):
                m.box(x+s*.95, y, G, .42, .42, .45, DARK, bottom=False)


def lamp(m, x, y):
    """Tall pole with paired floodlight boxes above a crossbar."""
    m.box(x, y, G, .75, .75, .5, CONCRETE, bottom=False)
    m.box(x, y, G+.5, .2, .2, 8.4, DARK, bottom=False)
    m.box(x, y, G+8.75, .14, 1.5, .12, DARK)
    for s in (-1,1):
        m.box(x, y+s*.85, G+8.68, .42, .62, .3, DARK, bottom=False)
        cy = y+s*.85
        m.quad((x-.19,cy+.28,G+8.66), (x+.19,cy+.28,G+8.66), (x+.19,cy-.28,G+8.66), (x-.19,cy-.28,G+8.66),
               lit("ffe3b4"))
    if m.detail:
        m.box(x, y, G+6.9, .08, 2, .08, DARK)
    m.light(x, y, G+8.6, 17, "ffcf94", True)


def booth(m):
    """Corrugated ticket booth with a blue fascia, rounded toward the city."""
    x0, x1, y0, y1 = BOOTH
    H = 3.35             # surveyed roof height, 11 ft
    n = 8 if m.detail else 5
    nose = [(-66.1+2.0*cos(pi/2+pi*i/n), 5.67+2.0*sin(pi/2+pi*i/n)) for i in range(n+1)]
    ring = [(x0,y0), (x1,y0), (x1,y1), (x0,y1), (x0,7.67)]+nose+[(x0,3.67)]
    m.prism(ring, G, G+H-.75, CORRUGATED, cap=False)
    out = [(x0-.25,y0-.25), (x1+.25,y0-.25), (x1+.25,y1+.25), (x0-.25,y1+.25), (x0-.25,7.92)]
    out += [(-66.1+2.25*cos(pi/2+pi*i/n), 5.67+2.25*sin(pi/2+pi*i/n)) for i in range(n+1)]+[(x0-.25,3.42)]
    m.prism(out, G+H-.75, G+H, BLUE, cap="b9bdba", bottom=True)
    walls = m.walls(ring)
    if m.detail:
        for w in walls[:3]:
            for i in range(int(w.length/.62)):
                w.panel(.31+.62*i, G+.1, .07, H-.95, "cfd1cc", .03)
    # Service windows, one still open in the evening.
    for w, bays in ((walls[1],3), (walls[2],2), (walls[0],2)):
        for i in range(bays):
            s = (i+.5)*w.length/bays
            w.panel(s, G+1.02, w.length/bays-.7, 1.18, NAVY, .06)
            w.panel(s, G+1.1, w.length/bays-.9, 1.0,
                    window("71828c") if w is walls[1] and i == 1 else glass("34454f"), .09)
            if m.detail:
                w.box(s, G+.94, w.length/bays-.6, .3, .07, STEEL, .18)
    # Blank sign panel over the ticket windows and a small roof unit.
    m.box(x1-.15, 5.6, G+H, .16, 5.6, .7, NAVY, bottom=False)
    m.box(-61.9, 4.2, G+H, 1.3, 1.1, .6, STEEL, bottom=False)
    if m.detail:
        m.box(-62.1, 7.6, G+H, .8, .8, .4, STEEL, bottom=False)


def pilothouse(m):
    """Preserved wooden tug pilothouse on the deck, bowed toward the city."""
    n = 10 if m.detail else 6
    cx, cy, r = -41.4, .78, 1.72

    def plan(k):
        return [(-37.9+k,cy-r-k), (-37.9+k,cy+r+k)]+[
            (cx+(r+k)*cos(pi/2+pi*i/n), cy+(r+k)*sin(pi/2+pi*i/n)) for i in range(n+1)]
    body = plan(0)
    m.prism(body, G, G+.55, "2d332f", cap=False)
    m.prism(body, G+.55, G+1.55, WOOD, cap=False)
    m.prism(body, G+1.55, G+2.75, RED, cap=False)
    m.prism(plan(.32), G+2.75, G+3.02, RED, cap="a39d92", bottom=True)
    m.prism(plan(.05), G+3.02, G+3.14, "8f8a80", cap="a8a297")
    for i, w in enumerate(m.walls(body)):
        if w.length > 3:
            for j in range(3):
                w.panel((j+.5)*w.length/3, G+1.68, w.length/3-.24, .92, glass("4a5a5f"))
        elif w.length > .3:
            w.panel(w.length/2, G+1.68, w.length-.14, .92, glass("4a5a5f"))
    if m.detail:
        # The name board stays blank.
        for i in range(3, 7):
            a, b = body[2+i], body[3+i]
            m.wall(a, b).panel(hypot(b[0]-a[0],b[1]-a[1])/2, G+1, hypot(b[0]-a[0],b[1]-a[1]), .42, "2a3230", .05)
        for k in (.6, 1.5):
            m.edge(plan(.03), G+k, .035, RED, 4)


def kiosk(m):
    """Low blue deck kiosk and its service counter."""
    x0, x1, y0, y1 = KIOSK
    H = 2.74             # surveyed roof height, 9 ft
    mid = 15.4
    m.box((mid+x1)/2, (y0+y1)/2, G, x1-mid, y1-y0, H-.18, "52789b", top=False, bottom=False)
    m.box((mid+x1)/2, (y0+y1)/2, G+H-.18, x1-mid+.4, y1-y0+.2, .18, "3d4246")
    m.box((x0+mid)/2-.1, (y0+y1)/2+.6, G, mid-x0-.5, 6, H-.5, "c9c3b6", top="b9b4a9", bottom=False)
    south = m.wall((mid,y0), (x1,y0))
    for i in range(3):
        s = (i+.5)*south.length/3
        south.panel(s, G+1, 1.9, 1.15, window("7a7464") if i == 1 else glass("34424a"))
        if m.detail:
            south.box(s, G+.92, 2.1, .42, .08, TIMBER, .22)
    m.quad((mid,y0-1.3,G+2.2), (x1,y0-1.3,G+2.2), (x1,y0-.12,G+2.5), (mid,y0-.12,G+2.5), "d9d3c4")
    m.quad((mid,y0-.12,G+2.47), (x1,y0-.12,G+2.47), (x1,y0-1.3,G+2.17), (mid,y0-1.3,G+2.17), "b8b2a4")
    if m.detail:
        for x in (mid+.1, x1-.1):
            m.beam((x,y0-1.25,G), (x,y0-1.25,G+2.18), .04, DARK, 4)
        east = m.wall((x1,y0), (x1,y1))
        for i in range(3):
            east.panel((i+.5)*east.length/3, G+1.05, 1.3, .9, glass("34424a"))
        m.box(20.4, 9.6, G+H, 1.5, 1.2, .5, STEEL, bottom=False)
        m.box(17.6, 9.9, G+H, .7, .7, .4, STEEL, bottom=False)
    m.light(19, y0-.8, G+2.1, 6, "ffc98c", True)


def landing(m):
    """Surveyed float on the Pier 15 side with its hinged gangway."""
    m.prism(FLOAT, -.5, .5, UNDER, cap="9a9b96")
    for w in m.walls(FLOAT):
        m.quad(w.pt(-1.2,.12), w.pt(-1.2,.12,1.2), w.pt(w.length+1.2,.12,1.2), w.pt(w.length+1.2,.12), SHADE)
    a, b = (58.2,-13.9,G+.03), (57.6,-24.2,.62)
    w = m.wall(b[:2], a[:2])
    for s in (-1,1):
        p, q = (*w.xy(0,s*.8),b[2]), (*w.xy(w.length,s*.8),a[2])
        for h in (0,1):
            m.beam((*p[:2],p[2]+h), (*q[:2],q[2]+h), .06, STEEL, 4)
        for i in range(8 if m.detail else 0):
            lo, hi = ([u+(v-u)*k/8 for u, v in zip(p, q)] for k in ((i,i+1) if i % 2 else (i+1,i)))
            m.beam(lo, (*hi[:2],hi[2]+1), .035, STEEL, 3)
    m.quad((*w.xy(0,.8),b[2]), (*w.xy(w.length,.8),a[2]), (*w.xy(w.length,-.8),a[2]), (*w.xy(0,-.8),b[2]), "b5b6b0")
    m.quad((*w.xy(0,-.8),b[2]-.06), (*w.xy(w.length,-.8),a[2]-.06), (*w.xy(w.length,.8),a[2]-.06), (*w.xy(0,.8),b[2]-.06), UNDER)
    for x, y in ((52.9,-25), (61.3,-25.3), (52.9,-17.4)):
        m.column(x, y, -.6, .26, 3, PILE, 7 if m.detail else 4)


def build(m):
    deck(m)
    edge(m)
    rails(m)
    for x, y in ((-52,14.2), (-23,14.2), (-19,-3.6), (11.5,-1.8), (42,-3.6), (66,-3.6)):
        lamp(m, x, y)
    booth(m)
    pilothouse(m)
    kiosk(m)
    landing(m)
