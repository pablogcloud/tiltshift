"""Pier 8, Brooklyn Marine Terminal. A finger pier almost filled by one steel
transit shed under three long gables, with narrow working aprons on the water.

Local x runs along the pier toward Columbia Street, y toward Pier 7. Heights
above G are measured from the pier deck. The shore is flatter on the map than
on site, so the shoreward end of each apron eases down to the paved upland.
"""
from art import glass, lit, metal, pavers, room_window, standing_seam

G = .95                         # deck above the paved upland
WEST, EAST = -103.7, 104        # end walls
HALF = 39.8                     # side walls
RIDGES = (-26.25, 0, 26.25)
VALLEY = 13.1
TOP, LOW, EAVE = 11.1, 7.42, 7.15   # ridge, valley and side eave above the deck
BAY = 12.17                     # pairs of structural bays, from the ridge vents
VENT0 = 73.65

DECK = [(-104.8,-48.2),(99.1,-49),(106.5,-49),(106.5,48.2),(-104.4,49.1),(-108.8,45.2),(-109.2,-43.9)]

ROOF = standing_seam("b9b7ae")
PATCH = standing_seam("b3aaa0")
NEW = standing_seam("9aa5ab")
GUTTER = "8f8c86"
LIGHT = glass("8b9086")         # weathered translucent roof panels
BLUE = standing_seam("a6d5e6")
PALE = "c6e4ee"
TRIM = "2f7ea6"
DOOR = metal("3c6c8c")
BASE = "687f8c"
FASCIA = "c9c7bd"
BRICK = "ded9cc"
BLOCK = glass("a9b8b4")
VOID = "2c3136"
CONCRETE = pavers("b8ab98")
EDGE = "8d857a"
TIMBER = "5d5145"
PILE = "4f473e"
YELLOW = "e2bf3e"
STEEL = metal("8d9490")

PLACE = dict(name="Brooklyn Pier 8", at=[-74.0043255, 40.6903237], angle=-19.8, group="building",
             view=[34,-6,3,17.95,58,-46], detail=70, replace=[[0,0,214,82]],
             pierCut=[DECK], clear=[DECK])


def height(y):
    """Roof height above the deck at a distance across the shed."""
    if abs(y) > 26.25:
        return TOP-(TOP-EAVE)*(abs(y)-26.25)/(HALF+.3-26.25)
    d = min(abs(y-r) for r in RIDGES)
    return max(LOW, TOP-(TOP-LOW)*d/12.15)


def profile(y0, y1):
    """Roofline points from y0 to y1, breaking at each ridge and gutter."""
    marks = {y0, y1, *RIDGES}
    for v in (-VALLEY, VALLEY):
        marks |= {v-.95, v+.95}
    return [(y, height(y)) for y in sorted(marks) if y0 <= y <= y1]


def roof(m):
    x0, x1 = WEST-.35, EAST+.8
    line = profile(-HALF-.3, HALF+.3)
    for (a, h), (b, k) in zip(line, line[1:]):
        flat = abs(h-k) < .01
        m.quad((x0,a,G+h), (x1,a,G+h), (x1,b,G+k), (x0,b,G+k), GUTTER if flat else ROOF)
    # Deep painted fascia at both gable ends.
    for x, s in ((x1,1), (x0,-1)):
        for (a, h), (b, k) in zip(line, line[1:]):
            face = ((x,a,G+h-.75), (x,b,G+k-.75), (x,b,G+k), (x,a,G+h))
            m.quad(*(face if s > 0 else face[::-1]), FASCIA)
            inner = x-s*(.8 if s > 0 else .35)
            soffit = ((x,a,G+h-.75), (inner,a,G+h-.75), (inner,b,G+k-.75), (x,b,G+k-.75))
            m.quad(*(soffit if s > 0 else soffit[::-1]), TRIM)
    for s in (-1, 1):
        y = s*(HALF+.3)
        m.box((x0+x1)/2, y+s*.08, G+EAVE-.3, x1-x0, .22, .3, STEEL)

    def panel(u, y, w, d, tint, lift=.045):
        """A patch lying on the slope, given by its centre and size."""
        a, b = y-d/2, y+d/2
        m.quad((u-w/2,a,G+height(a)+lift), (u+w/2,a,G+height(a)+lift),
               (u+w/2,b,G+height(b)+lift), (u-w/2,b,G+height(b)+lift), tint)

    # Repaired and weathered areas seen from above.
    panel(-91, 36.7, 23, 6, NEW)
    for u, y, w, d in ((-38,-6,18,8.5), (-10,-5.6,17,8.5), (-28,-32,42,7.5), (46,-31.5,21,8),
                       (92,-35.2,9,6.5), (-65,32.4,24,6)):
        panel(u, y, w, d, PATCH, .025)
    for k in range(-2, 15):
        c = VENT0-BAY*k
        for r in RIDGES:
            if r == 0 and (k < 0 or k == 8):
                continue        # offices at the head house, one blanked pair
            for s in (-1, 1):
                if m.detail:
                    for d in (-2.95, 2.95):
                        panel(c+d, r+s*6.3, 3.9, 1.35, LIGHT, .07)
                else:
                    panel(c, r+s*6.3, 9.6, 1.1, LIGHT, .07)
        if 0 <= k <= 12:
            w = 1.3 if k == 8 else 2.1
            m.box(c, .2, G+TOP-.35, w, w, 1.27, STEEL, top="b9b5ab", bottom=False)
    m.box(94.5, -.2, G+TOP-.35, 1.3, 1.5, 1.2, STEEL, top="d8d8d2", bottom=False)
    if m.detail:
        for u, y in ((-39,-34), (52.3,-34.5), (52.5,34.5), (82.9,8.2), (74.2,-10.4), (-38.6,34.6)):
            m.column(u, y, G+height(y)-.1, .16, 1.1, STEEL, 6)
        for u in (0, 73.6):      # expansion joints
            for (a, h), (b, k) in zip(line, line[1:]):
                m.quad((u-.12,a,G+h+.09), (u+.12,a,G+h+.09), (u+.12,b,G+k+.09), (u-.12,b,G+k+.09), "a5a298")
        m.wire((88,2.6,G+TOP-.8), (88,2.6,G+TOP+2.4), .03, STEEL)


def gable(m, x, y0, y1, tint, s=1, low=0):
    """End wall below the roof line, facing the shore if s is 1."""
    line = profile(y0, y1)
    for (a, h), (b, k) in zip(line, line[1:]):
        face = ((x,a,G+low), (x,b,G+low), (x,b,G+k-.4), (x,a,G+h-.4))
        m.quad(*(face if s > 0 else face[::-1]), tint)


def rollup(m, w, s, width, h, z=G):
    """Tall ribbed shutter in a painted frame."""
    w.panel(s, z, width+.7, h+.4, TRIM, .05)
    w.panel(s, z+.03, width, h, DOOR, .1)
    if m.detail:
        for i in range(1, 6):
            w.panel(s, z+h*i/6, width, .07, "2b5573", .125)


def sides(m):
    n = 17
    for a, b in (((WEST,-HALF),(EAST,-HALF)), ((EAST,HALF),(WEST,HALF))):
        w = m.wall(a, b)
        m.quad(w.pt(0,G), w.pt(w.length,G), w.pt(w.length,G+EAVE), w.pt(0,G+EAVE), BLUE)
        w.panel(w.length/2, G, w.length, 1.75, BASE, .03)
        for i in range(n):
            s = w.length*(i+.5)/n
            rollup(m, w, s, 4.6, 5.1)
            if m.detail:
                j = s+BAY/2 if i < n-1 else s+4.6
                w.box(j, G+.9, .2, .2, EAVE-1.2, STEEL, .14)      # downspout
                w.box(j, G, .75, .6, .95, YELLOW, .32)
                for d in (-2.95, 2.95):
                    m.column(*w.xy(s+d, .45), G, .17, 1, YELLOW, 6)
            if i % 3 == 1:
                w.box(s, G+5.85, .55, .3, .18, lit("ffe0ae"), .3)
                m.light(*w.pt(s, G+1.6, 2.6), 6.5, "ffc98d")


def west(m):
    gable(m, WEST, -HALF, HALF, BLUE, -1)
    w = m.wall((WEST,HALF), (WEST,-HALF))
    w.panel(HALF, G, 2*HALF, 1.75, BASE, .03)
    for r in RIDGES:
        rollup(m, w, HALF-r, 5.2, 5.1)
        w.box(HALF-r, G+6.2, .55, .3, .18, lit("ffe0ae"), .2)
        m.light(*w.pt(HALF-r, G+1.6, 2.6), 6.5, "ffc98d")


def canopy(m, y0, y1, z=4, out=2.45, h=.65):
    """Stepped blue canopy over the truck docks."""
    y, d = (y0+y1)/2, y1-y0
    m.box(EAST+out/2, y, G+z, out, d, h, TRIM, top="7c9aa8")
    if m.detail:
        for i in range(2):
            m.box(EAST+out+.05, y, G+z+.1+.25*i, .12, d, .12, "4b9cc4")


def head(m):
    """Shoreward front. The middle gable holds the offices."""
    w = m.wall((EAST,-HALF), (EAST,HALF))
    at = lambda y: y+HALF
    gable(m, EAST, -HALF, -VALLEY, BLUE)
    gable(m, EAST, -VALLEY, VALLEY, PALE)
    gable(m, EAST, VALLEY, HALF, BLUE)
    w.panel(HALF, G, 2*HALF, 4, BRICK, .04)
    for y, width in ((-34,6), (-25.6,6), (-17.4,5.4), (18.2,6), (26.4,6), (34.4,6)):
        w.panel(at(y), G+.02, width, 3.7, VOID, .08)
    # Glass block beside the entrance, on both sides of the middle bay.
    for y in (-9.4, -6.1, 6.1, 9.4):
        w.panel(at(y), G+.9, 2.9, 2.5, BLOCK, .08)
        if m.detail:
            for i in range(1, 6):
                w.panel(at(y)-1.45+2.9*i/6, G+.9, .05, 2.5, "dfe5df", .1)
            for i in range(1, 5):
                w.panel(at(y), G+.9+.5*i, 2.9, .05, "dfe5df", .1)
    w.panel(at(1.2), G, 1.9, 2.5, glass("395768"), .08)
    # Blue fins with office windows between them.
    n = 22
    step = 2*(VALLEY-.5)/n
    for i in range(n+1):
        y = -VALLEY+.5+step*i
        z = 4.6
        top = height(y)-.7
        if m.detail:
            m.box(EAST+.13, y, G+z, .26, .2, top-z, TRIM, top=False, bottom=False)
        elif i % 2 == 0:
            w.panel(at(y), G+z, .3, top-z, TRIM, .1)
        if i < n:
            c = y+step/2
            w.panel(at(c), G+4.95, step-.24, 1.4, room_window("a59b86", EAST, c, G+4.95), .06)
            if m.detail:
                w.panel(at(c), G+5.62, step-.24, .07, "6d6a60", .08)
    for y in (-VALLEY, VALLEY):
        m.box(EAST+.25, y, G+4.6, .5, .8, LOW-4.9, TRIM)
    canopy(m, -HALF, -1.6)
    canopy(m, 3.9, HALF)
    canopy(m, -1.2, 3.5, 4.75, 3.5, .5)
    for y in (-30, -21.5, -8, 1.2, 8, 22, 30.5):
        m.box(EAST+1.4, y, G+3.9, .5, 1.2, .08, lit("ffe5b8"))
        m.light(EAST+2.6, y, G+1.2, 6, "ffcf98")
    # Floodlight poles at both corners of the shoreward front.
    for y in (-39.1, 38.9):
        m.column(106.5, y, 0, .2, G+15.7, STEEL, 8 if m.detail else 4, .12, cap=False)
        m.box(106.5, y, G+15.5, .5, 2.6, .3, STEEL)
        for d in (-.85, .85):
            m.box(106.85, y+d, G+15.75, .5, .75, .6, STEEL)
            m.box(107.12, y+d, G+15.8, .06, .6, .45, lit("fff0cf"))
        m.light(116, y, .4, 14, "ffdca8")


def ramp(m, y0, y1, x0=106.5, x1=113, curb=True):
    m.quad((x0,y0,G), (x1,y0,.06), (x1,y1,.06), (x0,y1,G), CONCRETE)
    for y, s in ((y0,-1), (y1,1)):
        a, b, c = (x0,y,-.3), (x1,y,-.3), (x1,y,.06)
        face = (a, b, c, (x0,y,G))
        m.quad(*(face if s < 0 else face[::-1]), EDGE)
        if curb and m.detail:
            m.beam((x0,y,G+.12), (x1,y,.18), .15, "a8a59c", 4)
            m.box(x1-.5, y, .02, 1, .45, .45, YELLOW)


def deck(m):
    m.prism(DECK, G-.95, G, EDGE, cap=CONCRETE)
    cx = -1.35
    skirt = [(cx+(x-cx)*.988, y*.972) for x,y in DECK]
    m.sides(skirt, -2.6, skirt, G-.9, "39393a")
    # Worn timber stringpiece and yellow mooring bollards.
    paths = [(DECK[0],DECK[1],17), (DECK[3],DECK[4],17), (DECK[5],DECK[6],8)]
    for a, b, n in paths:
        w = m.wall(a, b)
        w.box(w.length/2, G-.15, w.length, .38, .42, TIMBER, -.25)
        for i in range(n):
            s = w.length*(i+.5)/n
            x, y = w.xy(s, -.95)
            m.column(x, y, G, .27, .55, YELLOW, 8 if m.detail else 4, .2)
            if m.detail:
                m.column(x, y, G+.55, .36, .2, YELLOW, 8)
        count = round(w.length/(3.05 if m.detail else 12.2))
        for i in range(count):
            x, y = w.xy(w.length*(i+.5)/count, -.35)
            m.column(x, y, -2.6, .2, G+1.7, PILE, 5 if m.detail else 3, cap=False)
    for a, b in ((DECK[4],DECK[5]), (DECK[6],DECK[0])):
        w = m.wall(a, b)
        w.box(w.length/2, G-.15, w.length, .38, .42, TIMBER, -.25)
    # Shoreward ends of the aprons and the truck ramps between the docks.
    ramp(m, -49, -40.6, curb=False)
    ramp(m, 40.6, 48.2, x1=116, curb=False)
    ramp(m, 15.2, 21.2)
    ramp(m, -20.1, -14.7)


def build(m):
    deck(m)
    roof(m)
    sides(m)
    west(m)
    head(m)
