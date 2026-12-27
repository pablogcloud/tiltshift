"""Pier 76. The open steel frame of the former tow pound, kept over a public pier.

Local x runs along the pier toward Twelfth Avenue, y toward West 38th Street.
"""
from math import cos, pi, sin
from art import glass, leaf, metal, pavers, warm

DECK = 0.0                      # top of the survey deck in this model's frame
TOP = DECK + 10.4               # survey roof height less survey deck elevation
WEST, EAST = -139.7, 53.3       # survey outline of the former shed
SOUTH, NORTH = -35.2, 42.4
BAYS = 16
STEP = (EAST-WEST)/BAYS
LINES = [SOUTH+(NORTH-SOUTH)*i/3 for i in range(4)]
HALL = EAST-STEP                # enclosed hall, estimated as one structural bay and aisle
HALL_NORTH = LINES[1]-.6

STEEL = metal("8494a3")
PURLIN = metal("a9b8c4")
BLUE = "2b4f94"
YELLOW = "efb63a"
ASPHALT = "8e8d90"
APRON = pavers("d5d2c8")
CONCRETE = "b9b7ae"
PANEL = "e6ebee"
DARK = "4b545d"
ROOF = "dcdcd6"

PLACE = dict(name="Pier 76", at=[-74.00527, 40.75890], angle=-29.3686,
             group="attraction", view=[-22, 2, 4, 17.3, 55, 172],
             anchor=[-45, 3, 15], detail=110,
             replace=[[(-144, -36), (52.5, -36), (52.5, -85.5), (95.5, -85.5), (95.5, -41.5),
                       (74.4, -41.5), (74.4, 103), (50.8, 103), (50.8, 44), (-144, 44)]],
             clear=[[-46, 2.6, 196, 90], [61, 8, 29, 186]],
             area=[(-143, -43), (47, -43), (47, -85), (95, -85), (99.5, -42),
                   (99.5, 102), (47, 102), (47, 48), (-143, 47)])


def spans(x):
    """The south aisle stops where the enclosed hall begins."""
    return 1 if x > HALL-1 else 0


def column(m, x, y):
    m.box(x, y, DECK+3.2, .8, .95, TOP-DECK-4, STEEL, top=False, bottom=False)
    m.box(x, y, DECK, .95, 1.1, 2.6, BLUE, top=False, bottom=False)
    m.box(x, y, DECK+2.6, .95, 1.1, .75, YELLOW, bottom=False)
    if m.detail:
        m.box(x, y, DECK, 1.35, 1.5, 1.05, BLUE, bottom=False)


def haunch(m, x, y, side):
    """Curved web plate between a column and its roof girder."""
    r, n = 2.7, 5 if m.detail else 2
    base = TOP-1.25
    arc = [(y+side*(.4+r*(1-cos(pi/2*i/n))), base-r*(1-sin(pi/2*i/n))) for i in range(n+1)]
    corner = (y+side*.4, base)
    for (a, b), (c, d) in zip(arc, arc[1:]):
        for face in (-.09, .09):
            m.tri((x+face, *corner), (x+face, a, b), (x+face, c, d), STEEL)
            m.tri((x+face, *corner), (x+face, c, d), (x+face, a, b), STEEL)
        if m.detail:
            m.quad((x-.24, a, b), (x+.24, a, b), (x+.24, c, d), (x-.24, c, d), STEEL)
            m.quad((x-.24, c, d), (x+.24, c, d), (x+.24, a, b), (x-.24, a, b), STEEL)


def frame(m):
    for i in range(BAYS+1):
        x = WEST+.5+i*(EAST-WEST-1)/BAYS
        first = spans(x)
        a, b = LINES[first], LINES[-1]
        m.box(x, (a+b)/2, TOP-1.45, .42, b-a, 1.1, STEEL)
        for j in range(first, 4):
            column(m, x, LINES[j])
            for side in (-1, 1):
                if (j, side) not in ((first, -1), (3, 1)):
                    haunch(m, x, LINES[j], side)
    count = 30 if m.detail else 15
    for i in range(count+1):
        y = SOUTH+(NORTH-SOUTH)*i/count
        end = EAST if y > HALL_NORTH else HALL
        m.box((WEST+end)/2, y, TOP-.35, end-WEST, .24 if m.detail else .36, .35, PURLIN)
    # Longitudinal lattice girders tie the four column lines together.
    for j, y in enumerate(LINES):
        end = EAST if j else HALL
        m.box((WEST+end)/2, y, TOP-2.15, end-WEST, .26, .24, STEEL)
        if m.detail:
            n = round((end-WEST)/3.02)
            for i in range(n):
                p, q = WEST+(end-WEST)*i/n, WEST+(end-WEST)*(i+1)/n
                z, w = (TOP-1.95, TOP-.4) if i % 2 else (TOP-.4, TOP-1.95)
                m.beam((p, y, z), (q, y, w), .08, STEEL, 3)
    # Diagonal bracing lies in the roof plane in alternating bays.
    if m.detail:
        for i in range(0, BAYS, 2):
            for j in range(3):
                x, w = WEST+.5+i*12, WEST+.5+(i+1)*12
                if j == 0 and w > HALL:
                    continue
                for a, b in ((LINES[j], LINES[j+1]), (LINES[j+1], LINES[j])):
                    m.beam((x, a, TOP-.55), (w, b, TOP-.55), .09, STEEL, 3)
    # X braces close the river end.
    for y, w in zip(LINES, LINES[1:]):
        mid = (y+w)/2
        for a, b in ((y, mid), (mid, w)):
            m.beam((WEST+.5, a, DECK+.3), (WEST+.5, b, TOP-1.6), .13, STEEL, 3)
            m.beam((WEST+.5, b, DECK+.3), (WEST+.5, a, TOP-1.6), .13, STEEL, 3)
        m.box(WEST+.5, mid, DECK, .3, .3, TOP-1.4, STEEL, top=False, bottom=False)


def canopy(m):
    """Narrow open bay in front of the blank white hall wall."""
    y = HALL_NORTH+STEP/2
    top = TOP+.75
    for x in (63.8, 74):
        column(m, x, y)
        m.box(x, y, TOP-1, .45, .6, 1.2, STEEL)
        m.box(x, (HALL_NORTH+y)/2, top-.75, .35, STEP/2, .7, STEEL)
    m.box((EAST+74.2)/2, y, top-.95, 74.2-EAST, .4, .95, STEEL)
    for i in range(4 if m.detail else 2):
        m.box((EAST+74.2)/2, HALL_NORTH+1.2+i*(1.4 if m.detail else 2.8), top-.3, 74.2-EAST, .22, .3, PURLIN)


def hall(m):
    """The part of the shed that stayed enclosed, with its lower south wing."""
    x, w = (HALL+74.2)/2, 74.2-HALL
    y, d = (SOUTH+HALL_NORTH)/2, HALL_NORTH-SOUTH
    top = TOP+.75
    m.box(x, y, DECK, w, d, top-DECK, DARK, top=ROOF, bottom=False)
    m.box(x, HALL_NORTH+.12, DECK+.3, w-1.2, .24, 7.7, PANEL)
    m.box(HALL-.12, y, DECK+.3, .24, d-1.2, 7.7, PANEL)
    m.box(63.8, -60.1, DECK, 20.8, 49.7, 9.4, DARK, top=ROOF, bottom=False)
    # Event tent on the surveyed east wing.
    a, b, s, n = 75.6, 94.6, -72.1, -42.5
    ridge = (a+b)/2
    for u, v in (((a, s), (b, s)), ((b, s), (b, n)), ((b, n), (a, n)), ((a, n), (a, s))):
        m.quad((*u, DECK), (*v, DECK), (*v, DECK+4.2), (*u, DECK+4.2), "e9ecea")
    for u, v in (((b, s), (b, n)), ((a, n), (a, s))):
        m.quad((*u, DECK+4.2), (*v, DECK+4.2), (ridge, v[1], DECK+6.6), (ridge, u[1], DECK+6.6), "f4f4ef")
    m.tri((a, s, DECK+4.2), (b, s, DECK+4.2), (ridge, s, DECK+6.6), "e9ecea")
    m.tri((b, n, DECK+4.2), (a, n, DECK+4.2), (ridge, n, DECK+6.6), "e9ecea")
    # River windows on the wing. A few are occupied at night.
    for i in range(9):
        y = -81+i*5.1
        paint = warm("ffd49a") if i in (2, 6) else glass("46647a")
        m.quad((53.34, y+1.6, DECK+2.2), (53.34, y-1.6, DECK+2.2),
               (53.34, y-1.6, DECK+5.8), (53.34, y+1.6, DECK+5.8), paint)
        # White awnings step along the river side.
        m.tri((53.3, y+2.3, DECK+7.6), (53.3, y-2.3, DECK+7.6), (49.9, y, DECK+6.2), "f0f1ec")
        m.tri((53.3, y+2.3, DECK+7.6), (49.9, y, DECK+6.2), (53.3, y-2.3, DECK+7.6), "f0f1ec")
    for x, y, w, d, h in ((50, -20, 3.2, 2.2, 1.5), (60, -25, 4.2, 2.4, 1.7), (68, -19, 2.4, 2.4, 1.3)):
        m.box(x, y, top, w, d, h, metal("a9b0b3"), bottom=False)
    if m.detail:
        for x, y, r in ((46, -30, .5), (57, -16, .45), (64, -31, .5), (71, -27, .4)):
            m.column(x, y, top, r, .9, metal("9ba3a7"), 6)
        for x, y in ((60, -46), (68, -53), (59, -62), (67, -70), (61, -78)):
            m.box(x, y, DECK+9.4, 1.6, 1.6, .9, metal("a9b0b3"), bottom=False)
        for i in range(1, 7):
            m.box(HALL+w*i/7, HALL_NORTH+.3, DECK+.3, .07, .06, 7.7, "bcc6cc", bottom=False)
        for z in (2.9, 5.5):
            m.box(x=(HALL+74.2)/2, y=HALL_NORTH+.3, z=DECK+z, w=w-1.2, d=.06, h=.07, tint="bcc6cc")


def planter(m, x, y, w=2.4, d=1.5, tree=False):
    m.box(x, y, DECK, w, d, 1.05, CONCRETE, top="6f8b4a", bottom=False)
    if m.detail:
        m.ellipsoid(x, y, DECK+1.25, w*.42, d*.42, .55, leaf("6fa04f"), 6, 3)
    if tree:
        m.tree(x, y, DECK+1, 4.6, "Honeylocust")


def bench(m, x, y, side):
    m.box(x, y, DECK, 1.9, .7, .45, CONCRETE, bottom=False)
    m.box(x, y-side*.3, DECK+.45, 1.9, .16, .45, CONCRETE, bottom=False)


def grounds(m):
    # One thin sheet of asphalt leaves the survey's pale concrete apron in view.
    # It follows the rising ground from the river to the avenue sidewalk.
    with m.drape():
        for x, w, y, n in ((-138.5, 47.6, -39.4, 43.6), (47.6, 52.6, SOUTH-.3, 43.6),
                           (52.6, 75, SOUTH-.3, 101.6), (75, 99.5, -41.8, 101.6)):
            m.cap([(x, y), (w, y), (w, n), (x, n)], DECK+.14, ASPHALT)
    # Concrete barriers and rails protect the edge.
    for a, b, y in ((-138, 46, 46.8), (-138, 46, -41.8)):
        m.box((a+b)/2, y, DECK, b-a, .38, .85, "e2dfd6", bottom=False)
    m.box(-141.2, 2.5, DECK, .38, 84, .85, "e2dfd6", bottom=False)
    m.box(48.6, 74.6, DECK, .38, 54, .85, "e2dfd6", bottom=False)
    for i in range(12):
        planter(m, 55.5, 50+i*4.3, tree=i % 2 == 0)
    for i in range(7):
        planter(m, 67+(i % 2)*2.5, 6+i*7.2, 3.2, 1.8, i % 2 == 1)
    for i in range(8):
        planter(m, 90, 4+i*11, 3.2, 1.8, i % 2 == 0)
    for i in range(6):
        for j, y in enumerate((-5.6, 10.6)):
            planter(m, -112+i*26, y, 2.6, 1.3, False)
    if m.detail:
        for i in range(8):
            for y, side in ((-7.7, -1), (12.7, 1)):
                bench(m, -121+i*21, y, side)
                bench(m, -118+i*21, y, side)
        for i in range(24):
            for y in (47.8, -42.7):
                m.box(-134+i*7.8, y, DECK, .45, .45, .45, "50565b", bottom=False)
    # Three plain flags beside the entrance.
    for i, color in enumerate(("3f6798", "e8e4d8", "c96355")):
        x, y = 71.6, 26+i*3.4
        m.column(x, y, DECK, .1, 11, metal("c8d0d3"), 5)
        f = [(x, y, DECK+9), (x+.7, y+1.9, DECK+8.8), (x+.7, y+1.9, DECK+10.4), (x, y, DECK+10.7)]
        m.quad(*f, color)
        m.quad(*f[::-1], color)
    for i in range(1, BAYS, 3):
        for j in range(3):
            x, y = WEST+.5+i*12, (LINES[j]+LINES[j+1])/2
            if j or x < HALL-6:
                m.light(x, y, TOP-1.9, 9, "ffcf98", True)
    for y in (60, 84):
        m.column(62, y, DECK, .09, 7, metal("8f999e"), 5)
        m.light(62, y, DECK+7, 10, "ffcf98", True)


def build(m):
    grounds(m)
    frame(m)
    canopy(m)
    hall(m)
